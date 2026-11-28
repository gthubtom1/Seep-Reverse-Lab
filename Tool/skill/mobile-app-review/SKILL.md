---
name: mobile-app-review
title: Android / iOS 应用逆向与测试
description: 分析 APK、DEX、IPA、移动端 native 库、运行时调用与网络协议，恢复算法、组件交互和平台保护行为。
---

# Android / iOS 应用逆向与测试

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

Android APK/DEX/native 任务先衔接 [apkseep](../apkseep/SKILL.md)；修改、重打包和安装验收保留其质量门。iOS 仍按本入口的设备与签名条件执行。

## 触发与入口

分析 APK、DEX、IPA、移动端 native 库、运行时调用与网络协议，恢复算法、组件交互和平台保护行为。 从 softseep 的领域分派进入；在总控已完成判型后按本入口处理领域子任务，复用当前样本身份、任务范围与已有记录。

## 必需输入

安装包或已展开 bundle、目标 OS/ABI、业务问题；动态任务另需自有测试设备/模拟器、测试账号及允许的操作。 首先固定输入的 SHA-256、来源、平台/版本和输出工作目录。没有样本时列出具体缺件，并继续可独立完成的步骤。

## 实操流程

1. 识别 Android/iOS、打包与加密状态。静态列 APK 的 Manifest、DEX、ABI/so、签名；IPA 按 app/extension/framework 列 plist、entitlements、Mach-O 切片和 cryptid。
2. 用 `apktool d app.apk -o unpacked`、`jadx -d java-out app.apk` 或等价 GUI 从原包提取代码与资源；核对 DEX 容器版本/索引边界。iOS 用 otool、nm、swift-demangle、class-dump 提取加载信息与接口。
3. 从导出组件、deep link、WebView/桥接、存储和网络入口追调用与数据流。JNI 按 Java 声明→RegisterNatives/导出→native 地址关联；跨端框架分别查 JS、Hermes、Dart AOT，不能只搜 DEX。
4. 动态阶段在已准许运行的测试副本上按最小调用点使用 Frida/Objection：先观察参数、返回、线程和模块偏移，再研究 pinning、root/越狱或反调试检查。改返回值与重新签名的结果单列，不能当原始行为。
5. 用固定输入在 Java/ObjC/native 与网络序列化边界留向量，提取算法后做本地实现和多输入校验；遇到首次分歧回采相应边界。

## 按需资料与工具

JADX/apktool 承接 Android；otool、LLDB 和 Apple 签名工具承接 iOS；Frida/Objection 可选。native 深挖衔接 [Ghidra](../ghidra-export-review/SKILL.md)，消息布局衔接 [协议分析](../offline-protocol-analysis/SKILL.md)。 先核对本机可执行路径、版本和本地帮助；工具名只表示候选能力。MCP 仅在实际已连接、工具清单和 schema 可用时选用。

先按 [本地参考索引](references/_index.md) 选择当前步骤所需资料；不预先加载所有参考。来源与改编记录见 [PROVENANCE](PROVENANCE.md)。

## 交付与验收

交付组件/权限/依赖表、关键调用图、地址与 JNI 映射、恢复的算法或协议向量、修复及回归方案；动态观察注明是否修改过包或环境。 每项结论附输入摘要、命令/工具版本、地址或字节区间、原始输出及置信度；分开记录 observed、inferred、unknown。保存失败与覆盖缺口，不把打印命令当作执行结果。

## 能力限制与降级

IPA 解包、Mach-O 可读、进程可启动和可附加分别验证。加密字节不能靠清 cryptid 恢复；反编译器缺失类不等于应用没有该功能。 缺工具或环境时报告 `DEGRADED: 能力 / 缺口 / 已完成部分 / 可继续路径`，依赖该工具的结果保留未验证。无安装、联网或运行授权时不补装、不下载、不启动目标；静态解析与执行目标分别记账。分析器也处理不可信输入，使用副本、受限输出目录和资源上限。
