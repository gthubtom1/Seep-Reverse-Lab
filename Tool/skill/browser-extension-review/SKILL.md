---
name: browser-extension-review
title: 浏览器扩展逆向与安全测试
description: 从 CRX/XPI/扩展目录恢复 MV2/MV3 入口、消息信任链、worker 状态和特权数据流，并验证权限与修复。
---

# 浏览器扩展逆向与安全测试

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与入口

从 CRX/XPI/扩展目录恢复 MV2/MV3 入口、消息信任链、worker 状态和特权数据流，并验证权限与修复。 从 softseep 的领域分派进入；在总控已完成判型后按本入口处理领域子任务，复用当前样本身份、任务范围与已有记录。

## 必需输入

本地扩展包/源码、浏览器与版本、扩展 ID/发布来源；动态另需可清理测试 profile 和动作范围。 首先固定输入的 SHA-256、来源、平台/版本和输出工作目录。没有样本时列出具体缺件，并继续可独立完成的步骤。

## 实操流程

1. 检查 CRX wrapper 或 XPI ZIP 结构，受限提取并保留条目/摘要；解析 manifest，列所有页面、background/service worker、content script、sandbox、native host 和 DNR 规则。
2. 将权限声明、可选权限、host 范围、注入匹配与实际调用点关联；区分 isolated/main world、网页/扩展/sandbox 的 CSP 和 API 资格。
3. 从有权限的接收端倒查 runtime/port/external/window 消息，核浏览器 sender 身份、frame/origin、动作白名单和参数约束，再追网络/存储/nativeMessaging 副作用。
4. 恢复 worker 生命周期、异步初始化、持久状态和幂等；混淆 JS 用独立 JS 流程恢复，并核更新前后入口/权限差异。
5. 已准许运行时在一次性 profile 加载测试副本，用 DevTools 附 worker，验证允许/拒绝消息、终止/唤醒、权限撤销和错误无副作用；保留调试附加会影响生命周期的限制。

## 按需资料与工具

ZIP/CRX 解析器、JSON、浏览器 DevTools；复杂逻辑交 [JS](../javascript-build-review/SKILL.md)，可疑配置交 [恶意样本](../malware-static-triage/SKILL.md)。 先核对本机可执行路径、版本和本地帮助；工具名只表示候选能力。MCP 仅在实际已连接、工具清单和 schema 可用时选用。

先按 [本地参考索引](references/_index.md) 选择当前步骤所需资料；不预先加载所有参考。来源与改编记录见 [PROVENANCE](PROVENANCE.md)。

## 交付与验收

交付入口/权限/CSP 对照、跨上下文消息图、敏感数据路径、测试与修复 diff；提供可定位源码与 manifest 键。 每项结论附输入摘要、命令/工具版本、地址或字节区间、原始输出及置信度；分开记录 observed、inferred、unknown。保存失败与覆盖缺口，不把打印命令当作执行结果。

## 能力限制与降级

权限声明不是实际执行；MV3/Firefox 行为因版本而异。无浏览器保留运行覆盖缺口，静态包仍可完整分析；不自动加载可疑扩展进日常 profile。 缺工具或环境时报告 `DEGRADED: 能力 / 缺口 / 已完成部分 / 可继续路径`，依赖该工具的结果保留未验证。无安装、联网或运行授权时不补装、不下载、不启动目标；静态解析与执行目标分别记账。分析器也处理不可信输入，使用副本、受限输出目录和资源上限。
