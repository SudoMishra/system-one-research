# Permutation-Robust Decision Modeling with Candidate-Independent Block-Causal Attention

## Bibliographic metadata

- **Authors:** Guy Amit
- **Date / reviewed version:** Submitted on 1 Oct 2026; v1.
- **Type / venue:** technical-report; arXiv technical report; author states it will not be submitted to a conference.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.01601); [reviewed version](https://arxiv.org/abs/2610.01601v1).
- **Identifier:** arXiv:2610.01601; [DOI](https://doi.org/10.48550/arXiv.2610.01601).
- **BibTeX key:** `permutation_robust_decision_modeling`.
- **Scope:** architecture; additional resource.

## Problem

How can candidate scores avoid dependence on serialization order?

## Research contribution

Candidate-independent block-causal attention with reset candidate positions.

## Novelty relative to prior work

**Working assessment:** Ablations separate candidate isolation from position resetting rather than relying only on shuffled augmentation. Priority is not independently established by this note.

## Methodology

Matched causal/CI training on Gemma 3 1B, Qwen3 1.7B and Qwen3 4B.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Test flip rates | 8.3% → 0.1%; 18.2% → 1.2%; 7.2% → 0.7% | Causal → CI for the three backbones respectively; held-out OOD accuracy within 0.72 points of causal | [§V-A / Table I](https://arxiv.org/html/2610.01601v1) |

## Limitations

**Author-stated or extraction boundary:** The source is explicitly a technical report, not intended for conference submission.

**Independent assessment:** Reduced flip rate differs from exact equivariance; precision, tie handling and remaining shared-context paths need examination.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Compare proof-backed structural guarantees with measured robustness across candidate count, duplicate options and paraphrases. Isolate when blocking candidate interaction harms rule-sensitive choices.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **confirmed**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#permutation-robust-decision-modeling) for corrections and remaining verification limits.

## Related notes

- [Jeva: System One Models from First Principles](../jeva/notes.md)
- [Narrow Decision Models: A System-1 Architecture for Calibrated, Typed Decisions](../narrow-decision-models/notes.md)
- [Can a Cacheable Decision Model Follow Rules?](../cacheable-rule-following/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** §V-A/Table I; arXiv record comments.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
