---
name: seep-k8s-pod-and-secret-controls
description: 核对准入策略、已创建 Pod、节点隔离和 Secret 生命周期是否一致。
scope: 工作负载和密钥加固
sources:
  - "https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/pod-security-standards.md"
  - "https://kubernetes.io/docs/concepts/security/linux-kernel-security-constraints/"
  - "https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/secrets-good-practices.md"
---

# Pod 与 Secret：从准入查到运行配置

1. **按命名空间设基线。** 区分 Baseline 和 Restricted；对适用的工作负载先核对 `warn/audit`、版本和兼容性，再确认目标 `enforce` 生效。按发布版本和 Pod OS 核对规则，覆盖普通、init 和 ephemeral 容器。检查实际 Pod，不只看 Helm 值或模板。
2. **核对 Linux 强制层。** 审阅非 root、禁止权限提升、能力裁剪及 `RuntimeDefault` 或审批过的 seccomp 配置；有条件时核对 AppArmor/SELinux 的实际强制状态。将特权容器、宿主挂载和宿主命名空间列为例外，记录运行节点、隔离措施、用途和到期日。普通容器共享节点内核，不能用准入标签代替节点隔离。
3. **沿 Secret 流向缩小权限。** 验证静态加密、备份访问、轮换及旧值退役；仅交给实际消费该 Secret 的容器。对 Secret 的 `get/list/watch` 及可影响挂载 Secret 的工作负载权限一起审查。归档只写对象名或脱敏引用，不写 Secret 正文；Base64 是编码而非加密。

**失败信号**：只有警告策略却被称为强制；运行配置与仓库模板不一致；未启用实际加密；轮换后仍引用旧值；例外分散在默认节点池且无负责人。

**验收**：保存命名空间策略、实际 Pod 配置、节点强制状态及脱敏的轮换/准入证据；托管层不可见项目明确标注所依赖的云方证据。

来源：[Pod Security Standards](https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/pod-security-standards.md) · [Linux 内核安全约束](https://kubernetes.io/docs/concepts/security/linux-kernel-security-constraints/) · [Secret 良好实践](https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/secrets-good-practices.md)
