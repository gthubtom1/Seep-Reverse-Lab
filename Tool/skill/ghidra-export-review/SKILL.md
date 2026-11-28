---
name: ghidra-export-review
title: Ghidra 原始样本分析与自动化
description: 从 PE/ELF/Mach-O/raw 镜像开始用 Ghidra GUI、headless、Java/Python API 恢复函数、交叉引用、类型和算法并导出证据。
---

# Ghidra 原始样本分析与自动化

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与入口

从 PE/ELF/Mach-O/raw 镜像开始用 Ghidra GUI、headless、Java/Python API 恢复函数、交叉引用、类型和算法并导出证据。 从 softseep 的领域分派进入；在总控已完成判型后按本入口处理领域子任务，复用当前样本身份、任务范围与已有记录。

## 必需输入

原始样本/数据库、架构/端序/加载地址线索和分析目标；raw 镜像须明确内存映射依据。 首先固定输入的 SHA-256、来源、平台/版本和输出工作目录。没有样本时列出具体缺件，并继续可独立完成的步骤。

## 实操流程

1. 在实际可用 Ghidra 新建项目并 Import 原件副本；确认 loader、language/compiler spec、地址空间、image base 与入口。raw binary 的基址不能靠猜测。
2. 运行选择的自动分析器，保存版本、选项和日志，检查可执行区域、函数边界、导入/导出、字符串 xref 和未分析区域。
3. 从业务入口/字符串/API 回溯调用链，在 Listing、Decompiler 与 P-code 间核对类型、符号扩展、间接跳转和 side effect；逐步重命名和加注释。
4. 批量任务用本机 analyzeHeadless 的完整路径，配 -import/-scriptPath/-postScript 和有限超时；附带 ExportFunctions.java 导出函数与伪代码，每个失败单列。PyGhidra/Jython/Java 运行时不可混淆。
5. 保存数据库、导出文本/JSONL 和分析配置；高影响结论用原始字节/第二分析器交叉核对，需要动态时交现有调试器且另核运行范围。

## 按需资料与工具

本机 Ghidra/JDK；GUI 和 headless 都能完成主流程。Java API 内置，Python 要核实际 PyGhidra/Jython 版本。MCP 只是可选桥；差分衔接 [版本](../binary-version-diff/SKILL.md)。 先核对本机可执行路径、版本和本地帮助；工具名只表示候选能力。MCP 仅在实际已连接、工具清单和 schema 可用时选用。

先按 [本地参考索引](references/_index.md) 选择当前步骤所需资料；不预先加载所有参考。来源与改编记录见 [PROVENANCE](PROVENANCE.md)。

## 交付与验收

交付项目/数据库、函数起止与 VA/RVA、调用和类型证据、关键反编译/原指令对照、脚本与失败范围。 每项结论附输入摘要、命令/工具版本、地址或字节区间、原始输出及置信度；分开记录 observed、inferred、unknown。保存失败与覆盖缺口，不把打印命令当作执行结果。

## 能力限制与降级

自动分析和反编译结果是候选，错误 loader/base/type 会系统性误导。无 Ghidra/JDK 可继续通用静态分诊，但 Ghidra API/headless 记 DEGRADED。 缺工具或环境时报告 `DEGRADED: 能力 / 缺口 / 已完成部分 / 可继续路径`，依赖该工具的结果保留未验证。无安装、联网或运行授权时不补装、不下载、不启动目标；静态解析与执行目标分别记账。分析器也处理不可信输入，使用副本、受限输出目录和资源上限。
