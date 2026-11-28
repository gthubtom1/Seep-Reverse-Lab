# evidence-diagramming 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/diagram-generator/`。
- 目标目录名与 SKILL frontmatter `name` 保留。SKILL 为领域工作流改写，索引按需路由；保留适用实质资料，修复缺失路径并编写执行衔接，未把旧工具表当安装状态。
- `imported` 为字节相同，`adapted` 为节选/内容或路径修订，`integration` 为根据旧入口补写衔接，`new` 为本次新增。来源哈希以固定提交原始 blob 字节计算，目标哈希以落盘字节计算，不混用。
- 没有复制完整旧系统、全量 payload、自动安装器或其他领域目录。工具与业务的真实集成在本次均未实跑；本地检查与外部待核分开记录。

## 许可与归属

旧提交根 `LICENSE` 已在本地读取，文本为 GNU GPL Version 3，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`，与目标 [根 LICENSE](../../../LICENSE) 摘要一致。源项目自有材料沿用该文本；未据此覆盖各文件原有第三方许可声明。许可证原文入口：https://www.gnu.org/licenses/gpl-3.0.html 。

第三方头中出现的许可仅作为已有声明保留；本次未联网核查上游 LICENSE、作者权利链或固定上游 URL 当前有效性。没有单文件许可证/明确声明的第三方资料记为**待核**；链接是可复核定位，不声称已在线验证许可兼容。新增衔接与辅助代码遵循本仓库根 LICENSE，保留旧材料的署名与适用例外。

### 旧文件署名声明（本地可核）

> Attribution: distilled from mermaid-js/mermaid (MIT), develop for NEW-SEP reference use.

对应上游：https://github.com/mermaid-js/mermaid 。旧来源使用 develop 未固定上游提交，MIT 声明来自旧头；保留基础语法节选，原全文及其未迁入内链不复制。

## 旧源原始文件 SHA-256

包含实际阅读/借鉴的旧入口、参考索引、资料与脚本；未迁入的 consulted 脚本不代表已作为依赖引入。

| 固定提交内路径 | 原始 SHA-256 |
|---|---|
| `Tool/skill/diagram-generator/SKILL.md` | `eb8f98302c484da47714c5f3923c31e7d4a306647275c0234a2b67c103580cf8` |
| `Tool/skill/diagram-generator/references/_index.md` | `7e8a09002e46a09ea73fd2dc167990cc7df0c437668e99f7d1c29a6654518e49` |
| `Tool/skill/diagram-generator/references/diagram-patterns.md` | `36b86ecd9fd3f95b5ec46465be6d99939902945cd8075b1cb1512897b75f9bb4` |
| `Tool/skill/diagram-generator/references/mermaid-flowchart.md` | `4eebfc8fad4182064a3327b62459cb13b746f795f32ecfa2915284b509093614` |
| `Tool/skill/diagram-generator/references/mermaid-sequence.md` | `e6c6ea91b541c625eb5e37205e1ec38615037987d9c601fc7add53045305d9c4` |
| `Tool/skill/diagram-generator/scripts/create_sample_diagrams.py` | `22f2165f76e7da82e696ac645c563b06e84a8221b53507eadb1deef98faff37e` |
| `Tool/skill/diagram-generator/scripts/render_diagram.py` | `f3a2eee8b9f0f811ba0ee1026449ea563333fdd006554271cb9c83338c15c730` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `10c0626bf619b93aa33a1443b8cb0d28674015b1bdc0149b3f2e917dcbc9d83e` |
| [references/diagram-patterns.md](references/diagram-patterns.md) | adapted | `Tool/skill/diagram-generator/references/diagram-patterns.md` | `0f8683b21f9f7b1e8af3de7586376ce075c30317a5abe9b1b0f11254c6a2d8b0` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/diagram-generator/SKILL.md` | `4d840c6ed4b063e15354de74a1a764b60b235c660cb49a8432ad820f6bb2add6` |
| [references/mermaid-flowchart.md](references/mermaid-flowchart.md) | adapted | `Tool/skill/diagram-generator/references/mermaid-flowchart.md` | `87c43d1cca7b700014387ba43740be1822de22521408e1d8252f597c5ce2a8a8` |
| [references/mermaid-sequence.md](references/mermaid-sequence.md) | adapted | `Tool/skill/diagram-generator/references/mermaid-sequence.md` | `7b8d53133f799c30679508d57585b6b2e64a0b6610d979a484909a8b21757a0f` |
| [scripts/create_sample_diagrams.py](scripts/create_sample_diagrams.py) | imported | `Tool/skill/diagram-generator/scripts/create_sample_diagrams.py` | `22f2165f76e7da82e696ac645c563b06e84a8221b53507eadb1deef98faff37e` |
| [scripts/render_diagram.py](scripts/render_diagram.py) | adapted | `Tool/skill/diagram-generator/scripts/render_diagram.py` | `d70b0124b09eedd2e9fe8187efaba33fe57c370b05cbe7e5c8cd46352d0ac205` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/diagram-generator/SKILL.md` | `2eb43d0c51c9ccd72365dfdea7e1dedce537877ad030876120dac20bd3786e3d` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <http://www.w3.org/2000/svg> — 定位待在线复核；该页许可未单独核实。
- <https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css> — 定位待在线复核；该页许可未单独核实。
- <https://d3js.org/d3-shape/curve> — 定位待在线复核；该页许可未单独核实。
- <https://dashboard.contoso.com/alice> — 定位待在线复核；该页许可未单独核实。
- <https://dashboard.contoso.com/john> — 定位待在线复核；该页许可未单独核实。
- <https://fontawesome.com/start> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/d3/d3-shape/> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/mermaid-js/mermaid> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/mermaid-js/mermaid/issues/1444#issuecomment-639528897> — 定位待在线复核；该页许可未单独核实。
- <https://graphviz.org/download/> — 定位待在线复核；该页许可未单独核实。
- <https://jsfiddle.net/yk4h7qou/2/> — 定位待在线复核；该页许可未单独核实。
- <https://mermaid.js.org/favicon.svg> — 定位待在线复核；该页许可未单独核实。
- <https://mermaid.js.org/syntax/flowchart.html> — 定位待在线复核；该页许可未单独核实。
- <https://mermaid.js.org/syntax/sequenceDiagram.html> — 定位待在线复核；该页许可未单独核实。
- <https://plantuml.com/download> — 定位待在线复核；该页许可未单独核实。
- <https://wiki.contoso.com/alice> — 定位待在线复核；该页许可未单独核实。
- <https://wiki.contoso.com/john> — 定位待在线复核；该页许可未单独核实。
- <https://www.eclipse.org/elk/> — 定位待在线复核；该页许可未单独核实。
- <https://www.github.com> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
