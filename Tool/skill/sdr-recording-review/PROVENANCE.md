# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/sdr-recording-review`。旧领域：`radio-sdr`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/radio-sdr/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/radio-sdr/SKILL.md) | `4910d1d8fa08700342885d4345ab2fdb00d902264212699c9296798ce5f6b051` |
| [`Tool/skill/radio-sdr/references/sdr-lab-rules.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/radio-sdr/references/sdr-lab-rules.md) | `74a8e9a7a4c8b62bae47963cd2d34ed6e0e150c327e0b9712ba17189eff10d6e` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/radio-sdr/SKILL.md` | `904c0cfdf56ace5d6121e0b74ddd08b146e75e4f301b700a2464b4057c8db38d` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/radio-sdr/SKILL.md` | `28310132365d434bda8884934ca766a671243b02cd872b2c04bc7aaceafd12dc` |
| [references/iq-demodulation.md](references/iq-demodulation.md) | adapted | `Tool/skill/radio-sdr/SKILL.md` | `1eff67aeb28870ba8be6563cea565f8a4a317ce906ce97fb472a4c4b7658372d` |
| [references/rf-frame-validation.md](references/rf-frame-validation.md) | adapted | `Tool/skill/radio-sdr/SKILL.md` | `b17e2e1b9f037d7d2489d041f5d9615f9bf1f193b14ca0d9087abbbe5c81cc5b` |
| [references/sdr-lab-rules.md](references/sdr-lab-rules.md) | verbatim | `Tool/skill/radio-sdr/references/sdr-lab-rules.md` | `74a8e9a7a4c8b62bae47963cd2d34ed6e0e150c327e0b9712ba17189eff10d6e` |
| [scripts/iq_stats.py](scripts/iq_stats.py) | new local helper | `Tool/skill/radio-sdr/SKILL.md` | `3094d58db2cc87a31d48fb33f388108f4bc522d4a9e43e78ba4c8178839b468c` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

## 运行检查

本次本地结构/链接/交付 SHA 检查通过，name 保持 sdr-recording-review；7 文件，含 4 份 references（1 索引）、1 个脚本。Python 编译与实际 CLI 烟测通过。

合成 cf32le 样本 (1,0)、(0,1)，sample-rate=2：样本数 2、时长 1 秒、均值 I/Q 各 0.5、平均功率 1。无效采样率、空文件、半个样本、NaN、Inf 均按预期退出 1，共 6 个 CLI 场景。未访问 SDR 硬件或发射信号；FFT、解调、实际 RF 帧恢复未测试。
