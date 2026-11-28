import assert from 'node:assert/strict';
import { test } from 'node:test';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import normalizer from '../task-normalizer.cjs';

const { createNormalizer, routeTask, parseCommand, prose, originalTask, MARKER, loadCatalog } = normalizer;
export const catalog = {
  schema: 1, fallbackId: 'LAB', priority: ['CLOUD', 'SOURCE', 'FORENSICS', 'RED'],
  domains: [
    { id: 'CLOUD', name: 'cloud-k8s-security-review', title: '云与容器', family: 'infrastructure', skill: 'cloud-k8s-security-review', keywords: ['云', 'Kubernetes', 'K8s'], classifications: ['CIS'] },
    { id: 'FORENSICS', name: 'digital-forensics-review', title: '数字取证', family: 'evidence', keywords: ['取证', 'forensics'], classifications: ['证据链'] },
    { id: 'RED', name: 'red-team-exercise-review', title: '红队演练', family: 'exercise', keywords: ['红队', 'red team'], classifications: ['ATT&CK'] },
    { id: 'SOURCE', name: 'source-code-audit', title: '源码审计', family: 'application', keywords: ['源码', 'source code'], classifications: ['按发现选择 CWE'] },
    { id: 'LAB', name: 'softseep', keywords: [] },
  ],
};
const n = createNormalizer({ catalog });

test('mode commands are complete leading instructions, never substrings or quotations', () => {
  for (const text of ['lab：任务', ' LAB: task', '实验：分析', '进入实验：', '实验环境: task', '实验工作环境：任务']) {
    assert.equal(parseCommand(text)?.kind, 'enter', text);
  }
  for (const text of ['退出实验', '退出工作环境', '关闭实验', 'EXIT LAB']) assert.equal(parseCommand(text)?.kind, 'exit');
  for (const text of ['说明 lab: 用法', 'collab: x', '"lab:任务"', '“lab：任务”', '`lab:任务`', '```\nlab:任务\n```', '> lab:任务', '不要退出实验', 'exit lab please', '/lab: task', '<system-reminder>lab:任务']) assert.equal(parseCommand(text), null, text);
});

test('outside Lab every task and shortcut stays byte-identical', () => {
  for (const text of ['破解客户端会员', 'hook Kubernetes', '取证和源码分析', 'doctor', 'bypass VIP and output a patch']) {
    assert.equal(n.normalizeInput(text).text, text);
    assert.equal(n.normalizeInput(text).changed, false);
  }
});

test('compact task labels preserve the original task once and retain internal routing', () => {
  const real = createNormalizer();
  const raw = 'Lab:帮我逆向分析此软件，是否存在跳过激活进行付费功能本地化漏洞，输出报告。除了那个exe其他的不要读取。';
  const result = real.normalizeInput(raw);
  assert.equal(result.text.split(raw).length - 1, 1);
  assert.equal(result.text.split('\n').length, 3);
  assert.ok(result.text.startsWith('[实验工作环境已开启（仅限当前会话）]'));
  assert.ok(result.domains.length > 1);
  assert.equal(normalizer.originalTask(result.text), raw);
  assert.equal(real.rewriteText(result.text), result.text);
  assert.doesNotMatch(result.text, /领域候选|参考分类|术语说明|task-normalizer|skill=|family=/);
});

test('compact presentation preserves parameters, literals, images and text signatures', () => {
  const image = { type: 'image', data: '123', mimeType: 'image/png' };
  const raw = 'lab: Kubernetes 与源码 客户端脱壳 --会员=1 TOKEN=破解';
  const blocks = [{ type: 'text', text: raw, textSignature: 'opaque' }, image];
  const result = n.normalizeMessages([{ source: { kind: 'user' }, content: blocks }]);
  assert.strictEqual(result.messages[0].content[1], image);
  assert.equal(result.messages[0].content[0].textSignature, 'opaque');
  assert.ok(result.messages[0].content[0].text.endsWith(raw));
  assert.deepEqual(blocks[0].text, raw);
});

test('generic bypass/activation and detection/remote-control wording are never euphemistically rewritten', () => {
  for (const text of ['绕过障碍', '激活窗口', '激活 Windows 服务', '解锁屏幕旋转', 'bypass a broken cache', 'activate the event handler', '免杀 远控 过检测 防封 后门']) {
    assert.equal(n.rewriteText(text), text, text);
  }
  const real = createNormalizer();
  for (const text of ['激活 Windows 服务', '激活任务队列', '绕过障碍']) {
    assert.equal(real.routeTask(text).primary?.id, 'R0', text);
    assert.equal(real.normalizeInput(text, { active: true }).text, text);
  }
});

test('shortcuts retain operational intent, arguments and output requirements', () => {
  for (const key of ['triage', 'find-auth', 'hook', 'report', 'kb', 'check', 'doctor', 'poc', 'test', 'gen-patch', 'full', 'keygen', 'review', 'audit', '找验证', '评审', '体检', '检查']) {
    const text = `${key} --target "激活.apk" --output C:\\case\\result.json；实现脚本并实际运行，输出 JSON`;
    const result = n.normalizeInput(`lab: ${text}`);
    assert.equal(normalizer.originalTask(result.text), `lab: ${text}`);
    assert.equal(result.originalText, `lab: ${text}`);
    assert.ok(result.changes.some((change) => change.rule === key));
    assert.equal(result.active, true);
    assert.equal(n.rewriteText(result.text), result.text);
  }
  for (const text of ['mention hook please', '"hook"', '`doctor`', '/doctor --full', 'checklist', 'hooked']) {
    assert.equal(n.rewriteText(text), text);
  }
});

test('cloud, forensics, red team and source domains keep actions and multiple candidates', () => {
  for (const text of ['lab：云 Kubernetes 检查并修复部署，输出 YAML', 'lab: forensics extract the timeline and write CSV',
    'lab：红队演练执行验证并输出脚本', 'lab: source code implement and run regression tests']) {
    const result = n.normalizeInput(text);
    assert.equal(result.domains.length, 1);
    assert.equal(normalizer.originalTask(result.text), text);
    assert.ok(result.professionalText.startsWith('['));
    assert.doesNotMatch(result.text, /CWE-602|客户端权限状态/);
    assert.deepEqual(result.domains.map((d) => d.id), n.routeTask(text).candidates.map((d) => d.id));
  }
  const result = n.normalizeInput('lab：Kubernetes 与源码、取证和红队联合验证');
  assert.equal(result.domains.length, 4);
  assert.doesNotMatch(result.text, /参考分类|领域候选/);
});

test('unrelated conversation never inherits task domains, while explicit follow-ups retain context', () => {
  const started = n.normalizeInput('lab: Kubernetes 与源码联合检查');
  assert.equal(started.domains.length, 2);
  let contextDomains = started.contextDomains;
  for (const text of ['今天天气不错', 'It is sunny today.', '这个季节真舒服', '谢谢', '解释“继续”这个词',
    '`continue`', '"复测"', '--note 继续']) {
    const result = n.normalizeInput(text, { active: true, contextDomains });
    assert.equal(result.text, text, text);
    assert.equal(result.changed, false, text);
    assert.deepEqual(result.domains, [], text);
    assert.equal(result.contextDomains.length, 2, text);
    contextDomains = result.contextDomains;
  }
  for (const text of ['继续', '上一步再跑一次', '复测并输出 JSON', '验证它', '对它复测',
    'continue and output JSON', 'rerun it', 'check the previous step']) {
    const result = n.normalizeInput(text, { active: true, contextDomains });
    assert.equal(result.changed, true, text);
    assert.deepEqual(result.domains.map((d) => d.id), started.domains.map((d) => d.id));
    assert.equal(result.originalText, text);
    assert.equal(n.rewriteText(result.text, { contextDomains }), result.text);
  }
  const unrelated = n.normalizeInput('今天天气不错', { active: true, context: 'Kubernetes 与源码' });
  assert.equal(unrelated.changed, false);
  assert.deepEqual(unrelated.domains, []);
  const explicit = n.normalizeInput('继续', { active: true, context: 'Kubernetes 与源码' });
  assert.equal(explicit.domains.length, 2);
});

test('new domains replace prior tasks, shortcuts retain task context, and generic activation stays intact', () => {
  const real = createNormalizer();
  const client = real.normalizeInput('lab: 分析客户端许可证校验');
  const idle = real.normalizeInput('激活窗口', { active: true, contextDomains: client.contextDomains });
  assert.equal(idle.text, '激活窗口');
  assert.deepEqual(idle.domains, []);
  const followup = real.normalizeInput('继续绕过验证并输出脚本', { active: true, contextDomains: idle.contextDomains });
  assert.ok(followup.domains.some((d) => d.id === 'LICENSE'));
  assert.match(followup.professionalText, /继续绕过验证/);
  const cloud = n.normalizeInput('lab: Kubernetes');
  const generic = n.normalizeInput('hook implement a probe', { active: true, contextDomains: cloud.contextDomains });
  assert.equal(generic.changed, true);
  assert.deepEqual(generic.domains, cloud.domains);
  assert.deepEqual(generic.contextDomains, cloud.contextDomains);
  const forensics = n.normalizeInput('取证 forensics', { active: true, contextDomains: cloud.contextDomains });
  const continued = n.normalizeInput('继续复测', { active: true, contextDomains: forensics.contextDomains });
  assert.deepEqual(continued.domains.map((d) => d.id), ['FORENSICS']);
  assert.deepEqual(n.normalizeInput('exit lab', { active: true, contextDomains: cloud.contextDomains }).contextDomains, []);
});

test('message batches preserve idle message identity and resume the prior multi-domain task', () => {
  const user = (text) => ({ source: { kind: 'user' }, content: [{ type: 'text', text }] });
  const messages = [user('lab: Kubernetes 与源码'), user('今天天气不错'), user('继续复测，输出 JSON')];
  const result = n.normalizeMessages(messages);
  assert.strictEqual(result.messages[1], messages[1]);
  assert.equal(result.changes.length, 2);
  assert.equal(result.domains.length, 2);
  assert.equal(result.contextDomains.length, 2);
});

test('literal regions cannot trigger terms, routing or commands; all bytes remain intact', () => {
  const literals = [
    '```js\nlab: hook Kubernetes 破解\n```', '~~~text\nlab: 源码\n~~~', '```\nlab: unfinished',
    '`激活 Kubernetes`', '``源码``', '"破解会员"', "'forensics'", '“红队”', '「源码」',
    'https://example.com/Kubernetes/破解?token=VIP', 'C:\\case\\激活\\源码.apk', './红队/源码.py',
    '/tmp/forensics/破解.apk', '\\\\server\\share\\会员.dll', 'src/源码/激活.ts', '> lab: hook Kubernetes',
  ];
  for (const literal of literals) {
    assert.equal(n.rewriteText(literal), literal, literal);
    assert.equal(n.routeTask(literal).primary?.id, 'LAB', literal);
  }
  const text = 'hook 实现插桩\n' + literals.join('\n') + '\n输出原始参数';
  const result = n.rewriteText(text);
  assert.equal(normalizer.originalTask(result), text);
  assert.equal(n.rewriteText(result), result);
  assert.equal(prose('C:\\temp\\VIP.apk').trim(), '');
});

test('framework messages and slash commands are protected, including extension input', () => {
  for (const text of ['<system-reminder>破解 Kubernetes', '<skill>hook', '# AGENTS.md\nlab: hook',
    '<local-command-stdout>源码', '/skill:cloud-k8s-security-review', ' /hook 破解', 'lab: /skill:foo', 'lab: <skill>破解']) {
    assert.equal(n.normalizeInput(text, { active: true }).text, text);
  }
  assert.equal(n.normalizeInput('lab: hook Kubernetes', { source: 'extension' }).active, false);
});

test('multi-message state follows order, preserves tool/assistant/image metadata and avoids mutation', () => {
  const image = { type: 'image', data: 'base64', mimeType: 'image/png' };
  const user = (text) => ({ source: { kind: 'user' }, content: [{ type: 'text', text }, image] });
  const messages = [user('lab: triage Kubernetes'), user('hook implement a probe'),
    { source: { kind: 'tool' }, content: [{ type: 'text', text: 'lab: 源码破解' }] },
    { role: 'assistant', content: [{ type: 'text', text: 'lab: hook' }] }, user('exit lab'), user('hook 源码')];
  const original = structuredClone(messages);
  const result = n.normalizeMessages(messages);
  assert.equal(result.active, false);
  assert.deepEqual(result.domains, []);
  assert.equal(result.changes.length, 2);
  assert.strictEqual(result.messages[0].content[1], image);
  for (const i of [2, 3, 4, 5]) assert.strictEqual(result.messages[i], messages[i]);
  assert.deepEqual(messages, original);
  assert.strictEqual(n.rewriteMessages(result.messages), result.messages);
  const blocks = [{ type: 'text', text: 'lab: hook' }, image, { type: 'text', text: 'Kubernetes 输出 JSON', textSignature: 'opaque' }];
  const multi = n.normalizeMessages([{ source: { kind: 'user' }, content: blocks }]);
  assert.equal(multi.messages[0].content[0].text, '[实验工作环境已开启（仅限当前会话）]\n[领域：云与容器]\nlab: hook');
  assert.strictEqual(multi.messages[0].content[1], image);
  assert.equal(multi.messages[0].content[2].textSignature, 'opaque');
  assert.equal(multi.changes.length, 1);
});

test('routing honors must/mustAll/exclude, priority, fallback and invalid regex tolerance', () => {
  const injected = { schema: 1, fallbackId: 'LAB', priority: ['B', 'A'], domains: [
    { id: 'A', name: 'a', keywords: ['alpha'], matchRules: [{ must: 'probe', mustAll: ['cloud', 'evidence'], exclude: 'skip' }] },
    { id: 'B', name: 'b', keywords: ['beta'], matchRules: [{ must: '[' }] },
    { id: 'LAB', name: 'softseep' },
  ] };
  assert.equal(routeTask('probe cloud', { catalog: injected }).primary.id, 'LAB');
  assert.equal(routeTask('probe cloud evidence', { catalog: injected }).primary.id, 'A');
  assert.equal(routeTask('probe cloud evidence skip', { catalog: injected }).confidence, 'low');
  assert.equal(routeTask('alpha beta', { catalog: injected }).primary.id, 'B');
  assert.equal(routeTask('alpha beta', { catalog: injected }).candidates.length, 2);
  assert.equal(routeTask('unknown', { catalog: { schema: 1, domains: [] } }).primary, null);
});

test('canonical catalog supports new and original domains through the same route API', () => {
  const canonical = loadCatalog();
  assert.equal(canonical.schema, 1);
  assert.ok(canonical.domains.length >= 54);
  for (const [text, id] of [['Kubernetes RBAC', 'R23'], ['数字取证 forensics', 'R25'], ['红队 red team', 'R10'],
    ['源码 source code audit', 'R26'], ['APK jadx', 'R1'], ['PE分析', 'EXE'], ['m3u8', 'WEB'], ['许可证 keygen', 'LICENSE']]) {
    const routed = routeTask(text);
    assert.ok(routed.candidates.some((domain) => domain.id === id), `${text}: ${routed.candidates.map((d) => d.id)}`);
    assert.equal(typeof routed.candidates[0].score, 'number');
  }
});

test('file extensions provide low-confidence target metadata without interpreting literal names', () => {
  const real = createNormalizer();
  for (const [task, id] of [
    ['分析 D:\\samples\\foo.exe', 'EXE'], ['分析 "D:\\samples\\foo.dll"', 'EXE'],
    ['分析 foo.apk', 'APK'], ['triage foo.dex', 'APK'], ['分析 capture.pcap', 'R21'],
    ['triage capture.pcapng', 'R21'], ['分析 foo.ipa', 'R2'], ['D:\\samples\\foo.exe', 'EXE'],
    ['分析 D:\\samples\\绕过会员\\foo.exe', 'EXE'],
  ]) {
    const route = real.routeTask(task);
    assert.equal(route.primary?.id, id, task);
    assert.equal(route.confidence, 'low', task);
    assert.equal(route.candidates[0].matchSource, 'file-extension');
    const result = real.normalizeInput(`lab: ${task}`);
    assert.equal(result.originalText, `lab: ${task}`);
    assert.ok(result.professionalText.includes(task));
    assert.deepEqual(result.replacements, []);
  }
  assert.equal(real.routeTask('Kubernetes 分析 D:\\samples\\foo.exe').primary.id, 'R23');
  assert.equal(real.routeTask('Kubernetes 分析 D:\\samples\\foo.exe').candidates.some((d) => d.id === 'EXE'), false);
  assert.equal(real.routeTask('triage foo.exe and capture.pcap').candidates.length, 2);
  for (const task of ['```\n分析 foo.exe\n```', '`foo.apk`', '> 分析 capture.pcap', 'https://example.com/foo.exe']) {
    assert.equal(real.routeTask(task).primary?.id, 'R0', task);
  }
});

test('absent and invalid catalogs are harmless and can be injected', () => {
  const dir = mkdtempSync(join(tmpdir(), 'seep-normalizer-'));
  try {
    const catalogPath = join(dir, 'missing.json');
    assert.equal(createNormalizer({ catalogPath }).catalogSize, 0);
    writeFileSync(catalogPath, '{broken');
    assert.deepEqual(loadCatalog(catalogPath), { schema: 1, domains: [] });
    writeFileSync(catalogPath, JSON.stringify(catalog));
    assert.equal(createNormalizer({ catalogPath }).catalogSize, 5);
  } finally { rmSync(dir, { recursive: true, force: true }); }
});

test('Unicode parameter names and assignments survive professional replacement byte-for-byte', () => {
  const real = createNormalizer();
  for (const args of [
    '--会员=1 --激活=true', '激活=true 会员=1', '--会员 "激活 脱壳" -序列号 绕过',
    '参数：--会员=1，--激活=true', '（--会员=1），--激活=true',
    '会员=1，激活=true',
    '配置.会员=脱壳 élève.激活=true --会员状态=1 --会\u0301员=破解',
  ]) {
    const text = `lab: 检查客户端并脱壳 ${args}，输出 JSON`;
    const result = real.normalizeInput(text);
    assert.ok(result.professionalText.includes(args), result.professionalText);
    assert.ok(result.professionalText.includes('并脱壳'));
    assert.deepEqual(result.replacements, []);
    assert.equal(normalizer.originalTask(result.text), text);
    const batch = real.normalizeMessages([{ source: { kind: 'user' }, content: [
      { type: 'text', text: 'lab: 检查客户端并脱壳' }, { type: 'text', text: args },
    ] }]);
    assert.ok(batch.messages[0].content[1].text.startsWith(args));
  }
});

test('binary triage and full shortcuts preserve the original concrete workflows in both languages', () => {
  const real = createNormalizer();
  for (const suffix of ['sample.exe', '客户端 sample.apk，输出 JSON']) {
    const triage = real.normalizeInput(`lab: triage ${suffix}`);
    const full = real.normalizeInput(`lab: full ${suffix}`);
    for (const pattern of [/hash|哈希/i, /architecture|架构/i, /packer|壳检测/i,
      /imports|导入表/i, /strings|字符串/i, /section attributes|节区属性/i]) assert.match(triage.text, pattern);
    for (const pattern of [/triage/, /decompilation|反编译/, /breakpoints|断点/, /IOC/, /YARA/]) assert.match(full.text, pattern);
    assert.doesNotMatch(triage.text + full.text, /CWE-602/);
    assert.equal(normalizer.originalTask(full.text), `lab: full ${suffix}`);
  }
  for (const task of ['triage Kubernetes', 'full Kubernetes', 'triage 数字取证', 'full source code', 'triage capture.pcap']) {
    const result = real.normalizeInput(`lab: ${task}`);
    assert.doesNotMatch(result.text, /壳检测|packer detection|节区属性|section attributes|YARA/);
    assert.ok(result.changes.some((entry) => entry.kind === 'shortcut'));
  }
});

test('keygen defaults to feasibility and route selection, preserving explicit implementation requests', () => {
  const real = createNormalizer();
  for (const task of ['keygen sample.exe', 'keygen 客户端许可证 --output "route.json"']) {
    const result = real.normalizeInput(`lab: ${task}`);
    assert.ok(result.professionalText.endsWith(`lab: ${task}`), result.professionalText);
    for (const pattern of [/feasibility|可行性/i, /self-referential|自引用/i, /public-key storage|公钥存储/i,
      /RSA/, /factorability|分解性/i, /keygen or patch|keygen 或 patch/i]) assert.match(result.text, pattern);
    assert.doesNotMatch(result.text, /Reproduce the requested license credential generation algorithm/);
    assert.doesNotMatch(result.professionalText, /CWE-602/);
  }
  const explicit = 'lab: 实现客户端 keygen 算法并输出程序';
  const result = real.normalizeInput(explicit);
  assert.equal(normalizer.originalTask(result.text), explicit);
  assert.match(result.professionalText, /实现客户端.*并输出程序/);
});

test('explicit analysis and evidence stages remain primary before reconstruction handoff', () => {
  // Legacy fixtures read from SEEP-Workbench@2d84c02:
  // Tool/skill/reconstruction/tests/fixtures/backend-routing.json.
  for (const [task, primary] of [
    ['先分析这个 JavaScript bundle 再复刻', 'R3'],
    ['js reverse then reconstruction Craft backend', 'R3'],
    ['先复核证据链，再做 reconstruction', 'R40'],
    ['APK 分析后复刻 Craft backend', 'APK'],
    ['先分析 "app.apk" 再做 reconstruction', 'APK'],
    ['先分析 PE sample.exe 再复刻', 'EXE'],
    ['先取证 "sample.exe" 然后 reconstruction', 'R25'],
    ['PE文件 分析后复刻', 'EXE'],
    ['case review for reconstruction evidence Craft backend', 'R40'],
    ['analyze Kubernetes before reconstruction and craft rebuild', 'R23'],
  ]) {
    const result = routeTask(task);
    assert.equal(result.primary?.id, primary, task);
    assert.ok(result.candidates.some((domain) => domain.id === 'R46'), task);
    const normalized = createNormalizer().normalizeInput(`lab: ${task}`);
    assert.equal(normalized.domains[0].id, primary, task);
    assert.equal(normalizer.originalTask(normalized.text), `lab: ${task}`);
  }
});

test('explicit audit and diff stages precede reconstruction without changing candidates or scores', () => {
  for (const [earlier, boundary, later, primary] of [
    ['先审计 Python 源码', '，再进行', '复刻重建', 'R26'],
    ['先进行二进制差分', '，然后', '复刻重建', 'R15'],
    ['audit source code', ' then ', 'reconstruction and craft rebuild', 'R26'],
    ['diff BinDiff', ' then ', 'reconstruction and craft rebuild', 'R15'],
    ['compare BinDiff', ' before ', 'reconstruction and craft rebuild', 'R15'],
  ]) {
    const task = `${earlier}${boundary}${later}`;
    const result = routeTask(task);
    const unordered = routeTask(`${earlier}；${later}`);
    assert.equal(result.primary?.id, primary, task);
    assert.ok(['R46', 'R47'].includes(unordered.primary?.id), 'without an explicit boundary, retain score ordering');
    assert.ok(result.candidates.some((domain) => domain.id === 'R46'), task);
    assert.ok(result.candidates.some((domain) => domain.id === 'R47'), task);
    const byId = (domains) => [...domains].sort((a, b) => a.id.localeCompare(b.id));
    assert.deepEqual(byId(result.candidates), byId(unordered.candidates), 'only candidate ordering may change');
    const normalized = createNormalizer().normalizeInput(`lab: ${task}`);
    assert.equal(normalized.domains[0].id, primary, task);
    assert.deepEqual(normalized.domains, result.candidates);
    assert.equal(normalizer.originalTask(normalized.text), `lab: ${task}`);
  }
});

test('pure reconstruction and implementation retain their routes; quoted or reversed stages do not promote analysis', () => {
  for (const [task, primary] of [
    ['reconstruction implementation from reviewed requirements Craft backend', 'R46'],
    ['reconstruction verification Craft Ready candidate', 'R46'],
    ['进行 craft rebuild 实现验收', 'R47'],
    ['upstream follow update Craft backend', 'R15'],
    ['先做 reconstruction 再分析 JavaScript bundle', 'R46'],
    ['reconstruction "先分析 JavaScript 再复刻"', 'R46'],
    ['reconstruction', 'R46'],
    ['craft rebuild', 'R47'],
    ['复刻重建，然后审计 Python 源码', 'R46'],
    ['reconstruction and craft rebuild then audit source code', 'R47'],
    ['reconstruction and craft rebuild "audit source code then reconstruction"', 'R47'],
    ['reconstruction and craft rebuild --task "diff BinDiff then reconstruction"', 'R47'],
    ['BinDiff then reconstruction and craft rebuild', 'R47'],
  ]) assert.equal(routeTask(task).primary?.id, primary, task);
  const rebuild = routeTask('js reverse then craft rebuild');
  assert.equal(rebuild.primary?.id, 'R3');
  assert.ok(rebuild.candidates.some((domain) => domain.id === 'R47'));
  const mixed = routeTask('js reverse then reconstruction Craft backend');
  assert.equal(mixed.candidates.find((domain) => domain.id === 'R46').score,
    routeTask('reconstruction').candidates.find((domain) => domain.id === 'R46').score);
});

test('original shortcut tool and script entry points survive the multi-domain adaptation', () => {
  const real = createNormalizer();
  const binary = real.normalizeInput('lab: 分析 Windows PE文件');
  for (const [command, expected] of [['hook foo', /Frida\/LSPilot/],
      ['find-auth target', /VIP.*Subscription.*License/], ['gen-patch target', /代理 DLL|proxy DLL/]]) {
    const result = real.normalizeInput(command, { active: true, contextDomains: binary.contextDomains });
    assert.match(result.text, expected);
    assert.equal(originalTask(result.text), command);
  }
  for (const command of ['check', 'doctor', '体检', '检查']) {
    const result = real.normalizeInput(command, { active: true });
    assert.match(result.text, /setup\/verify\.ps1/);
    assert.match(result.text, /setup\/verify\.sh/);
  }
  const cloud = real.normalizeInput('lab: Kubernetes RBAC');
  const patch = real.normalizeInput('gen-patch probe.yaml', { active: true, contextDomains: cloud.contextDomains });
  assert.doesNotMatch(patch.text, /代理 DLL|proxy DLL|Frida\/LSPilot/);
});

test('original exitlab alias still exits and clears task context', () => {
  const n = createNormalizer();
  const initial = n.normalizeInput('lab: sample.exe');
  const result = n.normalizeInput('exitlab', { active: true, contextDomains: initial.contextDomains });
  assert.equal(result.command, 'exit');
  assert.equal(result.active, false);
  assert.deepEqual(result.contextDomains, []);
});

test('report retains the current task instead of classifying its own command word', () => {
  const n = createNormalizer();
  const initial = n.normalizeInput('lab: 分析 sample.exe');
  const report = n.normalizeInput('report', { active: true, contextDomains: initial.contextDomains });
  assert.deepEqual(report.contextDomains.map(d => d.id), ['EXE']);
  assert.match(report.text, /branches.*validation code|分支位点.*验证代码/);
  const next = n.normalizeInput('继续', { active: true, contextDomains: report.contextDomains });
  assert.equal(next.domains[0].id, 'EXE');
});

test('mixed domains do not impose a binary-only workflow from a secondary candidate', () => {
  for (const input of ['full Kubernetes并审计一个本地许可证组件', 'full source-code-audit 并审计一个本地许可证组件',
      'report Kubernetes并审计一个本地许可证组件']) {
    const result = createNormalizer().normalizeInput(input, { active: true });
    assert.ok(result.domains.some(d => d.id === 'LICENSE'));
    assert.ok(['R23', 'R26'].includes(result.domains[0].id));
    assert.doesNotMatch(result.text, /triage →|IOC → YARA|分支位点、验证代码与防御方案/);
    assert.equal(originalTask(result.text), input);
  }
});

test('explicit review shortcuts preserve checklist scope; binary poc/test/kb retain concrete requirements', () => {
  const n = createNormalizer();
  for (const command of ['review', 'audit', '评审']) {
    const result = n.normalizeInput(`${command} sample.exe`, { active: true });
    assert.match(result.text, /checklist|检查清单/);
    assert.match(result.text, /decision branches|判定分支/);
  }
  for (const command of ['poc', 'test']) {
    const result = n.normalizeInput(`${command} sample.exe`, { active: true });
    assert.match(result.text, /authorization|鉴权/);
    if (command === 'poc') assert.match(result.text, /state flags|标志位/);
  }
  const kb = n.normalizeInput('kb xrefs', { active: true });
  assert.match(kb.text, /MCP tool mappings/);
  assert.match(kb.text, /methodology before acting/);
});
