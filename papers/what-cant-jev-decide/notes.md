# What Can't Jev Decide? Probing the Limits of One-Pass Decision Models

## Bibliographic metadata

- **Authors:** Wang Yang, Xinpeng Li, Yanyan Zhang, Chuang Ma, Shouren Wang, Jianzhe Wei, Liqin Ye, Xiaoran Cai, Mohsen Hariri, Vipin Chaudhary, Xiaotian Han
- **Date / reviewed version:** Submitted on 18 Oct 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2610.24929); [reviewed version](https://arxiv.org/abs/2610.24929v1).
- **Identifier:** arXiv:2610.24929; [DOI](https://doi.org/10.48550/arXiv.2610.24929).
- **BibTeX key:** `what_cant_jev_decide`.
- **Scope:** benchmark; additional resource.

## Problem

Where do long-context selection, repeated state updates and reasoning requirements break one-pass decisions?

## Research contribution

Controlled diagnostic varying record updates and stale summaries, plus real decision items grouped by reference reasoning needs.

## Novelty relative to prior work

**Working assessment:** The useful separation is retrieval versus temporal state composition and inherited input errors. Priority is not independently established by this note.

## Methodology

Jev and open replicas; controlled length/options/update tests and reference-LLM difficulty stratification.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Retrieval boundary | No errors up to 20k tokens and 64 options | Tested record-selection tasks, not arbitrary long-context reasoning | [Abstract](https://arxiv.org/abs/2610.24929v1) |
| Sixteen updates | 53–80% accuracy | Repeated updates to one user; condition-dependent range | [Abstract](https://arxiv.org/abs/2610.24929v1) |
| Real-item split | 97.5% of 646 one-pass items versus 73.9% of 92 reasoning items | Table 3: 738 retained real items from 1,131 candidates. Qwen3.8-27B direct-readout correctness defines the split; reference also affects selection. Abstract rounds 73.9% to 74% | [§4 / Table 3](https://arxiv.org/html/2610.24929v1) |

## Limitations

**Author-stated or extraction boundary:** The abstract reports confidence failure for stale-input inherited errors and unsuccessful hand-off options.

**Independent assessment:** Reference thinking-token demand is an operational difficulty proxy, not a theorem about one-pass computational limits.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Construct exact update-depth generators with counterbalanced record similarity. Test state invalidation and reasoning-augmented readers while measuring whether stale summaries remain influential.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#what-cant-jev-decide) for corrections and remaining verification limits.

## Related notes

- [Reading Right, Acting Wrong: Diagnosing Decision Failures of System One Models in Agent Loops](../reading-right-acting-wrong/notes.md)
- [Truncated Reasoning Under a Budget: Evaluating System-1 Models as Decision-Makers](../truncated-reasoning/notes.md)
- [S1CogBench: What System One Decision Models Can and Cannot Do on Cognitive Experiments](../s1cogbench/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; §4.1–4.3/Table 3.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
