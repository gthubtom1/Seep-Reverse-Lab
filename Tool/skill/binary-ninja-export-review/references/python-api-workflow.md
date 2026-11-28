# 从原始样本执行 API 分析

先在使用的 Python 环境核 `import binaryninja`，检查版本与可用 license/API。`binaryninja.load(<sample>)` 可能因版本、格式、插件或许可失败，失败要报告，不自动安装/激活。

```text
python scripts/export_functions.py <sample> <new-output.jsonl>
```

[脚本](../scripts/export_functions.py) 解析命令参数后才导入 SDK，用 `load` 上下文管理 view，`update_analysis_and_wait()` 后逐函数输出 start/name/HLIL 或 error。输出以独占新建方式创建，不保存/修改原样本或 BNDB。它不会执行目标程序；分析过程仍可加载本机既有插件，应使用受控分析宿主。

先在 GUI 对同一小型自有构件核导出地址、函数数和 HLIL；缺 SDK 时只有语法/CLI 验证，不能标原始样本分析已完成。MCP 桥是额外第三方组件，不是 API 工作流前提；不自动注册 listener 或下载 npx 包。

来源线索：https://api.binary.ninja/ 、https://docs.binary.ninja/dev/batch.html
