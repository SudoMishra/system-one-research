# LEV: Thinking Fast and Deep with Looped Decision Models

## Bibliographic metadata

- **Authors:** Dingjie Song, Zhiling Yan, Yuxuan Zhang, Lichao Sun
- **Date / reviewed version:** Submitted on 14 Oct 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.20951); [reviewed version](https://arxiv.org/abs/2610.20951v1).
- **Identifier:** arXiv:2610.20951; [DOI](https://doi.org/10.48550/arXiv.2610.20951).
- **BibTeX key:** `lev`.
- **Scope:** adaptive-compute; additional resource.

## Problem

Can decision models allocate more hidden computation to hard questions without textual decoding?

## Research contribution

Looped-backbone decision model trained across depths with an on-demand stopper.

## Novelty relative to prior work

**Working assessment:** The budget-selection evidence complements SanSi's recurrent-depth work; exact priority requires a fuller related-work audit. Priority is not independently established by this note.

## Methodology

Three pretrained looped backbones; per-loop option readout; threshold fitted on unlabelled requests.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| JevBench accuracy | 2.6B: 63.2% at depth 1 → 76.2% at depth 4 | Same model weights, additional loops | [Abstract](https://arxiv.org/abs/2610.20951v1) |
| Adaptive compute | 15–24% saved; under 1 accuracy point lost | On-demand depth versus fixed-compute evaluation policy; exact table configurations pending | [Abstract](https://arxiv.org/abs/2610.20951v1) |
| Matched-latency accuracy | +5.4–8.8 points | 1.4B/3B on locked test set versus dense models/cascades below 50 ms | [Abstract](https://arxiv.org/abs/2610.20951v1) |

## Limitations

**Author-stated or extraction boundary:** A full limitations-section audit remains open.

**Independent assessment:** Compute reduction and latency reduction are different quantities. Looped pretraining complicates comparisons with ordinary decoder checkpoints.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Test adaptive depth under new policy families and changing options, including stopper miscalibration. Compare recurrence to partial joint encoding to identify whether depth repairs composition failures.

## Critical assessment and next verification step

The evidence supports the specific settings above. Only abstract/page-level claims checked; detailed tables pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Related notes

- [SanSi: A Looped Typed Decision Model for System 1.5 Thinking](../sansi/notes.md)
- [From Large Language Models to Efficient System One Models via Adaptive Computation](../nestone/notes.md)
- [Reading Right, Acting Wrong: Diagnosing Decision Failures of System One Models in Agent Loops](../reading-right-acting-wrong/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-abstract-checked`.
- **Material inspected:** Primary abstract and metadata.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
