<!-- Legacy attribution: yaklang/hack-skills @ 6fbf0bc8d5c71830d62543a308d8744606c43d7c; legacy header states MIT, license text not independently checked. Modified: offline statistics/filtering only. -->
# 离线 PCAP 协议与会话节选

```bash
tshark -n -r capture.pcap -q -z io,phs
tshark -n -r capture.pcap -q -z conv,tcp
tshark -n -r capture.pcap -Y 'dns' -T fields -e frame.number -e frame.time_epoch -e dns.qry.name
tshark -n -r capture.pcap -Y 'tcp.stream == 0' -T fields -e frame.number -e ip.src -e ip.dst -e tcp.len
```

先协议分布、再会话、再回原帧，保留采集点、方向、截断/缺帧限制；stream ID 只对该原件有效。加密正文缺合法密钥则仅解释元数据，不提取凭据。DNS 长标签/固定周期都是线索，需排除正常代理/更新/监控。

来源：https://www.wireshark.org/docs/man-pages/tshark.html ，https://github.com/yaklang/hack-skills 。
