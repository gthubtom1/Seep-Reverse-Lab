---
name: identity-federation-review
title: "SAML/OIDC/OAuth 联邦身份测试"
description: "SSO、授权码/PKCE、state/nonce、SAML 签名覆盖、多租户 issuer 与账号绑定。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# SAML/OIDC/OAuth 联邦身份测试

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：SSO、授权码/PKCE、state/nonce、SAML 签名覆盖、多租户 issuer 与账号绑定。

输入：IdP/SP/client 范围、元数据/JWKS 副本、测试账号、重定向链、合成 token/assertion、客户端类型与登出策略。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, node`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'node']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 映射用户→SP/RP→IdP→回调→令牌交换→本地会话→登出，分开 OAuth 授权与 OIDC 身份认证。

2. 核受信 issuer、client_id、redirect_uri 精确匹配、JWKS 来源和轮换；多租户 issuer 校验与账号命名空间分开。

3. OIDC 记录 state/nonce 的会话绑定与一次性、PKCE S256 和 verifier 执行点，令牌校验 alg/iss/aud/azp/exp/nbf。

4. SAML 明确被签节点与实际消费断言相同，核 issuer、Audience、Recipient、Destination、InResponseTo 和时间窗口；XML 解析禁外部实体。

5. 用自有集成和测试身份执行正常登录及错 state/nonce/audience、旧断言、错误 session 拒绝对照，敏感 token 仅留摘要。

6. 复核账号链接、邮箱验证、组织/租户迁移和注销撤销，检查会话固定与旧浏览器会话是否失效。

7. 提交库配置/回调/映射修复，在 web/SPA/mobile 各实际客户端回归，缺客户端不泛称全 SSO 通过。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [sso-flow-checklist.md](references/sso-flow-checklist.md)
- [hackskills-oauth-oidc-misconfiguration.md](references/hackskills-oauth-oidc-misconfiguration.md)
- [hackskills-saml-sso-assertion-attacks.md](references/hackskills-saml-sso-assertion-attacks.md)

## 下游专业入口

- [API 契约、授权与业务安全测试](../api-security-review/SKILL.md)
- [Windows 与 AD 身份配置和检测验证](../windows-ad-security-review/SKILL.md)
- [云身份、Kubernetes 与容器安全验证](../cloud-k8s-security-review/SKILL.md)

## 交付与验收

交付：完整协议流、身份/密钥信任表、正负对照、账号绑定与登出结果、修复回归。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

JWT 解码不是验签；不使用生产真实身份重放或索取令牌，工具扩展和 IdP 日志均需实际探测。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
