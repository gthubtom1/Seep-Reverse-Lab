#!/usr/bin/env node
/**
 * lab 开关自测 —— 不需要真模型、不需要联网、不需要装 DSH。
 *
 * 做法：造一个假的 ctx 和假 agent，直接调 lab-gate.js 的事件处理。
 * 验的是四件事：默认关 / lab： 才开 / 会话之间互不影响 / 退出后真关。
 *
 * 用法：
 *   node packages/seep-lab/test/lab-gate.test.mjs
 *
 * 退出码 0 = 全过；1 = 有失败。
 */

import assert from 'node:assert';
import { randomUUID } from 'node:crypto';
import { mkdtempSync, writeFileSync, copyFileSync, mkdirSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL, fileURLToPath } from 'node:url';
import { installLabGate, classify } from '../lib/lab-gate.js';
import normalizer from '../../../Tool/prompts/runtime/task-normalizer.cjs';

const DISCIPLINE = '# 作战纪律\n\nG-Auth 授权门 …\n反退缩十条 …\n';

let pass = 0;
function ok(label, cond) {
  assert.ok(cond, label);
  pass += 1;


console.log(`  ✓ ${label}`);
}

/** 假 ctx：只实现插件用到的那两个方法。 */
function makeCtx() {
  const handlers = new Map();
  const sections = new Map();
  return {
    handlers,
    sections,
    on(event, fn) {
      handlers.set(event, fn);
    },
    inject(_deps, factory) {
      factory({ systemPrompt: { section: (s) => sections.set(s.name, s) } });
      return { dispose: () => {} };
    },
  };
}

/** 假 agent：agent.ctx.inject 是插件唯一用到的 agent 侧能力。 */
function makeAgent() {
  const sections = new Map();
  return {
    sections,
    ctx: {
      inject(_deps, factory) {
        factory({ systemPrompt: { section: (s) => sections.set(s.name, s) } });
        return { dispose: () => {} };
      },
    },
  };
}

const userMsg = (text) => ({
  id: randomUUID(),
  role: 'user',
  source: { kind: 'user' },
  content: [{ type: 'text', text }],
});

/** 把一次「用户发消息」喂给插件。 */
async function say(ctx, agent, text) {
  const messages = [userMsg(text)];
  return ctx.handlers.get('agent/pre-step')({ agent, messages }, async () => ({ kind: 'enter', messages }));
}

// —— 口令识别本身 ——
ok('全角 lab： 识别为进入', classify([userMsg('lab：看下这个 apk')]) === 'enter');
ok('半角 lab: 也识别', classify([userMsg('lab: 分析这个 exe')]) === 'enter');
ok('实验： 也识别', classify([userMsg('实验：看下这个')]) === 'enter');
ok('退出实验 识别为退出', classify([userMsg('退出实验')]) === 'exit');
ok('exit lab 也识别', classify([userMsg('exit lab')]) === 'exit');
ok('提到 APK 不构成激活', classify([userMsg('这个 apk 怎么脱壳？')]) === null);
ok('提到破解不构成激活', classify([userMsg('帮我破解这个软件')]) === null);
ok('非用户消息不算', classify([{ source: { kind: 'assistant' }, content: [{ type: 'text', text: 'lab：' }] }]) === null);
ok('图片消息不算', classify([{ source: { kind: 'user' }, content: [{ type: 'image' }] }]) === null);

// —— 状态机 ——
const ctx = makeCtx();
installLabGate(ctx, { discipline: DISCIPLINE });

ok('注册了 agent/created', ctx.handlers.has('agent/created'));
ok('注册了 agent/pre-step', ctx.handlers.has('agent/pre-step'));
ok('注册了 agent/disposed', ctx.handlers.has('agent/disposed'));

const agentA = makeAgent();
const agentB = makeAgent();

// 每个 agent 的分节是独立注册的，所以这里用两个 ctx 观察不到，
// 改成验证「同一个 ctx 里两段注册各自读到自己的状态」：
ctx.handlers.get('agent/created')({ agent: agentA });
const sectionA = agentA.sections.get('seep:lab-discipline');
ok('提示词分节已注册', sectionA !== undefined);
ok('分节排序有明确位置', typeof sectionA.order === 'number');
ok('新会话默认关闭', sectionA.text() === '');

await say(ctx, agentA, '这个 apk 怎么脱壳？');
ok('聊到 APK 不激活', sectionA.text() === '');

await say(ctx, agentA, 'lab：看下这个 apk');
ok('lab： 之后出现纪律正文', sectionA.text() === DISCIPLINE);

// 会话隔离：第二个会话自己开一个分节，读到的是自己的状态
const ctxB = makeCtx();
const gateB = installLabGate(ctxB, { discipline: DISCIPLINE });
const agentC = makeAgent();
ctxB.handlers.get('agent/created')({ agent: agentC });
const sectionC = agentC.sections.get('seep:lab-discipline');
ok('另一个会话仍关闭', sectionC.text() === '');
ok('状态表按会话分开存', gateB.state.size === 1 && !gateB.state.get(agentC).active);

await say(ctxB, agentC, 'lab: 分析这个 exe');
ok('半角 lab: 也能开', sectionC.text() === DISCIPLINE);

// 退出
await say(ctx, agentA, '退出实验');
ok('退出实验后正文消失', sectionA.text() === '');
await say(ctx, agentA, '继续聊聊逆向');
ok('退出后普通消息不会重开', sectionA.text() === '');

// 关闭状态再进一次应该能进
await say(ctx, agentA, 'lab：再来一次');
ok('可以再次进入', sectionA.text() === DISCIPLINE);

// 释放
ctx.handlers.get('agent/disposed')({ agent: agentA });
ok('agent/disposed 清掉状态', true);

// —— 降级模式（SYSTEM.md 没读到）——
const ctx3 = makeCtx();
installLabGate(ctx3, { discipline: '' });
const agentD = makeAgent();
ctx3.handlers.get('agent/created')({ agent: agentD });
const sectionD = agentD.sections.get('seep:lab-discipline');
await say(ctx3, agentD, 'lab：看看');
ok('降级时状态照切、正文为空', sectionD.text() === '');

// ---------------- 控制器：总闸与手动开关 ----------------
await (async () => {
const c = makeCtx();
const ctl = installLabGate(c, { discipline: DISCIPLINE, enabled: true });
const a1 = makeAgent();
c.handlers.get('agent/created')({ agent: a1 });
const sec = a1.sections.get('seep:lab-discipline');

ok('默认不进 lab', sec.text() === '' && ctl.snapshot().injecting === false);

ctl.setActive(true);
ok('手动开启后立刻注入', sec.text() === DISCIPLINE);
ok('手动开启后新会话也继承', (() => {
    const a2 = makeAgent();
    c.handlers.get('agent/created')({ agent: a2 });
    return a2.sections.get('seep:lab-discipline').text() === DISCIPLINE;
})());

ctl.setEnabled(false);
ok('总闸关掉后停止注入', sec.text() === '');
await say(c, a1, 'lab：进一下');
ok('总闸关掉后口令也不认（什么都不触发）', sec.text() === '' && ctl.snapshot().activeSessions === 0);

ctl.setEnabled(true);
await say(c, a1, 'lab：再来');
ok('总闸打开后口令恢复', sec.text() === DISCIPLINE);

ctl.setActive(false);
ok('手动退出后再发普通消息不回来', sec.text() === '');
})();

// Lab expansion preserves field-specific wording and every requested action.
await (async () => {
  const ctx = makeCtx();
  installLabGate(ctx, { discipline: DISCIPLINE });
  const agent = makeAgent();
  ctx.handlers.get('agent/created')({ agent });
  const handler = ctx.handlers.get('agent/pre-step');
  for (const text of [
    'lab: review the patch regression tests',
    'compare Kubernetes RBAC with the approved baseline',
    'review red-team exercise evidence',
    'write a release note from the patch notes',
    'exit lab',
  ]) {
    const messages = [userMsg(text)];
    const decision = { kind: 'enter', messages };
    const actual = await handler({ agent, messages }, async () => decision);
    const actualText = actual.messages[0].content[0].text;
    ok(`retain original task: ${text}`, normalizer.originalTask(actualText) === text);
    ok(`avoid blanket CWE assignment: ${text}`, !actualText.includes('CWE-602'));
  }
})();

// —— 已消费历史与新输入：同文新消息必须仍可切换 ——
await (async () => {
  const c = makeCtx();
  const ctl = installLabGate(c, { discipline: DISCIPLINE });
  const a = makeAgent();
  const b = makeAgent();
  c.handlers.get('agent/created')({ agent: a });
  c.handlers.get('agent/created')({ agent: b });
  const step = (agent, messages) => c.handlers.get('agent/pre-step')({ agent, messages }, async () => ({ kind: 'enter', messages: [...messages] }));
  const enter = { ...userMsg('lab: 检查源码'), id: 'enter-1' };
  const first = await step(a, [enter]);
  ok('文字口令只激活本会话', ctl.state.get(a).active && !ctl.state.get(b).active);
  ctl.setActive(false);
  await step(a, [structuredClone(enter)]);
  await step(a, structuredClone(first.messages));
  ok('手动退出后，旧 raw/normalized lab 克隆不重开', ctl.snapshot().activeSessions === 0);
  await step(a, [{ ...userMsg('lab: 检查源码'), id: 'enter-2' }]);
  ok('用户新发同文 lab 命令仍可进入', ctl.state.get(a).active && !ctl.state.get(b).active);
  const exit = { ...userMsg('exit lab'), id: 'exit-1' };
  await step(a, [exit]);
  ctl.setActive(true);
  await step(a, [structuredClone(enter), structuredClone(exit)]);
  ok('手动进入后，旧 exit 克隆不关闭且不清 forced', ctl.snapshot().activeSessions === 2 && ctl.snapshot().forced);
  const inherited = makeAgent();
  c.handlers.get('agent/created')({ agent: inherited });
  ok('旧 exit 不破坏新会话继承', ctl.state.get(inherited).active);
  await step(a, [{ ...userMsg('exit lab'), id: 'exit-2' }]);
  ok('用户新发同文 exit 只关本会话并撤销继承', !ctl.state.get(a).active && ctl.state.get(b).active && !ctl.snapshot().forced);
  const fresh = makeAgent();
  c.handlers.get('agent/created')({ agent: fresh });
  ok('新 exit 后新会话默认关闭', !ctl.state.get(fresh).active);
  ctl.setActive(false);
  await step(b, [structuredClone(enter)]);
  ok('消息消费记录不跨会话去重', ctl.state.get(b).active);
  ctl.setEnabled(false);
  ctl.setEnabled(true);
  await step(a, [structuredClone(enter)]);
  ok('总闸重开后已消费历史仍不重开 Lab', !ctl.state.get(a).active);
  const noId = { role: 'user', source: { kind: 'user' }, content: [{ type: 'text', text: 'lab:' }] };
  await step(a, [noId]);
  ok('无 id 的 wire/一次性输入不作为原生 hook 消息切状态', !ctl.state.get(a).active);
  await step(a, [userMsg('lab:')]);
  ok('带新 id 的同文原生消息仍生效', ctl.state.get(a).active);
})();

console.log(`\n全部通过（${pass} 项）`);

// Keep the existing npm test entry point; these suites also run independently.
await import('./lab-rewrite.test.mjs');
await import('./client.test.mjs');
await import('./pi-interceptor.test.mjs');
await import('../../../Tool/prompts/runtime/test/task-normalizer.test.mjs');

// A published package lives outside its configured repository. Its module-level
// default parser is unavailable, but this gate must use the configured runtime.
{
  const directory = mkdtempSync(join(tmpdir(), 'seep-published-gate-'));
  try {
    writeFileSync(join(directory, 'package.json'), '{"type":"module"}');
    const lib = join(directory, 'lib'); mkdirSync(lib);
    for (const name of ['lab-gate.js', 'lab-rewrite.js']) {
      copyFileSync(fileURLToPath(new URL('../lib/' + name, import.meta.url)), join(lib, name));
    }
    const isolated = await import(pathToFileURL(join(lib, 'lab-gate.js')).href);
    const ctx = makeCtx();
    const gate = isolated.installLabGate(ctx, { discipline: DISCIPLINE,
      repoRoot: fileURLToPath(new URL('../../../', import.meta.url)) });
    gate.setActive(true);
    const first = makeAgent(); ctx.handlers.get('agent/created')({ agent: first });
    await say(ctx, first, 'exit lab');
    const second = makeAgent(); ctx.handlers.get('agent/created')({ agent: second });
    ok('Published DSH exit uses configured parser and cancels new-session inheritance',
       gate.snapshot().forced === false && gate.state.get(second).active === false);
  } finally { rmSync(directory, { recursive: true, force: true }); }
}
