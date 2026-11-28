#!/usr/bin/env python3
"""Inspect domain content and external tools without installing or scanning targets.

Uses the original tool resolver and registry. Discovery is not execution proof;
--verify runs only the registry's local version/help probes.
"""
from __future__ import annotations
import argparse
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def inspect_domains(root: Path, selection: str = '', verify: bool = False) -> dict:
    catalog = json.loads((root / 'Tool/prompts/runtime/domain-catalog.json').read_text(encoding='utf-8'))
    domains = catalog['domains']
    if selection:
        domains = [d for d in domains if selection.casefold() in {d['id'].casefold(), d['name'].casefold(), d['skill'].casefold()}]
        if not domains:
            raise ValueError('Unknown domain: ' + selection)
    wanted = sorted({tid for d in domains for tid in d.get('toolIds', [])})
    spec = importlib.util.spec_from_file_location('seep_domain_tool_resolver', root / 'Tool/mcp/tool_resolver.py')
    resolver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(resolver)
    tools = resolver.external_tool_report(str(root), verify=verify, only=wanted) if wanted else {'tools': {}}
    entries = []
    for domain in domains:
        skill = root / 'Tool/skill' / domain['skill']
        names = domain.get('toolIds', [])
        resolved = {tid: tools['tools'].get(tid, {'id': tid, 'state': 'UNREGISTERED', 'verified': False}) for tid in names}
        absent = [tid for tid, state in resolved.items() if state['state'] != 'READY']
        manual = domain.get('manualRequirements', [])
        tooling = ('DEGRADED' if absent else 'VERIFIED' if verify and all(t.get('verified') for t in resolved.values()) else 'DISCOVERED')
        if manual:
            tooling = 'MANUAL_CHECK_REQUIRED' if not absent else 'DEGRADED'
        entries.append({
            'id': domain['id'], 'name': domain['name'], 'title': domain['title'],
            'content': 'PRESENT' if (skill / 'SKILL.md').is_file() else 'MISSING',
            'references': len(list((skill / 'references').rglob('*.md'))) if (skill / 'references').is_dir() else 0,
            'scripts': len([p for p in (skill / 'scripts').rglob('*') if p.is_file() and '__pycache__' not in p.parts]) if (skill / 'scripts').is_dir() else 0,
            'tooling': tooling, 'unavailable_tools': absent, 'tools': resolved,
            'manual_requirements': manual,
        })
    return {
        'schema': 1, 'root': str(root), 'verified_version_probes': verify,
        'note': 'Tool paths and version probes do not prove a whole workflow, remote permission, device access, or license availability.',
        'domains': entries,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--domain', default='', help='Route id or skill name; omitted means all domains')
    parser.add_argument('--verify', action='store_true', help='Run local registry version/help probes only')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--require-tools', action='store_true', help='Fail if the selected workflow has missing tools or manual prerequisites')
    args = parser.parse_args()
    try:
        report = inspect_domains(args.root.resolve(), args.domain, args.verify)
    except (OSError, ValueError, KeyError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print('Domain content and tool availability (no target analyzed):')
        for entry in report['domains']:
            unavailable = ', '.join(entry['unavailable_tools']) or '-'
            print(f"{entry['id']:7} {entry['name']:38} {entry['content']:7} refs={entry['references']:3} scripts={entry['scripts']:3} {entry['tooling']:23} missing={unavailable}")
            for requirement in entry['manual_requirements']:
                print('        manual: ' + requirement)
        print(report['note'])
    if any(e['content'] == 'MISSING' for e in report['domains']):
        return 1
    if args.require_tools and any(e['tooling'] in ('DEGRADED', 'MANUAL_CHECK_REQUIRED') for e in report['domains']):
        return 1
    return 0


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    raise SystemExit(main())
