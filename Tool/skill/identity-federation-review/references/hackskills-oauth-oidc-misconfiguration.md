<!-- Legacy attribution: yaklang/hack-skills @ 6fbf0bc8d5c71830d62543a308d8744606c43d7c; legacy header states MIT. Adapted with local routing. -->
# OAuth/OIDC 验证重点

核 state 与会话/一次性绑定、redirect_uri 精确匹配、PKCE S256 与 verifier、OIDC nonce、issuer/audience/azp、scope 和账号绑定。web/SPA/mobile 分别验收。

在批准自有集成中先正常登录，再以合成参数做错 state/nonce/audience 和旧 session 对照，检查本地会话未建立。账号映射以 issuer+subject，为链接/迁移保留再认证与审计。纯 token 验证接 [API](../../api-security-review/SKILL.md)，XML 联邦接 [SAML](hackskills-saml-sso-assertion-attacks.md)。

来源：https://openid.net/specs/openid-connect-core-1_0.html ，https://www.rfc-editor.org/rfc/rfc9700 ，https://github.com/yaklang/hack-skills 。
