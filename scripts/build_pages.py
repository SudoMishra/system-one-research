#!/usr/bin/env python3
"""Package the blog and linked research notes as a GitHub Pages artifact."""

import html
import os
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import markdown

from build_blog import build

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / '_site'


def rewrite_links(document, source, destination):
    """Keep project-relative links working at both the site root and /blog/."""
    def anchor(match):
        tag = match.group()
        def href(value):
            target = html.unescape(value.group(1))
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                return value.group()
            path = (source.parent / unquote(parsed.path)).resolve().relative_to(ROOT)
            if any(part.startswith('.') for part in path.parts):
                return 'href="https://github.com/SudoMishra/system-one-research/blob/main/' + html.escape(str(path), quote=True) + '"'
            if path.suffix == '.md' and not re.search(r'\bdownload(?:\s|=|>)', tag):
                path = path.with_suffix('.html')
            relative = os.path.relpath(path, destination.parent)
            suffix = ('?' + parsed.query if parsed.query else '') + ('#' + parsed.fragment if parsed.fragment else '')
            return 'href="' + html.escape(relative + suffix, quote=True) + '"'
        return re.sub(r'href="([^"]+)"', href, tag)
    return re.sub(r'<a\b[^>]*>', anchor, document)


def note_page(source, relative):
    renderer = markdown.Markdown(extensions=['tables', 'fenced_code', 'toc'])
    body = renderer.convert(source.read_text())
    title_match = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    title = re.sub('<[^>]*>', '', title_match.group(1)) if title_match else source.stem
    home = os.path.relpath('index.html', relative.parent)
    index = os.path.relpath('INDEX.html', relative.parent)
    raw = relative.with_suffix('.md').name
    page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · SystemOne research</title>
<style>
:root{{color-scheme:light dark;font:17px/1.7 system-ui,sans-serif}}
body{{max-width:58rem;margin:0 auto;padding:2rem 1.25rem 5rem;background:#fff;color:#18252a}}
a{{color:#00695f;text-underline-offset:.2em}}nav{{display:flex;flex-wrap:wrap;gap:1.5rem;border-bottom:1px solid #cbd8d5;padding-bottom:1rem}}
h1{{font-size:clamp(1.8rem,5vw,2.8rem);line-height:1.18}}h2{{margin-top:2.5rem;line-height:1.3}}
table{{border-collapse:collapse;display:block;overflow:auto;font-size:.9rem}}th,td{{padding:.6rem;border:1px solid #cbd8d5;text-align:left}}
pre{{overflow:auto;padding:1rem;background:#edf3f1}}code{{overflow-wrap:anywhere}}blockquote{{border-left:3px solid #008575;margin-left:0;padding-left:1.2rem}}
.toc{{border:1px solid #cbd8d5;padding:1rem;margin:2rem 0}}.toc ul{{padding-left:1.4rem}}
@media(prefers-color-scheme:dark){{body{{background:#121d21;color:#e1ebe8}}a{{color:#7cdbc6}}pre{{background:#203135}}}}
</style></head><body><nav aria-label="Research navigation"><a href="{home}">Research blog</a><a href="{index}">Paper index</a><a href="{raw}" download>Download Markdown</a></nav>
<main>{renderer.toc}{body}</main></body></html>'''
    return rewrite_links(page, source, relative)


def validate():
    class Links(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links = []
            self.ids = set()
        def handle_starttag(self, tag, attrs):
            attrs = dict(attrs)
            if attrs.get('id'):
                assert attrs['id'] not in self.ids, f'Duplicate HTML anchor: {attrs["id"]}'
                self.ids.add(attrs['id'])
            if tag == 'a' and attrs.get('href'):
                self.links.append(attrs['href'])
    parsed = {}
    for page in OUTPUT.rglob('*.html'):
        parser = Links()
        parser.feed(page.read_text())
        parsed[page] = parser
    for page, parser in parsed.items():
        for href in parser.links:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            target = (page.parent / unquote(url.path)).resolve() if url.path else page
            assert target.is_relative_to(OUTPUT), f'Link escapes artifact: {page}: {href}'
            assert target.is_file(), f'Missing published link: {page}: {href}'
            if url.fragment and target in parsed:
                assert unquote(url.fragment) in parsed[target].ids, f'Missing anchor: {page}: {href}'
    print(f'Validated {len(parsed)} published HTML pages and all local links.')


def main():
    build()
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir()
    for source in ROOT.rglob('*'):
        relative = source.relative_to(ROOT)
        if not source.is_file() or any(part.startswith(('.', '_')) for part in relative.parts):
            continue
        if source.suffix not in {'.md', '.html', '.json', '.bib', '.py', '.txt'}:
            continue
        destination = OUTPUT / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        if source.suffix == '.html':
            destination.write_text(rewrite_links(source.read_text(), source, relative))
        else:
            shutil.copyfile(source, destination)
        if source.suffix == '.md':
            page_path = relative.with_suffix('.html')
            (OUTPUT / page_path).write_text(note_page(source, page_path))
    blog = ROOT / 'blog/index.html'
    (OUTPUT / 'index.html').write_text(rewrite_links(blog.read_text(), blog, Path('index.html')))
    (OUTPUT / '.nojekyll').touch()
    validate()


if __name__ == '__main__':
    main()
