---
title: "Protobuf 线格式：字节证据与 schema 假设"
description: "在无害本地夹具上核对 tag、长度和重复项，并注明语义来源。"
sources:
  - https://github.com/protocolbuffers/protocolbuffers.github.io/blob/main/content/programming-guides/encoding.md
  - https://github.com/protocolbuffers/protoscope/blob/main/README.md
  - https://github.com/protocolbuffers/protoscope/blob/main/testdata/message-fields.pb.golden
  - https://github.com/kaitai-io/kaitai_struct_formats/blob/master/serialization/google_protobuf.ksy
---

# Protobuf 线格式：字节证据与 schema 假设

**适用**：已知消息边界的离线字节夹具。仅解释格式，不推定业务字段名或连接服务。

## 核对步骤

1. **分解 tag**：以自建的 `08 96 01 12 02 4f 4b` 为例。`08` 的字段号是 1、wire type 是 0，接下来的 varint 为 150；`12` 的字段号是 2、wire type 是 2，其后 `02` 指两字节 `4f 4b`。分别记录区间 `[0,3)`、`[3,7)`。
2. **分开观察与解释**：150 是原始 varint 值；是否采用 ZigZag 由 schema 决定。`4f 4b` 可显示为 `OK`，但不是字符串类型的证据。LEN 也可承载 bytes、嵌套消息或 packed 数值。保留同一字段号的出现次序，再由 schema 判断是否重复、合并或取末值。
3. **核对另一视图**：对照 Protoscope 的有 schema 黄金文本及无 schema 展示；前者注释有类型信息，后者的启发式猜测不入事实列。Kaitai 示例可用作常见 wire type 的边界对照，其分支没有实现 group 的完整成对解析，不把示例当完整规范。

**失败信号**：varint 未结束、非法字段号或 wire type、长度超出消息界限、两种视图边界不一致。停在该偏移，不从后续字节猜字段。

**交付**：`区间 | 字段号/出现次序 | wire type | 原始值 | schema 解释或未知`。
