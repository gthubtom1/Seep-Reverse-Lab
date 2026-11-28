# 语言数据布局与业务恢复

原归档署名 ljagiello/ctf-skills @ 20d182d9377f0467830f314bb0f843cae4dbf55e，标注 MIT，具体许可副本待核。本页选编 Go/Rust 通用分析，去掉联网 C2、沙箱绕过与跨语言无关案例。

## Go

用 `go version -m <binary>`（仅有工具时）读取构建信息，用本地 GoReSym 输出交叉核模块路径、函数起止和 pclntab 范围。工具的未恢复/失败字段须保留，不承诺固定恢复率。

string 常见指针+字节长度，slice 常见指针+len+cap；interface 的 type/itab 与 data 用调用点和类型表验证。字符串未必 NUL 终止，用实际长度提取，避免连读相邻常量。ABIInternal/ABI0、寄存器传参、多返回值均按版本和调用者校验，不能套 C 原型。

沿 main/init 和业务包路径定位，区分 runtime.morestack、panic、defer、channel/newproc 与真实业务。runtime.hmap 不是所有 Go 版本通用布局；map 实现或优化变化需重新核构造/访问函数。

## Rust

原名 `_R...` 或 legacy 符号与 demangle 显示并存。panic 路径提供定位线索，不能确证源码版本。泛型 monomorphization 会产生相似函数，分别保留身份。

`&str`/slice 常见指针+长度；Vec/String 的三字段顺序、Option 的 niche 优化、Result/enum 布局不是固定 C struct。由构造、分配、访问与析构处反证字段宽度/含义，不能默认判别字节 0/1 就对应 None/Some。

trait object 双指针与 vtable、迭代器融合、async poll 状态机须结合调用边与状态字段；drop/unwind 路径保留，错误处理不能当垃圾删掉。

交付恢复函数/类型范围、候选与未解析、真实字符串 bytes 和算法多向量。没有运行条件时保留语义假设和最小验证方案。
