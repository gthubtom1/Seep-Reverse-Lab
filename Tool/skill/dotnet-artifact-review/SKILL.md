---
name: dotnet-artifact-review
title: .NET 程序集逆向、脱混淆与修复
description: 从托管 PE/程序集恢复类型、IL、资源和 async 状态机，分析混淆与配置，并验证自有程序集的修复。
---

# .NET 程序集逆向、脱混淆与修复

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

Windows 托管 PE、NativeAOT/IL2CPP 与混合模块先衔接 [原 Windows 桥接](../softseep/references/windows-deep.md)，按该桥读取 exe-reverse；本入口补充 IL、元数据与运行时方法。

## 触发与入口

从托管 PE/程序集恢复类型、IL、资源和 async 状态机，分析混淆与配置，并验证自有程序集的修复。 从 softseep 的领域分派进入；在总控已完成判型后按本入口处理领域子任务，复用当前样本身份、任务范围与已有记录。

## 必需输入

EXE/DLL 与相依程序集、目标框架/运行时、可选 Portable PDB/转储及问题范围。 首先固定输入的 SHA-256、来源、平台/版本和输出工作目录。没有样本时列出具体缺件，并继续可独立完成的步骤。

## 实操流程

1. 解析 PE CLR 目录与 metadata streams 确认托管身份，记录 MVID、程序集引用、架构与目标框架。NativeAOT/IL2CPP 按 native 路线分析；混合模块分开。
2. 用 ILSpy/dnSpyEx 从原程序集浏览类型和入口、模块初始化器、资源、P/Invoke；导出反编译与 IL，关键分支按 metadata token+IL offset 定位。
3. 识别字符串加密、控制流平坦化、资源打包和 anti-tamper。对副本按实际支持情况使用 de4dot/dnlib，保存修改前后 token/方法体映射，失败转人工 IL 分析。
4. 恢复 async/iterator 的 MoveNext、状态字段、异常表与闭包，沿调用者核实返回/错误路径。需要动态解密时先辨别调用初始化器或解密器会执行目标代码，具备隔离与授权后才运行。
5. 修复优先源代码；必须改 IL 时核栈平衡、分支目标、EH 区间、maxstack、引用和签名，再在允许环境构建、正常/错误/边界回归。

## 按需资料与工具

ILSpy/ilspycmd、dnSpyEx、dnlib、DIE/de4dot 按实际可用版本使用。NativeAOT 交 [Ghidra](../ghidra-export-review/SKILL.md)。 先核对本机可执行路径、版本和本地帮助；工具名只表示候选能力。MCP 仅在实际已连接、工具清单和 schema 可用时选用。

先按 [本地参考索引](references/_index.md) 选择当前步骤所需资料；不预先加载所有参考。来源与改编记录见 [PROVENANCE](PROVENANCE.md)。

## 交付与验收

交付程序集身份、类型/调用图、资源与字符串解码方法、token/IL 证据、修复 diff 及测试。调试符号配对与反编译展示分开。 每项结论附输入摘要、命令/工具版本、地址或字节区间、原始输出及置信度；分开记录 observed、inferred、unknown。保存失败与覆盖缺口，不把打印命令当作执行结果。

## 能力限制与降级

de4dot 不保证支持所有新版/私改混淆器，IL 编辑也可能产生无效程序。缺匹配运行时不声称动态验证成功。 缺工具或环境时报告 `DEGRADED: 能力 / 缺口 / 已完成部分 / 可继续路径`，依赖该工具的结果保留未验证。无安装、联网或运行授权时不补装、不下载、不启动目标；静态解析与执行目标分别记账。分析器也处理不可信输入，使用副本、受限输出目录和资源上限。
