# Findings currently supported in this collection

“Supported” means reported in the inspected primary material and bounded by its protocol. It does not mean independently reproduced, universally established or fully audited. Follow the notes for exact values and source locations.

| Bounded finding | Supporting notes | Do not infer |
|---|---|---|
| Minimal readout and small-head baselines are necessary comparators | [Inner Jev](../papers/releasing-the-inner-jev/notes.md), [Small Heads](../papers/small-heads-strong-decisions/notes.md) | All heads or training recipes are interchangeable |
| Prompt rendering can cause a tested label-definition failure | [Labels Override Definitions](../papers/labels-override-definitions/notes.md) | Every instruction-following failure is a serialization bug |
| Direct and hierarchical workflows can disagree probabilistically | [Coherence](../papers/probabilistic-coherence/notes.md) | Decomposition always helps or always harms |
| Separate comprehension probes and actions can diverge | [Reading Right](../papers/reading-right-acting-wrong/notes.md) | A particular internal circuit has been identified |
| Structural symmetry and reuse can be designed explicitly | [Jeva](../papers/jeva/notes.md), [NDM](../papers/narrow-decision-models/notes.md) | Independent encodings retain every rule-sensitive interaction |
| Risk policies require evaluation beyond probability normalization | [Risk budgeting](../papers/calibration-risk-budgeting/notes.md), [TypedBench](../papers/typedbench/notes.md) | Concentrated probabilities constitute a correctness guarantee |
| Additional computation has several distinct forms | [SanSi](../papers/sansi/notes.md), [LEV](../papers/lev/notes.md), [NestOne](../papers/nestone/notes.md), [StartLux](../papers/startlux-decision/notes.md) | Recurrence, exit gating and textual reasoning have identical costs |

ABACUS is excluded from an unqualified quantitative synthesis until its [representation conflict](../sources/conflicts.md) is resolved. Its corroborated full-text study remains useful as a composition lead with explicit selection caveats. The interpretability blog remains exploratory evidence.
