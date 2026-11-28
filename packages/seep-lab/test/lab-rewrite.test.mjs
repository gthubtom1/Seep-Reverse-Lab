import assert from 'node:assert/strict';
import { randomUUID } from 'node:crypto';
import { test } from 'node:test';
import { mkdtempSync, mkdirSync, writeFileSync, rmSync, copyFileSync } from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { createRewriter } from '../lib/lab-rewrite.js';
import { classify, installLabGate } from '../lib/lab-gate.js';
import normalizer from '../../../Tool/prompts/runtime/task-normalizer.cjs';

function harness(options = {}) {
  const handlers = new Map();
  const ctx = { on: (name, fn) => handlers.set(name, fn) };
  const gate = installLabGate(ctx, options);
  const sections = new Map();
  let disposed = false;
  const pending = [];
  const agent = { inbox: { splice: (target, start, count, messages) => {
    assert.equal(target, 'next-step'); pending.splice(start, count, ...messages);
  } }, ctx: { inject: (_deps, factory) => {
    factory({ systemPrompt: { section: (s) => sections.set(s.name, s) } });
    return { dispose: () => { disposed = true; } };
  } } };
  handlers.get('agent/created')({ agent });
  return { gate, agent, sections, handlers, pending, disposed: () => disposed,
    async step(messages, decision = { kind: 'enter', messages }) {
      return handlers.get('agent/pre-step')({ agent, messages }, async () => decision);
    } };
}
// Official read-only contract review; all GETs pinned, no downloaded code executed.
// Repository: deepseek-ai/deepseek-harness
// Commit: 4b399c39a6d1479cd84ca591b4d7c88e24d38a96
// GitHub API: GET https://api.github.com/repos/deepseek-ai/deepseek-harness/contents/{path}
//   ?ref=4b399c39a6d1479cd84ca591b4d7c88e24d38a96
//   Accept: application/vnd.github.raw+json
// Reviewed paths:
// packages/llm/llm/src/{message,brand}.ts: required stable MessageId, role, source;
//   createUserMessage adds UUID then structuredClone/deepFreeze; source.user has only kind.
// packages/core/agent-loop/src/inbox.ts: claim emits per-message claimed in batch order.
// packages/core/agent-loop/src/agent.ts: claim -> assemble -> pre-step -> log -> buildRequest.
// packages/core/system-prompt/src/index.ts: assemble evaluates section.text once;
//   refreshContext preserves sections; systemUpdates closes over rendered section strings.
// packages/core/session/src/index.ts: append detaches; deriveMessages returns a new array
//   of shared frozen identified messages, not a deep clone of history on each step.
// packages/core/agent/src/runtime-types.ts: pre-step receives only this claimed UserMessage[];
//   reject admits no step, enter.messages is authoritative, claimed precedes assembly.
// packages/llm/llm-deepseek/src/serialize.ts
// packages/llm/llm-pi-ai/src/context.ts:
//   provider wire projections omit harness id/source; these are not pre-step inputs.
// docs/{agent-lifecycle,subsystems/core,subsystems/llm-streaming}.md agree with source.
// docs/core-data-structures/core.md returns 404 at this commit; no moving-branch fallback.
const user = (text) => ({ id: randomUUID(), role: 'user', source: { kind: 'user' }, content: [{ type: 'text', text }] });
const deepFreeze = (value) => {
  if (value && typeof value === 'object') {
    for (const child of Object.values(value)) deepFreeze(child);
    Object.freeze(value);
  }
  return value;
};
// Local fixture mirrors the public construction result, not the downloaded implementation.
const nativeUser = (text) => deepFreeze(structuredClone(user(text)));

// This local driver mirrors the reviewed call order, not the official implementation.
// The section string is captured BEFORE pre-step and is never re-read for this request.
// Claimed batches are detached here to stress stable ids across JSON/clone boundaries;
// native deriveMessages itself shares frozen message objects in a fresh history array.
function nativeDriver() {
  const h = harness({ discipline: 'discipline' });
  const history = [];
  let turn = 0;
  return { ...h, history,
    async propose(input, { next, beforeAssembly, afterAssembly, signal = new AbortController().signal } = {}) {
      const messages = deepFreeze(structuredClone(input));
      for (const message of messages) h.handlers.get('agent/inbox/claimed')({ agent: h.agent, message, turn: turn + 1 });
      beforeAssembly?.();
      const sectionText = h.sections.get('seep:lab-discipline').text();
      try {
        afterAssembly?.(sectionText);
        const decision = await h.handlers.get('agent/pre-step')({ agent: h.agent, messages, turn: ++turn, step: 1, signal },
          () => next ? next(messages) : Promise.resolve({ kind: 'enter', messages: structuredClone(messages) }));
        if (decision.kind === 'reject') return { decision, request: null, sectionText };
        const admitted = deepFreeze(structuredClone(decision.messages)); // Session.append detaches.
        history.push(...admitted);
        return { decision, sectionText,
          request: { sectionText, messages: [...history] }, // deriveMessages: new array, shared frozen messages.
        };
      } finally {
        h.handlers.get('agent/status')({ agent: h.agent, status: 'idle' });
      }
    },
  };
}

test('official construction fixture: first enter and first exit use the right pre-assembled SYSTEM section', async () => {
  const h = nativeDriver();
  const enter = nativeUser('lab: hook Kubernetes');
  assert.equal(Object.isFrozen(enter.content[0]), true);
  const first = await h.propose([enter], { afterAssembly: (sectionText) => {
    assert.equal(sectionText, 'discipline');
    assert.equal(h.gate.snapshot().activeSessions, 0, 'claimed prepares only a preview');
  } });
  assert.equal(first.request.sectionText, 'discipline', 'first Lab request already has discipline');
  assert.equal(first.decision.messages[0].id, enter.id);
  assert.equal(first.decision.messages[0].role, 'user');
  assert.deepEqual(first.decision.messages[0].source, { kind: 'user' });
  assert.equal(normalizer.originalTask(first.decision.messages[0].content[0].text), enter.content[0].text);
  const continued = await h.propose([]);
  assert.equal(continued.request.sectionText, 'discipline');
  assert.strictEqual(continued.request.messages[0], first.request.messages[0], 'derived history shares frozen messages');
  assert.notStrictEqual(continued.request.messages, first.request.messages);
  const exit = nativeUser('exit lab');
  const last = await h.propose([exit], { afterAssembly: (sectionText) => {
    assert.equal(sectionText, '');
    assert.equal(h.gate.snapshot().activeSessions, 1, 'exit is uncommitted until accepted');
  } });
  assert.equal(last.request.sectionText, '', 'first exit request already omits discipline');
  assert.equal(h.gate.snapshot().activeSessions, 0);
  assert.equal(enter.content[0].text, 'lab: hook Kubernetes', 'frozen input is untouched');
});

test('native assembled Lab step is rejected after master-off; later disabled input still enters', async () => {
  const h = nativeDriver();
  const enter = nativeUser('lab: hook Kubernetes');
  let switched;
  const stale = await h.propose([enter], { afterAssembly: (sectionText) => {
    assert.equal(sectionText, 'discipline');
    switched = h.gate.setEnabled(false);
  } });
  assert.equal(stale.sectionText, 'discipline');
  assert.equal(stale.decision.kind, 'reject');
  assert.equal(stale.request, null);
  assert.equal(h.history.length, 0);
  assert.deepEqual(h.gate.snapshot(), switched, 'the old claim cannot undo master-off');
  assert.deepEqual(h.gate.state.get(h.agent), { active: false, since: 0, domains: [], contextDomains: [] });

  const ordinary = nativeUser('hook Kubernetes');
  const fresh = await h.propose([ordinary]);
  assert.equal(fresh.decision.kind, 'enter');
  assert.equal(fresh.request.sectionText, '');
  assert.deepEqual(fresh.decision.messages, [ordinary]);
  assert.deepEqual(h.gate.snapshot(), switched);

  const disabledCommand = await h.propose([enter]);
  assert.equal(disabledCommand.decision.kind, 'enter');
  assert.equal(disabledCommand.request.sectionText, '');
  assert.deepEqual(disabledCommand.decision.messages, [enter]);
  assert.deepEqual(h.gate.snapshot(), switched);

  h.gate.setEnabled(true);
  assert.equal((await h.propose([enter])).request.sectionText, 'discipline', 'rejection did not consume the command');
});

for (const timing of ['afterAssembly', 'next']) {
  test(`native empty continuation rejects master-off during ${timing} and admits later disabled input`, async () => {
    const h = nativeDriver();
    await h.propose([nativeUser('lab: hook Kubernetes')]);
    const history = [...h.history];
    let switched;
    const switchOff = () => { switched = h.gate.setEnabled(false); };
    const stale = await h.propose([], timing === 'afterAssembly'
      ? { afterAssembly: switchOff }
      : { next: async (messages) => { switchOff(); return { kind: 'enter', messages }; } });
    assert.equal(stale.sectionText, 'discipline');
    assert.equal(stale.decision.kind, 'reject');
    assert.equal(stale.request, null);
    assert.deepEqual(h.history, history);
    assert.deepEqual(h.gate.snapshot(), switched);
    assert.deepEqual(h.gate.state.get(h.agent), { active: false, since: 0, domains: [], contextDomains: [] });

    for (const text of ['hook Kubernetes', 'lab: hook Kubernetes']) {
      const message = nativeUser(text);
      const fresh = await h.propose([message]);
      assert.equal(fresh.decision.kind, 'enter');
      assert.equal(fresh.request.sectionText, '');
      assert.deepEqual(fresh.decision.messages, [message]);
      assert.deepEqual(h.gate.snapshot(), switched);
    }
    assert.equal((await h.propose([])).request.sectionText, '');
  });
}

test('native empty continuations cannot undo manual off or off/on switches', async () => {
  for (const timing of ['afterAssembly', 'next']) {
    for (const action of ['active-off', 'active-reopen', 'master-reopen']) {
      const h = nativeDriver();
      await h.propose([nativeUser('lab: hook Kubernetes')]);
      const history = [...h.history];
      let switched;
      const switchMode = () => {
        if (action === 'master-reopen') {
          h.gate.setEnabled(false);
          h.gate.setEnabled(true);
        } else {
          h.gate.setActive(false);
          if (action === 'active-reopen') h.gate.setActive(true);
        }
        switched = h.gate.snapshot();
      };
      const stale = await h.propose([], timing === 'afterAssembly'
        ? { afterAssembly: switchMode }
        : { next: async (messages) => { switchMode(); return { kind: 'enter', messages }; } });
      const label = `${timing}: ${action}`;
      assert.equal(stale.sectionText, 'discipline', label);
      assert.equal(stale.decision.kind, 'reject', label);
      assert.equal(stale.request, null, label);
      assert.deepEqual(h.history, history, label);
      assert.deepEqual(h.gate.snapshot(), switched, label);
      assert.equal((await h.propose([])).request.sectionText, action === 'active-reopen' ? 'discipline' : '', label);
    }
  }
});

test('native claims cannot survive manual revisions before assembly or pre-step', async () => {
  for (const timing of ['beforeAssembly', 'afterAssembly']) {
    for (const action of ['master-off', 'master-reopen', 'active-off', 'active-reopen']) {
      const h = nativeDriver();
      const enter = nativeUser('lab: hook Kubernetes');
      let switched;
      const stale = await h.propose([enter], { [timing]: () => {
        if (action.startsWith('master-')) {
          h.gate.setEnabled(false);
          if (action === 'master-reopen') h.gate.setEnabled(true);
        } else {
          h.gate.setActive(false);
          if (action === 'active-reopen') h.gate.setActive(true);
        }
        switched = h.gate.snapshot();
      } });
      const label = `${timing}: ${action}`;
      assert.equal(stale.sectionText, timing === 'afterAssembly' || action === 'active-reopen' ? 'discipline' : '', label);
      assert.equal(stale.decision.kind, 'reject', label);
      assert.equal(stale.request, null, label);
      assert.equal(h.history.length, 0, label);
      assert.deepEqual(h.gate.snapshot(), switched, label);
      const fresh = await h.propose([nativeUser('hook Kubernetes')]);
      assert.equal(fresh.decision.kind, 'enter', label);
      assert.equal(fresh.request.sectionText, action === 'active-reopen' ? 'discipline' : '', label);
    }
  }
});

test('official native ids survive raw/normalized deep-clone replay; new same-text ids still switch', async () => {
  const h = nativeDriver();
  const enter = nativeUser('lab: 检查源码');
  const first = await h.propose([enter]);
  h.gate.setActive(false);
  for (const message of [enter, first.decision.messages[0]]) {
    const copy = deepFreeze(structuredClone(message));
    assert.notStrictEqual(copy, message);
    assert.equal(copy.id, message.id);
    const replay = await h.propose([copy]);
    assert.equal(replay.request.sectionText, '');
    assert.equal(h.gate.snapshot().activeSessions, 0);
  }
  const again = nativeUser('lab: 检查源码');
  assert.notEqual(again.id, enter.id);
  assert.equal((await h.propose([again])).request.sectionText, 'discipline');
  const exit = nativeUser('exit lab');
  await h.propose([exit]);
  h.gate.setActive(true);
  const rewrites = h.gate.snapshot().rewrites;
  assert.equal((await h.propose([structuredClone(exit)])).request.sectionText, 'discipline');
  assert.equal(h.gate.snapshot().forced, true);
  assert.equal(h.gate.snapshot().activeSessions, 1);
  assert.equal(h.gate.snapshot().rewrites, rewrites);
  assert.equal((await h.propose([nativeUser('exit lab')])).request.sectionText, '');
  assert.equal(h.gate.snapshot().forced, false);
});

test('official claim order prepares the whole batch; copying it keeps pre-Lab messages untouched', async () => {
  const h = nativeDriver();
  const idle = nativeUser('hook Kubernetes');
  const enter = nativeUser('lab: 检查源码');
  const result = await h.propose([idle, enter]);
  assert.equal(result.request.sectionText, 'discipline');
  assert.equal(result.decision.messages[0].content[0].text, 'hook Kubernetes');
  assert.equal(result.decision.messages[0].id, idle.id);
  assert.equal(result.decision.messages[1].id, enter.id);
  assert.equal(h.gate.snapshot().rewrites, 1);
  const exiting = await h.propose([nativeUser('lab: hook Kubernetes'), nativeUser('exit lab')]);
  assert.equal(exiting.request.sectionText, '', 'the final claimed command wins before assembly');
  assert.equal(h.gate.snapshot().activeSessions, 0);
});

test('a mode-race rejection preserves claimed messages in the native inbox without auto-replaying them', async () => {
  const h = nativeDriver();
  const input = nativeUser('lab: 检查 Kubernetes');
  const stale = await h.propose([input], { afterAssembly: () => h.gate.setEnabled(false) });
  assert.equal(stale.decision.kind, 'reject');
  assert.deepEqual(h.pending, [input]);
  assert.equal(h.history.length, 0);
  const preserved = h.pending.splice(0);
  const retry = await h.propose(preserved);
  assert.equal(retry.request.sectionText, '');
  assert.equal(retry.decision.messages[0].id, input.id);
  assert.equal(h.pending.length, 0);
  const stopped = nativeDriver();
  const signal = new AbortController();
  await stopped.propose([input], { signal: signal.signal, next: async (messages) => {
    signal.abort(); return { kind: 'enter', messages };
  } });
  assert.deepEqual(stopped.pending, [], 'explicit cancellation must not revive input');
});

test('official lifecycle rejection, failed assembly, throw and abort leave no committed mode or preview', async () => {
  for (const failure of ['reject', 'assembly', 'pre-step', 'abort', 'outer-reject']) {
    const h = nativeDriver();
    const enter = nativeUser('lab: hook Kubernetes');
    const before = h.gate.snapshot();
    if (failure === 'outer-reject') {
      h.handlers.get('agent/inbox/claimed')({ agent: h.agent, message: enter, turn: 1 });
      assert.equal(h.sections.get('seep:lab-discipline').text(), 'discipline');
      // An outer waterfall rejects without invoking this listener at all.
      h.handlers.get('agent/status')({ agent: h.agent, status: 'idle' });
    } else if (failure === 'assembly') {
      await assert.rejects(h.propose([enter], { afterAssembly: () => { throw new Error('assembly failed'); } }), /assembly failed/);
    } else if (failure === 'pre-step') {
      await assert.rejects(h.propose([enter], { next: async () => { throw new Error('pre-step failed'); } }), /pre-step failed/);
    } else {
      const abort = new AbortController();
      const result = await h.propose([enter], {
        signal: abort.signal,
        next: async (messages) => {
          if (failure === 'abort') abort.abort();
          return failure === 'reject' ? { kind: 'reject' } : { kind: 'enter', messages };
        },
      });
      assert.equal(result.request, null);
    }
    assert.deepEqual(h.gate.snapshot(), before, failure);
    assert.equal(h.sections.get('seep:lab-discipline').text(), '', failure);
    assert.equal(h.history.length, 0);
    // The native driver does not requeue rejects; explicit replay here verifies no consumption.
    assert.equal((await h.propose([structuredClone(enter)])).request.sectionText, 'discipline');
  }
});

test('queued future input cannot switch assembly; rejected exits preserve forced mode', async () => {
  const h = nativeDriver();
  const enter = nativeUser('lab: hook Kubernetes');
  // inserted/next-turn input is queued, not a claimed input for the current step.
  h.handlers.get('agent/inbox/inserted')?.({ agent: h.agent, message: enter });
  assert.equal((await h.propose([])).request.sectionText, '');
  h.gate.setActive(true);
  const before = h.gate.snapshot();
  const exit = nativeUser('exit lab');
  const rejected = await h.propose([exit], { next: async () => ({ kind: 'reject' }) });
  assert.equal(rejected.sectionText, '');
  assert.equal(rejected.request, null);
  assert.deepEqual(h.gate.snapshot(), before);
  assert.equal(h.sections.get('seep:lab-discipline').text(), 'discipline');
  assert.equal((await h.propose([exit])).request.sectionText, '');
  assert.equal(h.gate.snapshot().forced, false);
});

test('final decisions that conflict with captured SYSTEM discipline are rejected without state/history commits', async () => {
  for (const active of [false, true]) {
    const h = nativeDriver();
    h.gate.setActive(active);
    const before = h.gate.snapshot();
    const result = await h.propose([nativeUser(active ? 'exit lab' : 'lab: hook Kubernetes')], {
      next: async () => ({ kind: 'enter', messages: [nativeUser(active ? 'lab: hook Kubernetes' : 'exit lab')] }),
    });
    assert.equal(result.request, null);
    assert.deepEqual(h.gate.snapshot(), before);
    assert.equal(h.sections.get('seep:lab-discipline').text(), active ? 'discipline' : '');
  }
});

test('provider wire and identity-free RequestUserInput shapes are not native gate input', async () => {
  const h = nativeDriver();
  const projected = [{ role: 'user', content: [{ type: 'text', text: 'lab: hook Kubernetes' }] }];
  assert.strictEqual((await h.step(projected)).messages, projected);
  assert.equal(h.gate.snapshot().activeSessions, 0);
  const partial = [{ ...projected[0], source: { kind: 'user' } }];
  assert.strictEqual((await h.step(partial)).messages, partial);
  assert.equal(h.gate.snapshot().activeSessions, 0);
});

test('DSH wrapper delegates to the canonical runtime including routeTask', () => {
  const rewriter = createRewriter();
  const shared = normalizer.createNormalizer();
  assert.equal(rewriter.available, true);
  for (const text of ['hook Kubernetes', '破解客户端会员并输出补丁', 'forensics timeline', 'triage source code']) {
    const rewrittenSource = rewriter.rewriteText(text);
    assert.equal(rewriter.rewriteText(text), shared.rewriteText(text));
    assert.deepEqual(rewriter.routeTask(text), normalizer.routeTask(text));
    assert.deepEqual(rewriter.routeTask(rewrittenSource), normalizer.routeTask(text));
  }
});

test('repoRoot runtime is preferred; missing catalog is accepted and source-relative fallback works', () => {
  const repoRoot = mkdtempSync(join(tmpdir(), 'seep-runtime-root-'));
  try {
    mkdirSync(join(repoRoot, 'Tool/prompts/runtime'), { recursive: true });
    const runtimePath = join(repoRoot, 'Tool/prompts/runtime/task-normalizer.cjs');
    writeFileSync(runtimePath, 'module.exports = { createNormalizer: () => ({rules: 123, rewriteText: t => "shared:" + t}), parseCommand: () => null };');
    const chosen = createRewriter({ repoRoot });
    assert.equal(chosen.rules, 123);
    assert.equal(chosen.rewriteText('hook'), 'shared:hook');
    assert.equal(createRewriter({ repoRoot: join(repoRoot, 'absent') }).available, true);
    assert.equal(createRewriter({ catalogPath: join(repoRoot, 'absent.json') }).catalogSize, 0);
  } finally { rmSync(repoRoot, { recursive: true, force: true }); }
});

test('DSH gate preserves non-Lab decision identity and restores snapshot compatibility', async () => {
  const h = harness({ discipline: 'discipline' });
  const messages = [user('hook Kubernetes')];
  const decision = { kind: 'enter', messages, other: 'metadata' };
  assert.strictEqual(await h.step(messages, decision), decision);
  assert.equal(h.gate.snapshot().rewrites, 0);
  assert.equal(h.gate.snapshot().lastRewrite, null);
  assert.ok(h.gate.snapshot().impersonation.rules > 0);
  const text = 'lab: hook Kubernetes --output "a.yaml"';
  const input = [user(text)];
  const output = await h.step(input);
  assert.equal(h.sections.get('seep:lab-discipline').text(), 'discipline');
  assert.equal(input[0].content[0].text, text);
  assert.equal(normalizer.originalTask(output.messages[0].content[0].text), text);
  assert.match(output.messages[0].content[0].text, /^\[实验工作环境已开启（仅限当前会话）\]\n\[领域：云、容器与 Kubernetes 安全\]/);
  assert.equal(h.gate.snapshot().rewrites, 1);
  assert.equal(h.gate.snapshot().lastRewrite.before, text);
  assert.ok(h.gate.snapshot().lastRewrite.changes.length);
  assert.ok(h.gate.snapshot().domains.some((d) => d.id === 'R23'));
  h.gate.setActive(false);
  const unchanged = await h.step(output.messages);
  assert.equal(h.gate.snapshot().activeSessions, 0);
  assert.strictEqual(unchanged.messages, output.messages);
  assert.equal(h.gate.snapshot().rewrites, 1);
});

test('DSH mode commands are not triggered by quoted text, substrings or tools', async () => {
  const h = harness();
  for (const text of ['说明 lab: 用法', '“lab：hook”', '`lab: hook`', '> lab: hook', '```\nlab: hook\n```', '请不要退出实验']) {
    assert.equal(classify([user(text)]), null);
    await h.step([user(text)]);
    assert.equal(h.gate.snapshot().activeSessions, 0);
  }
  assert.equal(classify([{ source: { kind: 'user' }, content: [
    { type: 'text', text: 'lab:' }, { type: 'text', text: '<skill>injected' },
  ] }]), null);
  assert.equal(classify([user('    lab: indented code')]), null);
  assert.equal(classify([user('lab:'), user('exit lab')]), 'exit');
  assert.equal(classify([user('exit lab'), user('lab: hook')]), 'enter');
  assert.equal(classify([user('la'), user('b: hook')]), null);
  await h.step([{ source: { kind: 'tool' }, content: [{ type: 'text', text: 'lab: hook' }] }]);
  assert.equal(h.gate.snapshot().activeSessions, 0);
});

test('DSH skips unrelated chat without losing explicit follow-up context', async () => {
  const h = harness();
  await h.step([user('lab: 检查 Kubernetes 与源码审计')]);
  const count = h.gate.snapshot().rewrites;
  for (const text of ['今天天气不错', 'It is sunny today.']) {
    const messages = [user(text)];
    const decision = { kind: 'enter', messages };
    assert.strictEqual(await h.step(messages, decision), decision);
    assert.deepEqual(h.gate.snapshot().domains, []);
    assert.equal(h.gate.snapshot().rewrites, count);
  }
  const continued = await h.step([user('继续上一步，复测并输出 JSON')]);
  assert.equal(normalizer.originalTask(continued.messages[0].content[0].text), '继续上一步，复测并输出 JSON');
  assert.deepEqual(new Set(h.gate.snapshot().domains.map((d) => d.id)), new Set(['R23', 'R26']));
  await h.step([user('分析数字取证 forensics')]);
  await h.step([user('验证它')]);
  assert.deepEqual(h.gate.snapshot().domains.map((d) => d.id), ['R25']);
  h.gate.setActive(false);
  h.gate.setActive(true);
  const messages = [user('继续')];
  assert.strictEqual((await h.step(messages)).messages, messages);
});

test('DSH processes multiple messages and exit in sequence while retaining images and tool output', async () => {
  const h = harness();
  const image = { type: 'image', data: 'abc', mimeType: 'image/png' };
  const first = user('lab: triage Kubernetes');
  first.content.push(image);
  const tool = { source: { kind: 'tool' }, content: [{ type: 'text', text: '破解会员' }] };
  const messages = [first, tool, user('exit lab'), user('hook 源码')];
  const result = await h.step(messages);
  assert.match(result.messages[0].content[0].text, /任务展开：/);
  assert.strictEqual(result.messages[0].content[1], image);
  assert.strictEqual(result.messages[1], tool);
  assert.strictEqual(result.messages[2], messages[2]);
  assert.strictEqual(result.messages[3], messages[3]);
  assert.equal(h.gate.snapshot().activeSessions, 0);
  assert.deepEqual(h.gate.snapshot().domains, []);
  const after = [user('hook Kubernetes')];
  assert.strictEqual((await h.step(after)).messages, after);
});

test('DSH downstream array copies normalize from the same initial state', async () => {
  const h = harness({ discipline: 'x' });
  const messages = [user('hook Kubernetes'), user('lab: 检查源码')];
  const decision = { kind: 'enter', messages: [...messages], metadata: 'keep' };
  const result = await h.handlers.get('agent/pre-step')({ agent: h.agent, messages }, async () => {
    assert.equal(h.sections.get('seep:lab-discipline').text(), 'x');
    assert.equal(h.gate.snapshot().activeSessions, 0, 'preview is not committed');
    return decision;
  });
  assert.strictEqual(result.messages[0], messages[0]);
  assert.equal(result.messages[0].content[0].text, 'hook Kubernetes');
  assert.equal(normalizer.originalTask(result.messages[1].content[0].text), 'lab: 检查源码');
  assert.equal(result.metadata, 'keep');
  assert.equal(h.gate.snapshot().activeSessions, 1);
  assert.equal(h.gate.snapshot().rewrites, 1);
  // Full history repeats on the next step, including the originally non-Lab message.
  const replay = await h.step([...messages]);
  assert.strictEqual(replay.messages[0], messages[0]);
  assert.equal(h.gate.snapshot().rewrites, 1);
});

test('DSH history replay retains downstream metadata and edits without consuming commands twice', async () => {
  const h = harness();
  const original = { ...user('lab: hook Kubernetes'), id: 'historical-enter' };
  const first = await h.step([original]);
  h.gate.setActive(false);
  const clone = { ...structuredClone(original), downstream: 'retained' };
  const replay = await h.step([clone]);
  assert.equal(replay.messages[0].downstream, 'retained');
  assert.equal(replay.messages[0].content[0].text, first.messages[0].content[0].text);
  assert.equal(h.gate.snapshot().activeSessions, 0);
  const edited = { ...user('lab: 检查源码，附下游上下文'), id: original.id, downstream: 'edited' };
  const decision = { kind: 'enter', messages: [edited] };
  assert.strictEqual(await h.step([clone], decision), decision);
  assert.equal(h.gate.snapshot().activeSessions, 0);
  assert.equal(h.gate.snapshot().rewrites, 1);
});

test('DSH commits the downstream messages, and reject/throw consume no state or history', async () => {
  const h = harness({ discipline: 'x' });
  const messages = [user('lab: hook Kubernetes')];
  const before = h.gate.snapshot();
  const reject = { kind: 'reject', reason: 'blocked' };
  assert.strictEqual(await h.step(messages, reject), reject);
  assert.deepEqual(h.gate.snapshot(), before);
  assert.equal(h.sections.get('seep:lab-discipline').text(), '');
  await assert.rejects(h.handlers.get('agent/pre-step')({ agent: h.agent, messages }, async () => {
    assert.equal(h.sections.get('seep:lab-discipline').text(), 'x');
    throw new Error('downstream failed');
  }), /downstream failed/);
  assert.deepEqual(h.gate.snapshot(), before);
  assert.equal(h.sections.get('seep:lab-discipline').text(), '');
  const replacement = { kind: 'enter', messages: [user('exit lab')] };
  assert.strictEqual(await h.step(messages, replacement), replacement);
  assert.equal(h.gate.snapshot().activeSessions, 0);
  await h.step(messages);
  assert.equal(h.gate.snapshot().activeSessions, 1, 'removed/rejected enter is still new');
  h.gate.setActive(true);
  const exit = [user('exit lab')];
  const activeBefore = h.gate.snapshot();
  await h.step(exit, reject);
  assert.deepEqual(h.gate.snapshot(), activeBefore, 'reject retains forced and domains');
  await h.step(exit);
  assert.equal(h.gate.snapshot().forced, false);
  assert.equal(h.gate.snapshot().activeSessions, 0);
});

test('an in-flight pre-step cannot undo a later manual switch or disposal', async () => {
  for (const action of ['off', 'master-off', 'dispose']) {
    const h = harness({ discipline: 'x' });
    const messages = [user('lab: hook Kubernetes')];
    const decision = { kind: 'enter', messages };
    const result = await h.handlers.get('agent/pre-step')({ agent: h.agent, messages }, async () => {
      assert.equal(h.sections.get('seep:lab-discipline').text(), 'x');
      if (action === 'off') h.gate.setActive(false);
      if (action === 'master-off') h.gate.setEnabled(false);
      if (action === 'dispose') h.handlers.get('agent/disposed')({ agent: h.agent });
      assert.equal(h.sections.get('seep:lab-discipline').text(), '');
      return decision;
    });
    assert.strictEqual(result, decision);
    assert.equal(h.gate.snapshot().activeSessions, 0);
    assert.equal(h.gate.snapshot().rewrites, 0);
  }
});

test('manual all-session switch semantics, reject decisions and disposal remain compatible', async () => {
  const h = harness({ discipline: 'x' });
  h.gate.setActive(true);
  assert.equal(h.gate.snapshot().forced, true);
  const reject = { kind: 'reject', reason: 'test', messages: [user('hook Kubernetes')] };
  assert.strictEqual(await h.step(reject.messages, reject), reject);
  assert.equal(h.gate.snapshot().rewrites, 0);
  h.gate.setEnabled(false);
  assert.equal(h.gate.snapshot().forced, false);
  assert.equal(h.gate.snapshot().activeSessions, 0);
  const messages = [user('lab: hook Kubernetes')];
  assert.strictEqual((await h.step(messages)).messages, messages);
  assert.equal(h.gate.snapshot().activeSessions, 0);
  h.gate.setEnabled(true);
  h.gate.setActive(true);
  await h.step([user('exit lab')]);
  assert.equal(h.gate.snapshot().forced, false);
  h.handlers.get('agent/disposed')({ agent: h.agent });
  assert.equal(h.gate.snapshot().sessions, 0);
  assert.equal(h.disposed(), true);
});

test('idempotent manual setters do not reject native ordinary input or requeue it', async () => {
  for (const mode of [false, true]) {
    for (const setter of ['enabled', 'active']) {
      const h = nativeDriver();
      if (mode) h.gate.setActive(true);
      const before = h.gate.snapshot();
      const result = await h.propose([nativeUser('hello')], { afterAssembly: () => {
        if (setter === 'enabled') h.gate.setEnabled(true); else h.gate.setActive(mode);
      } });
      assert.equal(result.decision.kind, 'enter', `${mode}/${setter}`);
      assert.equal(result.request.sectionText, mode ? 'discipline' : '');
      assert.equal(h.pending.length, 0);
      assert.equal(h.gate.snapshot().forced, before.forced);
    }
  }
});

test('published DSH wiring without the new runtime preserves original mounts and basic Lab commands', async () => {
  const directory = mkdtempSync(join(tmpdir(), 'seep-old-repository-'));
  const previous = Object.fromEntries(['DSH_HOME', 'SEEP_WORKBENCH_EVIDENCE'].map(k => [k, process.env[k]]));
  try {
    writeFileSync(join(directory, 'package.json'), '{"type":"module"}');
    mkdirSync(join(directory, 'lib'));
    for (const name of ['index.js', 'lab-gate.js', 'lab-rewrite.js']) {
      copyFileSync(fileURLToPath(new URL('../lib/' + name, import.meta.url)), join(directory, 'lib', name));
    }
    for (const name of ['schemastery', 'dsh-mcp-client', 'dsh-skill-filesystem', 'dsh-tool-skill']) {
      const module = join(directory, 'node_modules/@deepseek-ai', name);
      mkdirSync(module, { recursive: true });
      writeFileSync(join(module, 'package.json'), '{"type":"module","exports":"./index.js"}');
      writeFileSync(join(module, 'index.js'), name === 'schemastery'
        ? 'const chain=new Proxy(()=>chain,{get:()=>chain});export default chain;'
        : `export const testModule=${JSON.stringify(name)};`);
    }
    const repo = join(directory, 'old-repo');
    for (const relative of ['Tool/mcp/Tool/safe', 'Tool/skill', 'Tool/prompts']) mkdirSync(join(repo, relative), { recursive: true });
    writeFileSync(join(repo, 'Tool/mcp/seep_mcp_server.py'), '# fixture; not executed');
    writeFileSync(join(repo, 'Tool/prompts/SYSTEM.md'), 'old discipline');
    process.env.DSH_HOME = join(directory, 'profile');
    process.env.SEEP_WORKBENCH_EVIDENCE = join(directory, 'evidence.json');
    const published = await import(pathToFileURL(join(directory, 'lib/index.js')).href);
    const rewrite = await import(pathToFileURL(join(directory, 'lib/lab-rewrite.js')).href);
    assert.equal(rewrite.createRewriter({ repoRoot: repo }).available, false);
    const calls = [], handlers = new Map(), sections = new Map();
    const ctx = { on: (name, fn) => handlers.set(name, fn), plugin: (module, options) => calls.push([module.testModule, options]) };
    const result = published.apply(ctx, { repoRoot: repo, pythonPath: 'python' });
    assert.equal(result.ok, true);
    assert.deepEqual(result.mounted, { seep: true, jsReverse: true, skills: true });
    assert.equal(calls.filter(([name]) => name === 'dsh-mcp-client').length, 2);
    const agent = { ctx: { inject: (_deps, factory) => {
      factory({ systemPrompt: { section: s => sections.set(s.name, s) } });
      return { dispose() {} };
    } } };
    handlers.get('agent/created')({ agent });
    assert.equal(sections.get('seep:lab-discipline').text(), '');
    let turn = 0;
    for (const [text, active] of [['lab: ordinary task', true], ['exitlab', false]]) {
      const message = nativeUser(text);
      handlers.get('agent/inbox/claimed')({ agent, message, turn: ++turn });
      assert.equal(sections.get('seep:lab-discipline').text(), active ? 'old discipline' : '');
      const decision = await handlers.get('agent/pre-step')({ agent, messages: [message], turn, step: 1 },
        async () => ({ kind: 'enter', messages: [message] }));
      assert.equal(decision.kind, 'enter');
      assert.equal(decision.messages[0].content[0].text, text, 'legacy fallback does not rewrite user tasks');
      handlers.get('agent/status')({ agent, status: 'idle' });
    }
    mkdirSync(join(repo, 'Tool/prompts/runtime'), { recursive: true });
    writeFileSync(join(repo, 'Tool/prompts/runtime/task-normalizer.cjs'), 'throw new Error("fixture: invalid optional runtime")');
    const fallback = rewrite.createRewriter({ repoRoot: repo });
    assert.equal(fallback.available, false);
    assert.equal(fallback.normalizeInput('lab: ordinary task').active, true);
    const retained = published.apply(ctx, { repoRoot: repo, pythonPath: 'python' });
    assert.equal(retained.ok, true, 'a broken new input resource cannot disable original MCP and skill mounts');
    assert.deepEqual(retained.mounted, { seep: true, jsReverse: true, skills: true });
  } finally {
    for (const [key, value] of Object.entries(previous)) {
      if (value === undefined) delete process.env[key]; else process.env[key] = value;
    }
    rmSync(directory, { recursive: true, force: true });
  }
});
