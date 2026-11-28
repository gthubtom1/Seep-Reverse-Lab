---
name: defensive-directory-change-evidence
description: "安全组变更与 5136 目录属性审计"
mode: defensive
sources:
  - "https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-security-group-management"
  - "https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4732"
  - "https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-5136"
---

# 安全组变更与 5136 目录属性审计

## 核查顺序

1. 按组范围选择事件：4728/4729 对应全局，4732/4733 对应本地或域本地，4756/4757 对应通用。分列执行者、成员 SID、目标组 SID 和记录源主机。
2. 对 5136 核对目录服务变更审计和目标属性的 SACL。按操作关联 ID、对象 GUID、属性名配对添加和删除记录；保留原始事件时间与记录 ID。
3. 用变更审批和采集覆盖解释未匹配项。未解析的 SID 保留原值，避免用显示名猜测对象身份。

## 判读示例

示例：同一 ObjectGUID、属性和操作关联 ID 下分别出现旧值删除、新值添加，可记录为一项属性替换；只有新值时，表格中的旧值写「未采集」。若同时有组管理事件，保留成另一条证据，不用组日志补造属性旧值。

## 验收

只看到一侧值、采集不全或 SACL 缺失时写「部分可见」；没有事件不是没有变更。
