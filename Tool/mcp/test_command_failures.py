"""Failure semantics across result filters and the real MCP tool boundary."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import anyio
import seep_mcp_server as runtime


class CommandFailureTests(unittest.TestCase):
    def test_filtered_and_formatted_tools_never_convert_command_failure_to_success(self):
        with tempfile.NamedTemporaryFile() as target:
            cases = [
                lambda: runtime.seep_r2_functions(target.name, filter_name='license'),
                lambda: runtime.seep_r2_strings(target.name, filter_text='license'),
                lambda: runtime.seep_r2_disasm(target.name, output_mode='branch'),
                lambda: runtime.seep_r2_disasm(target.name, output_mode='summary'),
                lambda: runtime.seep_r2_decompile(target.name, output_mode='fold'),
                lambda: runtime.seep_r2_decompile(target.name, output_mode='summary'),
                lambda: runtime.seep_r2_xrefs(target.name, 'main'),
            ]
            failures = [subprocess.TimeoutExpired('fixture', 60, output='partial', stderr='analysis stalled'),
                        subprocess.CompletedProcess(['fixture'], 7, 'partial', 'bad format'),
                        RuntimeError('Tool request cancelled')]
            for failure in failures:
                for call in cases:
                    with self.subTest(failure=str(failure), call=call):
                        kwargs = {'return_value': failure} if isinstance(failure, subprocess.CompletedProcess) else {'side_effect': failure}
                        with patch.object(runtime, '_run_process', **kwargs), self.assertRaises(runtime.CommandExecutionError):
                            call()

    def test_error_keeps_returncode_streams_and_timeout(self):
        with patch.object(runtime, '_run_process', return_value=subprocess.CompletedProcess(['fixture'], 3, 'out', 'err')):
            with self.assertRaises(runtime.CommandExecutionError) as caught:
                runtime._run_cmd(['fixture'])
        self.assertEqual((caught.exception.returncode, caught.exception.stdout, caught.exception.stderr), (3, 'out', 'err'))
        with patch.object(runtime, '_run_process', side_effect=subprocess.TimeoutExpired('fixture', 2, output='partial')):
            with self.assertRaises(runtime.CommandExecutionError) as caught:
                runtime._run_cmd(['fixture'], timeout=2)
        self.assertEqual(caught.exception.timeout, 2)
        self.assertEqual(caught.exception.stdout, 'partial')

    def test_failure_reaches_mcp_as_error_then_next_call_recovers(self):
        async def scenario(path):
            with patch.object(runtime, '_run_process', side_effect=subprocess.TimeoutExpired('fixture', 60)):
                with self.assertRaisesRegex(Exception, 'Command timed out') as caught:
                    await runtime.server.call_tool('seep_r2_functions', {'binary_path': path, 'filter_name': 'license'})
                self.assertNotIn('No matching functions', str(caught.exception))
            with patch.object(runtime, '_run_process', return_value=subprocess.CompletedProcess(['fixture'], 0, '0x1000 1 8 sym.license', '')):
                result = await runtime.server.call_tool('seep_r2_functions', {'binary_path': path, 'filter_name': 'license'})
                self.assertIn('sym.license', str(result))
        with tempfile.NamedTemporaryFile() as target:
            anyio.run(scenario, target.name)

    def test_truncated_xrefs_do_not_crash(self):
        with tempfile.NamedTemporaryFile() as target, patch.object(runtime, '_run_cmd', return_value='0x1 [CALL] sym.a\n0x2 [CODE] sym.b'):
            text = runtime.seep_r2_xrefs(target.name, 'main', limit=1)
            self.assertIn('已截断', text)
            self.assertIn('sym.b', text)

    def test_real_child_failure_and_partial_timeout_are_preserved(self):
        with self.assertRaises(runtime.CommandExecutionError) as caught:
            runtime._run_cmd([sys.executable, '-c', 'import sys; print("out"); print("err", file=sys.stderr); sys.exit(4)'])
        self.assertEqual(caught.exception.returncode, 4)
        self.assertIn('err', caught.exception.stderr)
        with self.assertRaises(runtime.CommandExecutionError) as caught:
            runtime._run_cmd([sys.executable, '-u', '-c', 'import time; print("partial", flush=True); time.sleep(10)'], timeout=0.6)
        self.assertIn('partial', str(caught.exception.stdout))


if __name__ == '__main__':
    unittest.main()
