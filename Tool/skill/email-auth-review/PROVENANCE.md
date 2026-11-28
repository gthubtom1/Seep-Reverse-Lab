# email-auth-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/email-security/`。
- 目标目录名与 SKILL frontmatter `name` 保留。SKILL 为领域工作流改写，索引按需路由；保留适用实质资料，修复缺失路径并编写执行衔接，未把旧工具表当安装状态。
- `imported` 为字节相同，`adapted` 为节选/内容或路径修订，`integration` 为根据旧入口补写衔接，`new` 为本次新增。来源哈希以固定提交原始 blob 字节计算，目标哈希以落盘字节计算，不混用。
- 没有复制完整旧系统、全量 payload、自动安装器或其他领域目录。工具与业务的真实集成在本次均未实跑；本地检查与外部待核分开记录。

## 许可与归属

旧提交根 `LICENSE` 已在本地读取，文本为 GNU GPL Version 3，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`，与目标 [根 LICENSE](../../../LICENSE) 摘要一致。源项目自有材料沿用该文本；未据此覆盖各文件原有第三方许可声明。许可证原文入口：https://www.gnu.org/licenses/gpl-3.0.html 。

第三方头中出现的许可仅作为已有声明保留；本次未联网核查上游 LICENSE、作者权利链或固定上游 URL 当前有效性。没有单文件许可证/明确声明的第三方资料记为**待核**；链接是可复核定位，不声称已在线验证许可兼容。新增衔接与辅助代码遵循本仓库根 LICENSE，保留旧材料的署名与适用例外。

### 旧文件署名声明（本地可核）

> Attribution: distilled from carlospolop/hacktricks (CC-BY-SA 4.0), master for NEW-SEP reference use.

HackTricks 改编节选保留 carlospolop/hacktricks 署名、来源与修改说明，适用旧头声明的 [CC-BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)（[法律文本](https://creativecommons.org/licenses/by-sa/4.0/legalcode)）。具体上游版本与权利链待核，不将此文件改标 GPL 或 MIT。

## 旧源原始文件 SHA-256

包含实际阅读/借鉴的旧入口、参考索引、资料与脚本；未迁入的 consulted 脚本不代表已作为依赖引入。

| 固定提交内路径 | 原始 SHA-256 |
|---|---|
| `Tool/skill/email-security/SKILL.md` | `2e192379a09d51652aa915b911df253fee7acc6ec0cc19cbd9072c8bae696897` |
| `Tool/skill/email-security/references/_index.md` | `809d66f02f2c8d1c847b86066674a6856c1d2af092fc95a9aeb90b8aa8e6ff57` |
| `Tool/skill/email-security/references/email-auth-checklist.md` | `6a48fdb41311ad9caff4d234aba7a89ffcaa4497614d21dba0974b258b742ee5` |
| `Tool/skill/email-security/references/hacktricks-detecting-phishing.md` | `c0970092384357d560a2c40e7d37dc0e20b3def3be44b592566da0704cc2dfb6` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [examples/sample.eml](examples/sample.eml) | new | `本次新增` | `c71768a822013850b0befb0b02697117df72d20e3fe6f4d60002637a9cc08f18` |
| [references/_index.md](references/_index.md) | new | `本次新增` | `80a6e697f619c810adc134f668550fce49a9dd98197406e84dcabc541e024157` |
| [references/authentication-and-forwarding.md](references/authentication-and-forwarding.md) | new | `本次新增` | `47f20d91e12bcf86ed3faaacf5517d416fc91b63708517bd16690a9293bd51c0` |
| [references/email-auth-checklist.md](references/email-auth-checklist.md) | imported | `Tool/skill/email-security/references/email-auth-checklist.md` | `6a48fdb41311ad9caff4d234aba7a89ffcaa4497614d21dba0974b258b742ee5` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/email-security/SKILL.md` | `bb194b8905a27f1ca9b446ddf54d0f6fb42169df7d5e9017f3a167ee146df781` |
| [references/hacktricks-detecting-phishing.md](references/hacktricks-detecting-phishing.md) | adapted | `Tool/skill/email-security/references/hacktricks-detecting-phishing.md` | `d2b890b93cba6e25b96a710c0c322848f54dcba891b5668cebcbcee338a2b786` |
| [scripts/inspect_eml.py](scripts/inspect_eml.py) | new | `本次新增` | `fa1e16fde8b345bf6045dc9073d6b70bff1567fab8494d17c9d3d4adb71b55ff` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/email-security/SKILL.md` | `9d7b4c6bcda71037dc22fe3547b825fba49b9a33ba36e5ee0a0918230cfbb6c7` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://0xpatrik.com/phishing-domains/> — 定位待在线复核；该页许可未单独核实。
- <https://blog.apnic.net/2023/11/22/ja4-network-fingerprinting/> — 定位待在线复核；该页许可未单独核实。
- <https://blog.shodan.io/deep-dive-http-favicon/> — 定位待在线复核；该页许可未单独核实。
- <https://book.hacktricks.wiki/> — 定位待在线复核；该页许可未单独核实。
- <https://crt.sh> — 定位待在线复核；该页许可未单独核实。
- <https://docs.censys.com/docs/platform-web-property-dataset> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/carlospolop/hacktricks> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/devanshbatham/FavFreak> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/elceef/dnstwist> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/urbanadventurer/urlcrazy> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/x0rz/phishing_catcher> — 定位待在线复核；该页许可未单独核实。
- <https://medium.com/cali-dog-security/introducing-certstream-3fc13bb98067> — 定位待在线复核；该页许可未单独核实。
- <https://mmh3.readthedocs.io/en/stable/quickstart.html> — 定位待在线复核；该页许可未单独核实。
- <https://remyhax.xyz/posts/bitsquatting-windows/> — 定位待在线复核；该页许可未单独核实。
- <https://urlscan.io/api/v1/search/?q=page.domain:> — 定位待在线复核；该页许可未单独核实。
- <https://urlscan.io/docs/search/> — 定位待在线复核；该页许可未单独核实。
- <https://www.bleepingcomputer.com/news/security/hijacking-traffic-to-microsoft-s-windowscom-with-bitflipping/> — 定位待在线复核；该页许可未单独核实。
- <https://www.microsoft.com/en-us/security/blog/2022/11/16/token-tactics-how-to-prevent-detect-and-respond-to-cloud-token-theft/> — 定位待在线复核；该页许可未单独核实。
- <https://www.paypal.com/favicon.ico> — 定位待在线复核；该页许可未单独核实。
- <https://www.rfc-editor.org/rfc/rfc6376> — 定位待在线复核；该页许可未单独核实。
- <https://www.rfc-editor.org/rfc/rfc7208> — 定位待在线复核；该页许可未单独核实。
- <https://www.rfc-editor.org/rfc/rfc7489> — 定位待在线复核；该页许可未单独核实。
- <https://www.rfc-editor.org/rfc/rfc9083.html> — 定位待在线复核；该页许可未单独核实。
- <https://www.verisign.com/news-insights/registration-data-access-protocol/help/> — 定位待在线复核；该页许可未单独核实。
- <https://www.whoxy.com/newly-registered-domains/> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
