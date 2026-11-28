---
name: seep-ctf-isolation-review
description: 核对题目环境、平台和附件处理区之间的隔离，以及 rootless 的边界。
scope: 沙盒管理、隔离与复位
sources:
  - "https://github.com/docker/docs/blob/main/content/manuals/engine/security/rootless/_index.md"
  - "https://docs.ctfd.io/docs/deployment/installation/"
---

# CTF 环境隔离：边界与复位

**分开管理、运行与证据区。** 至少区分 CTFd/后台存储、题目工作负载、离线附件处理。按信任级别用独立网络与运行环境；附件不进入管理宿主或解释器工作目录。记录网络和文件挂载矩阵，出站默认关闭，仅为明确服务开通经过审批的目的并留证。

- **查实际容器上下文。** Rootless 将 daemon 与容器都置于非特权的用户命名空间；仅用 `userns-remap` 不代表 daemon 非 root。核对实际 Docker context、daemon 身份、`subuid/subgid` 映射和平台兼容性；不要将 rootless 误作独立内核。
- **减小宿主共享。** 不把宿主运行时套接字、管理凭据或共享可写盘交给题目容器。检查磁盘、进程数、CPU、内存与会话时限是否在运行时生效；跨题目、组别或后台的例外都要审批和到期。
- **验证复位。** 在空白测试题目上确认停止/重建后临时卷和账号状态归零，管理数据与既定审计证据仍在。先用已批准的无害健康检查和配置记录验证，记录隔离证明及不可核实部分。

**失败信号**：客户端指向非预期 daemon、题目共享平台凭据或卷、无防火墙/资源限额生效证据、环境复用后保留上届数据。隔离未通过则暂停发布或复用。

来源：[Docker Rootless 模式](https://github.com/docker/docs/blob/main/content/manuals/engine/security/rootless/_index.md) · [CTFd 安装与组件](https://docs.ctfd.io/docs/deployment/installation/)
