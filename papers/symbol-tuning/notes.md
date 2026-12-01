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
| Unseen-task ICL accuracy | Flan-PaLM-62B 57.0%→71.4%, +14.4 pp | Eleven-task average, instructions present, natural labels absent; Table 1. The pp change is calculated from reported accuracies | [PDF Table 1, p.972](https://aclanthology.org/2023.emnlp-main.61.pdf) |
| Natural-label regression | Flan-PaLM-8B 63.9%→57.6%, −6.3 pp | Same Table 1, instructions and natural labels both present; gains do not hold for all sizes/settings | [PDF Table 1, p.972](https://aclanthology.org/2023.emnlp-main.61.pdf) |
| List Functions / Simple Turing Concepts | Up to 18.2% / 15.3% better performance | §5: Flan-PaLM-8B List Functions; 8B/62B Simple Turing Concepts. Twenty highest-human-accuracy list tasks (four-shot), AS II Turing subset with ≤3 instructions. Retains paper’s percent wording; headline unit ambiguity not independently resolved | [PDF §5 / Figure 5, pp.972–973](https://aclanthology.org/2023.emnlp-main.61.pdf) |

## Limitations

**Author-stated or extraction boundary:** Table 1 and §5 were checked, not all task cells. §4 reports reduced natural-label performance at 8B; the paper’s algorithmic maxima are task-subset and model-specific.

**Independent assessment:** Training-scale and model-family differences limit transfer claims to small typed models. Headline maxima do not describe average improvements.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Run symbol tuning and ordinary decision tuning from the same backbone with equal data and compute. Test whether improvements survive held-out rule composition and label vocabularies.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **expanded**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#symbol-tuning) for corrections and remaining verification limits.

## Related notes

- [What In-Context Learning “Learns” In-Context: Disentangling Task Recognition and Task Learning](../icl-task-recognition-learning/notes.md)
- [Labels Override Definitions in Jev-Style Typed Decision Models](../labels-override-definitions/notes.md)
- [Small Heads, Strong Decisions: A Controlled Study of Typed-Decision Models](../small-heads-strong-decisions/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Publisher metadata; PDF Table1; §5/Figure5 pp.972–973.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
