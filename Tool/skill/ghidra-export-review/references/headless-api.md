# GUI、Headless 与 API 的同一分析基线

GUI 新建本地项目，导入样本，记录 Format、Language、Compiler、Image Base；Analyze 后在 Symbol Tree 和 Memory Map 检查识别是否合理。对 raw flash 手动映射各区域并记物理偏移→地址，未给加载信息就保留候选。

在技能目录下，下面是模板（`<ANALYZE_HEADLESS>` 替换为本机确认路径；Windows 一般为 analyzeHeadless.bat）：

```text
<ANALYZE_HEADLESS> <project-dir> LabProject -import <sample> -scriptPath <absolute-skill-dir>/scripts -postScript ExportFunctions.java <absolute-output.jsonl>
```

命令仅由操作者按任务执行，不会运行目标程序。确认本机 headless help 的超时和处理选项；只处理所选项目副本。输出路径选择新文件，附带 Java 脚本拒绝覆盖。

[ExportFunctions.java](../scripts/ExportFunctions.java) 用 FunctionManager 与 DecompInterface，每函数 30 秒上限；JSONL 逐项包含入口、结束范围、名称、反编译状态/错误。库版本不兼容或脚本编译失败必须保留原日志，不能以空导出当零函数。输出 `.getBody().getMaxAddress()` 是函数体范围上界，非连续字节承诺。

Java 脚本可直接由 Ghidra 编译执行。Jython 与 CPython/PyGhidra 的导入/对象接口不同，不把普通 `python script.py` 当 Ghidra 上下文。MCP 仅在桥实际连接时使用 live tools/schema，不假定端口、函数名或插件已装。

来源线索：https://github.com/NationalSecurityAgency/ghidra 、https://ghidra.re/ghidra_docs/api/
