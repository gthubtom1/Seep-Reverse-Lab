# Rehosting 与解析器测试

从静态依赖图选择最小边界：纯解析函数→用户态 ELF→全系统→必要外设。记录 CPU/端序、加载基址、内核/解释器/库摘要、文件系统初态。用户态 QEMU 翻译 syscall，仍依赖宿主内核；`-L` 只影响解释器前缀。

对每个 nvram/file/ioctl 替身保存原失败、候选返回、依据及受影响分支。缺真实值时做缺失/候选/冲突对照，结论限定在替身环境。不要用所有未知键返回空串来宣称服务等价。

启动任务须使用实际隔离环境、快照、无外网和明确资源/时间上限；核 TAP/桥接/宿主路由效果。仅在设备交互已允许时使用 Firmadyne/FAT；不复制历史默认口令和数据库搭建步骤。

## Fuzz 与根因

有源码时针对入口构建 AFL++/libFuzzer+ASan/UBSan harness，明确文件/内存/流式输入契约和长度上限，准备合法与截断种子。只有 binary 时选本机架构支持的 QEMU fuzz 后端；不要把两层 QEMU 机械套在一起。

每次输入重置状态，限制循环/分配/输出；保存最小输入、工具/构建/库身份和首次非法访问。按 fault PC/调用栈/不变量去重；先修源码的容量/生命周期，再用原崩溃和正常业务回归。禁止把超时或 NVRAM 缺值造成的崩溃当目标漏洞。

来源线索：https://www.qemu.org/docs/master/user/main.html 、https://github.com/firmadyne/firmadyne 、https://github.com/AFLplusplus/AFLplusplus
