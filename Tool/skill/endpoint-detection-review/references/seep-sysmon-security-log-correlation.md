---
name: seep-sysmon-security-log-correlation
description: 用 Sysmon 与 Windows Security 原始事件核对进程和模块观测。
scope: 仅遥测与检测验证，不作默认建议
classification: 高级 · 仅限授权自用研究
sources:
  - "https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/overview"
  - "https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-events"
  - "https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688"
---

# Sysmon 与 Security 进程证据校对

**高级 · 仅限授权自用研究**

**仅遥测与检测验证，不作默认建议**

- **证明数据真的到源端。** 从 Sysmon Operational 与 Security 的脱敏原始事件核对已知正常程序启动；保存系统版本、有效策略、通道、提供者、事件版本和 UTC 时间。Sysmon 1 是进程创建，5 是退出，7 是映像加载；事件类型是否启用和有效筛选应按部署核对，尤其 7 非默认采集。
- **关联先认身份。** Sysmon 同源优先用 `ProcessGuid` 配设备；4688 的 `NewProcessId` 常以十六进制表示，统一数值后结合设备、进程路径、创建时间及父进程核对。PID 会复用，登录 ID 只能在本机相应登录上下文中关联。
- **缺字段另报。** 4688 依赖进程创建审计，命令行另依赖策略且可能含敏感参数。缺值先比对原始 XML 与入库字段，按最小必要范围留存、限制访问；勿将空命令行视作无参数。

**验收**：标明每类「已观察／策略未覆盖／字段缺失／尚待复核」。**失败信号**：跨设备按 PID 拼接、同类事件数量骤降、更新后字段迁移，或把未配置记录当作端点防护结论。

来源：[Microsoft Sysmon 概览](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/overview) · [Sysmon 事件语义](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-events) · [Security 4688 字段](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688)
