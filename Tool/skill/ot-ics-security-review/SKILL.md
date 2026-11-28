---
name: ot-ics-security-review
title: "OT/ICS 分区、协议与安全评估"
description: "Purdue 分区、PLC/HMI/SCADA 清单、工业协议抓包、跨区规则与维护验证。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# OT/ICS 分区、协议与安全评估

## 触发与输入

用于：Purdue 分区、PLC/HMI/SCADA 清单、工业协议抓包、跨区规则与维护验证。

输入：站点/设备清单、Purdue/IEC 分区图、镜像 PCAP、工程配置导出、固件版本、过程边界和现场联系人。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, tshark`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'tshark']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 按生产过程与关键性记录 PLC/RTU/HMI/工程师站/历史库/SIS，列站点、区/通道、所有者、维护窗口与安全停止条件。

2. 从已有 SPAN 抓包和配置建立协议资产表，区分 IP/端口推测与协议字段确认，避免将普通 IT 扫描器直接投向 OT。

3. 按 Modbus 功能码、S7/EtherNetIP 会话与 DNP3 方向核正常读写角色，记录发起者、响应者、例外时段；端口命中不等于设备型号。

4. 把实际跨区会话与防火墙白名单对照，检查远程维护跳板、认证、MFA、会话审计和临时通道到期。

5. 离线核工程文件/固件版本与厂商公告，分开受影响版本、启用条件、物理访问需求和过程后果，不默认刷固件。

6. 仅在已批准维护窗口按厂商确认的只读/健康检查验证指定设备，设单次/速率上限并由现场观察过程状态；异常立即停止。

7. 提交分区/访问/补丁修复和可回退计划，以配置与业务过程稳定性及审计可见性共同验收。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [ot-safe-assessment.md](references/ot-safe-assessment.md)

## 下游专业入口

- [证据图、架构图与可编辑图表生成](../evidence-diagramming/SKILL.md)
- [数字取证、时间线与伪影分析](../digital-forensics-review/SKILL.md)
- [授权红队与紫队演练总控](../red-team-exercise-review/SKILL.md)

## 交付与验收

交付：资产与跨区通信表、协议证据、过程影响说明、修复/回退/现场验收。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

默认被动和离线；不提供写寄存器、停机、投毒或 SIS 干扰流程，模拟器验证不外推生产可靠性。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
