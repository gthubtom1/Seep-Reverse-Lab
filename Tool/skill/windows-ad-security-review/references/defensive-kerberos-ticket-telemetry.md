---
name: defensive-kerberos-ticket-telemetry
description: "4769：票据请求证据与解析版本"
mode: defensive
sources:
  - "https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4769"
---

# 4769：票据请求证据与解析版本

## 核查顺序

1. 按域控与日期验证「Kerberos 服务票据操作」采集范围。4769 记录 TGS 请求，不能独立证明服务访问结果。
2. 保留 `Event.Version`、服务标识、源地址、状态与票据加密类型；新版单列会话密钥加密类型。保留原始 XML，再规范化地址和时间。
3. 用旧版和更新后的既有事件验收解析；未知字段标「未报告」而非 0。加密类型变化先与补丁、服务和主机基线对照。

## 判读示例

同一天两台域控都有 4769，一台有 `SessionKeyEncryptionType`，另一台无该字段。先按 `Event.Version`、补丁范围和原始 XML 拆组；XML 有而索引无是解析缺口，XML 本来没有则是字段覆盖差异。

## 验收

交付 `域控 / 事件版本 / 字段覆盖 / 原始记录 ID / 缺口`，避免单凭加密类型判定入侵。
