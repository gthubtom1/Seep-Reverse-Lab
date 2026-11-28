---
name: javascript-build-review
title: JavaScript / WASM 逆向与本地复现
description: 恢复前端 bundle、SourceMap、签名与加密链、JS VM/WASM 以及浏览器依赖，并实现可验证的本地算法。
---

# JavaScript / WASM 逆向与本地复现

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

浏览器动态签名链按宿主发现路径读取 `mcp-js-reverse-playbook/SKILL.md`（仓库源为 `Tool/skill/safe-skills/mcp-js-reverse-playbook/SKILL.md`）；本入口补充离线 bundle、WASM 与本地复现。

## 触发与入口

恢复前端 bundle、SourceMap、签名与加密链、JS VM/WASM 以及浏览器依赖，并实现可验证的本地算法。 从 softseep 的领域分派进入；在总控已完成判型后按本入口处理领域子任务，复用当前样本身份、任务范围与已有记录。

## 必需输入

JS/WASM/bundle 或测试页面、请求与预期字段、浏览器/Node 版本；在线观察另需目标范围和测试会话。 首先固定输入的 SHA-256、来源、平台/版本和输出工作目录。没有样本时列出具体缺件，并继续可独立完成的步骤。

## 实操流程

1. Observe：从源码入口和请求 initiator 找脚本、iframe、worker、Service Worker 与 WASM 边界。离线从 bundle 模块图、资源和已有 capture 开始；保留原文和摘要。
2. Capture：在实际可用的 DevTools/CDP 中给请求发起点或算法边界下断，采集调用顺序、输入/返回及序列化后的字节，记录 cookie/storage、时钟和随机数来源。
3. Rebuild：提取最小闭合函数与常量，按浏览器观测在 Node 建显式环境适配；缺哪个对象先回采，不用万能 Proxy 吞异常。
4. Patch：每次只补一个已知因果缺口，比较 canonical bytes、摘要输入和最终输出，定位 first divergence；固定正常、空值、Unicode、重复键、错误和过期向量。
5. DeepDive：用现有 AST 工具做作用域安全重命名、常量传播、字符串数组恢复与死代码清理。每轮做行为回归；自定义 VM 转 DSL 域，标准 WASM 查 imports/exports/memory/table。

## 按需资料与工具

浏览器 DevTools、Node、现有 AST 解析器；MCP/CDP 是可选执行面。[DSL VM](../dsl-bytecode-review/SKILL.md) 与 [协议](../offline-protocol-analysis/SKILL.md) 按边界衔接。 先核对本机可执行路径、版本和本地帮助；工具名只表示候选能力。MCP 仅在实际已连接、工具清单和 schema 可用时选用。

先按 [本地参考索引](references/_index.md) 选择当前步骤所需资料；不预先加载所有参考。来源与改编记录见 [PROVENANCE](PROVENANCE.md)。

## 交付与验收

交付来源/模块图、调用链、字节向量、可运行的本地实现及环境补丁、回归结果。能打印 token、能重放请求、能独立构造新会话分别验收。 每项结论附输入摘要、命令/工具版本、地址或字节区间、原始输出及置信度；分开记录 observed、inferred、unknown。保存失败与覆盖缺口，不把打印命令当作执行结果。

## 能力限制与降级

无浏览器时继续静态去混淆与已有向量分析，运行时依赖标 unknown。Node vm 不是安全沙箱；禁止把未知脚本直接 eval 当静态解码。 缺工具或环境时报告 `DEGRADED: 能力 / 缺口 / 已完成部分 / 可继续路径`，依赖该工具的结果保留未验证。无安装、联网或运行授权时不补装、不下载、不启动目标；静态解析与执行目标分别记账。分析器也处理不可信输入，使用副本、受限输出目录和资源上限。
