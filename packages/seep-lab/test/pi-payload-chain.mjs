#!/usr/bin/env node
// Pure offline chain: official loader/runner + actual provider SDK serialization.
// No AgentSession or remote model; custom fetch captures the final HTTP body and
// returns fixture SSE locally. The fallback global fetch throws on any use.
// node packages/seep-lab/test/pi-payload-chain.mjs <pi-coding-agent-package-root>
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { findPackageJSON, syncBuiltinESMExports } from 'node:module';
import { dirname, join, resolve } from 'node:path';
import { tmpdir } from 'node:os';
import { fileURLToPath, pathToFileURL } from 'node:url';
import normalizer from '../../../Tool/prompts/runtime/task-normalizer.cjs';

export async function verifyPayloadChain({ packageRoot, loaded, workspace, discipline }) {
  const sdk = await import(pathToFileURL(join(resolve(packageRoot), 'dist/index.js')).href);
  const aiRoot = dirname(findPackageJSON('@earendil-works/pi-ai', pathToFileURL(join(resolve(packageRoot), 'dist/index.js'))));
  const ai = await import(pathToFileURL(join(aiRoot, 'dist/index.js')).href);
  const providers = {
    'openai-completions': (await import(pathToFileURL(join(aiRoot, 'dist/api/openai-completions.js')).href)).stream,
    'google-generative-ai': (await import(pathToFileURL(join(aiRoot, 'dist/api/google-generative-ai.js')).href)).stream,
  };
  const session = sdk.SessionManager.inMemory(workspace);
  const sent = [], errors = [], trace = [];
  // Synthetic declarations only: these fixtures are not registered MCP tools,
  // have no executors, and make no claim about model selection or MCP execution.
  const syntheticTools = [
    {
      name: 'seep_synthetic_schema_fixture',
      description: 'Synthetic Seep-prefixed schema delivery fixture; never executed.',
      parameters: {
        type: 'object',
        properties: {
          seep_fixture_input: { type: 'string', description: 'Synthetic Seep fixture input.' },
          limit: { type: 'integer', description: 'Synthetic result limit.', minimum: 1 },
        },
        required: ['seep_fixture_input'],
        additionalProperties: false,
      },
    },
    {
      name: 'user_mcp_synthetic_schema_fixture',
      description: 'Synthetic user-MCP-prefixed schema delivery fixture; never executed.',
      parameters: {
        type: 'object',
        properties: {
          user_fixture_key: { type: 'string', description: 'Synthetic user MCP fixture key.' },
          include_details: { type: 'boolean', description: 'Synthetic detail flag.' },
        },
        required: ['user_fixture_key'],
        additionalProperties: false,
      },
    },
  ];
  // Keep an independent expected snapshot so in-place hook mutations also fail.
  const expectedSyntheticTools = structuredClone(syntheticTools);
  let idle = true, model;
  let serialized = 0;
  const runner = new sdk.ExtensionRunner(loaded.extensions, loaded.runtime, workspace, session, {});
  runner.onError((error) => errors.push(error));
  runner.bindCore({
    sendUserMessage: (content) => sent.push(content),
    appendEntry: (type, data) => session.appendCustomEntry(type, data),
  }, {
    getModel: () => model, getScopedModels: () => [], isIdle: () => idle,
    isProjectTrusted: () => true, getSignal: () => undefined, abort: () => {},
    hasPendingMessages: () => false, shutdown: () => {}, getContextUsage: () => undefined,
    compact: () => {}, getSystemPrompt: () => 'Offline native prompt',
  });
  const native = 'Offline native prompt';
  const fixtureModel = (api) => ({ id: 'offline-serialization-fixture', name: 'Offline fixture',
    api, provider: api === 'openai-completions' ? 'openai' : 'google',
    baseUrl: 'https://offline.invalid', reasoning: false, input: ['text', 'image'],
    cost: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0 }, contextWindow: 8192, maxTokens: 1024 });
  const textOf = (content) => typeof content === 'string' ? content : content.filter((part) => part.type === 'text').map((part) => part.text).join('\n');
  const user = (text, images = []) => ({ role: 'user', content: [{ type: 'text', text }, ...images], timestamp: 1 });
  const input = async (text, images, source = 'interactive', streamingBehavior) => {
    trace.push('input');
    return runner.emitInput(text, images, source, streamingBehavior);
  };
  const reset = async (reason = 'startup') => {
    idle = true;
    sent.length = 0;
    await runner.emit({ type: 'session_start', reason });
  };
  const begin = async (text, { images, source = 'interactive', history = [] } = {}) => {
    const accepted = await input(text, images, source);
    assert.notEqual(accepted.action, 'handled');
    const actualText = accepted.action === 'transform' ? accepted.text : text;
    const actualImages = accepted.action === 'transform' ? accepted.images ?? images : images;
    idle = false;
    trace.push('before_agent_start');
    const before = await runner.emitBeforeAgentStart({ messageType: 'user', prompt: actualText, images: actualImages },
      { cwd: workspace, customPrompt: native, selectedTools: [], skills: [], contextFiles: [] });
    // before_agent_start's public forceSystemPrompt is fixed for this run. Use
    // Pi AI's public transcript builder to project it, without starting a model.
    const systemPrompt = before.systemPromptOptions.forceSystemPrompt ?? native;
    return { text: actualText, systemPrompt, messages: [...history, user(actualText, actualImages)] };
  };
  const settle = async () => {
    idle = true;
    await runner.emit({ type: 'agent_settled', aborted: false });
  };
  const deliver = async () => {
    assert.equal(sent.length, 1);
    const content = sent.shift();
    return begin(textOf(content), { images: Array.isArray(content) ? content.filter((part) => part.type === 'image') : [], source: 'extension' });
  };
  const wire = async (run) => {
    trace.push('context');
    const transcript = { messages: await runner.emitContext(ai.normalizeContext({
      systemPrompt: run.systemPrompt, messages: run.messages, tools: syntheticTools,
    }).messages) };
    const outputs = [];
    for (const api of ['openai-completions', 'google-generative-ai']) {
      model = fixtureModel(api);
      trace.push(`serialize:${api}`);
      let body, fetchCalls = 0, payloadCalls = 0;
      const result = await providers[api](model, transcript, {
        apiKey: 'offline-fixture', env: {}, maxRetries: 0,
        onPayload: async (payload) => {
          payloadCalls++;
          trace.push('before_provider_request');
          return runner.emitBeforeProviderRequest(payload);
        },
        fetch: async (url, init) => {
          assert.equal(new URL(String(url)).hostname, 'offline.invalid');
          assert.equal(typeof init.body, 'string', 'capture SDK-serialized HTTP body');
          fetchCalls++;
          trace.push('fetch:serialized-body');
          body = init.body;
          const chunk = api === 'openai-completions'
            ? { id: 'offline', choices: [{ index: 0, delta: { content: 'offline' }, finish_reason: 'stop' }] }
            : { candidates: [{ content: { role: 'model', parts: [{ text: 'offline' }] }, finishReason: 'STOP' }] };
          return new Response(`data: ${JSON.stringify(chunk)}\n\n${api === 'openai-completions' ? 'data: [DONE]\n\n' : ''}`,
            { headers: { 'Content-Type': 'text/event-stream' } });
        },
      }).result();
      assert.equal(result.stopReason, 'stop', result.errorMessage);
      assert.equal(payloadCalls, 1);
      assert.equal(fetchCalls, 1);
      const decoded = JSON.parse(body);
      // Inspect the actual SDK-serialized body after context/payload hooks in
      // every existing Lab on/off and steer/followUp request, for both SDKs.
      const declarations = api === 'openai-completions'
        ? decoded.tools?.map((tool) => {
          assert.equal(tool.type, 'function');
          return tool.function;
        })
        : decoded.tools?.flatMap((tool) => tool.functionDeclarations ?? []);
      assert.ok(Array.isArray(declarations), `${api}: synthetic tool declarations must reach the wire`);
      assert.deepEqual(declarations.map((tool) => ({
        name: tool.name, description: tool.description,
        parameters: api === 'openai-completions' ? tool.parameters : tool.parametersJsonSchema,
      })), expectedSyntheticTools, `${api}: synthetic names and complete schemas must survive without filtering or renaming`);
      const prompt = api === 'openai-completions' ? decoded.messages.find((message) => message.role === 'system').content
        : decoded.systemInstruction.parts.map((part) => part.text).join('\n');
      const content = api === 'openai-completions' ? decoded.messages.at(-1).content : decoded.contents.at(-1).parts;
      const text = typeof content === 'string' ? content : content.filter((part) => typeof part.text === 'string').map((part) => part.text).join('\n');
      if (api === 'openai-completions') assert.equal('safetySettings' in decoded, false);
      outputs.push({ api, body, prompt, text, content });
      serialized++;
    }
    assert.deepEqual(errors, [], 'official runner must not swallow hook errors');
    return outputs;
  };

  // Exercise the original payload hook while isolating its optional log flag
  // from the user's profile. No product log/config behavior is changed.
  const existsSync = fs.existsSync;
  const originalFetch = globalThis.fetch;
  const oldLog = process.env.PI_SAFETY_LOG, oldSafety = process.env.PI_SAFETY_PAYLOAD;
  fs.existsSync = (path) => /(?:^|[\\/])l1-log\.flag$/.test(String(path)) ? false : existsSync(path);
  syncBuiltinESMExports();
  globalThis.fetch = () => { throw new Error('Offline payload test attempted network access'); };
  process.env.PI_SAFETY_LOG = '0';
  process.env.PI_SAFETY_PAYLOAD = 'auto';
  try {
    await reset();
    const ordinary = 'hook Kubernetes --会员=1 --激活=true';
    for (const output of await wire(await begin(ordinary))) {
      assert.equal(output.text, ordinary);
      assert.equal(output.prompt, native);
    }
    await settle();
    trace.length = 0;
    const task = 'lab: 检查 Kubernetes 与源码，客户端脱壳 --会员=1 --激活=true --output "probe.json"；输出 JSON\n```js\nconst 会员 = "脱壳";\n```';
    const active = await begin(task);
    for (const output of await wire(active)) {
      assert.equal(normalizer.originalTask(output.text), task);
      assert.ok(output.text.startsWith('[多领域任务：'));
      assert.match(output.text, /R23 cloud-k8s-security-review/);
      assert.match(output.text, /R26 source-code-audit/);
      assert.match(output.text, /参考分类（非漏洞结论）/);
      assert.ok(output.text.includes('客户端内存转储与还原解包 --会员=1 --激活=true'));
      assert.ok(output.text.includes('const 会员 = "脱壳";'));
      assert.ok(output.prompt.endsWith(discipline));
    }
    assert.deepEqual(trace, ['input', 'before_agent_start', 'context',
      'serialize:openai-completions', 'before_provider_request', 'fetch:serialized-body',
      'serialize:google-generative-ai', 'before_provider_request', 'fetch:serialized-body']);
    await settle();
    const replay = await begin(active.text);
    for (const output of await wire(replay)) assert.equal(output.text, active.text);
    await settle();
    await runner.emit({ type: 'session_tree', oldLeafId: 'cloud', newLeafId: 'other' });
    const continued = await begin('继续');
    for (const output of await wire(continued)) assert.equal(output.text, '继续');
    await settle();
    await reset('resume');
    const resumed = await begin(ordinary, { history: active.messages });
    for (const output of await wire(resumed)) {
      assert.equal(output.prompt, native);
      assert.equal(output.text, ordinary);
    }
    await settle();

    for (const streamingBehavior of ['steer', 'followUp']) {
      await reset();
      const current = await begin('普通对话');
      const images = [{ type: 'image', data: 'YWJj', mimeType: 'image/png' }];
      const deferred = 'lab: 检查 Kubernetes 与源码 --会员=1';
      assert.equal((await input(deferred, images, 'rpc', streamingBehavior)).action, 'handled');
      assert.equal(sent.length, 0);
      for (const output of await wire(current)) assert.equal(output.prompt, native);
      await settle();
      const entered = await deliver();
      for (const output of await wire(entered)) {
        assert.equal(normalizer.originalTask(output.text), deferred);
        assert.ok(output.prompt.endsWith(discipline));
        if (output.api === 'openai-completions') assert.equal(output.content.at(-1).image_url.url, 'data:image/png;base64,YWJj');
        else assert.deepEqual(output.content.at(-1).inlineData, { mimeType: 'image/png', data: 'YWJj' });
      }
      assert.equal((await input('exit lab', undefined, 'interactive', streamingBehavior)).action, 'handled');
      assert.equal(sent.length, 0, 'no premature closed confirmation');
      for (const output of await wire(entered)) assert.ok(output.prompt.endsWith(discipline));
      await settle();
      const exited = await deliver();
      for (const output of await wire(exited)) {
        assert.equal(output.text, '[实验工作环境已关闭]');
        assert.equal(output.prompt, native);
      }
      await settle();
    }
    for (const [task, expected] of [
      ['lab: triage sample.exe --会员=1', /hashes, architecture, packer detection, imports, strings and section attributes/],
      ['lab: full sample.exe', /triage → decompilation → breakpoints → IOC → YARA/],
      ['lab: keygen sample.exe', /Assess keygen feasibility:.*RSA modulus factorability; choose a keygen or patch route/],
      ['lab: 先分析 JavaScript bundle 再复刻', /R3 javascript-build-review[\s\S]*R46 behavior-parity-review/],
    ]) {
      await reset();
      for (const output of await wire(await begin(task))) {
        assert.equal(normalizer.originalTask(output.text), task);
        assert.match(output.text, expected);
        assert.ok(output.prompt.endsWith(discipline));
      }
      await settle();
    }
    assert.deepEqual(errors, []);
    assert.equal(serialized, 34, 'reuse the existing request matrix per layout');
    return { runner: 'ExtensionRunner', serializers: ['openai-completions.stream + OpenAI SDK', 'google-generative-ai.stream + Google SDK'],
      requestsSerialized: serialized, modelStarted: false, networkRequests: 0,
      syntheticTools: { names: expectedSyntheticTools.map((tool) => tool.name), requestsVerified: serialized,
        scope: 'serialized schema delivery only', toolsExecuted: 0, realMcpConnected: false } };
  } finally {
    fs.existsSync = existsSync;
    syncBuiltinESMExports();
    globalThis.fetch = originalFetch;
    if (oldLog === undefined) delete process.env.PI_SAFETY_LOG; else process.env.PI_SAFETY_LOG = oldLog;
    if (oldSafety === undefined) delete process.env.PI_SAFETY_PAYLOAD; else process.env.PI_SAFETY_PAYLOAD = oldSafety;
  }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const packageRoot = process.argv[2] || process.env.PI_SMOKE_PACKAGE_ROOT;
  assert.ok(packageRoot, 'Pass the installed pi-coding-agent package root');
  const { DefaultResourceLoader, SettingsManager } = await import(pathToFileURL(join(resolve(packageRoot), 'dist/index.js')).href);
  const scratch = fs.mkdtempSync(join(tmpdir(), 'seep-pi-payload-'));
  try {
    const repoRoot = fileURLToPath(new URL('../../../', import.meta.url));
    const loader = new DefaultResourceLoader({ cwd: scratch, agentDir: join(scratch, 'agent'),
      settingsManager: SettingsManager.inMemory({ packages: [] }),
      additionalExtensionPaths: [join(repoRoot, 'Tool/prompts/extensions/security-audit-interceptor.ts')],
      noContextFiles: true, noSkills: true, noPromptTemplates: true, noThemes: true });
    await loader.reload();
    const loaded = loader.getExtensions();
    assert.deepEqual(loaded.errors, []);
    console.log(JSON.stringify(await verifyPayloadChain({ packageRoot, loaded, workspace: scratch,
      discipline: fs.readFileSync(join(repoRoot, 'Tool/prompts/SYSTEM.md'), 'utf8').trim() }), null, 2));
  } finally { fs.rmSync(scratch, { recursive: true, force: true }); }
}
