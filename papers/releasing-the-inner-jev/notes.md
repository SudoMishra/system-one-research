# Releasing the Inner Jev: A Simple Recipe for Open Decision Models

## Bibliographic metadata

- **Authors:** Jonathan Geuter, Andrew Cheng, David Alvarez-Melis
- **Date / reviewed version:** Submitted 12 October 2026; revised 19 November 2026 (v2); v2.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.17205); [reviewed version](https://arxiv.org/abs/2610.17205v2).
- **Identifier:** arXiv:2610.17205; [DOI](https://doi.org/10.48550/arXiv.2610.17205).
- **BibTeX key:** `releasing_the_inner_jev`.
- **Scope:** architecture; essential resource #3.

## Problem

Does a useful decision model require a new architecture or special training?

## Research contribution

Letter-logit readout baseline, supervised LoRA recipe, initialized decision head, OpenDecisions and DecisionBank.

## Novelty relative to prior work

**Working assessment:** A strong contribution is testing minimal readout and adaptation baselines; this does not establish the invention of label-logit classification. Priority is not independently established by this note.

## Methodology

Four instruction-tuned backbones; LoRA and initialized decision-head training, with model averaging across three seeds. §4 fits temperatures by question type, constrained to T≥1. The released serving code additionally snaps yes/no probabilities between 0.2 and 0.8 to 0.199 or 0.801; the output pipeline is therefore more than temperature scaling.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| OpenDecisions Capability | Gemma 4 31B: 79.6 zero-shot; 89.0 fine-tuned; Jev: 80.1 | 2,352 validation questions; Capability combines chance-corrected accuracy and calibration, not raw accuracy | [Abstract; §3 Scoring](https://arxiv.org/html/2610.17205v2) |
| Training data | 261,561 decisions | DecisionBank training mixture | [Table 2](https://arxiv.org/html/2610.17205v2) |

## Limitations

**Author-stated or extraction boundary:** The paper calls OpenDecisions a validation set; §6 discusses data limitations.

**Independent assessment:** Validation alignment and LLM-assisted labels limit independent generalization claims. The letter readout supports up to 16 options (§4); deployment-format changes require retesting.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Measure whether matched decision post-training improves ordinary classification while weakening arbitrary-rule learning. Cross language, label renaming, readout and serialization independently.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#releasing-the-inner-jev) for corrections and remaining verification limits.

## Related notes

- [Small Heads, Strong Decisions: A Controlled Study of Typed-Decision Models](../small-heads-strong-decisions/notes.md)
- [Labels Override Definitions in Jev-Style Typed Decision Models](../labels-override-definitions/notes.md)
- [Symbol tuning improves in-context learning in language models](../symbol-tuning/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; §§3–4; Table 2; §6.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
