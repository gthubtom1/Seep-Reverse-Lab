# 从崩溃到首次错误

承接旧 pwn-chain 的环境固定、保护识别、调试/输入稳定化，交付目标改为本地诊断、修复与测试，不迁入 ROP/shellcode/堆喷或内核提权载荷。

固定文件/库 SHA、架构/ABI、编译器/flags、输入 bytes 和启动参数。系统 libc 与题目附 libc 不同会影响复现，但不为稳定触发自动替换宿主系统库。

本地具备运行许可时在一次性测试环境以 GDB/LLDB/WinDbg 复现，记录信号/异常码、fault PC、访问地址/宽度、线程、栈和模块映射。地址用 module+RVA 关联符号，ASLR 每次基址可不同。core/minidump 缺页或符号不配对明确记缺口。

有源码构建诊断版示例（模板，按实际编译器支持执行）：

```text
clang -g -O1 -fno-omit-frame-pointer -fsanitize=address,undefined test.c -o test-asan
```

ASan 优先记录第一次非法访问、分配/释放栈；UBSan 说明检查组/recover/trap。普通 undefined 组不覆盖所有无符号溢出/转换；sanitizer 与发布行为也可能不同。

输入最小化保持同一错误栈和不变量，设置超时/内存/次数上限；超时、OOM、assert 与内存损坏分开。稳定性用有限重复次数与成功/失败统计，不无限循环。没有程序运行条件就从已有报告与原始代码建因果候选，不假称复现。
