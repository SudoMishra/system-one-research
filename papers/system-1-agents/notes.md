# System 1 agents: a method for local, reliable and fast agentic AI

## Bibliographic metadata

- **Authors:** Eleftherios Tzanis, Michail E. Klontzas
- **Date / reviewed version:** Submitted on 16 Nov 2026; v1.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2611.21053); [reviewed version](https://arxiv.org/abs/2611.21053v1).
- **Identifier:** arXiv:2611.21053; [DOI](https://doi.org/10.48550/arXiv.2611.21053).
- **BibTeX key:** `system_1_agents`.
- **Scope:** agents; additional resource.

## Problem

Can local tool calling avoid unconstrained text generation and invented arguments?

## Research contribution

Deterministic schema/request compiler into multiple-choice decisions, followed by typed execution.

## Novelty relative to prior work

**Working assessment:** Constraining the available argument values makes compiler design part of the reliability mechanism. Priority is not independently established by this note.

## Methodology

1,952 requests over 157 biomedical tools; 18 local LLM-agent settings.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Tool selection or correct decline | 97.0% versus best LLM 95.2% | Request-level evaluation over 1,952 requests | [Abstract](https://arxiv.org/abs/2611.21053v1) |
| Stated argument filling | 97.0% of 6,056 values | Argument-level metric; separate denominator from requests | [Abstract](https://arxiv.org/abs/2611.21053v1) |
| Invented-content calls | 0 versus 5.5–19.7% | System 1 versus local LLM calls in evaluated catalogue | [Abstract](https://arxiv.org/abs/2611.21053v1) |

## Limitations

**Author-stated or extraction boundary:** Full multi-step execution and compiler-coverage limitations have not been audited.

**Independent assessment:** A compiler can exclude the correct value or tool. No invented content does not imply correct tool choice, argument binding or scientific analysis.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Evaluate compiler recall separately from decision accuracy. Add unseen schemas, implicit argument values, missing-value queries and dependent multistep tool plans.

## Critical assessment and next verification step

The evidence supports the specific settings above. Only abstract/page-level claims checked; detailed tables pending. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Related notes

- [RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs](../rlid/notes.md)
- [System1-Arena: Which Decisions Can Be Left to System 1?](../system1-arena/notes.md)
- [Narrow Decision Models: A System-1 Architecture for Calibrated, Typed Decisions](../narrow-decision-models/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-abstract-checked`.
- **Material inspected:** Primary abstract and metadata.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
