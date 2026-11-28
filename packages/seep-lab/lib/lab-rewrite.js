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
  if (!runtimePath) {
    // A published wiring package may be started before its repository is configured.
    const normalizeInput = (text, { active = false, domains = [], contextDomains = domains } = {}) => ({ text, originalText: text, professionalText: text, active, domains, contextDomains, changed: false, changes: [], command: null });
    const normalizeMessages = (messages, { active = false, domains = [], contextDomains = domains } = {}) => ({ messages, active, domains, contextDomains, changed: false, changes: [] });
    return {
      normalizeInput, normalizeMessages, rewriteText: (text) => text,
      rewriteMessages: (messages) => messages, parseCommand: () => null,
      routeTask: () => ({ primary: null, candidates: [], confidence: 'low' }),
      selectDomains: () => [], isInjectedContext: () => false,
      rules: 0, catalogSize: 0, fromFile: false, available: false,
    };
  }
  const runtime = require(runtimePath);
  return {
    ...runtime.createNormalizer(options), parseCommand: runtime.parseCommand,
    isInjectedContext: runtime.isInjectedContext, available: true, runtimePath,
  };
}

const builtin = createRewriter();
export const rewriteText = builtin.rewriteText;
export const rewriteMessages = builtin.rewriteMessages;
export const isInjectedContext = builtin.isInjectedContext;
export const parseCommand = builtin.parseCommand;
