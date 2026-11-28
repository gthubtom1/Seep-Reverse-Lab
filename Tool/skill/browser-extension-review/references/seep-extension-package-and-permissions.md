---
name: seep-extension-package-and-permissions
description: 从离线扩展包建立文件、入口和权限清单，并核对最小授权。
scope: 只读扩展包与 manifest 审查
sources:
  - "https://github.com/mdn/webextensions-examples/blob/main/README.md"
  - "https://github.com/mdn/webextensions-examples/blob/main/borderify/README.md"
  - "https://github.com/mdn/webextensions-examples/blob/main/borderify/manifest.json"
  - "https://github.com/mdn/webextensions-examples/blob/main/borderify/borderify.js"
  - "https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions"
---

# 扩展包与权限清单

**先读包，不安装。** 记录来源、SHA-256、扩展 ID、版本、Manifest 版本和目标浏览器；仅用受限静态查看器读取副本，不让包内脚本参与解析。列出 `manifest.json` 引用的页面、后台、内容脚本及资源；核对路径存在、大小写正确，按版本做清单差异。

1. **声明与已授予分列。** 把 `permissions`、`host_permissions`、可选权限和 `content_scripts.matches` 分开记。每项写清调用点、页面/域范围、是否需要实际同意及撤销后行为。静态权限是声明，不代表已经授予或执行；有已批准的设置导出时再对照实际状态。
2. **以 Borderify 校准读法。** 本地 MDN 示例的 MV3 manifest 将 `borderify.js` 声明给 `*://*.mozilla.org/*`；脚本仅设置 `document.body` 的边框。目标浏览器仍有受限页面，例如文档中的 `addons.mozilla.org`。匹配声明不是「处处执行」的证明，也无需实际加载来读清边界。
3. **按功能收窄。** 域、API 与文件/隐身访问分别审查；优先保留必需域与按需可选权限。给新增权限指定所有者和用途，不用商店说明替代源码证据。

**失败信号**：入口文件缺失、增量包出现无业务理由的广泛域或权限、把 Firefox 专有字段直接当成 Chrome 行为。按 `字段/声明位置/调用点/范围/证据/处置` 出表。

来源：[MDN 扩展示例索引](https://github.com/mdn/webextensions-examples/blob/main/README.md) · [Borderify 说明](https://github.com/mdn/webextensions-examples/blob/main/borderify/README.md) · [示例 manifest](https://github.com/mdn/webextensions-examples/blob/main/borderify/manifest.json) · [示例脚本](https://github.com/mdn/webextensions-examples/blob/main/borderify/borderify.js) · [Chrome 权限声明](https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions)
