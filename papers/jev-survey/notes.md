# A Survey on Jev: Prior Research, Adaptation Costs, and Evidence of System One Models

## Bibliographic metadata

- **Authors:** Evan Chen, Jiamu Zhang, Tianze Yang, Kelly Wan, Liangjie Hong, Liang Wu
- **Date / reviewed version:** October 2026 (website announcement; exact day not established); accepted version advertised on author page.
- **Type / venue:** survey; ACM SIGKDD Explorations Newsletter, accepted to appear per author website; publisher record not independently checked.
- **Primary source:** [Source record](https://evan-py-chen.github.io/jev-survey/); [reviewed version](https://evan-py-chen.github.io/jev-survey/).
- **BibTeX key:** `jev_survey`.
- **Scope:** survey; additional resource.

## Problem

What does task adaptation without retraining actually save?

## Research contribution

Two-line historical account and distinctions among new candidates, new decisions and new deployment constraints.

## Novelty relative to prior work

**Working assessment:** It makes adaptation cost conditional on the type of change rather than equating a flexible API with zero data cost. Priority is not independently established by this note.

## Methodology

Narrative survey of routing mechanisms and independent decision-model evidence.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Adaptation distinction | New decision schemas can be specified; risk targets still need labels | Conceptual survey conclusion, not measured zero-cost adaptation | [Website abstract](https://evan-py-chen.github.io/jev-survey/) |
| Publication status | Accepted, to appear | Author page reports ACM SIGKDD Explorations acceptance; publisher record not checked | [Website citation](https://evan-py-chen.github.io/jev-survey/) |

## Limitations

**Author-stated or extraction boundary:** The page describes a short survey; full-text selection and evidence extraction have not been checked.

**Independent assessment:** Secondary syntheses cannot substitute for primary performance evidence. Candidate-specific knowledge must be distinguished from generic classification semantics.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Measure the data needed to adapt a model to a new rule, candidate, schema and risk target separately. Include the cost of evaluating and recalibrating every change.

## Critical assessment and next verification step

The evidence supports the specific settings above. Only abstract/page-level claims checked; detailed tables pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **confirmed**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#jev-survey) for corrections and remaining verification limits.

## Related notes

- [The Hitchhiker's Guide to System 1 Models: Fast Decision-Making Beyond LLMS](../hitchhikers-guide/notes.md)
- [System One Decision Models: A Survey of the Typed Decision Contract, Its Ecosystem and Its Evidence](../system-one-survey/notes.md)
- [What In-Context Learning “Learns” In-Context: Disentangling Task Recognition and Task Learning](../icl-task-recognition-learning/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-page-checked`.
- **Material inspected:** Landing-page metadata, abstract and citation.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
