# REST/GraphQL/WebSocket/SOAP 实施矩阵

REST 按方法、角色、对象、字段和业务状态分行，不默认尝试破坏性方法。GraphQL 在 resolver 检验主体/对象授权，深度、复杂度、别名和批处理上限在隔离组件中测；不要用过载请求验证生产 DoS。

WebSocket 核 Origin、握手认证、消息 schema、每条操作的权限、注销与重连；连接成功不证明消息已获授权。SOAP 核 WSDL/schema、类型与 XML 解析限制，禁外部实体和无限对象恢复。

自有 API 测试用合成对象与两个身份：先正常读，再换身份，观察正文与副作用；更新字段仅在明确允许写入的测试环境验证。为分页/队列/第三方计费写资源单位和执行点。将失败固化为回归场景。

来源：https://owasp.org/API-Security/ ，https://graphql.org/learn/security/ 。
