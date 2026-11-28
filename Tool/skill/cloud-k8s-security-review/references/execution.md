# 明确 context 的云/K8s 验证

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

优先用脱敏导出；在线查询必须已在任务范围，先核 kubeconfig 指向，不改变当前 context：

```bash
kubectl config get-contexts
kubectl --context lab --namespace qa auth can-i get pods
kubectl --context lab --namespace qa get pods -o json
kubectl --context lab --namespace qa get rolebindings -o json
```

示例 lab/qa 必须对应批准环境，不能猜存在。查询 Pod 配置可能含敏感环境变量，归档需最小化；不运行 `get secrets -A -o yaml`。`auth can-i` 只证明当前主体、该动作和当次授权结果，不是完整身份图。

离线 RBAC 核查：主体带 namespace→绑定范围→roleRef→规则 API group/resource/subresource/verb/resourceNames→外部身份组映射。RoleBinding 引用 ClusterRole 仍是绑定 namespace 范围；聚合角色按快照实际规则。

Pod 修复示例（按实际工作负载适配）：

```yaml
securityContext:
  runAsNonRoot: true
  seccompProfile:
    type: RuntimeDefault
# 容器层另设 allowPrivilegeEscalation: false 和 capabilities.drop: [ALL]
```

这是配置片段不是整份可直接 apply 的 manifest。先评应用兼容、再验证测试 namespace 准入与实际 Pod，不执行此文就自动改集群。IAM Access Analyzer 以发现类型和信任区作分母，预览结果不能替代所有组织策略的有效权限判断。
