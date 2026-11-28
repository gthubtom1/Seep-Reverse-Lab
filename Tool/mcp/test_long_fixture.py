"""Isolated MCP test server; never used by installation or production discovery."""
import sys
import seep_mcp_server as runtime

def fixture_wait(seconds: float = 35, command_timeout: float = 40) -> str:
    """Run a harmless sleeping Python child through the production execution path."""
    return runtime._run_cmd([sys.executable, '-c',
        f'import time; time.sleep({seconds!r}); print("fixture completed")'], timeout=command_timeout)

if __name__ == '__main__':
    # Importing this module during unittest discovery must not mutate the
    # production registry or shorten every other test's execution deadline.
    runtime.PROGRESS_INTERVAL = 0.3
    runtime.TOOL_DEADLINE = 45
    runtime._tool()(fixture_wait)
    runtime.main()
