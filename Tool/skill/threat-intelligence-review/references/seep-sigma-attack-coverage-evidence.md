---
name: seep-sigma-attack-coverage-evidence
description: 将 Sigma 规则验证和 ATT&CK 覆盖主张绑定到实际日志证据。
scope: 检测规则质量与覆盖核查
sources:
  - "https://github.com/SigmaHQ/sigma-specification/blob/main/specification/sigma-rules-specification.md"
  - "https://github.com/mitre-attack/attack-navigator/blob/main/USAGE.md"
  - "https://github.com/mitre-attack/attack-navigator/blob/main/layers/spec/v4.5/layerformat.md"
---

# Sigma 与 ATT&CK：有证据才算覆盖

1. **把规则绑定到实际数据。** 核对 Sigma 的 `logsource` 与本地提供者/通道、`detection` 选择器及 `condition`。在 `definition` 说明采集先决条件，在转换器映射配置落实字段和数据源；文字说明不会自动被转换器应用。记录规则 ID、变更版本、日志配置及转换器版本。
2. **在现有或合成日志行上验收。** 检查命中与非命中对照、空值、通配语义、字段类型和合法业务误报。只验证规则对日志的判定，不生成可疑行为来填样本。后端转换成功和规则部署成功都不等于已验证。
3. **映射保留依据。** Navigator 图层记 ATT&CK 域、ATT&CK/Navigator/图层版本、技术与必要的 tactic、适用环境、规则 ID 和证据链接。把「已建规则」「已验证」「部分」「未覆盖」「未评估」分开；未评估不作为通过。跨 ATT&CK 版本升级时逐项复核技术变更和替换。

**失败信号**：无采集前提却标已覆盖；同一规则未区分平台和范围；父技术有映射就给所有子技术标通过；仅靠颜色看不出状态。每条结论都应能回到规则、日志字段和验证记录。

来源：[Sigma 规则规范](https://github.com/SigmaHQ/sigma-specification/blob/main/specification/sigma-rules-specification.md) · [MITRE ATT&CK Navigator 用法](https://github.com/mitre-attack/attack-navigator/blob/main/USAGE.md) · [Navigator 图层格式 v4.5](https://github.com/mitre-attack/attack-navigator/blob/main/layers/spec/v4.5/layerformat.md)
