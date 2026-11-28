#!/usr/bin/env node
/** Seep domain routing CLI. JSON adapter for the original rule engine, using the shared domain catalog. */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const repoRoot = path.resolve(__dirname, '../..');
const catalogPath = path.join(repoRoot, 'Tool/prompts/runtime/domain-catalog.json');

function readCatalog() {
  const catalog = JSON.parse(fs.readFileSync(catalogPath, 'utf8'));
  if (catalog.schema !== 1 || !Array.isArray(catalog.domains)) throw new Error('Unsupported domain catalog');
  return catalog;
}
function checkCatalog(catalog) {
  const errors = [];
  const ids = new Set();
  const priorities = new Set(catalog.priority || []);
  for (const entry of catalog.domains) {
    if (ids.has(entry.id)) errors.push(`Duplicate route id: ${entry.id}`);
    ids.add(entry.id);
    if (!priorities.has(entry.id)) errors.push(`Missing priority: ${entry.id}`);
    if (typeof entry.skill !== 'string' || entry.skill.includes('..') || path.isAbsolute(entry.skill)) {
      errors.push(`Invalid skill path: ${entry.id}`);
      continue;
    }
    const source = path.join(repoRoot, 'Tool/skill', entry.skill, 'SKILL.md');
    if (!fs.existsSync(source)) errors.push(`Missing skill: ${entry.id} -> ${entry.skill}`);
    if (!Array.isArray(entry.keywords) || !entry.keywords.length) errors.push(`Missing aliases: ${entry.id}`);
  }
  for (const id of priorities) if (!ids.has(id)) errors.push(`Unknown priority: ${id}`);
  if (!ids.has(catalog.fallbackId)) errors.push('Missing fallback route');
  if (catalog.legacyInventory) {
    const sources = new Set();
    for (const record of catalog.legacyInventory.skills || []) {
      if (sources.has(record.source)) errors.push(`Duplicate legacy source: ${record.source}`);
      sources.add(record.source);
      if (!/^[a-f0-9]{64}$/i.test(record.sourceSkillSha256 || '')) errors.push(`Missing legacy hash: ${record.source}`);
      if (!record.routes?.length) errors.push(`Legacy source has no route: ${record.source}`);
      for (const id of record.routes || []) {
        const domain = catalog.domains.find(d => d.id === id);
        if (!domain || domain.skill !== record.skill) errors.push(`Legacy mapping mismatch: ${record.source} -> ${id}`);
      }
    }
    const controller = catalog.legacyInventory.controller;
    if (!controller || !catalog.domains.some(d => d.skill === controller.skill)) errors.push('Legacy controller target missing');
  }
  if (errors.length) throw new Error(errors.join('\n'));
  return { routes: ids.size, skills: new Set(catalog.domains.map(e => e.skill)).size };
}
function route(hint, catalog = readCatalog()) {
  // Optional CLI mirrors master-route.ps1: each matching rule adds one point;
  // priority breaks ties. Input labels used by Pi/DSH do not dispatch this CLI.
  const text = String(hint || '').toLowerCase();
  const matches = (pattern) => new RegExp(pattern, 'i').test(text);
  const scores = new Map();
  for (const entry of catalog.domains) {
    for (const rule of entry.matchRules || []) {
      if (!rule.must || !matches(rule.must)) continue;
      if (rule.mustAll && !rule.mustAll.every(matches)) continue;
      if (rule.exclude && matches(rule.exclude)) continue;
      scores.set(entry.id, (scores.get(entry.id) || 0) + 1);
    }
  }
  let primaryId = catalog.fallbackId, maximum = -1;
  for (const id of catalog.priority || []) {
    if (scores.has(id) && scores.get(id) > maximum) {
      primaryId = id; maximum = scores.get(id);
    }
  }
  const primary = catalog.domains.find(e => e.id === primaryId);
  const candidates = [...scores].map(([id, score]) => ({ ...catalog.domains.find(e => e.id === id), score }));
  if (!primary) throw new Error('No primary or fallback domain');
  const sourceSkill = path.join(repoRoot, 'Tool/skill', primary.skill, 'SKILL.md');
  if (!fs.existsSync(sourceSkill)) throw new Error(`Selected skill is missing: ${sourceSkill}`);
  return {
    schema: 1,
    hint,
    primary: primary.id,
    primary_label: primary.title,
    primary_skill: `skills/${primary.name}/SKILL.md`,
    source_skill: sourceSkill,
    confidence: !scores.size ? 'low' : scores.size === 1 ? 'high' : 'medium',
    candidates: candidates.map(entry => ({
      id: entry.id, title: entry.title, skill: entry.skill, score: entry.score,
    })),
    note: 'Route selection is a task hint; it does not assert a vulnerability or installed external tools.',
  };
}
function routeScope(result, projectRoot) {
  const oneLine = value => String(value).replace(/[\r\n\u2028\u2029]+/g, ' ').trim();
  return [
    '# Seep multi-domain route (PRIMARY)', '',
    `- created: ${new Date().toISOString()}`,
    '- package: seep-reverse-lab',
    `- hint: ${oneLine(result.hint)}`,
    `- primary: ${result.primary}`,
    `- primary_label: ${result.primary_label}`,
    `- primary_skill: ${result.primary_skill}`,
    `- primary_source: ${result.source_skill}`,
    `- confidence: ${result.confidence}`,
    `- project_root: ${oneLine(projectRoot)}`,
    `- secondary: ${result.candidates.filter(e => e.id !== result.primary).map(e => `skills/${e.skill.split('/').pop()}/SKILL.md`).join(', ') || '(none)'}`,
    '', '## Open next', '',
    `1. ${path.join(repoRoot, 'Tool/skill/softseep/SKILL.md')}`,
    `2. ${result.source_skill}`,
    '', '## Notes', '',
    '- The detailed references and scripts are loaded only when the selected skill requires them.',
    '- Low confidence requires checking the actual input artifacts before execution.',
    '- The source path above is in this repository; primary_skill is the flattened Pi installation path.',
    '',
  ].join('\n');
}
function main(argv) {
  const options = { hint: '', projectRoot: process.cwd(), outDir: '' };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === '--json') options.json = true;
    else if (arg === '--check') options.check = true;
    else if (arg === '--hint' || arg === '--project-root' || arg === '--out-dir' || arg === '--hint-file') {
      if (i + 1 >= argv.length) throw new Error(`Missing value for ${arg}`);
      const value = argv[++i];
      if (arg === '--hint') options.hint = value;
      else if (arg === '--hint-file') options.hint = fs.readFileSync(value, 'utf8').replace(/^\uFEFF/, '');
      else if (arg === '--project-root') options.projectRoot = path.resolve(value);
      else options.outDir = path.resolve(value);
    } else if (arg === '--help' || arg === '-h') {
      console.log('node Tool/scripts/domain-route.cjs --hint "task" [--json] [--out-dir DIR] [--project-root DIR]\n--check validates catalog paths without running analysis or external tools.');
      return;
    } else throw new Error(`Unknown argument: ${arg}`);
  }
  const catalog = readCatalog();
  if (options.check) {
    console.log(JSON.stringify({ ok: true, ...checkCatalog(catalog) }));
    return;
  }
  const result = route(options.hint, catalog);
  if (options.outDir) {
    fs.mkdirSync(options.outDir, { recursive: true });
    fs.writeFileSync(path.join(options.outDir, 'route-scope.md'), '\uFEFF' + routeScope(result, options.projectRoot), 'utf8');
    fs.writeFileSync(path.join(options.outDir, 'route.json'), JSON.stringify(result, null, 2) + '\n', 'utf8');
  }
  console.log(options.json ? JSON.stringify(result, null, 2) : `PRIMARY -> ${result.source_skill}\n${result.primary_label} | confidence: ${result.confidence}${options.outDir ? `\nWrote ${options.outDir}/route-scope.md` : ''}`);
}
if (require.main === module) {
  try { main(process.argv.slice(2)); }
  catch (error) { console.error(`ERROR: ${error.message}`); process.exitCode = 2; }
}
module.exports = { readCatalog, checkCatalog, route, routeScope, main };
