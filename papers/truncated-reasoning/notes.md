# Truncated Reasoning Under a Budget: Evaluating System-1 Models as Decision-Makers

## Bibliographic metadata

- **Authors:** Zhongyin Wang, Zhaoqian Xue, Junting Mu, Haozheng Liu, Ye Yuan, Haolun Wu, Lingyao Li
- **Date / reviewed version:** Submitted on 19 Oct 2026 (v1), last revised 24 Oct 2026 (this version, v2); v2.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.25768); [reviewed version](https://arxiv.org/abs/2610.25768v2).
- **Identifier:** arXiv:2610.25768; [DOI](https://doi.org/10.48550/arXiv.2610.25768).
- **BibTeX key:** `truncated_reasoning`.
- **Scope:** adaptive-compute; additional resource.

## Problem

Can a decision reader answer from incomplete reasoning more efficiently than forcing a reasoner to finish?

## Research contribution

Budgeted trace-reading evaluation and a policy selected on training folds.

## Novelty relative to prior work

**Working assessment:** It tests a complementary reader role with offline cost accounting, not merely a faster direct classifier. Priority is not independently established by this note.

## Methodology

Jev over seven reasoners and five multiple-choice benchmarks (35 pairs); budgets 500–16,000 tokens.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| At 1,500 tokens | +4.1 pp overall; +8.6 pp on truncated items | Against forced answering; 17 pairs significant under Holm-corrected bootstrap tests | [Abstract](https://arxiv.org/abs/2610.25768v2) |
| Held-out-fold policy | 71.3% estimated cost saving; 0.58 pp accuracy loss | Relative to full runs; offline replay estimate, not live latency | [Abstract](https://arxiv.org/abs/2610.25768v2) |
| Question-only control | 68.0% versus 65.5% | Jev without trace versus 500-token forced answering, averaged across benchmarks | [Abstract](https://arxiv.org/abs/2610.25768v2) |

## Limitations

**Author-stated or extraction boundary:** Reported replay savings are estimated and question-only performance is already strong.

**Independent assessment:** A positive reader comparison alone does not establish benefit from the trace. End-to-end prefill, scheduling and service cost require live measurement.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Hold the reader fixed and compare oracle, corrupted, unrelated and length-matched traces. Measure correct-to-wrong flips and a real latency frontier before optimizing overlap.

## Critical assessment and next verification step

The evidence supports the specific settings above. Only abstract/page-level claims checked; detailed tables pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Related notes

- [StartLux-Decision: AutoThink Decision Models with Reinforcement Learning for Calibrated Deliberative Decisions](../startlux-decision/notes.md)
- [ABACUS: Program-Guided Multistep Reasoning over Frozen Judgment Models](../abacus/notes.md)
- [What Can't Jev Decide? Probing the Limits of One-Pass Decision Models](../what-cant-jev-decide/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-abstract-checked`.
- **Material inspected:** Primary abstract and metadata.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
