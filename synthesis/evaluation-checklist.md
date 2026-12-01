# Comparison and extraction rules

This is a research measurement checklist, not a deployment approval process.

For each result, record the checkpoint and revision, model family, training stage, attention/readout/serialization, task and language, evaluation split and sample unit, calibration split, seeds and uncertainty. Treat missing details as missing.

For a fair decision comparison:

1. Include direct typed inference, same-backbone answer-logit readout and a matched legal one-token baseline where possible. Keep reasoning and long-response baselines as separate execution policies.
2. Counterbalance labels, option order, option count, distractors, missing answers, question placement and bundled-question order. Match length when testing reasoning effects.
3. Separate rule recognition from arbitrary mapping/task learning; use held-out generators and human rule sources.
4. Report accuracy/F1, NLL or proper scores, calibration and error ranking, realized loss, abstention/coverage, and task-specific consistency. Do not compare ECE across different binning protocols without qualification.
5. For graphs and agents, retain local accuracy, episode success, error correlation, memory availability, hindsight information, action-menu coverage and invalid actions.
6. Measure end-to-end p50/p95 latency, throughput, memory and cost on stated hardware. Charge tokenization, prefill, extra passes, trace generation, cache misses, compiler and program execution. Separate online from offline/amortized costs.
7. Freeze router/gate/program selection before untouched evaluation. Account for source groups, correlated items and multiple comparisons. Bootstrap examples does not replace repeated training or construction runs.

Before the blog, inspect original tables for every included headline number, resolve [source conflicts](../sources/conflicts.md), and preserve all consequential caveats next to the claim.
