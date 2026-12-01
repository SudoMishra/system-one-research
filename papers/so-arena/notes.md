# SO-Arena: Benchmarking the Capability Spectrum and Reliability of System One Models

## Bibliographic metadata

- **Authors:** Lichen Li, Ziping Dong, Sicheng Feng, Qi Li, Xinchao Wang
- **Date / reviewed version:** Submitted on 11 Nov 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2611.15777); [reviewed version](https://arxiv.org/abs/2611.15777v1).
- **Identifier:** arXiv:2611.15777; [DOI](https://doi.org/10.48550/arXiv.2611.15777).
- **BibTeX key:** `so_arena`.
- **Scope:** benchmark; additional resource.

## Problem

How does decision reliability differ from aggregate capability?

## Research contribution

Evidence-grounded domain/difficulty evaluation, interactive sandboxes and option-set reliability tests.

## Novelty relative to prior work

**Working assessment:** Stability and missing-answer recognition are assessed alongside capability, rather than assumed from accuracy. Priority is not independently established by this note.

## Methodology

Twenty-one models across eleven domains and five capability families.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Reliability rank | Best-performing System One model ranks seventh | Benchmark-specific comparison between overall performance and reliability; exact score cells pending | [Abstract](https://arxiv.org/abs/2611.15777v1) |
| Overall leaderboard Score | GLiDE and KnowLine-31B 70.2; GPT-6 Luna 79.7 | Paper-defined Score, not raw pooled accuracy; separate from reliability | [Table 2](https://arxiv.org/html/2611.15777v1) |
| Order stability | 14/18 System One models have S > 0.8; Jeva-4B S=1 | Controlled option-order tests; stability is only one reliability component | [§4.1.2](https://arxiv.org/html/2611.15777v1) |

## Limitations

**Author-stated or extraction boundary:** Full dataset construction and limitations sections have not been audited.

**Independent assessment:** A rank is ordinal and depends on the reliability definition and compared model set. It does not quantify a universal reliability gap.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Separate changes in candidate competition from evidence insufficiency. Test calibration after valid-option removal and candidate-set growth, then compare explicit coverage gates with ordinary softmax.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected sections/tables checked; complete protocol/code/data audit pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **confirmed**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#so-arena) for corrections and remaining verification limits.

## Related notes

- [System1-Arena: Which Decisions Can Be Left to System 1?](../system1-arena/notes.md)
- [Jeva: System One Models from First Principles](../jeva/notes.md)
- [Do System One Decisions Add Up? A Study of Probabilistic Coherence](../probabilistic-coherence/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; Table 2; §4.1.2.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
