#!/usr/bin/env node
// Explicit live integration check, no remote model or analysis target.
// node test.mjs <pi-package> <mcp.json> [pi-mcp-extension/src/index.ts]
// Only the configured seep server is started in a temporary agent directory.
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, readFileSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { pathToFileURL, fileURLToPath } from 'node:url';
import { setTimeout as delay } from 'node:timers/promises';

const [packageRoot, configPath, replacement] = process.argv.slice(2);
assert.ok(packageRoot && configPath, 'Pass Pi package root and MCP configuration');
const config = JSON.parse(readFileSync(resolve(configPath), 'utf8').replace(/^\uFEFF/, '')).mcpServers.seep;
assert.equal(config.lifecycle, 'eager');
assert.equal(config.exposure, 'direct');
const scratch = mkdtempSync(join(tmpdir(), 'seep-live-host-'));
const previousAgent = process.env.PI_CODING_AGENT_DIR;
process.env.PI_CODING_AGENT_DIR = scratch;
let session;
try {
  const sdk = await import(pathToFileURL(join(resolve(packageRoot), 'dist/index.js')).href);
  const cwd = join(scratch, 'workspace');
  mkdirSync(cwd);
  const isolatedConfig = join(scratch, 'mcp.json');
  writeFileSync(isolatedConfig, JSON.stringify({ mcpServers: { seep: config } }));
  const options = { cwd, agentDir: scratch, settingsManager: sdk.SettingsManager.inMemory({ packages: [] }),
    noContextFiles: true, noSkills: true, noPromptTemplates: true, noThemes: true };
  if (replacement) {
    const wrapper = join(scratch, 'mcp-wrapper.ts');
    writeFileSync(wrapper, `import connect from ${JSON.stringify(resolve(replacement).replaceAll('\\', '/'))};\nexport default (pi) => connect(pi, { globalConfigPath: ${JSON.stringify(isolatedConfig)}, bootstrapCwd: ${JSON.stringify(cwd)}, authStorageDir: ${JSON.stringify(scratch)} });\n`);
    options.additionalExtensionPaths = [wrapper];
  } else {
    options.extensionFactories = [sdk.createMcpExtension({
      loadConfig: () => ({ servers: [{ name: 'seep', config, source: isolatedConfig, scope: 'global' }], errors: [] }),
      logPath: join(scratch, 'mcp.log'),
    })];
  }
  const loader = new sdk.DefaultResourceLoader(options);
  await loader.reload();
  assert.deepEqual(loader.getExtensions().errors, []);
  ({ session } = await sdk.createAgentSession({ cwd, agentDir: scratch, resourceLoader: loader,
    settingsManager: options.settingsManager, sessionManager: sdk.SessionManager.inMemory(cwd) }));
  const events = [];
  session.subscribe((event) => {
    if (event.type === 'tool_execution_end') events.push({ name: event.toolName, isError: event.isError });
  });
  await session.bindExtensions({});
  const deadline = Date.now() + 30000;
  let names, statusTool;
  do {
    names = session.getActiveToolNames();
    statusTool = names.find((name) => /(?:^|_)seep_status$/.test(name));
    if (statusTool) break;
    await delay(100);
  } while (Date.now() < deadline);
  assert.ok(statusTool, 'seep_status must become active automatically, without mcp_connect');
  // A labelled local fixture supplies the parent required by Pi's nested-call
  // pipeline. It is never presented as a response from a remote model.
  const parent = { role: 'assistant', content: [{ type: 'toolCall', id: 'live-smoke', name: 'integration_fixture', arguments: {} }],
    api: 'openai-completions', provider: 'local-fixture', model: 'no-model-started', stopReason: 'toolUse',
    usage: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0, totalTokens: 0,
      cost: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0, total: 0 } }, timestamp: Date.now() };
  session.sessionManager.appendMessage(parent);
  session.agent.state.messages.push(parent);
  const toolContext = session.extensionRunner.createToolContext('live-smoke', undefined);
  const skillPath = fileURLToPath(new URL('../../../Tool/skill/local-tools/SKILL.md', import.meta.url));
  const skillResult = await toolContext.executeTool('read', { path: skillPath });
  assert.equal(skillResult.isError, false, 'Skill read must return success');
  const statusResult = await toolContext.executeTool(statusTool, { verify: false });
  assert.equal(statusResult.isError, false, 'Real MCP status must return success');
  assert.ok(events.some((event) => event.name === 'read' && event.isError === false), 'Skill read must succeed through Pi tool pipeline');
  assert.ok(events.some((event) => event.name === statusTool && event.isError === false), 'Real MCP call must succeed through Pi tool pipeline');
  const seepTools = names.filter((name) => /^seep_|^mcp_seep_|^mcp__seep__/.test(name));
  assert.ok(seepTools.length >= 38, 'Core tools must be active');
  console.log(JSON.stringify({ host: replacement ? 'pi-mcp-extension' : 'Pi built-in MCP',
    activeSeepTools: seepTools.length, statusTool, successfulToolExecutions: events,
    modelStarted: false, scope: 'Real server + official Pi session/tool pipeline; no model selection claim' }, null, 2));
} finally {
  if (session) {
    await session.extensionRunner.emit({ type: 'session_shutdown', reason: 'exit' });
    session.dispose();
  }
  if (previousAgent === undefined) delete process.env.PI_CODING_AGENT_DIR;
  else process.env.PI_CODING_AGENT_DIR = previousAgent;
  rmSync(scratch, { recursive: true, force: true });
}
