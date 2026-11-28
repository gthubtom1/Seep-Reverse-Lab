---
name: seep-extension-csp-context-review
description: 按扩展页面、沙盒页面和内容脚本核对 CSP 适用范围及数据流。
scope: 只读安全策略审计与加固
sources:
  - "https://developer.chrome.com/docs/extensions/reference/manifest/content-security-policy"
  - "https://developer.chrome.com/docs/extensions/develop/concepts/content-scripts"
  - "https://developer.chrome.com/docs/extensions/develop/security-privacy/stay-secure"
---

# CSP：按执行上下文复核

**同一个扩展内可能有多份策略。** 按目标浏览器和版本，将弹窗/扩展页面/worker、manifest 声明的沙盒页面和内容脚本分列；解析 `content_security_policy` 的适用对象，区分未声明时的默认与平台强制的最低约束。不能用 Chrome 扩展页面默认值推断沙盒或网页上下文。

1. **固定脚本来源。** 优先使用随包分发且可追溯的代码，核对 CSP 中 `script-src`、`object-src` 及业务所需限制。若需 WebAssembly，记录用途与实际策略，不把平台允许的上界误当默认。
2. **隔离沙盒交互。** 沙盒页不直接拥有扩展 API；若有跨边界通信，检查接收端、动作和输入的校验。按用途收窄能力，扩展特权和用户秘密不通过桥接转交。
3. **沿渲染点审查。** 文本优先用文本 API；必须生成标记时使用经过审查的结构化构造或清洗。出厂 CSP 不能替代输入校验或数据授权。

**验收**：保留页面到策略的映射、明确的例外与负责人、已存在的安装或策略告警。**失败信号**：把默认政策与平台最低政策混为一谈；代码取自未批准来源；沙盒消息直接触发特权动作；策略写法在目标版本不被接受。

来源：[Chrome manifest CSP](https://developer.chrome.com/docs/extensions/reference/manifest/content-security-policy) · [Chrome 内容脚本 CSP](https://developer.chrome.com/docs/extensions/develop/concepts/content-scripts) · [Chrome 扩展安全建议](https://developer.chrome.com/docs/extensions/develop/security-privacy/stay-secure)
