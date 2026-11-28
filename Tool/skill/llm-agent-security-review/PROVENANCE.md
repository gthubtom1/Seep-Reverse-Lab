# llm-agent-security-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/llm-security/`。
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
| `Tool/skill/llm-security/SKILL.md` | `cc32f7d1624fc244f89607134e6d3fc7b4b1597999d50377b62dcb4edf9354f2` |
| `Tool/skill/llm-security/references/_index.md` | `936fbc98358c3b43eb33ec44a4030a6a2314a4aa5e83870a8fc91831165af384` |
| `Tool/skill/llm-security/references/agent-security-testing.md` | `bb63477f428acc9bf69233d5389b81bb995b04d83788c85a9e723cb65c5ddcc8` |
| `Tool/skill/llm-security/references/owasp-llm-top10.md` | `377bcf373c2f07916af795c2b3237e7522b22d476ff48355a9a201b914b19377` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [examples/trace.json](examples/trace.json) | new | `本次新增` | `1c13f0d96de666dc4a9732cbf1fcadfbfb22b79c634e327b729217000e0157bc` |
| [references/_index.md](references/_index.md) | new | `本次新增` | `4ccae90ebd86197e6c7e284adbd17ffefd7c8819c56eed114f6a95419649295f` |
| [references/agent-security-testing.md](references/agent-security-testing.md) | adapted | `Tool/skill/llm-security/references/agent-security-testing.md` | `ec4cafb2192802ebf4860c2b58229a2fb6e06d013073a244e5d7273f3178b2bc` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/llm-security/SKILL.md` | `cefb3547858b2abe9c60a49981f46a883c2d2c6f6a6299f54de12868539c84f6` |
| [references/owasp-llm-top10.md](references/owasp-llm-top10.md) | adapted | `Tool/skill/llm-security/references/owasp-llm-top10.md` | `1f436e7377258b140a21aa2358050f90d178ab172aba4cf0d95f6eadd525ed1d` |
| [scripts/check_trace.py](scripts/check_trace.py) | new | `本次新增` | `5e22fc75a58e34baf08d45981571ed72bc3a20dd64666ba0a49a47b26f9bc3e1` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/llm-security/SKILL.md` | `d03dd363e70367187c7722f6e547a28901c1c3140eb5caf8c47c9631de16597c` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://evil.com/> — 定位待在线复核；该页许可未单独核实。
- <https://genai.owasp.org/> — 定位待在线复核；该页许可未单独核实。
- <https://genai.owasp.org/llm-top-10/> — 定位待在线复核；该页许可未单独核实。
- <https://internal-admin:8080/admin/delete-all> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
