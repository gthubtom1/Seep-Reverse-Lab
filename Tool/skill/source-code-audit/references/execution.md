# 从 source 到副作用的审计配方

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
# 只读定位，不执行仓库程序
rg -n 'shell=True|subprocess|pickle\.loads|yaml\.load|eval\(' src
# 仅已有 Semgrep 与本地规则时，不下载远程规则
semgrep scan --config ./rules --metrics off --disable-version-check --json --output semgrep.json ./src
```

检查当前版本帮助；CodeQL 数据库构建可能执行构建脚本，需用户现有构建授权和隔离边界，不由“只读审计”自动触发。找到风险调用后记录 `commit / source / transformations / guards / sink / principal / object / side_effect / evidence`。

最小修复模式示例：

```python
# 固定查询结构；字段名/排序另用受信枚举
row = connection.execute('SELECT title FROM docs WHERE tenant_id=? AND id=?',
                         (principal.tenant_id, document_id)).fetchone()
```

这是嵌入现有函数的示例，connection/principal 由应用提供。对拒绝路径使用 mock db/queue/http 检查零副作用；对合法路径检查功能仍可完成。反序列化先验来源/长度再解析纯数据 DTO，禁止输入选择任意运行时类型；改用 JSON 后仍需对象/字段授权。

误报关闭记录实际生效控制位置和测试；不能只写“框架已处理”。补丁回归包括正常、跨对象、跨租户、缺身份、配置异常与队列晚执行权限变化。
