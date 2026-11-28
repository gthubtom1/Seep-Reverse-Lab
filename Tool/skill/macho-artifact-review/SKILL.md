---
name: macho-artifact-review
title: macOS / Mach-O 逆向与运行边界分析
description: 分析 Mach-O/dylib/framework/app bundle，恢复 Objective-C/Swift、加载依赖、XPC 边界与签名保护，并衔接授权动态调试。
---

# macOS / Mach-O 逆向与运行边界分析

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与入口

分析 Mach-O/dylib/framework/app bundle，恢复 Objective-C/Swift、加载依赖、XPC 边界与签名保护，并衔接授权动态调试。 从 softseep 的领域分派进入；在总控已完成判型后按本入口处理领域子任务，复用当前样本身份、任务范围与已有记录。

## 必需输入

本地样本或 app bundle、目标 macOS/CPU、可选 dSYM/日志/符号；动态需自有测试环境和动作范围。 首先固定输入的 SHA-256、来源、平台/版本和输出工作目录。没有样本时列出具体缺件，并继续可独立完成的步骤。

## 实操流程

1. 从 bundle 入口与每个 helper/framework 分别列架构切片、加载命令、签名/entitlements、版本和摘要；核 LC_SEGMENT、依赖、rpath、加密区间。
2. 用 otool、nm、swift-demangle、class-dump/等价工具从原件恢复符号与接口；Ghidra/Hopper/IDA 导入正确切片，记录 preferred base 与文件偏移。
3. 按 ObjC selector/class/元类与 Swift 类型/witness table 追业务调用，恢复字符串/配置与 XPC 消息；签名、Hardened Runtime、Library Validation 与 TCC 授权分列。
4. 核 XPC 接收端的调用者身份/授权、数据反序列化和特权操作，沿 dylib/rpath/插件路径分析可信边界与权限；存在可加载路径不证明已经发生劫持。
5. 动态允许时用 LLDB/Frida、fs_usage/log 在测试副本核调用与文件/网络行为，记录 ASLR slide 和实际模块；修复后验证正常与拒绝路径。

## 按需资料与工具

macOS otool/nm/codesign、LLDB；其他宿主可用支持 Mach-O 的静态分析器。[移动端](../mobile-app-review/SKILL.md) 承接 IPA，[Ghidra](../ghidra-export-review/SKILL.md) 承接 native。 先核对本机可执行路径、版本和本地帮助；工具名只表示候选能力。MCP 仅在实际已连接、工具清单和 schema 可用时选用。

先按 [本地参考索引](references/_index.md) 选择当前步骤所需资料；不预先加载所有参考。来源与改编记录见 [PROVENANCE](PROVENANCE.md)。

## 交付与验收

交付每切片装载/符号/签名清单、函数与调用图、XPC 数据流、风险与修复测试。 每项结论附输入摘要、命令/工具版本、地址或字节区间、原始输出及置信度；分开记录 observed、inferred、unknown。保存失败与覆盖缺口，不把打印命令当作执行结果。

## 能力限制与降级

非 macOS 无法假定能验证系统签名策略、TCC 或运行行为；缺对应环境记 DEGRADED。公证/签名有效不证明程序无害，展示 entitlements 不等于实际授权。 缺工具或环境时报告 `DEGRADED: 能力 / 缺口 / 已完成部分 / 可继续路径`，依赖该工具的结果保留未验证。无安装、联网或运行授权时不补装、不下载、不启动目标；静态解析与执行目标分别记账。分析器也处理不可信输入，使用副本、受限输出目录和资源上限。
