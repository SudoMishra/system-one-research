# Narrow Decision Models: A System-1 Architecture for Calibrated, Typed Decisions

## Bibliographic metadata

- **Authors:** Carlos André Antunes, Aldry Albuquerque, Gabriel de Melo Schmith, Natã Batista, Pedro Oziel Escobar da Silva, Stefano Benko Rossi, Lingrid Dietrich Lorenz da Silva, Flávia Cristina da Costa, Thiago Bertotto, Luis Fernando Fausto
- **Date / reviewed version:** Submitted on 18 Oct 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.25553); [reviewed version](https://arxiv.org/abs/2610.25553v1).
- **Identifier:** arXiv:2610.25553; [DOI](https://doi.org/10.48550/arXiv.2610.25553).
- **BibTeX key:** `narrow_decision_models`.
- **Scope:** architecture; essential resource #7.

## Problem

Can an organization train a small, testable typed-decision model with explicit structural properties?

## Research contribution

Prefix-tree requests, logical positions, block attention, proper scoring and composed routing rubrics.

## Novelty relative to prior work

**Working assessment:** The contribution is a specified organization-specific architecture and validation protocol, distinct from generalist capability claims. Priority is not independently established by this note.

## Methodology

Bidirectional ModernBERT-family encoder; isolated questions/options sharing a state; public/fictitious validation and preliminary legal data.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Production agreement | 91% | Held-out real legal documents; agreement with production LLM classifier, not gold-label accuracy | [Abstract](https://arxiv.org/html/2610.25553v1) |
| Structural validation | Invariances hold to rounding | Small trained validation instance; no numeric tolerance extracted | [Abstract](https://arxiv.org/html/2610.25553v1) |

## Limitations

**Author-stated or extraction boundary:** §12 identifies synthetic-to-real gaps and rubric misspecification; full real-production results are deferred.

**Independent assessment:** An incorrect reference classifier can be agreed with. Formal isolation also prevents potentially useful interaction between dependent questions.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Compare complete isolation with dependency-aware interaction. Test exact invariances separately from semantic robustness to paraphrases and new policies.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Related notes

- [Jeva: System One Models from First Principles](../jeva/notes.md)
- [Can the Confidence and Decisions of System 1 Models Be Trusted? An Explainability and Perturbation Audit of Jev-Style Decision Models](../confidence-perturbation-audit/notes.md)
- [Do System One Decisions Add Up? A Study of Probabilistic Coherence](../probabilistic-coherence/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; encoder description; §12.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
