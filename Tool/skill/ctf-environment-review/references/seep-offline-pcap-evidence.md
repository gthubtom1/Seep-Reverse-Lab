---
name: seep-offline-pcap-evidence
description: 对已有抓包做离线显示筛选、会话定位和可回查的证据记录。
scope: 已存抓包的只读取证
sources:
  - "https://www.wireshark.org/docs/wsug_html_chunked/ChWorkBuildDisplayFilterSection.html"
  - "https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html"
---

# 离线 PCAP：筛选、会话与证据定位

**输入**：已保存的 PCAP/PCAPNG。原件只读并记录 SHA-256、采集点、抓包时段和时间来源；在隔离环境读副本，关闭自动网络名称解析，不启动实时抓包。

1. **先记录全量视图，再应用显示筛选。** 从协议或字段存在性定位，如 `tcp`；显示筛选只影响视图，保留表达式、工具版本、原始与命中帧数。用包详情核对字段类型，避免把解析不到协议当作没有该流量。
2. **按会话回到帧。** 选已观察的会话包，用 Follow Stream 查看重组。记录协议、端点、流索引、方向与原始帧号；HTTP/2 等多路复用场景也要记子流 ID。只有重组结果时保留「派生视图」标记，核对乱序、重传、截断或缺帧。
3. **保存最小证据。** 输出只留重现结论所需字段；记录脱敏前后的证据引用和导出哈希。加密、丢包及截断应明确限制；看不到正文时仅报告可见元数据。

**失败信号**：筛选结果当成全部抓包、索引脱离原始文件复用、会话方向倒置、缺帧条件下给出完整重组结论。归档 `文件哈希 / 筛选表达式 / 原帧与时间 / 会话 / 限制`。

来源：[Wireshark 显示筛选语法](https://www.wireshark.org/docs/wsug_html_chunked/ChWorkBuildDisplayFilterSection.html) · [Wireshark 跟踪协议会话](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
