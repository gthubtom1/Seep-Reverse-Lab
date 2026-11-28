# 差分引擎与输出复核

| 已有能力 | 输入与适用输出 | 必须核对 |
|---|---|---|
| BinDiff/BinExport | 两侧匹配版本插件导出的图和函数 | 工具版本、主/次方向、similarity 与 confidence |
| Diaphora | IDA 各自分析数据库的导出 | heuristics、部分/不可靠/未匹配项、人工确认 |
| ghidriff | 原始两版 + 本地 Ghidra | 分析配置、真实 CLI help、输出 JSON/Markdown 和日志 |
| radiff2 / 手工 CFG | 字节或函数/图 | 重定位、布局、函数边界与分析完备性 |

不要求安装任一引擎；本地能力缺失就人工对限定函数做 CFG/数据流比较。不得调用首次运行会下载 Ghidra 的配置。此页不复述未核实的第三方许可或固定 CLI 选项。

对每个疑似安全修复从新增分支追到被保护操作，比较两边参数符号/宽度、错误返回和清理。新增函数可能来自拆分/内联变化，完全未匹配也必须纳入；分数不是漏洞标签。

来源线索：https://github.com/google/bindiff 、https://github.com/joxeankoret/diaphora 、https://github.com/clearbluejar/ghidriff
