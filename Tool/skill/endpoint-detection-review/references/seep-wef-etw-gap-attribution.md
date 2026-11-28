---
name: seep-wef-etw-gap-attribution
description: 按源、传输、解析、查询四层定位 WEF 与 ETW 遥测缺口。
scope: 仅遥测与检测验证，不作默认建议
classification: 高级 · 仅限授权自用研究
sources:
  - "https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection"
  - "https://learn.microsoft.com/en-us/windows/win32/etw/about-event-tracing"
---

# WEF / ETW：先验证管道，再解释缺口

**高级 · 仅限授权自用研究**

**仅遥测与检测验证，不作默认建议**

| 层级 | 用现有记录核查 |
|---|---|
| 源端 | 记录设备/版本、有效审计策略、通道或 ETW 提供者、UTC 事件时间。以一条已批准的正常活动作对照。 |
| 采集与传输 | WEF 查看订阅成员、端侧操作日志、WEC 心跳、书签与交付时限；本地事件日志覆盖旧记录时，收集端不一定收到明确缺口提示。ETW 核对会话已有的事件/缓冲丢失统计和消费端健康。 |
| 解析与存储 | 用同一记录比对原始 XML 或 ETL 解码与入库字段；确认事件版本、格式、字段类型、时区和保留期，记录解析错误与滞后。 |
| 查询 | 核对设备及时间范围、访问权限、时区与筛选条件。分别量化设备纳管覆盖、对照事件到达率和源端到入库延迟。 |

**失败信号**：心跳正常但对照事件没入库、恢复连接后出现留存空窗、格式切换后字段成片空值、ETW 丢失统计增长。按证据标「未生成／未送达／不可解析／不可查询／待定」，每项指定负责人和复测窗口；无遥测不证明无活动或防护失效。

来源：[Microsoft WEF/WEC](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection) · [Microsoft ETW 架构和事件丢失](https://learn.microsoft.com/en-us/windows/win32/etw/about-event-tracing)
