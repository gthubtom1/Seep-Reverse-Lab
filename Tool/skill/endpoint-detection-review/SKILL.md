---
name: endpoint-detection-review
title: "端点观测、检测覆盖与良性仿真"
description: "Sysmon/Security/Defender XDR 关联、WEF/ETW 缺口、端点正常活动基线与检测复测。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 端点观测、检测覆盖与良性仿真

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：Sysmon/Security/Defender XDR 关联、WEF/ETW 缺口、端点正常活动基线与检测复测。

输入：设备/版本/策略清单、授权良性动作、原始 XML/JSON/CSV、时间窗、采集器和规则版本、延迟预算。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, powershell, pwsh, sigcheck, procmon`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'powershell', 'pwsh', 'sigcheck', 'procmon']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 记录设备纳管分母、防护/采集策略和构建身份；以原始文件摘要、版本和已有签名证据建立正常应用基线。

2. 选择已批准的普通程序启动或合成文件保存，写明动作 ID、UTC 时间、操作者及预期进程/文件信号；只在演练范围内实际实施。

3. 核本地 Sysmon 1/5/7 和 Security 4688 原始 XML，7 是否启用另查；命令行字段缺失与空参数分开，PID 十六进制先归一化。

4. 同设备优先使用 ProcessGuid/ProcessUniqueId，缺稳定键时结合 PID、创建时间和窄窗；XDR 发起进程字段与目标进程/模块字段分列。

5. 沿源、WEF/ETW 传输、解析、索引、查询五层定位丢失或延迟；记录订阅、事件版本、缓冲丢失、字段映射与访问权限。

6. 对规则输入使用正常对照及合成日志正例，区分可观测、可关联、已触发告警与响应完成；阻断不是每种良性活动的预期结果。

7. 修复采集/解析/规则后重复同一良性动作，核设备覆盖与延迟，产出差异及未观察原因。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [seep-defender-xdr-evidence-joins.md](references/seep-defender-xdr-evidence-joins.md)
- [seep-endpoint-artifact-baseline.md](references/seep-endpoint-artifact-baseline.md)
- [seep-sysmon-security-log-correlation.md](references/seep-sysmon-security-log-correlation.md)
- [seep-wef-etw-gap-attribution.md](references/seep-wef-etw-gap-attribution.md)

## 下游专业入口

- [威胁狩猎与检测规则工程](../threat-hunting-review/SKILL.md)
- [授权红队与紫队演练总控](../red-team-exercise-review/SKILL.md)
- [数字取证、时间线与伪影分析](../digital-forensics-review/SKILL.md)

## 交付与验收

交付：动作到原始事件关联表、覆盖分母、管道缺口归因、规则正负对照、复测结果。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

仅端点观测、检测验证和良性仿真；不包含隐蔽载荷、AMSI/ETW patch、unhook、EDR 逃逸或安全过滤器绕过。无告警不等于绕过成功。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
