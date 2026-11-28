#!/usr/bin/env python3
"""Domain discovery must follow the tool requirements of the selected workflow."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
DOCTOR = ROOT / 'Tool/scripts/domain-doctor.py'


class DomainRequirementsTests(unittest.TestCase):
    def run_api_doctor(self, python_available):
        with tempfile.TemporaryDirectory(prefix='seep-domain-requirements-') as scratch:
            root = Path(scratch)
            catalog = json.loads((ROOT / 'Tool/prompts/runtime/domain-catalog.json').read_text(encoding='utf-8'))
            api = next(d for d in catalog['domains'] if d['id'] == 'R12')
            (root / 'Tool/prompts/runtime').mkdir(parents=True)
            (root / 'Tool/prompts/runtime/domain-catalog.json').write_text(json.dumps({'domains': [api]}), encoding='utf-8')
            (root / 'Tool/skill/api-security-review').mkdir(parents=True)
            (root / 'Tool/skill/api-security-review/SKILL.md').write_text('offline API workflow fixture', encoding='utf-8')
            (root / 'Tool/mcp').mkdir(parents=True)
            state = 'READY' if python_available else 'OPTIONAL'
            resolver = f"""def external_tool_report(root, verify=False, only=None):
    states = {{'python': '{state}', 'nuclei': 'OPTIONAL'}}
    return {{'tools': {{name: {{'id': name, 'state': states.get(name, 'OPTIONAL'), 'verified': False}} for name in only}}}}
"""
            (root / 'Tool/mcp/tool_resolver.py').write_text(resolver, encoding='utf-8')
            result = subprocess.run([sys.executable, '-B', str(DOCTOR), '--root', str(root), '--domain', 'R12',
                                     '--json', '--require-tools'], capture_output=True, encoding='utf-8', timeout=15)
            return result.returncode, json.loads(result.stdout)

    def test_offline_api_workflow_is_available_without_template_scanner(self):
        code, report = self.run_api_doctor(True)
        self.assertEqual(code, 0, report)
        domain = report['domains'][0]
        self.assertEqual(domain['tooling'], 'DISCOVERED')
        self.assertEqual(domain['unavailable_tools'], [])
        self.assertFalse(report['verified_version_probes'])

    def test_missing_actual_api_runtime_still_fails_require_tools(self):
        code, report = self.run_api_doctor(False)
        self.assertEqual(code, 1, report)
        self.assertIn('python', report['domains'][0]['unavailable_tools'])
        self.assertEqual(report['domains'][0]['tooling'], 'DEGRADED')


if __name__ == '__main__':
    unittest.main()
