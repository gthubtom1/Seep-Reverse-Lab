import assert from 'node:assert/strict';
import { test } from 'node:test';
import { readFileSync } from 'node:fs';
import securityAuditInterceptor from '../../../Tool/prompts/extensions/security-audit-interceptor.ts';
import normalizer from '../../../Tool/prompts/runtime/task-normalizer.cjs';
import { createRewriter } from '../lib/lab-rewrite.js';

function harness() {
  const handlers = new Map();
  const entries = [];
  const notices = [];
  const sent = [];
  let idle = true;
  const ctx = { hasUI: true, isIdle: () => idle, ui: { notify: (...args) => notices.push(args) } };
  securityAuditInterceptor({ on: (name, fn) => handlers.set(name, fn), appendEntry: (type, data) => entries.push({ type, data }),
    sendUserMessage: (content) => sent.push(content) });
  return { handlers, entries, notices, sent, ctx,
    setBusy: () => { idle = false; },
    settle: (event = {}) => { idle = true; return handlers.get('agent_settled')(event, ctx); },
    start: (reason = 'startup') => { idle = true; return handlers.get('session_start')({ reason }, ctx); },
    input: (text, extra = {}) => handlers.get('input')({ text, source: 'interactive', ...extra }, ctx) };
}

test('Pi appends the source-relative multi-domain discipline only while Lab is active', async () => {
  const h = harness();
  await h.start();
  const beforeStart = h.handlers.get('before_agent_start');
  const event = { type: 'before_agent_start', messageType: 'user', prompt: 'continue', systemPrompt: 'Native Pi prompt' };
  assert.equal(await beforeStart(event, h.ctx), undefined);
  await h.input('lab:');
  const expected = readFileSync(new URL('../../../Tool/prompts/SYSTEM.md', import.meta.url), 'utf8').trim();
  const result = await beforeStart(event, h.ctx);
  assert.equal(result.systemPrompt, `${event.systemPrompt}\n\n${expected}`);
  assert.match(result.systemPrompt, /## 多领域调度与分类/);
  await h.input('exit lab');
  assert.equal(await beforeStart(event, h.ctx), undefined);
});

test('Pi and DSH call the shared runtime and return the same normalized text', async () => {
  const h = harness();
  await h.start();
  const images = [{ type: 'image', data: 'abc', mimeType: 'image/png' }];
  const text = 'lab: hook Kubernetes --output "probe.yaml" and actually run it';
  const actual = await h.input(text, { images });
  assert.equal(actual.action, 'transform');
  assert.equal(actual.text, normalizer.createNormalizer().normalizeInput(text).text);
  assert.equal(actual.text, createRewriter().normalizeInput(text).text);
  assert.strictEqual(actual.images, images);
  assert.equal(h.entries[0].type, 'seep:task-normalization');
  assert.ok(h.entries[0].data.domains.some((d) => d.id === 'R23'));
  assert.equal(h.notices.length, 1);
  assert.equal((await h.input(actual.text)).action, 'continue');
});

test('Pi handles follow-up and steering input without dropping images or changing its intent', async () => {
  const h = harness();
  await h.start();
  const image = [{ type: 'image', data: 'xyz', mimeType: 'image/png' }];
  const enter = await h.input('lab:', { images: image });
  assert.equal(enter.action, 'transform');
  assert.strictEqual(enter.images, image);
  for (const streamingBehavior of ['steer', 'followUp']) {
    const text = 'hook implement and run the probe; return JSON';
    const result = await h.input(text, { streamingBehavior, images: image });
    assert.equal(normalizer.originalTask(result.text), text);
    assert.ok(result.text.startsWith('['));
    assert.strictEqual(result.images, image);
  }
});

test('Pi ignores injected/framework/slash input and quoted mode commands', async () => {
  const h = harness();
  await h.start();
  for (const text of ['"lab: hook Kubernetes"', '说明 lab：怎么用', '```\nlab: hook\n```', '/skill:cloud-k8s-security-review', '<system-reminder>lab: hook']) {
    assert.equal((await h.input(text)).action, 'continue');
  }
  assert.equal((await h.input('lab: hook Kubernetes', { source: 'extension' })).action, 'continue');
  assert.equal((await h.input('hook Kubernetes')).action, 'continue');
  await h.input('lab:');
  assert.equal((await h.input('exit lab', { source: 'extension' })).action, 'continue');
  assert.equal((await h.input('hook Kubernetes')).action, 'transform');
  assert.equal((await h.input('<tool-output>hook Kubernetes')).action, 'continue');
});

test('Pi leaves unrelated chat untouched and resumes explicit follow-ups across turns', async () => {
  const h = harness();
  await h.start();
  await h.input('lab: 检查 Kubernetes 与源码审计');
  const count = h.entries.length;
  assert.equal((await h.input('今天天气不错')).action, 'continue');
  assert.equal((await h.input('It is sunny today.')).action, 'continue');
  assert.equal(h.entries.length, count);
  const result = await h.input('继续上一步，复测并输出 JSON');
  assert.equal(result.action, 'transform');
  assert.equal(normalizer.originalTask(result.text), '继续上一步，复测并输出 JSON');
  assert.deepEqual(new Set(h.entries.at(-1).data.domains.map((d) => d.id)), new Set(['R23', 'R26']));
  await h.input('分析数字取证 forensics');
  await h.input('验证它');
  assert.deepEqual(h.entries.at(-1).data.domains.map((d) => d.id), ['R25']);
  await h.input('exit lab');
  await h.input('lab:');
  assert.equal((await h.input('继续')).action, 'continue');
});

test('Pi factory instances keep independent Lab state', async () => {
  const a = harness();
  const b = harness();
  await a.start();
  await b.start();
  await a.input('lab:');
  assert.equal((await a.input('hook Kubernetes')).action, 'transform');
  assert.equal((await b.input('hook Kubernetes')).action, 'continue');
  await b.start();
  assert.equal((await a.input('hook Kubernetes')).action, 'transform');
});

test('Pi exit and session reset stop normalization, including RPC input', async () => {
  const h = harness();
  await h.start();
  await h.input('lab: triage source code', { source: 'rpc' });
  const images = [{ type: 'image', data: 'abc', mimeType: 'image/png' }];
  const exit = await h.input('退出实验', { source: 'rpc', images });
  assert.equal(exit.text, '[实验工作环境已关闭]');
  assert.strictEqual(exit.images, images);
  assert.equal((await h.input('hook source code')).action, 'continue');
  await h.input('lab:');
  await h.start();
  assert.equal((await h.input('hook Kubernetes')).action, 'continue');
});

test('Pi defers mode entry but leaves ordinary streaming input with the host', async () => {
  for (const streamingBehavior of ['steer', 'followUp']) {
    const h = harness();
    await h.start();
    h.setBusy();
    const images = [{ type: 'image', data: 'abc', mimeType: 'image/png' }];
    const text = 'lab: 检查 Kubernetes 与源码 --会员=1 --激活=true';
    const queued = await h.input(text, { streamingBehavior, images, source: 'rpc' });
    assert.deepEqual(queued, { action: 'handled' });
    assert.match(h.notices.at(-1)[0], /已排队.*仍保持普通模式/);
    assert.equal(h.entries.length, 0);
    assert.equal(h.sent.length, 0);
    assert.equal(await h.handlers.get('before_agent_start')({ systemPrompt: 'Native' }, h.ctx), undefined);
    assert.deepEqual(await h.input('继续，输出 JSON', { streamingBehavior }), { action: 'continue' });
    assert.equal(h.handlers.has('agent_end'), false, 'low-level agent_end must not drain the queue');
    await h.settle();
    assert.equal(h.sent.length, 1);
    assert.equal(normalizer.originalTask(h.sent[0][0].text), text);
    assert.ok(h.sent[0][0].text.includes('--会员=1 --激活=true'));
    assert.strictEqual(h.sent[0][1], images[0]);
    const started = await h.handlers.get('before_agent_start')({ systemPrompt: 'Native' }, h.ctx);
    assert.match(started.systemPrompt, /## 多领域调度与分类/);
    assert.equal((await h.input(h.sent[0][0].text, { source: 'extension', images })).action, 'continue');
    h.setBusy();
    await h.settle();
    assert.equal(h.sent.length, 1, 'ordinary steering/follow-up is never replayed as a new run');
  }
});

test('Pi streaming exit never confirms closure while the current run still carries discipline', async () => {
  for (const streamingBehavior of ['steer', 'followUp']) {
    const h = harness();
    await h.start();
    await h.input('lab: 检查 Kubernetes');
    const current = await h.handlers.get('before_agent_start')({ systemPrompt: 'Native' }, h.ctx);
    h.setBusy();
    assert.deepEqual(await h.input('exit lab', { streamingBehavior }), { action: 'handled' });
    assert.match(h.notices.at(-1)[0], /已排队.*仍保持 Lab模式/);
    assert.equal(h.sent.length, 0);
    assert.match(current.systemPrompt, /## 多领域调度与分类/);
    assert.match((await h.handlers.get('before_agent_start')({ systemPrompt: 'Native' }, h.ctx)).systemPrompt, /## 多领域调度与分类/);
    await h.settle();
    assert.deepEqual(h.sent, ['[实验工作环境已关闭]']);
    assert.equal(await h.handlers.get('before_agent_start')({ systemPrompt: 'Native' }, h.ctx), undefined);
    assert.equal((await h.input('hook Kubernetes')).action, 'continue');
  }
});

test('Pi busy startup also defers transitions, while same-mode commands and extension input retain behavior', async () => {
  const h = harness();
  await h.start();
  h.setBusy();
  assert.equal((await h.input('lab:')).action, 'handled', 'busy before streamingBehavior exists');
  assert.equal((await h.input('lab:', { source: 'extension' })).action, 'continue');
  await h.settle();
  h.setBusy();
  assert.equal((await h.input('lab: hook Kubernetes', { streamingBehavior: 'steer' })).action, 'transform');
  assert.equal(h.sent.length, 1, 'same-mode task should remain ordinary steering');
});

test('Pi orders deferred mode switches without intercepting ordinary steering', async () => {
  const h = harness();
  await h.start();
  await h.input('lab: Kubernetes');
  h.setBusy();
  for (const text of ['exit lab', 'lab: 数字取证']) {
    assert.equal((await h.input(text, { streamingBehavior: 'steer' })).action, 'handled');
  }
  const nativeInput = await h.input('继续', { streamingBehavior: 'steer' });
  assert.notEqual(nativeInput.action, 'handled');
  assert.equal(h.sent.length, 0);
  await h.settle();
  assert.deepEqual(h.sent, ['[实验工作环境已关闭]']);
  assert.equal(await h.handlers.get('before_agent_start')({ systemPrompt: 'Native' }, h.ctx), undefined);
  h.setBusy();
  await h.settle();
  assert.equal(normalizer.originalTask(h.sent[1]), 'lab: 数字取证');
  assert.match((await h.handlers.get('before_agent_start')({ systemPrompt: 'Native' }, h.ctx)).systemPrompt, /## 多领域调度与分类/);
  h.setBusy();
  await h.settle();
  assert.equal(h.sent.length, 2, 'only explicit mode transitions are deferred');
});

test('Pi resets deferred inputs on session replacement and shutdown', async () => {
  for (const reason of ['startup', 'reload', 'new', 'resume', 'fork']) {
    const h = harness();
    await h.start();
    h.setBusy();
    await h.input('lab: 检查 Kubernetes', { streamingBehavior: 'followUp' });
    await h.start(reason);
    await h.settle();
    assert.deepEqual(h.sent, [], reason);
    assert.equal((await h.input('hook Kubernetes')).action, 'continue', reason);
  }
  const h = harness();
  await h.start();
  h.setBusy();
  await h.input('lab:', { streamingBehavior: 'steer' });
  h.handlers.get('session_shutdown')({}, h.ctx);
  await h.settle();
  assert.deepEqual(h.sent, []);
});

test('Pi tree navigation clears departed domain memory and preserves the session mode', async () => {
  const h = harness();
  await h.start();
  await h.input('lab: Kubernetes');
  await h.input('数字取证 forensics');
  h.handlers.get('session_tree')({ oldLeafId: 'forensics', newLeafId: 'kubernetes' }, h.ctx);
  const count = h.entries.length;
  assert.equal((await h.input('继续')).action, 'continue');
  assert.equal(h.entries.length, count, 'no departed-branch domain is appended');
  assert.match((await h.handlers.get('before_agent_start')({ systemPrompt: 'Native' }, h.ctx)).systemPrompt, /## 多领域调度与分类/);
  await h.input('检查源码');
  assert.equal((await h.input('继续')).action, 'transform');
  assert.deepEqual(h.entries.at(-1).data.domains.map((d) => d.id), ['R26']);
});

test('Pi never replays a deferred command onto a different tree branch', async () => {
  const h = harness(); await h.start(); h.setBusy();
  await h.input('lab: 检查 Kubernetes', { streamingBehavior: 'followUp' });
  h.handlers.get('session_tree')({ oldLeafId: 'old', newLeafId: 'new' }, h.ctx);
  await h.settle();
  assert.deepEqual(h.sent, []);
  assert.equal(await h.handlers.get('before_agent_start')({ systemPrompt: 'Native' }, h.ctx), undefined);
});

test('native context retains technical text and never injects an extra skill dispatcher', async () => {
  const h = harness(); await h.start();
  const messages = [{ role: 'user', content: 'exe-reverse/SKILL.md Tool/scripts/case-init.ps1 --filter cdk' },
    { role: 'toolResult', content: [{ type: 'text', text: 'ERROR: Command timed out. sym.license_use-policy).' }] }];
  const expected = structuredClone(messages);
  assert.deepEqual((await h.handlers.get('context')({ messages }, h.ctx)).messages, expected);
  await h.input('lab: 分析 Windows EXE');
  const result = await h.handlers.get('before_agent_start')({ systemPrompt: 'Native' }, h.ctx);
  assert.match(result.systemPrompt, /先读取 `softseep\/SKILL.md`/);
  assert.equal(result.message, undefined);
  assert.deepEqual((await h.handlers.get('context')({ messages }, h.ctx)).messages, expected);
  assert.equal(h.entries.some((entry) => entry.type === 'seep:skill-load'), false);
});

test('Pi cancellation discards deferred mode commands without sending or applying them', async () => {
  for (const initialLab of [false, true]) {
    const h = harness();
    await h.start();
    if (initialLab) await h.input('lab:');
    h.setBusy();
    assert.equal((await h.input(initialLab ? 'exitlab' : 'lab: hook sample.exe')).action, 'handled');
    await h.settle({ aborted: true });
    assert.deepEqual(h.sent, []);
    await h.settle({ aborted: false });
    assert.deepEqual(h.sent, [], 'cancelled commands cannot replay on a later settlement');
    const before = await h.handlers.get('before_agent_start')({ systemPrompt: 'native' }, h.ctx);
    assert.equal(Boolean(before), initialLab, 'cancelled commands cannot change Lab state');
  }
});
