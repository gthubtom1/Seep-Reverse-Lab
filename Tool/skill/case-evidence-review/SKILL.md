---
name: case-evidence-review
title: "案件证据图、完整性与交接校验"
description: "案件交接、Evidence/Finding/Path 引用、工作项覆盖、原始制品哈希与严格验收。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 案件证据图、完整性与交接校验

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：案件交接、Evidence/Finding/Path 引用、工作项覆盖、原始制品哈希与严格验收。

输入：case 目录、scope.md、timeline.md、workitems.md、evidence/E-*.md、report/*.md 与可选原始制品。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 以只读方式确认案件根目录与格式；原始制品和审阅输出分开，脚本路径按本目录解析，案件路径按调用者参数解析。

2. 运行标准模式获取 scope/证据/引用/工作项问题；scope 的授权状态只是资料字段，不是脚本授予新权限。

3. 逐条核 Evidence 的 ID、来源、复现命令/离线限制、severity/status 以及制品路径，缺项回原分析入口补证据。

4. 核 Finding 引用和置信度、Path 类型与证据、timeline/workitem 引用；人工核关联含义、独立证据和覆盖分母。

5. 用 --verify-hashes 验案件内制品摘要；拒绝越界路径，符号链接解析后仍不得越出根目录，外部原件用受控副本交接。

6. 对错误与严格模式警告补齐或明确降级，不通过改 ID/删引用掩盖缺失；更正以追加记录说明。

7. 需要完整案件验收时重新运行 --strict --verify-hashes，保存审阅结果到交付输出目录并记录审阅脚本版本，正式报告仍需人工技术复核。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [ops-evidence-finding-path.md](references/ops-evidence-finding-path.md)
- [ops-scope-contract.md](references/ops-scope-contract.md)
- [ops-timeline-workitem.md](references/ops-timeline-workitem.md)

## 下游专业入口

- [证据驱动技术报告与文档编写](../evidence-report-writing/SKILL.md)
- [数字取证、时间线与伪影分析](../digital-forensics-review/SKILL.md)

## 交付与验收

交付：JSON/Markdown 校验结果、问题定位、引用图计数、哈希核验与人工复核记录。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。领域结论使用 `confirmed / candidate / inconclusive / not_tested`；Evidence/Finding 的生命周期 status 按 [本地案件契约](references/case-format.md#领域结论与记录生命周期的交接) 单独填写，在已有 notes 中保留原结论和限制。confirmed 不自动变 validated；inconclusive/not_tested 的交接警告使严格模式失败，不能改成 observed 凑通过。严格失败只表示案件交接未完备，不阻止交付保留这些限制的技术报告。工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

Markdown 校验器不是法律授权或结论真实性证明，不执行证据中的命令；旧版灵活 Markdown 格式需按本地契约适配。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
