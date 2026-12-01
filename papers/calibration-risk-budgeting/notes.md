# Calibration and Risk-Budgeted Decisions with System One Models

## Bibliographic metadata

- **Authors:** Soundouss Messoudi, Youness Mansar
- **Date / reviewed version:** Submitted on 14 Oct 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.19811); [reviewed version](https://arxiv.org/abs/2610.19811v1).
- **Identifier:** arXiv:2610.19811; [DOI](https://doi.org/10.48550/arXiv.2610.19811).
- **BibTeX key:** `calibration_risk_budgeting`.
- **Scope:** reliability; additional resource.

## Problem

How should uncertain binary decisions be made when human deferral is unavailable?

## Research contribution

Conservative fallback with false-omission risk controlled in the useful-action subset through Learn Then Test.

## Novelty relative to prior work

**Working assessment:** The contribution applies existing finite-sample risk control to deployment policies for decision scores; LTT itself is prior work. Priority is not independently established by this note.

## Methodology

Six moderation/safety/reranking datasets; 47 model–dataset pairs across risk budgets.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Target-risk exceedances | Naive 105/250 (42.0%); empirical 108/209 (51.7%); LTT 12/153 (7.8%) | Evaluable settings with defined test risk; denominators differ | [Table 3](https://arxiv.org/html/2610.19811v1) |
| LTT non-deployment | 129 settings | Certification often declines deployment; 7.8% is not per-example error or δ | [Table 3](https://arxiv.org/html/2610.19811v1) |

## Limitations

**Author-stated or extraction boundary:** Table 3 separates undefined risk, no feasible threshold and non-deployment rather than treating them as successful deployment.

**Independent assessment:** Finite-sample guarantees require their sampling and testing assumptions. Safety and utility comparisons must include coverage and fallback cost.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Extend to composed decisions with dependent errors and distribution drift. Evaluate conditional subgroup risk without presenting aggregate certification as a universal guarantee.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Related notes

- [Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control](../learn-then-test/notes.md)
- [TypedBench: A Benchmark for Calibration, Framing Sensitivity, and Cost in System One Decision Models](../typedbench/notes.md)
- [On Calibration of Modern Neural Networks](../modern-neural-calibration/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; §6.2; Table 3.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
