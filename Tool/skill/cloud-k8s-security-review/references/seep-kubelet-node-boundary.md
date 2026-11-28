---
name: seep-kubelet-node-boundary
description: 单独复核 Kubelet 节点入口的身份、授权、版本和可观测性。
scope: 节点配置审查与加固
sources:
  - "https://kubernetes.io/docs/reference/access-authn-authz/kubelet-authn-authz/"
  - "https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/rbac-good-practices.md"
---

# Kubelet 节点入口核查

**节点面和控制面分别验收。** 从配置管理、云方设定、批准的节点清单及已有日志取证，不用网络探测猜测配置。按节点池记录 Kubernetes 与 Kubelet 版本、端点用途、预期访问来源、身份类型、授权模式和责任人。

1. **核对身份与授权。** 复核实际配置是否关闭匿名访问、是否使用受信任证书或委托令牌校验、授权是否按预期委托和收敛；用版本文档核对细粒度子资源行为。把宽泛的节点代理许可单独审批，避免按 HTTP 动词名对权限定级。
2. **缩小管理面暴露。** 匹配基础设施服务的必要访问范围、网络边界和集群 RBAC；对历史规则和故障应急通道设置复核日期。托管平台以集群版本的官方状态和已批准配置为准，未知默认值列待核。
3. **核查独立证据。** 将批准的常规节点管理记录与节点端/平台日志对照，记录主体、来源、结果与时间。控制面 API 日志存在并不证明节点入口也在采集。

**失败信号**：同一节点池配置漂移、日志只显示控制面、认证或授权配置不可检证、节点管理许可无所有者。补齐证据再结案；只支持部分版本或节点池时明确范围。

来源：[Kubelet 认证与授权参考](https://kubernetes.io/docs/reference/access-authn-authz/kubelet-authn-authz/) · [Kubernetes RBAC 良好实践](https://github.com/kubernetes/website/blob/main/content/en/docs/concepts/security/rbac-good-practices.md)
