# 联邦身份正负对照与可追踪证据

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```mermaid
sequenceDiagram
  actor U as Test user
  participant RP
  participant IdP
  U->>RP: Start login
  RP->>IdP: authorize with state and PKCE challenge
  IdP-->>RP: callback with code and state
  RP->>IdP: token exchange with verifier
  IdP-->>RP: ID token
  RP->>RP: Validate issuer audience nonce signature time
  RP-->>U: Bound local session
```

每步保留 request_id、客户端、会话摘要、时间及受信身份配置；不保留可用授权码/token 正文。JWT 本地解码仅用于字段定位：

```python
import base64, json
# segment 为合成 JWT 的 payload 段；这不是验签
segment = 'eyJpc3MiOiJodHRwczovL2lkcC5leGFtcGxlIn0'
print(json.loads(base64.urlsafe_b64decode(segment + '=' * (-len(segment) % 4))))
```

| 对照 | 预期 |
|---|---|
| 正常账号与正确 state/nonce/PKCE | 建立正确本地身份 |
| 错 state / verifier | 不建会话 |
| 错 issuer/audience/nonce 或过期 | 不建会话 |
| 旧 SAML assertion / 错 Recipient | 拒绝并记录原因 |
| 注销后旧会话 | 按契约撤销 |

SAML 签名覆盖与被消费节点必须相同，校验库应拒绝歧义 ID；不把“XML 中出现 Signature”当通过。OIDC 支持的 flow/client 分别验收，账号绑定用 issuer+subject，不仅 email。真实密码学与服务端会话结果由应用集成测试提供，离线字段检查不能替代。
