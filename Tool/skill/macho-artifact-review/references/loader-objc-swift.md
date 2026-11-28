# 切片、装载与语言元数据

FAT 每切片记录 offset/size/CPU，与 `lipo -info`、`otool -hv/-l/-L` 交叉核对；load command 大小、segment fileoff/filesize 与 VM 范围须有界。一个文件的 file offset、preferred VA 与运行时 VA 不可混用。

`runtimeVA = preferredVA + slide`；file offset 仅在相应 segment 的文件覆盖区内换算，__PAGEZERO/zerofill 没有对应文件字节。加载依赖按 @rpath、@loader_path、@executable_path 的实际加载上下文解释。

ObjC 查 __objc_classlist/selector refs、类/父类/元类方法及 category；`objc_msgSend` 的接收者和 selector 决定动态目标。Swift 保留原 mangled 符号，demangle 后结合 __swift5_*、泛型特化、协议 witness 与 async 状态机，不能只凭显示名合并。

签名用 `codesign -dv --verbose=4 <app>` 与按本机版本可用的验证命令分别记录；display 只读签名声明，不是验证通过。离线缺票据/系统策略时保持策略未知。

来源线索：https://github.com/apple-oss-distributions/xnu/blob/main/EXTERNAL_HEADERS/mach-o/loader.h 、https://github.com/apple-oss-distributions/objc4
