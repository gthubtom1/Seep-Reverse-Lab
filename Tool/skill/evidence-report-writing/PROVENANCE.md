# evidence-report-writing 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/docs-generator/`。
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
| `Tool/skill/docs-generator/SKILL.md` | `e768588d939946708af41dbaf18adf9148a9a701ed3cf794f90b9b039c8ee25c` |
| `Tool/skill/docs-generator/references/_index.md` | `ea65ee31f7a5f0e287aca197febf389ffa2f84c51614830a2d2e8653a7dba8f4` |
| `Tool/skill/docs-generator/references/security-report-templates.md` | `b4093349a1e44a52026928f896f01afdd70826dcbc388acba938339628e65a11` |
| `Tool/skill/docs-generator/references/templates.md` | `03cedfb2b2f63bc33e0b6547fa168c8ea99e19dce30404127c2e74e686d74a7f` |
| `Tool/skill/docs-generator/references/vendor-report-rules.md` | `7a9f3c6de3e53d8c403d6728285402d1d7dd7b0239f91a915298bbf2bd6856a7` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `ce9aa41d2db6ba4e809c7c4a1618fc72f775cade4af507852d475d48609c3bc3` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/docs-generator/SKILL.md` | `6ad29bcd881e8de59aae46a6f30fde88d77b33ecbcb7b6f17038bcfdae3c4d6b` |
| [references/security-report-templates.md](references/security-report-templates.md) | adapted | `Tool/skill/docs-generator/references/security-report-templates.md` | `12940d35294ed93c7a6acb9d90942372ff7cadbfa51aacb34de29b00278bd188` |
| [references/templates.md](references/templates.md) | adapted | `Tool/skill/docs-generator/references/templates.md` | `bdc8794aa4f6323dc2ae5e576b15d3beb7f226766113ea5718d097a1e85b0da4` |
| [references/vendor-report-rules.md](references/vendor-report-rules.md) | adapted | `Tool/skill/docs-generator/references/vendor-report-rules.md` | `41cb7279eb2f0a0dfede8690df239a710802e7ecb01126a86b4fd200f7d83460` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/docs-generator/SKILL.md` | `7bfc5ea9431b5d13c0fe77c031d08451ac314fe9a4f38d0b0c3d5fea564d0118` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://securelist.com/updated-mata-attacks-industrial-companies-in-eastern-europe/110829> — 定位待在线复核；该页许可未单独核实。
- <https://www.huorong.cn/> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
