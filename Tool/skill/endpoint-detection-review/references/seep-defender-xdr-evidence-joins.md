---
name: seep-defender-xdr-evidence-joins
description: 在 Defender XDR 区分新进程、加载模块、发起者和防护事件。
scope: 仅遥测与检测验证，不作默认建议
classification: 高级 · 仅限授权自用研究
sources:
  - "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table"
  - "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceimageloadevents-table"
  - "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceevents-table"
---

# Defender XDR：区分进程、模块与防护动作

**高级 · 仅限授权自用研究**

**仅遥测与检测验证，不作默认建议**

1. **确认覆盖和表意。** 记录设备接入、采集窗口及表可用性。`DeviceProcessEvents` 表示进程活动，`DeviceImageLoadEvents` 中的文件字段指加载模块，`DeviceEvents` 的动作类别以当前门户 `ActionType` 解释为准。记录启动、加载、策略触发或阻断的分别证据；看到其中一类不等同于其他类成立。
2. **核对关联方向。** 在有值时用 `DeviceId` 配 `DeviceProcessEvents.ProcessUniqueId` 对应其他事件的 `InitiatingProcessUniqueId`；缺稳定键时，用同设备、PID、进程创建时间与窄窗口复核，重复候选保留「不确定」。`ReportId` 是循环计数，需要搭配设备名与时间，不能单独作唯一键。
3. **辨别字段归属。** `InitiatingProcessSignerType` 描述发起进程而非新进程；版本资源不是签名证据。单列目标文件与发起进程哈希，`SHA256` 常缺失，匹配只比较同类算法且记录空值。

**验收**：将已知正常活动的原始记录与 Sysmon 或 Security 独立对照，留存关联键、源行及差异理由。**失败信号**：跨设备同 PID 误配、模块哈希被当成主程序哈希、未接入设备被计为「零事件」。弱覆盖和未启用的设备分开报。

来源：[DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table) · [DeviceImageLoadEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceimageloadevents-table) · [DeviceEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceevents-table)
