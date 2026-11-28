#!/usr/bin/env python3
"""Run the real installers in synthetic, offline repositories and agent profiles."""
import hashlib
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
                     'mcp-merge.py', 'probe-mcp.py', 'pi-packages.py', 'pi-packages.json', 'generate-configs.py', 'tool-registry.json']:
            shutil.copy2(ROOT / 'setup' / name, self.root / 'setup' / name)
        shutil.copytree(ROOT / 'Tool/prompts', self.root / 'Tool/prompts')
        catalog = {'schema': 1, 'domains': [{'id': 'R26', 'name': 'source-code-audit',
                   'skill': 'source-code-audit', 'title': 'fixture', 'family': 'application',
                   'keywords': ['fixture'], 'source': 'fixture'}]}
        put(self.root / 'Tool/prompts/runtime/domain-catalog.json', json.dumps(catalog))
        put(self.root / 'Tool/skill/source-code-audit/SKILL.md',
            '---\nname: source-code-audit\ndescription: isolated fixture\n---\nnew source\n')
        put(self.root / 'Tool/skill/source-code-audit/references/execution.md', 'new reference\n')
        put(self.root / 'Tool/mcp/seep_mcp_server.py', '''import json, sys
for line in sys.stdin:
    request = json.loads(line)
    if request.get('method') == 'initialize':
        result = {'protocolVersion': '2024-11-05', 'capabilities': {},
                  'serverInfo': {'name': 'offline-fixture', 'version': '1'}}
    elif request.get('method') == 'tools/list':
        result = {'tools': [{'name': 'fixture_tool'}]}
    else:
        continue
    print(json.dumps({'jsonrpc': '2.0', 'id': request['id'], 'result': result}), flush=True)
''')
        put(self.root / 'Tool/mcp/test_execution_lifecycle.py', '# Offline fixture for installer execution gate\n')
        shutil.copy2(ROOT / 'Tool/mcp/mcp.json.template', self.root / 'Tool/mcp/mcp.json.template')
        for module in ['js-reverse-mcp', 'playwright-mcp']:
            (self.root / 'Tool/mcp/Tool/safe' / module / 'node_modules').mkdir(parents=True)
        put(self.agent / 'skills/source-code-audit/SKILL.md',
            '---\nname: source-code-audit\ndescription: previous local copy\n---\nold entry\n')
        put(self.agent / 'skills/source-code-audit/old-managed-reference.md', 'previous managed reference\n')
        put(self.agent / 'skills/personal-only/SKILL.md',
            '---\nname: personal-only\ndescription: user skill\n---\nuntouched\n')
        put(self.agent / 'extensions/security-audit-interceptor.ts', '// previous extension\n')
        put(self.agent / 'AGENTS.md', 'previous managed instructions\n')
        put(self.agent / 'seep-system.md', 'previous lab discipline\n')
        put(self.agent / 'SYSTEM.md', 'personal global instructions\n')
        put(self.agent / 'tools.json', '{"tools":{"personal":{"path":"synthetic"}}}\n')
        put(self.agent / 'runtime/task-normalizer.cjs', '// previous managed runtime\n')
        put(self.agent / 'runtime/personal-note.txt', 'personal runtime data\n')
        # Only the old Seep files belong in receipts; personal additions stay unowned.
        digest = lambda rel: hashlib.sha256((self.agent / rel).read_bytes()).hexdigest()
        put(self.agent / '.seep-install-manifest.json', json.dumps({
            'schema': 1,
            'skills': {'source-code-audit': {
                rel: digest('skills/source-code-audit/' + rel)
                for rel in ('SKILL.md', 'old-managed-reference.md')}},
            'entry_files': {rel: digest(rel) for rel in (
                'extensions/security-audit-interceptor.ts', 'seep-system.md', 'AGENTS.md')},
        }))
        put(self.agent / '.seep-runtime-manifest.json', json.dumps({
            'schema': 1, 'files': {'task-normalizer.cjs': digest('runtime/task-normalizer.cjs')},
        }))
        put(self.agent / 'mcp.json', json.dumps({'mcpServers': {'personal': {'command': 'echo', 'args': ['retained']}}}))
        put(self.agent / 'settings.json', json.dumps({'packages': ['npm:personal-package']}))
        self.env = dict(os.environ, SEEP_AGENT_DIR=str(self.agent), PI_CODING_AGENT_DIR=str(self.agent),
                        SEEP_PYTHON=sys.executable, DSH_HOME=str(self.base / 'absent dsh'))

    def profile_snapshot(self):
        return {p.relative_to(self.agent).as_posix(): (p.read_bytes(), p.stat().st_mtime_ns)
                for p in self.agent.rglob('*') if p.is_file()}

    def install(self, platform, fail_backup=False, rejected_paths=()):
        before = self.profile_snapshot() if fail_backup or rejected_paths else None
        if platform == 'powershell':
            if fail_backup:
                entry = str(self.root / 'setup/install-pi.ps1').replace("'", "''")
                script = """function Copy-Item {
  [CmdletBinding()] param([Parameter(Position=0)]$Path, [Parameter(Position=1)]$Destination,
    $LiteralPath, [switch]$Recurse, [switch]$Force)
  if ($Destination -like '*backup-*') { Write-Host 'synthetic backup failure'; throw 'synthetic backup failure' }
  Microsoft.PowerShell.Management\\Copy-Item @PSBoundParameters
}
& '""" + entry + "' -SkipPackages -SkipHostUi"
                command = [POWERSHELL, '-NoProfile', '-ExecutionPolicy', 'Bypass', '-Command', script]
            else:
                command = [POWERSHELL, '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File',
                           str(self.root / 'setup/install-pi.ps1'), '-SkipPackages', '-SkipHostUi']
        else:
            self.env['SEEP_AGENT_DIR'] = shell_path(self.agent)
            self.env['PI_CODING_AGENT_DIR'] = shell_path(self.agent)
            self.env['SEEP_PYTHON'] = shell_path(sys.executable)
            self.env['DSH_HOME'] = shell_path(self.base / 'absent dsh')
            if fail_backup:
                injection = self.base / 'fail-backup.sh'
                put(injection, 'cp() { case "$*" in *backup-install-*) echo "synthetic backup failure" >&2; return 75;; esac; command cp "$@"; }\n')
                self.env['BASH_ENV'] = shell_path(injection)
            command = [BASH, shell_path(self.root / 'setup/install.sh'), '--skip-python',
                       '--skip-capabilities', '--skip-dsh', '--skip-packages', '--skip-host-ui', '--non-interactive']
        result = subprocess.run(command, env=self.env, capture_output=True, encoding='utf-8',
                                errors='replace', timeout=45)
        if rejected_paths:
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            output = (result.stdout + result.stderr).replace('\\', '/')
            for relative in rejected_paths:
                self.assertIn(relative + ':', output)
            self.assertEqual(self.profile_snapshot(), before,
                             'rejected installation changed profile files, bytes or mtimes')
            return
        if fail_backup:
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn('synthetic backup failure', result.stdout + result.stderr)
            after = self.profile_snapshot()
            # Backups and the Bash MCP merge may precede the injected copy failure.
            for relative, value in before.items():
                if relative != 'mcp.json':
                    self.assertEqual(after.get(relative), value, relative)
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

    @unittest.skipUnless(POWERSHELL, 'PowerShell unavailable')
    def test_missing_mcp_runtime_stops_before_any_profile_write(self):
        entry = self.root / 'setup/install-pi.ps1'
        source = entry.read_text(encoding='utf-8-sig')
        self.assertEqual(source.count('$seepPython = Resolve-SeepPython'), 1)
        # Inject only the runtime discovery result in this isolated installer.
        entry.write_text(source.replace('$seepPython = Resolve-SeepPython', '$seepPython = $null'), encoding='utf-8-sig')
        before = self.profile_snapshot()
        result = subprocess.run([POWERSHELL, '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File',
                                 str(entry), '-SkipPackages', '-SkipHostUi'], env=self.env,
                                capture_output=True, timeout=30)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.profile_snapshot(), before)

    def assert_preserved(self, legacy=False):
        for relative, old in [
            ('skills/source-code-audit/old-managed-reference.md', 'previous managed reference\n'),
            ('extensions/security-audit-interceptor.ts', '// previous extension\n'),
            ('AGENTS.md', 'previous managed instructions\n'),
            ('seep-system.md', 'previous lab discipline\n'),
            ('runtime/task-normalizer.cjs', '// previous managed runtime\n'),
        ]:
            saved = list(self.agent.glob('backup-*/' + relative))
            self.assertTrue(any(p.read_text(encoding='utf-8') == old for p in saved), relative)
        self.assertFalse((self.agent / 'skills/source-code-audit/old-managed-reference.md').exists())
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

    def assert_local_conflicts_rejected(self, platform):
        conflicts = {
            'skills/source-code-audit/private-note.md': 'retain my local additions\n',
            'skills/source-code-audit/SKILL.md': 'locally edited skill entry\n',
            'AGENTS.md': 'personal agent instructions\n',
            'seep-system.md': 'personal discipline additions\n',
            'extensions/security-audit-interceptor.ts': '// locally edited extension\n',
            'runtime/task-normalizer.cjs': '// locally edited runtime\n',
            # This extension has no ownership receipt and differs from source.
            'extensions/load-system-prompt.ts': '// personal same-name extension\n',
        }
        for relative, text in conflicts.items():
            put(self.agent / relative, text)
        self.install(platform, rejected_paths=(
            'skills/source-code-audit', 'AGENTS.md', 'seep-system.md',
            'extensions/security-audit-interceptor.ts', 'runtime/task-normalizer.cjs',
            'extensions/load-system-prompt.ts'))

    def assert_invalid_configs_rejected(self, platform):
        for relative, field, wrong_type in (
                ('mcp.json', 'mcpServers', []), ('settings.json', 'packages', {})):
            path = self.agent / relative
            original = path.read_bytes()
            for label, text in (
                    ('bad-json', '{"unfinished":'),
                    ('root-shape', '[]'),
                    ('field-shape', json.dumps({field: wrong_type}))):
                with self.subTest(platform=platform, config=relative, invalid=label):
                    put(path, text)
                    self.install(platform, rejected_paths=(relative,))
            path.write_bytes(original)

    def assert_package_defaults(self, platform, existing):
        defaults = json.loads((ROOT / 'setup/pi-packages.json').read_text(encoding='utf8'))
        retired = ['npm:pi-open-tui', 'npm:pi-web-access', 'npm:@narumitw/pi-usage',
                   'npm:@smoose/pi-themes', 'npm:@juicesharp/rpiv-ask-user-question']
        locals_ = [f'plugin-src/agent-plugins/plugins/pi/local-{index}' for index in range(5)]
        original = {'packages': defaults + retired + locals_ if existing else [],
                    'theme': 'personal-theme', 'custom': {'keep': True}}
        put(self.agent / 'settings.json', json.dumps(original))
        self.install(platform)
        actual = json.loads((self.agent / 'settings.json').read_text(encoding='utf-8-sig'))
        self.assertEqual(actual, original if existing else {**original, 'packages': defaults})

    @unittest.skipUnless(POWERSHELL, 'PowerShell not available')
    def assert_timeout_overrides_preserved(self, platform):
        target = self.agent / 'mcp.json'
        cfg = json.loads(target.read_text(encoding='utf8'))
        cfg['mcpServers']['seep'] = {'command': 'old', 'timeout': 240,
            'requestTimeoutMs': 300000, 'env': {'CUSTOM': 'keep'}}
        put(target, json.dumps(cfg))
        self.install(platform)
        result = json.loads(target.read_text(encoding='utf8'))['mcpServers']['seep']
        self.assertEqual(result['timeout'], 240)
        self.assertEqual(result['requestTimeoutMs'], 300000)
        self.assertEqual(result['env']['CUSTOM'], 'keep')

    def test_powershell_timeout_override_preservation(self):
        if not POWERSHELL: self.skipTest('PowerShell unavailable')
        self.assert_timeout_overrides_preserved('powershell')

    def test_bash_timeout_override_preservation(self):
        if not BASH: self.skipTest('Bash unavailable')
        self.assert_timeout_overrides_preserved('bash')

    def test_powershell_fresh_seven_defaults(self):
        self.assert_package_defaults('powershell', existing=False)

    @unittest.skipUnless(BASH, 'Bash not available')
    def test_bash_fresh_seven_defaults(self):
        self.assert_package_defaults('bash', existing=False)

    @unittest.skipUnless(POWERSHELL, 'PowerShell not available')
    def test_powershell_preserves_all_previous_and_local_packages(self):
        self.assert_package_defaults('powershell', existing=True)

    @unittest.skipUnless(BASH, 'Bash not available')
    def test_bash_preserves_all_previous_and_local_packages(self):
        self.assert_package_defaults('bash', existing=True)

    @unittest.skipUnless(POWERSHELL, 'PowerShell not available')
    def test_powershell_rejects_local_conflicts_in_place(self):
        self.assert_local_conflicts_rejected('powershell')

    @unittest.skipUnless(BASH, 'Bash not available')
    def test_bash_rejects_local_conflicts_in_place(self):
        self.assert_local_conflicts_rejected('bash')

    @unittest.skipUnless(POWERSHELL, 'PowerShell not available')
    def test_powershell_rejects_invalid_configs_in_place(self):
        self.assert_invalid_configs_rejected('powershell')

    @unittest.skipUnless(BASH, 'Bash not available')
    def test_bash_rejects_invalid_configs_in_place(self):
        self.assert_invalid_configs_rejected('bash')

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
