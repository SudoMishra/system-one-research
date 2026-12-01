# Architecture taxonomy — analytical working categories

These categories can overlap. They describe computations to compare, not mutually exclusive model brands.

| Axis | Variants to distinguish | Representative notes |
|---|---|---|
| Decision readout | Existing vocabulary logits; trained fixed slots; pointer/similarity scoring; coverage/null head | [Inner Jev](../papers/releasing-the-inner-jev/notes.md), [Small Heads](../papers/small-heads-strong-decisions/notes.md), [Jeva](../papers/jeva/notes.md) |
| Interaction | Fully joint state/question/options; shared-prefix isolated branches; independent encodings plus interaction stack | [NDM](../papers/narrow-decision-models/notes.md), [candidate-independent attention](../papers/permutation-robust-decision-modeling/notes.md), [Jeva](../papers/jeva/notes.md) |
| Computation budget | Fixed depth; prefix exits; repeated shared layers; explicit text reasoning | [NestOne](../papers/nestone/notes.md), [SanSi](../papers/sansi/notes.md), [LEV](../papers/lev/notes.md), [StartLux](../papers/startlux-decision/notes.md) |
| Training | Label supervision; probability distillation; proper scoring; action-level RL; reasoning supervision | [Inner Jev](../papers/releasing-the-inner-jev/notes.md), [RLiD](../papers/rlid/notes.md), [StartLux](../papers/startlux-decision/notes.md) |
| Composition | One direct judgment; fixed program; adaptive graph; tool-schema compiler | [Coherence](../papers/probabilistic-coherence/notes.md), [ABACUS](../papers/abacus/notes.md), [System 1 agents](../papers/system-1-agents/notes.md) |
| Uncertainty policy | Argmax; cost-minimizing action; abstain/fallback; risk-controlled useful action; adaptive extra compute | [TypedBench](../papers/typedbench/notes.md), [risk budgeting](../papers/calibration-risk-budgeting/notes.md) |

For a new implementation, draw its actual dependency graph: which tokens or vectors depend on state, question and options at each layer? A cached tensor remains valid only while its inputs and model/runtime configuration remain compatible. This is an engineering dependency claim, not evidence that the resulting decision remains semantically correct after a state update.

Record attention symmetry, position handling and tie behavior separately. Permutation equivariance of aligned probabilities is different from invariant selected text when scores tie. “Non-generative output” also does not imply only one pass if the system loops, reasons or makes multiple subqueries.
