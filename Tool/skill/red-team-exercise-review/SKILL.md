---
name: red-team-exercise-review
title: "授权红队与紫队演练总控"
description: "多阶段演练、攻击路径规划、实施协调、紫队检测验证与复测。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 授权红队与紫队演练总控

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：多阶段演练、攻击路径规划、实施协调、紫队检测验证与复测。

输入：演练章程、明确资产/账号/活动清单、窗口与速率预算、白队联系人、业务健康指标、蓝队日志入口。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, nmap, nuclei`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'nmap', 'nuclei']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 把业务目标转为可验收目标：例如测试账号读取合成报表，并让 SOC 在约定分钟内定位设备和主体；记录起点、终点及禁止触碰的系统。

2. 建立阶段图和角色表：白队负责窗口与停止，红队负责单项验证，蓝队负责遥测/告警，业务方确认影响；每阶段写前提、动作、证据、预期检测与回退。

3. 把资产发现与有界探测交给 assessment-tooling-review，API/身份/云控制交给对应专业入口。下发任务卡而非通用自动攻击循环，回收工具版本和实际覆盖范围。

4. 在已批准窗口实施正常登录、最小测试对象访问与明确选择的良性仿真。每次动作附 exercise_id、操作者、目标、起止时间和健康检查；超预算、目标漂移或业务异常即中止该阶段。

5. 按生成、转发、解析、可查询、告警、响应六层回收证据。红队动作成功与蓝队检测成功分别记账，阻断、漏采、迟到与规则未触发分别定位。

6. 阶段失败时根据证据重排剩余测试，用同范围的替代验证完成目标；扩大资产、活动或影响范围才是新的范围决策，既有批准内直接继续。

7. 收回临时测试授权、复位合成对象并保留操作日志；将缺口变为有负责人/期限/复测条件的工作项，以相同场景和正常对照复测后交付。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [defensive-detection-coverage-map.md](references/defensive-detection-coverage-map.md)
- [defensive-event-logging-acceptance.md](references/defensive-event-logging-acceptance.md)
- [defensive-incident-evidence-timeline.md](references/defensive-incident-evidence-timeline.md)
- [defensive-incident-response-checkpoints.md](references/defensive-incident-response-checkpoints.md)

## 下游专业入口

- [授权安全评估工具与验证实施](../assessment-tooling-review/SKILL.md)
- [API 契约、授权与业务安全测试](../api-security-review/SKILL.md)
- [端点观测、检测覆盖与良性仿真](../endpoint-detection-review/SKILL.md)
- [威胁狩猎与检测规则工程](../threat-hunting-review/SKILL.md)
- [证据驱动技术报告与文档编写](../evidence-report-writing/SKILL.md)

## 交付与验收

交付：阶段计划、任务卡、动作与遥测关联表、检测/响应延迟、未覆盖项、业务复位与复测记录。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

本入口支持规划和实施协调，不提供自动隐蔽侵入、凭据窃取、长期植入、清日志或 EDR 逃逸链。演练计划中的推测路径不得标为已实施。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
