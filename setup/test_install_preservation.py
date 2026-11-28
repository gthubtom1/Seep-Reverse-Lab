#!/usr/bin/env python3
"""Run the real installers in synthetic, offline repositories and agent profiles."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
POWERSHELL = shutil.which('powershell.exe') or shutil.which('pwsh')
BASH = shutil.which('bash')


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def shell_path(path):
    value = str(path)
    if os.name == 'nt' and shutil.which('cygpath'):
        return subprocess.check_output(['cygpath', '-u', value], text=True, encoding='utf-8').strip()
    return value


class InstallerPreservationTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory(prefix='seep-install-preserve-')
        self.addCleanup(self.scratch.cleanup)
        self.base = Path(self.scratch.name)
        self.root = self.base / 'fixture repo'
        self.agent = self.base / 'isolated agent'
        (self.root / 'setup').mkdir(parents=True)
        for name in ['install-pi.ps1', 'install.sh', 'verify-domain-deployment.py',
                     'mcp-merge.py', 'generate-configs.py', 'tool-registry.json']:
            shutil.copy2(ROOT / 'setup' / name, self.root / 'setup' / name)
        shutil.copytree(ROOT / 'Tool/prompts', self.root / 'Tool/prompts')
        catalog = {'schema': 1, 'domains': [{'id': 'R26', 'name': 'source-code-audit',
                   'skill': 'source-code-audit', 'title': 'fixture', 'family': 'application',
                   'keywords': ['fixture'], 'source': 'fixture'}]}
        put(self.root / 'Tool/prompts/runtime/domain-catalog.json', json.dumps(catalog))
        put(self.root / 'Tool/skill/source-code-audit/SKILL.md',
            '---\nname: source-code-audit\ndescription: isolated fixture\n---\nnew source\n')
        put(self.root / 'Tool/skill/source-code-audit/references/execution.md', 'new reference\n')
        put(self.root / 'Tool/mcp/seep_mcp_server.py', '# offline fixture; never started\n')
        shutil.copy2(ROOT / 'Tool/mcp/mcp.json.template', self.root / 'Tool/mcp/mcp.json.template')
        for module in ['js-reverse-mcp', 'playwright-mcp']:
            (self.root / 'Tool/mcp/Tool/safe' / module / 'node_modules').mkdir(parents=True)
        put(self.agent / 'skills/source-code-audit/SKILL.md',
            '---\nname: source-code-audit\ndescription: previous local copy\n---\nold entry\n')
        put(self.agent / 'skills/source-code-audit/private-note.md', 'retain my local additions\n')
        put(self.agent / 'skills/personal-only/SKILL.md',
            '---\nname: personal-only\ndescription: user skill\n---\nuntouched\n')
        put(self.agent / 'extensions/security-audit-interceptor.ts', '// previous extension\n')
        put(self.agent / 'AGENTS.md', 'previous user instructions\n')
        put(self.agent / 'seep-system.md', 'previous lab discipline\n')
        put(self.agent / 'SYSTEM.md', 'personal global instructions\n')
        put(self.agent / 'tools.json', '{"tools":{"personal":{"path":"synthetic"}}}\n')
        put(self.agent / 'runtime/personal-note.txt', 'personal runtime data\n')
        put(self.agent / 'mcp.json', json.dumps({'mcpServers': {'personal': {'command': 'echo', 'args': ['retained']}}}))
        put(self.agent / 'settings.json', json.dumps({'packages': ['npm:personal-package']}))
        self.env = dict(os.environ, SEEP_AGENT_DIR=str(self.agent), PI_CODING_AGENT_DIR=str(self.agent),
                        SEEP_PYTHON=sys.executable, DSH_HOME=str(self.base / 'absent dsh'))

    def install(self, platform, fail_backup=False):
        if platform == 'powershell':
            if fail_backup:
                entry = str(self.root / 'setup/install-pi.ps1').replace("'", "''")
                script = """function Copy-Item {
  [CmdletBinding()] param([Parameter(Position=0)]$Path, [Parameter(Position=1)]$Destination,
    $LiteralPath, [switch]$Recurse, [switch]$Force)
  if ($Destination -like '*backup-*') { throw 'synthetic backup failure' }
  Microsoft.PowerShell.Management\\Copy-Item @PSBoundParameters
}
& '""" + entry + "' -SkipPackages"
                command = [POWERSHELL, '-NoProfile', '-ExecutionPolicy', 'Bypass', '-Command', script]
            else:
                command = [POWERSHELL, '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File',
                           str(self.root / 'setup/install-pi.ps1'), '-SkipPackages']
        else:
            self.env['SEEP_AGENT_DIR'] = shell_path(self.agent)
            self.env['PI_CODING_AGENT_DIR'] = shell_path(self.agent)
            self.env['SEEP_PYTHON'] = shell_path(sys.executable)
            self.env['DSH_HOME'] = shell_path(self.base / 'absent dsh')
            if fail_backup:
                injection = self.base / 'fail-backup.sh'
                put(injection, 'cp() { case "$*" in *backup-install-*) return 75;; esac; command cp "$@"; }\n')
                self.env['BASH_ENV'] = shell_path(injection)
            command = [BASH, shell_path(self.root / 'setup/install.sh'), '--skip-python',
                       '--skip-capabilities', '--skip-dsh', '--non-interactive']
        result = subprocess.run(command, env=self.env, capture_output=True, encoding='utf-8',
                                errors='replace', timeout=45)
        if fail_backup:
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn('old entry', (self.agent / 'skills/source-code-audit/SKILL.md').read_text(encoding='utf-8'))
            self.assertEqual((self.agent / 'skills/source-code-audit/private-note.md').read_text(encoding='utf-8'),
                             'retain my local additions\n')
            self.assertEqual((self.agent / 'AGENTS.md').read_text(encoding='utf-8'), 'previous user instructions\n')
            self.assertFalse((self.agent / '.seep-install-manifest.json').exists())
            return
        self.assertEqual(result.returncode, 0, result.stdout + '\n' + result.stderr)
        verify = subprocess.run([sys.executable, str(self.root / 'setup/verify-domain-deployment.py'),
                                 '--root', str(self.root), '--agent-dir', str(self.agent), '--json'],
                                capture_output=True, encoding='utf-8', timeout=15)
        self.assertEqual(verify.returncode, 0, verify.stdout + verify.stderr)
        self.assertEqual(json.loads(verify.stdout)['entry_files'], 3)
        receipt = json.loads((self.agent / '.seep-install-manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(set(receipt['skills']), {'source-code-audit'})
        self.assertEqual(set(receipt['skills']['source-code-audit']), {'SKILL.md', 'references/execution.md'})
        self.assertEqual(set(receipt['entry_files']), {
            'extensions/security-audit-interceptor.ts', 'seep-system.md', 'AGENTS.md'})
        self.assertNotIn('SYSTEM.md', receipt['entry_files'])
        self.assertNotIn('personal-only', receipt['skills'])
        runtime_receipt = json.loads((self.agent / '.seep-runtime-manifest.json').read_text(encoding='utf-8'))
        self.assertNotIn('personal-note.txt', runtime_receipt['files'])

    def assert_preserved(self, legacy=False):
        for relative, old in [
            ('skills/source-code-audit/private-note.md', 'retain my local additions\n'),
            ('extensions/security-audit-interceptor.ts', '// previous extension\n'),
            ('AGENTS.md', 'previous user instructions\n'),
            ('seep-system.md', 'previous lab discipline\n'),
        ]:
            saved = list(self.agent.glob('backup-*/' + relative))
            self.assertTrue(any(p.read_text(encoding='utf-8') == old for p in saved), relative)
        self.assertEqual((self.agent / 'skills/personal-only/SKILL.md').read_text(encoding='utf-8').splitlines()[-1], 'untouched')
        self.assertEqual((self.agent / 'runtime/personal-note.txt').read_text(encoding='utf-8'), 'personal runtime data\n')
        self.assertEqual((self.agent / 'tools.json').read_text(encoding='utf-8'), '{"tools":{"personal":{"path":"synthetic"}}}\n')
        self.assertEqual(json.loads((self.agent / 'mcp.json').read_text(encoding='utf-8-sig'))['mcpServers']['personal'],
                         {'command': 'echo', 'args': ['retained']})
        self.assertIn('npm:personal-package', json.loads((self.agent / 'settings.json').read_text(encoding='utf-8-sig'))['packages'])
        if legacy:
            self.assertFalse((self.agent / 'SYSTEM.md').exists())
            self.assertTrue(list(self.agent.glob('backup-*/SYSTEM.md')))
        else:
            self.assertEqual((self.agent / 'SYSTEM.md').read_text(encoding='utf-8'), 'personal global instructions\n')

    @unittest.skipUnless(POWERSHELL, 'PowerShell not available')
    def test_powershell_retains_user_additions_even_with_old_seep_markers(self):
        mixed = (ROOT / 'Tool/prompts/SYSTEM.md').read_bytes() + b'\nPersonal global instruction: retain this addition.\n'
        (self.agent / 'SYSTEM.md').write_bytes(mixed)
        self.install('powershell')
        self.assertEqual((self.agent / 'SYSTEM.md').read_bytes(), mixed)
        self.assertTrue(any(p.read_bytes() == mixed for p in self.agent.glob('backup-*/SYSTEM.md')))

    @unittest.skipUnless(BASH, 'Bash not available')
    def test_bash_retains_user_additions_even_with_old_seep_markers(self):
        mixed = (ROOT / 'Tool/prompts/SYSTEM.md').read_bytes() + b'\nPersonal global instruction: retain this addition.\n'
        (self.agent / 'SYSTEM.md').write_bytes(mixed)
        self.install('bash')
        self.assertEqual((self.agent / 'SYSTEM.md').read_bytes(), mixed)
        self.assertTrue(any(p.read_bytes() == mixed for p in self.agent.glob('backup-*/SYSTEM.md')))

    @unittest.skipUnless(POWERSHELL, 'PowerShell not available')
    def test_powershell_backup_failure_stops_before_replacement(self):
        self.install('powershell', fail_backup=True)

    @unittest.skipUnless(BASH, 'Bash not available')
    def test_bash_backup_failure_stops_before_replacement(self):
        self.install('bash', fail_backup=True)

    @unittest.skipUnless(POWERSHELL, 'PowerShell not available')
    def test_powershell_preserves_overwritten_and_unrelated_user_content(self):
        self.install('powershell')
        self.assert_preserved()

    @unittest.skipUnless(POWERSHELL, 'PowerShell not available')
    def test_powershell_only_migrates_recognized_legacy_global_discipline(self):
        shutil.copy2(ROOT / 'Tool/prompts/SYSTEM.md', self.agent / 'SYSTEM.md')
        self.install('powershell')
        self.assert_preserved(legacy=True)

    @unittest.skipUnless(BASH, 'Bash not available')
    def test_bash_preserves_overwritten_and_unrelated_user_content(self):
        self.install('bash')
        self.assert_preserved()

    @unittest.skipUnless(BASH, 'Bash not available')
    def test_bash_only_migrates_recognized_legacy_global_discipline(self):
        shutil.copy2(ROOT / 'Tool/prompts/SYSTEM.md', self.agent / 'SYSTEM.md')
        self.install('bash')
        self.assert_preserved(legacy=True)


if __name__ == '__main__':
    unittest.main()
