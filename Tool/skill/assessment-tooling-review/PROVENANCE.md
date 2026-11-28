# assessment-tooling-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/pentest-tools/`。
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
| `Tool/skill/pentest-tools/SKILL.md` | `ff7f3ab8981d63de9ab1f2befe76e878e62c622675bd8e8057f44fc247072c7a` |
| `Tool/skill/pentest-tools/references/_index.md` | `e6b48adbdb2fbf666a6dde21397e4d3d74968ea6f5cb077a36eb9d48e55d6c10` |
| `Tool/skill/pentest-tools/references/automation-loop-pattern.md` | `256f99caa7b65efb6246e5286ccc2425e957e4bfd323fb59c4b30b114dc4283e` |
| `Tool/skill/pentest-tools/references/burpsuite-mcp-guide.md` | `7657929cf5eaa93fa7277de690dd390a3e1b243a61fbd2d55eb4f8299020db30` |
| `Tool/skill/pentest-tools/references/nuclei-guide-2026.md` | `479d866711e880dd66460369f010baeee0a8caaceb71d18fcb7f2ebff171c333` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `40c83bb1fda192fef8ee2b146389fa53196f31f4b6af6fb0ddf1868f41f552d6` |
| [references/automation-loop-pattern.md](references/automation-loop-pattern.md) | adapted | `Tool/skill/pentest-tools/references/automation-loop-pattern.md` | `3d21d7f615748fc234eeffa3673952ad45a317825292a5961bf35cd63e35dde5` |
| [references/burpsuite-mcp-guide.md](references/burpsuite-mcp-guide.md) | adapted | `Tool/skill/pentest-tools/references/burpsuite-mcp-guide.md` | `69a4f35955e50c33ee7a0626a1a07822e9232d5937d2c3ddd4708e4d88a85d5a` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/pentest-tools/SKILL.md` | `fa8309e9beec0e983f7944a8a12c80599ed078e3d99c72e592eb44886deb7e77` |
| [references/nuclei-guide-2026.md](references/nuclei-guide-2026.md) | adapted | `Tool/skill/pentest-tools/references/nuclei-guide-2026.md` | `c08019e4b08afe696cef8ffe6db98d89d6004c8dbd54fa3d902ffc0e2d6e7657` |
| [references/tool-adapters.md](references/tool-adapters.md) | new | `本次新增` | `d2bcc6653dcd4b4678b2d6519b87d1d52bb2e7c4e32fccd38b8192ab30635e8f` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/pentest-tools/SKILL.md` | `cf592f1a991326aa1141741690fd96bb639e2fb56cdfc99f1f00b4fe88c1ce04` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://book.hacktricks.wiki/> — 定位待在线复核；该页许可未单独核实。
- <https://docs.projectdiscovery.io/> — 定位待在线复核；该页许可未单独核实。
- <https://docs.projectdiscovery.io/tools/nuclei/overview> — 定位待在线复核；该页许可未单独核实。
- <https://evil.com> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/0xKayala/Custom-Nuclei-Templates> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/0xSteph/pentest-ai-agents> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/Armur-Ai/Pentest-Swarm-AI> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/FuzzingLabs/mcp-security-hub> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/PhialsBasement/nmap-mcp-server> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/addcontent/nuclei-mcp> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/danielmiessler/SecLists> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/emadshanab/Nuclei-Templates-Collection> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/enaqx/awesome-pentest> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/ffuf/ffuf/releases> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/honmashironeko/ProxyCat> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/othmanadi/planning-with-files> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/projectdiscovery/nuclei-templates> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/ramkansal/pentestmcp> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/ramkansal/pentestmcp.git> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/reqable/reqable-mcp-server> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/swisskyrepo/PayloadsAllTheThings> — 定位待在线复核；该页许可未单独核实。
- <https://portswigger.net/burp/documentation/desktop/mcp-server> — 定位待在线复核；该页许可未单独核实。
- <https://portswigger.net/burp/releases> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
