# SanSi: A Looped Typed Decision Model for System 1.5 Thinking

## Bibliographic metadata

- **Authors:** Shuyu Gan, Young-Jun Lee, Dongyeop Kang
- **Date / reviewed version:** Submitted on 6 Oct 2026 (v1), last revised 10 Oct 2026 (this version, v2); v2.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.07730); [reviewed version](https://arxiv.org/abs/2610.07730v2).
- **Identifier:** arXiv:2610.07730; [DOI](https://doi.org/10.48550/arXiv.2610.07730).
- **BibTeX key:** `sansi`.
- **Scope:** adaptive-compute; essential resource #16.

## Problem

Can a typed model gain reasoning depth through hidden-state recurrence without decoding text?

## Research contribution

Looped pretrained backbone with readouts and proper-scoring supervision at every loop.

## Novelty relative to prior work

**Working assessment:** Budget-flexible recurrent computation is tested against matched non-looped models and as an RL judge. Priority is not independently established by this note.

## Methodology

One through eight loops; decision tests plus depth-controlled tasks and generator optimization.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Decision accuracy | 72.0%; +13.5 pp over matched non-looped shape | 10,027 test decisions from 59 sources | [Abstract](https://arxiv.org/html/2610.07730v2) |
| RL judge | 37.0% → 52.1% ±1.9 graded correct (training-seed SD) | 3,000 2WikiMultiHopQA test questions after 400 GRPO steps; eight-loop reward, three training seeds | [§8; Appendix I, Table 43](https://arxiv.org/html/2610.07730v2) |
| Exact match (%) | 32.5 → 32.2 ±3.8 (training-seed SD) | Same verifier case study; graded correctness gain is not EM gain | [Appendix I.4](https://arxiv.org/html/2610.07730v2) |

## Limitations

**Author-stated or extraction boundary:** Appendix I notes that question-bootstrap intervals do not cover all training-seed variation; answer form changes affect metrics.

**Independent assessment:** Recurrence gains depend on looped pretraining and compute. Judge-graded answer gains require separate exact-match and reward-hacking checks.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Compare latent loops, text reasoning and larger dense models on matched end-to-end budgets. Localize which computations change between loops using causal interventions.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#sansi) for corrections and remaining verification limits.

## Related notes

- [LEV: Thinking Fast and Deep with Looped Decision Models](../lev/notes.md)
- [From Large Language Models to Efficient System One Models via Adaptive Computation](../nestone/notes.md)
- [Actor, Judge, or Teacher? Understanding Decision Models in Long-Horizon Agents](../actor-judge-teacher/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** §§1,5.1,8; Tables 43–45; Appendix I.4.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
