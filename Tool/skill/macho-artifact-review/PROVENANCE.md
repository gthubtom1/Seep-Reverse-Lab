# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/macho-artifact-review`。旧领域：`macos-reverse`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/macos-reverse/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/macos-reverse/SKILL.md) | `5ecbea4bcd631efc51e9223fd488a707f0ae6f16a4a259e29e19ecec1193bc14` |
| [`Tool/skill/macos-reverse/references/macho-triage.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/macos-reverse/references/macho-triage.md) | `cdf5ae1803f16043618ada0e5f00d3edf0b58a3726b2be049eb485c77cf615d1` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/macos-reverse/SKILL.md` | `63cb16a2dfa66b08663845fcae0627e1a79578515f69d72304a1929245224983` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/macos-reverse/SKILL.md` | `07c014e4d8164914e38ab18b50a3093033125ca3df14fc33d3b732faca73baa7` |
| [references/loader-objc-swift.md](references/loader-objc-swift.md) | adapted | `Tool/skill/macos-reverse/SKILL.md` | `87937debc8de64a69eb368d970787a2e497f7f1eadd20f970e5f56dffdf9401b` |
| [references/macho-triage.md](references/macho-triage.md) | verbatim | `Tool/skill/macos-reverse/references/macho-triage.md` | `cdf5ae1803f16043618ada0e5f00d3edf0b58a3726b2be049eb485c77cf615d1` |
| [references/xpc-runtime.md](references/xpc-runtime.md) | adapted | `Tool/skill/macos-reverse/SKILL.md` | `9fc9b967a6949ecdef308d469263e4792ec88615264bf39117df26942e2c1972` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

## 运行检查

本次本地结构检查通过：frontmatter name 保持 macho-artifact-review，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 6 文件（含 4 份 references，其中 1 份索引）。

未在 macOS 执行 codesign/otool/LLDB 或目标；签名系统策略、TCC、XPC 动态与其他平台覆盖均未实测，缺环境保持 DEGRADED。
