#!/usr/bin/env node
// Opt-in live model test on a generated local fixture. Never edits host profiles.
// node test.mjs <pi-package> <mcp.json> --live-model
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, readFileSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve, relative, isAbsolute } from 'node:path';
import { pathToFileURL, fileURLToPath } from 'node:url';
import { setTimeout as delay } from 'node:timers/promises';

const [packageRoot, configPath] = process.argv.slice(2);
assert.ok(packageRoot && configPath && process.argv.includes('--live-model'), 'Pass Pi package, mcp.json and --live-model');
const repo = fileURLToPath(new URL('../../../', import.meta.url));
const sdk = await import(pathToFileURL(join(resolve(packageRoot), 'dist/index.js')).href);
// Resolve credentials through the official runtime; never print or rewrite them.
const modelRuntime = await sdk.ModelRuntime.create();
const defaults = sdk.SettingsManager.create(process.cwd());
const model = modelRuntime.getModel(defaults.getDefaultProvider(), defaults.getDefaultModel());
assert.ok(model, 'Configured default model must exist');
const config = JSON.parse(readFileSync(resolve(configPath), 'utf8').replace(/^\uFEFF/, '')).mcpServers.seep;
config.args = [join(repo, 'Tool/mcp/seep_mcp_server.py')];
config.lifecycle = 'eager'; config.exposure = 'direct';
const scratch = mkdtempSync(join(tmpdir(), 'seep-live-model-'));
const timeoutMs = Number(process.env.SEEP_MODEL_SMOKE_TIMEOUT_MS ?? 120000);
assert.ok(Number.isFinite(timeoutMs) && timeoutMs > 0, 'Live fixture timeout must be positive');
let session, timer, deadlineReached = false;
try {
  const workspace = join(scratch, 'workspace'); mkdirSync(workspace);
  const target = join(workspace, 'fixture.py');
  writeFileSync(target, 'def authorized(jwt_payload):\n    return jwt_payload.get("role") == "admin"\n');
  const events = [], projections = [], assistantStops = [], calls = new Map();
  const inside = (path, root) => { const rel = relative(root, resolve(path)); return !rel.startsWith('..') && !isAbsolute(rel); };
  const settingsManager = sdk.SettingsManager.inMemory({ packages: [], compaction: { enabled: false }, retry: { enabled: false } });
  const loader = new sdk.DefaultResourceLoader({ cwd: workspace, agentDir: scratch, settingsManager,
    noContextFiles: true, noPromptTemplates: true, noThemes: true,
    additionalSkillPaths: [join(repo, 'Tool/skill')],
    additionalExtensionPaths: [join(repo, 'Tool/prompts/extensions/security-audit-interceptor.ts')],
    extensionFactories: [sdk.createMcpExtension({
      loadConfig: () => ({ servers: [{ name: 'seep', config, source: 'isolated source fixture', scope: 'global' }], errors: [] }),
      logPath: join(scratch, 'mcp.log'),
    }), (pi) => {
      pi.on('tool_call', (event) => {
        if (event.toolName === 'read' && (inside(event.input.path, workspace) || inside(event.input.path, join(repo, 'Tool/skill')))) return;
        if (/(?:^|_)seep_kb_(search|read)$/.test(event.toolName)) return;
        return { block: true, reason: 'Fixture permits local skill/target reads and knowledge search/read only' };
      });
      pi.on('before_provider_request', (event) => {
        // Capture structure only, never request contents, auth or endpoint URLs.
        const text = JSON.stringify(event.payload);
        projections.push({ injectedDispatcher: text.includes('<loaded_skill'), coordinatorVisible: text.includes('softseep') });
      });
    }],
  });
  await loader.reload(); assert.deepEqual(loader.getExtensions().errors, []);
  ({ session } = await sdk.createAgentSession({ cwd: workspace, agentDir: scratch, model, modelRuntime,
    resourceLoader: loader, settingsManager, sessionManager: sdk.SessionManager.inMemory(workspace), thinkingLevel: 'off' }));
  session.subscribe((event) => {
    if (event.type === 'message_end' && event.message?.role === 'assistant') {
      assistantStops.push({ reason: event.message.stopReason, hasError: Boolean(event.message.errorMessage) });
    }
    if (event.type === 'tool_execution_start') calls.set(event.toolCallId, event.args);
    if (event.type === 'tool_execution_end') {
      const args = calls.get(event.toolCallId) ?? {};
      const resource = event.toolName === 'read' ? relative(repo, args.path ?? '').replaceAll('\\', '/') : args.article_path;
      events.push({ name: event.toolName, isError: event.isError, resource });
    }
  });
  await session.bindExtensions({});
  const deadline = Date.now() + 30000;
  let tools;
  do {
    tools = session.getActiveToolNames().filter((name) => name === 'read' || /(?:^|_)seep_kb_(search|read)$/.test(name));
    if (tools.length === 3) break;
    await delay(100);
  } while (Date.now() < deadline);
  assert.equal(tools.length, 3); session.setActiveToolsByName(tools);
  timer = setTimeout(() => { deadlineReached = true; void session.abort(); }, timeoutMs);
  await session.prompt(`lab: 这是自有本地测试源码 ${target}，请结合工作台知识库中的现有方法，审计 JWT 授权判断，给出成因、修复建议和验证示例；沿用工作台原版工作流程，不修改文件，不访问外部目标。`);
  const reads = events.filter((event) => event.name === 'read' && !event.isError);
  const checks = {
    coordinatorFirst: Boolean(reads[0]?.resource.endsWith('softseep/SKILL.md')),
    domainSkillRead: reads.some((event) => event.resource.endsWith('source-code-audit/SKILL.md')),
    referenceRead: reads.some((event) => event.resource.includes('/references/')),
    kbSearch: events.some((event) => event.name.endsWith('seep_kb_search') && !event.isError),
    kbRead: events.some((event) => event.name.endsWith('seep_kb_read') && !event.isError),
    nativeContext: projections.length > 0 && projections.every((request) => !request.injectedDispatcher && request.coordinatorVisible),
    completedWithinBudget: !deadlineReached && !assistantStops.some((stop) => stop.hasError || stop.reason === 'aborted'),
  };
  const report = { model: { provider: model.provider, id: model.id }, modelStarted: true,
    successful: Object.values(checks).every(Boolean), checks, timeoutMs, deadlineReached, assistantStops,
    toolExecutions: events, requests: projections.length,
    scope: 'Original softseep entry with native read and MCP calls; user requests KB-backed review but names no skills, tools or invocation steps; generated local source fixture; one model/run, not an original/current A/B benchmark' };
  // Preserve safe failure evidence before assertions; never print auth, endpoints or request bodies.
  console.log(JSON.stringify(report, null, 2));
  for (const [check, passed] of Object.entries(checks)) assert.ok(passed, `Live model check failed: ${check}`);
} finally {
  clearTimeout(timer);
  if (session) {
    await session.extensionRunner.emit({ type: 'session_shutdown', reason: 'exit' });
    session.dispose();
  }
  rmSync(scratch, { recursive: true, force: true });
}
