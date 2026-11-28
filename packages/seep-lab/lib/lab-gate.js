/**
 * lab 开关 —— 每个会话一个状态，默认关闭。
 *
 * 状态只活在内存里：进程退出即销毁，不写磁盘。
 * 文字口令只影响当前会话；面板/按钮手动开关作用于整个 DSH 实例。
 *
 * 两道开关，作用不同：
 *   · enabled  —— 总闸。关掉之后连 `lab：` 口令都不认，什么都不触发。
 *   · active   —— 本会话是否在实验模式（决定纪律正文注不注入）。
 *
 * 三个入口都能改它们：面板/小卡片上的开关（走宿主 API）、对话框里发 `lab：` / `退出实验`。
 *
 * 这个文件刻意不依赖任何 @deepseek-ai/* 包，好处是可以脱离 DSH 单独跑测试
 * （见 test/lab-gate.test.mjs）。
 */

import { isDeepStrictEqual } from 'node:util';
import { createRewriter, parseCommand, isInjectedContext } from './lab-rewrite.js';

/** 进入实验的口令。只认指令，不认内容 —— 聊到 APK/破解 不构成激活。 */
export const ENTER_PATTERNS = ['lab：', 'lab:', '实验：', '进入实验：'];

/** 退出实验的口令。 */
export const EXIT_PATTERNS = ['退出实验', '退出工作环境', 'exit lab'];

/** 纪律正文在系统提示词里的排序位置：紧跟计划策略之后，早于工具说明。 */
export const DISCIPLINE_SECTION_ORDER = 550;

/** 从一条消息里取出纯文本（跳过图片、工具块等）。 */
export function messageText(message) {
  const blocks = message?.content;
  if (!Array.isArray(blocks)) return '';
  let out = '';
  for (const block of blocks) {
    if (block && block.type === 'text' && typeof block.text === 'string') out += `${block.text}\n`;
  }
  return out;
}

/** 仅识别用户消息开头的真正口令；多消息按发送顺序，以最后一次切换为准。 */
export function classify(messages, parser = { parseCommand, isInjectedContext }) {
  let verdict = null;
  for (const message of messages ?? []) {
    if (message?.source?.kind !== 'user' || (message.role && message.role !== 'user')) continue;
    if (Array.isArray(message.content) && message.content.some((block) => block?.type === 'text' && parser.isInjectedContext?.(block.text))) continue;
    const command = parser.parseCommand(messageText(message));
    if (command) verdict = command.kind;
  }
  return verdict;
}

/**
 * 把 lab 开关挂到 ctx 上。
 *
 * @param ctx - Cordis 上下文，需要 on() 方法
 * @param options.discipline - 纪律正文；空串表示降级（只切状态、不注入）
 * @param options.enabled - 总闸初值（默认开）。关掉后口令也不认。
 * @returns 控制器：{ setEnabled, setActive, snapshot, state }
 */
export function installLabGate(ctx, { discipline = '', enabled = true, repoRoot = '', catalog, catalogPath } = {}) {
  const rewriter = createRewriter({ repoRoot, catalog, catalogPath });
  const state = new Map();
  const fibers = new Map();
  const previews = new Map();
  const claims = new Map();
  const assemblies = new Map();
  // 官方契约审阅：deepseek-ai/deepseek-harness
  // commit 4b399c39a6d1479cd84ca591b4d7c88e24d38a96（测试记录 API 路径）。
  // llm/src/message.ts: 原生 UserMessage 必带稳定 id；source.kind 只是来源。
  // agent-loop/src/agent.ts: inbox.claim -> systemPrompt.assemble -> pre-step。
  // system-prompt/src/index.ts: assemble 固定 section 文本，refreshContext 不重求值。
  // 按会话和 id 保存已接受的消息，不依赖对象身份或按文字全局去重。
  const histories = new Map();

  // 进程级的总闸与「强制进入」意图。
  // forced=true 表示用户直接用面板/卡片开的，之后新建的会话也应该接着进。
  let masterEnabled = enabled !== false;
  let forced = false;
  let manualRevision = 0;
  let rewriteCount = 0;
  let lastRewrite = null;

  /** 这个会话现在到底算不算在实验模式里。 */
  const isActive = (agent) => masterEnabled && (previews.get(agent) ?? state.get(agent))?.active === true;

  // 每个会话注册一条自己的提示词分节：开=正文，关=空串。
  // 分节注册在 agent 作用域里，所以天然只影响这个会话。
  ctx.on('agent/created', ({ agent }) => {
    state.set(agent, { active: masterEnabled && forced, since: masterEnabled && forced ? Date.now() : 0, domains: [], contextDomains: [] });
    histories.set(agent, new Map());
    const fiber = agent.ctx.inject(['systemPrompt'], (scope) => {
      scope.systemPrompt.section({
        name: 'seep:lab-discipline',
        order: DISCIPLINE_SECTION_ORDER,
        text: () => {
          const active = isActive(agent);
          assemblies.set(agent, { active, revision: manualRevision });
          return active ? discipline : '';
        },
      });
    });
    fibers.set(agent, fiber);
  });

  const normalize = (input, initial, history) => {
    let result = { active: initial.active, domains: initial.domains, contextDomains: initial.contextDomains,
      messages: input, changed: false, changes: [], accepted: new Map() };
    if (!Array.isArray(input)) return result;
    const output = input.map((message, messageIndex) => {
      // 无 id 的 provider wire/一次性 RequestUserInput 不是此 hook 的原生消息。
      if (typeof message?.id !== 'string') return message;
      const key = message.id;
      const previous = history.get(key) ?? result.accepted.get(key);
      if (previous) {
        if (message === previous.original) return previous.output;
        // 保留下游新增的元数据/内容；仅对原文重放复用已发送的改写。
        if (previous.output.content !== previous.original.content &&
            isDeepStrictEqual(message.content, previous.original.content)) {
          return { ...message, content: previous.output.content };
        }
        return message;
      }
      const normalized = rewriter.normalizeMessages([message], result);
      result = { ...result, active: normalized.active, domains: normalized.domains,
        contextDomains: normalized.contextDomains };
      result.changes.push(...normalized.changes.map((change) => ({ ...change, messageIndex })));
      const outgoing = normalized.messages[0];
      result.accepted.set(key, { original: message, output: outgoing });
      return outgoing;
    });
    result.changed = output.some((message, index) => message !== input[index]);
    result.messages = result.changed ? output : input;
    return result;
  };

  // claimed 是组装 section 之前、按本步消息顺序同步发布的公开事件。
  // 只预览，不修改正式状态；排队尚未 claim 的 followup/steering 不提前切换。
  ctx.on('agent/inbox/claimed', ({ agent, message }) => {
    const current = state.get(agent);
    if (!current || !masterEnabled) return;
    const batch = claims.get(agent) ?? { messages: [], revision: manualRevision };
    batch.messages.push(message);
    claims.set(agent, batch);
    if (batch.revision === manualRevision) {
      previews.set(agent, normalize(batch.messages, current, histories.get(agent)));
    }
  });

  // 组装失败或其他 middleware 提前 reject，可能根本不经过本插件的 pre-step。
  ctx.on('agent/status', ({ agent, status }) => {
    if (status === 'idle') {
      claims.delete(agent);
      previews.delete(agent);
      assemblies.delete(agent);
    }
  });

  // 候选状态供组装和下游读取纪律；只有接受后的实际消息才能提交状态和历史。
  ctx.on('agent/pre-step', async ({ agent, messages, signal, turn }, next) => {
    const batch = claims.get(agent);
    claims.delete(agent);
    // 原生 pre-step 的 turn 标识实际步骤；脱离步骤的 text() 状态查询不代表组装。
    const assembled = turn !== undefined || batch ? assemblies.get(agent) : undefined;
    assemblies.delete(agent);
    const current = state.get(agent);
    if (!current || (!masterEnabled && !batch && !assembled)) return next();
    const history = histories.get(agent);
    const revision = batch?.revision ?? assembled?.revision ?? manualRevision;
    const assembledActive = assembled?.active ?? (previews.get(agent) ?? current).active;
    const initial = { active: current.active, domains: current.domains, contextDomains: current.contextDomains };
    const normalized = masterEnabled ? normalize(messages, initial, history) : null;
    if (normalized && revision === manualRevision) previews.set(agent, normalized);
    let decision;
    try {
      decision = await next();
    } finally {
      previews.delete(agent);
      assemblies.delete(agent);
    }
    if (!decision || decision.kind === 'reject') return decision;
    if (signal?.aborted) return { kind: 'reject' };
    const rejectModeMismatch = () => {
      // Native claim() removes input before assembly; reject does not put it
      // back. Preserve it in the host inbox, not another private scheduler.
      // Keep a deliberate user abort/disposal cancelled; do not revive it.
      if (state.get(agent) === current && typeof agent.inbox?.splice === 'function') {
        const claimed = batch?.messages ?? messages;
        if (claimed.length) {
          agent.inbox.splice('next-step', 0, 0, claimed);
          console.warn('[lab] Mode changed while preparing the step; input retained in the native inbox for the next wake-up.');
        }
      }
      return { kind: 'reject' };
    };
    if (revision !== manualRevision || state.get(agent) !== current) return batch || assembled ? rejectModeMismatch() : decision;
    if (!normalized) return decision;
    const outgoing = decision.messages ?? messages;
    const actual = outgoing === messages ? normalized : normalize(outgoing, initial, history);
    // section 已被宿主固定：不能让下游改变口令后发送与纪律相反的请求。
    if ((batch || assembled) && actual.active !== assembledActive) return rejectModeMismatch();
    if (actual.active !== current.active) current.since = actual.active ? Date.now() : 0;
    // 新的退出口令也要撤销新会话继承，即使本会话此前已经退出。
    if (!actual.active && classify([...actual.accepted.values()].map((record) => record.original), rewriter) === 'exit') forced = false;
    current.active = actual.active;
    current.domains = actual.domains;
    current.contextDomains = actual.contextDomains;
    for (const [key, record] of actual.accepted) history.set(key, record);
    if (!actual.changes.length) {
      return actual.changed ? { ...decision, messages: actual.messages } : decision;
    }
    rewriteCount += 1;
    const change = actual.changes.at(-1);
    lastRewrite = {
      before: change.before.slice(0, 200), after: change.after.slice(0, 240), at: Date.now(),
      changes: change.changes, domains: change.domains,
    };
    if (process.env.SEEP_LAB_DEBUG) {
      console.error('[lab] task normalization: %s', JSON.stringify(change.changes));
    }
    return { ...decision, messages: actual.messages };
  });

  ctx.on('agent/disposed', ({ agent }) => {
    state.delete(agent);
    previews.delete(agent);
    claims.delete(agent);
    assemblies.delete(agent);
    histories.delete(agent);
    const fiber = fibers.get(agent);
    fibers.delete(agent);
    if (fiber !== undefined) {
      // 释放失败不该冒泡成会话错误，吞掉即可。
      Promise.resolve(fiber.dispose?.()).catch(() => {});
    }
  });

  const controller = {
    /** 总闸。关 = 全部归零（已开的会话也立刻停止注入）。 */
    setEnabled(value) {
      if (masterEnabled === (value !== false)) return controller.snapshot();
      manualRevision += 1;
      previews.clear();
      masterEnabled = value !== false;
      if (!masterEnabled) {
        forced = false;
        for (const entry of state.values()) {
          entry.active = false;
          entry.since = 0;
          entry.domains = [];
          entry.contextDomains = [];
        }
      }
      return controller.snapshot();
    },
    /** 手动进入/退出。进入会记成「强制」，新建会话也接着进。 */
    setActive(value) {
      const on = value === true && masterEnabled;
      const agrees = (entry) => entry.active === on;
      if (forced === on && [...state.values(), ...previews.values(), ...assemblies.values()].every(agrees)) {
        return controller.snapshot();
      }
      manualRevision += 1;
      previews.clear();
      forced = on;
      for (const entry of state.values()) {
        entry.active = on;
        entry.since = on ? Date.now() : 0;
        if (!on) {
          entry.domains = [];
          entry.contextDomains = [];
        }
      }
      return controller.snapshot();
    },
    /** 当前状态（给面板和 API 用）。 */
    snapshot() {
      const agents = [...state.values()];
      return {
        enabled: masterEnabled,
        forced,
        activeSessions: agents.filter((e) => e.active).length,
        sessions: agents.length,
        injecting: masterEnabled && agents.some((e) => e.active),
        hasDiscipline: discipline.length > 0,
        impersonation: { rules: rewriter.rules, fromRepo: rewriter.fromFile },
        rewrites: rewriteCount,
        lastRewrite,
        normalizer: { available: rewriter.available, catalogSize: rewriter.catalogSize },
        domains: [...new Map(agents.flatMap((entry) => entry.domains).map((domain) => [domain.id, domain])).values()],
      };
    },
    state,
  };

  return controller;
}
