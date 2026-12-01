#!/usr/bin/env python3
"""Build a visual research review with the complete Markdown report as a reference.

Requires Python-Markdown (python3 -m pip install Markdown).
"""

import html
import json
import math
import re
from pathlib import Path

try:
    import markdown
except ImportError as exc:
    raise SystemExit('Install the renderer with: python3 -m pip install Markdown') from exc

ROOT = Path(__file__).resolve().parents[1]
BLOG = ROOT / 'blog'
REPORT = 'state-of-systemone-research-2026-12-01.md'
SOURCES = 'state-of-systemone-research-2026-12-01-sources.md'


def render_document(source, prefix):
    renderer = markdown.Markdown(extensions=['tables', 'fenced_code', 'toc'],
                                 extension_configs={'toc': {'baselevel': 1}})
    body = renderer.convert(source)
    ids = re.findall(r'\bid="([^"]+)"', body)
    for anchor in sorted(ids, key=len, reverse=True):
        body = body.replace(f'id="{anchor}"', f'id="{prefix}{anchor}"')
        body = body.replace(f'href="#{anchor}"', f'href="#{prefix}{anchor}"')
    toc = [(f'{prefix}{item["id"]}', item['name']) for item in renderer.toc_tokens]
    # Tables scroll independently on narrow viewports instead of widening the page.
    body = body.replace('<table>', '<div class="table-scroll" tabindex="0" role="region" aria-label="Scrollable comparison table"><table>')
    body = body.replace('</table>', '</table></div>')
    # Keep links to the companion and conflict record readable inside one HTML file.
    body = body.replace(f'href="{SOURCES}"', 'href="#sources"')
    body = body.replace(f'href="{REPORT}"', 'href="#report-start"')
    body = body.replace('href="../sources/conflicts.md"', 'href="#evidence-conflicting-representations"')
    return body, toc


def build():
    report = (BLOG / REPORT).read_text()
    sources = (BLOG / SOURCES).read_text()
    # Metadata is presented in the page header; the article prose remains unchanged.
    title, _, remainder = report.partition('\n')
    title = title.removeprefix('# ').strip()
    report_body = re.sub(r'^\s*\*1 December 2026[^\n]*\*\s*\n', '', remainder, count=1)
    sources_body = sources.partition('\n')[2]
    article_html, contents = render_document(report_body, 'article-')
    evidence_html, _ = render_document(sources_body, 'evidence-')
    article_html = article_html.replace(
        '<p><strong>The strongest case', '<p class="thesis"><strong>The strongest case', 1)
    visual_article = (ROOT / 'templates/research-blog-article.html.fragment').read_text()
    chapters = re.findall(r'<section id="([^"]+)" data-nav="([^"]+)">', visual_article)
    contents_html = '\n'.join(
        f'<li><a href="#{html.escape(anchor)}">{html.escape(label)}</a></li>'
        for anchor, label in chapters)
    entries = json.loads((ROOT / 'sources/registry.json').read_text())
    labels = {
        'primary-sections-checked': 'Selected sections',
        'primary-page-checked': 'Author page',
        'primary-abstract-checked': 'Abstract / introduction',
        'primary-source-conflict': 'Source conflict',
    }
    paper_rows = []
    for entry in entries:
        theme = entry['theme']
        authors = entry['authors']
        first_author = authors.split(',')[0]
        author_label = first_author + (' and colleagues' if ',' in authors else '')
        conflict = ' conflict' if entry['status'] == 'primary-source-conflict' else ''
        search = html.escape(' '.join([entry['title'], authors, theme]).lower(), quote=True)
        paper_rows.append(
            f'<tr data-theme="{html.escape(theme)}" data-search="{search}">'
            f'<th scope="row"><a class="paper-title" href="{html.escape(entry.get("reviewed_url", entry["url"]))}">{html.escape(entry["title"])}</a>'
            f'<span class="paper-author">{html.escape(author_label)}</span></th>'
            f'<td>{html.escape(theme.replace("-", " "))}</td>'
            f'<td>{html.escape(entry["kind"].replace("-", " "))}</td>'
            f'<td><a class="source-badge{conflict}" href="../papers/{entry["slug"]}/notes.md">{labels[entry["status"]]}</a></td></tr>'
        )
    theme_options = ''.join(
        f'<option value="{html.escape(theme)}">{html.escape(theme.replace("-", " ").capitalize())}</option>'
        for theme in sorted({entry['theme'] for entry in entries}))
    visual_article = visual_article.replace('{{PAPER_ROWS}}', '\n'.join(paper_rows))
    visual_article = visual_article.replace('{{THEME_OPTIONS}}', theme_options)
    reading_minutes = math.ceil(len(re.findall(r'\b[\w’-]+\b', report)) / 230)
    substitutions = {
        'TITLE': html.escape(title),
        'ARTICLE': article_html,
        'VISUAL_ARTICLE': visual_article,
        'EVIDENCE': evidence_html,
        'CONTENTS': contents_html,
        'READING_MINUTES': str(reading_minutes),
        'REPORT_FILENAME': REPORT,
        'SOURCES_FILENAME': SOURCES,
        'NOTE_COUNT': str(len(entries)),
    }
    page = (ROOT / 'templates/research-blog.html.template').read_text()
    for key, value in substitutions.items():
        page = page.replace('{{' + key + '}}', value)
    assert not re.search(r'\{\{[A-Z_]+\}\}', page), 'Unresolved template field'
    # Both entry points contain the full article directly, without a runtime fetch.
    for filename in ['state-of-systemone-research-2026-12-01.html', 'index.html']:
        destination = BLOG / filename
        destination.write_text(page)
        print(f'Built {destination.relative_to(ROOT)} ({len(page.encode()):,} bytes; {len(chapters)} visual chapters; {len(contents)} reference sections).')


if __name__ == '__main__':
    build()
