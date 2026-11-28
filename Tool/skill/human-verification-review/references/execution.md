# 坐标与票据的本地验证

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
python scripts/coordinate_check.py --natural-width 600 --display-width 300 --image-x 200 --left 20 --dpr 2
```

示例预期 image_x=200 对应 local_css_x=100、viewport_css_x=120、viewport_physical_x=240。不执行点击，不求解第三方题面；CSS transform/裁剪/旋转与滑块起点需应用自行建模，DPR 不能重复乘。

事件表：`challenge_hash / pointer_id / event_type / target / t_basis / t / x / y / viewport / dpr / canceled`。down 到 up 的目标和坐标基准需一致，pointercancel 是独立状态；合并事件和预测点不等于真实硬件采样。

票据对照使用独立票据：新鲜一次、未消费过但已过期、已成功消费后的第二次、错误 action/session/hostname；保留服务端校验与业务写入结果两栏。reCAPTCHA 文档的两分钟与一次性只适用该接口，不推广全部厂商。

图像识别属于可选本地样本测量，需给标注误差/样本数/算法版本；不迁入拟人轨迹生成、环境伪装或第三方代过链。旧文按现象直接定性过程/环境失败的断言已改为待查假设。
