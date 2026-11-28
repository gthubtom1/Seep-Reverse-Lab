---
name: source-code-audit
title: "源码安全审计、修复与回归"
description: "白盒/PR 差分审计、SAST、授权/注入/解析边界、代码修复和安全回归。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 源码安全审计、修复与回归

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：白盒/PR 差分审计、SAST、授权/注入/解析边界、代码修复和安全回归。

输入：仓库与提交/diff、语言/构建配置、入口与部署架构、测试约束、现有扫描导出及本地规则。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, rg, semgrep, codeql, bandit, gosec`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'rg', 'semgrep', 'codeql', 'bandit', 'gosec']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 固定审查提交、目录/服务/变更范围与生成代码排除，列信任边界、高价值资产和未见的部署配置；ASVS 要求带版本。

2. 从请求/文件/队列入口到数据库、进程、模板与后台任务画 source→transform→sink，并从副作用倒查授权位置。

3. 先用本地搜索定位危险调用，再在已有工具/本地规则下做离线 SAST；不使用会下载规则的 auto 配置，不执行仓库安装脚本。

4. 逐条追数据流、库选项和实际约束，合并根因而保留入口；误报必须指出已生效控制，证据不足保留候选。

5. 检查对象/字段/租户/异步任务权限、结构与数据分离、解析前限额、固定运行时类型及失败原子性。

6. 在用户要求修复时提交最小补丁，用合成对象、mock sink 和正常/拒绝/异常对照验证无副作用，记录修复提交。

7. 复扫同边界并走查相邻入口，交付 CWE 根因、位置、可达性、修复和回归；未跑构建/测试写明原因。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [sast-review-checklist.md](references/sast-review-checklist.md)
- [seep-asvs-scope-and-architecture.md](references/seep-asvs-scope-and-architecture.md)
- [seep-authorization-policy-and-effects.md](references/seep-authorization-policy-and-effects.md)
- [seep-deserialization-trust-and-schema.md](references/seep-deserialization-trust-and-schema.md)
- [seep-interpreter-boundary-review.md](references/seep-interpreter-boundary-review.md)
- [seep-sast-root-cause-triage.md](references/seep-sast-root-cause-triage.md)

## 下游专业入口

- [软件供应链、SBOM 与构建信任验证](../supply-chain-security-review/SKILL.md)
- [API 契约、授权与业务安全测试](../api-security-review/SKILL.md)
- [LLM 应用与 Agent 权限边界验证](../llm-agent-security-review/SKILL.md)

## 交付与验收

交付：审计范围、数据流、人工分诊、根因与 CWE、最小补丁、正常与拒绝回归证据。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

不因 SAST 零告警声称通过完整 ASVS；构建工具和规则缺失时支持人工审计并列覆盖缺口。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
