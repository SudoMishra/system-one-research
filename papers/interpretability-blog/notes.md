# Understanding System One Models Using Interpretability Tools

## Bibliographic metadata

- **Authors:** Basil Labib
- **Date / reviewed version:** 4 October 2026 (displayed post date); live post accessed 2026-12-01.
- **Type / venue:** blog; Author blog; non-paper, not peer reviewed.
- **Primary source:** [Source record](https://basillabib.com/post/understanding-system-one-models-using-interpretability-tools/); [reviewed version](https://basillabib.com/post/understanding-system-one-models-using-interpretability-tools/).
- **BibTeX key:** `interpretability_blog`.
- **Scope:** interpretability; additional resource.

## Problem

Which interpretability tools expose behavior inside open decision-model students?

## Research contribution

Exploratory probes, decision lens, activation patching, CKA, SAEs and adapter attribution.

## Novelty relative to prior work

**Working assessment:** This is an exploratory non-paper lead for experiments; its priority and generality claims are not accepted as established. Priority is not independently established by this note.

## Methodology

Jev-9B student versus Qwen backbone, Tev1-4B/0.8B; small constructed and held-out sets.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Decision formation | After layer 24 in Jev-9B | Three primitives; activation-patching discussion uses 40 pairs | [When does decision form?](https://basillabib.com/post/understanding-system-one-models-using-interpretability-tools/) |
| Guardrail ASR | 37% → 3.6% on initial scenarios | Blanking field tokens; post explicitly reports failure to generalize to fresh attacks | [Can we exploit model internals…?](https://basillabib.com/post/understanding-system-one-models-using-interpretability-tools/) |

## Limitations

**Author-stated or extraction boundary:** Author calls results indicative, small-scale and compute-limited; synthetic attacks, fractional training and reimplemented MAttr are explicit caveats.

**Independent assessment:** Student findings cannot be attributed to proprietary Jev. Probe accuracy is not a causal explanation, and successful patching can be distribution-specific.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Reproduce the claimed layer effects with registered interventions and fresh rule families. Test out-of-distribution guardrail efficacy, then compare learned error probes with calibrated output confidence.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **corrected**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#interpretability-blog) for corrections and remaining verification limits.

## Related notes

- [Reading Right, Acting Wrong: Diagnosing Decision Failures of System One Models in Agent Loops](../reading-right-acting-wrong/notes.md)
- [Can the Confidence and Decisions of System 1 Models Be Trusted? An Explainability and Perturbation Audit of Jev-Style Decision Models](../confidence-perturbation-audit/notes.md)
- [From Large Language Models to Efficient System One Models via Adaptive Computation](../nestone/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Page date; decision formation; guardrails; limitations.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
