# On Calibration of Modern Neural Networks

## Bibliographic metadata

- **Authors:** Chuan Guo, Geoff Pleiss, Yu Sun, Kilian Q. Weinberger
- **Date / reviewed version:** 2017; PMLR proceedings record.
- **Type / venue:** conference-paper; ICML 2017, PMLR 70, pages 1321–1330.
- **Primary source:** [Source record](https://proceedings.mlr.press/v70/guo17a.html); [reviewed version](https://proceedings.mlr.press/v70/guo17a.html).
- **BibTeX key:** `modern_neural_calibration`.
- **Scope:** foundations; additional resource.

## Problem

Do neural confidence scores represent empirical correctness likelihood?

## Research contribution

Empirical miscalibration analysis and practical comparison of post-processing methods.

## Novelty relative to prior work

**Working assessment:** Temperature scaling is an established baseline that recent decision-model work must compare against. Priority is not independently established by this note.

## Methodology

Image and document classifiers; evaluate architecture/training factors and post-processing calibration. §4.2 fits one positive scalar temperature by validation NLL; it preserves the class argmax.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Main finding | Temperature scaling effective on most tested datasets | Publisher abstract; no exact ECE cell extracted here | [PMLR abstract](https://proceedings.mlr.press/v70/guo17a.html) |
| CIFAR-100 ResNet-110 ECE | 16.53% uncalibrated → 1.26% temperature scaling | Table 1 uses 15 ECE bins; same classifier, one validation-fitted temperature, not an accuracy gain | [PDF §4.2 / Table 1, p.1326](https://proceedings.mlr.press/v70/guo17a/guo17a.pdf) |

## Limitations

**Author-stated or extraction boundary:** The publisher record, §4.2 and Table 1 were inspected; a complete experimental and limitations audit remains open.

**Independent assessment:** A fixed temperature does not guarantee conditional calibration, calibrated abstention or robustness after changing schema and distribution.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Evaluate temperature transfer across task types, candidate counts and post-training stages. Compare global ECE with group risk and realized decision cost.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **expanded**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#modern-neural-calibration) for corrections and remaining verification limits.

## Related notes

- [Calibration and Risk-Budgeted Decisions with System One Models](../calibration-risk-budgeting/notes.md)
- [TypedBench: A Benchmark for Calibration, Framing Sensitivity, and Cost in System One Decision Models](../typedbench/notes.md)
- [Releasing the Inner Jev: A Simple Recipe for Open Decision Models](../releasing-the-inner-jev/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Publisher metadata; PDF §4.2; Table1 (printed p.1326).
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
