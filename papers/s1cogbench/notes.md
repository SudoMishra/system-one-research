# S1CogBench: What System One Decision Models Can and Cannot Do on Cognitive Experiments

## Bibliographic metadata

- **Authors:** Dengzhe Hou, Kazunori D Yamada
- **Date / reviewed version:** Submitted on 31 Oct 2026 (v1), last revised 14 Nov 2026 (this version, v2); v2.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2611.00911); [reviewed version](https://arxiv.org/abs/2611.00911v2).
- **Identifier:** arXiv:2611.00911; [DOI](https://doi.org/10.48550/arXiv.2611.00911).
- **BibTeX key:** `s1cogbench`.
- **Scope:** benchmark; essential resource #12.

## Problem

What cognitive abilities are hidden by aggregate decision-model scores?

## Research contribution

Established cognitive tasks evaluated through behavioral manipulations and readout controls.

## Novelty relative to prior work

**Working assessment:** It examines information acquisition, feedback adaptation and human-response patterns rather than adding only classification datasets. Priority is not independently established by this note.

## Methodology

Seven open models plus hosted Jev; human-response prediction, autonomous execution and controlled changes.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Coverage | 24 cognitive tasks; 27 evaluation modes | Benchmark composition, not accuracy | [Abstract](https://arxiv.org/abs/2611.00911v2) |
| RLWM / WCST | Jev 89.5% / 28.5% accuracy | RLWM under human-block histories; WCST autonomous correct-choice rate; different protocols and denominators | [§4.3](https://arxiv.org/html/2611.00911v2) |
| Matched latency ratio | 1.0024–1.0202× | One-token generation / legal-choice forward pass; Llama and Qwen; 200 paired inputs in each of six modes; matched hardware/cache; not answer-validity evaluation | [§4.5; Appendix C](https://arxiv.org/html/2611.00911v2) |

## Limitations

**Author-stated or extraction boundary:** Limitations identify text/history adaptations, free observations in autonomous Mouselab, training overlap and confounded architecture comparisons.

**Independent assessment:** Human-likeness and task success are different objectives. Aggregate cognitive claims require task-level measures and faithful control of the extraction interface.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Test task-learning acquisition with arbitrary rules before and after decision specialization. Design information-gathering tasks where observations have a measurable cost and expected value.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected sections/tables checked; complete protocol/code/data audit pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#s1cogbench) for corrections and remaining verification limits.

## Related notes

- [System1-Arena: Which Decisions Can Be Left to System 1?](../system1-arena/notes.md)
- [What In-Context Learning “Learns” In-Context: Disentangling Task Recognition and Task Learning](../icl-task-recognition-learning/notes.md)
- [What Can't Jev Decide? Probing the Limits of One-Pass Decision Models](../what-cant-jev-decide/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Table 1; §§4.3,4.5; Appendix C.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
