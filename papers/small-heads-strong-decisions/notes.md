# Small Heads, Strong Decisions: A Controlled Study of Typed-Decision Models

## Bibliographic metadata

- **Authors:** Ritvik Rastogi
- **Date / reviewed version:** Submitted on 11 Nov 2026 (v1), last revised 19 Nov 2026 (this version, v4); v4.
- **Type / venue:** preprint; arXiv preprint; conference acceptance not verified.
- **Primary source:** [Source record](https://arxiv.org/abs/2611.15592); [reviewed version](https://arxiv.org/abs/2611.15592v4).
- **Identifier:** arXiv:2611.15592; [DOI](https://doi.org/10.48550/arXiv.2611.15592).
- **BibTeX key:** `small_heads_strong_decisions`.
- **Scope:** architecture; essential resource #4.

## Problem

Are apparent model improvements caused by the decision head or confounded by backbone and training?

## Research contribution

Five readouts compared under a controlled protocol.

## Novelty relative to prior work

**Working assessment:** The key methodological advance is a matched comparison, not a claim that complex heads never help. Priority is not independently established by this note.

## Methodology

Same training sources and backbone; per-head learning-rate sweep; source-macro accuracy and paired bootstrap.

## Main findings and evaluation context

Author-reported results; no independent replication. Counts describing scope are not performance metrics.

| Metric / observation | Exact reported value | Evaluation context | Primary-source locator |
|---|---|---|---|
| Qwen3-0.6B ID accuracy | Cosine 82.0%; joint schema 81.9% | Unweighted mean over 15 in-domain sources; Table 3 intervals exclude seed variation | [Table 3](https://arxiv.org/html/2611.15592v4) |
| Head size / inference | 0.53M / 6.4 ms per row versus 27.3M / 13.6 ms | Cosine versus joint schema; saturated length-sorted batching, one H100, up to 32k batch tokens; not isolated request latency | [Table 4](https://arxiv.org/html/2611.15592v4) |
| Held-out accuracy | 78.0% versus 76.1% | Cosine versus joint schema, five held-out sources | [Table 3](https://arxiv.org/html/2611.15592v4) |

## Limitations

**Author-stated or extraction boundary:** The abstract states one seed for the controlled head comparison; Table 3 intervals capture test-set noise only.

**Independent assessment:** Averaged task accuracy cannot settle robustness, null detection or candidate scaling. Cost figures depend on batching and prompt regime.

## Remaining gaps and research opportunities

**Analyst hypothesis, not an established novelty claim:** Repeat matched head tests across seeds and adversarial rules. Evaluate candidate-count extrapolation and calibration transfer without changing the training mix.

## Critical assessment and next verification step

The evidence supports the specific settings above. Selected listed sections/tables checked; not exhaustive. Before using this note in a publication, check the full experimental protocol, model revisions, splits, uncertainty estimates and nearest prior work. Open questions here are prompts for a novelty audit, not proof that nobody has studied them.

## Verification audit

Rechecked 2026-12-01: **confirmed**. See the [per-note audit report](../../sources/note-audit-2026-12-01.md#small-heads-strong-decisions) for corrections and remaining verification limits.

## Related notes

- [Releasing the Inner Jev: A Simple Recipe for Open Decision Models](../releasing-the-inner-jev/notes.md)
- [Jeva: System One Models from First Principles](../jeva/notes.md)
- [Can the Confidence and Decisions of System 1 Models Be Trusted? An Explainability and Perturbation Audit of Jev-Style Decision Models](../confidence-perturbation-audit/notes.md)

## Source verification status

- **Checked:** 2026-12-01.
- **Status:** `primary-sections-checked`.
- **Material inspected:** Abstract; Tables 3–5 and captions.
- **Independent reproduction:** not attempted.
- **Completeness:** selected evidence extraction; full paper/code/data audit remains open.
- **Record:** [verification ledger](../../sources/verification-status.md), [machine-readable registry](../../sources/registry.json).
