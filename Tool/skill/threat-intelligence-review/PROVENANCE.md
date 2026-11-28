# threat-intelligence-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/threat-intelligence/`。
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
| `Tool/skill/threat-intelligence/SKILL.md` | `5a225fd101386050224f7e99bd3d0c0ac4d21e96a0f0c25bb92831569e2279b3` |
| `Tool/skill/threat-intelligence/references/_index.md` | `24ca33b82ffb8457cc1d4abddba691d815e02d0fe8b8c3c5f74298f46f50c2bb` |
| `Tool/skill/threat-intelligence/references/seep-cti-source-and-confidence.md` | `ad1bbd9fedff92e94c756edae3c78fb8c2a083cd55c28f6525990771185babe3` |
| `Tool/skill/threat-intelligence/references/seep-hunt-data-readiness.md` | `8a4cd6af4d96f9fb500e6051080de3078f65bfed45465e45356617cb8ab03900` |
| `Tool/skill/threat-intelligence/references/seep-sigma-attack-coverage-evidence.md` | `3054e851901230c24c8bd04704f4230b4f27873553a1be5b26dcd93b6c8ad390` |
| `Tool/skill/threat-intelligence/references/seep-stix-taxii-intake-review.md` | `f760bf509ef8e2a9c2c0811483bd9f36a80d59dba826a666b0ef280a4ed4f691` |
| `Tool/skill/threat-intelligence/references/x-public-intelligence.md` | `ee26ab99963600c4ad8e5684bd28cc1adb2b4f9151bbb69040a34ca2f9d69708` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `45a4105f71d0f4c1f711c90377411956f6fe88135be3df639ade0e155750cf21` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/threat-intelligence/SKILL.md` | `c9149f58ddbfb72576b903cae705095e7e16e93a7c8942ddf82adeff50827771` |
| [references/seep-cti-source-and-confidence.md](references/seep-cti-source-and-confidence.md) | imported | `Tool/skill/threat-intelligence/references/seep-cti-source-and-confidence.md` | `ad1bbd9fedff92e94c756edae3c78fb8c2a083cd55c28f6525990771185babe3` |
| [references/seep-hunt-data-readiness.md](references/seep-hunt-data-readiness.md) | imported | `Tool/skill/threat-intelligence/references/seep-hunt-data-readiness.md` | `8a4cd6af4d96f9fb500e6051080de3078f65bfed45465e45356617cb8ab03900` |
| [references/seep-sigma-attack-coverage-evidence.md](references/seep-sigma-attack-coverage-evidence.md) | imported | `Tool/skill/threat-intelligence/references/seep-sigma-attack-coverage-evidence.md` | `3054e851901230c24c8bd04704f4230b4f27873553a1be5b26dcd93b6c8ad390` |
| [references/seep-stix-taxii-intake-review.md](references/seep-stix-taxii-intake-review.md) | imported | `Tool/skill/threat-intelligence/references/seep-stix-taxii-intake-review.md` | `f760bf509ef8e2a9c2c0811483bd9f36a80d59dba826a666b0ef280a4ed4f691` |
| [references/x-public-intelligence.md](references/x-public-intelligence.md) | adapted | `Tool/skill/threat-intelligence/references/x-public-intelligence.md` | `46d038abd5be7376596c59b3497ff7c5a20fa209ce97651599ca86990a7f9e31` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/threat-intelligence/SKILL.md` | `9162f45d8e341e8d34157b3ec77a0818ea110bdc73df646678fdfbb36ec6a234` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://docs.xquik.com> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OTRF/ThreatHunter-Playbook/blob/master/docs/intro.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OTRF/ThreatHunter-Playbook/blob/master/docs/pre-hunt/data_documentation.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OTRF/ThreatHunter-Playbook/blob/master/docs/pre-hunt/data_quality.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/SigmaHQ/sigma-specification/blob/main/specification/sigma-rules-specification.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/mitre-attack/attack-navigator/blob/main/USAGE.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/mitre-attack/attack-navigator/blob/main/layers/spec/v4.5/layerformat.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/oasis-open/cti-documentation/blob/main/examples/example_json/malware-indicator-for-file-hash.json> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/oasis-open/cti-documentation/blob/main/stix/gettingstarted.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/oasis-open/cti-documentation/blob/main/taxii/intro.md> — 定位待在线复核；该页许可未单独核实。
- <https://www.first.org/global/sigs/cti/curriculum/cti-reporting> — 定位待在线复核；该页许可未单独核实。
- <https://www.first.org/global/sigs/cti/curriculum/source-evaluation> — 定位待在线复核；该页许可未单独核实。
- <https://www.huntress.com/blog/what-is-threat-hunting> — 定位待在线复核；该页许可未单独核实。
- <https://x.com/.../status/> — 定位待在线复核；该页许可未单独核实。
- <https://xquik.com/api/v1> — 定位待在线复核；该页许可未单独核实。
- <https://xquik.com/mcp> — 定位待在线复核；该页许可未单独核实。
- <https://xquik.com/openapi.json> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
