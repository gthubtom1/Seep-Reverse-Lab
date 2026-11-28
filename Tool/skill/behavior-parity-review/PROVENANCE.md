# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/behavior-parity-review`。旧领域：`reconstruction+craft-rebuild`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/craft-rebuild/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/craft-rebuild/SKILL.md) | `9f5e75923ddd1dc6505692c2fbf470af81993f2f9c7ce81b7be58b98e76ad5cc` |
| [`Tool/skill/craft-rebuild/references/workflow.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/craft-rebuild/references/workflow.md) | `2066fe6b6131ea2a9cbc3e247307f8bfd4f319e95d2837650012ad56a6cab84e` |
| [`Tool/skill/reconstruction/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/SKILL.md) | `8ff95d8d4441c9127cd284ebc62f81ad9d757d6b3041a83e428c3def8b5d6831` |
| [`Tool/skill/reconstruction/examples/synthetic-project/README.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/README.md) | `ab13979533aeeaff5356fa6e65865c3cf4d48166e0965fdf626c79f69a5efa39` |
| [`Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/E-001.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/E-001.md) | `bba87d682e91975ff89d5d3a64b31cd1f7ded7cf5fb13c2de95e0373417bc0c8` |
| [`Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/observation.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/observation.md) | `0c24a7f8fd0a0d81ac48bc94947e87ceeedba1ea7b42ed9d1b827ac941f7ca97` |
| [`Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/synthetic-bundle.json`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/synthetic-bundle.json) | `1ac05397a2b39bc66c3b537249288972cb0461e49747f0e0bb78ed6e4f9f7116` |
| [`Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/synthetic-obligations.json`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/synthetic-obligations.json) | `1d14f1713cbf2b3a7c9b5e2cf2bd6421dbd6254f7942321aba1475dff7476223` |
| [`Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/notes/evidence-handoff.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/notes/evidence-handoff.md) | `460cf02c49239c51b4a7bd81061ad9def4d5a09acb044fd8f56e712d254664ff` |
| [`Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/notes/handoff-manifest.json`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/notes/handoff-manifest.json) | `1dfb488e0be84d8ceec048e2feb018238e826f43486157c26bd690970cb2aecb` |
| [`Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/report/evidence-handoff.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/report/evidence-handoff.md) | `fdaa64f828adf1ea526f11fed71b3b281f95b66858f3149179f4cbd017cba8ee` |
| [`Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/scope.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/scope.md) | `85285480417a705e4c3c11a3fc2b5eea7b11c86b8d07c78563a2591bb16ce75c` |
| [`Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/timeline.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/timeline.md) | `091ad6b1355cbe21e3ff1961ae1268ee8ff67787ececfa13d9bb25f58e95ae61` |
| [`Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/workitems.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/workitems.md) | `2316bdb4d61b6ac9dd03bda2255e39f9eb8b3bdcd6996b153335b8df47a63c0b` |
| [`Tool/skill/reconstruction/examples/synthetic-project/specs/001-literal-v1/plan.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/specs/001-literal-v1/plan.md) | `716cbfef78912e8b4619632ee31e1a2dadb7b2e7c825583b934d8d9cd0628180` |
| [`Tool/skill/reconstruction/examples/synthetic-project/specs/001-literal-v1/spec.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/specs/001-literal-v1/spec.md) | `4e0e3f2b78279e5399a834e21da3a1bd87abbf5ee9b2c77be9726331b64a33a2` |
| [`Tool/skill/reconstruction/examples/synthetic-project/specs/001-literal-v1/tasks.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/examples/synthetic-project/specs/001-literal-v1/tasks.md) | `a82cc54345885cf01c79ce8b520021f68eccee087f2e0d82bcc0dfa857633b4e` |
| [`Tool/skill/reconstruction/references/differential-validation.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/references/differential-validation.md) | `63bfc90b1ff3cdea4c901d30b07ecae5e2830850329c48c1053fbff4320ed9cc` |
| [`Tool/skill/reconstruction/references/evidence-to-spec.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/references/evidence-to-spec.md) | `1c82528e440707b6751d79ec034d7524463d49835e9ffb157e4a45f4772bfb23` |
| [`Tool/skill/reconstruction/references/handoff-manifest.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/references/handoff-manifest.md) | `1d64d223c7e855b47ee3970b42b63b2ad1b256e30852b6ca185412ca59f95d33` |
| [`Tool/skill/reconstruction/references/upstream-follow-update.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/references/upstream-follow-update.md) | `90c9a1ee0ee93a899ae3c8abe01f0f565535b13f434f647858ff9177aa1f17d5` |
| [`Tool/skill/reconstruction/scripts/check_handoff.py`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/scripts/check_handoff.py) | `69cc08c3e814ac0f35a4da046ace10ccd22aad48a161c31b49b04dff51d941c8` |
| [`Tool/skill/reconstruction/references/spec-kit-workflow.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/reconstruction/references/spec-kit-workflow.md) | `ac1b7432fbe50246fd0015518741897e40a3b679aa9439d3967c1ae0ffb2a632` |
| [`Tool/skill/field-journal/2026-08-01_nextjs-cdk-contract-faithful-local-reconstruction.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/field-journal/2026-08-01_nextjs-cdk-contract-faithful-local-reconstruction.md) | `4c6b159ca4a7896e98d63a07d85e5a79f7cf7dac0ce318a2fcd121487174d8d1` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/reconstruction/SKILL.md`<br>`Tool/skill/craft-rebuild/SKILL.md` | `6aaab7407fb8889a48b9df0efc5e2707f5d9d3def2ec1d28e035955e47c91b3d` |
| [examples/synthetic-project/README.md](examples/synthetic-project/README.md) | adapted | `Tool/skill/reconstruction/examples/synthetic-project/README.md` | `cfe9b6398c3d6d7353c548a6594a9e0e2c4c78ca1624bd689cfb86cc48cb0487` |
| [examples/synthetic-project/case-fixture/demo/evidence/E-001.md](examples/synthetic-project/case-fixture/demo/evidence/E-001.md) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/E-001.md` | `bba87d682e91975ff89d5d3a64b31cd1f7ded7cf5fb13c2de95e0373417bc0c8` |
| [examples/synthetic-project/case-fixture/demo/evidence/observation.md](examples/synthetic-project/case-fixture/demo/evidence/observation.md) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/observation.md` | `0c24a7f8fd0a0d81ac48bc94947e87ceeedba1ea7b42ed9d1b827ac941f7ca97` |
| [examples/synthetic-project/case-fixture/demo/evidence/synthetic-bundle.json](examples/synthetic-project/case-fixture/demo/evidence/synthetic-bundle.json) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/synthetic-bundle.json` | `1ac05397a2b39bc66c3b537249288972cb0461e49747f0e0bb78ed6e4f9f7116` |
| [examples/synthetic-project/case-fixture/demo/evidence/synthetic-obligations.json](examples/synthetic-project/case-fixture/demo/evidence/synthetic-obligations.json) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/evidence/synthetic-obligations.json` | `1d14f1713cbf2b3a7c9b5e2cf2bd6421dbd6254f7942321aba1475dff7476223` |
| [examples/synthetic-project/case-fixture/demo/notes/evidence-handoff.md](examples/synthetic-project/case-fixture/demo/notes/evidence-handoff.md) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/notes/evidence-handoff.md` | `460cf02c49239c51b4a7bd81061ad9def4d5a09acb044fd8f56e712d254664ff` |
| [examples/synthetic-project/case-fixture/demo/notes/handoff-manifest.json](examples/synthetic-project/case-fixture/demo/notes/handoff-manifest.json) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/notes/handoff-manifest.json` | `1dfb488e0be84d8ceec048e2feb018238e826f43486157c26bd690970cb2aecb` |
| [examples/synthetic-project/case-fixture/demo/report/evidence-handoff.md](examples/synthetic-project/case-fixture/demo/report/evidence-handoff.md) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/report/evidence-handoff.md` | `fdaa64f828adf1ea526f11fed71b3b281f95b66858f3149179f4cbd017cba8ee` |
| [examples/synthetic-project/case-fixture/demo/scope.md](examples/synthetic-project/case-fixture/demo/scope.md) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/scope.md` | `85285480417a705e4c3c11a3fc2b5eea7b11c86b8d07c78563a2591bb16ce75c` |
| [examples/synthetic-project/case-fixture/demo/timeline.md](examples/synthetic-project/case-fixture/demo/timeline.md) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/timeline.md` | `091ad6b1355cbe21e3ff1961ae1268ee8ff67787ececfa13d9bb25f58e95ae61` |
| [examples/synthetic-project/case-fixture/demo/workitems.md](examples/synthetic-project/case-fixture/demo/workitems.md) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/case-fixture/demo/workitems.md` | `2316bdb4d61b6ac9dd03bda2255e39f9eb8b3bdcd6996b153335b8df47a63c0b` |
| [examples/synthetic-project/specs/001-literal-v1/plan.md](examples/synthetic-project/specs/001-literal-v1/plan.md) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/specs/001-literal-v1/plan.md` | `716cbfef78912e8b4619632ee31e1a2dadb7b2e7c825583b934d8d9cd0628180` |
| [examples/synthetic-project/specs/001-literal-v1/spec.md](examples/synthetic-project/specs/001-literal-v1/spec.md) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/specs/001-literal-v1/spec.md` | `4e0e3f2b78279e5399a834e21da3a1bd87abbf5ee9b2c77be9726331b64a33a2` |
| [examples/synthetic-project/specs/001-literal-v1/tasks.md](examples/synthetic-project/specs/001-literal-v1/tasks.md) | verbatim | `Tool/skill/reconstruction/examples/synthetic-project/specs/001-literal-v1/tasks.md` | `a82cc54345885cf01c79ce8b520021f68eccee087f2e0d82bcc0dfa857633b4e` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/reconstruction/SKILL.md`<br>`Tool/skill/craft-rebuild/SKILL.md` | `fdfac2e9a3c42dc095922b6406c7a9bb07fe9ad1277220f5f93795301bb18a6b` |
| [references/craft-workflow.md](references/craft-workflow.md) | adapted | `Tool/skill/craft-rebuild/SKILL.md`<br>`Tool/skill/craft-rebuild/references/workflow.md` | `d2045f9f9869602aa5a987bdb1535a3e259d8563542149197277dfeab2e1d0e8` |
| [references/differential-validation.md](references/differential-validation.md) | adapted | `Tool/skill/reconstruction/references/differential-validation.md`<br>`Tool/skill/field-journal/2026-08-01_nextjs-cdk-contract-faithful-local-reconstruction.md`（只读方法引用） | `3240fc86836de2fdd2f9606566a65f4d0309efafbf0c5ca3c7bfce25950ec041` |
| [references/evidence-to-spec.md](references/evidence-to-spec.md) | adapted | `Tool/skill/reconstruction/references/evidence-to-spec.md`<br>`Tool/skill/reconstruction/references/spec-kit-workflow.md`（提取通用验收责任） | `15cbd8056b57eaef224e0981e979223919ca58920d99aed03664a73431f3a49c` |
| [references/handoff-manifest.md](references/handoff-manifest.md) | adapted | `Tool/skill/reconstruction/references/handoff-manifest.md` | `9e41561f61c500e94deb4a893e7d72d930ef424fc299764a1c2fcedef6b81942` |
| [references/upstream-follow-update.md](references/upstream-follow-update.md) | adapted | `Tool/skill/reconstruction/references/upstream-follow-update.md` | `52019361d4f2fc50c5dabcad43de9f3a45659120b3c42ff1a2d425d88a91642d` |
| [scripts/check_handoff.py](scripts/check_handoff.py) | verbatim | `Tool/skill/reconstruction/scripts/check_handoff.py` | `69cc08c3e814ac0f35a4da046ace10ccd22aad48a161c31b49b04dff51d941c8` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。[migration-manifest.json](migration-manifest.json) 记录包括本文件在内的最终字节摘要，自身排除以避免循环。

## 本轮最小补齐与关联产物

原有 reconstruction/Craft 双路线、独立源码/构建、留出/错误变体和 O/C/N 能力保留。本轮恢复差分返回入口、无 Spec Kit 时的 FR/规格/计划/任务覆盖审查、带来源缺项回任务及实现/规格两类失败回流。UI/系统/交付包按范围复用已有 browser-workflow-qa 与 softseep UI 参考，不复制工装、不扩大运行授权。

旧 Next.js 经验只链接到已存在的知识库副本（与上表旧源字节一致），修索引前缀使其可达；不恢复 journal 插件或全局写入流程。case-init 仅改注释/模板：改用当前 case-evidence-review 字段及人工记录、evidence-report-writing；保留参数、输出目录/文件、auth/readiness 计算和 G-Auth 含义。默认不要求共享 field_journal 交付，经验可手工存 notes/。未改路由、softseep 或其他域。

下表关联文件不计入技能目录文件数；补齐前摘要为本轮开始时的工作区字节，不冒充旧库来源。

| 关联文件 | 补齐前 SHA-256 | 补齐后 SHA-256 |
|---|---|---|
| [Tool/scripts/case-init.ps1](../../scripts/case-init.ps1) | `c386aeba66b9f569b6fd3747212ffbe8536946ffc7e64f9ca677e3dd487c2d6c` | `f95f5e0ce6753d34e32f75b7d0688f39dffdeb551c32c521bdc9a88f7c70904b` |
| [Tool/mcp/Tool/reverselab/kb/field_journal__index.md](../../mcp/Tool/reverselab/kb/field_journal__index.md) | `2d92e47620b0bebc51875ac29061569a17bd97c24abf75801619e3c5e5b4d8da` | `d7d7d923ea3bafc350d2ebd88f81a7c85d66d9f2a063bb10d89aadfccc5b0b96` |
| [setup/test_case_init_links.py](../../../setup/test_case_init_links.py) | new | `bb709e9dcf9a748c9cf88c63ed7f8ca0c9b3a08049838efbc04915a24118f33d` |

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://github.com/morluto/rea/blob/a1660bc016cfe9f0b5fa15ee4192876ee9e82da4/README.md
- https://github.com/morluto/rea/blob/a1660bc016cfe9f0b5fa15ee4192876ee9e82da4/docs/cli.md
- https://github.com/morluto/rea/blob/a1660bc016cfe9f0b5fa15ee4192876ee9e82da4/docs/mcp-contracts.md
- https://github.com/morluto/rea/blob/a1660bc016cfe9f0b5fa15ee4192876ee9e82da4/docs/process-capture.md
- https://github.com/morluto/rea/blob/a1660bc016cfe9f0b5fa15ee4192876ee9e82da4/docs/reconstruction-coverage.md
- https://github.com/morluto/rea/blob/a1660bc016cfe9f0b5fa15ee4192876ee9e82da4/docs/reconstruction-obligation-ledgers.md

## 运行检查

技能目录共 24 文件（含 manifest），6 份 references（1 索引）、1 个旧脚本及 14 个合成夹具文件；check_handoff.py 与固定旧提交字节一致。旧源及交付摘要以本表和 manifest 可复核。

本轮 `python -X utf8 -B -m unittest discover -s setup -p test_case_init_links.py -v`：6/6 通过，无跳过。在 Windows PowerShell 5.1.19041.6456 与 pwsh 7.7.0 生成临时案件，核旧输出布局及 pending/拒绝授权/离线 URL/本地样本/网络标签与 readiness；未完成案件严格检查仍 FAIL。按现有字段手工填入合成记录后 hash/追溯检查 PASS，篡改字节和悬空引用均被拒绝。新建案件未覆盖既有哨兵文件；PS1 BOM/CRLF 保留。索引 47 个链接（38 个不同目标）及两个技能本地链接可达。

当前 case-evidence-review 回归 24/24 通过；未修改其代码。原始合成 handoff CLI 仍 PASS，semantic_verification=not_performed，不把机械检查当作行为通过。初次迁入时的 observation 篡改、critical unknown 和路径越界负控记录保留，其脚本/夹具本轮未改。

未执行真实重建项目、目标程序、真实二进制差分、Craft/REA/Spec Kit、浏览器或 Win32 UI 工装、包安装/回滚及 O/C/N 端到端；这些工具仍非硬依赖，相关真实能力保留未验证。本轮未联网、未安装工具、未修改旧库。
