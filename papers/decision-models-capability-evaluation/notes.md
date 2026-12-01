# Decision Models: An Introduction and Capability Evaluation

## Bibliographic metadata

- **Authors:** Rongtao Zhang, Mingjing Qi
- **Date / reviewed version:** Submitted on 24 Nov 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2611.32368); [reviewed version](https://arxiv.org/abs/2611.32368v1).
- **Identifier:** arXiv:2611.32368; [DOI](https://doi.org/10.48550/arXiv.2611.32368).
- **BibTeX key:** `decision_models_capability_evaluation`.
- **Scope:** benchmark; additional resource.

## Problem

How do typed services perform on operational decisions in English and Chinese?

## Research contribution

Accuracy, validity and request-latency evaluation across task suites.

## Novelty relative to prior work

**Working assessment:** The practical contribution is a bilingual operational test set; architectural novelty is not claimed in this note. Priority is not independently established by this note.

## Methodology

Eleven configurations, 1,000 cases and nine suites.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| StartLux Instant | 95.3% accuracy; 1,000/1,000 valid outputs; 0.084 s median request latency | Overall evaluated configuration; hosted request latency, not a hardware-normalized model-only comparison | [Abstract](https://arxiv.org/abs/2611.32368v1) |
| Tool selection | 100/100 correct | StartLux Instant tool-selection subset | [Abstract](https://arxiv.org/abs/2611.32368v1) |
| Best overall accuracy | 97.1% | Configuration identity not established by the abstract; do not attribute to Instant | [Abstract](https://arxiv.org/abs/2611.32368v1) |

## Limitations

**Author-stated or extraction boundary:** Full limitations, case construction and precise checkpoint/service configuration remain to audit.

**Independent assessment:** Small operational suites may overrepresent straightforward cases. Request validity, output correctness and latency measure different properties.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Verify the exact winning configuration and independent label validation. Add matched difficulty tiers and bilingual minimal pairs before generalizing across languages.

## Critical assessment and next verification step

The evidence supports the specific settings above. Only abstract/page-level claims checked; detailed tables pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Related notes

- [StartLux-Decision: AutoThink Decision Models with Reinforcement Learning for Calibrated Deliberative Decisions](../startlux-decision/notes.md)
- [SO-Arena: Benchmarking the Capability Spectrum and Reliability of System One Models](../so-arena/notes.md)
- [System 1 agents: a method for local, reliable and fast agentic AI](../system-1-agents/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-abstract-checked`.
- **Material inspected:** Primary abstract and metadata.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
