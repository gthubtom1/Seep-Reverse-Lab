"""Preserve original fresh-query and partial diagnostic behavior."""
import inspect
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import seep_mcp_server as runtime


class OriginalToolCompatibilityTests(unittest.TestCase):
    def test_function_query_keeps_original_signature_and_runs_each_time(self):
        self.assertEqual(list(inspect.signature(runtime.seep_r2_functions).parameters),
                         ['binary_path', 'filter_name', 'limit'])
        with tempfile.NamedTemporaryFile() as target, patch.object(runtime, '_run_process',
                return_value=subprocess.CompletedProcess(['fixture'], 0, 'sym.license\nsym.cdk', '')) as process:
            self.assertIn('license', runtime.seep_r2_functions(target.name, 'license'))
            self.assertIn('cdk', runtime.seep_r2_functions(target.name, 'cdk'))
            self.assertEqual(process.call_count, 2)

    def test_optional_version_probe_failure_preserves_other_inventory(self):
        with patch.object(runtime, '_find_java', return_value='fixture-java'), patch.object(runtime, '_run_process',
                return_value=subprocess.CompletedProcess(['fixture'], 7, '', 'fixture probe failure')):
            report = json.loads(runtime.seep_status(False))
        self.assertEqual(report['components']['java_runtime']['status'], 'Degraded')
        self.assertIn('java_runtime', report['probe_errors'])
        self.assertIn('reverselab_knowledge_base', report['components'])
        self.assertIn('external_tools', report)

    def test_failed_adb_probe_does_not_hide_other_android_tools(self):
        with patch.object(runtime, '_android_toolbox_status', return_value={'adb': 'fixture-adb', 'frida': 'fixture-frida'}), patch.object(
                runtime, '_run_process', return_value=subprocess.CompletedProcess(['fixture'], 3, '', 'adb unavailable')):
            report = json.loads(runtime.seep_android_toolbox())
        self.assertTrue(report['tools']['frida']['ready'])
        self.assertIn('adb unavailable', report['device_probe_error'])

    def test_added_articles_use_original_knowledge_search_and_read(self):
        articles = list((Path(runtime.KB_DIR) / 'defensive-review').glob('*.md'))
        self.assertEqual(len(articles), 6)
        for article in articles:
            with self.subTest(article=article.name):
                hits = json.loads(runtime.seep_kb_search(article.stem, category='defensive-review'))
                relative = 'defensive-review/' + article.name
                self.assertTrue(any(hit['path'] == relative for hit in hits))
                text = article.read_text(encoding='utf8')
                self.assertEqual(runtime.seep_kb_read(relative, max_chars=len(text)), text)

    def test_binary_tool_zero_exit_error_remains_failure(self):
        with patch.object(runtime, '_run_process', return_value=subprocess.CompletedProcess(['r2'], 0, '', 'ERROR: invalid file')):
            with self.assertRaises(runtime.CommandExecutionError):
                runtime._run_cmd(['r2', 'fixture'])

    def test_raw_address_fallback_is_preserved_without_swallowing_other_errors(self):
        failure = runtime.CommandExecutionError('ERROR: Cannot find function at 0x1000', command=['r2'], returncode=0)
        with tempfile.NamedTemporaryFile() as target, patch.object(runtime, '_run_cmd', side_effect=[failure, '0x1000 ret']):
            self.assertIn('ret', runtime.seep_r2_disasm(target.name, target='0x1000'))
        with tempfile.NamedTemporaryFile() as target, patch.object(runtime, '_run_cmd', side_effect=failure):
            with self.assertRaises(runtime.CommandExecutionError):
                runtime.seep_r2_disasm(target.name, target='missing_symbol')


if __name__ == '__main__':
    unittest.main()
