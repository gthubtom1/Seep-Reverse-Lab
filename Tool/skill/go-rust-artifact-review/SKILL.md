---
name: go-rust-artifact-review
title: Go / Rust 二进制逆向与语义恢复
description: 从 stripped Go/Rust 构件恢复运行时、函数/类型/字符串、调用 ABI 与业务状态机，提取算法并验证。
---

# Go / Rust 二进制逆向与语义恢复

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

Windows PE 目标先衔接 [原 Windows 桥接](../softseep/references/windows-deep.md)；ELF/Mach-O 沿用总控已选平台路线，再补语言运行时与 ABI 恢复。

## 触发与入口

从 stripped Go/Rust 构件恢复运行时、函数/类型/字符串、调用 ABI 与业务状态机，提取算法并验证。 从 softseep 的领域分派进入；在总控已完成判型后按本入口处理领域子任务，复用当前样本身份、任务范围与已有记录。

## 必需输入

原始 PE/ELF/Mach-O、平台/架构、构建或版本线索；可选 DWARF/符号及测试向量。 首先固定输入的 SHA-256、来源、平台/版本和输出工作目录。没有样本时列出具体缺件，并继续可独立完成的步骤。

## 实操流程

1. 用格式/节表、build info、pclntab、panic/编译器路径和符号组合识别语言；单个字符串不作确证。保留原符号与模块身份。
2. Go 用本地 GoReSym/redress/分析器支持恢复函数、类型与接口，按行表版本族、指针宽度和 text 基址校验候选，找到 runtime.main→main.main/init。
3. Rust 用 rustfilt/rustc-demangle 或分析器恢复 legacy/v0 名称，查 panic 路径和 crate、泛型特化、trait object/vtable；显示名不唯一。
4. 对 Go string/slice/interface 与 Rust str/Vec/String/Option/Result 做按构建验证的布局恢复；沿网络/解析/crypto 业务图避开运行时噪声，追 async/tokio 或 goroutine 边界。
5. 提取关键算法和常量，用固定向量重写；动态允许时注意 Go 栈增长/ABI0 适配与 Rust unwind/abort，断点地址按实际模块核实。

## 按需资料与工具

GoReSym、redress、rustfilt、nm/readelf/otool、Ghidra/IDA/BN 按需；[Ghidra](../ghidra-export-review/SKILL.md) 承接 native 视图。 先核对本机可执行路径、版本和本地帮助；工具名只表示候选能力。MCP 仅在实际已连接、工具清单和 schema 可用时选用。

先按 [本地参考索引](references/_index.md) 选择当前步骤所需资料；不预先加载所有参考。来源与改编记录见 [PROVENANCE](PROVENANCE.md)。

## 交付与验收

交付语言/版本证据、校验过的函数/类型映射、字符串区间、ABI/布局依据、业务模型和算法向量。 每项结论附输入摘要、命令/工具版本、地址或字节区间、原始输出及置信度；分开记录 observed、inferred、unknown。保存失败与覆盖缺口，不把打印命令当作执行结果。

## 能力限制与降级

语言内部 ABI 和 Rust 布局随编译器/优化变化；pclntab magic 只确定格式族。剥离/内联/优化丢失的信息不能凭空恢复为源码。 缺工具或环境时报告 `DEGRADED: 能力 / 缺口 / 已完成部分 / 可继续路径`，依赖该工具的结果保留未验证。无安装、联网或运行授权时不补装、不下载、不启动目标；静态解析与执行目标分别记账。分析器也处理不可信输入，使用副本、受限输出目录和资源上限。
