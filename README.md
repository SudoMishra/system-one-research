# SystemOne decision-model literature review

A research knowledge base and blog-style review for understanding SystemOne models and choosing fundamental research projects feasible for a small team in roughly 1–2 months. Read [the public research blog](https://sudomishra.github.io/system-one-research/) or [the local HTML edition](blog/state-of-systemone-research-2026-12-01.html), dated 1 December 2026. The [Markdown report](blog/state-of-systemone-research-2026-12-01.md) and [source companion](blog/state-of-systemone-research-2026-12-01-sources.md) remain available.

## Scope

Here, SystemOne primarily means a typed decision interface: `f(state, question, options) → probabilities over options`. It includes Jev-style models, open decision heads, decision-serving systems and relevant recurrent/hybrid approaches. It does not imply that every fast LLM is a decision-native architecture, or that returned probabilities are calibrated.

The initial collection contains **35 individual notes**, including the user's **18 essential resources**, additional named papers, three surveys, an explicitly labeled interpretability blog and four historical foundations. Discovery catalogues, model cards and serving documentation are kept separately as resources.

## Navigation

- [Paper and resource index](INDEX.md) — all notes and the essential reading order.
- [BibTeX bibliography](bibliography.bib) — primary-source metadata; preprints are not assigned unverified conference venues.
- [Source verification ledger](sources/verification-status.md) and [JSON registry](sources/registry.json).
- [Verification audit of all 35 notes](sources/note-audit-2026-12-01.md) — corrections, claim-level checks and unresolved issues.
- [Source conflicts](sources/conflicts.md) — especially the conflicting ABACUS arXiv abstract versus HTML/PDF.
- [Handoff provenance and scope decisions](sources/handoff-context.md).
- [Discovery resources and model interfaces](resources/README.md).
- [Research landscape](synthesis/research-landscape.md), [architecture taxonomy](synthesis/architecture-taxonomy.md), [supported findings](synthesis/established-findings.md), [apparent contradictions](synthesis/contradictory-findings.md), [research gaps](synthesis/open-research-gaps.md), [comparison rules](synthesis/evaluation-checklist.md).
- [Research proposal working area](research-proposals/README.md).
- [Note template](templates/paper-note.md).
- [Research blog](blog/README.md) — HTML edition, Markdown report, and source companion.
- [Detailed research insights](blog/insights.html) — the full analysis, research landscape, diagrams, comparison tables, and searchable contributions from all 35 notes.

## Evidence policy

Each note separates author-reported claims, author-stated limitations, extraction boundaries and analyst hypotheses. A resolved primary-source URL verifies source identity; it does not verify every result. Statuses distinguish abstract/page checks, selected section/table checks, source conflicts and unverified leads. No experiment has been independently reproduced.

Metrics retain their model, task, split, unit and reported uncertainty where inspected. Missing denominators, hardware, table cells or uncertainty are identified rather than filled in. “Capability,” benchmark scores, pair accuracy, agreement, per-action accuracy and episode success are different quantities. Speedups retain baseline and cost boundaries.

This is a curated initial review, not an exhaustive systematic review or a completed full-text audit of every entry. A second audit rechecked all 35 notes against primary material and corrected metric scope, serving context, metadata and source attribution. Source statuses describe inspection depth; they do not by themselves certify a claim as ready for publication. Research gaps are candidate questions, not certified novelty claims. Numerical observations from the user's DiCoNLI experiments are not included without configurations and evaluation artifacts.

## Maintaining the collection

1. Find a primary paper, author report, model card or official documentation. Use catalogues only as discovery aids.
2. Copy the [note template](templates/paper-note.md) into `papers/<stable-slug>/notes.md`; label non-papers explicitly.
3. Add bibliographic and audit metadata to `sources/registry.json`; record source conflicts before synthesizing results.
4. Extract exact values with section/table, denominator, baseline, split and hardware. Distinguish percentage points from relative percentages.
5. Link the nearest notes; update the synthesis only with supported claims or explicitly labeled hypotheses.
6. Run `python3 scripts/build_indexes.py` and `python3 scripts/check_repository.py`, inspect the diff, then commit.

The index and validation scripts use only Python's standard library. The [HTML blog renderer](scripts/build_blog.py) additionally uses Python-Markdown; run it after editing either blog Markdown source. Index and bibliography files are generated from the registry; the notes are maintained directly. Public-source links can change, so pin revisions and recheck before publication. Full copyrighted paper text and PDFs are not vendored.

## Local Git decisions

Repository location: `/home/sudomishra/Documents/ChatGPT/SystemOne/system-one-research`.

The enclosing workspace had an empty, protected `.git` placeholder and was not a valid Git repository. A child directory was used to initialize a normal local repository without modifying that placeholder. The GitHub remote is [SudoMishra/system-one-research](https://github.com/SudoMishra/system-one-research). The [Pages workflow](.github/workflows/pages.yml) builds and deploys the blog on pushes to `main`; see the [publishing instructions](blog/README.md#publishing).
