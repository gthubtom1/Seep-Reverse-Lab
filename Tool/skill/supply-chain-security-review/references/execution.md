# 本地 SBOM 与构建证明检查

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
python scripts/inspect_sbom.py examples/bom.json
# 已有本地目录和 Syft 时，执行前核当前版本是否存在下列参数
syft dir:./unpacked-artifact -o cyclonedx-json
```

Syft 目录枚举和 Trivy 离线扫描是可选动作；镜像标签可能触发 registry，优先显式本地归档，不运行原版 `nginx:latest` 示例。扫描器没有本地漏洞库时记录库缺失与日期，不更新也不声称安全。

SBOM 检查输出 format、组件数、空名称/版本、重复标识，随后人工核 lock→安装记录→产物是否一致，许可证表达式缺失不是“无许可证义务”。

构建证明检查表：独立 SHA256→statement.subject.digest→predicateType→builder.id→buildType→externalParameters→受信身份/issuer。准备错文件、错身份、错 issuer 拒绝对照。离线验签需要正确格式的 bundle 和信任根；具体 cosign 参数随版本变化，先查 `cosign verify-blob --help`，缺 trust 材料标 DEGRADED，不能关闭校验凑成功。

CI 审阅重点：PR 的不可信代码是否在带 secrets 的上下文运行、表达式是否进入 shell、token permissions、action commit 固定、缓存跨信任边界、runner 复用和 OIDC aud/sub。修复交付包含旧/新策略差异、允许工作流、拒绝来源及回退版本。
