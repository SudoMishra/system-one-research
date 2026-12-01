# Labels Override Definitions in Jev-Style Typed Decision Models

## Bibliographic metadata

- **Authors:** Seyedarmin Azizi, Erfan Baghaei Potraghloo, Massoud Pedram
- **Date / reviewed version:** Submitted on 1 Oct 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.02586); [reviewed version](https://arxiv.org/abs/2610.02586v1).
- **Identifier:** arXiv:2610.02586; [DOI](https://doi.org/10.48550/arXiv.2610.02586).
- **BibTeX key:** `labels_override_definitions`.
- **Scope:** reliability; essential resource #9.

## Problem

Do typed decisions follow caller definitions when familiar labels contradict them?

## Research contribution

Option-label bias tests and reciprocal edits to two implementations’ prompt rendering, with fixed weights. Here “both directions” means adding/removing label text, not changing the attention mask.

## Novelty relative to prior work

**Working assessment:** The causal implementation change distinguishes serialization effects from the decision-head explanation. Priority is not independently established by this note.

## Methodology

Four open models, three Qwen2.5 readouts, eleven classification tasks and synthetic PolicyBench.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| laya-td accuracy | 0.8559 without definitions versus 0.8487 baseline | Definition deletion; not evidence that definitions never matter | [Abstract](https://arxiv.org/abs/2610.02586v1) |
| Neutral renaming gain | +0.1511 [0.1377, 0.1646] | A/B option labels; interval reported by authors | [Abstract](https://arxiv.org/abs/2610.02586v1) |
| von accuracy | 0.8511 → 0.2281 | Adding contradictory labels through rendering, without changing weights | [Abstract](https://arxiv.org/abs/2610.02586v1) |

## Limitations

**Author-stated or extraction boundary:** The study targets inspectable open implementations; the abstract does not establish behavior of proprietary Jev internals.

**Independent assessment:** Serialization intervention supports causality for the tested effect but does not eliminate semantic-prior bias in all models.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Cross training stage, rendering and readout in a matched study. Test genuinely new rules and arbitrary labels beyond familiar sentiment reversals.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#labels-override-definitions) for corrections and remaining verification limits.

## Related notes

- [Symbol tuning improves in-context learning in language models](../symbol-tuning/notes.md)
- [What In-Context Learning “Learns” In-Context: Disentangling Task Recognition and Task Learning](../icl-task-recognition-learning/notes.md)
- [Releasing the Inner Jev: A Simple Recipe for Open Decision Models](../releasing-the-inner-jev/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; Figure 1; §7.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
