# case-evidence-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/case-review/`。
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
| `Tool/skill/case-review/SKILL.md` | `d8ff11d5837c6f741c411afa137d906eacc118ee29a032d5df35d9189415a6e2` |
| `Tool/skill/case-review/references/_index.md` | `e456c27a4f800d97aa7601a13adc49ca830ca9d7eff10437d34666a98cc466b6` |
| `Tool/skill/case-review/references/ops-evidence-finding-path.md` | `2e2d853c0c2acf4dc5d18c03804753233e922c955c69a71463fd67ba34d1d9e6` |
| `Tool/skill/case-review/references/ops-scope-contract.md` | `0e7f09622e823f28afbc903955fa54d43e24f96876fadcaaffff1eab726786e5` |
| `Tool/skill/case-review/references/ops-timeline-workitem.md` | `92182efc0a94c184befdf7a48a0778f7a626174254d32e0d1461bc852c0cef0b` |
| `Tool/skill/case-review/scripts/review_case.py` | `fa9cb007710eaa3f060d3b2a0cafcc258d6a88eb2d26cc618d589d4ad8b48fdd` |
| `Tool/skill/case-review/tests/test_review_case.py` | `7e1fb99a27f02dea8cb16852d0d3538eb2b9a935ae0f1cd9948dd797e8f64446` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `a330002b27f5091b5472b8987d9495ca184608996a4e568c3c6f0f9251e9eb6c` |
| [references/case-format.md](references/case-format.md) | new | `本次新增` | `fcdf08b417660a3f7d58de8b6f72ef4243a914b67cd75b9756d262dc41492c02` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/case-review/SKILL.md` | `0ddf4aee7b9601ee3e4f4312064e88f39b322e4bb91b3f9fdcc2a89dce78df81` |
| [references/ops-evidence-finding-path.md](references/ops-evidence-finding-path.md) | adapted | `Tool/skill/case-review/references/ops-evidence-finding-path.md` | `98583beec320c0ccc7f5f198fceb6f8cc748d9e3909d8eadee91e43dcfc2d00a` |
| [references/ops-scope-contract.md](references/ops-scope-contract.md) | adapted | `Tool/skill/case-review/references/ops-scope-contract.md` | `08a6219e001d65bd88826167be14a93505a7b0a8438e997d182995f7100c381e` |
| [references/ops-timeline-workitem.md](references/ops-timeline-workitem.md) | adapted | `Tool/skill/case-review/references/ops-timeline-workitem.md` | `d012895c00e2ab571ea3ef396b82cb7c771ec7dffc40381d739e95da239425dc` |
| [scripts/review_case.py](scripts/review_case.py) | adapted | `Tool/skill/case-review/scripts/review_case.py` | `8d6bc5688e43ac7af27051b356b0d2d05a6bb6ce86ebd4fd6fd102b050ac6686` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/case-review/SKILL.md` | `d8f59e5b17d5c4bad4b28b871e78eb62f2e8cedd4aaa3c701bd6c2f7c30a0bc4` |
| [tests/test_review_case.py](tests/test_review_case.py) | adapted | `Tool/skill/case-review/tests/test_review_case.py` | `385f18b7b885f430acfdceab2551bd1b8efb44af722e3d1e425bb14775c22a0c` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://csrc.nist.gov/pubs/sp/800/86/final> — 定位待在线复核；该页许可未单独核实。
- <https://www.swgde.org/documents/published-complete-listing/17-f-002-2-1/> — 定位待在线复核；该页许可未单独核实。
- <https://www.swgde.org/documents/published-complete-listing/19-f-003-best-practices-for-archiving-digital-and-multimedia-evidence/> — 定位待在线复核；该页许可未单独核实。

## 最小修复与离线回归

本次修复在迁移后本地实现上完成，旧源提交、旧源摘要与既有许可归属保持原记录；不声称这些修复来自旧源或已获新的第三方许可证明。

- 有 artifact_path 且启用 --verify-hashes 时拒绝 content_hash: n/a；无文件人工观察的 n/a 必须在 notes 解释原因，不补造 hash。
- WI/F/P ID 重复时拒绝并给出首次及重复位置；保留首次工作项，重复报告不计作新发现/路径。
- 不自动转换领域结论与生命周期 status；已有 notes 保存原 domain_status 和限制。inconclusive/not_tested 产生未解决警告，严格模式失败；confirmed 不自动成为 validated。
- 既有 CLI 参数和有效字段格式保留。测试只使用临时合成案件，不联网、不运行目标或证据中的命令。

实际运行：`python -B -m unittest discover -s tests -v`，24 项通过、0 失败、0 跳过；其中既有 13 项、新增 11 项。新增回归包含文件摘要跳过、人工观察原因、WI/F/P 同文件与跨文件重复定位、唯一 ID 正例、状态不升级及限制保留、JSON CLI 返回码。方法内 subTest 不重复计为独立测试数。

深度判定：已实测结构完整性、所记录制品摘要和状态交接约束；仍不验证证据真实性、技术结论、独立性或项目覆盖分母。项目必须提供真实证据与复现、未解决限制所需日志/环境及人工技术复核。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
