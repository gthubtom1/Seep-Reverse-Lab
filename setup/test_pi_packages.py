#!/usr/bin/env python3
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pi_packages", ROOT / "pi-packages.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
DEFAULTS = json.loads((ROOT / "pi-packages.json").read_text(encoding="utf8"))
EXPECTED = ["npm:@juicesharp/rpiv-todo", "npm:@narumitw/pi-btw", "npm:@narumitw/pi-plan-mode",
            "npm:pi-mcp-extension", "npm:pi-tool-display", "npm:pi-playwright", "npm:pi-goal-x"]
REMOVED = ["npm:pi-open-tui", "npm:pi-web-access", "npm:@narumitw/pi-usage", "npm:@smoose/pi-themes",
           "npm:@juicesharp/rpiv-ask-user-question"]


class PackageDefaultsTest(unittest.TestCase):
    def test_fresh_configuration_has_exactly_seven_in_order(self):
        self.assertEqual(DEFAULTS, EXPECTED)
        self.assertEqual(module.merge_packages({}, DEFAULTS), ({"packages": EXPECTED}, EXPECTED))

    def test_upgrade_preserves_retired_plugins_local_plugins_and_fields(self):
        local = [f"plugin-src\\agent-plugins\\plugins\\pi\\local-{n}" for n in range(5)]
        original = {"packages": REMOVED + EXPECTED + local, "theme": "personal", "custom": {"keep": [1, 2]}}
        self.assertEqual(module.merge_packages(original, DEFAULTS), (original, []))

    def test_pinned_object_sources_and_filters_are_not_replaced_or_duplicated(self):
        pinned = {"source": "npm:@juicesharp/rpiv-todo@1.2.3", "extensions": [], "custom": {"keep": True}}
        original = {"packages": [pinned, "npm:pi-mcp-extension@1.16.8"], "extra": 42}
        result, added = module.merge_packages(original, DEFAULTS)
        self.assertEqual(result["packages"][:2], original["packages"])
        self.assertEqual(len(result["packages"]), 7)
        self.assertEqual(len(added), 5)
        self.assertEqual(result["extra"], 42)

    def test_sync_is_idempotent_and_backs_up_only_when_changed(self):
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "settings.json"
            original = '{"packages":[],"theme":"personal"}'
            path.write_text(original, encoding="utf8")
            module.sync(path, DEFAULTS)
            backups = list(path.parent.glob("settings.json.seep-backup-*"))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_text(), original)
            snapshot = (path.read_bytes(), path.stat().st_mtime_ns)
            module.sync(path, DEFAULTS)
            self.assertEqual((path.read_bytes(), path.stat().st_mtime_ns), snapshot)
            self.assertEqual(len(list(path.parent.glob("settings.json.seep-backup-*"))), 1)

    def test_invalid_configuration_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "settings.json"
            for raw in ['{', '[]', '{"packages":{}}', '{"packages":[{"source":3}]}']:
                path.write_text(raw, encoding="utf8")
                with self.assertRaises(ValueError):
                    module.sync(path, DEFAULTS)
                self.assertEqual(path.read_text(), raw)


if __name__ == "__main__":
    unittest.main()
