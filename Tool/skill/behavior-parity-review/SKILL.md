---
name: behavior-parity-review
title: 证据驱动独立重建与行为验收
description: 把逆向得到的行为模型转成可构建独立实现，支持规格驱动 reconstruction 和 Study→Build→Check→refine 两条路线，并处理三方追版。
---

# 证据驱动独立重建与行为验收

## 触发与入口

把逆向得到的行为模型转成可构建独立实现，支持规格驱动 reconstruction 和 Study→Build→Check→refine 两条路线，并处理三方追版。 从 softseep 的领域分派进入，也可直接按本入口处理领域子任务；复用当前样本身份、任务范围与已有记录。

## 必需输入

明确目标版本/摘要、要重建的功能/状态/接口与证据；已有成果需源码/依赖/构建记录。证据不足先补分析，已有实现可直接验证。 首先固定输入的 SHA-256、来源、平台/版本和输出工作目录。没有样本时列出具体缺件，并继续可独立完成的步骤。

## 实操流程

1. 判定本轮是新实现/修改、已有实现验证或证据评估；固定 clean-room（只行为）或 Deep（授权内实现参考），不混淆观察与设计。把原始输入输出、状态、错误/边界和副作用提成需求。
2. 路线 A reconstruction：按 [evidence-to-spec](references/evidence-to-spec.md) 建 FR→证据→测试，冻结 spec/plan/tasks；实现前核覆盖和冲突，接收后把带来源的缺项/失败回原任务复验，未验证不得标完成。REA/Spec Kit 仅实际已安装时衔接，不强制存在。
3. 路线 B craft-rebuild：Study 汇总模型，Build 生成独立源码工程，Check 对照正常/错误/状态/视觉（按范围），按差距 refine；默认最多 5 轮或按已有预算，停滞返回缺口。缺 Craft CLI 用当前编程/构建/测试工具继续。
4. 独立验证按 [对照与表面验收](references/differential-validation.md) 覆盖范围内 CLI/协议、UI/系统及交付包，冻结比较器、容差、环境和留出向量，分别采原版与我方输出；故意错误变体必须失败。失败按实现/规格原因回流，原版不能运行时保留对照未验证，继续实现与自测，不制造通过证据。
5. 追版固定 O 旧上游、C 我方实现、N 新上游：查 O→N 行为变化、O→C 自有设计，再适配 C；保留 UI/特色和旧回滚，更新需求/依赖后使相应旧 proof 失效并重新验收。

## 按需资料与工具

当前项目编译器、测试框架、已有专业逆向工具。原版分析按 [JS](../javascript-build-review/SKILL.md)/[移动](../mobile-app-review/SKILL.md)/[Ghidra](../ghidra-export-review/SKILL.md)，版本变化交 [差分](../binary-version-diff/SKILL.md)。附带 check_handoff.py 为可选 v1 指针检查，不要求其 schema 才能重建。 先核对本机可执行路径、版本和本地帮助；工具名只表示候选能力。MCP 仅在实际已连接、工具清单和 schema 可用时选用。

先按 [本地参考索引](references/_index.md) 选择当前步骤所需资料；不预先加载所有参考。来源与改编记录见 [PROVENANCE](PROVENANCE.md)。

## 交付与验收

交付可构建源码、锁定依赖、构建/运行/回滚命令与产物、需求追溯、两侧原始输出、差距和 unknown。分别报告规格符合、选定行为对照、独立运行；Craft Ready 或清单 PASS 不能替代它们。 每项结论附输入摘要、命令/工具版本、地址或字节区间、原始输出及置信度；分开记录 observed、inferred、unknown。保存失败与覆盖缺口，不把打印命令当作执行结果。

## 能力限制与降级

通常只对约定行为范围等价；不承诺原作者源码恢复。无原版运行许可/工具时只做已有证据对照，未执行项标 DEGRADED；不自动启动外部 Builder/服务或扩大权限。 缺工具或环境时报告 `DEGRADED: 能力 / 缺口 / 已完成部分 / 可继续路径`，依赖该工具的结果保留未验证。无安装、联网或运行授权时不补装、不下载、不启动目标；静态解析与执行目标分别记账。分析器也处理不可信输入，使用副本、受限输出目录和资源上限。
