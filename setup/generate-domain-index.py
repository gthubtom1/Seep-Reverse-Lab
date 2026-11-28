#!/usr/bin/env python3
"""Generate human-readable routing indexes and the legacy routing.json view.

The only editable registry is Tool/prompts/runtime/domain-catalog.json.
This generator does not install skills or infer tool availability.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / 'Tool/prompts/runtime/domain-catalog.json'


def artifacts(root: Path = ROOT) -> dict[Path, str]:
    catalog = json.loads((root / 'Tool/prompts/runtime/domain-catalog.json').read_text(encoding='utf-8'))
    domains = catalog['domains']
    lines = [
        '# 领域入口与旧版路由对照', '',
        '> 由 `setup/generate-domain-index.py` 从 `Tool/prompts/runtime/domain-catalog.json` 生成。',
        '> 路由、输入转换和索引共用此目录；修改领域配置后重新生成，勿手改此表。', '',
        '旧领域资料来源为 `SEEP-Workbench@2d84c02`；当前原版基线为 `Seep-Reverse-Lab@811371a`。',
        '每个新增技能的实际迁入文件与改编说明见其 `PROVENANCE.md`；工具可用性需在运行时探测。', '',
        '| 路由 | 领域 | 本地技能与下游入口 | 来源 |',
        '|---|---|---|---|',
    ]
    for d in domains:
        source = d.get('source', 'original')
        lines.append(f"| {d['id']} | {d['title']} | [{d['name']}](../skill/{d['skill']}/SKILL.md) | `{source}` |")
    lines += ['', 'R46 与 R47 共用一个技能入口，分别保留证据驱动重建和实现交付两条下游路线。',
              'R17 提供本地二进制实验与内存错误分析；R18 提供端点观测和检测验证。具体范围见技能正文。', '',
              '命令行路由：`node Tool/scripts/domain-route.cjs --hint "分析 Kubernetes RBAC" --json`。',
              'Pi 可显式使用 `/skill:<技能名>`；DSH 通过现有技能发现机制读取同一技能目录。', '']
    guide = [
        '# 多领域判型与按需加载', '',
        '> 由领域目录生成。总控只选择下一步，不预先加载所有技能正文。', '',
        '## 执行顺序', '',
        '1. 从用户原始要求提取目标、动作、输入和交付物；沿用会话中已经明确的范围。',
        '2. 先选择领域。逆向再判断平台；云审计判断账号和集群；取证判断证据类型；重建判断规格与验收输入。',
        '3. 按宿主公布的技能路径读取命中的 `SKILL.md`，再按其索引读取所需参考或运行工具。',
        '4. 已显式选定专业技能时不重复总控步骤。复合任务保留多个候选，按输入输出依赖串联。',
        '5. 本机程序按需核对路径、版本与权限，补充工具先查智能体根目录 `tools.json`；MCP 以宿主实际暴露的工具和 schema 为准；确实缺少步骤所需能力时标明 DEGRADED 并选择可用路线。',
        '6. 用领域验收结果交付；识别到安全缺陷后再选择有证据支持的分类，禁止统一强标 CWE-602。', '',
        '## 领域索引', '',
        '以下名称通过宿主的原生技能发现定位。Pi 会将 safe-skills 展平安装，不拼接旧版目录。', '',
        '| 路由 | 领域 | 技能名 |', '|---|---|---|',
    ]
    guide += [f"| {d['id']} | {d['title']} | `{d['name']}` |" for d in domains]
    guide += ['', '## 工具与资料边界', '',
              '技能中的 `references/`、`scripts/` 以所在技能目录为基准；安装时完整复制。',
              '仓库中的 `Tool/scripts/domain-route.cjs` 使用与 Pi / DSH 转换相同的判型器；',
              '`master-route.ps1` 是兼容入口，输出 `route-scope.md` 供现有 case-init 使用。',
              '关键词路由提供候选，遇到歧义时结合实际文件和用户意图判断；低置信度不等于任务已分析。',
              '知识库通过现有 seep_kb_search / seep_kb_read 检索，领域方法优先看当前技能参考索引。', '',
              '## 分类使用', '',
              'CWE 描述弱点根因，CVE 标识已公开漏洞，ATT&CK 描述行为；三者不可互相替代。',
              'CIS 等配置基线、协议约束、证据完整性和规格验收各有自己的评价对象。',
              '任务规范化只改善表达，不宣称测试已经授权、漏洞已经成立或工具已经安装。', '']
    legacy = catalog.get('legacyInventory', {})
    inventory = legacy.get('skills', [])
    coverage = [
        '# 旧二开技能覆盖清单', '',
        '> 由 canonical catalog 的 `legacyInventory` 自动生成。', '',
        f"源提交：`{legacy.get('sourceCommit', 'unknown')}`。逐项覆盖旧库的 {len(inventory)} 个技能目录，映射至当前 {len({item['skill'] for item in inventory})} 个不同技能。",
        '旧根路由器由原版 softseep 承接；reconstruction 与 Craft 共用双路线重建技能。',
        '这里记录能力入口映射与旧入口摘要；迁入的具体方法、参考、脚本和限制以各域 PROVENANCE 为准。保留原版核心时不声称逐字复制旧二开文件。', '',
        '| 旧技能目录 | 当前技能 | 路由 | 迁移方式 | 旧 SKILL.md SHA-256 |',
        '|---|---|---|---|---|',
    ]
    for item in inventory:
        coverage.append(f"| `{item['source']}` | [{item['skill']}](../skill/{item['skill']}/SKILL.md) | {', '.join(item['routes'])} | {item['mode']} | `{item['sourceSkillSha256']}` |")
    coverage += ['', '本机工具库存保留为 `local-tools` 独立入口，与原工具注册表、解析器及领域工具检查互补。库存不会随仓库分发，未启动的软件不标为已实测。', '']
    compatibility = {
        'schemaVersion': '1.0',
        'generatedFrom': 'Tool/prompts/runtime/domain-catalog.json',
        'meta': {'description': 'Generated legacy view; use domain-route.cjs for shared routing.',
                 'fallbackId': catalog['fallbackId']},
        'routes': {d['id']: {'label': d['title'], 'skill': f"{d['skill']}/SKILL.md",
                              'keywords': d.get('matchRules', [])} for d in domains},
        'priority': catalog['priority'],
    }
    return {
        root / 'Tool/docs/DOMAIN-ENTRIES.md': '\n'.join(lines),
        root / 'Tool/docs/SOURCE-COVERAGE.md': '\n'.join(coverage),
        root / 'Tool/skill/softseep/references/domain-routing.md': '\n'.join(guide),
        root / 'Tool/scripts/routing.json': json.dumps(compatibility, ensure_ascii=False, indent=2) + '\n',
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    bad = []
    for path, content in artifacts().items():
        if args.check:
            if not path.is_file() or path.read_text(encoding='utf-8-sig') != content:
                bad.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf-8', newline='\n')
    if bad:
        print('FAIL: regenerate domain indexes: ' + ', '.join(bad))
        return 1
    print('OK: domain indexes ' + ('match catalog' if args.check else 'generated'))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
