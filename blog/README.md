# Research blog

- [Read the complete HTML blog](state-of-systemone-research-2026-12-01.html) — a visual walkthrough with four explanatory diagrams, two result charts, comparison tables, and a searchable 35-note library. The full written report and source companion remain available in expandable reference sections. The [index page](index.html) contains the same complete content.
- [The state of SystemOne model research](state-of-systemone-research-2026-12-01.md) — blog-style research report dated 1 December 2026, covering the typed decision interface, architectures, capabilities, reliability, composition, agents, adaptive computation, efficiency, and research priorities.
- [Source companion](state-of-systemone-research-2026-12-01-sources.md) — quantitative claim checks, source versions, supplementary studies, and treatment of unresolved conflicts.

The report is a curated review, not an exhaustive census or independent replication. Numerical results retain their task and comparison boundaries. Disputed ABACUS headlines and the conflicting TypedBench architecture comparison are excluded.

## Publishing

The public blog URL is [sudomishra.github.io/system-one-research](https://sudomishra.github.io/system-one-research/). The [GitHub Actions workflow](https://github.com/SudoMishra/system-one-research/actions/workflows/pages.yml) rebuilds and deploys it whenever `main` is pushed.

To prepare the same publication locally, run `python3 -m pip install -r requirements-blog.txt`, then `python3 scripts/build_pages.py` from the repository root. The generated `_site/` directory contains the blog at its root, readable HTML research notes, and the original Markdown downloads. The builder validates every internal link before deployment. In GitHub repository settings, Pages must use **GitHub Actions** as its publishing source.

Open `state-of-systemone-research-2026-12-01.html` directly in a browser. Its CSS, JavaScript, article, and source companion are embedded; no server or external assets are required. Markdown download links use the adjacent source files.

To regenerate after editing either Markdown source, run `python3 scripts/build_blog.py` from the repository root. The renderer requires [Python-Markdown](https://python-markdown.github.io/); install it with `python3 -m pip install Markdown` if unavailable. The generator uses `templates/research-blog.html.template` for layout and `templates/research-blog-article.html.fragment` for the visual article. These are authoring sources, not readable blog pages. The paper library is generated from `sources/registry.json`. Both HTML pages in this folder contain the finished content.
