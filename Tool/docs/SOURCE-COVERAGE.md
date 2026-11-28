# 旧二开技能覆盖清单

> 由 canonical catalog 的 `legacyInventory` 自动生成。

源提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`。逐项列出旧库的 55 个技能目录，入口映射至当前 54 个不同技能。
旧根路由器由原版 softseep 承接；reconstruction 与 Craft 共用双路线重建技能。
这里记录能力入口映射与旧入口摘要；迁入的具体方法、参考、脚本和限制以各域 PROVENANCE 为准。保留原版核心时不声称逐字复制旧二开文件。

| 旧技能目录 | 当前技能 | 路由 | 迁移方式 | 旧 SKILL.md SHA-256 |
|---|---|---|---|---|
| `api-security` | [api-security-review](../skill/api-security-review/SKILL.md) | R12 | integrated | `c77f82e979c45517755c240cd75ae240fd9109f6056cead86582b11207562f58` |
| `apkseep` | [apkseep](../skill/apkseep/SKILL.md) | APK | retained current core | `ee96fa9eb751721cc6524a1695cea8cf110031c564f7ab6fdb176fce21d5a10c` |
| `attack-chain` | [red-team-exercise-review](../skill/red-team-exercise-review/SKILL.md) | R10 | integrated | `01501cfe009c2ca2ac7a2520639a9d4f06ebb1d6080698ddd07aeda6c27dfc0e` |
| `binary-diff` | [binary-version-diff](../skill/binary-version-diff/SKILL.md) | R15 | integrated | `0c97a133cc508f188d3ad582f042a26e89a2a2059c6fb9d32d6346ddc6114bfc` |
| `binary-ninja-reverse` | [binary-ninja-export-review](../skill/binary-ninja-export-review/SKILL.md) | R45 | integrated | `5879f5c28976ee59c5d2f83f3722dcec744309c3db6f1d1478b0af91a242e125` |
| `browser-automation` | [browser-workflow-qa](../skill/browser-workflow-qa/SKILL.md) | R19 | integrated | `5bf687bc24014f929625cacb9b23ad1b5ebd2332a92ab4516e5817be5e70e0c3` |
| `browser-extension-reverse` | [browser-extension-review](../skill/browser-extension-review/SKILL.md) | R30 | integrated | `4c986810ddf96088f72757167e29da26b379a8e646626b203d2503b49645fb80` |
| `captcha` | [human-verification-review](../skill/human-verification-review/SKILL.md) | R48 | integrated | `51e7650f29c4fe80fee372f592c122f5ea313762bd595d8bfee2dc235ba258c2` |
| `case-review` | [case-evidence-review](../skill/case-evidence-review/SKILL.md) | R40 | integrated | `d8ff11d5837c6f741c411afa137d906eacc118ee29a032d5df35d9189415a6e2` |
| `client-license-validation-bypass` | [client-license-validation-bypass](../skill/client-license-validation-bypass/SKILL.md) | LICENSE | retained current core | `21340f7d78074f0ee970851782470a75c864175d2fc5c663c78872b8ce2776e1` |
| `cloud-k8s` | [cloud-k8s-security-review](../skill/cloud-k8s-security-review/SKILL.md) | R23 | integrated | `2fe871f7a0acd7307ba94d3afeac1b7ffb64cb8c4a8108c2f3e45ac3639ac060` |
| `code-audit` | [source-code-audit](../skill/source-code-audit/SKILL.md) | R26 | integrated | `4484d923856e02be9c2c3ed9b1db0989304bce82befbd2740a06a413bc0acf96` |
| `craft-rebuild` | [behavior-parity-review](../skill/behavior-parity-review/SKILL.md) | R47 | integrated | `9f5e75923ddd1dc6505692c2fbf470af81993f2f9c7ce81b7be58b98e76ad5cc` |
| `crawler` | [data-collection-review](../skill/data-collection-review/SKILL.md) | R49 | integrated | `6a1b797f2030efa6dd2c83554f39699c3f908af374f0ecd413e13f3294effcb8` |
| `ctf-sandbox` | [ctf-environment-review](../skill/ctf-environment-review/SKILL.md) | R41 | integrated | `a6f4c1844e8e69e5967a07e7ae54064b2fe7e666b3f43bcdff425564489d81e6` |
| `database-security` | [database-config-review](../skill/database-config-review/SKILL.md) | R35 | integrated | `77fa720d4f8349dd42b4b2a28388e77bc3ad5ec57b616667cd95edc0b6415a63` |
| `diagram-generator` | [evidence-diagramming](../skill/evidence-diagramming/SKILL.md) | R39 | integrated | `eb8f98302c484da47714c5f3923c31e7d4a306647275c0234a2b67c103580cf8` |
| `digital-forensics` | [digital-forensics-review](../skill/digital-forensics-review/SKILL.md) | R25 | integrated | `b77f0aa0de92068ee0e85e2fc0d7d7039c568e58733de8b01553133419ca99e6` |
| `docs-generator` | [evidence-report-writing](../skill/evidence-report-writing/SKILL.md) | R20 | integrated | `e768588d939946708af41dbaf18adf9148a9a701ed3cf794f90b9b039c8ee25c` |
| `dotnet-reverse` | [dotnet-artifact-review](../skill/dotnet-artifact-review/SKILL.md) | R5 | integrated | `4bf117760b4570566ae22b79aa3eef9a426602a91afa63c0b0fdff04483c5d85` |
| `edr-bypass-re` | [endpoint-detection-review](../skill/endpoint-detection-review/SKILL.md) | R18 | integrated | `d433af7bba01fb32a7ab84c7a5c1f169ad541be045e33566aabc853a8123e07c` |
| `email-security` | [email-auth-review](../skill/email-auth-review/SKILL.md) | R36 | integrated | `2e192379a09d51652aa915b911df253fee7acc6ec0cc19cbd9072c8bae696897` |
| `exe-reverse` | [exe-reverse](../skill/exe-reverse/SKILL.md) | EXE | retained current core | `e6b359530178708d44b54c836caa494fc790d43ffa055d2d3055d8e17231cf60` |
| `firmware-pentest` | [firmware-inventory](../skill/firmware-inventory/SKILL.md) | R8 | integrated | `d7ec6be95bd3a6b646df15bea5221fc478860461ea15a1fbe46c748de440f943` |
| `ghidra-reverse` | [ghidra-export-review](../skill/ghidra-export-review/SKILL.md) | R22 | integrated | `fb022193d3a06397d930872831de9fb61509163f6101d5a777d311982bd4f4a4` |
| `go-rust-reverse` | [go-rust-artifact-review](../skill/go-rust-artifact-review/SKILL.md) | R33 | integrated | `7e3758d433d47c9ac7364a530d6e82ca0002b3c03561c955fd448e5c71648d88` |
| `hardware-security` | [hardware-evidence-review](../skill/hardware-evidence-review/SKILL.md) | R34 | integrated | `ab9d7fd1e377fc4e2bd5fbfa746f027659bb5f492e6bb7a92a4db134fd80d766` |
| `identity-federation` | [identity-federation-review](../skill/identity-federation-review/SKILL.md) | R37 | integrated | `cc595bdea46f77be42515ff133b5128d778ab38fd723403091711607fce5081d` |
| `js-reverse` | [javascript-build-review](../skill/javascript-build-review/SKILL.md) | R3 | integrated | `5211dd4d2bf42eeacc518eb26aac76805cf79cf721fc6c79cf39cd879653ff0d` |
| `llm-security` | [llm-agent-security-review](../skill/llm-agent-security-review/SKILL.md) | R14 | integrated | `cc32f7d1624fc244f89607134e6d3fc7b4b1597999d50377b62dcb4edf9354f2` |
| `local-tools` | [local-tools](../skill/local-tools/SKILL.md) | TOOLS | integrated | `2775abe6646abbbcd77141f7c86749ef3578b9d41686b076da0ccbd891e1416f` |
| `macos-reverse` | [macho-artifact-review](../skill/macho-artifact-review/SKILL.md) | R31 | integrated | `5ecbea4bcd631efc51e9223fd488a707f0ae6f16a4a259e29e19ecec1193bc14` |
| `malware-analysis` | [malware-static-triage](../skill/malware-static-triage/SKILL.md) | R9 | integrated | `f50b689d763418878395e581500ac986c51130653f498206aee13f0d1cd41665` |
| `mobile-reverse` | [mobile-app-review](../skill/mobile-app-review/SKILL.md) | R2 | integrated | `f3ec80f5cd76e509d5cccf360090a660d433661c7a9c6374a7da881dbdd11d44` |
| `ot-ics` | [ot-ics-security-review](../skill/ot-ics-security-review/SKILL.md) | R28 | integrated | `bb8414816ddfdddcce3ae719a9a9363c468e6c1774cfc44abd83a1ef4bbd000d` |
| `patch-diff-exploit` | [patch-remediation-review](../skill/patch-remediation-review/SKILL.md) | R16 | integrated | `48d71b9d0d485ddd6b613d7527e05e154871840d065bd71ad58a942c8d9579b3` |
| `pentest-tools` | [assessment-tooling-review](../skill/assessment-tooling-review/SKILL.md) | R11 | integrated | `ff7f3ab8981d63de9ab1f2befe76e878e62c622675bd8e8057f44fc247072c7a` |
| `protocol-reverse` | [offline-protocol-analysis](../skill/offline-protocol-analysis/SKILL.md) | R21 | integrated | `2b0ceee9d47e38a6bdb6289afd7bf90901c90d1844c1f51c7fc7562ad59be355` |
| `pwn-chain` | [binary-lab-analysis](../skill/binary-lab-analysis/SKILL.md) | R17 | integrated | `e9c728b6daba1a76b06b3a5857ff1294571148ab493792caa5fd8886c7feabca` |
| `radio-sdr` | [sdr-recording-review](../skill/sdr-recording-review/SKILL.md) | R38 | integrated | `4910d1d8fa08700342885d4345ab2fdb00d902264212699c9296798ce5f6b051` |
| `reconstruction` | [behavior-parity-review](../skill/behavior-parity-review/SKILL.md) | R46 | integrated | `8ff95d8d4441c9127cd284ebc62f81ad9d757d6b3041a83e428c3def8b5d6831` |
| `safe-skills/apk-reverse` | [safe-skills/apk-reverse](../skill/safe-skills/apk-reverse/SKILL.md) | R1 | integrated | `c5cef432fb516f57ce4dc27d9f0bc07551133fb1d1097527eb607fca2f8e299f` |
| `safe-skills/ida-reverse` | [safe-skills/ida-reverse](../skill/safe-skills/ida-reverse/SKILL.md) | R6 | integrated | `882a32c5bb79811fe953960b72a10595a7c1b9edac75ab3e175341c39f17af9b` |
| `safe-skills/mcp-js-reverse-playbook` | [safe-skills/mcp-js-reverse-playbook](../skill/safe-skills/mcp-js-reverse-playbook/SKILL.md) | JSMCP | retained current core | `2e86eb236396c973ac90692e83dd0b5180044b05f2599f3185ec09435492ac9e` |
| `safe-skills/radare2` | [safe-skills/radare2](../skill/safe-skills/radare2/SKILL.md) | R7 | integrated | `98467c4e97ef621f9314f03548aa07376fc94ab4779fa293809d1d200061bfc9` |
| `safe-skills/reverse-engineering/dsl-vm-reverse` | [dsl-bytecode-review](../skill/dsl-bytecode-review/SKILL.md) | R4 | integrated | `d6dd56ea15d0cb9b5be5fea44e24c41cac820efeb705997007a33978661b717f` |
| `safe-skills/reverse-engineering` | [safe-skills/reverse-engineering](../skill/safe-skills/reverse-engineering/SKILL.md) | R0 | integrated | `36db1ee3ce0cac00afc78ce4b59128756bdcba2cebc0e011e57c10b7ccdfc0a1` |
| `softseep` | [softseep](../skill/softseep/SKILL.md) | LAB | retained current core | `d6e58e7b97bc17c04c8bbaf6793afd83bdf43f0077f3a057fa0f892e80a6cf22` |
| `supply-chain-security` | [supply-chain-security-review](../skill/supply-chain-security-review/SKILL.md) | R13 | integrated | `bce92b8c172abcd2f9428f02ab2775e28139fad67718936e7564fabf5c47b88c` |
| `thick-client` | [thick-client-security-review](../skill/thick-client-security-review/SKILL.md) | R32 | integrated | `44f8fa9b43387833cfde943506a0a7d5cfe1ba4af41377b839f45794db0a382b` |
| `threat-hunting` | [threat-hunting-review](../skill/threat-hunting-review/SKILL.md) | R27 | integrated | `54e0317ee3ddf646c6fe30a4bef7b36df374f28da5c799b6eb85228858721384` |
| `threat-intelligence` | [threat-intelligence-review](../skill/threat-intelligence-review/SKILL.md) | R44 | integrated | `5a225fd101386050224f7e99bd3d0c0ac4d21e96a0f0c25bb92831569e2279b3` |
| `webseep` | [webseep](../skill/webseep/SKILL.md) | WEB | retained current core | `cfe0e4449d014122efc3fb979ec50ac07c93431d05b28f021df2dbb6e77e56f8` |
| `wifi-wireless` | [wireless-config-review](../skill/wireless-config-review/SKILL.md) | R29 | integrated | `58255d2b0d539bf32b1e83fe38a305f615a55c9f72275fa22ec41d10a67bd981` |
| `windows-ad` | [windows-ad-security-review](../skill/windows-ad-security-review/SKILL.md) | R24 | integrated | `b28fa68a844bf53221eb1bb66fb3888ec6c43c3bb9d54dd50c08ef117893928e` |

## 原占位入口与实际能力边界

基线中存在路由名，不代表基线已包含对应专业实现；映射到新技能也不证明功能范围等价。

- `R10`：基线路由指向 attack-chain/SKILL.md，但基线未包含该技能；当前入口提供演练编排和检测验收，不声称完整实施能力等价。超出当前范围的交付须如实记为未覆盖，不能用替代活动算完成。
- `R16`：基线路由指向 patch-diff-exploit/SKILL.md，但基线未包含该技能；当前入口提供补丁差分、本地根因与修复回归，不把入口映射当作旧名称全部交付能力已实现。
- `R18`：基线路由指向 edr-bypass-re/SKILL.md，但基线未包含该技能；当前入口提供端点检测与遥测证据复核，不声称与旧占位名称能力等价，也不把检测结果当作对抗验证完成。


本机工具库存保留为 `local-tools` 独立入口，与原工具注册表、解析器及领域工具检查互补。库存不会随仓库分发，未启动的软件不标为已实测。
