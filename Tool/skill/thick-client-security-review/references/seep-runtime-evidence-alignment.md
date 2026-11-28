---
name: seep-runtime-evidence-alignment
description: 对齐已有 Procmon 记录、调试快照与构建符号，区分事实和解释。
scope: 只读日志和快照
sources:
  - "https://learn.microsoft.com/en-us/sysinternals/downloads/procmon"
  - "https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GhidraClass/Debugger/A2-UITour.md"
  - "https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GhidraClass/Debugger/A5-Navigation.md"
  - "https://github.com/MicrosoftDocs/windows-driver-docs/blob/staging/windows-driver-docs-pr/debugger/symbol-path.md"
---

# 运行记录与静态构建对齐

**输入**：已留存的 Procmon 原生日志、只读调试快照、同构建的 EXE/DLL 与本地符号。先核对系统、时区、构建哈希和实际加载路径。无快照时只做日志层级判读。

1. **从进程树定范围。** 在 Procmon 用保留原始数据的显示筛选定位进程、父进程、用户及会话，保留首末时间和 `Operation / Path / Result`。把同一活动的失败尝试与随后成功记录并列；单条 `NAME NOT FOUND` 常只是候选路径检查。
2. **将地址落到版本。** 在已有 Ghidra trace 记录线程、帧、快照编号和加载基址，模块相同时用 RVA 对照静态列表。WinDbg 仅用已批准的本地符号源，检查实际命中的 PDB 与构建标识；PDB 不匹配时保留模块和偏移，禁止用猜测函数名补齐。
3. **注明缺口。** Procmon 是文件、注册表及进程/线程观察，稀疏快照仅含曾采集的页和寄存器。标记时间范围、显示过滤条件、原始记录定位与缺失项。

**失败信号**：静态与动态列表地址对应但字节不同、同 PID 跨不同生存期、时间轴乱序、符号显示未加载或不匹配。先区分版本错配、时钟偏差和未观测范围，再解释行为。

来源：[Sysinternals Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon) · [Ghidra 调试视图](https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GhidraClass/Debugger/A2-UITour.md) · [Ghidra 快照定位](https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GhidraClass/Debugger/A5-Navigation.md) · [Microsoft 符号路径](https://github.com/MicrosoftDocs/windows-driver-docs/blob/staging/windows-driver-docs-pr/debugger/symbol-path.md)
