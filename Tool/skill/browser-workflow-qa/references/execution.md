# Playwright 接入与本地 fixture

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

已登记 Playwright MCP 时先取实际 tools/list 并核 browser snapshot/click/fill 能力；仓库中的源码 [package.json](../../../mcp/Tool/safe/playwright-mcp/package.json) 仅证明包版本，不证明浏览器依赖就绪。禁止 `npx` 隐式下载。

可选 Node API 探测（从已有项目依赖环境执行）：

```bash
node -e "try { console.log(require.resolve('playwright')) } catch(e) { console.log('DEGRADED: playwright module missing'); process.exitCode=3 }"
node scripts/fixture_qa.cjs
```

fixture 脚本使用内存 HTML、阻断所有网络请求、交互后断言输出并在 finally 关闭浏览器。它验证工具接通与表单断言，不涉及真实账号；缺模块或浏览器返回 DEGRADED，不自动安装。

真实页面示例模式：先 `getByRole('textbox', {name:'Search'})` 填入合成值，再用 `Promise.all([page.waitForResponse(predicate), button.click()])` 避免响应竞态。长期 WebSocket/SSE 页面等待业务信号，不一律等 networkidle。用具体验证元素/URL 与服务端结果确认完成。

截图遮盖敏感控件；trace/HAR 可能保存会话与正文，默认作为受限证据。定位失败先重新 snapshot、检查 iframe/可访问名称/页面版本，不用盲点坐标扩大动作。

原版 MCP 的实际函数、参数和覆盖限制见 [工具衔接](../../assessment-tooling-review/references/tool-adapters.md)。仅使用当前宿主已注册且 schema 一致的能力。
