# From Large Language Models to Efficient System One Models via Adaptive Computation

## Bibliographic metadata

- **Authors:** Minh-Anh Nguyen
- **Date / reviewed version:** Submitted on 12 Nov 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2611.16321); [reviewed version](https://arxiv.org/abs/2611.16321v1).
- **Identifier:** arXiv:2611.16321; [DOI](https://doi.org/10.48550/arXiv.2611.16321).
- **BibTeX key:** `nestone`.
- **Scope:** adaptive-compute; essential resource #17.

## Problem

Can one checkpoint adapt its executed depth rather than paying for every layer?

## Research contribution

Nested prefixes sharing a final coda and head, self-distillation and learned stop gates.

## Novelty relative to prior work

**Working assessment:** The study connects layer ablations to a reuse-aware adaptive exit design. Priority is not independently established by this note.

## Methodology

Qwen3.5-4B, seven benchmarks, three training seeds; cross-fitted gates and thresholds.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Layer removal without retraining | 90.1% accuracy; Δ +0.0 pp, 95% CI [−0.9, +0.9] | Intern-Decision-4B M26: remove layers 24–29, retain final layers 30–31; seven-benchmark evaluation | [§3.1, Table 1(a)](https://arxiv.org/html/2611.16321v1) |
| 12-layer macro accuracy | 64.4% versus 61.5%; +2.9 pp CI [0.7, 5.3] | NestOne versus independent model; means over three seeds | [Table 3](https://arxiv.org/html/2611.16321v1) |
| Early exit at δ=0.25 | 21.6 versus 24 mean layers; −1.56 macro pp across seven benchmarks; +0.08 pp on the four-largest-benchmark subset, weighted by decisions | State gate versus fixed exit 21; four largest benchmarks are 96% of decisions; seed 42 | [Table 4](https://arxiv.org/html/2611.16321v1) |

## Limitations

**Author-stated or extraction boundary:** §5.2 reports macro degradation concentrated in three small benchmarks and threshold dependence on traffic mix.

**Independent assessment:** The layer-removal intervention retains the final two layers; “the final six layers are removable” would misdescribe it. This evidence does not isolate instruction tuning as the cause or establish redundancy in d3-mini or proprietary Jev. The +0.08 pp subset result is not the all-seven decision-weighted change. A subset-weighted accuracy claim can conceal task-level regressions. Executed layers are a cost proxy and do not alone establish production latency savings.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Fit gates on deployment-like held-out traffic; report per-task risk, macro and traffic-weighted outcomes. Study calibration of the stopping policy jointly with final decisions.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **corrected**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#nestone) for corrections and remaining verification limits.

Expanded 2026-12-02: rechecked §3.1/Table 1(a), §4 and Table 4; added the no-retraining layer-removal result and clarified its retained final layers and causal limits.

## Related notes

- [SanSi: A Looped Typed Decision Model for System 1.5 Thinking](../sansi/notes.md)
- [LEV: Thinking Fast and Deep with Looped Decision Models](../lev/notes.md)
- [Calibration and Risk-Budgeted Decisions with System One Models](../calibration-risk-budgeting/notes.md)

## Source verification status

- **Checked:** 2026-12-02.
- **Status:** `primary-sections-checked`.
- **Material inspected:** §§3.1, 4–5; Tables 1(a), 3–4 and captions.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
