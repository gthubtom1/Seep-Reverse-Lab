# 领域入口与旧版路由对照

> 由 `setup/generate-domain-index.py` 从 `Tool/prompts/runtime/domain-catalog.json` 生成。
> 路由、输入转换和索引共用此目录；修改领域配置后重新生成，勿手改此表。

旧领域资料来源为 `SEEP-Workbench@2d84c02`；当前原版基线为 `Seep-Reverse-Lab@811371a`。
每个新增技能的实际迁入文件与改编说明见其 `PROVENANCE.md`；工具可用性需在运行时探测。

| 路由 | 领域 | 本地技能与下游入口 | 来源 |
|---|---|---|---|
| R0 | 通用逆向工程 | [reverse-engineering](../skill/safe-skills/reverse-engineering/SKILL.md) | `safe-skills/reverse-engineering` |
| R1 | APK 解包与重建 | [apk-reverse](../skill/safe-skills/apk-reverse/SKILL.md) | `safe-skills/apk-reverse` |
| R2 | 移动应用与 iOS 分析 | [mobile-app-review](../skill/mobile-app-review/SKILL.md) | `mobile-reverse` |
| R3 | JavaScript 与前端链路分析 | [javascript-build-review](../skill/javascript-build-review/SKILL.md) | `js-reverse` |
| R4 | DSL 与字节码语义还原 | [dsl-bytecode-review](../skill/dsl-bytecode-review/SKILL.md) | `safe-skills/reverse-engineering/dsl-vm-reverse` |
| R5 | .NET 程序分析 | [dotnet-artifact-review](../skill/dotnet-artifact-review/SKILL.md) | `dotnet-reverse` |
| R6 | IDA 分析与联动 | [ida-reverse](../skill/safe-skills/ida-reverse/SKILL.md) | `safe-skills/ida-reverse` |
| R7 | Radare2 分析 | [radare2](../skill/safe-skills/radare2/SKILL.md) | `safe-skills/radare2` |
| R8 | 固件提取与安全分析 | [firmware-inventory](../skill/firmware-inventory/SKILL.md) | `firmware-pentest` |
| R9 | 恶意样本分析 | [malware-static-triage](../skill/malware-static-triage/SKILL.md) | `malware-analysis` |
| R10 | 红队演练与多阶段评估编排 | [red-team-exercise-review](../skill/red-team-exercise-review/SKILL.md) | `attack-chain` |
| R11 | 安全评估工具与验证流程 | [assessment-tooling-review](../skill/assessment-tooling-review/SKILL.md) | `pentest-tools` |
| R12 | API 安全测试 | [api-security-review](../skill/api-security-review/SKILL.md) | `api-security` |
| R13 | 软件供应链与依赖分析 | [supply-chain-security-review](../skill/supply-chain-security-review/SKILL.md) | `supply-chain-security` |
| R14 | LLM 与 Agent 安全测试 | [llm-agent-security-review](../skill/llm-agent-security-review/SKILL.md) | `llm-security` |
| R15 | 二进制差分与符号迁移 | [binary-version-diff](../skill/binary-version-diff/SKILL.md) | `binary-diff` |
| R16 | 补丁差分与修复验证 | [patch-remediation-review](../skill/patch-remediation-review/SKILL.md) | `patch-diff-exploit` |
| R17 | 二进制实验与内存错误分析 | [binary-lab-analysis](../skill/binary-lab-analysis/SKILL.md) | `pwn-chain` |
| R18 | 端点行为观测与检测验证 | [endpoint-detection-review](../skill/endpoint-detection-review/SKILL.md) | `edr-bypass-re` |
| R19 | 浏览器与桌面自动化 | [browser-workflow-qa](../skill/browser-workflow-qa/SKILL.md) | `browser-automation` |
| R20 | 证据报告与交付 | [evidence-report-writing](../skill/evidence-report-writing/SKILL.md) | `docs-generator` |
| R21 | 协议逆向与抓包分析 | [offline-protocol-analysis](../skill/offline-protocol-analysis/SKILL.md) | `protocol-reverse` |
| R22 | Ghidra 逆向与批量分析 | [ghidra-export-review](../skill/ghidra-export-review/SKILL.md) | `ghidra-reverse` |
| R23 | 云、容器与 Kubernetes 安全 | [cloud-k8s-security-review](../skill/cloud-k8s-security-review/SKILL.md) | `cloud-k8s` |
| R24 | Windows 与 Active Directory 安全 | [windows-ad-security-review](../skill/windows-ad-security-review/SKILL.md) | `windows-ad` |
| R25 | 数字取证与事件调查 | [digital-forensics-review](../skill/digital-forensics-review/SKILL.md) | `digital-forensics` |
| R26 | 源码审计与 SAST 分诊 | [source-code-audit](../skill/source-code-audit/SKILL.md) | `code-audit` |
| R27 | 威胁狩猎与检测工程 | [threat-hunting-review](../skill/threat-hunting-review/SKILL.md) | `threat-hunting` |
| R28 | OT 与 ICS 分析 | [ot-ics-security-review](../skill/ot-ics-security-review/SKILL.md) | `ot-ics` |
| R29 | Wi-Fi 与无线网络分析 | [wireless-config-review](../skill/wireless-config-review/SKILL.md) | `wifi-wireless` |
| R30 | 浏览器扩展分析 | [browser-extension-review](../skill/browser-extension-review/SKILL.md) | `browser-extension-reverse` |
| R31 | macOS 与 Mach-O 分析 | [macho-artifact-review](../skill/macho-artifact-review/SKILL.md) | `macos-reverse` |
| R32 | 厚客户端安全分析 | [thick-client-security-review](../skill/thick-client-security-review/SKILL.md) | `thick-client` |
| R33 | Go 与 Rust 二进制分析 | [go-rust-artifact-review](../skill/go-rust-artifact-review/SKILL.md) | `go-rust-reverse` |
| R34 | 硬件与调试接口分析 | [hardware-evidence-review](../skill/hardware-evidence-review/SKILL.md) | `hardware-security` |
| R35 | 数据库安全测试 | [database-config-review](../skill/database-config-review/SKILL.md) | `database-security` |
| R36 | 邮件认证与仿冒分析 | [email-auth-review](../skill/email-auth-review/SKILL.md) | `email-security` |
| R37 | 身份联邦与单点登录测试 | [identity-federation-review](../skill/identity-federation-review/SKILL.md) | `identity-federation` |
| R38 | 射频与 SDR 协议分析 | [sdr-recording-review](../skill/sdr-recording-review/SKILL.md) | `radio-sdr` |
| R39 | 技术图表与证据可视化 | [evidence-diagramming](../skill/evidence-diagramming/SKILL.md) | `diagram-generator` |
| R40 | 案例与证据链复核 | [case-evidence-review](../skill/case-evidence-review/SKILL.md) | `case-review` |
| R41 | CTF 题包与实验环境 | [ctf-environment-review](../skill/ctf-environment-review/SKILL.md) | `ctf-sandbox` |
| R44 | 威胁情报与 IOC 分析 | [threat-intelligence-review](../skill/threat-intelligence-review/SKILL.md) | `threat-intelligence` |
| R45 | Binary Ninja 分析 | [binary-ninja-export-review](../skill/binary-ninja-export-review/SKILL.md) | `binary-ninja-reverse` |
| R46 | 证据驱动的软件重建 | [behavior-parity-review](../skill/behavior-parity-review/SKILL.md) | `reconstruction` |
| R47 | 软件实现与交付验收 | [behavior-parity-review](../skill/behavior-parity-review/SKILL.md) | `craft-rebuild` |
| R48 | 人机验证集成测试 | [human-verification-review](../skill/human-verification-review/SKILL.md) | `captcha` |
| R49 | 数据采集与解析工程 | [data-collection-review](../skill/data-collection-review/SKILL.md) | `crawler` |
| EXE | Windows PE 深度分析 | [exe-reverse](../skill/exe-reverse/SKILL.md) | `original` |
| APK | Android APK 深度分析 | [apkseep](../skill/apkseep/SKILL.md) | `original` |
| WEB | Web 与流媒体链路分析 | [webseep](../skill/webseep/SKILL.md) | `original` |
| LICENSE | 客户端许可验证分析 | [client-license-validation-bypass](../skill/client-license-validation-bypass/SKILL.md) | `original` |
| JSMCP | JavaScript 调试工具联动 | [mcp-js-reverse-playbook](../skill/safe-skills/mcp-js-reverse-playbook/SKILL.md) | `original` |
| TOOLS | 本机工具库存与路径查询 | [local-tools](../skill/local-tools/SKILL.md) | `local-tools` |
| LAB | 多领域总控 | [softseep](../skill/softseep/SKILL.md) | `original` |

R46 与 R47 共用一个技能入口，分别保留证据驱动重建和实现交付两条下游路线。
R17 提供本地二进制实验与内存错误分析；R18 提供端点观测和检测验证。具体范围见技能正文。

命令行路由：`node Tool/scripts/domain-route.cjs --hint "分析 Kubernetes RBAC" --json`。
Pi 可显式使用 `/skill:<技能名>`；DSH 通过现有技能发现机制读取同一技能目录。


## 原占位入口与实际能力边界

基线中存在路由名，不代表基线已包含对应专业实现；映射到新技能也不证明功能范围等价。

- `R10`：基线路由指向 attack-chain/SKILL.md，但基线未包含该技能；当前入口提供演练编排和检测验收，不声称完整实施能力等价。超出当前范围的交付须如实记为未覆盖，不能用替代活动算完成。
- `R16`：基线路由指向 patch-diff-exploit/SKILL.md，但基线未包含该技能；当前入口提供补丁差分、本地根因与修复回归，不把入口映射当作旧名称全部交付能力已实现。
- `R18`：基线路由指向 edr-bypass-re/SKILL.md，但基线未包含该技能；当前入口提供端点检测与遥测证据复核，不声称与旧占位名称能力等价，也不把检测结果当作对抗验证完成。
