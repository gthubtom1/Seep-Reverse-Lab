# 帧模型与解析边界

从传输流到应用帧要记录两层坐标：PCAP frame/stream 与重组后 offset。TCP 分段不是消息边界；UDP 一个报文也可能有多记录/分片。重传、gap、方向混合须由重组器显式处理。

对长度字段试大小端和含头/不含头假设，用多消息验证。解析前检查剩余头长，再验证声明长度不超过剩余量及上限；循环必须前进，未知 opcode 保留 bytes，不向后扫描伪造成功。

教学格式：`>IHI` 即 4 字节 magic、2 字节 body 长、4 字节 type，共 10 字节头；实际协议未必如此。使用 [parse_frames.py](../scripts/parse_frames.py)：

```text
python scripts/parse_frames.py --hex 534545500002000000014f4b
```

预期一帧 magic `SEEP`，type=1，body=4f4b，区间 `[0,12)`；去掉最后一字节必须拒绝。脚本不做 TCP 重组、解密或网络操作。真实协议按证据修改 schema 和测试，不能直接套教学布局。
