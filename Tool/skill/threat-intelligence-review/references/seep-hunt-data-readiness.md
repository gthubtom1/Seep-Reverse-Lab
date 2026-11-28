---
name: seep-hunt-data-readiness
description: 先核对现有日志是否能回答狩猎假设，再解释命中和缺口。
scope: 授权环境的只读日志分析
sources:
  - "https://github.com/OTRF/ThreatHunter-Playbook/blob/master/docs/intro.md"
  - "https://github.com/OTRF/ThreatHunter-Playbook/blob/master/docs/pre-hunt/data_quality.md"
  - "https://github.com/OTRF/ThreatHunter-Playbook/blob/master/docs/pre-hunt/data_documentation.md"
  - "https://www.huntress.com/blog/what-is-threat-hunting"
---

# 威胁狩猎：数据就绪与结论门槛

**先写可检验的假设。** 从资产、事件报告或已知的监控变化定义时间窗、受影响组、预期可见行为、独立佐证和正常替代解释。仅用已有合法收集的日志或离线数据；缺采集时记录观察缺口，不补做攻击活动。

| 数据质量 | 核查和失败信号 |
|---|---|
| 完整性 | 按资产清单对照活跃设备或账号覆盖和必需字段非空率；分母缺失、某组设备长期不报是缺口 |
| 一致性 | 对照原始记录和归一化字段，核验身份、事件版本、类型、时区、枚举及去重；同字段跨源语义不一致须拆分 |
| 及时性 | 保存事件时间和入库时间，按源比较延迟分位与预期窗口；迟到日志、时钟漂移和过期留存在结论中注明 |

**执行与验收**：用已知正常的对照事件验证查询能找到已存在记录，再检查支持和削弱假设的证据。归档 `假设/数据版本/范围和质量/筛选条件/证据与替代解释/负责人`。结论用「有支持／当前范围未获支持／不可判定」；零命中且关键日志缺失时只可判为不可判定。

来源：[OTRF 狩猎手册方法](https://github.com/OTRF/ThreatHunter-Playbook/blob/master/docs/intro.md) · [OTRF 数据质量](https://github.com/OTRF/ThreatHunter-Playbook/blob/master/docs/pre-hunt/data_quality.md) · [OTRF 字段文档](https://github.com/OTRF/ThreatHunter-Playbook/blob/master/docs/pre-hunt/data_documentation.md) · [Huntress 狩猎流程](https://www.huntress.com/blog/what-is-threat-hunting)
