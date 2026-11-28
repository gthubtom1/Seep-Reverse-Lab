import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
import { setImmediate } from 'node:timers/promises';
import { test } from 'node:test';

const source = readFileSync(new URL('../lib/client.js', import.meta.url), 'utf8');
const API = '/seep-workbench/api';
const status = (on = false) => ({ ok: true, lab: { enabled: true, injecting: on, forced: false, activeSessions: on ? 1 : 0 } });

// Execute the real client module and event handlers. No DOM, network or DSH needed.
function mount(slot, initial = status(), hostForm = false) {
  const values = [];
  const effects = [];
  const pending = [];
  const slots = new Map();
  const requests = [];
  let cursor = 0;
  let dirty = false;
  let tree;
  let server = initial;
  let getError = null;
  let postFailure = false;
  const React = {
    createElement: (type, props, ...children) => ({ type, props: props ?? {}, children: children.flat(Infinity) }),
    useState(initialValue) {
      const index = cursor++;
      if (!(index in values)) values[index] = typeof initialValue === 'function' ? initialValue() : initialValue;
      return [values[index], (value) => {
        values[index] = typeof value === 'function' ? value(values[index]) : value;
        dirty = true;
      }];
    },
    useEffect(callback, deps) {
      const index = cursor++;
      const previous = effects[index];
      if (!previous || deps.some((dep, i) => !Object.is(dep, previous.deps[i]))) {
        pending.push(() => {
          previous?.cleanup?.();
          effects[index] = { deps, cleanup: callback() };
        });
      }
    },
    useCallback(callback, deps) {
      const index = cursor++;
      if (!values[index] || deps.some((dep, i) => !Object.is(dep, values[index].deps[i]))) values[index] = { callback, deps };
      return values[index].callback;
    },
  };
  let client;
  runInNewContext(source, {
    window: { __ModuleLoader__: { load: ({ factory }) => { client = factory((name) => name === 'react' ? React : {}); } } },
    fetch: async (url, options = {}) => {
      const method = options.method ?? 'GET';
      const body = options.body ? JSON.parse(options.body) : undefined;
      requests.push({ url, method, body, options });
      assert.equal(url, API);
      assert.equal(options.credentials, 'same-origin');
      if (method === 'GET') {
        assert.equal(options.cache, 'no-store');
        if (getError) throw getError;
        return { ok: true, json: async () => structuredClone(server) };
      }
      assert.equal(method, 'POST');
      if (postFailure) return { ok: false, status: 409, json: async () => ({ ok: true }) };
      server = { ...server, lab: { ...server.lab, forced: body.active, injecting: body.active } };
      return { ok: true, json: async () => ({ ok: true, lab: structuredClone(server.lab) }) };
    },
  });
  const snap = { revision: 0, value: { labGate: true } };
  const form = { getSnapshot: () => snap, subscribe: () => () => {}, mutate: async () => true };
  client.apply({
    slots: { inject: (_name, callback) => callback(), register: ({ name }, component) => slots.set(name, component) },
    configForms: { get: () => form },
  });
  const Component = slots.get(slot);
  assert.ok(Component);
  const props = hostForm ? { form: { state: snap, mutate: form.mutate } } : {};
  function render() {
    cursor = 0;
    dirty = false;
    tree = Component(props);
    while (pending.length) pending.shift()();
  }
  async function flush() {
    await setImmediate();
    for (let i = 0; dirty && i < 5; i++) { render(); await setImmediate(); }
    assert.equal(dirty, false, 'component settles');
  }
  function nodes(node = tree) {
    if (!node || typeof node !== 'object') return [];
    return [node, ...node.children.flatMap((child) => nodes(child))];
  }
  const button = () => nodes().find((node) => node.type === 'button' &&
    (node.children.includes('Lab') || node.children.some((child) => typeof child === 'string' && /^(进入|退出) lab$/.test(child))));
  render();
  return {
    requests, flush, button,
    setServer(value) { server = value; },
    failGet() { getError = new Error('offline status'); },
    failPost() { postFailure = true; },
    text: () => nodes().flatMap((node) => node.children.filter((child) => typeof child === 'string')).join('\n'),
    async click() { assert.ok(button()); button().props.onClick(); await flush(); },
    dispose() { for (const effect of effects) effect?.cleanup?.(); },
  };
}

for (const [label, slot, hostForm] of [
  ['resident button', 'conversation.input.right', false],
  ['settings section', 'settings.section', false],
  ['plugin config panel', 'plugins.row.config', true],
]) {
  test(`${label}: refresh before deciding toggle after text enter/exit`, async () => {
    const ui = mount(slot, status(), hostForm);
    await ui.flush();
    ui.setServer(status(true)); // Text command changed the host since mount.
    await ui.click();
    assert.deepEqual(ui.requests.map((r) => r.method), ['GET', 'GET', 'POST']);
    assert.deepEqual(ui.requests.at(-1).body, { action: 'lab', active: false, enabled: true });
    ui.setServer(status(true));
    await ui.click();
    ui.setServer(status(false)); // Text exit while the displayed switch is on.
    await ui.click();
    assert.deepEqual(ui.requests.slice(-2).map((r) => r.method), ['GET', 'POST']);
    assert.equal(ui.requests.at(-1).body.active, true);
    const scope = `${ui.button().props.title ?? ''}\n${ui.text()}`;
    assert.match(scope, /DSH 实例/);
    assert.match(scope, /新会话也继承/);
    assert.match(scope, /当前会话/);
    ui.dispose();
  });

  test(`${label}: failed fresh GET sends no POST`, async () => {
    const ui = mount(slot, status(), hostForm);
    await ui.flush();
    ui.failGet();
    await ui.click();
    assert.deepEqual(ui.requests.map((r) => r.method), ['GET', 'GET']);
    assert.match(`${ui.button().props.title ?? ''}\n${ui.text()}`, /offline status/);
    ui.dispose();
  });

  test(`${label}: forced mode with no sessions toggles off; HTTP failure is shown`, async () => {
    const ui = mount(slot, status(), hostForm);
    await ui.flush();
    ui.setServer({ ...status(), lab: { ...status().lab, forced: true } });
    ui.failPost();
    await ui.click();
    assert.equal(ui.requests.at(-1).body.active, false);
    assert.match(`${ui.button().props.title ?? ''}\n${ui.text()}`, /409/);
    ui.dispose();
  });
}
