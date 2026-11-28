---
name: seep-sast-root-cause-triage
description: 逐条核实静态扫描的数据路径、根因、修复和对照证据。
scope: SAST 告警分诊与 CWE 映射
sources:
  - "https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/assess-alerts"
  - "https://cwe.mitre.org/documents/cwe_usage/guidance.html"
  - "https://cwe.mitre.org/documents/cwe_usage/quick_tips.html"
---

# SAST 分诊：告警不是修复结论

1. **固定告警上下文。** 记录扫描工具和规则版本、分析分支/提交、构建目标、证据路径和扫描是否成功；默认分支的告警状态可能和实际审查分支不同。覆盖范围、生成代码及框架建模缺口单列。
2. **逐条读源到用处。** 查看告警提供的每条路径，核对实际输入信任、变换、业务/类型约束和最终调用点。多个告警同一根因可合并，但保留受影响入口；候选误报要能指出生效控制及证据，证据不足保持待核。
3. **映射根因而非表现。** 从造成问题的错误决策或缺失控制选择允许映射的 CWE，优先准确的 Base 或 Variant，再考虑更宽的 Class；证据不足时保留未定。审阅映射备注，让另一位审阅人核对支持证据。
4. **修复闭环。** 把根因、负责人、补丁/版本和防御回归断言写入工单；在相同分析边界复扫并抽检相邻调用。接受的例外保留理由、期限和复查条件，不能用沉默告警当修复证明。

**失败信号**：分析任务没跑完就报已清零；同条告警只检查第一条路径；CWE 按影响或关键词硬配；规则排除后无代码证据即结案。

来源：[GitHub 代码扫描告警](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/assess-alerts) · [MITRE CWE 根因映射指南](https://cwe.mitre.org/documents/cwe_usage/guidance.html) · [CWE 映射速查](https://cwe.mitre.org/documents/cwe_usage/quick_tips.html)
