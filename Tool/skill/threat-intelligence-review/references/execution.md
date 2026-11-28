# 有界来源采集与交换数据检查

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

原版 Xquik 为独立第三方服务，MCP 地址 https://xquik.com/mcp ，REST https://xquik.com/api/v1 ，文档 https://docs.xquik.com 。本目录不登记服务、不写 OAuth/密钥、不安装 bridge。只在当前宿主已暴露对应只读 schema 且任务允许网络读取时使用，否则从用户提供导出继续并记 DEGRADED。

查询卡包含 `question / exact_entity / aliases / start / end / max_results / cursor_bound / stop_reason`。示例：精确脱敏域名在给定 7 天内是否被一手披露；转帖不能增加独立来源数。

```bash
# 只验证本地 JSON 语法，不访问 IOC
python -m json.tool exports/stix-bundle.json
```

这不是完整 STIX 验证。进一步检查 Bundle.objects、对象 type/spec_version/id、created/modified、revoked、valid_from/until、object_marking_refs 与悬空引用；若已有 stix2-validator 则按本地帮助使用，缺模块照实列语义验证未完成。TAXII Envelope 与 STIX Bundle 不混用，分页不完整则不得声称全量。

每个判断记录来源可靠性、陈述可信度、置信理由与反证。域/IP/哈希命中是线索，归属需要独立技术证据。交给狩猎时提供有效期、正常替代解释、字段映射和误报范围，避免把外部 IOC 直接变自动封禁。
