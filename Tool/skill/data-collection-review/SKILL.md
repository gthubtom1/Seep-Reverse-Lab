---
name: data-collection-review
title: "授权数据采集、解析与质量工程"
description: "分页采集、字段提取、字体映射、去重、断点、限流退避、结构漂移与回归。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 授权数据采集、解析与质量工程

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：分页采集、字段提取、字体映射、去重、断点、限流退避、结构漂移与回归。

输入：允许采集的来源/路径/字段、robots/服务约定、请求与时间预算、脱敏响应/字体、主键和保留策略。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, node`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'node']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 明确来源、账号/字段边界、频率/总量和保留策略，优先已提供快照；公开可见不自动等于允许任意批量采集。

2. 对比原始响应、渲染视图、状态码与业务 schema，将挑战页、缺字体、字段变化、授权失败和限流分开，不从 403 直接断言原因。

3. 建立解析器 fixture：原始字节/头/时间/来源摘要与预期字段；授权字体资料按具体字体摘要建 cmap/字形映射并标未确认字符。

4. 在线采集仅使用批准精确来源，设置 timeout、响应体积、总页数、单并发与 QPS；遇 401/403/挑战暂停，429 尊重 Retry-After，禁止轮换身份绕限制。

5. 按稳定业务键增量保存 JSONL，原始正文与标准化对象分开；先持久化记录，再提交游标/完成键，重启允许重复读取但不得重复入库。

6. 用质量脚本检查坏行、缺字段、类型/结构漂移与主键冲突；错误行隔离，不能静默丢弃后报告完整率。

7. 修复解析映射后以旧/新 fixture 回归，对比记录数、完整率、重复与失败分布；交付来源/窗口/参数、断点和删除策略。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [01-anti-crawl-layers.md](references/01-anti-crawl-layers.md)
- [02-font-anti-crawler.md](references/02-font-anti-crawler.md)
- [04-collection-engineering.md](references/04-collection-engineering.md)
- [05-drift-and-regression.md](references/05-drift-and-regression.md)

## 下游专业入口

- [浏览器业务流程自动化与证据 QA](../browser-workflow-qa/SKILL.md)
- [人机校验集成、坐标与票据验证](../human-verification-review/SKILL.md)
- [API 契约、授权与业务安全测试](../api-security-review/SKILL.md)

## 交付与验收

交付：采集/解析方案、JSONL 与来源摘要、主键/断点策略、坏行与漂移报告、可复现回归。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

不导入前置门求解、指纹伪装或代理防封链；缺授权/接口或反自动化挑战时暂停该来源，离线解析仍可继续。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
