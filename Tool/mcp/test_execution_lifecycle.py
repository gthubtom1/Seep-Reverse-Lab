"""Production execution lifecycle: process cleanup, progress, deadlines and schema stability."""
import asyncio
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

import anyio
import seep_mcp_server as runtime


class LifecycleTests(unittest.TestCase):
    def test_timeout_kills_descendants(self):
        with tempfile.TemporaryDirectory() as scratch:
            marker = Path(scratch) / 'orphan.txt'
            child = 'import time,pathlib;time.sleep(1.2);pathlib.Path(' + repr(str(marker)) + ').write_text("orphan")'
            parent = 'import subprocess,sys,time;subprocess.Popen([sys.executable,"-c",' + repr(child) + ']);time.sleep(20)'
            with self.assertRaises(subprocess.TimeoutExpired):
                runtime._run_process([sys.executable, '-c', parent], timeout=0.5)
            time.sleep(1.4)
            self.assertFalse(marker.exists(), 'A descendant survived the execution deadline')

    def test_cancellation_stops_child_and_prevents_next_spawn(self):
        stopped = threading.Event()
        token = runtime._execution.set((stopped,))
        timer = threading.Timer(0.3, stopped.set)
        timer.start()
        try:
            started = time.monotonic()
            with self.assertRaisesRegex(RuntimeError, 'cancelled'):
                runtime._run_process([sys.executable, '-c', 'import time;time.sleep(20)'])
            self.assertLess(time.monotonic() - started, 3)
            with self.assertRaisesRegex(RuntimeError, 'cancelled'):
                runtime._run_process([sys.executable, '-c', 'raise Exception("must not run")'])
        finally:
            runtime._execution.reset(token)
            timer.join()

    def test_tools_register_async_without_changing_direct_python_api(self):
        captured = []
        progress = []
        class Context:
            async def report_progress(self, **kwargs):
                progress.append(kwargs)
        class Server:
            def get_context(self): return Context()
            def tool(self): return lambda fn: captured.append(fn)
        with patch.object(runtime, 'server', Server()), patch.object(runtime, 'PROGRESS_INTERVAL', 0.03):
            @runtime._tool()
            def work(value: str = 'ok') -> str:
                time.sleep(0.15)
                return value
            self.assertEqual(work(), 'ok')
            self.assertEqual(anyio.run(captured[0]), 'ok')
        self.assertGreater(len(progress), 1)
        self.assertGreater(progress[-1]['progress'], progress[0]['progress'])
        self.assertTrue(all('total' not in p for p in progress))

    def test_hard_deadline_stops_progressing_task(self):
        captured = []
        class Context:
            async def report_progress(self, **kwargs): pass
        class Server:
            def get_context(self): return Context()
            def tool(self): return lambda fn: captured.append(fn)
        with patch.object(runtime, 'server', Server()), patch.object(runtime, 'PROGRESS_INTERVAL', 0.03), patch.object(runtime, 'TOOL_DEADLINE', 0.2):
            @runtime._tool()
            def work() -> str:
                return runtime._run_cmd([sys.executable, '-c', 'import time;time.sleep(20)'])
            with self.assertRaisesRegex(RuntimeError, 'hard deadline'):
                anyio.run(captured[0])
            time.sleep(0.5)  # Worker observes cancellation and reaps its process.

    def test_deployment_budgets_cover_the_runtime_policy(self):
        root = Path(__file__).resolve().parents[2]
        config = json.loads((root / 'Tool/mcp/mcp.json.template').read_text(encoding='utf8'))
        self.assertGreater(config['mcpServers']['seep']['timeout'], runtime.PROGRESS_INTERVAL)
        for name in ['setup/generate-configs.py', 'setup/generate-configs.ps1', 'packages/seep-lab/lib/index.js']:
            source = (root / name).read_text(encoding='utf-8-sig')
            self.assertIn('3960000', source, name)
        self.assertGreater(3960, runtime.TOOL_DEADLINE)

    def test_all_registered_tools_use_async_lifecycle(self):
        tools = anyio.run(runtime.server.list_tools)
        self.assertEqual(len(tools), 38)
        pe = next(t for t in tools if t.name == 'seep_pe_triage')
        self.assertEqual(set(pe.inputSchema['properties']), {'pe_path', 'json_mode', 'no_strings'})
        for tool in tools:
            registered = runtime.server._tool_manager.get_tool(tool.name)
            self.assertTrue(registered.is_async, tool.name)


if __name__ == '__main__':
    unittest.main()
