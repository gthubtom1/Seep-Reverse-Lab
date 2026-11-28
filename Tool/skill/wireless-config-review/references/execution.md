# RSN、EAP 与访客隔离证据

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
# 离线抓包，只筛已有管理帧；字段随 tshark 版本核对
tshark -n -r exports/wifi.pcapng -Y 'wlan.fc.type_subtype == 8' -T fields -e frame.number -e wlan.bssid -e wlan.ssid
tshark -G fields | rg 'wlan.rsn|eap.type'
```

Beacon 广告与 Association 协商分别保存，标实际 AKM/套件及 PMF capable/required；不能从 WPA3 配置名称推定所有终端已经使用 WPA3。无线客户端 MAC 对外脱敏，原件受限保存。

| 验证 | 预期 | 证据 |
|---|---|---|
| 正确证书的实验 802.1X | 正常连接 | 终端与 RADIUS 成功 |
| 错误服务器名/不受信证书 | 终端拒绝 | 终端失败理由 |
| 访客访问内部测试服务 | 拒绝 | 防火墙/服务日志 |
| 访客正常 DNS/门户 | 正常 | 请求与业务结果 |

测试只在已批准实验 AP/测试终端，不使用假 AP 捕获账号。异常同名 SSID 应核控制器资产、BSSID、频道、位置与变更记录；无线覆盖与邻网干扰会造成丢包，不能从未观察到握手推定未认证。
