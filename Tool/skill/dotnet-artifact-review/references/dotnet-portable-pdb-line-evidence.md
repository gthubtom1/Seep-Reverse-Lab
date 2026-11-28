---
title: "Portable PDB：从 MethodDef 核对源行映射"
description: "验证调试信息归属、序列点及作用域，不把隐藏点当成源行。"
sources:
  - https://github.com/dotnet/runtime/blob/main/docs/design/specs/PortablePdb-Metadata.md
---

# Portable PDB：从 MethodDef 核对源行映射

**适用**：已有自有程序集与配套 Portable PDB，或同一构建的本地调试元数据报告。检查映射关系，不获取外部源码。

## 核对步骤

1. **先确认配对**：记录模块、构件摘要、PDB 标识和来源（独立或嵌入）。核对 PE 的调试标识与符号的构建归属；独立 Portable PDB 的 `#Pdb` 流可复查内容标识及被引用的类型系统表行数。同名文件不足以确认配对。
2. **按行号索引表**：用 `MethodDef` 的行号找 `MethodDebugInformation` 对应行，记录 IL 偏移、文档及行列范围；文档可在一个方法中切换。`0xFEEFEE` 是隐藏序列点，不是真实行号；无序列点和隐藏点也分开记录。
3. **只在范围内绑定局部变量**：用 `LocalScope` 的起始偏移和长度标记 IL 作用域，再记录 `LocalVariable` 的槽位和名称。文档摘要可与已存的同版源码核对；缺本地源码时保留路径/摘要，不判定对应文本。

**失败信号**：PDB 标识不一致、行数不相容、文档切换无法解析、序列点越出方法范围。停止把源行归到该构件，不猜补行号。

**交付**：`模块/PDB 标识 | MethodDef | IL 偏移/范围 | 文档/行列 | 映射状态`。
