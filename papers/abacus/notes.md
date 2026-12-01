# ABACUS: Program-Guided Multistep Reasoning over Frozen Judgment Models

## Bibliographic metadata

- **Authors:** Yuhao Wang, Zelin Zang
- **Date / reviewed version:** Submitted on 19 Oct 2026 (v1), last revised 17 Nov 2026 (this version, v2); v2.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.25963); [reviewed version](https://arxiv.org/abs/2610.25963v2).
- **Identifier:** arXiv:2610.25963; [DOI](https://doi.org/10.48550/arXiv.2610.25963).
- **BibTeX key:** `abacus`.
- **Scope:** composition; essential resource #14.

## Problem

Can reusable programs compose local judgments into multistep reasoning without updating model weights?

## Research contribution

Offline construction of semantic query plans and executable programs over frozen judges. **Source conflict:** the versioned abstract differs from the HTML and PDF; see the [conflict record](../../sources/conflicts.md).

## Novelty relative to prior work

**Working assessment:** The offline/online separation makes program reuse and amortized cost central; it does not show arbitrary-task reasoning from one pass. Priority is not independently established by this note.

## Methodology

Kimi constructs blueprints for Kev-4B; nine tasks from MuSR, BigToM and paired FANToM, 1,358 evaluation questions. Results average three blueprints and five judge executions.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Nine-task macro accuracy | 58.60% direct Kev → 84.65% ABACUS | 1,358 questions; task-macro average; source-group paired gain CI [22.54, 29.59] pp | [§4–5; Table 1](https://arxiv.org/html/2610.25963v2) |
| Reasoning comparison | 84.65% versus Kimi 86.02% | Difference −1.37 pp, paired source-group CI [−3.23, +0.51]; fixed recorded predictions | [§5.1](https://arxiv.org/html/2610.25963v2) |

The conflicting abstract's BBH accuracy and speedup are quarantined in [sources/conflicts.md](../../sources/conflicts.md), not treated as corroborated full-text results.

## Limitations

**Author-stated or extraction boundary:** Appendix J acknowledges development-selected tasks, evaluation-based historical blueprint selection and intervals that do not correct post-selection bias.

**Independent assessment:** HTML and extracted PDF agree, but the abstract representation remains inconsistent. These are selected-system results, not a clean untouched-task estimate. Reuse and offline construction costs must be charged separately.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Choose additional judgments adaptively under a budget with held-out routing and correlated-error controls. Start from DiCoNLI only after fixing and documenting splits and composition semantics.

## Critical assessment and next verification step

The narrative-study values are supported by HTML and extracted PDF pp. 1, 4–5. Resolve the version conflict before publication. The PDF screenshot attempt failed, so no visual validation is claimed. Repeated online executions do not constitute independent program-construction runs.

## Verification audit

Rechecked 2026-12-01: **confirmed-conflict**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#abacus) for corrections and remaining verification limits.

## Related notes

- [Do System One Decisions Add Up? A Study of Probabilistic Coherence](../probabilistic-coherence/notes.md)
- [Reading Right, Acting Wrong: Diagnosing Decision Failures of System One Models in Agent Loops](../reading-right-acting-wrong/notes.md)
- [Truncated Reasoning Under a Budget: Evaluating System-1 Models as Decision-Makers](../truncated-reasoning/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-source-conflict`.
- **Material inspected:** HTML abstract; §5.1; Appendix A.2/J; versioned abstract page.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
