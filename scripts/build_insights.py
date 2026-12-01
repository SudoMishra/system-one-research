"""Assemble the detailed insights page from the report and audited paper notes."""

import html
import os
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]

CHAPTERS = {
    'INTERFACE': 'What makes a model SystemOne',
    'BASELINES': 'Strong baselines change the architecture story',
    'ARCHITECTURE': 'Architecture determines what can be reused and what can interact',
    'CAPABILITY': 'The capability boundary depends on the operation being tested',
    'RENDERING': 'Reliability starts before the probability head',
    'PROBABILITY': 'Probability quality has several distinct meanings',
    'COMPOSITION': 'Composing judgments can change both accuracy and uncertainty',
    'AGENTS': 'Agents expose the gap between a good answer and a good trajectory',
    'COMPUTE': 'Extra computation can preserve the typed interface',
    'SPEED': 'Speed claims need a workload',
    'AGENDA': 'Research questions with the most explanatory value',
    'CONCLUSION': 'What the current evidence supports',
}


def assemble_insights(report_body, entries, render_document, theme_options):
    sections = re.split(r'^## (.+)$', report_body, flags=re.M)
    report_sections = dict(zip(sections[1::2], sections[2::2]))
    fragment = (ROOT / 'templates/research-insights.html.fragment').read_text()

    def render(text, prefix, base=None):
        if base is not None:
            def local_link(match):
                target = match.group(1)
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    return match.group()
                resolved = (base / parsed.path).resolve()
                relative = os.path.relpath(resolved, ROOT / 'blog')
                return '](' + relative + ('#' + parsed.fragment if parsed.fragment else '') + ')'
            text = re.sub(r'\]\(([^)]+)\)', local_link, text)
        rendered, _ = render_document(text, prefix)
        # The evidence ledger lives on the overview page; the full insight is visible here.
        return (rendered.replace('href="#sources"', 'href="index.html#sources"')
                .replace('href="#evidence-', 'href="index.html#evidence-')
                .replace('href="#report-start"', 'href="#overview"'))

    fragment = fragment.replace('{{REPORT_INTRO}}', render(sections[0], 'article-intro-'))
    for key, title in CHAPTERS.items():
        assert title in report_sections, f'Missing report chapter: {title}'
        chapter = render('## ' + title + '\n' + report_sections[title], 'article-')
        chapter = re.sub(r'<(/?)h2\b', r'<\1h3', chapter)
        fragment = fragment.replace('{{REPORT_' + key + '}}', chapter)

    statuses = {
        'primary-sections-checked': 'Selected primary sections checked',
        'primary-page-checked': 'Primary author page checked',
        'primary-abstract-checked': 'Abstract / introduction checked',
        'primary-source-conflict': 'Unresolved source conflict',
    }
    cards = []
    for entry in entries:
        slug = entry['slug']
        note = (ROOT / 'papers' / slug / 'notes.md').read_text()
        parts = re.split(r'^## (.+)$', note, flags=re.M)
        fields = dict(zip(parts[1::2], parts[2::2]))
        search = html.escape(' '.join([entry['title'], entry['authors'], entry['theme'],
                                       fields['Research contribution']]).lower(), quote=True)
        def field(name):
            return render(fields[name].strip(), f'paper-{slug}-', ROOT / 'papers' / slug)
        paper_fields = ''.join(
            f'<div class="paper-field"><strong>{label}</strong>{field(name)}</div>'
            for name, label in [('Problem', 'Research question'),
                                ('Research contribution', 'Contribution'),
                                ('Methodology', 'Method'),
                                ('Novelty relative to prior work', 'Relation to prior work')])
        cards.append(f'''<article class="paper-entry" id="paper-{slug}" data-theme="{html.escape(entry['theme'])}" data-search="{search}">
<span class="section-label">{html.escape(entry['theme'].replace('-', ' '))} · {html.escape(entry['kind'].replace('-', ' '))}</span>
<h3>{html.escape(entry['title'])}</h3><p class="paper-meta">{html.escape(entry['authors'])} · {html.escape(statuses[entry['status']])}</p>
<div class="paper-fields">{paper_fields}</div>
<h4>Findings and evaluation context</h4><div class="note-content">{field('Main findings and evaluation context')}</div>
<h4>Limitations and interpretation</h4><div class="note-content">{field('Limitations')}</div>
<h4>Open question from the review</h4><div class="note-content">{field('Remaining gaps and research opportunities')}</div>
<p class="source-line"><a href="{html.escape(entry.get('reviewed_url', entry['url']))}">Reviewed primary source</a> · <a href="../papers/{slug}/notes.md">Complete audited note</a> · <a href="#paper-{slug}">Link to this insight</a> · <a href="#papers">Back to paper search</a></p>
</article>''')
    fragment = fragment.replace('{{PAPER_INSIGHTS}}', '\n'.join(cards))
    fragment = fragment.replace('{{THEME_OPTIONS}}', theme_options)
    chapters = re.findall(r'<section id="([^"]+)" data-nav="([^"]+)">', fragment)
    def chapter_navigation(match):
        chapter_id = match.group(2)
        position = next(i for i, chapter in enumerate(chapters) if chapter[0] == chapter_id)
        previous = chapters[position - 1] if position else None
        following = chapters[position + 1] if position + 1 < len(chapters) else None
        links = []
        if previous:
            links.append(f'<a href="#{previous[0]}">Previous: {previous[1]}</a>')
        else:
            links.append('<a href="index.html">Back to the visual overview</a>')
        if following:
            links.append(f'<a href="#{following[0]}">Next: {following[1]}</a>')
        else:
            links.append('<a href="#overview">Back to the research landscape</a>')
        navigation = '<nav class="chapter-next" aria-label="Continue reading">' + ''.join(links) + '</nav>'
        return match.group(1) + match.group(3) + navigation + '</section>'
    return re.sub(r'(<section id="([^"]+)" data-nav="[^"]+">)(.*?)(?:</section>)',
                  chapter_navigation, fragment, flags=re.S)
