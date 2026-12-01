# RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs

## Bibliographic metadata

- **Authors:** Ziyi Chen, Yan Zhang, Jianhui Wei, Jianing Yin, Daoan Zhang
- **Date / reviewed version:** Submitted on 2 Nov 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2611.02455); [reviewed version](https://arxiv.org/abs/2611.02455v1).
- **Identifier:** arXiv:2611.02455; [DOI](https://doi.org/10.48550/arXiv.2611.02455).
- **BibTeX key:** `rlid`.
- **Scope:** agents; essential resource #18.

## Problem

Can RL optimize executable action probabilities without variance from textual realizations and parsing?

## Research contribution

Decision-plane action optimization, gradient analysis and transfer back to generative policies.

## Novelty relative to prior work

**Working assessment:** It combines an action-marginalization argument with controlled decision-RL and distillation experiments. Priority is not independently established by this note.

## Methodology

Compile observations, optional memory and action menu; categorical decision policy; evaluate ARC, Countdown, Sokoban and ALFWorld.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Timed ALFWorld pipeline | 99.3% unseen success in 12.70 H100 GPU-h versus 86.6% in 17.34 | Complete route versus token-level RL of same Qwen2.5-1.5B LLM and runner; one exclusive timed run | [Table 25](https://arxiv.org/html/2611.02455v1) |
| Best memory setting | 100% unseen and seen success | 134 unseen and 140 seen ALFWorld games; Qwen2.5-1.5B generative student with memory, distilled from a refined decision-plane policy (Table 6 / Appendix N) | [Abstract; Table 6](https://arxiv.org/html/2611.02455v1) |

## Limitations

**Author-stated or extraction boundary:** The gradient claim holds within a fixed text policy; complete-route timing is one run.

**Independent assessment:** Memory, admissible-action menus, training and distillation are separate contributors. The best 100% result is not the timed 99.3% configuration.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Factor the effects of memory, menu quality and direct action optimization under matched training budgets. Test changing action inventories and partially observable long horizons.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#rlid) for corrections and remaining verification limits.

## Related notes

- [Actor, Judge, or Teacher? Understanding Decision Models in Long-Horizon Agents](../actor-judge-teacher/notes.md)
- [System 1 agents: a method for local, reliable and fast agentic AI](../system-1-agents/notes.md)
- [ABACUS: Program-Guided Multistep Reasoning over Frozen Judgment Models](../abacus/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** §6.2; Tables 6,24–25.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
