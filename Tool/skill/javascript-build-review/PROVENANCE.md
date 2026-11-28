# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/javascript-build-review`。旧领域：`js-reverse`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/js-reverse/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/js-reverse/SKILL.md) | `5211dd4d2bf42eeacc518eb26aac76805cf79cf721fc6c79cf39cd879653ff0d` |
| [`Tool/skill/js-reverse/references/ast-deobfuscation.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/js-reverse/references/ast-deobfuscation.md) | `f17674b425049e38b11d50123793d0658602e9614cca7882fa6ca193f8090081` |
| [`Tool/skill/js-reverse/references/distilled-environment-signature-bytes.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/js-reverse/references/distilled-environment-signature-bytes.md) | `e4ce4e63c0e0d6ec552b7c9c8fbcf3a2e4fc628bac0569629dbc6d486411ef0c` |
| [`Tool/skill/js-reverse/references/env-patching.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/js-reverse/references/env-patching.md) | `86d099755acaf104c9d83966cc11746b6e8378db66c75e546b5f106e6117afb5` |
| [`Tool/skill/js-reverse/references/high-difficulty-js-wasm-playbook.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/js-reverse/references/high-difficulty-js-wasm-playbook.md) | `8e702ba4a27cb2611a26ee510d6dc37e57dc9012f4c5d334ec20f208d306fa90` |
| [`Tool/skill/js-reverse/references/local-rebuild.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/js-reverse/references/local-rebuild.md) | `64819623a0dad7104220cd7c71dd171cb6cc38a59d59b15974fc7df3c3bbc26f` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/js-reverse/SKILL.md` | `6a5d62f4f5925ae0a2217b1fd7a810855bace3a6e43db2b8e370d759f60c1e27` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/js-reverse/SKILL.md` | `899cf70ab812aedfbdcf8a55d33266c1445e9590710dad5543cae98731c19df2` |
| [references/ast-deobfuscation.md](references/ast-deobfuscation.md) | adapted | `Tool/skill/js-reverse/references/ast-deobfuscation.md` | `17e7b9d670475cc1f56bbc84d0f7d4ba04cd9f8a8811ceccc9777d1097ace232` |
| [references/distilled-environment-signature-bytes.md](references/distilled-environment-signature-bytes.md) | verbatim | `Tool/skill/js-reverse/references/distilled-environment-signature-bytes.md` | `e4ce4e63c0e0d6ec552b7c9c8fbcf3a2e4fc628bac0569629dbc6d486411ef0c` |
| [references/env-patching.md](references/env-patching.md) | adapted | `Tool/skill/js-reverse/references/env-patching.md` | `b68f4a295e88dd8d36658a6e530fa110854ba3fea6ee15d9b28757a2818963c9` |
| [references/high-difficulty-js-wasm-playbook.md](references/high-difficulty-js-wasm-playbook.md) | verbatim | `Tool/skill/js-reverse/references/high-difficulty-js-wasm-playbook.md` | `8e702ba4a27cb2611a26ee510d6dc37e57dc9012f4c5d334ec20f208d306fa90` |
| [references/local-rebuild.md](references/local-rebuild.md) | verbatim | `Tool/skill/js-reverse/references/local-rebuild.md` | `64819623a0dad7104220cd7c71dd171cb6cc38a59d59b15974fc7df3c3bbc26f` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://tc39.es/ecma262/multipage/ordinary-and-exotic-objects-behaviours.html#sec-proxy-object-internal-methods-and-internal-slots-get-p-receiver
- https://url.spec.whatwg.org/#interface-urlsearchparams
- https://www.rfc-editor.org/rfc/rfc8785.html#section-3.2

## 运行检查

本次本地结构检查通过：frontmatter name 保持 javascript-build-review，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 8 文件（含 6 份 references，其中 1 份索引）。

未执行目标 JS/WASM、浏览器会话或在线请求；本地重建/AST 语义回归须在具体任务核环境后执行，未测试的路径保留 DEGRADED。
