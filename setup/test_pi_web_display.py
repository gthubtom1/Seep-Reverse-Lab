#!/usr/bin/env python3
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('display', Path(__file__).with_name('pi-web-display.py'))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

# Only tests substitute the release fingerprint, never the deployer CLI.
FIXTURE = b'''function fg(e){return e.source;}
function page(){const _=[];const e={};return [
{className:`is-grow${e.disabled?" is-muted":""}`,children:e.source},
{title:e.description??e.source},{children:e.source}];}'''


class DisplayDeploymentTest(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.root = Path(self.scratch.name)
        (self.root / 'package.json').write_text(json.dumps({'name': '@agegr/pi-web', 'version': '0.19.0'}))
        self.chunk = self.root / '.next/static/chunks/app/page-0123456789abcdef.js'
        self.chunk.parent.mkdir(parents=True)
        self.chunk.write_bytes(FIXTURE)
        self.html = self.root / '.next/server/app/index.html'
        self.html.parent.mkdir(parents=True)
        self.html.write_text(f'<script src="/_next/static/chunks/app/{self.chunk.name}"></script>')
        (self.root / 'settings.json').write_text('{"packages":["npm:@author/plugin"]}')

    def test_unknown_bundle_is_rejected_without_changes(self):
        before = {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        with self.assertRaises(ValueError):
            module.apply(self.root)
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()})

    def test_apply_cache_busting_idempotence_and_restore(self):
        html = self.html.read_bytes()
        with patch.object(module, 'BUNDLE_SHA256', hashlib.sha256(FIXTURE).hexdigest()):
            self.assertEqual(module.apply(self.root)['state'], 'applied')
            self.assertEqual(module.apply(self.root)['state'], 'already-applied')
        self.assertEqual(self.chunk.read_bytes(), FIXTURE, 'Old clients keep their original chunk')
        self.assertNotIn(self.chunk.name, self.html.read_text())
        receipt = json.loads((self.root / module.RECEIPT).read_text())
        new_chunk = self.root / receipt['files'][-1]['path']
        self.assertIn('children:__seepPluginLabelV1(e,_)', new_chunk.read_text())
        self.assertIn('{children:e.source}', new_chunk.read_text(), 'Detail identity stays complete')
        self.assertEqual((self.root / 'settings.json').read_text(), '{"packages":["npm:@author/plugin"]}')
        self.assertEqual(module.restore(self.root)['state'], 'restored')
        self.assertEqual(self.html.read_bytes(), html)
        self.assertTrue(new_chunk.exists(), 'Keep cached clients working after restore')

    def test_locally_modified_generated_files_are_preserved(self):
        with patch.object(module, 'BUNDLE_SHA256', hashlib.sha256(FIXTURE).hexdigest()):
            module.apply(self.root)
            self.html.write_text('local edit')
            with self.assertRaises(ValueError):
                module.apply(self.root)
            with self.assertRaises(ValueError):
                module.restore(self.root)
        self.assertEqual(self.html.read_text(), 'local edit')

    def test_restore_does_not_cross_host_versions(self):
        with patch.object(module, 'BUNDLE_SHA256', hashlib.sha256(FIXTURE).hexdigest()):
            module.apply(self.root)
        after = self.html.read_bytes()
        (self.root / 'package.json').write_text(json.dumps({'name': '@agegr/pi-web', 'version': '9.0.0'}))
        with self.assertRaises(ValueError):
            module.restore(self.root)
        self.assertEqual(self.html.read_bytes(), after)

    def test_unknown_host_version_is_preserved(self):
        (self.root / 'package.json').write_text(json.dumps({'name': '@agegr/pi-web', 'version': '9.0.0'}))
        with patch.object(module, 'BUNDLE_SHA256', hashlib.sha256(FIXTURE).hexdigest()):
            with self.assertRaises(ValueError):
                module.apply(self.root)
        self.assertEqual(self.chunk.read_bytes(), FIXTURE)


if __name__ == '__main__':
    unittest.main()
