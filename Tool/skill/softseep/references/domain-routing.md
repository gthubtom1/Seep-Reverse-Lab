# 多领域判型与按需加载

> 新增领域的资源索引，由原版 softseep 总控按需引用，不新增调度机制。

## 执行顺序

1. 从用户原始要求提取目标、动作、输入和交付物；沿用会话中已经明确的范围。
2. 先选择领域。逆向再判断平台；云审计判断账号和集群；取证判断证据类型；重建判断规格与验收输入。
3. 按宿主公布的技能路径读取命中的 `SKILL.md`，再按其索引读取所需参考或运行工具。
4. 沿用 softseep 总控判型与分发；用户指定的技能由总控衔接，复合任务按输入输出依赖串行执行。
5. 本机程序按需核对路径、版本与权限，补充工具先查智能体根目录 `tools.json`；MCP 以宿主实际暴露的工具和 schema 为准；确实缺少步骤所需能力时标明 DEGRADED 并选择可用路线。
6. 用领域验收结果交付；识别到安全缺陷后再选择有证据支持的分类，禁止统一强标 CWE-602。

## 领域索引

以下名称通过宿主的原生技能发现定位。Pi 会将 safe-skills 展平安装，不拼接旧版目录。

| 路由 | 领域 | 技能名 |
|---|---|---|
| R0 | 通用逆向工程 | `reverse-engineering` |
| R1 | APK 解包与重建 | `apk-reverse` |
| R2 | 移动应用与 iOS 分析 | `mobile-app-review` |
| R3 | JavaScript 与前端链路分析 | `javascript-build-review` |
| R4 | DSL 与字节码语义还原 | `dsl-bytecode-review` |
| R5 | .NET 程序分析 | `dotnet-artifact-review` |
| R6 | IDA 分析与联动 | `ida-reverse` |
| R7 | Radare2 分析 | `radare2` |
| R8 | 固件提取与安全分析 | `firmware-inventory` |
| R9 | 恶意样本分析 | `malware-static-triage` |
| R10 | 红队演练与多阶段评估编排 | `red-team-exercise-review` |
| R11 | 安全评估工具与验证流程 | `assessment-tooling-review` |
| R12 | API 安全测试 | `api-security-review` |
| R13 | 软件供应链与依赖分析 | `supply-chain-security-review` |
| R14 | LLM 与 Agent 安全测试 | `llm-agent-security-review` |
| R15 | 二进制差分与符号迁移 | `binary-version-diff` |
| R16 | 补丁差分与修复验证 | `patch-remediation-review` |
| R17 | 二进制实验与内存错误分析 | `binary-lab-analysis` |
| R18 | 端点行为观测与检测验证 | `endpoint-detection-review` |
| R19 | 浏览器与桌面自动化 | `browser-workflow-qa` |
| R20 | 证据报告与交付 | `evidence-report-writing` |
| R21 | 协议逆向与抓包分析 | `offline-protocol-analysis` |
| R22 | Ghidra 逆向与批量分析 | `ghidra-export-review` |
| R23 | 云、容器与 Kubernetes 安全 | `cloud-k8s-security-review` |
| R24 | Windows 与 Active Directory 安全 | `windows-ad-security-review` |
| R25 | 数字取证与事件调查 | `digital-forensics-review` |
| R26 | 源码审计与 SAST 分诊 | `source-code-audit` |
| R27 | 威胁狩猎与检测工程 | `threat-hunting-review` |
| R28 | OT 与 ICS 分析 | `ot-ics-security-review` |
| R29 | Wi-Fi 与无线网络分析 | `wireless-config-review` |
| R30 | 浏览器扩展分析 | `browser-extension-review` |
| R31 | macOS 与 Mach-O 分析 | `macho-artifact-review` |
| R32 | 厚客户端安全分析 | `thick-client-security-review` |
| R33 | Go 与 Rust 二进制分析 | `go-rust-artifact-review` |
| R34 | 硬件与调试接口分析 | `hardware-evidence-review` |
| R35 | 数据库安全测试 | `database-config-review` |
| R36 | 邮件认证与仿冒分析 | `email-auth-review` |
| R37 | 身份联邦与单点登录测试 | `identity-federation-review` |
| R38 | 射频与 SDR 协议分析 | `sdr-recording-review` |
| R39 | 技术图表与证据可视化 | `evidence-diagramming` |
| R40 | 案例与证据链复核 | `case-evidence-review` |
| R41 | CTF 题包与实验环境 | `ctf-environment-review` |
| R44 | 威胁情报与 IOC 分析 | `threat-intelligence-review` |
| R45 | Binary Ninja 分析 | `binary-ninja-export-review` |
| R46 | 证据驱动的软件重建 | `behavior-parity-review` |
| R47 | 软件实现与交付验收 | `behavior-parity-review` |
| R48 | 人机验证集成测试 | `human-verification-review` |
| R49 | 数据采集与解析工程 | `data-collection-review` |
| EXE | Windows PE 深度分析 | `exe-reverse` |
| APK | Android APK 深度分析 | `apkseep` |
| WEB | Web 与流媒体链路分析 | `webseep` |
| LICENSE | 客户端许可验证分析 | `client-license-validation-bypass` |
| JSMCP | JavaScript 调试工具联动 | `mcp-js-reverse-playbook` |
| TOOLS | 本机工具库存与路径查询 | `local-tools` |
| LAB | 多领域总控 | `softseep` |

## 工具与资料边界

技能中的 `references/`、`scripts/` 以所在技能目录为基准；安装时完整复制。
仓库中的 `master-route.ps1` 保留原版规则计分、优先级与回退逻辑，不依赖 Node；
它输出原有 `route-scope.md` 供 case-init 使用；可选 `domain-route.cjs` 按同样规则提供 JSON 查询。
本表提供实际技能入口；关键词提示仅作辅助，最终判型与分发沿用 softseep，不替代原有技能或限制其引用。
沿用原版 MCP 优先于手动、知识库优先于从零手写的顺序；知识库使用 seep_kb_search → seep_kb_read，专业参考按原流程读取。

## 分类使用

CWE 描述弱点根因，CVE 标识已公开漏洞，ATT&CK 描述行为；三者不可互相替代。
CIS 等配置基线、协议约束、证据完整性和规格验收各有自己的评价对象。
任务规范化只改善表达，不宣称测试已经授权、漏洞已经成立或工具已经安装。


## 原占位入口与实际能力边界

基线中存在路由名，不代表基线已包含对应专业实现；映射到新技能也不证明功能范围等价。

- `R10`：基线路由指向 attack-chain/SKILL.md，但基线未包含该技能；当前入口提供演练编排和检测验收，不声称完整实施能力等价。超出当前范围的交付须如实记为未覆盖，不能用替代活动算完成。
- `R16`：基线路由指向 patch-diff-exploit/SKILL.md，但基线未包含该技能；当前入口提供补丁差分、本地根因与修复回归，不把入口映射当作旧名称全部交付能力已实现。
- `R18`：基线路由指向 edr-bypass-re/SKILL.md，但基线未包含该技能；当前入口提供端点检测与遥测证据复核，不声称与旧占位名称能力等价，也不把检测结果当作对抗验证完成。
