# 多领域判型与按需加载

> 由领域目录生成。总控只选择下一步，不预先加载所有技能正文。

## 执行顺序

1. 从用户原始要求提取目标、动作、输入和交付物；沿用会话中已经明确的范围。
2. 先选择领域。逆向再判断平台；云审计判断账号和集群；取证判断证据类型；重建判断规格与验收输入。
3. 按宿主公布的技能路径读取命中的 `SKILL.md`，再按其索引读取所需参考或运行工具。
4. 已显式选定专业技能时不重复总控步骤。复合任务保留多个候选，按输入输出依赖串联。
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
仓库中的 `Tool/scripts/domain-route.cjs` 使用与 Pi / DSH 转换相同的判型器；
`master-route.ps1` 是兼容入口，输出 `route-scope.md` 供现有 case-init 使用。
关键词路由提供候选，遇到歧义时结合实际文件和用户意图判断；低置信度不等于任务已分析。
知识库通过现有 seep_kb_search / seep_kb_read 检索，领域方法优先看当前技能参考索引。

## 分类使用

CWE 描述弱点根因，CVE 标识已公开漏洞，ATT&CK 描述行为；三者不可互相替代。
CIS 等配置基线、协议约束、证据完整性和规格验收各有自己的评价对象。
任务规范化只改善表达，不宣称测试已经授权、漏洞已经成立或工具已经安装。
