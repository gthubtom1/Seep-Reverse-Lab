# Playwright 与 agent-browser 的稳定交互

已安装 agent-browser 时：`agent-browser open <approved-url>` → `agent-browser snapshot -i` → 用本次实际引用 click/fill → 核业务状态 → `agent-browser close`。引用刷新后重取，不沿用伪造的 @username。

Node API 优先 role/name，使用 waitForResponse 与 click 的 Promise.all 避免响应竞态；长连接页面等待具体状态。隔离 context，保留证书验证，不默认 ignoreHTTPSErrors。

截图应遮盖敏感字段，trace/HAR 作为受限证据。关闭浏览器放 finally，缺浏览器/模块返回 DEGRADED，不下载。OpenReverse 是外部可选桌面工具，未探测的命令不作可执行能力承诺。

来源：https://playwright.dev/docs/intro ，https://github.com/microsoft/playwright-mcp ，https://github.com/vercel-labs/agent-browser 。
