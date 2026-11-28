# 狩猎假设、时间关联与评估

## 从线索到可证伪假设

例：“批准设备组中，普通业务服务账号在非维护窗由交互式进程启动新管理工具。”不预设恶意，先列软件更新、远程支持和维护任务的替代解释。假设卡包含资产分母、观察窗、数据表/字段、正常基线、命中后的查证步骤和终止条件。

数据就绪要求：设备在线且纳管、进程创建事件实际采集、父进程/主体字段可用、保留期覆盖窗口、时钟/延迟已知。查询控制样例应命中一条已知正常操作；无样例时不能用空结果证明无行为。

## 关联示例

以下示例按 DeviceId、PID 和创建时间关联文件事件，字段需当前后端核实；PID 不可单独跨整天 join。

```kusto
let starts = DeviceProcessEvents
| where Timestamp > ago(1d)
| where DeviceName == "lab-host"
| project DeviceId, ProcessId, Started=ProcessCreationTime, Image=FileName;
DeviceFileEvents
| where Timestamp > ago(1d)
| join kind=inner starts on DeviceId, $left.InitiatingProcessId == $right.ProcessId
| where abs(datetime_diff('second', InitiatingProcessCreationTime, Started)) < 2
| project Timestamp, DeviceId, Image, FileName, FolderPath, ActionType
```

若支持稳定 ProcessUniqueId 优先用它，缺创建时间的记录另列，不能静默删后报全覆盖。共享 IP、NAT、代理出口不作为单一设备身份。关联窗口由事件语义与测得偏差决定，2 秒只是示例。

## 正负回放集合

| 类别 | 目的 | 验收 |
|---|---|---|
| 合成/已确认正例 | 规则条件生效 | 命中预期 ID |
| 正常近似行为 | 控制误报 | 不命中或理由清楚 |
| 字段缺失/null/类型变化 | 防静默失效 | 有数据缺口告警或明确不适用 |
| 事件重复/迟到 | 去重与时窗 | 不重复开案，迟到有解释 |
| 相同 PID 不同创建时间 | 防错误归因 | 不合并主体 |

YARA 使用已提供工作副本与合成反例，编译通过和扫描通过分别记录；字符串过短、全样本 hash 等影响泛化需解释。Sigma 草稿可从 [本地 MCP](../../assessment-tooling-review/references/tool-adapters.md) 的 make_sigma_stub 接入，之后手工核 logsource、mapping/pipeline、level、falsepositives 和规则元数据。

输出规则版本、转换器/后端、测试集摘要、TP/FN/FP/TN 与样本来源；未见正常分母不写误报率。结论 rejected 需要可观察数据和反证，数据不就绪为 inconclusive。规范来源：https://sigmahq.io/docs/ ，https://yara.readthedocs.io/ 。
