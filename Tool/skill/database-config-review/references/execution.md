# 只读元数据查询与有效权限

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

以下查询为按实例版本选择的示例；只在批准连接中运行，不默认连接真实库，不包含密码。

```sql
-- PostgreSQL
SELECT current_user, current_database(), version();
SHOW ssl;
SELECT grantee, table_schema, table_name, privilege_type
FROM information_schema.table_privileges
WHERE table_schema NOT IN ('pg_catalog','information_schema');
-- MySQL（另一次对应客户端会话）
SHOW GRANTS FOR CURRENT_USER;
SHOW VARIABLES LIKE 'require_secure_transport';
-- MSSQL（另一次会话）
SELECT name, value_in_use FROM sys.configurations
WHERE name IN ('xp_cmdshell','clr enabled','Ole Automation Procedures');
```

`SHOW ssl` 是服务器支持/配置，不证明当前连接加密；结合当前会话 TLS 信息和客户端证书验证设置。information_schema 视图受调用者权限限制，不可视为全实例清单。MongoDB 看授权/角色继承与 TLS 配置导出，Redis 复核 ACL、protected-mode、绑定和危险命令权限，不运行写文件验证。

有效权限表需要 role membership、PUBLIC/default grants、owner/definer 函数、RLS 与 schema 搜索路径。用合成表做 allow/deny，错误只读事务不等于阻止有副作用的函数。备份恢复需独立演练证据而非“有文件”。修复前确认连接池与应用迁移兼容，并保留授权回退脚本供变更流程审阅。
