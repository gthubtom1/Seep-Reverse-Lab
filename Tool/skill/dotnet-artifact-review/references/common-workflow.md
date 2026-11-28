# IL 与状态机分析

以模块 SHA/MVID + MethodDef token + IL offset 定位，保留同版依赖。先读 `<Module>..cctor`、入口和资源解压路径，再由敏感 API/字符串 xref 回到业务函数。反编译 C# 帮定位，关键结论回 IL/异常表核对。

## 状态与类型

async/iterator 常由 MoveNext、状态字段、awaiter/当前值和完成回调组成。画出 state→条件→下一 state→副作用，异常 catch/finally 作为边保留。反编译器重建的 async 语法可能隐藏原分支。

解析资源和解密器时记录输入常量、方法体、位宽、编码及输出。优先重写已理解的纯变换并对多向量核对；反射 Assembly.Load/MethodInfo.Invoke 或 de4dot 的动态解串模式可能执行目标及初始化器，不能当只读解析。

## 修改和验证

源代码可用时修源码；IL 变更核每条指令消费/产生的栈、返回类型、分支距离、EH 边界和 metadata 引用。不要把 `call` 随意换 `ldc.i4.1`：原调用参数可能仍留在栈上。保存工作副本，并检查强名称/Authenticode/依赖绑定是否需测试重签。

交付原/clean/fixed 三份摘要、映射和 IL diff；正常、异常、取消和重复调用按功能需要验证。IL 正确不等于业务修复完整。
