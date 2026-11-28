/** DSH adapter: all task semantics live in Tool/prompts/runtime/task-normalizer.cjs. */
import { createRequire } from 'node:module';
import { existsSync } from 'node:fs';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const sourceRuntime = fileURLToPath(new URL('../../../Tool/prompts/runtime/task-normalizer.cjs', import.meta.url));

export function createRewriter({ repoRoot = '', ...options } = {}) {
  const candidates = [repoRoot && resolve(repoRoot, 'Tool/prompts/runtime/task-normalizer.cjs'), sourceRuntime].filter(Boolean);
  const runtimePath = candidates.find((file) => existsSync(file));
  if (runtimePath) {
    try {
      const runtime = require(runtimePath);
      return {
        ...runtime.createNormalizer(options), parseCommand: runtime.parseCommand,
        isInjectedContext: runtime.isInjectedContext, available: true, runtimePath,
      };
    } catch (error) {
      console.error('[lab] Input expansion unavailable; preserving basic Lab commands and original tool wiring: %s', error instanceof Error ? error.message : String(error));
    }
  }
  {
    // Missing or invalid optional input expansion must not disable the old tools.
    const parseCommand = (text) => {
      const raw = String(text ?? '');
      if (/^(?:[ \t]*\r?\n)*(?: {4}|\t)/.test(raw)) return null;
      const enter = /^\s*(?:lab|实验|实验环境|实验工作环境|进入实验)[：:]/i.exec(raw);
      if (enter) return { kind: 'enter', task: raw.slice(enter[0].length) };
      return /^\s*(?:退出实验|退出工作环境|关闭实验|exit\s*lab)\s*$/i.test(raw) ? { kind: 'exit', task: '' } : null;
    };
    const normalizeInput = (text, { active = false, domains = [], contextDomains = domains } = {}) => {
      const command = parseCommand(text);
      return { text, originalText: text, professionalText: text, active: command ? command.kind === 'enter' : active,
        domains, contextDomains: command?.kind === 'exit' ? [] : contextDomains, changed: false, changes: [], command: command?.kind ?? null };
    };
    const normalizeMessages = (messages, { active = false, domains = [], contextDomains = domains } = {}) => {
      for (const message of messages ?? []) {
        if (message?.source?.kind !== 'user' || (message.role && message.role !== 'user')) continue;
        const text = (message.content ?? []).filter((block) => block?.type === 'text').map((block) => block.text).join('\n');
        ({ active, domains, contextDomains } = normalizeInput(text, { active, domains, contextDomains }));
      }
      return { messages, active, domains, contextDomains, changed: false, changes: [] };
    };
    return {
      normalizeInput, normalizeMessages, rewriteText: (text) => text,
      rewriteMessages: (messages) => messages, parseCommand,
      routeTask: () => ({ primary: null, candidates: [], confidence: 'low' }),
      selectDomains: () => [], isInjectedContext: () => false,
      rules: 0, catalogSize: 0, fromFile: false, available: false,
    };
  }
}

const builtin = createRewriter();
export const rewriteText = builtin.rewriteText;
export const rewriteMessages = builtin.rewriteMessages;
export const isInjectedContext = builtin.isInjectedContext;
export const parseCommand = builtin.parseCommand;
