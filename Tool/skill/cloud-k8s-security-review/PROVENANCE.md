# cloud-k8s-security-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/cloud-k8s/`。
- 目标目录名与 SKILL frontmatter `name` 保留。SKILL 为领域工作流改写，索引按需路由；保留适用实质资料，修复缺失路径并编写执行衔接，未把旧工具表当安装状态。
- `imported` 为字节相同，`adapted` 为节选/内容或路径修订，`integration` 为根据旧入口补写衔接，`new` 为本次新增。来源哈希以固定提交原始 blob 字节计算，目标哈希以落盘字节计算，不混用。
- 没有复制完整旧系统、全量 payload、自动安装器或其他领域目录。工具与业务的真实集成在本次均未实跑；本地检查与外部待核分开记录。

## 许可与归属

旧提交根 `LICENSE` 已在本地读取，文本为 GNU GPL Version 3，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`，与目标 [根 LICENSE](../../../LICENSE) 摘要一致。源项目自有材料沿用该文本；未据此覆盖各文件原有第三方许可声明。许可证原文入口：https://www.gnu.org/licenses/gpl-3.0.html 。

第三方头中出现的许可仅作为已有声明保留；本次未联网核查上游 LICENSE、作者权利链或固定上游 URL 当前有效性。没有单文件许可证/明确声明的第三方资料记为**待核**；链接是可复核定位，不声称已在线验证许可兼容。新增衔接与辅助代码遵循本仓库根 LICENSE，保留旧材料的署名与适用例外。

## 旧源原始文件 SHA-256

包含实际阅读/借鉴的旧入口、参考索引、资料与脚本；未迁入的 consulted 脚本不代表已作为依赖引入。

| 固定提交内路径 | 原始 SHA-256 |
|---|---|
| `Tool/skill/cloud-k8s/SKILL.md` | `2fe871f7a0acd7307ba94d3afeac1b7ffb64cb8c4a8108c2f3e45ac3639ac060` |
| `Tool/skill/cloud-k8s/references/_index.md` | `17299b8274ba488baaab9676f13be43cf82dac18c165ed837c46f9633a806cb0` |
| `Tool/skill/cloud-k8s/references/k8s-cloud-checklist.md` | `6fbaccfecc6c13e617c7916a8c923b75b7c9f38acdade1d071323bde272df8a8` |
| `Tool/skill/cloud-k8s/references/seep-aws-iam-analyzer-review.md` | `cf92789937cd6718a1a12ff3e9acf2751883b0e4af2f1796a516eca0f312a609` |
| `Tool/skill/cloud-k8s/references/seep-k8s-audit-coverage.md` | `03fae2d3d361d25a05656757041f920e54a407a487f5c0be7b212e158ca486c1` |
| `Tool/skill/cloud-k8s/references/seep-k8s-pod-and-secret-controls.md` | `ea32a1c9d71c19fa2dffd8fff31042459761912c27d9cec95300e3409b9bcef8` |
| `Tool/skill/cloud-k8s/references/seep-k8s-rbac-effective-access.md` | `e5a6be92eb30da79965fd28397aef847304728ef41cc8505dd50f6d78ce17bb6` |
| `Tool/skill/cloud-k8s/references/seep-kubelet-node-boundary.md` | `fa2dfbbe60a6bf16940a50f8a80528a8390dc0a94aa63118f6721ba64ad72efe` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `c29330544b2d6e5d79088ba0b52623911d6a3b2a24b40cb676ac77dbcfd2f301` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/cloud-k8s/SKILL.md` | `cd51c487d89df48ae7fa5ac0882a1034d9f616a80740c0bdca8e848286282482` |
| [references/k8s-cloud-checklist.md](references/k8s-cloud-checklist.md) | adapted | `Tool/skill/cloud-k8s/references/k8s-cloud-checklist.md` | `4f8e2987731d819ef5c7a6aaa232782d257b3c5ffc7554263ab641f4eea3b117` |
| [references/seep-aws-iam-analyzer-review.md](references/seep-aws-iam-analyzer-review.md) | imported | `Tool/skill/cloud-k8s/references/seep-aws-iam-analyzer-review.md` | `cf92789937cd6718a1a12ff3e9acf2751883b0e4af2f1796a516eca0f312a609` |
| [references/seep-k8s-audit-coverage.md](references/seep-k8s-audit-coverage.md) | imported | `Tool/skill/cloud-k8s/references/seep-k8s-audit-coverage.md` | `03fae2d3d361d25a05656757041f920e54a407a487f5c0be7b212e158ca486c1` |
| [references/seep-k8s-pod-and-secret-controls.md](references/seep-k8s-pod-and-secret-controls.md) | imported | `Tool/skill/cloud-k8s/references/seep-k8s-pod-and-secret-controls.md` | `ea32a1c9d71c19fa2dffd8fff31042459761912c27d9cec95300e3409b9bcef8` |
| [references/seep-k8s-rbac-effective-access.md](references/seep-k8s-rbac-effective-access.md) | imported | `Tool/skill/cloud-k8s/references/seep-k8s-rbac-effective-access.md` | `e5a6be92eb30da79965fd28397aef847304728ef41cc8505dd50f6d78ce17bb6` |
| [references/seep-kubelet-node-boundary.md](references/seep-kubelet-node-boundary.md) | imported | `Tool/skill/cloud-k8s/references/seep-kubelet-node-boundary.md` | `fa2dfbbe60a6bf16940a50f8a80528a8390dc0a94aa63118f6721ba64ad72efe` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/cloud-k8s/SKILL.md` | `bea0d73dadb7655b7bb954ef01239c721367004610ca36efd7ef7bc1008a4ed1` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html> — 定位待在线复核；该页许可未单独核实。
- <https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html> — 定位待在线复核；该页许可未单独核实。
- <https://docs.cloud.google.com/kubernetes-engine/docs/concepts/audit-policy> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/pod-security-standards.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/rbac-good-practices.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/secrets-good-practices.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/security-checklist.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/kubernetes/website/blob/main/content/en/docs/reference/access-authn-authz/rbac.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/kubernetes/website/blob/main/content/en/docs/tasks/debug/debug-cluster/audit.md> — 定位待在线复核；该页许可未单独核实。
- <https://kubernetes.io/docs/concepts/security/linux-kernel-security-constraints/> — 定位待在线复核；该页许可未单独核实。
- <https://kubernetes.io/docs/reference/access-authn-authz/kubelet-authn-authz/> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
