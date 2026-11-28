# 解释器边界与编码模型

本页改编旧 DSL SKILL 的分类→常量映射→opcode→表→导出追踪路线，去掉站点特有状态码和固定 opcode 结论。

1. 检查原 bytes 的 magic：`00 61 73 6d` 支持标准 WASM 候选，仍须验证版本/section；纯 JS 可能嵌 WASM，须分层提取。IIFE、压缩代码和大量 switch 也可能只是普通控制流。
2. 识别循环读取什么作为 instruction，PC 如何进展、handler 如何分派、状态保存到哪里。区分 instruction word 与宿主控制流状态值，`state & 31` 不保证就是字节码 opcode。
3. 沿导出注册/工厂返回/函数表到 VM 入口，记录每层参数、bytecode 区间、常量与环境调用；表的名字/索引范围都由目标证据决定。
4. 建 profile：input SHA、entry、word size、endian、opcode/operand masks、sign extension、register/stack/heap、call frame、halt 与异常。每字段附 observed/inferred/unknown 和来源地址。

用 [case_candidates.py](../scripts/case_candidates.py) 可快速列十进制/hex `case` 的文本偏移，但注释/字符串、嵌套 switch 和计算标签都可能误报/漏报。真正提取须 AST scope 或手工对 dispatcher 核对，不以 case 数宣称 handler 数。
