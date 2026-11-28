---
name: seep-k8s-audit-coverage
description: 对齐 Kubernetes API 审计、托管云分类、日志留存和入库证据。
scope: 审计日志覆盖与缺口归因
sources:
  - "https://github.com/kubernetes/website/blob/main/content/en/docs/tasks/debug/debug-cluster/audit.md"
  - "https://docs.cloud.google.com/kubernetes-engine/docs/concepts/audit-policy"
  - "https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html"
---

# 控制面审计：从 API 阶段跟到入库

**审计记录不同于 Kubernetes Event 对象。** 按集群记录 API 审计策略版本、后端、日志接收端、项目或账号、保留期和查询权限。自管集群按规则顺序检查首条匹配与 `omitStages`；用 `Metadata` 核查主体和动作，敏感资源避免采集请求或响应正文。

| 部署 | 核查重点 |
|---|---|
| 自管 | 对照 API server 生效策略、文件或 webhook 后端、接收端健康及留存；区分 `RequestReceived` 和 `ResponseComplete`，长连接可能有 `ResponseStarted` |
| GKE | 分别核对 Kubernetes 审计策略和 GKE 分类；对照 Admin Activity 与 Data Access 的启用、路由、读取权限，不把写操作日志当作读访问覆盖 |
| EKS | 在实际集群配置核对 `audit`，按需核对独立的 `api` 和 `authenticator` 流；定位相应 CloudWatch 日志组，记录启用时间与尽力投递限制 |

**验收**：取一条已批准的日常低敏 API 操作，对照操作时间、`auditID`、阶段、主体、资源、结果码和入库时间；同一 `auditID` 的多个阶段不是多次操作。保存采集前后时间差和读取权限配置。

**失败信号**：源有而 SIEM 聚合缺失；只查错项目或错误日志类别；预期阶段被省略；后端丢弃或入库延迟超阈值。空查询先区分策略未记录、目的端不可见、过期及延迟，不能据此排除事件。

来源：[Kubernetes 审计](https://github.com/kubernetes/website/blob/main/content/en/docs/tasks/debug/debug-cluster/audit.md) · [GKE 审计策略](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/audit-policy) · [EKS 控制面日志](https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html)
