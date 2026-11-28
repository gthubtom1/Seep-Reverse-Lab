---
title: "DEX 容器核对：表边界与偏移基准"
description: "用 AOSP 格式区分逻辑 DEX、物理容器和反编译视图的缺口。"
sources:
  - https://source.android.google.cn/docs/core/runtime/dex-format?hl=en
  - https://github.com/skylot/jadx/blob/master/README.md
---

# DEX 容器核对：表边界与偏移基准

**适用**：只读复查自有构件的 DEX 元数据；遇到索引异常或某类在展示中消失，先排查版本与地址基准。

## 核对步骤

1. **记录表头坐标**：记录 `magic`、版本、`header_size`、`endian_tag` 和 `file_size`。版本 `041` 中，`file_size` 指当前逻辑 DEX 的长度，条目偏移却相对物理容器起点；同时核对 `container_size`、`header_offset`。较早版本不套用这套坐标；AOSP 快照将 `041` 标为实验性支持。
2. **沿索引追一条证据**：选一个无害的类型名，先验证类型索引和 `descriptor_idx` 在各自表内，再读字符串偏移并检查物理范围；记录引用的逻辑头和字节区间。`041` 的后方共享数据可能超出当前逻辑段，不能因此直接判错；反向引用到更早数据不符合该版本约束。
3. **分开表示和语义**：字符串的前缀是 `uleb128` 表示的 UTF-16 码元数，不是 MUTF-8 字节数。解码器报错或 JADX 没显示内容时，记录失败阶段和坐标，只报告已闭合的索引链。

**失败信号**：版本不支持、`map_off` 越界、表头和 map 计数冲突、长度前缀未结束、地址基准无法解释。停止引用下游字段。

**交付**：`物理容器摘要 | 逻辑头偏移 | 表/索引 | 物理区间 | 解析状态`。
