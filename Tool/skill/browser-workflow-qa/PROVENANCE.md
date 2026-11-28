# browser-workflow-qa 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/browser-automation/`。
- 目标目录名与 SKILL frontmatter `name` 保留。SKILL 为领域工作流改写，索引按需路由；保留适用实质资料，修复缺失路径并编写执行衔接，未把旧工具表当安装状态。
- `imported` 为字节相同，`adapted` 为节选/内容或路径修订，`integration` 为根据旧入口补写衔接，`new` 为本次新增。来源哈希以固定提交原始 blob 字节计算，目标哈希以落盘字节计算，不混用。
- 没有复制完整旧系统、全量 payload、自动安装器或其他领域目录。工具与业务的真实集成在本次均未实跑；本地检查与外部待核分开记录。

## 许可与归属

旧提交根 `LICENSE` 已在本地读取，文本为 GNU GPL Version 3，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`，与目标 [根 LICENSE](../../../LICENSE) 摘要一致。源项目自有材料沿用该文本；未据此覆盖各文件原有第三方许可声明。许可证原文入口：https://www.gnu.org/licenses/gpl-3.0.html 。

第三方头中出现的许可仅作为已有声明保留；本次未联网核查上游 LICENSE、作者权利链或固定上游 URL 当前有效性。没有单文件许可证/明确声明的第三方资料记为**待核**；链接是可复核定位，不声称已在线验证许可兼容。新增衔接与辅助代码遵循本仓库根 LICENSE，保留旧材料的署名与适用例外。

## 旧源原始文件 SHA-256

包含实际阅读/借鉴的旧入口、参考索引、资料与脚本；未迁入的 consulted 脚本不代表已作为依赖引入。

| 固定提交内路径 | 原始 SHA-256 |
|---|---|
| `Tool/skill/browser-automation/SKILL.md` | `5bf687bc24014f929625cacb9b23ad1b5ebd2332a92ab4516e5817be5e70e0c3` |
| `Tool/skill/browser-automation/references/_index.md` | `a7de575ebd29ca3a522c1d6782b0a79b14f32f9123f4d1cf3527a6a9b0c0e57b` |
| `Tool/skill/browser-automation/references/distilled-captcha-evidence.md` | `129e249c6ca1ce45aa72b161c6e2356445082df1c687657f2b996ac48de504df` |
| `Tool/skill/browser-automation/references/distilled-challenge-session-state.md` | `fd52c6b366603dff79c6f53ed913250edc1dd05c4f4c52b9dbec4a959d6ce1b6` |
| `Tool/skill/browser-automation/references/playwright-cheatsheet.md` | `b4d94649b4e18b54a9cbc3d89e59fe412ac1acc039e8070a7b47e4f8e1209163` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `80f88f5d81aeeeed2e6ba6a8ca954f1588ae3aacf2ddae0d6706315e76fe0148` |
| [references/distilled-captcha-evidence.md](references/distilled-captcha-evidence.md) | adapted | `Tool/skill/browser-automation/references/distilled-captcha-evidence.md` | `34299507aaefe2aa930ee3581bdfde96db14bde235106dd93f59ff87215c4457` |
| [references/distilled-challenge-session-state.md](references/distilled-challenge-session-state.md) | adapted | `Tool/skill/browser-automation/references/distilled-challenge-session-state.md` | `aa9df7e6aa1b9aa9a0960ef11fd6bebd5bf43444958ddeed9ad2246d01a8071b` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/browser-automation/SKILL.md` | `5cfee7de272f850e756690b4ba9b63036d7a4afe9126f7d4b6dc2881fa4fccac` |
| [references/playwright-cheatsheet.md](references/playwright-cheatsheet.md) | adapted | `Tool/skill/browser-automation/references/playwright-cheatsheet.md` | `c0fef20a554f3fe88a475f9e412c3e86c324fed77aa98dba9578045eb7716163` |
| [scripts/fixture_qa.cjs](scripts/fixture_qa.cjs) | new | `本次新增` | `91b9e22028d987b1c79c09b0625aaea2d4be41eb356ce89bf2bf50926481443e` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/browser-automation/SKILL.md` | `aa6ff1111f0b850d560b461821856d685b5c032abdecf5aadd6eb005d3852e62` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://developers.google.com/recaptcha> — 定位待在线复核；该页许可未单独核实。
- <https://developers.google.com/recaptcha/docs/verify> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/microsoft/playwright-mcp> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/vercel-labs/agent-browser> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/zhexulong/openreverse> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/zhexulong/openreverse.git> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/windows/win32/winauto/entry-uiauto-win32> — 定位待在线复核；该页许可未单独核实。
- <https://mitmproxy.org/> — 定位待在线复核；该页许可未单独核实。
- <https://playwright.dev/docs/intro> — 定位待在线复核；该页许可未单独核实。
- <https://www.w3.org/TR/pointerevents3/> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
