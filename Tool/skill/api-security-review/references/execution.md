# 合成对象差分测试与验收

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

示例用两个测试主体 A/B 及各自的合成对象，不以相邻 ID 猜测真实记录。

| 主体 | 对象 | 动作 | 期望 | 附加断言 |
|---|---|---|---|---|
| A | A 草稿 | read | allow | 只返回可读字段 |
| B | A 草稿 | read | deny | 不返回正文 |
| A | A 归档 | update | deny | 状态不变、队列不增加 |
| 无会话 | A 草稿 | read | deny | 不泄露对象存在性，按契约 |

```bash
# 回环自有测试 API：先由测试工具安全注入会话，禁止真实 token 写入报告
curl --max-time 10 --max-redirs 0 --dump-header baseline.headers --output baseline.json http://127.0.0.1:8080/api/test-fixture
```

GraphQL 用最小正常 query 和同一 resolver 的授权对照，限制复杂度在组件层测边界；REST 方法差异按路由契约逐项测试；WebSocket 区分连接成功与每条消息执行权限；SOAP 以本地 WSDL/schema 与解析器配置核对实体、深度和类型限制。这里不加载自动 DoS/全人格攻击管道。

每行保存请求摘要、测试身份、对象快照、响应语义、预期/实测、持久状态与任务计数。可用 [结果校验脚本](../scripts/check_results.py) 聚合本地导出：

```bash
python scripts/check_results.py examples/authorization-results.json
```

脚本只比较提交的测试记录，不发送请求，也不替代服务端验证。JSON 保留 `total / passed / failed`，并明确输出 `coverage_checked: false` 与 `coverage_note`：未检查计划矩阵完整性、缺失用例或正常允许/越界拒绝对照。退出码仍为 0（所提交记录通过）、1（决定/状态断言失败）、2（输入错误）；单条记录通过不表示矩阵完整。

修复回归必须由项目测试计划同时保留正常允许与越界拒绝，并核对实际/所需场景数，避免“全部拒绝”伪通过。离线比较器不补造计划分母或业务验证结果。

交接案件时，领域结论与 Evidence/Finding 生命周期分开：按 [状态交接契约](../../case-evidence-review/references/case-format.md#领域结论与记录生命周期的交接) 在已有 notes 保留原 `domain_status` 和限制；confirmed 不自动升级 validated，inconclusive/not_tested 不改成 observed。

本地合成回归：`python -B -m unittest discover -s tests -v`，只运行比较器 CLI，不连接 API。
