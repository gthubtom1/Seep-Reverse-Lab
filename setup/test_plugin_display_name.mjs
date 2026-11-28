import assert from 'node:assert/strict';
import test from 'node:test';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { pluginDisplayName: label } = require('./pi-web/plugin-display-name.cjs');

test('npm sources display short names while pinned identities stay untouched', () => {
  for (const [source, expected] of [
    ['npm:pi-open-tui', 'pi-open-tui'],
    ['npm:@juicesharp/rpiv-todo', 'rpiv-todo'],
    ['npm:@narumitw/pi-btw@1.2.3', 'pi-btw'],
  ]) {
    const pkg = Object.freeze({ source });
    assert.equal(label(pkg, [pkg]), expected);
    assert.equal(pkg.source, source);
  }
});

test('local metadata wins; otherwise Windows and Unix paths display the entry name', () => {
  assert.equal(label({ source: String.raw`plugin-src\agent-plugins\plugins\pi\my-plugin` }), 'my-plugin');
  assert.equal(label({ source: String.raw`C:\plugins\my-plugin\index.ts` }), 'my-plugin');
  assert.equal(label({ source: '/plugins/my-extension.ts' }), 'my-extension');
  assert.equal(label({ source: '/plugins/directory', packageName: '@author/friendly-plugin' }), 'friendly-plugin');
  assert.equal(label({ source: 'git:https://github.com/author/plugin.git' }), 'plugin');
});

test('same-name packages retain author information', () => {
  const a = { source: 'npm:@alice/plugin' }, b = { source: 'npm:@bob/plugin' };
  assert.equal(label(a, [a, b]), 'plugin (@alice)');
  assert.equal(label(b, [a, b]), 'plugin (@bob)');
  assert.equal(label(a, [a, { ...a, scope: 'project' }]), 'plugin');
});

test('ambiguous local owners fall back to complete sources', () => {
  const a = { source: '/one/pi/plugin' }, b = { source: '/two/pi/plugin' };
  assert.equal(label(a, [a, b]), 'plugin (/one/pi/plugin)');
  assert.notEqual(label(a, [a, b]), label(b, [a, b]));
});
