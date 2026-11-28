# 选定模板的本地审阅和验证

Nuclei 是外部可选工具；固定实际版本、模板路径与 SHA256。核模板协议、请求数、跳转、重试、提取器、OOB、代码/文件操作与可能写入。模板标签不足以证明无副作用。

本地验证：`nuclei -validate -t ./approved-check.yaml -duc`，执行前核版本帮助。不更新模板，不默认访问全体目标或全模板库。在线实施要有明确批准的精确 URL、模板和请求预算；不自动 pipeline 扩子域。

Matcher 必须组合响应语义、结构与状态，排除登录页/通用错误页。命中标 candidate，补正常与单变量对照后才确认。原始 JSONL 保存模板 ID/版本/证据位置；CLI 参数以当前本地帮助为准，不沿用旧 `-json` 假定。

来源：https://docs.projectdiscovery.io/tools/nuclei/overview ，https://github.com/projectdiscovery/nuclei-templates 。
