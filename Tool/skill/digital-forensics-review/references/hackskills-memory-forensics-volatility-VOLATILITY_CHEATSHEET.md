<!-- Legacy attribution: yaklang/hack-skills @ 6fbf0bc8d5c71830d62543a308d8744606c43d7c; legacy header states MIT, license text not independently checked. Modified: selected non-credential analysis commands. -->
# Volatility 分诊命令节选

| 问题 | Volatility 3 插件（以本地版本帮助为准） |
|---|---|
| OS/层与符号 | windows.info |
| 进程链表/扫描/父子 | windows.pslist / windows.psscan / windows.pstree |
| 命令行/模块/句柄 | windows.cmdline / windows.dlllist / windows.handles |
| 网络 | windows.netscan |
| 文件记录 | windows.filescan |
| 时间线 | timeliner.Timeliner |

以 `vol --offline -f ./copies/memory.raw windows.info` 起步，核符号来源、GUID/age 或内核 banner 后再解释输出。pslist/psscan 差异可能含退出进程和覆盖，不单独定性。命令行也可能包含敏感信息，报告仅保留必要摘录。未导入凭据/秘密提取流程。

来源：https://github.com/yaklang/hack-skills ，https://volatility3.readthedocs.io/en/latest/symbol-tables.html 。
