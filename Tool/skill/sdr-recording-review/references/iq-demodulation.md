# IQ 到符号：可复算处理链

输入记录 `sha256/format/endianness/IQ order/sample_rate/center_frequency/gain/time/clock`。cf32le 是交错 little-endian float32 I,Q，每复样本 8 字节；u8 IQ、s16 IQ 和 WAV 不是同一格式。文件长度不整除记录宽度应拒绝或明确尾部缺口。

先用 [iq_stats.py](../scripts/iq_stats.py) 对 cf32le 做样本数、均值/DC、功率和峰值检查：

```text
python scripts/iq_stats.py capture.cf32 --sample-rate 1000000
```

该脚本无 FFT/解调，峰值只反映文件数值，float 格式不假定满量程，不能据 `abs>1` 直接宣称 ADC 削波。NaN/Inf 和半个样本必须拒绝。

频谱/瀑布选择窗长和重叠；给频率分辨率 `Fs/N` 与时间分辨率，避免窗造成的伪峰。先识别 burst/带宽/频偏，再为 OOK（幅度）、FSK（相位差/频差）或 PSK（相位+载波恢复）选候选解调。

频移→抗混叠滤波→重采样→符号定时→阈值/判决分别留参数和中间摘要；降采样前要滤波，不能直接丢点。符号率从脉宽/周期估计后跨多 burst 验证，Manchester/differential 编码要在合适层解。

源方法来自旧 radio-sdr 的“识别→解调→协议”链，本页补足离线流程；外部工具文档仅作待核线索：https://www.gnuradio.org/doc/doxygen/ 、https://github.com/jopohl/urh 、https://github.com/miek/inspectrum
