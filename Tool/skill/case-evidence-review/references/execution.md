# 案件审阅命令与判读

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
python scripts/review_case.py /absolute/path/to/case --format json
python scripts/review_case.py /absolute/path/to/case --verify-hashes --strict --format markdown
python -B -m unittest discover -s tests -v
```

返回码 0 表示当前模式检查通过，1 表示失败；非 strict 的 WARN 可能返回 0，交接要核 JSON status。脚本只读案件，重定向输出必须放指定交付路径，不覆盖原始证据或把摘要误写到原始文件。

路径问题：`artifact_path` 相对 case 根目录，`repro_command` 的运行目录由记录说明。摘要验证只对案件内 regular file 生效；不存在、越界或不匹配均不能标通过。`--verify-hashes` 下，有制品路径却填 `content_hash: n/a` 会报错；无文件人工观察使用 n/a 必须在 notes 说明原因，不能补造摘要。脚本绝不运行复现命令。

WI/F/P 重复 ID 报错，消息包含首次及重复文件/行号；工作项保留首次记录而不覆盖，重复报告不累计为新的发现/路径。领域原状态保留在 notes，具体映射见 [状态交接契约](case-format.md#领域结论与记录生命周期的交接)。未解决的 `domain_status=inconclusive/not_tested` 产生警告，严格模式失败；confirmed 不自动转 validated。

人工复核补足：证据是否真的支持该结论；两份证据是否独立；范围分母是否正确；任务未覆盖或工具缺失是否诚实披露；timeline 更正是否追加记录。本目录格式兼容旧案的常用字段，但不等同完整 Markdown/YAML 解析器。

最小可用字段见 [case-format.md](case-format.md)。报告输入无 Finding/Path 的纯资料包应记文档差异，不能自动生成“已验证”结论满足检查。
