# Apparent contradictions and comparison hazards

These are questions for controlled comparison, not a vote between incompatible headline scores.

| Apparent tension | Why the current results can coexist | Discriminating experiment |
|---|---|---|
| Jeva supports reuse; cacheable Certo loses rule sensitivity | Different representations, training and evaluation rules | Match task, encoder and supervision; vary only interaction depth and cache policy |
| Bundled questions can be efficient; an audit finds interference | Prompt layout, checkpoint and attention differ | Same questions alone/bundled, counterbalanced order and token count, inspect per-example flips |
| A benchmark reports large generation speedups; S1CogBench finds little one-token overhead | Long reasoning and matched one-token protocols have different workloads | Same backbone, prompt, precision, cache and legal-answer extraction; report validity and latency together |
| Composed decisions can improve accuracy while worsening calibration | Final argmax and probability quality optimize different properties | Joint accuracy/NLL/coherence/risk evaluation with dependency controls |
| Strong actors need not be strong teachers, or vice versa | Hindsight changes the available information | Factor teacher identity, prefix versus full trajectory, and progress versus outcome questions |
| Recurrence can improve a grader metric without improving exact match | Rewarded answer form changes the metric | Score exact match, semantic correctness, answer length and judge agreement separately |
| NestOne preserves decision-weighted accuracy on its four largest benchmarks but loses macro accuracy across seven | The first metric excludes three benchmarks; the macro metric includes them with equal task weight | Report the exact subset, both aggregates and all tasks, with stopping thresholds fixed before evaluation |

Relevant evidence and numerical context: [Jeva](../papers/jeva/notes.md), [cacheable rules](../papers/cacheable-rule-following/notes.md), [Small Heads](../papers/small-heads-strong-decisions/notes.md), [audit](../papers/confidence-perturbation-audit/notes.md), [S1CogBench](../papers/s1cogbench/notes.md), [coherence](../papers/probabilistic-coherence/notes.md), [actor/judge/teacher](../papers/actor-judge-teacher/notes.md), [SanSi](../papers/sansi/notes.md), [NestOne](../papers/nestone/notes.md).

The ABACUS abstract/HTML discrepancy is a **source conflict**, not a scientific contradiction. See the separate [audit record](../sources/conflicts.md).
