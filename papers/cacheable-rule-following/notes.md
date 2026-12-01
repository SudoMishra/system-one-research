# Can a Cacheable Decision Model Follow Rules?

## Bibliographic metadata

- **Authors:** Dushyant Rajput, Nirdesh Chauhan, Siddharth Kosaraju
- **Date / reviewed version:** Submitted on 29 Sep 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2609.37832); [reviewed version](https://arxiv.org/abs/2609.37832v1).
- **Identifier:** arXiv:2609.37832; [DOI](https://doi.org/10.48550/arXiv.2609.37832).
- **BibTeX key:** `cacheable_rule_following`.
- **Scope:** architecture; essential resource #6.

## Problem

What rule-following capability is lost when joint state–candidate scoring is factorized for caching?

## Research contribution

Controlled conversion, counterfactual supervision and real-prose transfer experiments on Certo.

## Novelty relative to prior work

**Working assessment:** Its value is separating synthetic recovery from transfer to unseen human-authored rules. Priority is not independently established by this note.

## Methodology

Qwen3-4B Certo; joint versus independent scoring, synthetic rule tests and real-rule pilot.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Synthetic recall@1 | 1.00 → 0.24 | Tested cacheable conversion; joint scorer remains 1.00 | [Abstract](https://arxiv.org/abs/2609.37832v1) |
| Real short-tier accuracy | 0.861 joint versus 0.500 cacheable | After fixing a truncation confound; joint-minus-cacheable paired CI [+0.167, +0.556] | [Abstract](https://arxiv.org/abs/2609.37832v1) |
| Real hard-tier accuracy | 0.655 versus 0.483 | Joint versus cacheable; n=29, directional but non-significant result | [Abstract](https://arxiv.org/abs/2609.37832v1) |

## Limitations

**Author-stated or extraction boundary:** Authors do not isolate whether recovered synthetic predictions depend on the supplied rule; real-rule transfer is not established.

**Independent assessment:** Small real-rule pilot and one conversion do not prove an inherent impossibility of cacheable reasoning.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Use held-out rule sources and counterfactual-rule interventions to distinguish learning a task distribution from actually applying its rule. Compare partial joint encoding at equal measured latency.

## Critical assessment and next verification step

The evidence supports the specific settings above. Only abstract/page-level claims checked; detailed tables pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#cacheable-rule-following) for corrections and remaining verification limits.

## Related notes

- [Jeva: System One Models from First Principles](../jeva/notes.md)
- [Narrow Decision Models: A System-1 Architecture for Calibrated, Typed Decisions](../narrow-decision-models/notes.md)
- [What In-Context Learning “Learns” In-Context: Disentangling Task Recognition and Task Learning](../icl-task-recognition-learning/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-abstract-checked`.
- **Material inspected:** HTML abstract and introduction.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
