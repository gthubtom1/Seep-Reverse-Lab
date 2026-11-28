# Handler 契约、trace 与重建

操作码表列 `opcode/subop/raw bytes/operands/read-set/write-set/stack delta/next-PC/exception/host-call/evidence/status`。未知指令先输出 `.unknown`，不得猜成 NOP。

为算术 handler 固定位宽、有无符号、溢出/截断、移位范围；JS `>>`/`>>>` 与 Number/BigInt 不同，不能照 Python 无界整数。load/store 核地址空间、越界和别名；call/ret 核参数、返回槽与 frame 恢复；branch 核相对/绝对 PC 与指令边界。

trace 每步保存输入身份、PC、word、所访问状态前后值、外部调用及异常；同一输入先对单 handler，再对 basic block 和完整片段。设置步数、内存、递归和输出上限，trace 要能报首个 divergence。环境 API 替身必须记录依据与副作用，不能无声吞错。

重建先写反汇编器保证消费范围与跳转合法，再写已确认 handler 的最小解释器。覆盖空/边界/负数/溢出/跳转/异常和错误 opcode；未实现项明确返回 unsupported。最终报告恢复范围和缺口，不能由一条成功 token 推广全 VM 等价。
