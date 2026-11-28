# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/mobile-app-review`。旧领域：`mobile-reverse`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/mobile-reverse/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/mobile-reverse/SKILL.md) | `f3ec80f5cd76e509d5cccf360090a660d433661c7a9c6374a7da881dbdd11d44` |
| [`Tool/skill/mobile-reverse/references/android-dex-container-bounds.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/mobile-reverse/references/android-dex-container-bounds.md) | `012e2617c1433a578e7b31b710c9ed43c941f8576b1436c5c9a0542960aef80d` |
| [`Tool/skill/mobile-reverse/references/distilled-ios-metadata-runtime.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/mobile-reverse/references/distilled-ios-metadata-runtime.md) | `d122d3dbb58f25a0ffa44d21bb44f6a54cb6a8c3fa11350d4c37d374859f2afc` |
| [`Tool/skill/mobile-reverse/references/frida-objection-deep.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/mobile-reverse/references/frida-objection-deep.md) | `73d3f22ead0cf6da134550fb7e4023abe177c1c86ecd075bf95515c1803f2d46` |
| [`Tool/skill/mobile-reverse/references/ios-reverse-guide.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/mobile-reverse/references/ios-reverse-guide.md) | `737b28e598257713677404613c55af5fd2def40caa3bd101d3328d14e6b1a62d` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/mobile-reverse/SKILL.md` | `d9b398d4965ff0f7c32359bcba8f5c1ba9069cd4b982adb8fdf846ec8e71fbcf` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/mobile-reverse/SKILL.md` | `35ac77e8a7b3fcfee73dbb727dd5c468d153b6b6f7a2e395a8594bdf19f920f2` |
| [references/android-dex-container-bounds.md](references/android-dex-container-bounds.md) | verbatim | `Tool/skill/mobile-reverse/references/android-dex-container-bounds.md` | `012e2617c1433a578e7b31b710c9ed43c941f8576b1436c5c9a0542960aef80d` |
| [references/distilled-ios-metadata-runtime.md](references/distilled-ios-metadata-runtime.md) | verbatim | `Tool/skill/mobile-reverse/references/distilled-ios-metadata-runtime.md` | `d122d3dbb58f25a0ffa44d21bb44f6a54cb6a8c3fa11350d4c37d374859f2afc` |
| [references/frida-objection-deep.md](references/frida-objection-deep.md) | adapted | `Tool/skill/mobile-reverse/references/frida-objection-deep.md` | `fd1f4acbb6d0916f77591dc9139268d6ee35b7c4a11592c613acdd064e033a84` |
| [references/ios-reverse-guide.md](references/ios-reverse-guide.md) | adapted | `Tool/skill/mobile-reverse/references/ios-reverse-guide.md` | `b1d0cc03521c21266bd259d66341891cf3d338ac5c71a53f7588a53ce78a7f76` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://frida.re/docs/ios/
- https://github.com/skylot/jadx/blob/master/README.md
- https://raw.githubusercontent.com/apple-oss-distributions/objc4/main/runtime/runtime.h
- https://raw.githubusercontent.com/apple-oss-distributions/xnu/main/EXTERNAL_HEADERS/mach-o/loader.h
- https://source.android.google.cn/docs/core/runtime/dex-format?hl=en

## 运行检查

本次本地结构检查通过：frontmatter name 保持 mobile-app-review，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 7 文件（含 5 份 references，其中 1 份索引）。

未运行移动应用或设备工具；Android/iOS 原始包分析、插桩与网络实测未执行，具体任务缺设备/工具时如实 DEGRADED。
