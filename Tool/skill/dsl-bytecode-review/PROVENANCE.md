# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/dsl-bytecode-review`。旧领域：`safe-skills/reverse-engineering/dsl-vm-reverse`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/safe-skills/reverse-engineering/dsl-vm-reverse/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/safe-skills/reverse-engineering/dsl-vm-reverse/SKILL.md) | `d6dd56ea15d0cb9b5be5fea44e24c41cac820efeb705997007a33978661b717f` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/safe-skills/reverse-engineering/dsl-vm-reverse/SKILL.md` | `36b19b90e43663d3c812d4285253d0d96137eaea0c1f5df5688ff8da1f10d7a7` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/safe-skills/reverse-engineering/dsl-vm-reverse/SKILL.md` | `a8276ea67a6a9b22b3e877dcc88a7ba9de83f8c339331de0c09d68f32354f689` |
| [references/handler-semantics.md](references/handler-semantics.md) | adapted | `Tool/skill/safe-skills/reverse-engineering/dsl-vm-reverse/SKILL.md` | `4b2a9c9ec7638de63183a883b5e666760dea51712693e0bc73519fe9d052ff25` |
| [references/vm-identification.md](references/vm-identification.md) | adapted | `Tool/skill/safe-skills/reverse-engineering/dsl-vm-reverse/SKILL.md` | `71ab515184b8768f6b3cf5c098cec483b27bac89950127c8d3f6b726a7f4998c` |
| [scripts/case_candidates.py](scripts/case_candidates.py) | new local helper | `Tool/skill/safe-skills/reverse-engineering/dsl-vm-reverse/SKILL.md` | `c5428ad7a8328ad01d3e4fb32f943ff3e4a45221d3934bd471c638ee3129c714` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://target-page.com'

## 运行检查

本次本地结构/链接/交付 SHA 检查通过，name 保持 dsl-bytecode-review；6 文件，含 3 份 references（1 索引）、1 个脚本。Python 编译与实际 CLI 烟测通过。

合成 UTF-8 文本含中文前缀，case 0 / case 0x10 / 注释 case 9：返回候选 0、16、9，行号和物理 UTF-8 字节偏移准确；注释候选明确体现文本扫描的误报限制。非法 UTF-8 拒绝，共 2 个 CLI 场景。未执行目标 JS 或假称已恢复真实 VM handler。
