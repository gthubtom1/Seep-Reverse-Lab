---
name: api-security-review
title: "API 契约、授权与业务安全测试"
description: "REST、GraphQL、WebSocket、SOAP、BOLA/BFLA、字段授权、会话与资源预算。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# API 契约、授权与业务安全测试

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：REST、GraphQL、WebSocket、SOAP、BOLA/BFLA、字段授权、会话与资源预算。

输入：OpenAPI/SDL/WSDL、网关路由导出、两个测试主体与合成对象、角色矩阵、捕获、允许变更和预算。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, curl`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'curl']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 按环境/服务/方法/路径/版本比对契约、部署和流量清单，明确未文档化、退役未关闭与不可达三类差异。

2. 建立主体×动作×对象归属×租户×字段×状态矩阵，给每行写允许/拒绝及可见副作用，至少有自身、同租户其他对象、跨租户与无会话对照。

3. 正常登录建立基线，测试令牌过期/注销/恢复后的旧会话拒绝；密钥、令牌正文不进入报告，验证器单元使用合成密钥。

4. 在已授权测试环境用两主体重放单个合成对象请求，一次只改变身份或对象。拒绝必须同时检查数据未写入、任务未入队；不遍历真实用户 ID。

5. 将读取字段与更新字段分开核对，检查 DTO、PATCH、嵌套与批量更新；GraphQL 检查 resolver 授权和深度/复杂度配置，WebSocket 检查握手与消息权限，SOAP 检查 schema 与解析选项。

6. 以小型组件测试验证分页、体积、重试、并发和后台计费上限；在线只做预算内边界样例，超限施压不作为默认操作。

7. 将已确认问题写成持久回归断言，在修复构建上重跑允许/拒绝对照和业务状态核查，并保留实际版本和覆盖分母。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [defensive-api-authorization-matrix.md](references/defensive-api-authorization-matrix.md)
- [defensive-api-deployed-inventory.md](references/defensive-api-deployed-inventory.md)
- [defensive-api-field-contract.md](references/defensive-api-field-contract.md)
- [defensive-api-identity-lifecycle.md](references/defensive-api-identity-lifecycle.md)
- [defensive-api-resource-budget.md](references/defensive-api-resource-budget.md)
- [rest-graphql-testing.md](references/rest-graphql-testing.md)

## 下游专业入口

- [SAML/OIDC/OAuth 联邦身份测试](../identity-federation-review/SKILL.md)
- [源码安全审计、修复与回归](../source-code-audit/SKILL.md)
- [授权安全评估工具与验证实施](../assessment-tooling-review/SKILL.md)

## 交付与验收

交付：API 库存、授权矩阵、逐行请求/响应与状态证据、字段与预算差异、修复回归结果。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。领域结论分为 `confirmed / candidate / inconclusive / not_tested`；案件 Evidence/Finding 生命周期依 [状态交接契约](../case-evidence-review/references/case-format.md#领域结论与记录生命周期的交接) 单独填写，用已有 notes 保留原结论和限制，不自动升级证据状态。比较器输出 `coverage_checked: false`，记录通过数不能代替计划矩阵覆盖或业务验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

契约暴露不自动构成漏洞；响应状态不证明授权正确；不默认做 DoS、元数据凭据访问或真实数据枚举。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
