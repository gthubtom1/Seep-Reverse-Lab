---
title: "Rust v0 名称：保存原符号与解码身份"
description: "对照 Rust 规约和既有符号清单，避免把简化名称当成唯一标识。"
sources:
  - https://github.com/rust-lang/rust/blob/main/src/doc/rustc/src/symbol-mangling/v0.md
  - https://github.com/rust-lang/rustc-demangle/blob/main/README.md
  - https://github.com/luser/rustfilt/blob/master/README.md
---

# Rust v0 名称：保存原符号与解码身份

**适用**：已有本地自有构件的导出或符号表，核验名称，不尝试还原已删除的数据。

## 核对步骤

1. **先保留原值**：记录对象摘要、符号表来源、原始符号、地址或表索引。将 `_R` 开头的名称列为 v0 候选，记录格式无法辨识的项，不凭外观确定编译器版本。
2. **按语法检查身份**：对已解码样例分列路径、泛型实例、可选实例化 crate 和供应商后缀；`B` 回引用依赖原符号中的编码位置，不是一个独立名字。显示器可能省略信息，原值必须能回溯。
3. **对照展示而非合并**：rustc-demangle 和 rustfilt 输出只作显示；rustfilt 默认省略生成的哈希。即使两个条目显示相同，也要按原符号、对象和地址语义分别保留。符号未出现时先区分剥离、未导出、输入表不覆盖、解码失败，不将「无名字」判成「无对应代码」。

**失败信号**：前缀疑似但语法不完整、回引用无法验证、显示名冲突、工具没有返回成功解码信息。标记「未识别」或「展示名非唯一」。

**交付**：`对象摘要 | 表/索引 | 原名称 | 显示名 | 地址基准 | 状态`。
