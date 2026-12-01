# Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control

## Bibliographic metadata

- **Authors:** Anastasios N. Angelopoulos, Stephen Bates, Emmanuel J. Candès, Michael I. Jordan, Lihua Lei
- **Date / reviewed version:** 3 October 2021; revised 29 September 2022 (v5); v5.
- **Type / venue:** preprint; arXiv v5 used; later journal version not audited.
- **Primary source:** [Source record](https://arxiv.org/abs/2110.01052); [reviewed version](https://arxiv.org/abs/2110.01052v5).
- **Identifier:** arXiv:2110.01052; [DOI](https://doi.org/10.48550/arXiv.2110.01052).
- **BibTeX key:** `learn_then_test`.
- **Scope:** foundations; additional resource.

## Problem

How can a black-box predictor be calibrated to meet explicit risk targets with finite-sample guarantees?

## Research contribution

Reframe risk control as multiple hypothesis testing without refitting the underlying model.

## Novelty relative to prior work

**Working assessment:** This is the statistical foundation used by later risk-budgeted decision work; it is not a SystemOne-specific invention. Priority is not independently established by this note.

## Methodology

In §1.1 the calibration examples are i.i.d.; the predictor is pretrained. §2.1 tests candidate policies with valid null p-values and a family-wise-error-rate (FWER) controlling procedure. Theorem 1 certifies all policies in the returned set simultaneously with probability ≥1−δ; the set may be empty. This is population-risk control over calibration-set randomness.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Guarantee type | Finite-sample risk control | Conditional on the paper's valid sampling/testing assumptions; not a universal per-input correctness guarantee | [arXiv v5 abstract](https://arxiv.org/abs/2110.01052v5) |
| Empirical metrics | Not extracted | Worked-example metric tables and theorem proofs remain to audit | [Verification boundary](https://arxiv.org/abs/2110.01052v5) |

## Limitations

**Author-stated or extraction boundary:** Theorem 1’s statement and §1.1 sampling setup were checked; full proofs and example-specific tests remain unaudited. Its guarantee requires null-valid p-values and an FWER procedure, not merely a calibrated-looking output.

**Independent assessment:** Do not transfer a guarantee to drifted or adaptively reused data without proving the required assumptions. A rejected policy may offer no useful coverage.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Study risk control for correlated, adaptively selected judgment graphs. Explicitly account for policy-search multiplicity, repeated calibration and the fallback's utility.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **expanded**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#learn-then-test) for corrections and remaining verification limits.

## Related notes

- [Calibration and Risk-Budgeted Decisions with System One Models](../calibration-risk-budgeting/notes.md)
- [On Calibration of Modern Neural Networks](../modern-neural-calibration/notes.md)
- [Do System One Decisions Add Up? A Study of Probabilistic Coherence](../probabilistic-coherence/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** arXiv metadata; §1.1; §2.1/Theorem1.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
