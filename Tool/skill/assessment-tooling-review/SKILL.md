---
name: assessment-tooling-review
title: "授权安全评估工具与验证实施"
description: "工具选择、端口/服务验证、代理流量分析、选定模板检查、候选问题人工复验。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 授权安全评估工具与验证实施

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：工具选择、端口/服务验证、代理流量分析、选定模板检查、候选问题人工复验。

输入：精确目标清单、允许协议/端口/方法、请求和时间预算、测试账号、现有捕获/扫描导出、工具与本地规则包。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, nmap, nuclei, curl`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'nmap', 'nuclei', 'curl']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 从测试目标选最少工具：服务识别选 Nmap，HTTP 检查选 curl/已注册 Burp 或 Reqable，模板检查选 Nuclei；不因工具存在而扩张测试面。

2. 只探测可执行文件路径，另核本地版本帮助和 MCP tools/list 的实际 schema。文件存在只算 DISCOVERED；未运行健康检查不称 READY，缺后端或模板则 DEGRADED。

3. 将主机、端口、URL 和重定向范围写入任务卡，固定并发、超时、总请求上限与停止条件；先检查选用模板是否含外连、代码执行或写入。

4. 授权在线任务先执行一项有限服务识别或单请求基线；保留原始 XML/JSON、命令、退出码、工具/模板摘要及目标身份。离线任务直接解析既有导出。

5. 有确切模板且已批准请求预算时才执行该模板，不默认全库扫描；不自动更新模板。HTTP 200、版本匹配和 DNS 回连均先记候选。

6. 用正常请求与单变量对照验证候选，检查真实业务结果和副作用；将鉴权、源码、联邦身份等问题交给专业入口。

7. 将成功、失败、未安装、未测试分栏；保存可复现命令与最小证据，生成复测参数而非再次全量扫描。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [burpsuite-mcp-guide.md](references/burpsuite-mcp-guide.md)
- [nuclei-guide-2026.md](references/nuclei-guide-2026.md)
- [automation-loop-pattern.md](references/automation-loop-pattern.md)

## 下游专业入口

- [API 契约、授权与业务安全测试](../api-security-review/SKILL.md)
- [源码安全审计、修复与回归](../source-code-audit/SKILL.md)
- [授权红队与紫队演练总控](../red-team-exercise-review/SKILL.md)

## 交付与验收

交付：工具状态表、有界测试计划、原始结果、候选/确认区分、复验与复测命令。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

MCP 后端均为可选，仓库不保证 pentestMCP、Burp、Reqable、Nuclei 已安装或已注册；不导入 payload 归档或自动利用系统。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
