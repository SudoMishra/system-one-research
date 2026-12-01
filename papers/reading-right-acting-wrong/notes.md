# Reading Right, Acting Wrong: Diagnosing Decision Failures of System One Models in Agent Loops

## Bibliographic metadata

- **Authors:** Yubo Li, Ramayya Krishnan, Rema Padman
- **Date / reviewed version:** Submitted on 13 Oct 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.18579); [reviewed version](https://arxiv.org/abs/2610.18579v1).
- **Identifier:** arXiv:2610.18579; [DOI](https://doi.org/10.48550/arXiv.2610.18579).
- **BibTeX key:** `reading_right_acting_wrong`.
- **Scope:** interpretability; essential resource #15.

## Problem

Does a wrong next action reflect misreading evidence or failing to use correctly answered facts?

## Research contribution

Paired factual probes and action questions over frozen agent states, with code-composed repairs.

## Novelty relative to prior work

**Working assessment:** Its diagnostic separates measured comprehension from action selection behaviorally; it does not identify an internal circuit. Priority is not independently established by this note.

## Methodology

Seventeen fast systems and one reasoning reference; independent probe answers on matched states.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| JEV paired outcomes | D=0.763; U=0.833; 73.1% of errors with U=1 | 19,663 paired test states; U means every measured fact correct; pooled counts | [Table 2](https://arxiv.org/html/2610.18579v1) |
| Top six systems | 73–85% of decision errors after correct probes | Behavioral probe result, not proof of identical internal representations | [§5.1](https://arxiv.org/html/2610.18579v1) |

## Limitations

**Author-stated or extraction boundary:** The abstract frames the answer as behavioral; the arXiv record’s Comments field calls the findings preliminary. §10 limits the study to frozen-trace decisions, not closed-loop execution, and notes incomplete natural-state probes and known action/location label issues retained with sensitivity analyses.

**Independent assessment:** Probes can omit decisive information, and separately answered probes do not show those facts were represented during the action pass.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Use matched counterfactual facts, rules and option mappings, then causal interventions to distinguish evidence encoding, composition and readout failures. Require held-out repair efficacy.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#reading-right-acting-wrong) for corrections and remaining verification limits.

## Related notes

- [Understanding System One Models Using Interpretability Tools](../interpretability-blog/notes.md)
- [ABACUS: Program-Guided Multistep Reasoning over Frozen Judgment Models](../abacus/notes.md)
- [Actor, Judge, or Teacher? Understanding Decision Models in Long-Horizon Agents](../actor-judge-teacher/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract and arXiv comments; Table 2; §10.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
