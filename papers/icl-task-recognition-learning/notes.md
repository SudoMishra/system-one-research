# What In-Context Learning “Learns” In-Context: Disentangling Task Recognition and Task Learning

## Bibliographic metadata

- **Authors:** Jane Pan, Tianyu Gao, Howard Chen, Danqi Chen
- **Date / reviewed version:** July 2023; ACL Anthology proceedings record.
- **Type / venue:** conference-paper; Findings of ACL 2023, pages 8298–8319.
- **Primary source:** [Source record](https://aclanthology.org/2023.findings-acl.527/); [reviewed version](https://aclanthology.org/2023.findings-acl.527/).
- **DOI:** [10.18653/v1/2023.findings-acl.527](https://doi.org/10.18653/v1/2023.findings-acl.527).
- **BibTeX key:** `icl_task_recognition_learning`.
- **Scope:** foundations; additional resource.

## Problem

Does in-context learning retrieve known task priors or learn new mappings?

## Research contribution

Task recognition (TR) versus task learning (TL) as distinct controlled phenomena.

## Novelty relative to prior work

**Working assessment:** The distinction supplies a foundation for evaluating adaptability; it predates the recent typed-model ecosystem. Priority is not independently established by this note.

## Methodology

Classification tasks using GPT-3, LLaMA and OPT, with controlled demonstration/label interventions.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Scaling pattern | TL improves with model size and demonstrations; TR does not similarly improve | Qualitative publisher-abstract result; exact per-model table metrics not extracted | [ACL Anthology abstract](https://aclanthology.org/2023.findings-acl.527/) |

## Limitations

**Author-stated or extraction boundary:** Full paper limitations and benchmark cells have not been extracted.

**Independent assessment:** The original experiment is not a direct test of decision-specialized checkpoints. Its conclusions cannot establish a specialization trade-off by themselves.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Use matched checkpoints before and after decision tuning. Orthogonally vary novel rules, arbitrary mappings, readout and serialization so that task recognition cannot masquerade as learning.

## Critical assessment and next verification step

The evidence supports the specific settings above. Only abstract/page-level claims checked; detailed tables pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Related notes

- [Symbol tuning improves in-context learning in language models](../symbol-tuning/notes.md)
- [Labels Override Definitions in Jev-Style Typed Decision Models](../labels-override-definitions/notes.md)
- [Releasing the Inner Jev: A Simple Recipe for Open Decision Models](../releasing-the-inner-jev/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-page-checked`.
- **Material inspected:** Primary webpage and displayed bibliographic metadata.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
