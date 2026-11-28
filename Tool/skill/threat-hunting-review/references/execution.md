# 可执行查询、规则与对照

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

先用已知存在记录验证查询和时间范围。下列 KQL 只读查询在已批准 XDR/SIEM 接口执行，按实际 schema 适配：

```kusto
DeviceProcessEvents
| where Timestamp > ago(1d)
| summarize executions=count(), devices=dcount(DeviceId) by FileName, InitiatingProcessFileName
| order by executions asc
```

稀有组合是调查线索，不是恶意结论。分组前核 DeviceId 覆盖、采集器/事件版本及软件更新时间。将命中回原始事件，检查父进程字段归属与正常维护。

合成日志规则示例：

```yaml
title: Local Lab Marker Observation
id: 2dd06a95-7549-4a86-b14c-b5e928c8502c
status: experimental
description: Matches only the synthetic lab marker; no attack coverage claim.
logsource:
  product: windows
  category: process_creation
detection:
  selection:
    CommandLine|contains: SEEP-LAB-OBS-001
  condition: selection
falsepositives:
  - Approved lab marker generation
level: informational
```

保存为本地 YAML 后由已安装转换器按本地 pipeline 转换；命令/schema 随版本变化，先查 `sigma convert --help`。正例含标记、反例普通命令、空值、大小写/字段类型各一条。规则转换后必须在真实后端或兼容评估器回放，不以 YAML 解析通过代替匹配验证。

召回只在标注正例集定义，误报率需正常样本分母；没有负例只能报告命中数。部署与自动处置是后续任务，交付携带字段映射和响应建议。

原版 MCP 的实际函数、参数和覆盖限制见 [工具衔接](../../assessment-tooling-review/references/tool-adapters.md)。仅使用当前宿主已注册且 schema 一致的能力。
