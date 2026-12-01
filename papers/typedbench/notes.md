# TypedBench: A Benchmark for Calibration, Framing Sensitivity, and Cost in System One Decision Models

## Bibliographic metadata

- **Authors:** Rahul Sharma, Andrew B. Duncan, Gaétan Marceau Caron, Sebastian J. Vollmer
- **Date / reviewed version:** Submitted on 8 Oct 2026 (v1), last revised 9 Oct 2026 (this version, v2); v2.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.11392); [reviewed version](https://arxiv.org/abs/2610.11392v2).
- **Identifier:** arXiv:2610.11392; [DOI](https://doi.org/10.48550/arXiv.2610.11392).
- **BibTeX key:** `typedbench`.
- **Scope:** benchmark; essential resource #8.

## Problem

Do typed probabilities support robust, cost-sensitive actions beyond classification accuracy?

## Research contribution

Seven policy-labelled generators and nine suites covering framing, calibration, scaling, coherence and decision value.

## Novelty relative to prior work

**Working assessment:** Matched finite-sample calibration references and policy-defined outcomes provide a stronger diagnostic than a single aggregate score. Priority is not independently established by this note.

## Methodology

Jev 1.13.0, Laya, Kev 0.8B–9B and baseline models; paraphrases, permutations and asymmetric losses.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Calibration protocol | 15 ECE bins; 200 null-label resamplings | ECE compared with a matched perfectly calibrated predictor; not a model performance score | [§3.4](https://arxiv.org/html/2610.11392v2) |
| Policy severity accuracy | Jev 0.750; Kev-9B 0.857; Laya typed-decisions 0.407 | Canonical wording, policy generator; subset metric, not overall score | [Table 3](https://arxiv.org/html/2610.11392v2) |
| Probability decision value | Can be worse than argmax | Hosted-model asymmetric-cost result; exact cost cells not extracted | [Abstract](https://arxiv.org/html/2610.11392v2) |

## Limitations

**Author-stated or extraction boundary:** A full limitations-section audit remains open.

The abstract/body wording conflict about encoder versus decoder policy performance is recorded in [sources/conflicts.md](../../sources/conflicts.md); the table above is from the inspected body.

**Independent assessment:** Programmatic policies isolate variables but do not represent all real workloads. Calibration estimates depend on sample size, bins and question wording.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Evaluate transfer of calibration and risk thresholds across schemas. Include end-to-end realized loss and uncertainty rather than treating lower ECE as sufficient evidence of utility.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **confirmed-conflict**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#typedbench) for corrections and remaining verification limits.

## Related notes

- [Calibration and Risk-Budgeted Decisions with System One Models](../calibration-risk-budgeting/notes.md)
- [Do System One Decisions Add Up? A Study of Probabilistic Coherence](../probabilistic-coherence/notes.md)
- [Can the Confidence and Decisions of System 1 Models Be Trusted? An Explainability and Perturbation Audit of Jev-Style Decision Models](../confidence-perturbation-audit/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-source-conflict`.
- **Material inspected:** HTML and abstract-page abstracts; §3.4; Table 3.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
