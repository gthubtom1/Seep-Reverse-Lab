---
name: seep-extension-message-trust-audit
description: 逐条审查扩展消息发送端、动作授权、输入约束和响应数据。
scope: 只读消息流审计与修复
sources:
  - "https://developer.chrome.com/docs/extensions/develop/concepts/messaging"
  - "https://developer.chrome.com/docs/extensions/develop/security-privacy/stay-secure"
---

# 扩展消息：接收端逐项验证

**从有权限执行的接收端倒查。** 列出一次性消息、长连接、外部监听器及页面桥接；为每条链画出「发送者 → 内容脚本/界面 → 后台动作 → 响应」。标记来源的可验证标识与请求自报字段，二者不要混用。

1. **先认来源，再认动作。** 按消息类型核对浏览器提供的扩展 ID、origin、页面/帧信息是否满足业务规则；默认拒绝无效来源和不支持动作。`externally_connectable` 只能缩小接触面，接收端仍需授权每项操作。
2. **字段白名单。** 验证消息类型、必填字段、长度和枚举，外部输入不直接决定具权限的请求目标或调用参数。返回最小必要数据；内容脚本的响应按可能被网页看到处理。
3. **让错误与成功可区分。** 复核超时、断开、重复响应和版本差异，避免后台副作用已发生但发送端误报成功。用自有代码的普通合规示例和测试替身验证允许/拒绝策略以及失败无副作用，不向实际页面发探测消息。

**失败信号**：仅凭请求里的角色/域作判断；声明有白名单但接收器没有验证；后台向内容脚本返回私密字段；断线后操作状态被默认为成功。

来源：[Chrome 消息传递](https://developer.chrome.com/docs/extensions/develop/concepts/messaging) · [Chrome 扩展安全建议](https://developer.chrome.com/docs/extensions/develop/security-privacy/stay-secure)
