# Actor, Judge, or Teacher? Understanding Decision Models in Long-Horizon Agents

## Bibliographic metadata

- **Authors:** Haochen Liu, Qianhao Zhu, Zixuan Wang, Dingming Li, Tongbo Chen, Peng Qiu, Yingqi Qu, Weiming Lu, Jun Xiao, Yongliang Shen
- **Date / reviewed version:** Submitted on 12 Nov 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2611.17167); [reviewed version](https://arxiv.org/abs/2611.17167v1).
- **Identifier:** arXiv:2611.17167; [DOI](https://doi.org/10.48550/arXiv.2611.17167).
- **BibTeX key:** `actor_judge_teacher`.
- **Scope:** agents; additional resource.

## Problem

Can a decision model that acts poorly still supply useful training credit?

## Research contribution

Actor/judge role comparison and retrospective action scoring for policy optimization.

## Novelty relative to prior work

**Working assessment:** It separates prospective action choice from hindsight judgment and tests the latter as training supervision. Priority is not independently established by this note.

## Methodology

Three decision models and three LLMs on ALFWorld; Jev teacher on ALFWorld and WebShop. §3.3 combines centered per-action teacher scores with GRPO outcome advantage (λ=0.5). The teacher observes completed trajectories during training and is not queried at test time.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Qwen2.5-1.5B ALFWorld success | 72.8% → 82.9% | Hindsight+Progress teacher versus GRPO outcome-only baseline imported from GiGPO; three inference/evaluation seeds, not three independent training runs | [§3.3 / Table 3](https://arxiv.org/html/2611.17167v1) |
| WebShop success | 56.8% → 71.4% | Same Hindsight+Progress comparison; WebShop success, not its partial-reward Score column or Jev’s own acting success | [§3.3 / Table 3](https://arxiv.org/html/2611.17167v1) |

## Limitations

**Author-stated or extraction boundary:** Policy training uses one teacher. The GRPO comparator is a published GiGPO result; Table 3 averages three evaluation seeds. This is not a claim of a fresh baseline rerun or uncertainty across independent training runs.

**Independent assessment:** Whole-trajectory hindsight is additional information unavailable to an online actor. Teacher gains cannot be interpreted as equal-information actor superiority.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Vary teacher, context and progress question independently. Test whether credit transfers to unseen environments and whether policies exploit frozen-judge blind spots.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#actor-judge-teacher) for corrections and remaining verification limits.

## Related notes

- [RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs](../rlid/notes.md)
- [Reading Right, Acting Wrong: Diagnosing Decision Failures of System One Models in Agent Loops](../reading-right-acting-wrong/notes.md)
- [SanSi: A Looped Typed Decision Model for System 1.5 Thinking](../sansi/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; §3.3/Table 3; Appendix A.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
