# Research landscape — working map

Review cutoff: 2026-12-01. This is an analytical map of the current collection, not an exhaustive census or final blog.

| Research line | Start here | What a new study must separate |
|---|---|---|
| Interface, training and readout | [Inner Jev](../papers/releasing-the-inner-jev/notes.md), [Small Heads](../papers/small-heads-strong-decisions/notes.md) | Backbone competence, training, answer codes and prompt serialization |
| Structural decision architecture | [Jeva](../papers/jeva/notes.md), [NDM](../papers/narrow-decision-models/notes.md), [candidate-independent attention](../papers/permutation-robust-decision-modeling/notes.md) | Architectural invariance, semantic robustness and cache-dependent cost |
| Factorization and reuse | [Cacheable rules](../papers/cacheable-rule-following/notes.md), [serving resources](../resources/README.md) | What is cached, what still interacts, hit rate and rule transfer |
| Capabilities and agents | [System1-Arena](../papers/system1-arena/notes.md), [SO-Arena](../papers/so-arena/notes.md), [S1CogBench](../papers/s1cogbench/notes.md) | Local decisions, information acquisition, planning, memory and episode success |
| Reliability | [TypedBench](../papers/typedbench/notes.md), [label definitions](../papers/labels-override-definitions/notes.md), [audit](../papers/confidence-perturbation-audit/notes.md) | Accuracy, dispersion, empirical calibration, risk and explanation faithfulness |
| Composition | [Coherence](../papers/probabilistic-coherence/notes.md), [ABACUS](../papers/abacus/notes.md) | Semantic validity, dependency assumptions and procedure-selection bias |
| Adaptive computation | [SanSi](../papers/sansi/notes.md), [LEV](../papers/lev/notes.md), [NestOne](../papers/nestone/notes.md) | Recurrence, early exit, extra depth, gating and measured hardware cost |
| Text reasoning augmentation | [StartLux](../papers/startlux-decision/notes.md), [truncated reasoning](../papers/truncated-reasoning/notes.md) | Trace benefit versus reader strength and extra computation |
| Policy learning and constrained execution | [RLiD](../papers/rlid/notes.md), [actor/judge/teacher](../papers/actor-judge-teacher/notes.md), [System 1 agents](../papers/system-1-agents/notes.md) | Action menus, memory, hindsight information and RL credit |
| Mechanistic understanding | [Reading Right](../papers/reading-right-acting-wrong/notes.md), [interpretability blog](../papers/interpretability-blog/notes.md) | Behavioral probes, causal interventions and generalization of repairs |

The interface is a useful common experimental contract, but it does not identify a single architecture. Treat generalist classification, reliable probabilities and efficient closed-loop reasoning as separate hypotheses. The four [historical foundations](../INDEX.md#additional-notes) are entry points for the adaptation and calibration questions; a fuller historical search remains necessary.
