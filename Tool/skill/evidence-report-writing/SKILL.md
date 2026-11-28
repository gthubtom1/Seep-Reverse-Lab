---
name: evidence-report-writing
title: "证据驱动技术报告与文档编写"
description: "技术报告、演练报告、漏洞修复说明、CTF writeup、README/API 文档与交付包。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 证据驱动技术报告与文档编写

## 触发与输入

用于：技术报告、演练报告、漏洞修复说明、CTF writeup、README/API 文档与交付包。

输入：受众、目的、范围、证据清单、发现/时间线、版本与工具限制、所需文件格式。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 先确定读者需要作出的决定，选技术说明、评估报告或 writeup 结构；以已有证据决定章节，不为填满模板编造结果。

2. 建立证据表：稳定 ID、来源、原始制品路径、SHA-256、观察时间、复现方式和敏感等级；派生截图/表格保留原始引用。

3. 将每条发现写成观察→解释→影响→修复，显式区分候选/确认/误报/接受风险并说明置信依据。

4. 为关键结论补调用路径/验证路径/解题步骤，列前提、命令、输出与限制；正常对照与失败尝试可解释证据边界。

5. 按任务需要选厂商报告骨架，普通任务使用通用结构；归属、IOC 和 ATT&CK 只有证据支持才加入。

6. 检查内链、代码块、图例与表格单位，使用 case-evidence-review 核证据引用和哈希；先完成实质内容再渲染。

7. 将草稿写入用户项目交付目录，列版本、遗留项、修复负责人和验收方式；脱敏副本与受限原件分开给出定位。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [security-report-templates.md](references/security-report-templates.md)
- [templates.md](references/templates.md)
- [vendor-report-rules.md](references/vendor-report-rules.md)

## 下游专业入口

- [案件证据图、完整性与交接校验](../case-evidence-review/SKILL.md)
- [证据图、架构图与可编辑图表生成](../evidence-diagramming/SKILL.md)

## 交付与验收

交付：可编辑报告、证据索引、可复现步骤、修复与复测建议、限制与引用列表。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

报告结构不替代实际验证；不把格式检查 PASS 写成技术结论成立，不自动发布或向外发送。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
