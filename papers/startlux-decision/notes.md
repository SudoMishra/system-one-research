# StartLux-Decision: AutoThink Decision Models with Reinforcement Learning for Calibrated Deliberative Decisions

## Bibliographic metadata

- **Authors:** Xialie Zhuang, Zunhai Su, Jia Pan, Ngai Wong, Guanhua Chen, Chuan-Wei Kuo
- **Date / reviewed version:** Submitted on 12 Oct 2026 (v1), last revised 20 Oct 2026 (this version, v2); v2.
- **Type / venue:** technical-report; arXiv technical report (record comments); peer review not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.17309); [reviewed version](https://arxiv.org/abs/2610.17309v2).
- **Identifier:** arXiv:2610.17309; [DOI](https://doi.org/10.48550/arXiv.2610.17309).
- **BibTeX key:** `startlux_decision`.
- **Scope:** adaptive-compute; additional resource.
- **Additional primary source:** [Project website](https://decision.startlux.com/).

## Problem

Can typed inference spend reasoning tokens only on uncertain cases while preserving probability quality?

## Research contribution

Instant and AutoThink families, three-stage training, RLCD² and DecisionPivot contrast pairs.

## Novelty relative to prior work

**Working assessment:** Proper-score decision improvement and reasoning-length penalties connect selective deliberation with decision-quality training. Priority is not independently established by this note.

## Methodology

0.8B–27B family; confidence gate; reasoning supervision and reinforcement learning.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| DecisionPivot pair accuracy gain | +18.4 / +12.4 / +11.5 pp at 4B / 9B / 27B | AutoThink versus size-matched Instant checkpoints; not the same AutoThink checkpoint with reasoning disabled. Pair metric requires both decisions correct | [§4.3](https://arxiv.org/html/2610.17309v2) |
| Reasoning reductions | Up to 65% shorter; up to +48 pp termination | RLCD² versus pre-RL traces under a generation limit; maxima across settings | [Abstract](https://arxiv.org/abs/2610.17309v2) |
| Development score | 27B AutoThink 73.4 | Public subset of Decision Index 0.3; author website says used for model/recipe selection | [Abstract; project website FAQ](https://decision.startlux.com/) |

## Limitations

**Author-stated or extraction boundary:** Project website explicitly labels Decision Index public-subset results development numbers and DecisionPivot independent evaluation.

**Independent assessment:** Reasoning gate, checkpoint and budget change the frontier. Do not compare 73.4 to other benchmarks' raw accuracy.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Use fixed held-out gates and corrupted/length-matched reasoning controls to test whether reasoning contributes evidence or simply changes answer priors.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#startlux-decision) for corrections and remaining verification limits.

## Related notes

- [Truncated Reasoning Under a Budget: Evaluating System-1 Models as Decision-Makers](../truncated-reasoning/notes.md)
- [LEV: Thinking Fast and Deep with Looped Decision Models](../lev/notes.md)
- [Releasing the Inner Jev: A Simple Recipe for Open Decision Models](../releasing-the-inner-jev/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract and arXiv Comments; §4.3; §5.2; project website.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
