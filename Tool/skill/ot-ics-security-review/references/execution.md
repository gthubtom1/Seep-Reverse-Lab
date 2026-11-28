# 工业协议只读判读与分区证据

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
tshark -n -r exports/ot.pcap -q -z io,phs
# 字段名先从当前解析器查证
tshark -G fields | rg 'modbus.func_code|mbtcp.trans_id'
tshark -n -r exports/ot.pcap -Y 'modbus' -T fields -e frame.number -e frame.time_epoch -e ip.src -e ip.dst -e modbus.func_code
```

仅解析已有抓包，不使用 `-i` 实时接口。Modbus 03/04 常见读取，05/06/15/16 常见写入；功能码含义需结合设备协议/异常响应和厂商实现，不构造报文发送。端口 502/102/44818/20000 仅作为定位线索，不单独判定厂商/型号。

资产表字段：区、设备、角色、固件、过程功能、发起方、目的方、协议、正常读写类别、时间段、配置/帧证据、负责人。SIS 通路、远程维护与 IT/OT DMZ 单列，跨区白名单与实际会话逐项对照。

维护验证任务卡需要厂商确认方法、现场观察人、单次上限、过程健康指标和停止触点。修复验收不仅看端口关闭，还看工程访问、历史采集、报警和生产过程功能。无法现场验证的部分保持“配置支持、运行待验”。
