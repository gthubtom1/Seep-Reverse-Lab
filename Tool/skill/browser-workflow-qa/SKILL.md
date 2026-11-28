---
name: browser-workflow-qa
title: "浏览器业务流程自动化与证据 QA"
description: "打开页面、填表、登录测试、交互回归、可访问性快照、截图与请求关联。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 浏览器业务流程自动化与证据 QA

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：打开页面、填表、登录测试、交互回归、可访问性快照、截图与请求关联。

输入：明确页面范围、测试账号/数据、预期业务状态、浏览器版本/viewport/DPR、已有 Playwright 或 MCP 会话。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`node, agent-browser`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['node', 'agent-browser']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 先核现有浏览器工具 schema、可用浏览器及会话所属账号，确定测试数据和可提交动作，避免复用含真实会话的持久 profile。

2. 创建隔离 context，固定 viewport/locale/时区，设置导航和动作超时；记录版本、页面状态及 fixture 来源。

3. 按可访问性 role/name 或新 snapshot 引用定位控件，交互前核目标，页面刷新后重新获取引用，不猜 e1/e2。

4. 对正常与错误输入分别填表，提交前布置 waitForResponse 或目标状态等待；有长连接页面不以 networkidle 作为唯一等待。

5. 分别断言 UI、请求结果与持久业务状态；截图只留需要区域并遮盖敏感字段，HAR/trace 原始会话按敏感证据管理。

6. 遇挑战记录 challenge→票据→业务状态，交给 human-verification-review；采集需求交给 data-collection-review。

7. 在 finally 中关闭 context/browser，记录用例计数、失败截图、断言与重跑命令；修复后只扩测受影响流程。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [playwright-cheatsheet.md](references/playwright-cheatsheet.md)
- [distilled-captcha-evidence.md](references/distilled-captcha-evidence.md)
- [distilled-challenge-session-state.md](references/distilled-challenge-session-state.md)

## 下游专业入口

- [人机校验集成、坐标与票据验证](../human-verification-review/SKILL.md)
- [授权数据采集、解析与质量工程](../data-collection-review/SKILL.md)
- [API 契约、授权与业务安全测试](../api-security-review/SKILL.md)

## 交付与验收

交付：自动化流程、稳定定位器、业务断言、脱敏截图/trace 位置、失败重现与回归记录。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

仓库含 Playwright MCP 源码不代表依赖或浏览器已经安装；桌面 UI 自动化是外部可选能力，未经探测不声称可用。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
