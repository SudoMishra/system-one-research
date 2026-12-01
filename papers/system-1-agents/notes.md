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
| Tool selection or correct decline | 97.0% versus best LLM 95.2% | pplx-decider-27b compiler-based agent; 1,894/1,952 requests, 95% CI [96.2,97.7]; not fully-correct-call accuracy | [Table 1; Extended Data Table 3](https://arxiv.org/html/2611.21053v1) |
| Stated argument filling | 97.0% of 6,056 values | Argument-level metric; separate denominator from requests | [Abstract](https://arxiv.org/abs/2611.21053v1) |
| Fully correct requests | 1,832/1,952 (93.9%), 95% CI [92.7,94.8] | pplx-decider-27b; tool choice/decline and required arguments together | [Extended Data Table 3](https://arxiv.org/html/2611.21053v1) |
| Invented-content calls | 0 versus 5.5–19.7% | Across 10,888 System 1 calls; paper’s conservative adjusted LLM range. A value anywhere in the request is counted grounded, even if bound incorrectly | [Results; Extended Data Table 7](https://arxiv.org/html/2611.21053v1) |

## Limitations

**Author-stated or extraction boundary:** Results measure request assessment/tool calling, not a general long-horizon clinical workflow. Results explicitly state the groundedness test undercounts hallucination; a written value bound to the wrong parameter remains an error. Compiler coverage and execution correctness need separate tests.

**Independent assessment:** A compiler can exclude the correct value or tool. No invented content does not imply correct tool choice, argument binding or scientific analysis.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Evaluate compiler recall separately from decision accuracy. Add unseen schemas, implicit argument values, missing-value queries and dependent multistep tool plans.

## Critical assessment and next verification step

The evidence supports the specific settings above. The retained claims were rechecked against the named primary sections; this is not an exhaustive paper audit. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **clarified**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#system-1-agents) for corrections and remaining verification limits.

## Related notes

- [RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs](../rlid/notes.md)
- [System1-Arena: Which Decisions Can Be Left to System 1?](../system1-arena/notes.md)
- [Narrow Decision Models: A System-1 Architecture for Calibrated, Typed Decisions](../narrow-decision-models/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; Results; Table 1; Extended Data Tables3,7.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
