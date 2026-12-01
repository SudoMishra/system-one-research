#!/usr/bin/env python3
"""Offline structural validation; does not pretend to verify remote sources."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
entries = json.loads((ROOT / 'sources/registry.json').read_text())
audit = json.loads((ROOT / 'sources/note-audit-2026-12-01.json').read_text())
assert len(audit) == len({a['slug'] for a in audit}) == len(entries), 'Incomplete or duplicate audit coverage'
audits = {a['slug']: a for a in audit}
assert set(audits) == {e['slug'] for e in entries}, 'Audit/registry coverage mismatch'
errors = []
required = ['Bibliographic metadata', 'Problem', 'Research contribution',
            'Novelty relative to prior work', 'Methodology',
            'Main findings and evaluation context', 'Limitations',
            'Remaining gaps and research opportunities', 'Related notes',
            'Source verification status']
assert sorted(e['essential'] for e in entries if e.get('essential')) == list(range(1, 19))
for key in ['slug', 'bibkey']:
    assert len({e[key] for e in entries}) == len(entries), f'Duplicate {key}'
bib = (ROOT / 'bibliography.bib').read_text()
for e in entries:
    note = ROOT / 'papers' / e['slug'] / 'notes.md'
    if not note.is_file():
        errors.append(f'Missing note: {note}')
        continue
    content = note.read_text()
    if f"**Authors:** {e['authors']}" not in content:
        errors.append(f'{e["slug"]}: registry/note authors mismatch')
    if e.get('conflict') and e['status'] != 'primary-source-conflict':
        errors.append(f'{e["slug"]}: recorded source conflict hidden by status')
    a = audits[e['slug']]
    if e['note_audit']['outcome'] != a['result'] or e['sections_checked'] != a['sections']:
        errors.append(f'{e["slug"]}: audit/registry mismatch')
    if f"Rechecked {a['checked']}: **{a['result']}**" not in content:
        errors.append(f'{e["slug"]}: note audit outcome missing')
    for heading in required:
        if '## ' + heading not in content:
            errors.append(f'{e["slug"]}: missing {heading}')
    if f"**Status:** `{e['status']}`" not in content:
        errors.append(f'{e["slug"]}: registry/note status mismatch')
    if e['url'] not in content:
        errors.append(f'{e["slug"]}: primary URL missing')
    if not re.search(r'@\w+\{' + re.escape(e['bibkey']) + ',', bib):
        errors.append(f'{e["slug"]}: bibliography entry missing')
    for field in ['authors', 'date', 'version', 'checked', 'sections_checked', 'metric_audit']:
        if not e.get(field):
            errors.append(f'{e["slug"]}: missing metadata {field}')
for md in ROOT.rglob('*.md'):
    if '_site' in md.relative_to(ROOT).parts:
        continue  # Generated publication links are checked by build_pages.py.
    for target in re.findall(r'\]\(([^)]+)\)', md.read_text()):
        if '://' in target or target.startswith('#') or target.startswith('mailto:'):
            continue
        path = target.split('#', 1)[0]
        if path and not (md.parent / path).exists():
            errors.append(f'{md.relative_to(ROOT)}: broken local link {target}')
for error in errors:
    print('ERROR:', error)
if errors:
    raise SystemExit(1)
assert len(list((ROOT / 'papers').glob('*/notes.md'))) == len(entries)
for filename in ['README.md', 'index.html', 'insights.html', 'state-of-systemone-research-2026-12-01.html',
                 'state-of-systemone-research-2026-12-01.md',
                 'state-of-systemone-research-2026-12-01-sources.md']:
    assert (ROOT / 'blog' / filename).is_file(), f'Missing blog document: {filename}'
for page in ROOT.rglob('*.html'):
    assert not re.search(r'\{\{[A-Z_]+\}\}', page.read_text()), f'Unfilled HTML template: {page}'
print(f'OK: {len(entries)} notes and audit records, exact 18-item coverage, metadata/status alignment, explicit conflict statuses, bibliography, blog documents and local links.')
