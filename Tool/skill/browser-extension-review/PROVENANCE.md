# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/browser-extension-review`。旧领域：`browser-extension-reverse`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/browser-extension-reverse/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/browser-extension-reverse/SKILL.md) | `4c986810ddf96088f72757167e29da26b379a8e646626b203d2503b49645fb80` |
| [`Tool/skill/browser-extension-reverse/references/extension-analysis.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/browser-extension-reverse/references/extension-analysis.md) | `de083cc52478d265cbc19462a67c17ae7932d561dce345158bc97eddc3c2b8b5` |
| [`Tool/skill/browser-extension-reverse/references/seep-extension-csp-context-review.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/browser-extension-reverse/references/seep-extension-csp-context-review.md) | `30bf7077fadb7ccae8a6747d2d0e19f1635f3fda45d703c128d55b1d7b4589b5` |
| [`Tool/skill/browser-extension-reverse/references/seep-extension-message-trust-audit.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/browser-extension-reverse/references/seep-extension-message-trust-audit.md) | `17e383d09930ea99c56e61f138db0a6a70ec5a58a4da43410e4b756d2636f2e3` |
| [`Tool/skill/browser-extension-reverse/references/seep-extension-package-and-permissions.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/browser-extension-reverse/references/seep-extension-package-and-permissions.md) | `989457674382f2f7ab8d644b55ed7a440604a173662cee845d518c0141213038` |
| [`Tool/skill/browser-extension-reverse/references/seep-mv3-worker-state-review.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/browser-extension-reverse/references/seep-mv3-worker-state-review.md) | `1177dc49d975cec769ea5863d19e90f1ffc8b0e6469845c9c333d4fc3651b1dd` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/browser-extension-reverse/SKILL.md` | `21c57921a88ec3c151c14304e081fbae0005c1bc692ef7f497ae37dcd119fb3b` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/browser-extension-reverse/SKILL.md` | `9dfb5ea82d06b1745860da6f68bfdc9dab5f36dbd8347960f8ebf8b8218a4646` |
| [references/extension-analysis.md](references/extension-analysis.md) | adapted | `Tool/skill/browser-extension-reverse/references/extension-analysis.md` | `f9d4e27fd76f52545f268c8eb9db08f43eb1fbd1c1d080f8545b62c7613782c1` |
| [references/seep-extension-csp-context-review.md](references/seep-extension-csp-context-review.md) | verbatim | `Tool/skill/browser-extension-reverse/references/seep-extension-csp-context-review.md` | `30bf7077fadb7ccae8a6747d2d0e19f1635f3fda45d703c128d55b1d7b4589b5` |
| [references/seep-extension-message-trust-audit.md](references/seep-extension-message-trust-audit.md) | verbatim | `Tool/skill/browser-extension-reverse/references/seep-extension-message-trust-audit.md` | `17e383d09930ea99c56e61f138db0a6a70ec5a58a4da43410e4b756d2636f2e3` |
| [references/seep-extension-package-and-permissions.md](references/seep-extension-package-and-permissions.md) | verbatim | `Tool/skill/browser-extension-reverse/references/seep-extension-package-and-permissions.md` | `989457674382f2f7ab8d644b55ed7a440604a173662cee845d518c0141213038` |
| [references/seep-mv3-worker-state-review.md](references/seep-mv3-worker-state-review.md) | verbatim | `Tool/skill/browser-extension-reverse/references/seep-mv3-worker-state-review.md` | `1177dc49d975cec769ea5863d19e90f1ffc8b0e6469845c9c333d4fc3651b1dd` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://developer.chrome.com/docs/extensions/develop/concepts/content-scripts
- https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions
- https://developer.chrome.com/docs/extensions/develop/concepts/messaging
- https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle
- https://developer.chrome.com/docs/extensions/develop/security-privacy/stay-secure
- https://developer.chrome.com/docs/extensions/reference/manifest/content-security-policy
- https://github.com/mdn/webextensions-examples/blob/main/README.md
- https://github.com/mdn/webextensions-examples/blob/main/borderify/README.md
- https://github.com/mdn/webextensions-examples/blob/main/borderify/borderify.js
- https://github.com/mdn/webextensions-examples/blob/main/borderify/manifest.json

## 运行检查

本次本地结构检查通过：frontmatter name 保持 browser-extension-review，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 8 文件（含 6 份 references，其中 1 份索引）。

未安装/加载扩展或启动目标 worker；CRX/XPI 实包与浏览器生命周期/消息测试未执行，按任务实际工具/权限条件 DEGRADED。
