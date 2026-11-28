# Pi 默认插件与名称展示

## 默认清单

唯一安装默认清单是 [`setup/pi-packages.json`](../setup/pi-packages.json)。Windows 的 `install-pi.ps1` 与 Bash 的 `install.sh` 都调用 `pi-packages.py` 保留式合并；Windows/Bash 更新入口再调用各自安装器，没有另一份安装清单。原版序号保持如下：

| 原序号 | 完整插件标识 | 后续默认加入 |
|---|---|---|
| 1 | `npm:pi-open-tui` | 取消 |
| 2 | `npm:pi-web-access` | 取消 |
| 3 | `npm:@juicesharp/rpiv-todo` | 保留 |
| 4 | `npm:@narumitw/pi-btw` | 保留 |
| 5 | `npm:@narumitw/pi-plan-mode` | 保留 |
| 6 | `npm:@narumitw/pi-usage` | 取消 |
| 7 | `npm:pi-mcp-extension` | 保留 |
| 8 | `npm:@smoose/pi-themes` | 取消 |
| 9 | `npm:pi-tool-display` | 保留 |
| 10 | `npm:@juicesharp/rpiv-ask-user-question` | 取消 |
| 11 | `npm:pi-playwright` | 保留 |
| 12 | `npm:pi-goal-x` | 保留 |

首次部署只按上述顺序加入 7 项。更新只补缺失包：原来的 5 个已取消默认包、额外插件、本地路径插件和其他 settings 字段全部保留。字符串形式的固定版本和对象形式的 `source`、资源过滤、未知字段保持原样，已有同一 npm 包的固定版本不会再被追加为无版本的第二项。现有项目/全局加载身份仍由 Pi 按其原生规则处理。

`-SkipPackages` / `--skip-packages` 仅跳过扩展安装/更新命令，仍同步默认配置。卸载器内的 12 项是历史兼容表，只有显式运行卸载器才会使用，不作为当前安装默认表；本次更新不执行卸载器。

## 名称实际由哪里决定

核对宿主：`@agegr/pi-web` 0.19.0，Pi 1.6.1。对应上游版本为 [`v0.19.0`](https://github.com/agegr/pi-web/tree/v0.19.0)，提交 `7b77aa1a01a74597280dd5bbc9221195411bddf4`。

- `components/PluginsConfig.tsx`：列表 `ConfigSidebarText` 直接使用 `pkg.source`，详情也展示该来源；`packageKey()` 和安装/更新请求按 `scope + source` 标识包。
- `app/api/plugins/route.ts`：返回原始 `source`，另从已安装包 manifest 读取 `packageName`；没有独立的显示别名配置字段。
- Pi 的 `settings.json` 包对象支持 `source` 和资源过滤；不能靠添加未经支持的别名字段改变此列表。

`npm:`、`@scope/` 与本地路径都是合法来源格式，原来的显示不代表安装错误。此优化只作用于 Pi Web 插件列表，不改 Pi TUI、npm 包名、插件 manifest、settings、提示词或后端操作。

## 显示规则

| 来源 / 元数据 | 列表显示 |
|---|---|
| `npm:pi-open-tui` | `pi-open-tui` |
| `npm:@juicesharp/rpiv-todo` | `rpiv-todo` |
| `npm:@narumitw/pi-btw@1.2.3` | `pi-btw` |
| 本地目录、入口脚本 | 优先包名，否则用目录或入口文件名 |
| 不同作者均提供 `plugin` | `plugin (@alice)`、`plugin (@bob)` |
| 作者信息仍不能区分 | 保留足够的完整来源以区分 |

完整来源在列表悬浮提示和详情中保留。列表短名称绝不作为安装、加载、检查更新或更新的包身份；相关请求仍传完整 `pkg.source`。不同 scope 下的同一来源不因重复展示而被误判为不同作者。

## 可重复部署的显示适配

npm 发布包没有组件源码，所以没有在本机临时改一份源码后宣称已经覆盖其他电脑。本仓库提供 `setup/pi-web-display.py` 和 `setup/pi-web/plugin-display-name.cjs`，对已核验发布产物中的列表渲染做限定适配：

1. 核对宿主包身份、0.19.0 版本与原始页面 JS 的完整 SHA-256。
2. 只修改列表文本和悬浮提示表达式；详情与操作逻辑保持完整来源。
3. 对完整生成 JS 执行 `node --check`，备份引用文件后更新 HTML、RSC 与清单引用。
4. 使用新摘要文件名避免浏览器重复使用旧缓存，保留原 chunk 供已打开的旧客户端使用。
5. 记录部署凭据。重复执行不叠加修改；遇到未知版本、摘要不符或部署后人工改动时保留现状并明确报告。恢复前也比较摘要。

Windows/Bash 安装器默认自动探测 `pi-web` 并尝试适配；没有 Pi Web 时跳过。未知版本跳过显示适配，不阻断核心 Pi 配置，也不宣称该界面已经优化。非标准安装目录可设置 `SEEP_PI_WEB_ROOT`。这不是额外的第 8 个 Pi 插件。

显式执行：

```bash
# 先核对，不写宿主
python setup/pi-web-display.py --host-root <pi-web-package-root>
# 应用，并生成备份与凭据
python setup/pi-web-display.py --host-root <pi-web-package-root> --apply
# 恢复原引用；旧/新 chunk 保留以兼容尚未关闭的浏览器客户端
python setup/pi-web-display.py --host-root <pi-web-package-root> --restore
```

`-SkipHostUi`（Bash：`--skip-host-ui`）跳过宿主界面适配。部署后完全重启 Pi Web 服务并重新打开页面。只重启 Agent 会话不会重载 Pi Web 服务的页面清单。宿主后续升级可能覆盖适配，新版本必须重新核验，不能把当前版本支持视为对所有未来版本的承诺。

## 验证

```bash
python setup/test_pi_packages.py
python setup/test_install_preservation.py
node --test setup/test_plugin_display_name.mjs
python setup/test_pi_web_display.py
```

隔离安装测试运行实际 Windows/Bash 安装器，验证新配置仅 7 项、旧的 12 项和额外 5 个本地插件均保留，并保留其他字段。另验证固定版本和对象过滤不被覆盖。

界面集成使用复制出的 Pi Web 发布产物启动独立预览，按实际组件操作并核对短名、完整悬浮提示、详情和已加载状态。`test_plugin_display_ui.mjs` 可通过 Playwright CLI 的 `run-code --filename` 在已打开插件页的独立预览运行；它拦截所有被测试的安装/更新请求，仅验证完整来源参数，不实际安装或更新包。测试夹具使用中文界面。
