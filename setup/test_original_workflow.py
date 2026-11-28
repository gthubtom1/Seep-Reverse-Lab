"""Extensions must remain reachable through the original orchestrator/resources."""
import ast
import json
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parent.parent


class OriginalWorkflowTests(unittest.TestCase):
    def test_original_professional_assets_and_bridges_are_unchanged(self):
        result = subprocess.run(['git', '-C', str(ROOT), 'ls-tree', '-r', '--name-only', '811371a', 'Tool/skill'],
                                capture_output=True, encoding='utf8')
        if result.returncode:
            self.skipTest('Historical baseline is unavailable in this distribution')
        paths = [path for path in result.stdout.splitlines() if path != 'Tool/skill/softseep/SKILL.md']
        self.assertGreater(len(paths), 230)
        for relative in paths:
            with self.subTest(path=relative):
                old = subprocess.check_output(['git', '-C', str(ROOT), 'show', f'811371a:{relative}'])
                current = (ROOT / relative).read_bytes()
                if relative == 'Tool/skill/softseep/references/tooling.md':
                    # This existing addition extends the inventory; preserve
                    # every original reference/script entry around it.
                    current = ''.join(line for line in current.decode('utf8').splitlines(keepends=True)
                                      if not line.startswith('用户自装工具先按需查')).encode('utf8')
                self.assertEqual(current.replace(b'\r\n', b'\n'), old.replace(b'\r\n', b'\n'))

    def test_new_domains_are_real_skill_entries_in_the_existing_index(self):
        catalog = json.loads((ROOT / 'Tool/prompts/runtime/domain-catalog.json').read_text(encoding='utf8'))
        index = (ROOT / 'Tool/skill/softseep/references/domain-routing.md').read_text(encoding='utf8')
        for domain in catalog['domains']:
            self.assertTrue((ROOT / 'Tool/skill' / domain['skill'] / 'SKILL.md').is_file(), domain['id'])
            self.assertIn(f"`{domain['name']}`", index)
        controller = (ROOT / 'Tool/skill/softseep/SKILL.md').read_text(encoding='utf8')
        for entry in ['唯一入口与总调度', 'references/domain-routing.md', 'references/windows-deep.md',
                      '知识库优先于从零手写', 'MCP 优先于手动']:
            self.assertIn(entry, controller)

    def test_host_adapters_do_not_implement_an_extra_skill_dispatcher(self):
        for relative in ['Tool/prompts/extensions/security-audit-interceptor.ts', 'packages/seep-lab/lib/lab-gate.js',
                         'packages/seep-lab/lib/lab-rewrite.js']:
            source = (ROOT / relative).read_text(encoding='utf8')
            for removed in ['skill-loader.cjs', 'loadSkillContext', 'seep:skill-context']:
                self.assertNotIn(removed, source)
        for relative in ['AGENTS.md', 'Tool/prompts/AGENTS.md', 'Tool/prompts/SYSTEM.md']:
            source = (ROOT / relative).read_text(encoding='utf8')
            self.assertIn('softseep', source)
            self.assertNotIn('已知领域直接使用对应专业技能', source)

    def test_original_mcp_signatures_and_knowledge_functions_are_preserved(self):
        relative = 'Tool/mcp/seep_mcp_server.py'
        result = subprocess.run(['git', '-C', str(ROOT), 'show', f'811371a:{relative}'],
                                capture_output=True, encoding='utf8')
        if result.returncode:
            self.skipTest('Historical baseline is unavailable')
        functions = lambda source: {node.name: node for node in ast.parse(source).body
                                    if isinstance(node, ast.FunctionDef) and node.name.startswith('seep_')}
        before = functions(result.stdout)
        current = functions((ROOT / relative).read_text(encoding='utf8'))
        self.assertEqual(set(current), set(before))
        for name in before:
            self.assertEqual(ast.dump(current[name].args), ast.dump(before[name].args), name)
        changed_bodies = {name for name in before
                          if ast.dump(ast.Module(body=current[name].body, type_ignores=[])) !=
                             ast.dump(ast.Module(body=before[name].body, type_ignores=[]))}
        self.assertEqual(changed_bodies, {'seep_status', 'seep_r2_disasm', 'seep_r2_xrefs', 'seep_android_toolbox'})
        for name in ['seep_kb_search', 'seep_kb_read', 'seep_kb_checklist', 'seep_kb_payloads']:
            before[name].decorator_list = current[name].decorator_list = []
            self.assertEqual(ast.dump(current[name]), ast.dump(before[name]), name)

    def test_original_router_scoring_and_existing_priority_order_are_preserved(self):
        result = subprocess.run(['git', '-C', str(ROOT), 'show', '811371a:Tool/scripts/master-route.ps1'],
                                capture_output=True, encoding='utf-8-sig')
        if result.returncode:
            self.skipTest('Historical baseline is unavailable')
        source = (ROOT / 'Tool/scripts/master-route.ps1').read_text(encoding='utf-8-sig')
        # Original matching, scoring, tie-breaks, confidence and fallback logic.
        contract = result.stdout.split('# --- 规则匹配', 1)[1].split('# 复用当前主线', 1)[0]
        self.assertIn(contract, source)
        self.assertNotIn('Get-Command node', source)
        old = json.loads(subprocess.check_output(['git', '-C', str(ROOT), 'show',
                                                 '811371a:Tool/scripts/routing.json']))
        new = json.loads((ROOT / 'Tool/scripts/routing.json').read_text(encoding='utf8'))
        self.assertEqual(new['meta']['fallbackId'], old['meta']['fallbackId'])
        self.assertEqual([key for key in new['priority'] if key in old['routes']], old['priority'])
        for key, entry in old['routes'].items():
            for index, rule in enumerate(entry['keywords']):
                current = new['routes'][key]['keywords'][index]
                self.assertTrue(current['must'].startswith(rule['must']), key)
                for field in ['mustAll', 'exclude']:
                    self.assertEqual(current.get(field), rule.get(field), (key, field))

    def test_new_input_runtime_does_not_gate_original_dsh_tool_mounts(self):
        import re
        relative = 'packages/seep-lab/lib/index.js'
        result = subprocess.run(['git', '-C', str(ROOT), 'show', f'811371a:{relative}'],
                                capture_output=True, encoding='utf8')
        if result.returncode:
            self.skipTest('Historical baseline is unavailable')
        current = (ROOT / relative).read_text(encoding='utf8')
        pattern = r'const REQUIRED_DIRS = (\[[^;]+\]);'
        self.assertEqual(ast.literal_eval(re.search(pattern, current).group(1)),
                         ast.literal_eval(re.search(pattern, result.stdout).group(1)))

    def test_original_tool_registry_entries_are_unchanged(self):
        result = subprocess.run(['git', '-C', str(ROOT), 'show', '811371a:setup/tool-registry.json'],
                                capture_output=True, encoding='utf8')
        if result.returncode:
            self.skipTest('Historical baseline is unavailable')
        original = json.loads(result.stdout)
        current = json.loads((ROOT / 'setup/tool-registry.json').read_text(encoding='utf8'))
        entries = {entry['id']: entry for entry in current['tools']}
        for entry in original['tools']:
            self.assertEqual(entries[entry['id']], entry)

    def test_original_kb_articles_are_retained(self):
        prefix = 'Tool/mcp/Tool/reverselab/kb/'
        result = subprocess.run(['git', '-C', str(ROOT), 'ls-tree', '-r', '--name-only', '811371a', prefix],
                                capture_output=True, encoding='utf8')
        if result.returncode:
            self.skipTest('Historical baseline is unavailable')
        for relative in result.stdout.splitlines():
            if relative.endswith('.md'):
                self.assertTrue((ROOT / relative).is_file(), relative)


if __name__ == '__main__':
    unittest.main()
