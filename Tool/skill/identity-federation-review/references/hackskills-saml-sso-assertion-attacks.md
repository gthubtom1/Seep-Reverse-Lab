<!-- Legacy attribution: yaklang/hack-skills @ 6fbf0bc8d5c71830d62543a308d8744606c43d7c; legacy header states MIT. Adapted with local routing. -->
# SAML 断言信任与消费边界

核受信 issuer/密钥、签名覆盖节点与消费断言一致、Audience/Recipient/Destination/ACS、InResponseTo、NotBefore/NotOnOrAfter。XML 解析禁外部实体，重复/歧义 ID 交成熟库拒绝。

SP-initiated 与 IdP-initiated 流分别记录差异，正常与旧断言/错受众等负例使用本地合成 fixture 或自有集成。账号映射不因 email 文本相同就合并主体。对照输出包含 session 是否建立及审计理由。相关：[OIDC](hackskills-oauth-oidc-misconfiguration.md)、[源码解析边界](../../source-code-audit/SKILL.md)。

来源：https://docs.oasis-open.org/security/saml/v2.0/ ，https://github.com/yaklang/hack-skills 。
