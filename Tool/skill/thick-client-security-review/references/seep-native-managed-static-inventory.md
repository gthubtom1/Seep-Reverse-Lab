---
name: seep-native-managed-static-inventory
description: 区分原生 PE、托管程序集与混合制品，交叉核对组件清单和静态依赖。
scope: 只读静态制品审阅
sources:
  - "https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GettingStarted.md"
  - "https://ghidra.re/ghidra_docs/GhidraClass/Beginner/Introduction_to_Ghidra_Student_Guide.html"
  - "https://github.com/icsharpcode/ILSpy/blob/master/README.md"
  - "https://github.com/lucasg/Dependencies/blob/master/README.md"
---

# 原生 / 托管静态清点

**先选解析视图。** 从文件头与 CLR 目录判断工具适用性，不凭扩展名分类。对混合组件分别记录原生入口、程序集元数据和交叉边界；不执行文件，也不以反编译结果代替构建清单。

| 视图 | 核查项 | 证据定位 |
|---|---|---|
| 原生 PE | Ghidra 导入后核对架构、地址空间、节、入口、导入和导出；记录自动分析器配置与日志 | 模块哈希、节、RVA、交叉引用 |
| .NET 程序集 | 用 ILSpy 列程序集引用、版本、目标框架、资源及 P/Invoke 声明；按需把 IL 与反编译视图并列核对 | 程序集哈希、类型/方法、元数据标记 |
| 依赖解析 | 比较直接导入、转发和延迟加载；记录解析主机位宽、系统版本和 API Set 映射 | 导入表项、解析路径、目录清单 |

**失败信号**：架构识别与发行清单不符；缺失依赖只在某分析宿主出现；伪代码跨不同入口给出矛盾类型。回到文件元数据和原始视图，把未解析项单列。

**边界**：静态看到导入不等于发生了加载；Dependencies 不覆盖应用动态加载，反射、插件和运行期加载结论需另有已留存的运行证据。反编译文本仅供审阅，不视作原始源码。

来源：[Ghidra 官方入门](https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GettingStarted.md) · [Ghidra 静态分析课程](https://ghidra.re/ghidra_docs/GhidraClass/Beginner/Introduction_to_Ghidra_Student_Guide.html) · [ILSpy 项目文档](https://github.com/icsharpcode/ILSpy/blob/master/README.md) · [Dependencies 能力与限制](https://github.com/lucasg/Dependencies/blob/master/README.md)
