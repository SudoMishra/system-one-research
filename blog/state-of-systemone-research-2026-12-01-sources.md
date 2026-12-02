# Sources for the SystemOne research report

Report: [The state of SystemOne model research](state-of-systemone-research-2026-12-01.md). Checked 1 December 2026.

NestOne coverage expanded and its Section 3.1, Table 1, Section 4, and Table 4 rechecked on 2 December 2026.

## Scope and evidence handling

The report synthesizes the existing 35-note collection, its [claim-level audit](../sources/note-audit-2026-12-01.md), and the working synthesis. Targeted web retrieval during drafting rechecked primary material for the cited studies, including the original passages and tables behind quantitative comparisons. This was not a systematic search, an audit of every paper table, or a census of the latest revisions. Versioned links identify the material used; live websites and documentation can change.

No training runs, benchmark evaluations, code reproductions, theorem proofs, or contamination audits were performed. Reported results belong to their authors. The original registry and note statuses are unchanged. Illustrative API probabilities in the opening explanation are explicitly invented examples.

Two primary studies outside the original note registry were consulted for this report: the automated decision-gate benchmark and the digital-nudging study. They are recorded below rather than silently added to the 35-note count or BibTeX collection.

## Quantitative claim checks

The report carries the main interpretive conditions beside each number. This table provides additional locators and boundaries for maintenance. Percentage-point changes are abbreviated pp.

| Study and pinned source | Passage or table | Claim used and boundary |
|---|---|---|
| [Inner Jev v2](https://arxiv.org/html/2610.17205v2) | Sections 3–5, scoring definition | Capability 79.6 zero-shot, 89.0 fine-tuned, Jev 80.1 for the cited Gemma comparison. Composite score on 2,352 validation questions, not accuracy. |
| [Small Heads v4](https://arxiv.org/html/2611.15592v4) | Tables 3–4 and captions | Qwen3-0.6B cosine versus joint schema: 82.0% versus 81.9% accuracy, 0.53M versus 27.3M head parameters, 6.4 versus 13.6 ms/row. Unweighted mean across 15 in-domain sources; one controlled training seed. One H100, saturated length-sorted batches up to 32k tokens; a row averages 2.5 questions. |
| [Jeva v2](https://arxiv.org/html/2610.18773v2) | Table 2; Section 4.4 and Figure 9; Appendix C.5 | No tested Jeva-4B permutation flips to numerical precision. MLDR novel-set experiment: 50 matched queries, 100% individual-option reuse, p50 2,102.0 to 75.1 ms. Priming excluded; decisions unchanged, maximum absolute probability difference 0.00736. |
| [NDM v1](https://arxiv.org/html/2610.25553v1) | Section 10.6 | 91.2% versus 90.2% agreement on 9,092 legal documents; difference +1.0 pp with case-bootstrap 95% interval [+0.2, +1.9]. Labels come from a production LLM reference; one run. |
| [What Can't Jev Decide v1](https://arxiv.org/html/2610.24929v1) | Section 3 and controlled benchmark results | Error-free tested record selection up to 20k tokens and 64 options; 53–80% at 16 state updates across conditions. Scope is the controlled diagnostic, not arbitrary long-context reasoning. |
| [SO-Arena v1](https://arxiv.org/html/2611.15777v1) | Abstract; reliability analysis | Best overall SystemOne performer ranks seventh on the paper's reliability measure. Ordinal, benchmark-specific comparison across 21 models. |
| [Labels Override Definitions v1](https://arxiv.org/html/2610.02586v1) | Section 5, especially rendering intervention | von accuracy 0.8511 to 0.2281 after contradictory label text is introduced through rendering with fixed weights. The tested intervention supports a serialization explanation for this effect. |
| [Confidence audit v1](https://arxiv.org/html/2611.12521v1) | Section 5.1 | Tev1-0.8B binary flips: 11.7% on N=900, 22.4% on the N=450 subset. Separate cohorts, not uncertainty bounds. Tev1-4B has much lower measured interference. |
| [Risk budgeting v1](https://arxiv.org/html/2610.19811v1) | Section 4.1 and Table 3 | LTT target-risk exceedances 12/153 evaluable settings (7.8%); 129 settings do not deploy. Full grid: 47 model–dataset pairs by six risk budgets; certification delta 0.10. This is not per-example error or a comparison at equal coverage. |
| [Probabilistic coherence v1](https://arxiv.org/html/2609.33971v1) | Tables 4–5; Sections 5.1–5.2 | CLINC150 reconstruction change: Jev −22.9 pp [−24.9, −20.9], Laya +21.3 pp [18.0, 24.5], paired 95% bootstrap intervals. MASSIVE Laya: +9.2 pp accuracy, 15-bin top-label ECE 0.046 to 0.124. Intervals are descriptive and unadjusted. |
| [System1-Arena v1](https://arxiv.org/html/2610.21244v1) | Table 2; agentic results discussion | Jev 1.13 and Vega-27B: both 67.8% step accuracy, episode success 17.4% and 26.5%. Step metric: seven tasks, 3,481 recorded steps; closed-loop metric: 127 environments. The corpus-wide 138-environment count is different. |
| [Reading Right v1](https://arxiv.org/html/2610.18579v1) | Table 2; Section 10 | JEV: 73.1% of decision errors with all measured factual probes correct, across 19,663 paired test states. Separate probe calls and frozen states; no claim of identifying an internal circuit. Preliminary findings, with probe and label limitations. |
| [Actor Judge Teacher v1](https://arxiv.org/html/2611.17167v1) | Section 3.3, Table 3 and setup | Qwen2.5-1.5B ALFWorld: Hindsight + Progress 82.9% versus published GRPO 72.8%. Table reports ±2.9 and ±3.6 over three evaluation seeds, not independent training seeds. GRPO result is imported from GiGPO. Teacher sees completed trajectories during training. |
| [System 1 agents v1](https://arxiv.org/html/2611.21053v1) | Extended Data Table 3; Results limitations | pplx-decider-27b fully correct: 1,832/1,952, 93.9%, 95% interval [92.7, 94.8]. Distinct from tool choice/correct decline and argument-level accuracy. Correct menu coverage and argument binding remain separate requirements. |
| [RLiD v1](https://arxiv.org/html/2611.02455v1) | Appendix timing analysis, Table 25; Table 6 for distinction | Complete route: 99.3% unseen success / 12.70 H100 GPU-h versus same final Qwen2.5-1.5B token-RL comparator 86.6% / 17.34 GPU-h. One exclusive timed run. Best 100% memory configuration is separate. |
| [SanSi v2](https://arxiv.org/html/2610.07730v2) | Section 5.1, Tables 2 and 8; Appendix I Table 43 | Eight-loop accuracy 72.0% on 10,027 decisions from 59 sources; reported +13.5 pp versus same-shape SmolLM2 baseline, paired interval [12.5, 14.5]. Recurrence relies on looped pretraining and extra computation. Separate generator case study improves graded correctness without improving exact match. |
| [LEV v1](https://arxiv.org/html/2610.20951v1) | Main depth results; Section 7.4 and Appendix F | Same 2.6B checkpoint: JevBench 63.2% at depth 1 to 76.2% at depth 4. Matched-latency benefits are not equivalent to superiority over the best dense model at equal FLOPs. |
| [NestOne v1](https://arxiv.org/html/2611.16321v1) | Section 3.1, Table 1(a); Section 4; Table 4 and caption; Section 5.2 | Intern-Decision-4B M26 removes layers 24–29 without retraining, retains 30–31: 90.1% accuracy, Δ +0.0 pp [−0.9, +0.9]. Separately, state gate at delta 0.25, seed 42: 21.6 versus 24 mean executed layers, −1.56 pp macro across seven benchmarks, +0.08 pp decision-weighted on four largest benchmarks only (96% of decisions). Layers include coda/readout costs. Neither result isolates instruction tuning as the cause of redundancy. |
| [StartLux v2](https://arxiv.org/html/2610.17309v2) | Section 4.3 | AutoThink versus size-matched Instant: +18.4, +12.4, +11.5 pp DecisionPivot pair accuracy at 4B, 9B, 27B. Separately trained checkpoints; both items must be correct. Public Decision Index development scores are omitted. |
| [Truncated Reasoning v2](https://arxiv.org/html/2610.25768v2) | Section 4.2, Table 5 | Offline out-of-fold replay: auto saves 71.3%, accuracy change −0.58 pp versus full run; static tuned cap saves 63.3%, change −0.13 pp. Estimated cost, not live service latency; question-only controls matter. |
| [S1CogBench v2](https://arxiv.org/html/2611.00911v2) | Section 4.5, Appendix C | Median generation/forward latency ratios 1.0024–1.0202. 200 paired inputs per mode across six modes; matched Llama/Qwen checkpoints, prompts, BF16, hardware, batch and cache settings. One-token answer validity is outside this timing control. |

## Sources used for methods and qualitative context

- [Typed-contract survey](https://pozapas.github.io/system-one-models-survey/), author page dated 29 October 2026: contract and historical framing. Its implementation counts are not used as a verified current census.
- [Hitchhiker's Guide v2](https://arxiv.org/html/2610.33775v2): broad taxonomy and hybrid execution strategies; not primary experimental evidence for every model it discusses.
- [Candidate-independent attention v1](https://arxiv.org/html/2610.01601v1), architecture and matched comparisons: isolation and position handling; technical report.
- [Cacheable rule-following v1](https://arxiv.org/abs/2609.37832v1), abstract/introduction: loss of rule sensitivity and unestablished human-rule transfer for the tested conversion. Quantitative headlines omitted because body/protocol audit remains incomplete.
- [Jev bias study v1](https://arxiv.org/html/2610.19619v1), conjunction robustness and limitations: formulation/order sensitivity; no universal fairness claim.
- [Guo et al.](https://proceedings.mlr.press/v70/guo17a.html), ICML 2017: empirical calibration and temperature scaling; historical foundation.
- [Learn then Test v5](https://arxiv.org/html/2110.01052v5), Sections 1.1–2.1: sampling assumptions and simultaneous risk-control statement; no new theorem-proof audit.
- [Decision Models capability evaluation v1](https://arxiv.org/html/2611.32368v1), configuration/timing and limitations: service-path comparison and local StartLux deployment. Headline accuracy and latency figures omitted.
- [vLLM structured decisions documentation](https://docs.vllm.ai/en/latest/models/structured_decisions_models/), Decision 3.0 and Mammoth/Elephant sections: model-specific execution and cache restrictions. Live page inspected on the report date, not a pinned software release.
- [Pan et al.](https://aclanthology.org/2023.findings-acl.527/) and [Symbol tuning](https://aclanthology.org/2023.emnlp-main.61/), ACL/EMNLP 2023: task recognition, task learning, and arbitrary-label controls. They motivate experiments, not an established specialization tradeoff.
- [Labib's interpretability post](https://basillabib.com/post/understanding-system-one-models-using-interpretability-tools/), dated 4 October 2026: exploratory probes, patching, and limitations; explicitly a blog, with no claim that student internals reveal proprietary Jev internals.

## Supplementary primary studies

- **Amir Rafe and Subasish Das, [Benchmarking System One decision models against trained classifiers and language models for automated decision gates](https://arxiv.org/html/2610.00346v2)**, arXiv:2610.00346v2, revised 6 October 2026. Abstract and comparison framing checked. Used only for the bounded finding that trained DeBERTa has the highest observed accuracy on all but one labeled benchmark. No numeric leaderboard cells adopted; complete protocol/table audit remains open.
- **Sascha Kaltenpoth, Haya Halimeh, Kevin Bösch and Oliver Müller, [Nudging Decision Models](https://arxiv.org/html/2611.09264v1)**, arXiv:2611.09264v1, submitted 6 November 2026. Method, results, and discussion checked for the qualitative susceptibility claim in a three-model shopping experiment. No generalization to all decision models, user interfaces, or a cognitive mechanism is claimed. Headline selection-rate percentages omitted.

## Conflicting representations

The conflicts were observed again during report preparation. Their cause is unresolved.

- **ABACUS v2:** the [abstract page](https://arxiv.org/abs/2610.25963v2) and [HTML](https://arxiv.org/html/2610.25963v2) return different experimental descriptions. The report explains the method qualitatively and omits quantitative performance/speedup claims. The full text also records development/task and historical program-selection caveats.
- **TypedBench v2:** the [abstract page](https://arxiv.org/abs/2610.11392v2) identifies the decoder as least accurate on policy questions, while the [HTML abstract/body](https://arxiv.org/html/2610.11392v2) identifies the encoder. The report uses the benchmark's evaluation design and excludes that comparison.

See the existing [conflict ledger](../sources/conflicts.md) for the earlier retrieval record. Neither source is treated as reconciled, and neither is required for the report's quantitative conclusions.
