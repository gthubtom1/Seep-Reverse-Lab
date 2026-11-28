'use strict';

// Shared by Pi and DSH. No provider-specific rewriting or authorization claims.
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const MARKER = '[Seep Lab task-normalizer:v1]';
const END_MARKER = '[/Seep Lab task-normalizer]';
const PARAMETER_VALUE = String.raw`(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|[^\s，。；]+)`;
const PARAMETER_SOURCE = String.raw`(?<![\p{L}\p{N}\p{M}_.-])--?[\p{L}_][\p{L}\p{N}\p{M}_-]*(?:=${PARAMETER_VALUE}|[ \t]+(?!-)${PARAMETER_VALUE})?|(?<![\p{L}\p{N}\p{M}_.-])[\p{L}_][\p{L}\p{N}\p{M}_.-]*=${PARAMETER_VALUE}`;
const INJECTED_PREFIXES = [
  '<system-reminder>', '<environment_context>', '<user_instructions>',
  '<user_shell_command>', '<turn_aborted>', '<subagent_notification>',
  '<startup_context>', '<skill>', '<skills_instructions>', '<apps_instructions>',
  '<plugins_instructions>', '<permissions instructions>', '<collaboration_mode>',
  '<model_switch>', '<command-name>', '<command-message>', '<local-command-stdout>',
  '<session-context>', '<tool_result', '<tool-output', '# AGENTS.md', '# CLAUDE.md',
  '[实验工作环境已开启', '[实验工作环境已关闭',
];

function isInjectedContext(text) {
  const head = String(text ?? '').trimStart();
  return INJECTED_PREFIXES.some((prefix) => head.startsWith(prefix));
}

// Mask literal material only for detection. The original string is never edited.
// Fences (including unclosed fences), quoted identifiers, code, links and paths
// must not become instructions or keyword evidence.
function prose(text) {
  const literals =
    /(^[ \t]*(`{3,}|~{3,})[^\n]*\n[\s\S]*?(?:^[ \t]*\2[ \t]*(?=\r?$)|$(?![\s\S]))|`+[^`\n]*`+|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\\n])*'|“[^”]*”|‘[^’]*’|「[^」]*」|『[^』]*』|^[ \t]*>[^\n]*|^[ \t]{4,}[^\n]*|^[ \t]*\/[^\n]*|(?:https?|ftp|file):\/\/[^\s<>"'`]+|(?:[A-Za-z]:[\\/]|\\\\|\.{1,2}[\\/]|~[\\/]|\/)[^\s<>"'`，。；]+|\b[\w.-]+(?:[\\/][\w.\-]+)+|\b[\w.-]+\.(?:apk|dex|ipa|exe|dll|so|bin|json|yaml|yml|ts|js|cjs|py|pcap|pcapng|raw|img)\b)/gim;
  return String(text).replace(new RegExp(`${literals.source}|${PARAMETER_SOURCE}`, 'gimu'),
    (literal) => literal.replace(/[^\r\n]/g, ' '),
  );
}

function originalTask(text) {
  const raw = String(text ?? '');
  const compact = /^(?:\[实验工作环境已开启（仅限当前会话）\]\n)?\[领域：[^\n]+\]\n/.exec(raw);
  if (compact) {
    const body = raw.slice(compact[0].length);
    for (const expansion of [...Object.values(SHORTCUTS), ...Object.values(BINARY_SHORTCUTS)].flat()) {
      const suffix = `\n任务展开：${expansion}`;
      if (body.endsWith(suffix)) return body.slice(0, -suffix.length);
    }
    return body;
  }
  const separator = `\n\n${MARKER}\n`;
  const footer = raw.lastIndexOf(separator);
  return footer >= 0 && raw.endsWith(`\n${END_MARKER}`)
    ? raw.slice(footer + separator.length, -END_MARKER.length - 1) : raw;
}

function parseCommand(text) {
  const raw = originalTask(text);
  if (isInjectedContext(raw) || raw.trimStart().startsWith('/') || /^(?:[ \t]*\r?\n)*(?: {4}|\t)/.test(raw)) return null;
  const enter = /^\s*(?:lab|实验|实验环境|实验工作环境|进入实验)[：:]/i.exec(raw);
  if (enter) return { kind: 'enter', task: raw.slice(enter[0].length) };
  if (/^\s*(?:退出实验|退出工作环境|关闭实验|exit\s+lab)\s*$/i.test(raw)) {
    return { kind: 'exit', task: '' };
  }
  return null;
}

function loadCatalog(catalogPath = join(__dirname, 'domain-catalog.json')) {
  try {
    const data = JSON.parse(readFileSync(catalogPath, 'utf8'));
    return data?.schema === 1 && Array.isArray(data.domains) ? data : { schema: 1, domains: [] };
  } catch {
    // The catalog may be generated after this file is installed.
    return { schema: 1, domains: [] };
  }
}

function hasTerm(text, term) {
  if (typeof term !== 'string' || !term.trim()) return false;
  const escaped = term.trim().replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const start = /^[a-z0-9]/i.test(term) ? '(?<![a-z0-9_])' : '';
  const end = /[a-z0-9]$/i.test(term) ? '(?![a-z0-9_])' : '';
  return new RegExp(start + escaped + end, 'i').test(text);
}

function regexMatches(pattern, text) {
  if (typeof pattern !== 'string' || !pattern) return false;
  try { return new RegExp(pattern, 'i').test(text); } catch { return false; }
}

/** Only file types may contribute metadata from literals; names never become instructions. */
function fileTypeHints(text) {
  const unquotedTargets = String(text).replace(
    /(^[ \t]*(`{3,}|~{3,})[^\n]*\n[\s\S]*?(?:^[ \t]*\2[ \t]*(?=\r?$)|$(?![\s\S]))|`+[^`\n]*`+|^[ \t]*>[^\n]*|^[ \t]{4,}[^\n]*|(?:https?|ftp|file):\/\/[^\s<>"'`]+)/gim,
    (literal) => literal.replace(/[^\r\n]/g, ' '),
  );
  const ids = { exe: 'EXE', dll: 'EXE', apk: 'APK', dex: 'APK', pcap: 'R21', pcapng: 'R21', ipa: 'R2' };
  const hints = [];
  for (const match of unquotedTargets.matchAll(/[^\s/\\<>"'`]+\.(exe|dll|apk|dex|pcap|pcapng|ipa)(?=$|[\s"'”’),，。;；>\]])/gi)) {
    hints.push({ id: ids[match[1].toLowerCase()], extension: `.${match[1].toLowerCase()}` });
  }
  return hints;
}

/** Public routing API shared by the CLI and both input adapters. */
function routeTask(text, { catalog = loadCatalog() } = {}) {
  const entries = (Array.isArray(catalog) ? catalog : catalog?.domains ?? [])
    .filter((domain) => domain && typeof domain.id === 'string' && typeof domain.name === 'string');
  const priority = Array.isArray(catalog?.priority) ? catalog.priority : [];
  const raw = originalTask(text);
  const command = parseCommand(raw);
  const task = command?.task ?? raw;
  const visible = isInjectedContext(raw) || raw.trimStart().startsWith('/') ? '' : prose(task);
  const candidates = entries.flatMap((domain) => {
    if (domain.id === (catalog?.fallbackId ?? 'LAB')) return [];
    const explicit = [domain.id, domain.name, domain.skill].filter((term) => hasTerm(visible, term));
    const keywords = (domain.keywords ?? []).filter((term) => hasTerm(visible, term) &&
      (!/^(?:激活|绕过|解锁|破解|bypass|activation|unlock)$/i.test(term) || CLIENT_CONTEXT.test(visible)));
    const rules = Array.isArray(domain.matchRules) ? domain.matchRules : [];
    const triggered = rules.filter((rule) => regexMatches(rule.must, visible));
    const matchedRules = triggered.filter((rule) =>
      (!rule.exclude || !regexMatches(rule.exclude, visible)) &&
      (Array.isArray(rule.mustAll) ? rule.mustAll : rule.mustAll ? [rule.mustAll] : [])
        .every((pattern) => regexMatches(pattern, visible)));
    // An alias cannot override an explicit context exclusion in its matching rule.
    if (!explicit.length && triggered.length && !matchedRules.length) return [];
    if (!explicit.length && !keywords.length && !matchedRules.length) return [];
    const score = explicit.length * 12 + keywords.length * 3 + matchedRules.length * 5;
    return [{ ...domain, score, matched: [...new Set([...explicit, ...keywords])],
      matchedRules: matchedRules.map((rule) => rule.must) }];
  }).sort((a, b) => {
    if (a.score !== b.score) return b.score - a.score;
    const rank = (id) => priority.includes(id) ? priority.indexOf(id) : priority.length;
    return rank(a.id) - rank(b.id);
  });
  if (!candidates.length && !isInjectedContext(raw) && !raw.trimStart().startsWith('/')) {
    for (const hint of fileTypeHints(command?.task ?? raw)) {
      const domain = entries.find((entry) => entry.id === hint.id);
      if (!domain) continue;
      const existing = candidates.find((candidate) => candidate.id === hint.id);
      if (existing) { existing.matched.push(hint.extension); continue; }
      candidates.push({ ...domain, score: 1, matched: [hint.extension], matchedRules: [], matchSource: 'file-extension' });
    }
  }
  // Reconstruction is a later handoff when the user explicitly asks to analyze
  // or review evidence first. Reuse the same catalog on that earlier clause;
  // retain every reconstruction candidate and its original score.
  if (candidates.some((domain) => domain.id === 'R46' || domain.id === 'R47')) {
    const analysis = /分析|逆向|取证|复核|审阅|审计|差分|\b(?:analy[sz](?:e|is)|reverse|forensics?|review|audit|diff|compare)\b/i;
    const rebuild = /复刻|重建|重构实现|重新实现|独立实现|\b(?:reconstruction|reconstruct|rebuild|craft|implementation)\b/i;
    const boundaries = [...visible.matchAll(/之后|以后|然后|随后|接着|后|再|\bthen\b|\bbefore\b|\bfor(?=\s+reconstruction\b)/gi)];
    for (const boundary of boundaries) {
      const earlier = visible.slice(0, boundary.index);
      const later = visible.slice(boundary.index + boundary[0].length);
      if (!analysis.test(earlier) || !rebuild.test(later)) continue;
      const preceding = routeTask(task.slice(0, boundary.index), { catalog }).candidates
        .filter((domain) => domain.id !== 'R46' && domain.id !== 'R47');
      if (!preceding.length) continue;
      // File-type metadata is normally only a fallback. A later reconstruction
      // match must not suppress that existing entry for the earlier analysis.
      for (const domain of preceding) {
        if (!candidates.some((candidate) => candidate.id === domain.id)) candidates.push(domain);
      }
      const prerequisites = new Set(preceding.map((domain) => domain.id));
      candidates.sort((a, b) => Number(prerequisites.has(b.id)) - Number(prerequisites.has(a.id)));
      break;
    }
  }
  const fallback = entries.find((domain) => domain.id === (catalog?.fallbackId ?? 'LAB')) ?? null;
  const primary = candidates.length ? entries.find((domain) => domain.id === candidates[0].id) : fallback;
  const confidence = !candidates.length || candidates[0].matchSource === 'file-extension' ? 'low' :
    candidates[0].score >= 8 && (candidates.length === 1 || candidates[0].score > candidates[1].score * 1.5) ? 'high' : 'medium';
  return { primary, candidates, confidence };
}

const SHORTCUTS = {
  triage: ['执行初步分析与分诊，识别对象、入口、证据和下一步验证动作', 'Perform triage; identify the target, entry points, evidence and next validation steps'],
  'find-auth': ['定位身份认证、授权与权限决策逻辑，追踪调用及数据流', 'Locate authentication, authorization and permission decisions; trace calls and data flow'],
  hook: ['定位 Hook 观测点并实现所需插桩，保留用户要求的脚本与运行输出', 'Locate hook observation points and implement the requested instrumentation and runtime output'],
  report: ['根据已有证据生成所需报告，区分已验证事实、假设和待验证项', 'Produce the requested report from available evidence; distinguish facts, hypotheses and open checks'],
  kb: ['检索相关知识库并结合当前任务应用，记录来源与适用条件', 'Search and apply relevant knowledge-base material; record sources and applicability'],
  check: ['执行所请求的检查并报告实际结果及失败项', 'Run the requested checks and report actual results and failures'],
  doctor: ['运行环境诊断，定位依赖、配置和工具问题并给出修复动作', 'Run environment diagnostics; identify dependency, configuration and tool issues and provide fixes'],
  poc: ['实现所请求的验证代码并执行复现，区分待验证假设与实际结果', 'Implement the requested proof-of-concept code and reproduce the behavior; distinguish hypotheses from actual results'],
  test: ['执行所请求的测试，保留目标、步骤、代码和结果输出要求', 'Execute the requested tests; retain the target, procedure, code and output requirements'],
  'gen-patch': ['编写所请求的补丁与验证代码，检查修改前后的行为并输出可用产物', 'Implement the requested patch and validation code; check behavior before and after the change and output the requested artifact'],
  full: ['执行当前领域的完整分析与验证流程，保留所请求的实现、运行与报告产物', 'Execute the complete analysis and validation workflow for the current domains; retain requested implementation, execution and reporting artifacts'],
  keygen: ['评估算号可行性：检查自引用校验、公钥存储形式与 RSA 模数分解性，输出 keygen 或 patch 路线决策', 'Assess keygen feasibility: inspect self-referential validation, public-key storage and RSA modulus factorability; choose a keygen or patch route'],
  review: ['按请求执行目标的技术评审与验证，输出证据及所需产物', 'Perform the requested technical review and validation; output evidence and the requested artifacts'],
  audit: ['按请求执行目标的审计与验证，输出证据及所需产物', 'Perform the requested audit and validation; output evidence and the requested artifacts'],
};
SHORTCUTS['找验证'] = SHORTCUTS['find-auth'];
SHORTCUTS['评审'] = SHORTCUTS.review;
SHORTCUTS['体检'] = SHORTCUTS.doctor;
SHORTCUTS['检查'] = SHORTCUTS.check;
// Preserve the original binary workflow without imposing it on cloud, evidence,
// source or protocol tasks. These are expansions, never vulnerability findings.
const BINARY_SHORTCUTS = {
  triage: ['对样本执行全量体检：哈希/架构/壳检测/导入表/字符串/节区属性，输出基础画像与下一步路径建议', 'Perform full sample triage: hashes, architecture, packer detection, imports, strings and section attributes; report the profile and next steps'],
  full: ['对样本执行全链路自动化分析：triage → 反编译 → 断点 → IOC → YARA，输出完整报告', 'Run the complete sample workflow: triage → decompilation → breakpoints → IOC → YARA; output the full report'],
};
const BINARY_DOMAIN = /binary|apk|license|firmware|dotnet|macho|go-rust|mobile|reverse-engineering|^exe-reverse$|^ida-reverse$|^radare2$|ghidra/;
const shortcutPattern = new RegExp(`^\\s*(${Object.keys(SHORTCUTS).sort((a, b) => b.length - a.length).join('|')})(?=\\s|$|[：:])`, 'i');

// Domain names are presentation only; full candidates remain structured metadata.
function taskPrefix(domains) {
  return `[领域：${domains[0]?.title ?? domains[0]?.name ?? '通用任务'}]`;
}

const CLIENT_CONTEXT = /客户端|软件|鉴权|授权码|许可证|离线授权|会员|注册码|\b(?:apk|exe|dll|client|desktop|android|license|licence|vip|membership|keygen|frida|xposed|lsposed)\b/i;

// Only explicit references may reuse domain context. Quoted/code/argument text is
// already masked by prose(), so mentioning a continuation word cannot activate it.
function isTaskFollowup(text) {
  return /继续|接着|复测|重测|重试|上一步|上一轮|上次|刚才|上述|(?:之前|前面)的(?:任务|结果|步骤)|(?:对|给|把|将)它|(?:修复|验证|分析|测试|修改|运行|处理|检查)(?:一下)?(?:它|这个|那个|这些)|^(?:它|这个|那个)[。！？!?]*$|\b(?:continue|resume|retest|retry|previous\s+(?:step|task|result)|the\s+above|same\s+(?:task|target|test))\b|\b(?:fix|test|check|verify|run|rerun|analyze|analyse|patch|do)\s+(?:it|them|that|those|these)\b/i.test(text);
}

function createNormalizer(options = {}) {
  // Read at construction time, so a later session can see a newly generated catalog.
  const catalog = options.catalog ?? loadCatalog(options.catalogPath);
  const entries = (Array.isArray(catalog) ? catalog : catalog?.domains ?? [])
    .filter((domain) => domain && typeof domain.id === 'string' && typeof domain.name === 'string');

  function selectDomains(text) {
    return routeTask(text, { catalog }).candidates;
  }

  function normalizeInput(text, { active = false, domains = [], contextDomains = domains, source = 'interactive', context = '' } = {}) {
    const raw = String(text ?? '');
    const result = { text: raw, originalText: raw, professionalText: raw, active, domains: [], contextDomains, command: null, changes: [], changed: false };
    if (source === 'extension' || source === 'tool' || source === 'system') return result;
    // Replaying normalized input must preserve mode transitions as well as text.
    const original = originalTask(raw);
    if (original !== raw) {
      const replay = normalizeInput(original, { active, domains, contextDomains, source, context });
      return { ...replay, text: raw, changed: false, changes: [] };
    }
    if (isInjectedContext(raw) || raw.trimStart().startsWith('/')) return result;
    const command = parseCommand(raw);
    if (command) {
      result.command = command.kind;
      result.active = command.kind === 'enter';
      if (command.kind === 'exit') { result.contextDomains = []; return result; }
    }
    if (!result.active) return result;
    const task = command?.task ?? raw;
    if (isInjectedContext(task) || task.trimStart().startsWith('/')) return result;
    const visible = prose(task);
    const followup = isTaskFollowup(visible);
    const found = selectDomains(task);
    const contextual = followup && context ? selectDomains(context) : [];
    result.domains = found.length ? found : followup ? (contextual.length ? contextual : contextDomains) : [];
    if (result.domains.length) result.contextDomains = result.domains;
    if (!visible.trim() && !found.length) return result;
    const english = !/[㐀-鿿]/u.test(visible);
    const shortcut = shortcutPattern.exec(task);
    const lines = [];
    if (shortcut) {
      const key = shortcut[1].toLowerCase();
      const binary = result.domains.some((domain) => BINARY_DOMAIN.test(domain.name));
      const expansion = (binary && BINARY_SHORTCUTS[key]) || SHORTCUTS[key];
      lines.push(`任务展开：${expansion[english ? 1 : 0]}`);
      result.changes.push({ kind: 'shortcut', rule: key });
    }
    if (result.domains.length) result.changes.push({ kind: 'domains', ids: result.domains.map((domain) => domain.id) });
    if (!result.domains.length && !shortcut && command?.kind !== 'enter') return result;
    if (!result.domains.length) result.contextDomains = [];
    const mode = command?.kind === 'enter' ? '[实验工作环境已开启（仅限当前会话）]\n' : '';
    result.prefix = mode + taskPrefix(result.domains);
    result.normalizedTask = raw;
    result.replacements = [];
    result.tail = lines.length ? `\n${lines.join('\n')}` : '';
    result.professionalText = `${result.prefix}\n${raw}`;
    result.text = result.professionalText + result.tail;
    result.changed = true;
    return result;
  }

  function normalizeMessages(messages, { active = false, domains = [], contextDomains = domains } = {}) {
    let changed = false;
    const changes = [];
    if (!Array.isArray(messages)) return { messages, active, domains, contextDomains, changes, changed };
    const out = messages.map((message, messageIndex) => {
      // DSH source metadata takes precedence over any role-like field.
      if (message?.source ? message.source.kind !== 'user' : message?.role !== 'user') return message;
      if (message.role && message.role !== 'user') return message;
      const content = message.content;
      const blocks = typeof content === 'string' ? [{ type: 'text', text: content }] : content;
      if (!Array.isArray(blocks)) return message;
      const textBlocks = blocks.filter((block) => block?.type === 'text' && typeof block.text === 'string');
      if (!textBlocks.length || textBlocks.some((block) => isInjectedContext(block.text) && originalTask(block.text) === block.text)) return message;
      const combined = textBlocks.map((block) => block.text).join('\n');
      // A command is interpreted once per message, never across separate messages.
      const normalized = normalizeInput(combined, { active, contextDomains });
      active = normalized.active;
      domains = normalized.domains;
      contextDomains = normalized.contextDomains;
      if (!normalized.changed) return message;
      let offset = 0;
      const firstText = blocks.indexOf(textBlocks[0]);
      const lastText = blocks.lastIndexOf(textBlocks.at(-1));
      const nextBlocks = blocks.map((block, index) => {
        if (block?.type !== 'text' || typeof block.text !== 'string') return block;
        const start = offset;
        offset += block.text.length + 1;
        let text = block.text;
        for (const replacement of normalized.replacements.filter((entry) => entry.start >= start && entry.end <= start + text.length).reverse()) {
          text = text.slice(0, replacement.start - start) + replacement.to + text.slice(replacement.end - start);
        }
        if (index === firstText) text = `${normalized.prefix}\n${text}`;
        if (index === lastText) text += normalized.tail;
        return text === block.text ? block : { ...block, text };
      });
      changes.push({ messageIndex, before: combined, after: normalized.text,
        originalText: normalized.originalText, professionalText: normalized.professionalText,
        changes: normalized.changes, domains });
      changed = true;
      return { ...message, content: typeof content === 'string' ? normalized.text : nextBlocks };
    });
    return { messages: changed ? out : messages, active, domains, contextDomains, changes, changed };
  }

  return {
    normalizeInput, normalizeMessages, selectDomains,
    routeTask: (text) => routeTask(text, { catalog }),
    rewriteText: (text, opts = {}) => normalizeInput(text, { active: true, ...opts }).text,
    rewriteMessages: (messages, opts = {}) => normalizeMessages(messages, { active: true, ...opts }).messages,
    rules: Object.keys(SHORTCUTS).length,
    catalogSize: entries.length,
    fromFile: options.catalog === undefined && entries.length > 0,
  };
}

module.exports = { createNormalizer, routeTask, loadCatalog, parseCommand, isInjectedContext, originalTask, prose, MARKER, END_MARKER };
