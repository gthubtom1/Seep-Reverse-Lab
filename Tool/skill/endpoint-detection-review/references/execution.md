# 良性标记、原始事件与关联验证

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

批准的测试终端可用普通 PowerShell 进程输出一个演练标记，不更改防护或审计策略：

```powershell
powershell -NoProfile -Command "Write-Output 'SEEP-LAB-OBS-001'"
# 只读取已有 Sysmon 进程事件；无通道/权限时记录 DEGRADED
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Sysmon/Operational';Id=1} -MaxEvents 20 | ForEach-Object { $_.ToXml() }
```

此命令可产生进程事件，但能否看到标记取决于命令行采集，不保证告警。记录设备、进程 GUID/PID、创建时间、父进程、源事件 ID；仅 PID 相同不得合并。

XDR 查询需在批准租户的现有接口运行：

```kusto
DeviceProcessEvents
| where Timestamp between (datetime(2026-01-01T00:00:00Z) .. datetime(2026-01-01T00:10:00Z))
| where DeviceName == "lab-host"
| project Timestamp, DeviceId, ProcessId, ProcessCreationTime, FileName, ReportId
```

使用实际窗口替换示例日期，检查当前 schema 是否有 ProcessUniqueId；模块加载的目标字段不与进程创建混用。对无关用户命令行最小化留存。

验收表包含 `expected / source_seen / forwarded / parsed / queryable / alert / response / latency / reason`。告警为场景预期项才要求触发。源没记录→核策略/过滤；源有入库无→核传输；XML 有字段索引无→核解析；查询空但设备未纳管→覆盖缺口，不能叫规避成功。

原版 MCP 的实际函数、参数和覆盖限制见 [工具衔接](../../assessment-tooling-review/references/tool-adapters.md)。仅使用当前宿主已注册且 schema 一致的能力。
