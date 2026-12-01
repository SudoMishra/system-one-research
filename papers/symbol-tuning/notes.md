# Symbol tuning improves in-context learning in language models

## Bibliographic metadata

- **Authors:** Jerry Wei, Le Hou, Andrew Lampinen, Xiangning Chen, Da Huang, Yi Tay, Xinyun Chen, Yifeng Lu, Denny Zhou, Tengyu Ma, Quoc Le
- **Date / reviewed version:** December 2023; ACL Anthology proceedings record.
- **Type / venue:** conference-paper; EMNLP 2023, pages 968–979.
- **Primary source:** [Source record](https://aclanthology.org/2023.emnlp-main.61/); [reviewed version](https://aclanthology.org/2023.emnlp-main.61/).
- **DOI:** [10.18653/v1/2023.emnlp-main.61](https://doi.org/10.18653/v1/2023.emnlp-main.61).
- **BibTeX key:** `symbol_tuning`.
- **Scope:** foundations; additional resource.

## Problem

Can models learn in-context mappings when familiar label semantics are unavailable?

## Research contribution

Fine-tune demonstration tasks with arbitrary label symbols to improve in-context learning.

## Novelty relative to prior work

**Working assessment:** It is prior art for training away dependence on label semantics, not a recent typed-decision architecture. Priority is not independently established by this note.

## Methodology

PaLM models up to 540B; unseen ICL tasks, algorithmic tasks and flipped-label tests.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| List Functions / Simple Turing Concepts | Up to 18.2% / 15.3% better performance | Publisher abstract's wording; relative-percent versus percentage-point interpretation not resolved here | [ACL Anthology abstract](https://aclanthology.org/2023.emnlp-main.61/) |

## Limitations

**Author-stated or extraction boundary:** Full task/model cell and limitations audit remains open.

**Independent assessment:** Training-scale and model-family differences limit transfer claims to small typed models. Headline maxima do not describe average improvements.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Run symbol tuning and ordinary decision tuning from the same backbone with equal data and compute. Test whether improvements survive held-out rule composition and label vocabularies.

## Critical assessment and next verification step

The evidence supports the specific settings above. Only abstract/page-level claims checked; detailed tables pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Related notes

- [What In-Context Learning “Learns” In-Context: Disentangling Task Recognition and Task Learning](../icl-task-recognition-learning/notes.md)
- [Labels Override Definitions in Jev-Style Typed Decision Models](../labels-override-definitions/notes.md)
- [Small Heads, Strong Decisions: A Controlled Study of Typed-Decision Models](../small-heads-strong-decisions/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-page-checked`.
- **Material inspected:** Primary webpage and displayed bibliographic metadata.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
