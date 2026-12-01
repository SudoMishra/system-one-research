# System1-Arena: Which Decisions Can Be Left to System 1?

## Bibliographic metadata

- **Authors:** Tianyu Chen, Xinyang Liu, Ruyi An, Zhendong Wang, Mingyuan Zhou
- **Date / reviewed version:** Submitted on 15 Oct 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.21244); [reviewed version](https://arxiv.org/abs/2610.21244v1).
- **Identifier:** arXiv:2610.21244; [DOI](https://doi.org/10.48550/arXiv.2610.21244).
- **BibTeX key:** `system1_arena`.
- **Scope:** benchmark; essential resource #11.

## Problem

Which discrete decisions can fast models handle, including when the world changes during inference?

## Research contribution

Common probabilistic requests across non-agentic tasks and closed-loop environments.

## Novelty relative to prior work

**Working assessment:** Combining static decision evaluation with real-time environments exposes costs hidden by isolated accuracy. Priority is not independently established by this note.

## Methodology

30 models: 7 closed LLMs, 13 answer-token open LLMs and 10 System-1 models.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Coverage | 92,125 questions; 105 tasks; 268 public sources; 138 environments | Full corpus. §4 static model comparison covers 85,305 questions / 94 tasks; remaining static game/embodied questions are excluded from that comparison | [Abstract; §§3.3–4](https://arxiv.org/html/2610.21244v1) |
| Latency | One-quarter of fast closed-LLM latency | Largest System-1 models on non-agentic tasks; abstract aggregate, exact model/hardware cells not extracted | [Abstract](https://arxiv.org/abs/2610.21244v1) |
| Agent steps / episode success | Jev 1.13: 67.8% / 17.4%; Vega-27B: 67.8% / 26.5%; Gemma-4-31B: 71.3% / 32.9% | Step accuracy averages seven tasks, 3,481 steps; closed-loop table covers 127 environments, distinct from 138 total benchmark environments | [Table 2](https://arxiv.org/html/2610.21244v1) |

## Limitations

**Author-stated or extraction boundary:** Full limitations section has not been audited.

**Independent assessment:** Coverage and aggregation do not isolate planning, memory, state extraction or action-menu quality. Hosted latency depends on serving conditions.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Control the action menu and state abstraction while varying decision depth. Measure local correctness and full-episode success together, including real-time deadline losses.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected sections/tables checked; complete protocol/code/data audit pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#system1-arena) for corrections and remaining verification limits.

## Related notes

- [S1CogBench: What System One Decision Models Can and Cannot Do on Cognitive Experiments](../s1cogbench/notes.md)
- [SO-Arena: Benchmarking the Capability Spectrum and Reliability of System One Models](../so-arena/notes.md)
- [Actor, Judge, or Teacher? Understanding Decision Models in Long-Horizon Agents](../actor-judge-teacher/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; §§3.3–4; Table 2.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
