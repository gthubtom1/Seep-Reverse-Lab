---
name: binary-ninja-export-review
title: Binary Ninja 原始样本分析与 IL 自动化
description: 从原始二进制用 Binary Ninja GUI/Python API/headless 恢复函数、类型、交叉引用和 HLIL/MLIL/LLIL 数据流，导出证据并验证。
---

# Binary Ninja 原始样本分析与 IL 自动化

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与入口

从原始二进制用 Binary Ninja GUI/Python API/headless 恢复函数、类型、交叉引用和 HLIL/MLIL/LLIL 数据流，导出证据并验证。 从 softseep 的领域分派进入；在总控已完成判型后按本入口处理领域子任务，复用当前样本身份、任务范围与已有记录。

## 必需输入

原始样本或 BNDB、架构/加载地址线索、分析范围及实际 Binary Ninja/API 使用资格。 首先固定输入的 SHA-256、来源、平台/版本和输出工作目录。没有样本时列出具体缺件，并继续可独立完成的步骤。

## 实操流程

1. GUI Open 原件副本，确认 view type、architecture、platform、base、segments/sections、入口与 imports/exports，运行自动分析并保存日志。raw 镜像手动配置映射，记录依据。
2. 从入口、字符串与调用者定位函数。HLIL 看结构化逻辑，MLIL SSA 追定义/使用、phi、内存读写与可能值，LLIL/反汇编核位宽/符号扩展/flag 与 lifting 缺口。
3. 用 xrefs/callers/callees 验候选类型与间接调用，逐项加名字/注释/结构体；不可把显示的高层 if 当完整机器语义。
4. Python API 在实际可导入 binaryninja 的宿主用 binaryninja.load 打开原件并等待分析；附带 export_functions.py 用于 headless 导出函数和 HLIL，逐函数记录失败。
5. 数据库/字节补丁保存副本与变更日志，交叉核关键结论；可选 MCP 只发现 live 能力，不假定桥或固定端口存在。

## 按需资料与工具

Binary Ninja GUI、实际可用的 Python API；commercial/license/headless 能力以本机版本为准。缺工具交 [Ghidra](../ghidra-export-review/SKILL.md) 或现有 r2，不阻断通用静态研究。 先核对本机可执行路径、版本和本地帮助；工具名只表示候选能力。MCP 仅在实际已连接、工具清单和 schema 可用时选用。

先按 [本地参考索引](references/_index.md) 选择当前步骤所需资料；不预先加载所有参考。来源与改编记录见 [PROVENANCE](PROVENANCE.md)。

## 交付与验收

交付 BNDB、view/base/module SHA、函数地址、IL 层级、SSA/xref 依据、脚本输出与失败范围。 每项结论附输入摘要、命令/工具版本、地址或字节区间、原始输出及置信度；分开记录 observed、inferred、unknown。保存失败与覆盖缺口，不把打印命令当作执行结果。

## 能力限制与降级

GUI 能打开不保证 headless/API 可用；不声称免费版具备所有 API。IL 是提升结果，间接跳转/内存别名和优化可能不完整。 缺工具或环境时报告 `DEGRADED: 能力 / 缺口 / 已完成部分 / 可继续路径`，依赖该工具的结果保留未验证。无安装、联网或运行授权时不补装、不下载、不启动目标；静态解析与执行目标分别记账。分析器也处理不可信输入，使用副本、受限输出目录和资源上限。
