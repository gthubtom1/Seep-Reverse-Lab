---
name: seep-cti-source-and-confidence
description: 对情报来源、单条陈述和分析判断分别评级并留痕。
scope: 被动情报评估和报告
sources:
  - "https://www.first.org/global/sigs/cti/curriculum/source-evaluation"
  - "https://www.first.org/global/sigs/cti/curriculum/cti-reporting"
---

# 情报报告：来源、事实与置信度分开写

1. **逐条留来源。** 保存来源标识、获得日期、原始材料位置、可分享范围和转引关系。多份转载指向同一首发时只算一个来源；独立本地日志另列，不把传播量当独立证据。
2. **来源可靠性和内容可信度分别评级。** 按 FIRST 参考可用 A–F 标来源、1–6 标单条内容；F 和 6 代表资料不足以判断，不是最低可靠性。注明证据质量、相互印证或矛盾，以及哪些观察尚未获证实。
3. **写可推翻的判断。** 将原始事实、分析判断和下一步防御动作分栏。高/中/低置信度说明证据质量与一致性，而概率语言说明结果可能性；若两者都使用，分句说明。给每个判断加适用时段、反证条件和复核日期。

**交付模板**：`陈述 | 原始证据与时间 | 来源/内容评级及原因 | 判断与置信度 | 未知项或反证 | 处置与复核日期`。例如，「日志记录某版本文件出现」是观察；「该文件来自正常更新」是判断，需要软件分发日志等独立证据。

**失败信号**：单一哈希命中即给出攻击者归属、转载被算多源佐证、用来源评分自动换算分析置信度、报告抹去矛盾和过期范围。归属证据不足时以可证实事实指导分诊，不给确定归属。

来源：[FIRST 来源可靠性与内容评级](https://www.first.org/global/sigs/cti/curriculum/source-evaluation) · [FIRST 情报报告中的不确定性](https://www.first.org/global/sigs/cti/curriculum/cti-reporting)
