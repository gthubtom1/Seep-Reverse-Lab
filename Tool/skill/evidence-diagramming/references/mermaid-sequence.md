<!-- Legacy attribution: mermaid-js/mermaid develop; legacy header states MIT. Modified: stable syntax excerpt only. -->
# Mermaid 时序图基础

```mermaid
sequenceDiagram
  actor User
  participant API
  participant DB
  User->>API: Test request
  alt allowed
    API->>DB: Read synthetic object
    DB-->>API: Result
    API-->>User: Accepted
  else denied
    API-->>User: Denied; no write
  end
```

声明参与者后再画消息，alt/else/end 表条件，loop 表重复，par/and/end 表并行。消息顺序来自证据时间和协议，不把未知并行强排先后；说明时钟偏差。数据库用 participant 标签，特殊新语法需当前版本验证。

来源：https://mermaid.js.org/syntax/sequenceDiagram.html ，https://github.com/mermaid-js/mermaid 。
