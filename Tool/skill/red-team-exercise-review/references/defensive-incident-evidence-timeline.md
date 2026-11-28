---
name: defensive-incident-evidence-timeline
description: "Sentinel 事件：告警溯源与时间线"
mode: defensive
sources:
  - "https://learn.microsoft.com/en-us/azure/sentinel/investigate-incidents"
---

# Sentinel 事件：告警溯源与时间线

> 高级 · 仅限授权自用研究。仅用于防御复核，不作默认建议。

## 核查顺序

1. 保存事件与告警 ID、时间窗、来源产品。区分平台映射的实体与人工确认的设备或账户；共享 IP 和显示名不是稳定的主键。
2. 关键告警回到原始记录复核，存 `event_time`、`ingest_time`、时区和偏差范围。按主机和租户分别处理关联键，不强排证据不足的先后。
3. 将事件标记为直接证据、关联或假设；列明调查没有覆盖的终端和时段。

## 判读示例

示例：两条告警共用一个地址，但资产映射显示该时段有几个组织内客户端共用出口。时间线只记「地址相关」；没有设备 ID 或身份侧证据前，不把它们合并成同一设备。

## 验收

结论应能由告警 ID 或脱敏原始记录重新定位，图谱连线和告警计数不能替代证据。
