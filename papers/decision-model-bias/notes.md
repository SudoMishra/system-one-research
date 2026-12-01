# Are AI Decision Models Biased? A Case Study of Jev

## Bibliographic metadata

- **Authors:** Ilaria Imperatrice, Taisia Kameneva, Adam Eric Greenberg, Alessandro Romano
- **Date / reviewed version:** Submitted on 14 Oct 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.19619); [reviewed version](https://arxiv.org/abs/2610.19619v1).
- **Identifier:** arXiv:2610.19619; [DOI](https://doi.org/10.48550/arXiv.2610.19619).
- **BibTeX key:** `decision_model_bias`.
- **Scope:** reliability; additional resource.

## Problem

Do selected answers hide cognitive-bias effects in probability outputs?

## Research contribution

Bias paradigms, reflection tasks, demographic pricing probes and conjunction formulations.

## Novelty relative to prior work

**Working assessment:** Probability shifts and reformulation effects reveal fragility hidden by familiar benchmark answers. Priority is not independently established by this note.

## Methodology

41,500 initial responses; follow-up 15,000 responses across 30 conjunction tasks.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Conjunction-rule violations | 54% of responses | Follow-up 15,000-response set; varies with formulation and answer order | [Abstract](https://arxiv.org/abs/2610.19619v1) |
| Response counts | 41,500 initial; 15,000 additional | Do not describe 54% as the rate across all initial paradigms | [Abstract](https://arxiv.org/abs/2610.19619v1) |

## Limitations

**Author-stated or extraction boundary:** §9 says most paradigms use just one original and one edited scenario. Conditions were collected in separate runs, so service-state differences cannot be excluded. Pricing/sentencing values are probability-weighted indices over fixed grids, not continuously calibrated prices or sentences.

**Independent assessment:** Repeated responses are not independent task diversity. Human-bias paradigms and fairness guarantees are different evidentiary targets.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Separate option order, phrasing, semantic knowledge and probability coherence with paired controls. Compare returned distributions as well as final actions under explicit utility functions.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#decision-model-bias) for corrections and remaining verification limits.

## Related notes

- [Do System One Decisions Add Up? A Study of Probabilistic Coherence](../probabilistic-coherence/notes.md)
- [Labels Override Definitions in Jev-Style Typed Decision Models](../labels-override-definitions/notes.md)
- [SO-Arena: Benchmarking the Capability Spectrum and Reliability of System One Models](../so-arena/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; §9.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
