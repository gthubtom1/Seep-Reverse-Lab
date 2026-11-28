---
name: evidence-diagramming
title: "证据图、架构图与可编辑图表生成"
description: "流程图、时序图、状态机、依赖/攻击路径图、Mermaid/DOT/PlantUML/SVG 与本地渲染。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 证据图、架构图与可编辑图表生成

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：流程图、时序图、状态机、依赖/攻击路径图、Mermaid/DOT/PlantUML/SVG 与本地渲染。

输入：实体/关系、边界、事件顺序、证据 ID、受众、输出格式、假设与未确认关系。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, mmdc, dot, plantuml, rsvg-convert, inkscape`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'mmdc', 'dot', 'plantuml', 'rsvg-convert', 'inkscape']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 从输入提取实体、稳定 ID、关系方向、时间和信任边界；每条关键边绑定证据，未确认关系用虚线及图例。

2. 按表达任务选格式：流程/状态/时序用 Mermaid，密集依赖用 DOT，正式 UML 用 PlantUML，精确静态排版可用 SVG。

3. 生成短 ASCII ID 和引号标签，先给主路径，再加失败/重试/异步分支；拆分过密图，不把时间邻近画成因果。

4. 逐边对照原始材料，图例解释信任区、证据状态、方向和单位；移除敏感账号/内部 URL。

5. 检查源语法并保存可编辑源。只对已审阅的本地源调用渲染器；缺工具返回 DEGRADED 和源文件，不联网渲染或临时下载。

6. 渲染成功后核退出码、输出非空、文字/边界/箭头可读，不能仅因旧输出存在就声称本轮成功。

7. 交付源、图像（若有）、证据映射、假设、渲染版本与重现命令，嵌入报告时保留源位置。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [diagram-patterns.md](references/diagram-patterns.md)
- [mermaid-flowchart.md](references/mermaid-flowchart.md)
- [mermaid-sequence.md](references/mermaid-sequence.md)

## 下游专业入口

- [证据驱动技术报告与文档编写](../evidence-report-writing/SKILL.md)
- [案件证据图、完整性与交接校验](../case-evidence-review/SKILL.md)

## 交付与验收

交付：可编辑图源、可选本地渲染图、图例、边到证据映射与假设。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

语法预检不替代真实渲染；外部渲染器可处理链接/包含，因此只接收已审阅源且运行环境自行隔离。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
