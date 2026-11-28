# 数据库逐引擎控制、验证与回退

## 每实例统一证据表

`instance/version/service_model/principal/listener/network/TLS/auth/roles/dangerous_features/audit/backup/effective_config/source/time`。监听公网但有防火墙与实际可达是不同事实；只能访问部分元数据的账号不能给全实例权限结论。

| 引擎 | 重点配置/元数据 | 有界验证 |
|---|---|---|
| PostgreSQL | pg_hba、TLS、角色继承、PUBLIC、default privileges、RLS、search_path、definer 函数 | 两测试角色读合成租户行，核 superuser/BYPASSRLS/owner 特例 |
| MySQL | require_secure_transport、grants/角色、FILE、local_infile、secure_file_priv、审计组件 | 当前角色与实例版本，合成表权限对照，不写文件验证 |
| SQL Server | SQL/Windows auth、数据库角色、xp_cmdshell/CLR/OLE 配置、证书/加密、审计 | SELECT 现行配置与允许/拒绝，禁启用危险过程 |
| MongoDB | authorization、角色继承、bind/TLS、集群内部身份、审计支持版本 | 只读配置/角色导出，合成 collection 权限，非授权读不做 |
| Redis | bind/protected-mode/TLS/ACL/命令与 key pattern、持久化目录 | 脱敏 ACL 导出，测试 key 命名空间；不执行 CONFIG 写文件 |

## 有效权限比对

检查角色继承、默认 grants、对象 owner、definer/invoker、schema 解析和后台任务身份。RLS 通过不证明函数/视图/复制接口没有跨租户路径；按实际入口逐行验证。只读事务可能调用有外部副作用的函数，不能替代限制执行权限。

测试样例先建立独立 fixture：A/B 各一行，合法读 A→A，拒绝 B→A，合法写入仅测试表，结束清理测试记录。每条保存身份、有效角色、查询摘要、预期/实际行数、原状态/后状态和审计 ID。不记录实际业务表行或密码；连接参数通过既有安全配置提供。

## TLS、审计与备份

服务器开启 TLS 不等于当前连接加密，当前加密不等于客户端校验证书；三者分别核。托管实例加密 key 的归属/轮换/备份加密也分别记录。审计检查谁可修改、哪些对象/动作覆盖、输出存储权限、保留和查询延迟。

备份存在不等于恢复可用。恢复演练记录备份摘要/时间、隔离目标、恢复工具/版本、恢复账号权限、关键对象/行数与业务一致性、实际 RPO/RTO；缺运行证据只写策略审阅完成。

修复 grants 前评应用/连接池与迁移账号需求，最小授权 diff、回退 diff、负责人和正常业务回归先准备。不同数据库客户端不可混跑查询；命令片段见 [执行衔接](execution.md)。

参考：https://www.postgresql.org/docs/current/ddl-rowsecurity.html ，https://dev.mysql.com/doc/refman/8.4/en/security.html ，https://learn.microsoft.com/sql/relational-databases/security/ ，https://redis.io/docs/latest/operate/oss_and_stack/management/security/ 。
