#!/usr/bin/env python3
"""Build the visual overview and a dedicated, detailed research insights page.

Requires Python-Markdown (python3 -m pip install Markdown).
"""

import html
import json
import re
from pathlib import Path

from build_insights import assemble_insights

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
    evidence_html, _ = render_document(sources_body, 'evidence-')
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
            f'<td><a class="source-badge{conflict}" href="../papers/{entry["slug"]}/notes.md">{labels[entry["status"]]}</a>'
            f'<a class="paper-insight-link" href="insights.html#paper-{entry["slug"]}">Read paper insight</a></td></tr>'
        )
    theme_options = ''.join(
        f'<option value="{html.escape(theme)}">{html.escape(theme.replace("-", " ").capitalize())}</option>'
        for theme in sorted({entry['theme'] for entry in entries}))
    visual_article = visual_article.replace('{{PAPER_ROWS}}', '\n'.join(paper_rows))
    visual_article = visual_article.replace('{{THEME_OPTIONS}}', theme_options)
    shared = {
        'TITLE': html.escape(title),
        'VISUAL_ARTICLE': visual_article,
        'CONTENTS': contents_html,
        'REPORT_FILENAME': REPORT,
        'SOURCES_FILENAME': SOURCES,
        'NOTE_COUNT': str(len(entries)),
    }
    reference_sections = f'''<section class="reference-section" id="detailed-report" aria-labelledby="report-heading"><div class="section-label">Go deeper</div><h2 id="report-heading">Research landscape and paper insights</h2><div class="insight-callout" id="report-start"><p>The detailed review now has its own page. Explore the research landscape, the full written analysis, evidence-to-insight comparisons, and contributions from every paper, with chapter navigation and searchable study summaries.</p><a href="insights.html">Read the detailed research insights</a><p class="source-line">Eight research chapters · Five explanatory diagrams · 35 study summaries</p></div></section>
<section class="reference-section" id="sources" aria-labelledby="source-heading"><div class="section-label">Evidence and provenance</div><h2 id="source-heading">Sources and claim checks</h2><details class="reference-details evidence-details"><summary>Read the source companion</summary><div class="reference-body evidence-body">{evidence_html}</div></details><p class="source-line"><a href="{REPORT}" download>Report Markdown</a> · <a href="{SOURCES}" download>Source companion Markdown</a></p></section>'''
    overview = {
        **shared,
        'DESCRIPTION': 'A visual research review of SystemOne decision models, with architecture diagrams, experimental comparisons, and a dedicated research insights page.',
        'SIDEBAR_LABEL': 'Explore the review',
        'SIDEBAR_LINKS': '<a href="insights.html">Detailed research insights</a><a href="#sources">Sources and evidence notes</a>',
        'TOP_LINKS': '<a href="insights.html">Research insights</a><a href="#library">Paper library</a>',
        'EYEBROW': 'A visual literature review',
        'DEK': 'How decision models are built, where the evidence is strongest, and which experiments would explain their remaining failures.',
        'HERO_LINKS': '<a href="insights.html">Read the detailed insights</a><a href="#architecture">Compare architectures</a><a href="#evidence">Inspect the results</a><a href="#agenda">Choose a research question</a>',
        'REFERENCE_SECTIONS': reference_sections,
    }

    def page_for(substitutions):
        page = (ROOT / 'templates/research-blog.html.template').read_text()
        for key, value in substitutions.items():
            page = page.replace('{{' + key + '}}', value)
        assert not re.search(r'\{\{[A-Z_]+\}\}', page), 'Unresolved template field'
        return page

    page = page_for(overview)
    # Both overview entry points contain their content directly, without a runtime fetch.
    for filename in ['state-of-systemone-research-2026-12-01.html', 'index.html']:
        destination = BLOG / filename
        destination.write_text(page)
        print(f'Built {destination.relative_to(ROOT)} ({len(page.encode()):,} bytes; {len(chapters)} visual chapters).')

    insights_article = assemble_insights(report_body, entries, render_document, theme_options)
    insights_chapters = re.findall(r'<section id="([^"]+)" data-nav="([^"]+)">', insights_article)
    insights = {
        **shared,
        'TITLE': 'Research landscape and paper insights',
        'DESCRIPTION': 'Detailed SystemOne research insights: eight thematic chapters, explanatory diagrams, evidence comparisons, and contributions, methods, findings, and limitations for 35 studies.',
        'SIDEBAR_LABEL': 'Explore the insights',
        'SIDEBAR_LINKS': '<a href="index.html">Back to the visual overview</a><a href="index.html#sources">Sources and claim checks</a>',
        'TOP_LINKS': '<a href="index.html">Visual overview</a><a href="#papers">Paper insights</a>',
        'EYEBROW': 'The detailed research review',
        'DEK': 'What the papers establish, how their results fit together, and which experiments would resolve the remaining questions. Read the full analysis directly, then inspect each study’s contribution and limits.',
        'HERO_LINKS': '<a href="index.html">Back to the visual overview</a><a href="#overview">Map the research landscape</a><a href="#papers">Explore all paper insights</a><a href="#agenda">Find a research question</a>',
        'VISUAL_ARTICLE': insights_article,
        'CONTENTS': '\n'.join(f'<li><a href="#{anchor}">{html.escape(label)}</a></li>' for anchor, label in insights_chapters),
        'REFERENCE_SECTIONS': '<div class="editorial-note"><strong>Follow the source boundaries.</strong> The synthesis distinguishes author-reported evidence from analyst interpretation and proposed experiments. Disputed ABACUS quantitative headlines and the conflicting TypedBench architecture comparison remain excluded. <a href="index.html#sources">Read the source companion</a>.</div>',
    }
    insights_page = page_for(insights)
    (BLOG / 'insights.html').write_text(insights_page)
    print(f'Built blog/insights.html ({len(insights_page.encode()):,} bytes; {len(insights_chapters)} chapters; {len(entries)} detailed study summaries).')


if __name__ == '__main__':
    build()
