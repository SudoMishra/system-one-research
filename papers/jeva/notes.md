# Jeva: System One Models from First Principles

## Bibliographic metadata

- **Authors:** Qi Li, Xinchao Wang
- **Date / reviewed version:** Submitted on 13 Oct 2026 (v1), last revised 18 Oct 2026 (this version, v2); v2.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.18773); [reviewed version](https://arxiv.org/abs/2610.18773v2).
- **Identifier:** arXiv:2610.18773; [DOI](https://doi.org/10.48550/arXiv.2610.18773).
- **BibTeX key:** `jeva`.
- **Scope:** architecture; essential resource #5.

## Problem

How can decision models support reusable candidates, null outcomes and order symmetry together?

## Research contribution

Independent request/option encoding, immutable option memory, symmetric request refinement and separate coverage estimation.

## Novelty relative to prior work

**Working assessment:** It makes symmetry and candidate reuse structural while retaining set-dependent request interaction. Priority is not independently established by this note.

## Methodology

Qwen3.5-4B with one decision block; typed, null, permutation, candidate-scaling and cache tests.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Permutation flips | Jeva-4B 0.00%; Jev-1.13.0 17.00% | Typed Decisions Choice permutations; candidate-aligned mean TV for Jeva 3.17e-08 | [Table 2](https://arxiv.org/html/2610.18773v2) |
| Scaling | 2,048 options; over 2× median-latency speedup | Native full-set scoring versus recursive selection; diagnostic setting | [§1](https://arxiv.org/html/2610.18773v2) |
| Caching | Over 20× median-latency speedup | MLDR novel candidate sets: 50 matched queries, 100% individual-option reuse; p50 2,102.0→75.1 ms (27.98× ratio); median paired speedup 27.86× | [§4.4 / Figure 9](https://arxiv.org/html/2610.18773v2) |

## Limitations

**Author-stated or extraction boundary:** The reported invariance is empirical to numerical precision under tested permutations, alongside a structural argument.

**Independent assessment:** Warm candidate caches and long documents are workload assumptions. No decisions change across cache conditions, but probabilities are not identical: §4.4 reports a maximum absolute difference of 0.00736. MLDR priming is charged separately and excluded from the request timings. This is not a direct experimental comparison with Certo's rule-transfer study.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Test adaptive interaction depth under unseen human rules, candidate recombination and controlled cache hit rates. Determine which contextual distinctions independent option encoding loses.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#jeva) for corrections and remaining verification limits.

## Related notes

- [Can a Cacheable Decision Model Follow Rules?](../cacheable-rule-following/notes.md)
- [Narrow Decision Models: A System-1 Architecture for Calibrated, Typed Decisions](../narrow-decision-models/notes.md)
- [Permutation-Robust Decision Modeling with Candidate-Independent Block-Causal Attention](../permutation-robust-decision-modeling/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** §1; Table 2; §§4.3–4.4.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
