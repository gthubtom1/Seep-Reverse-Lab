# 修复与发布验收

先保存原最小输入、崩溃/core 和精确构建。源码修复应在敏感操作之前保证容量/生命周期，不改测试预期掩盖错误，不用静音 sanitizer 代替修复。

对同一输入/依赖分别测试 before/after，检查诊断、退出、输出和副作用；追加合法边界、错误/取消、重复调用和相邻入口。harness 要每轮重置状态和外部资源，避免上轮残留影响后续结果。

MSVC /GS、CFG，ELF NX/PIE/RELRO/Fortify 是加固层。按每个发布模块核编译/链接选项和产物，而非只见一个 Cookie/Guard 标志就覆盖整包；加固不能替代源码修复。

交付精确输入/构建、原错误、补丁 diff、测试矩阵与残留风险。诊断版和发布版分别记录，不把一次退出 0 当全部行为通过；缺工具/符号/运行条件逐项 DEGRADED。

来源线索：https://clang.llvm.org/docs/AddressSanitizer.html 、https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html 、https://learn.microsoft.com/en-us/windows/win32/secbp/control-flow-guard
