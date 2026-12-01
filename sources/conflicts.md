# Primary-source conflicts and corrections

Checked 2026-12-01. A conflict is an evidence issue to retain, not permission to choose a preferred number without provenance.

## ABACUS: arXiv representations disagree

| Representation | What was returned | Treatment |
|---|---|---|
| [Versioned abstract](https://arxiv.org/abs/2610.25963v2) | Three selected BBH tasks, 600 held-out questions, 99.67% macro accuracy and 8.43× online speedup | Quarantined; do not present as corroborated by the reviewed full text |
| [Versioned HTML](https://arxiv.org/html/2610.25963v2), abstract, §4–5, Appendix J | Nine narrative tasks; Kev 58.60% to 84.65% macro accuracy; selection-bias caveats | Selected full-text evidence, retained with conflict warning |
| [Versioned PDF](https://arxiv.org/pdf/2610.25963v2), extracted pp. 1, 4–5 | Matches the HTML narrative study; 1,358 evaluation questions | Text corroboration; screenshot retrieval failed with cache miss |

All three URLs carry the same arXiv identifier/version. The retrieval does not establish why the abstract differs, whether a cache is stale, or which replacement history produced it. The [note](../papers/abacus/notes.md) uses the corroborated HTML/PDF study with a `primary-source-conflict` status. A clean publisher/author source or a fresh version-consistent download is still required before the later blog relies on this paper.

The prior conversation's BBH numbers are therefore not adopted as settled findings. They remain here solely to make the correction auditable.

## TypedBench: abstract wording versus body

The retrieved [abstract page](https://arxiv.org/abs/2610.11392v2) says “The decoder is least accurate on policy questions.” The [HTML abstract and §4](https://arxiv.org/html/2610.11392v2) instead identify the encoder as the weakest on these policy questions and discuss decoder policy/latency weaknesses separately. The note uses the inspected body/table evidence and does not repeat the ambiguous sentence as a general decoder conclusion.

## Metric interpretations corrected during review

- Inner Jev's 89.0 is an OpenDecisions **Capability** score, not 89.0% accuracy.
- NDM's 91% is agreement with a production LLM classifier, not a verified gold-label accuracy.
- Risk-budgeting's 7.8% is 12/153 evaluable LTT settings; its denominator excludes non-deployment settings and is not the per-example false-omission rate.
- NestOne's early-exit macro loss and decision-weighted loss differ materially; both are retained.
- SanSi's verifier improves graded correctness while exact match does not improve in the inspected case study.
- RLiD's timed 99.3% route and strongest 100% memory configuration are different settings.

See each linked note through the [index](../INDEX.md) for exact values, context and sources.
