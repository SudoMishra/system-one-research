# Do System One Decisions Add Up? A Study of Probabilistic Coherence

## Bibliographic metadata

- **Authors:** Saman Sarker Joy
- **Date / reviewed version:** Submitted on 27 Sep 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2609.33971); [reviewed version](https://arxiv.org/abs/2609.33971v1).
- **Identifier:** arXiv:2609.33971; [DOI](https://doi.org/10.48550/arXiv.2609.33971).
- **BibTeX key:** `probabilistic_coherence`.
- **Scope:** composition; essential resource #13.

## Problem

Are direct and hierarchically reconstructed probabilities mutually consistent?

## Research contribution

Matched direct, broad-category and reconstructed fine-label decisions.

## Novelty relative to prior work

**Working assessment:** It measures workflow-level coherence alongside accuracy and calibration; normalization alone is insufficient. Priority is not independently established by this note.

## Methodology

Jev and English Laya; TREC, CLINC150 and MASSIVE; 2,500 matched examples per system, 72,000 questions.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| CLINC150 accuracy change | Jev −22.9 pp [−24.9, −20.9]; Laya +21.3 pp [18.0, 24.5] | Reconstruction versus direct; paired 95% bootstrap intervals | [Abstract](https://arxiv.org/abs/2609.33971v1) |
| MASSIVE Laya | Accuracy +9.2 pp; ECE 0.046 → 0.124 | Reconstruction can improve accuracy while worsening calibration | [Abstract](https://arxiv.org/abs/2609.33971v1) |
| Category TV | Jev 0.219–0.349; Laya 0.424–0.689 | Mean total variation across datasets; zero means agreement | [Abstract](https://arxiv.org/abs/2609.33971v1) |

## Limitations

**Author-stated or extraction boundary:** The abstract identifies broad-category and within-category errors; generalization beyond two systems is not established.

**Independent assessment:** Different prompted factorizations need not preserve conditional semantics. Error dependence must be checked before multiplying or composing judgments.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Learn adaptive decision graphs that account for correlated errors. Evaluate whether coherence constraints help held-out accuracy or merely force agreement with a biased reference.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **confirmed**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#probabilistic-coherence) for corrections and remaining verification limits.

## Related notes

- [ABACUS: Program-Guided Multistep Reasoning over Frozen Judgment Models](../abacus/notes.md)
- [Calibration and Risk-Budgeted Decisions with System One Models](../calibration-risk-budgeting/notes.md)
- [Narrow Decision Models: A System-1 Architecture for Calibrated, Typed Decisions](../narrow-decision-models/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; §5.2; Table 5.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
