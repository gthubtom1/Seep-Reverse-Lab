<!-- Legacy attribution: mermaid-js/mermaid develop; legacy header states MIT. Modified: stable syntax excerpt only. -->
# Mermaid 流程图基础

```mermaid
flowchart LR
  subgraph Source["Source boundary"]
    A["E-001 source"]
  end
  A -->|"verified join"| B["E-002 index"]
  B -. "hypothesis" .-> C{"Further evidence?"}
```

ID 使用 ASCII，含标点/中文的标签加引号；subgraph 以 end 结束，普通节点标签不要裸用 end。箭头方向、分支和虚线含义写图例。样式用 classDef。高级形状/动画/布局依赖版本，当前本地渲染器未核就使用基础语法，不使用远程字体/图片。

来源：https://mermaid.js.org/syntax/flowchart.html ，https://github.com/mermaid-js/mermaid 。
