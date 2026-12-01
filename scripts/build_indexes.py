#!/usr/bin/env python3
"""Regenerate navigation, BibTeX and the audit ledger from curated metadata."""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
entries = json.loads((ROOT / 'sources/registry.json').read_text())


def link(e, prefix=''):
    return f"[{e['title']}]({prefix}papers/{e['slug']}/notes.md)"


essential = sorted((e for e in entries if e.get('essential')), key=lambda e: e['essential'])
additional = sorted((e for e in entries if not e.get('essential')), key=lambda e: (e['theme'], e['title']))
index = ['# Bibliography and note index', '',
         'Checked 2026-12-01. Essential order is the exact checklist supplied by the user.', '',
         'All quantitative results are author-reported. Read the [verification ledger](sources/verification-status.md), [35-note audit](sources/note-audit-2026-12-01.md) and [source conflicts](sources/conflicts.md) before citing.', '',
         '## Essential 18 resources', '', '| # | Note | Type | Verification |', '|---|---|---|---|']
for e in essential:
    index.append(f"| {e['essential']} | {link(e)} | {e['kind']} | `{e['status']}` |")
index += ['', 'NestOne (#17) is the method name in the adaptive-computation paper, not a second paper.', '',
          '## Additional notes', '', '| Note | Theme | Type | Verification |', '|---|---|---|---|']
for e in additional:
    index.append(f"| {link(e)} | {e['theme']} | {e['kind']} | `{e['status']}` |")
index += ['', '## Other resources', '', '[Discovery catalogues, official documentation, model cards and unresolved leads](resources/README.md).', '',
          '## Working synthesis', '', '[Landscape](synthesis/research-landscape.md) · [taxonomy](synthesis/architecture-taxonomy.md) · [findings](synthesis/established-findings.md) · [tensions](synthesis/contradictory-findings.md) · [gaps](synthesis/open-research-gaps.md).', '']
(ROOT / 'INDEX.md').write_text('\n'.join(index))


def bib_escape(value):
    return str(value).replace('\\', '\\textbackslash{}').replace('&', '\\&').replace('%', '\\%').replace('_', '\\_')


def author_list(authors):
    # Keep names as supplied by the primary record, including surname particles.
    return ' and '.join(authors.split(', '))


bib = ['% Generated from sources/registry.json; checked 2026-12-01.',
       '% Preprints and website claims are not treated as verified conference acceptances.', '']
for e in sorted(entries, key=lambda e: e['bibkey']):
    fields = {'title': e['title'], 'author': author_list(e['authors']), 'year': e['year'], 'url': e['reviewed_url']}
    if e.get('id'):
        fields.update(eprint=e['id'], archivePrefix='arXiv', version=e['version'])
    if e.get('doi'):
        fields['doi'] = e['doi']
    fields['note'] = f"{e['venue']}. Reviewed {e['checked']}; {e['status']}. {e['sections_checked']}"
    kind = 'inproceedings' if e['kind'] == 'conference-paper' else 'misc'
    if kind == 'inproceedings':
        fields['booktitle'] = e['venue']
    bib.append('@' + kind + '{' + e['bibkey'] + ',')
    for key, value in fields.items():
        bib.append('  ' + key + ' = {' + bib_escape(value) + '},')
    bib += ['}', '']
(ROOT / 'bibliography.bib').write_text('\n'.join(bib))

counts = Counter(e['status'] for e in entries)
ledger = ['# Source verification ledger', '', 'Audit date: 2026-12-01. No independent replication was attempted.', '',
          'All 35 notes received a second claim-level review; see the [audit report](note-audit-2026-12-01.md) and [structured audit](note-audit-2026-12-01.json). Statuses describe inspection depth, not replication or publication readiness.', '',
          '## Status definitions', '',
          '- `primary-abstract-checked`: source identity, metadata and abstract inspected; no full-table audit.',
          '- `primary-page-checked`: author/publisher page inspected; manuscript-level conclusions remain limited.',
          '- `primary-sections-checked`: selected named body sections/tables inspected; not an exhaustive audit.',
          '- `primary-source-conflict`: identity established, but primary representations disagree; publication use requires resolution.',
          '- `unverified`: reserved for unresolved identities or claims. Open leads and failed resources are listed separately.', '',
          '## Collection counts', '']
for status, count in sorted(counts.items()):
    ledger.append(f'- `{status}`: {count}')
ledger += ['', f"Total notes: {len(entries)}; essential resources: {len(essential)}. Blogs and surveys are explicitly typed.", '',
           '## Per-note evidence', '', '| Note | Status | Inspected material | Next boundary |', '|---|---|---|---|']
for e in sorted(entries, key=lambda e: (e.get('essential') or 999, e['slug'])):
    ledger.append(f"| {link(e, '../')} | `{e['status']}` | {e['sections_checked']} | {e['metric_audit']} |")
ledger += ['', '## General limitations', '',
           'URL resolution does not validate every claim. No paper code, dataset integrity, contamination claim or training run has been independently reproduced. Abstract-only notes retain exact abstract values but mark missing evaluation details. No unavailable metrics are invented.', '',
           'See [conflicts](conflicts.md), [handoff provenance](handoff-context.md) and [other resources/unverified leads](../resources/README.md). Full-text table/figure auditing and publisher acceptance checks remain open where stated.', '']
(ROOT / 'sources/verification-status.md').write_text('\n'.join(ledger))
print(f'Generated index, bibliography and verification ledger for {len(entries)} notes.')
