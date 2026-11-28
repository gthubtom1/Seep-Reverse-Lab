# HLIL / MLIL SSA / LLIL 交叉核验

HLIL 用来理解循环/条件/调用的高层结构。关键判断回 MLIL 的 size、signed/unsigned 比较和 SSA definition/use：参数→变换→phi 合流→内存/调用。内存 SSA 的别名不完整，possible values 也是分析器结论，不能当所有运行值全集。

LLIL 与 disassembly 核寄存器/flag、进位溢出、截断/扩展、特殊指令和 side effect。函数边界/调用约定错误先修正再分析；类型变化会重构 HLIL，重要结论保留旧/新依据。

字符串只作锚点，追调用者与数据来源；同名函数不自动相同。间接调用先识别 vtable/dispatch 表、索引范围与表项，只有静态可证的目标写为确认，剩余保留候选。

所有输出携带 IL 层级、模块 SHA、view type/base、函数/指令地址和映射。跨 SSA/MLIL/LLIL 的 instruction index 不同，引用地址与层级一起保存。

来源线索：https://docs.binary.ninja/dev/bnil-overview.html 、https://api.binary.ninja/
