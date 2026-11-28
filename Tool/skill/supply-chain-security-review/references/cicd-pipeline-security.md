# CI/CD 触发、身份与制品边界

从不可信 PR/事件输入沿检出、shell、缓存、runner、签名、发布追踪权限。检查 pull_request_target 上下文是否运行不可信代码，表达式是否直接进 shell、token 是否 write-all、action 是否固定 commit、runner 是否跨信任复用。

修复采用最小 permissions、显式受信输入映射、隔离 runner/缓存与短期 OIDC。OIDC 必须核 issuer、aud、sub/ref/environment 和云角色的实际权限，短期令牌不自动最小权限。

构建证明与当前制品摘要、builder 身份、参数绑定；签名有效不等于构建内容无风险。用正常来源、错分支/环境/身份作拒绝对照，不在评审时运行未知 workflow。

来源：https://slsa.dev/spec/v1.2/verifying-artifacts ，https://docs.github.com/en/actions/security-for-github-actions 。
