# SPF、DKIM、DMARC 与转发验收

## 身份与对齐

| 机制 | 认证对象 | 额外核验 |
|---|---|---|
| SPF | envelope MAIL FROM；空发件时可能 HELO | IP/查找预算和发送时 DNS；pass 不保证 Header From |
| DKIM | d= 签名域、selector、被签头/正文 | 密钥、签名校验、规范化和实际被签内容 |
| DMARC | Header From 的域对齐 | SPF 或 DKIM 至少一种成功且对齐 |
| ARC | 转发链的封装声明 | 链有效与封装者受信仍分开，非自动安全证明 |

组织域对齐需可靠公共后缀数据，`endswith(domain)` 会误判。多个 From/畸形 MIME 的解释可能因网关不同，保留解析缺陷和原始字节，不强行得出唯一身份。

SPF 的 DNS 查找限额是实际评估路径，不简单统计文本 include 次数；重定向、嵌套和 void/error 条件也影响结果。DMARC 策略 p/sp、alignment、pct（若所用版本适用）、rua 与报告授权按现行标准核，未支持字段不靠词面解释。DNS 记录变更验收需要 TTL/缓存时间记录。

## 网关信任边界

Authentication-Results 只能信已识别的可信网关生成部分，攻击者也能预加同名头。Received 链从可信收件跳向上分析，转发前的发送 IP 和更早时间不是自动可信。保存 MTA 日志中的 queue/message/request ID，与 EML 对上再解释。

```bash
python scripts/inspect_eml.py examples/sample.eml
```

脚本只作解析，样例不声称认证成功。真实验 DKIM 需保存适当历史 DNS/可信验证日志；当前 DNS 不足以验证历史邮件。返回 parse 成功不代表头可信。

## 测试域/信箱回归

正常自有域邮件→认证结果；自有域转发→SPF/DKIM 改变与 DMARC 结果；错配置/过期密钥在隔离集成→拒绝/隔离与日志；合法邮件不被错误拦截。每条只有批准收件人，不向第三方探测或提交假凭据。

BEC 还需核租户委托/转发/OAuth 授权和业务确认流程，认证通过也可能来自被接管合法信箱。IOC 保留上下文、时间、置信与有效期，自动外投样本和封禁不在此流程。

参考：https://www.rfc-editor.org/rfc/rfc7208 ，https://www.rfc-editor.org/rfc/rfc6376 ，https://www.rfc-editor.org/rfc/rfc7489 。
