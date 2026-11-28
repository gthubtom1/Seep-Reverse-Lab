# Cloud / K8s 检查清单（精简）

## IMDS
- [ ] 从网络/代理配置和既有脱敏记录核元数据入口的访问边界，不发凭据请求
- [ ] 是否强制 IMDSv2
- [ ] 根据策略/现有脱敏角色导出核有效权限面，不读取元数据凭据

## K8s 高危
- [ ] cluster-admin 绑定过多
- [ ] secrets 明文环境变量
- [ ] privileged + hostPID/hostPath 组合
- [ ] 匿名 auth / insecure apiserver 端口

## 容器
- [ ] 以 root 运行
- [ ] 可加载内核模块 / docker.sock 挂载