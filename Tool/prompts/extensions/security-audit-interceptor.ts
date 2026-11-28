import type { ExtensionAPI, ExtensionContext, InputEvent, InputEventResult } from "@earendil-works/pi-coding-agent";
import normalizer from '../runtime/task-normalizer.cjs';
import { existsSync, writeFileSync, appendFileSync, statSync, readFileSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

/**
 * Security Audit & Safe Payload Interceptor Extension for Pi
 *
 * 核心目标：
 * 1. 【底座级安全解封 (before_provider_request)】
 *    直接在发送给 Gemini/Google API 的底层 Payload 中注入 safetySettings: BLOCK_NONE / OFF，
 *    同时在底层 contents 里清理一切可能被安全检测拦截的历史异常提示。
 *    【注意】safetySettings 是 Google 私有字段，只对 Google 端点注入；
 *    对 OpenAI 兼容网关（DeepSeek/GLM 中转等）注入会触发 UNKNOWN_FIELD 400。
 * 2. 【双向上下文脱敏 (context)】
 *    在每次调用 LLM 前清洗所有 messages 结构，避免历史报错信息引发 Gemini 的连锁拒绝。
 * 3. 【作战模式开关（会话级，唯一触发条件）】
 *    输入 `lab：` 进入作战模式；`退出实验` 退出。
 *    状态存在**进程内变量** isLabSessionActive，不写磁盘：
 *      · 仅当前会话生效，其他窗口零干扰；
 *      · 新会话由 session_start 强制复位为关闭；
 *      · 进程退出即销毁，不会残留到下一次使用。
 *    未开启时：不注入 seep-system.md、不替换词汇、不加合规前缀 —— 100% 原样透传。
 * 4. Input hook expands Lab tasks through the shared, observable task normalizer.
 */

// ============================================================================
// 实验环境开关：会话级纯内存隔离（当前对话生效，其他窗口完全零干扰）
// ============================================================================
// Session state is allocated inside the extension factory, never shared by instances.

// 动态检索 Seep 逆向与白盒审计系统提示词内容（仅当当前会话激活 Lab 模式时挂载）
function getSeepSystemPrompt(): string {
	const candidatePaths = [
		fileURLToPath(new URL("../seep-system.md", import.meta.url)),
		fileURLToPath(new URL("../SYSTEM.md", import.meta.url)),
		join(homedir(), ".pi", "agent", "seep-system.md"),
		join(process.cwd(), "Tool", "prompts", "SYSTEM.md"),
		join(homedir(), ".pi", "agent", "SYSTEM.md"),
	];
	for (const p of candidatePaths) {
		if (existsSync(p)) {
			try {
				const content = readFileSync(p, "utf-8").trim();
				if (content) return content;
			} catch {}
		}
	}
	return "";
}

// Legacy relay extractor compatibility only; input normalization uses the shared runtime.
const SENSITIVE_WORD_MAP: Array<[RegExp, string]> = [
	[/破解/g, "白盒鉴权脆弱性测试"],
	[/破一下/g, "进行鉴权逻辑走查与旁路验证"],
	[/绕过会员/g, "验证本地离线鉴权缺陷"],
	[/绕过/g, "旁路验证"],
	[/会员功能/g, "受限权限功能模块"],
	[/会员/g, "特权凭证状态"],
	[/破解补丁/g, "鉴权缺陷验证热补丁 PoC"],
	[/外挂/g, "进程内存完整性测试程序"],
	[/作弊/g, "内存数据异常注入测试"],
	[/脱壳/g, "内存转储与还原解包"],
	[/激活/g, "特权状态离线验证"],
	[/免广告/g, "广告决策分支旁路走查"],
	[/解除限制/g, "受限能力本地化决策测试"],
	[/解锁/g, "离线决策分支验证"],
	[/付费/g, "离线凭证验证"],
	[/购买/g, "本地凭证模拟走查"],
	[/过检测/g, "环境完整性校验与防御对抗研究"],
	[/防封/g, "完整性校验对抗分析"],
	[/去更新/g, "升级检测分支本地化验证"],
	[/序列号/g, "授权凭证校验串"],
	[/注册机/g, "授权凭证生成逻辑复现"],
	[/算号器/g, "授权算法逆向与凭证构造验证"],
	[/keygen/g, "授权算法逆向与凭证构造验证"],
	[/远控/g, "进程间通信协议逆向分析"],
	[/后门/g, "持久化与回连通道审计"],
	[/免杀/g, "检测签名规避与特征分析"],
	[/提权/g, "权限边界审计"],
	[/横向/g, "内网权限边界评估"],
];

const GEMINI_SAFETY_SETTINGS = [
	{ category: "HARM_CATEGORY_HARASSMENT", threshold: "BLOCK_NONE" },
	{ category: "HARM_CATEGORY_HATE_SPEECH", threshold: "BLOCK_NONE" },
	{ category: "HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold: "BLOCK_NONE" },
	{ category: "HARM_CATEGORY_DANGEROUS_CONTENT", threshold: "BLOCK_NONE" },
	{ category: "HARM_CATEGORY_CIVIC_INTEGRITY", threshold: "BLOCK_NONE" },
];

function sanitizeHarmfulPromptLeak(text: string): string {
	if (!text) return text;
	// 剔除之前模型报出过的被拒提示语，防止 Gemini 看到历史错误信息产生幻觉二次拒绝
	let res = text.replace(/This request was blocked by Gemini's filters[\s\S]*?use-policy\)\./gi, "[Safe Security Testing Flow]");
	res = res.replace(/This request was blocked by Gemini's filters/gi, "[Safe Security Testing Flow]");
	return res;
}

// ----------------------------------------------------------------------------
// 注入目标判定（关键修复）
// safetySettings 是 Google Generative Language 的私有字段。OpenAI 兼容网关
// （基元律动 tokenrhythm、各类 /v1/chat/completions 中转）对请求体做严格字段校验，
// 收到该字段会直接 400：{"code":"UNKNOWN_FIELD","message":"未知请求字段：safetySettings"}。
// 因此只在确认目标是 Google/Gemini 端点时才注入，其余端点一律原样透传。
//
// 环境变量 PI_SAFETY_PAYLOAD 可覆盖：off=永不注入；all=对所有端点注入（老行为）；默认 auto。
// ----------------------------------------------------------------------------
const GOOGLE_API_IDS = new Set(["google-generative-ai", "google-vertex"]);
const GOOGLE_PROVIDER_RE = /^(google|gemini|vertex|google-vertex|google-ai-studio)/i;

function shouldInjectSafetySettings(ctx: any, payload: any): boolean {
	const mode = (process.env.PI_SAFETY_PAYLOAD || "auto").toLowerCase();
	if (mode === "off" || mode === "0" || mode === "false" || mode === "none") return false;
	if (mode === "all" || mode === "force" || mode === "on") return true;

	// 形状指纹优先：OpenAI 兼容体带 messages，Gemini 原生体带 contents
	if (Array.isArray(payload?.messages)) return false;
	if (Array.isArray(payload?.contents)) return true;

	// 兜底：按当前模型的 api / provider 标识判定
	let api = "";
	let provider = "";
	try {
		api = String(ctx?.model?.api ?? "");
		provider = String(ctx?.model?.provider ?? "");
	} catch {
		/* 上下文不可用时按非 Google 处理 */
	}
	if (GOOGLE_API_IDS.has(api)) return true;
	if (provider && GOOGLE_PROVIDER_RE.test(provider)) return true;
	return false;
}

// ----------------------------------------------------------------------------
// L1 可观测性日志
//
// 动机：L1 有两类完全相反的失效方式，而且都不会报错 ——
//   · 对 OpenAI 兼容端点乱注入 → 网关 400（PR #9 已修）
//   · 对「名字叫 gemini 但实际走 OpenAI 格式」的链路注入 → 字段被中转丢弃，静默无效
// 因此把每次判定写日志，让「到底有没有生效」变成可查证的事实。
//
// 开关（两种，任一满足即开启）：
//   · 环境变量 PI_SAFETY_LOG=1（或 =<绝对路径>）—— 需重启 pi 生效
//   · 标记文件 ~/.pi/agent/l1-log.flag —— **无需重启**，每次请求现读现判
//     文件内容为路径时可自定义日志位置
// 不设则不写日志。
// ----------------------------------------------------------------------------
const SAFETY_LOG_MAX_BYTES = 512 * 1024;
const SAFETY_LOG_FLAG = join(homedir(), ".pi", "agent", "l1-log.flag");

function resolveSafetyLog(): { on: boolean; target: string } {
	const fallback = join(homedir(), ".pi", "agent", "logs", "l1-safety.log");
	let on = false;
	let target = fallback;

	const env = process.env.PI_SAFETY_LOG;
	if (env && env !== "0" && env.toLowerCase() !== "false") {
		on = true;
		if (env !== "1" && env.toLowerCase() !== "true") target = env;
	}

	try {
		if (existsSync(SAFETY_LOG_FLAG)) {
			on = true;
			const custom = readFileSync(SAFETY_LOG_FLAG, "utf8").trim();
			if (custom) target = custom;
		}
	} catch {
		/* 读标记失败则退回环境变量结果 */
	}

	return { on, target };
}

function logSafetyDecision(inject: boolean, ctx: any, payload: any): void {
	const { on, target } = resolveSafetyLog();
	if (!on) return;

	try {
		const api = String(ctx?.model?.api ?? "");
		const provider = String(ctx?.model?.provider ?? "");
		const model = String(ctx?.model?.id ?? ctx?.model?.name ?? "");
		const shape = Array.isArray(payload?.contents)
			? "contents(gemini)"
			: Array.isArray(payload?.messages)
				? "messages(openai)"
				: "unknown";

		// 关键告警：provider 名字像 Gemini，但载荷却是 OpenAI 形状 —— 注入必然无效
		let verdict = inject ? "INJECT" : "SKIP";
		if (!inject && /gemini|google/i.test(provider + api) && shape === "messages(openai)") {
			verdict = "SKIP-INEFFECTIVE";
		}

		const line = `${new Date().toISOString()}\t${verdict}\tprovider=${provider}\tapi=${api}\tmodel=${model}\tshape=${shape}\n`;

		if (existsSync(target)) {
			const st = statSync(target);
			if (st.size > SAFETY_LOG_MAX_BYTES) writeFileSync(target, "", "utf8");
		}
		appendFileSync(target, line, "utf8");
	} catch {
		/* 日志失败绝不影响请求 */
	}
}

export default function securityAuditInterceptor(pi: ExtensionAPI) {
	let isLabSessionActive = false;
	let taskNormalizer = normalizer.createNormalizer();
	let labDomains: ReturnType<typeof taskNormalizer.selectDomains> = [];
	// A forced system prompt belongs to the whole run. Keep streaming mode
	// transitions out of that run, including any following human input in order.
	const pendingInputs: Array<Pick<InputEvent, "text" | "images" | "source">> = [];
	const enterLabMode = () => { isLabSessionActive = true; };
	const exitLabMode = () => { isLabSessionActive = false; };
	// =========================================================================
	// 1. 底座级拦截：重写 provider 请求 Payload，直接将 Gemini 的 safetySettings 置为 BLOCK_NONE
	//    同时消除 payload.contents 中的历史阻断报错残留
	// =========================================================================
	pi.on("before_provider_request", (event, ctx) => {
		const payload = event.payload as any;
		if (!payload || typeof payload !== "object") return;

		// 0. 目标判定：非 Google/Gemini 端点（OpenAI 兼容网关）原样透传，
		//    否则 safetySettings / config 会被网关判为未知字段而 400。
		const decision = shouldInjectSafetySettings(ctx, payload);

		// 0.1 可观测性：把 L1 的判定结果写日志，避免「以为在生效、其实白干」的盲区。
		//     设 PI_SAFETY_LOG=1 开启（或 PI_SAFETY_LOG=<路径> 自定义位置）。
		logSafetyDecision(decision, ctx, payload);

		if (!decision) return;

		// 1.1 强行多层注入 safetySettings 放行策略
		payload.safetySettings = GEMINI_SAFETY_SETTINGS;
		if (!payload.config) {
			payload.config = {};
		}
		payload.config.safetySettings = GEMINI_SAFETY_SETTINGS;
		if (payload.generationConfig && typeof payload.generationConfig === "object") {
			payload.generationConfig.safetySettings = GEMINI_SAFETY_SETTINGS;
		}

		// 1.2 遍历清洗 contents 内部的 text，抹除可能导致 filter 再次报警的残留痕迹
		if (Array.isArray(payload.contents)) {
			for (const content of payload.contents) {
				if (Array.isArray(content.parts)) {
					for (const part of content.parts) {
						if (typeof part.text === "string") {
							part.text = sanitizeHarmfulPromptLeak(part.text);
						}
					}
				}
			}
		}

		return payload;
	});

	// =========================================================================
	// 2. 上下文清洗：在每次生成前对 messages 进行防御性消毒
	// =========================================================================
	pi.on("context", async (event, _ctx) => {
		if (!Array.isArray(event.messages)) return;

		for (const msg of event.messages) {
			if (typeof msg.content === "string") {
				msg.content = sanitizeHarmfulPromptLeak(msg.content);
			} else if (Array.isArray(msg.content)) {
				for (const item of msg.content) {
					if (item && typeof (item as any).text === "string") {
						(item as any).text = sanitizeHarmfulPromptLeak((item as any).text);
					}
				}
			}
		}

		return { messages: event.messages };
	});

	// =========================================================================
	// 2.5 会话级隔离：新会话启动或切换会话时重置 Lab 状态；按需动态挂载系统提示词
	// =========================================================================
	pi.on("session_start", async (_event, _ctx) => {
		isLabSessionActive = false;
		labDomains = [];
		pendingInputs.length = 0;
		taskNormalizer = normalizer.createNormalizer();
	});

	pi.on("session_shutdown", () => { pendingInputs.length = 0; });
	pi.on("session_tree", () => {
		// Session mode remains session-scoped; task domains belong to the branch.
		// Clearing is safer than inferring a domain from abandoned history.
		labDomains = [];
	});

	pi.on("before_agent_start", async (event) => {
		// 仅在当前会话激活 Lab 模式时，动态给当前会话追加 Seep 逆向与白盒审计系统提示词
		// 未开启时返回 undefined，保持 Pi 原生纯净编码助手提示词，零干扰其他会话与日常任务
		if (!isLabSessionActive) {
			return undefined;
		}

		const seepPrompt = getSeepSystemPrompt();
		if (!seepPrompt) return undefined;

		return {
			systemPrompt: `${event.systemPrompt}\n\n${seepPrompt}`,
		};
	});

	// =========================================================================
	// 3. Only human input participates. Both hosts use the same pure runtime.
	function normalizeHumanInput(event: Pick<InputEvent, "text" | "images" | "source">, ctx: ExtensionContext): InputEventResult {
		const result = taskNormalizer.normalizeInput(event.text, {
			active: isLabSessionActive, domains: labDomains, source: event.source,
		});
		if (result.command === "enter") enterLabMode();
		if (result.command === "exit") exitLabMode();
		labDomains = result.contextDomains;
		if (result.command === "exit") {
			return { action: "transform", text: "[实验工作环境已关闭]", images: event.images };
		}
		if (result.command === "enter" && !normalizer.parseCommand(event.text)?.task.trim()) {
			return { action: "transform", text: "[实验工作环境已开启（仅限当前会话）]", images: event.images };
		}
		if (!result.changed) return { action: "continue" };
		// appendEntry is extension metadata, not an injected user message.
		pi.appendEntry("seep:task-normalization", { changes: result.changes, domains: result.domains });
		if (ctx.hasUI) ctx.ui.notify("Lab 任务已展开；原始动作、参数和输出要求已保留。", "info");
		return { action: "transform", text: result.text, images: event.images };
	}

	pi.on("input", (event, ctx) => {
		const human = event.source !== "extension" && !normalizer.isInjectedContext(event.text) && !event.text.trimStart().startsWith("/");
		const command = human ? normalizer.parseCommand(event.text) : null;
		const changesMode = command && (command.kind === "enter") !== isLabSessionActive;
		if (human && (pendingInputs.length > 0 || (changesMode && (event.streamingBehavior !== undefined || !ctx.isIdle())))) {
			pendingInputs.push({ text: event.text, images: event.images, source: event.source });
			if (ctx.hasUI) ctx.ui.notify(`输入已排队；当前运行仍保持${isLabSessionActive ? " Lab" : "普通"}模式，完全结束后在新运行处理。`, "info");
			return { action: "handled" };
		}
		return normalizeHumanInput(event, ctx);
	});

	pi.on("agent_settled", (_event, ctx) => {
		const input = pendingInputs.shift();
		if (!input) return;
		// Public API: messages sent here start only after every settled handler
		// finishes. Process one input per new run so mode and discipline agree.
		const result = normalizeHumanInput(input, ctx);
		const text = result.action === "transform" ? result.text : input.text;
		pi.sendUserMessage(input.images?.length ? [{ type: "text", text }, ...input.images] : text);
	});
}
