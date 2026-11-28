#!/usr/bin/env node
// Run explicitly against an installed Pi package, without creating a model/session:
// node packages/seep-lab/test/pi-resource-smoke.mjs <pi-coding-agent-package-root>
import assert from 'node:assert/strict';
import { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync, appendFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { basename, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { verifyPayloadChain } from './pi-payload-chain.mjs';

const packageRoot = process.argv[2] || process.env.PI_SMOKE_PACKAGE_ROOT;
assert.ok(packageRoot, 'Pass the installed pi-coding-agent package root');
const { DefaultResourceLoader, SettingsManager, loadSkills } = await import(pathToFileURL(join(resolve(packageRoot), 'dist/index.js')).href);
const repoRoot = fileURLToPath(new URL('../../../', import.meta.url));
const sourceExtension = join(repoRoot, 'Tool/prompts/extensions/security-audit-interceptor.ts');
const sourceDisciplineFile = join(repoRoot, 'Tool/prompts/SYSTEM.md');
const sourceDiscipline = readFileSync(sourceDisciplineFile, 'utf8').trim();
assert.match(sourceDiscipline, /## 多领域调度与分类/);
const catalog = JSON.parse(readFileSync(join(repoRoot, 'Tool/prompts/runtime/domain-catalog.json'), 'utf8'));
const skills = [...new Set(catalog.domains.map((domain) => domain.skill))];
assert.ok(skills.length > 0, 'canonical catalog should name deployed skills');
const scratch = mkdtempSync(join(tmpdir(), 'seep-pi-resource-smoke-'));

try {
  const workspace = join(scratch, 'workspace');
  const sourceAgent = join(scratch, 'source-agent');
  const installedAgent = join(scratch, 'installed-agent');
  for (const dir of [workspace, sourceAgent, join(installedAgent, 'extensions')]) mkdirSync(dir, { recursive: true });
  const installedExtension = join(installedAgent, 'extensions/security-audit-interceptor.ts');
  cpSync(sourceExtension, installedExtension);
  cpSync(join(repoRoot, 'Tool/prompts/runtime'), join(installedAgent, 'runtime'), { recursive: true });
  const installedDisciplineFile = join(installedAgent, 'seep-system.md');
  cpSync(sourceDisciplineFile, installedDisciplineFile);
  // Distinguish this profile from source/cwd/global copies without touching them.
  appendFileSync(installedDisciplineFile, '\n<!-- isolated Pi installed-profile discipline fixture -->\n', 'utf8');
  const installedDiscipline = readFileSync(installedDisciplineFile, 'utf8').trim();
  writeFileSync(join(installedAgent, 'SYSTEM.md'), 'WRONG: lower-priority profile fallback', 'utf8');
  mkdirSync(join(workspace, 'Tool/prompts'), { recursive: true });
  writeFileSync(join(workspace, 'Tool/prompts/SYSTEM.md'), 'WRONG: cwd fallback discipline', 'utf8');
  for (const skill of skills) {
    const source = join(repoRoot, 'Tool/skill', skill);
    assert.ok(existsSync(join(source, 'SKILL.md')), `Missing source skill ${skill}`);
    cpSync(source, join(installedAgent, 'skills', basename(skill)), { recursive: true });
  }

  const results = [];
  for (const spec of [
    { label: 'source', agentDir: sourceAgent, extension: sourceExtension, discipline: sourceDiscipline,
      skillPaths: skills.map((skill) => join(repoRoot, 'Tool/skill', skill)) },
    { label: 'temporary-install', agentDir: installedAgent, extension: installedExtension, discipline: installedDiscipline,
      skillPaths: [] },
  ]) {
    const loader = new DefaultResourceLoader({
      cwd: workspace, agentDir: spec.agentDir,
      settingsManager: SettingsManager.inMemory({ packages: [] }),
      additionalExtensionPaths: [spec.extension], additionalSkillPaths: spec.skillPaths,
      noContextFiles: true, noPromptTemplates: true, noThemes: true,
    });
    await loader.reload();
    const loaded = loader.getExtensions();
    assert.deepEqual(loaded.errors, [], `${spec.label} extension load errors`);
    assert.equal(loaded.extensions.length, 1, `${spec.label} extension count`);
    for (const event of ['input', 'session_start', 'session_shutdown', 'session_tree', 'agent_settled', 'before_agent_start', 'context', 'before_provider_request']) {
      assert.ok(loaded.extensions[0].handlers.get(event)?.length, `${spec.label}: ${event} is registered by the official loader`);
    }
    // Invoke hooks registered by the actual loader; bare Lab commands need no
    // model/session runtime actions, so no registration stub or model is created.
    const extension = loaded.extensions[0];
    const ctx = { hasUI: false, cwd: workspace, isIdle: () => true };
    const beforeEvent = { type: 'before_agent_start', messageType: 'user', prompt: 'continue',
      systemPrompt: `Isolated native Pi prompt: ${spec.label}` };
    const runHook = async (name, event) => {
      let result;
      for (const handler of extension.handlers.get(name) ?? []) result = await handler(event, ctx);
      return result;
    };
    await runHook('session_start', { type: 'session_start', reason: 'startup' });
    assert.equal(await runHook('before_agent_start', beforeEvent), undefined, `${spec.label} inactive discipline`);
    await runHook('input', { type: 'input', text: 'lab:', source: 'interactive' });
    const originalCwd = process.cwd();
    let activated;
    try {
      // A conflicting cwd file detects accidental use of the cwd fallback.
      process.chdir(workspace);
      activated = await runHook('before_agent_start', beforeEvent);
    } finally { process.chdir(originalCwd); }
    assert.equal(activated.systemPrompt, `${beforeEvent.systemPrompt}\n\n${spec.discipline}`, `${spec.label} relative discipline`);
    assert.match(activated.systemPrompt, /## 多领域调度与分类/, `${spec.label} current multi-domain instructions`);
    await runHook('input', { type: 'input', text: 'exit lab', source: 'interactive' });
    assert.equal(await runHook('before_agent_start', beforeEvent), undefined, `${spec.label} exited discipline`);
    const discovered = loader.getSkills();
    assert.equal(discovered.skills.length, skills.length, `${spec.label} skill count`);
    assert.ok(discovered.skills.every((skill) => skill.description.trim()), `${spec.label} skill descriptions`);
    assert.deepEqual(discovered.diagnostics, [], `${spec.label} skill diagnostics`);
    const native = loadSkills({ cwd: workspace, agentDir: spec.agentDir,
      skillPaths: spec.skillPaths, includeDefaults: spec.label === 'temporary-install' });
    assert.equal(native.skills.length, skills.length, `${spec.label} native skill loader`);
    assert.deepEqual(native.diagnostics, [], `${spec.label} native skill diagnostics`);
    const payloadChain = await verifyPayloadChain({ packageRoot, loaded, workspace, discipline: spec.discipline });
    results.push({ layout: spec.label, extensions: loaded.extensions.length, skills: discovered.skills.length,
      descriptions: discovered.skills.filter((skill) => skill.description.trim()).length,
      extensionErrors: loaded.errors.length, skillDiagnostics: discovered.diagnostics.length,
      relativeDiscipline: true, multiDomainDiscipline: true, payloadChain });
  }
  console.log(JSON.stringify({ piVersion: JSON.parse(readFileSync(join(packageRoot, 'package.json'), 'utf8')).version,
    loader: 'DefaultResourceLoader + native loadSkills', modelStarted: false, results }, null, 2));
} finally {
  rmSync(scratch, { recursive: true, force: true });
}
