# Can the Confidence and Decisions of System 1 Models Be Trusted? An Explainability and Perturbation Audit of Jev-Style Decision Models

## Bibliographic metadata

- **Authors:** Julien Delaunay
- **Date / reviewed version:** Submitted on 9 Nov 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2611.12521); [reviewed version](https://arxiv.org/abs/2611.12521v1).
- **Identifier:** arXiv:2611.12521; [DOI](https://doi.org/10.48550/arXiv.2611.12521).
- **BibTeX key:** `confidence_perturbation_audit`.
- **Scope:** reliability; essential resource #10.

## Problem

Are confidence, bundled questions and post-hoc explanations dependable?

## Research contribution

Deterministic perturbation/interference audit and S1-SHAP logit-link evaluation.

## Novelty relative to prior work

**Working assessment:** It separates distribution dispersion from empirical reliability and tests explanation recovery on controlled gates. Priority is not independently established by this note.

## Methodology

Five open models (0.8B–27B), logprob and JSON/CoT baselines; e-SNLI, HANS and controlled suites.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Binary flips | 11.7–22.4% Tev1-0.8B; 0.1–0.2% Tev1-4B | Directional question-bundling conditions; checkpoint-specific, not a universal scaling law | [Abstract](https://arxiv.org/abs/2611.12521v1) |
| Shift calibration | ECE_w 0.030–0.087 versus 0.144 / 0.378 | ≥4B System 1 versus logprob / JSON baselines under syntactic shifts | [Abstract](https://arxiv.org/abs/2611.12521v1) |
| Prompt-injection AUROC | 0.988–0.998 | Tensor Trust N=250, ≥4B models; not general security certification | [Abstract](https://arxiv.org/abs/2611.12521v1) |

## Limitations

**Author-stated or extraction boundary:** Full limitations and per-condition table denominators remain to be extracted.

**Independent assessment:** Synthetic gates test attribution recovery under known triggers, not complete causal explanations of natural decisions.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Identify which layers cause directional interference and test selective interaction between logically dependent questions. Validate uncertainty on fresh attacks and shifted policies.

## Critical assessment and next verification step

The evidence supports the specific settings above. Only abstract/page-level claims checked; detailed tables pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Related notes

- [Narrow Decision Models: A System-1 Architecture for Calibrated, Typed Decisions](../narrow-decision-models/notes.md)
- [Understanding System One Models Using Interpretability Tools](../interpretability-blog/notes.md)
- [Reading Right, Acting Wrong: Diagnosing Decision Failures of System One Models in Agent Loops](../reading-right-acting-wrong/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-abstract-checked`.
- **Material inspected:** Primary abstract and metadata.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
