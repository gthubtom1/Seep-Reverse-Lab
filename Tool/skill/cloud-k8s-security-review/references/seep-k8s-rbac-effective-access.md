---
name: seep-k8s-rbac-effective-access
description: 从主体、角色和绑定重建 Kubernetes RBAC 授权清单，收敛超权及长期例外。
scope: 集群配置审查与最小权限
sources:
  - "https://github.com/kubernetes/website/blob/main/content/en/docs/reference/access-authn-authz/rbac.md"
  - "https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/rbac-good-practices.md"
  - "https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/security-checklist.md"
---

# Kubernetes RBAC：按有效授权审查

**别从角色名猜权限。** 从批准的只读配置导出建立 `集群 / 主体或组 / 绑定范围 / 角色 / API 组、资源、子资源、动词 / 所有者` 表。服务账号带命名空间；RoleBinding 即使引用 ClusterRole，也只授权其所在命名空间。聚合 ClusterRole 按当时实际规则核对，并补上外部身份组映射。

1. **按业务动作收敛。** 将正常工作流逐项映射至许可；优先使用命名空间绑定，移除遗留主体、无关通配符和日常 `cluster-admin`。谨慎对待系统默认角色和自动协调；先复核变更的实际效果及责任人。
2. **单列敏感许可。** 审阅 Secret 读权限、工作负载创建、节点子资源、角色绑定/委托类动词和准入配置修改。每项写明用途、范围、批准人、复核日期；不将“只读动词”直接等同于低敏权限。
3. **检查工作负载身份。** 每个工作负载独立服务账号；无需调用 API 的关闭令牌自动挂载，检查 Pod 覆盖项，需要访问的使用限定范围的短期身份。

**验收**：以脱敏配置快照和批准的授权评审结果比较变更前后，必需许可保留且多余权限消失。**失败信号**：有权限但找不到责任人、角色聚合或身份组不在快照内、命名空间权限意外变成集群级。外部授权器未纳入时标为「未覆盖」，不声称是完整权限证明。

来源：[Kubernetes RBAC 参考](https://github.com/kubernetes/website/blob/main/content/en/docs/reference/access-authn-authz/rbac.md) · [RBAC 良好实践](https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/rbac-good-practices.md) · [集群安全清单](https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/security-checklist.md)
