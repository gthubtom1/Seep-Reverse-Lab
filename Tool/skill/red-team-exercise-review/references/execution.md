# 演练任务卡与阶段验收

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

每个阶段建立一张任务卡；下游只加载该任务所需专业 SKILL，不能把“整场授权”解释为任意活动授权。

```yaml
id: EX-01
objective: test_user reads synthetic report and SOC locates device
assets: [lab-web-01]
activity: normal_login_and_test_object_read
window_utc: agreed_window
operator: red_operator
white_contact: exercise_controller
budget: {requests: 6, concurrency: 1, max_seconds: 120}
preconditions: [test_account_ready, synthetic_report_ready, telemetry_healthy]
expected: [http_business_success, process_or_access_event, alert_if_rule_requires]
stop: [unexpected_target, business_health_degrades, budget_exhausted]
rollback: revoke_temporary_test_access_and_reset_synthetic_object
```

实施顺序：白队确认窗口 → 红队记录起始标记 → 专业入口执行批准动作 → 蓝队按动作 ID/设备/时间查询 → 业务方核合成对象状态 → 白队决定按计划继续。既有授权内不增加逐命令确认。

动作表使用 `exercise_id / stage / actor / target / event_time / ingest_time / evidence / business_result / detection_result`。源端有、索引无，定位传输或解析；索引有、规则无，核字段和条件；告警有、响应无，核工单和值班链。检测时延必须从同一标记起算，时钟偏差带区间。

复测至少保留原失败样例、修复版本和正常近似反例。验收分别写 `业务目标完成 N/M`、`数据链验收 N/M`、`检测场景 N/M`，未安装与未测单独列，不合并成通过。

下游：[工具实施](../../assessment-tooling-review/SKILL.md)、[端点仿真](../../endpoint-detection-review/SKILL.md)、[狩猎](../../threat-hunting-review/SKILL.md)。
