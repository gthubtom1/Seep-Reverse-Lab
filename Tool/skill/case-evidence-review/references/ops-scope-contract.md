# 本地案件范围字段

scope 记录对象、活动、网络边界、授权依据及限制；它不是凭空生成授权的按钮。字段和可运行审阅器兼容格式见 [case-format.md](case-format.md)。

已有用户授权记录即可引用，不要求重走全局初始化器。offline 至少列一个实际可读本地文件，普通域名字符串不能充当样本。auth/in_scope/network_profile/signoff 四个区和权威字段唯一，CRLF/LF 均可。

审阅器可在未 ready 的案件上只读运行并报告，但不允许其结果扩大目标活动。缺资料保持 pending/unknown，不能修改成 granted 来满足检查。
