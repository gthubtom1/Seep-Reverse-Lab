---
name: dsl-bytecode-review
title: DSL / 自定义字节码 VM 逆向与语义重建
description: 识别 JS/二进制中的自定义解释器，恢复 dispatcher、字节码编码、handler 语义和状态，并实现反汇编器/最小解释器验证。
---

# DSL / 自定义字节码 VM 逆向与语义重建

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

宿主是 Windows PE 时先衔接 [原 Windows 桥接](../softseep/references/windows-deep.md)；宿主是浏览器 JS 时沿用 `mcp-js-reverse-playbook`，再用本入口恢复自定义 ISA。

## 触发与入口

识别 JS/二进制中的自定义解释器，恢复 dispatcher、字节码编码、handler 语义和状态，并实现反汇编器/最小解释器验证。 从 softseep 的领域分派进入；在总控已完成判型后按本入口处理领域子任务，复用当前样本身份、任务范围与已有记录。

## 必需输入

解释器源码/反编译与字节码、入口/导出函数线索、可选 trace 和已知输入输出；没有 trace 可先静态恢复模型。 首先固定输入的 SHA-256、来源、平台/版本和输出工作目录。没有样本时列出具体缺件，并继续可独立完成的步骤。

## 实操流程

1. 区分标准 WASM magic 与自定义 VM/普通打包器；switch/IIFE/文件大小或零字节占比只能作线索，不能据此确证。
2. 定位 fetch→decode→dispatch→state update 循环，提取 PC、寄存器/栈、常量/函数表、指令宽度/端序/位域，沿导出注册点追回解释器入口。
3. 逐 handler 建读写集、栈效应、操作数、分支目标、调用/返回/异常及外部依赖，按证据分成 branch/call/load/store/arith/alloc/return，未知语义不硬套旧案例表。
4. 有允许的运行环境时在最小自有输入采 PC/原始指令/state-before/after/外部调用；否则用已有 trace。动态改码/环境替身的影响单列，禁止凭空补浏览器对象。
5. 生成版本化 ISA/profile、离线反汇编器和必要的最小解释器；用每 handler 多向量与整段 trace 对照，验证位宽、移位、异常、PC 进展和终止上限。

## 按需资料与工具

文本/AST、现有调试器/DevTools、Python/Node；case_candidates.py 只抽取静态 case 候选。[JS](../javascript-build-review/SKILL.md) 承接环境，[Ghidra](../ghidra-export-review/SKILL.md) 承接 native dispatcher。 先核对本机可执行路径、版本和本地帮助；工具名只表示候选能力。MCP 仅在实际已连接、工具清单和 schema 可用时选用。

先按 [本地参考索引](references/_index.md) 选择当前步骤所需资料；不预先加载所有参考。来源与改编记录见 [PROVENANCE](PROVENANCE.md)。

## 交付与验收

交付 VM 识别证据、指令格式/操作码表、CFG/调用图、解码/反汇编器、语义向量、trace 差分与未知 handler。 每项结论附输入摘要、命令/工具版本、地址或字节区间、原始输出及置信度；分开记录 observed、inferred、unknown。保存失败与覆盖缺口，不把打印命令当作执行结果。

## 能力限制与降级

旧示例的低 5 位 opcode、C[9] 或状态码不是通用事实。正则只用于候选定位，标准 WASM 转标准工具；不把最终 token 可得当 VM 已还原。 缺工具或环境时报告 `DEGRADED: 能力 / 缺口 / 已完成部分 / 可继续路径`，依赖该工具的结果保留未验证。无安装、联网或运行授权时不补装、不下载、不启动目标；静态解析与执行目标分别记账。分析器也处理不可信输入，使用副本、受限输出目录和资源上限。
