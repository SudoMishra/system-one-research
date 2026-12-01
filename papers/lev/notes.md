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
| Adaptive compute, development | 15–24% saved; 0.3–0.8 pp lost | Pooled held-out LevBench/Kev-Breadth development partitions versus deepest readout, Table 2; not a bound for every panel | [§7.2 / Table 2](https://arxiv.org/html/2610.20951v1) |
| Adaptive compute, locked test | LEV-1.4B / 2.6B / 3B: 20% / 22% / 13% saved; 0.7 / 0.9 / 1.0 pp lost | Pooled held-out test partitions; individual-panel losses can exceed 1 pp. Development JevBench LEV-2.6B loses 2.2 pp | [Table 2; Appendix D Tables 10–11](https://arxiv.org/html/2610.20951v1) |
| Matched-latency accuracy | +5.4–8.8 points | LEV-1.4B/3B on locked LevBench test at 39–46 ms: +5.4–7.5 pp versus best dense option, +7.0–8.8 pp versus reachable cascade; Appendix F | [§7.4; Appendix F](https://arxiv.org/html/2610.20951v1) |

## Limitations

**Author-stated or extraction boundary:** A full limitations-section audit remains open.

**Independent assessment:** Compute reduction and latency reduction are different quantities. §7.4 and Appendix F report that the latency advantage does not persist against the best dense option at equal FLOPs; the 2.6B model is also not better than Kev-4B at roughly 150 ms. Looped pretraining complicates comparisons with ordinary decoder checkpoints.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Test adaptive depth under new policy families and changing options, including stopper miscalibration. Compare recurrence to partial joint encoding to identify whether depth repairs composition failures.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#lev) for corrections and remaining verification limits.

## Related notes

- [SanSi: A Looped Typed Decision Model for System 1.5 Thinking](../sansi/notes.md)
- [From Large Language Models to Efficient System One Models via Adaptive Computation](../nestone/notes.md)
- [Reading Right, Acting Wrong: Diagnosing Decision Failures of System One Models in Agent Loops](../reading-right-acting-wrong/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; §7.2; §7.4; Appendices D/F.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
