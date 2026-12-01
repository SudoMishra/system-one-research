# Verification audit of all 35 notes — 1 December 2026

Compared every existing note with retrieved primary material: title/authors/version metadata, stated contribution and method, retained numbers, denominators, comparison baselines, and limitations. The audit covered the claims currently in these notes, not every table or claim in every paper. All 18 essential entries remain present.

The audit uses the registry-pinned paper versions. A census of newer revisions was not performed.

## Corrections that materially affect interpretation

- **NestOne:** +0.08 pp is the decision-weighted change on the four largest benchmarks only, not all seven. The seven-benchmark macro change is −1.56 pp.
- **Capability evaluation:** StartLux’s 0.084 s is a local-service request wait, incorrectly described as hosted latency. The 97.1% winner is GPT medium (`gpt-6-sol`), not StartLux Instant.
- **Interpretability blog:** the visible post date is 4 October 2026; the earlier note incorrectly said the day was not established.
- **Source attribution/status:** Reading Right’s preliminary qualifier is in arXiv Comments, not its abstract. SanSi’s verifier locator is §8/Appendix I, not §5. TypedBench now carries `primary-source-conflict` in the registry/index as well as in its prose. StartLux is explicitly typed as a technical report per the arXiv record.

## Important context added

Cohort sizes, corpus-versus-evaluated-subset counts, cache reuse and priming, local/quantized serving conditions, imported baseline provenance, inference seeds versus training seeds, subset-weighted outcomes, and static-budget controls are now explicit where checked. This prevents correct numbers from supporting broader conclusions than the papers establish.

## Remaining limits

- ABACUS and TypedBench still return conflicting primary representations. The conflict record is retained; no root cause or version reconciliation is claimed.
- The two survey websites were checked as primary evidence for their own descriptions. Their manuscripts, census artifacts, evidence ledgers and acceptance claim were not independently audited.
- The cacheable-rules note’s retained numeric claims were rechecked in the primary abstract; a complete body-table/protocol audit remains open.
- Symbol Tuning’s algorithmic headline retains the paper’s percent wording. Exact percentage-point changes were added from Table 1; the algorithmic headline’s relative-percent versus point ambiguity is not silently resolved.
- Historical PDFs were inspected through text extraction. Screenshot calls returned citation-only responses without viewable page images; no visual table-layout validation is claimed. PDF numeric additions use rows with explicit extracted column headers.
- No experiment was replicated, no paper code was executed, and no dataset/contamination claim or theorem proof was independently validated. These notes do not certify novelty or peer review.

Outcome labels distinguish factual/scope corrections (`corrected`), context/locator changes (`clarified`), deeper evidence extraction (`expanded`), retained claims matching inspected material (`confirmed`), and unresolved source disagreements (`confirmed-conflict`). They are not paper-quality ratings.

## Per-note review

<a id="hitchhikers-guide"></a>

### The Hitchhiker's Guide to System 1 Models: Fast Decision-Making Beyond LLMS

**Outcome:** `confirmed` · [Note](../papers/hitchhikers-guide/notes.md) · [Primary material](https://arxiv.org/abs/2610.33775v2)

**Inspected:** Abstract; HTML contents/taxonomy; Disclaimer.

The abstract reports 18 domains, 190 references and over 70 reproductions. These are scope claims, not a census recomputed here. Metadata spells the title’s final acronym LLMS; HTML uses LLMs.

<a id="system-one-survey"></a>

### System One Decision Models: A Survey of the Typed Decision Contract, Its Ecosystem and Its Evidence

**Outcome:** `confirmed` · [Note](../papers/system-one-survey/notes.md) · [Primary material](https://pozapas.github.io/system-one-models-survey/)

**Inspected:** Landing-page metadata; Abstract; At a glance; citation/cutoff.

Authors, date, census and ledger counts match the website. The manuscript, supplement and independent second-rating artifacts remain unaudited; page-level status is retained.

<a id="releasing-the-inner-jev"></a>

### Releasing the Inner Jev: A Simple Recipe for Open Decision Models

**Outcome:** `clarified` · [Note](../papers/releasing-the-inner-jev/notes.md) · [Primary material](https://arxiv.org/html/2610.17205v2)

**Inspected:** Abstract; §§3–4; Table 2; §6.

Headline scores and data count match. Added model averaging and the serving-time yes/no probability snap so temperature scaling is not presented as the entire probability pipeline.

<a id="small-heads-strong-decisions"></a>

### Small Heads, Strong Decisions: A Controlled Study of Typed-Decision Models

**Outcome:** `confirmed` · [Note](../papers/small-heads-strong-decisions/notes.md) · [Primary material](https://arxiv.org/html/2611.15592v4)

**Inspected:** Abstract; Tables 3–5 and captions.

All retained head-size, ID/OOD accuracy and batched timing values match; one-seed and throughput caveats already correct.

<a id="jeva"></a>

### Jeva: System One Models from First Principles

**Outcome:** `clarified` · [Note](../papers/jeva/notes.md) · [Primary material](https://arxiv.org/html/2610.18773v2)

**Inspected:** §1; Table 2; §§4.3–4.4.

Numbers match. Added exact cache-reuse timing. Unchanged decisions do not mean identical probabilities: the maximum reported absolute probability difference is 0.00736.

<a id="cacheable-rule-following"></a>

### Can a Cacheable Decision Model Follow Rules?

**Outcome:** `clarified` · [Note](../papers/cacheable-rule-following/notes.md) · [Primary material](https://arxiv.org/html/2609.37832v1)

**Inspected:** HTML abstract and introduction.

Metrics match. Added the short-tier paired interval and explicitly labeled the hard-tier comparison non-significant.

<a id="narrow-decision-models"></a>

### Narrow Decision Models: A System-1 Architecture for Calibrated, Typed Decisions

**Outcome:** `expanded` · [Note](../papers/narrow-decision-models/notes.md) · [Primary material](https://arxiv.org/html/2610.25553v1)

**Inspected:** Abstract; §4.1; §10.6; §12.

The original 91% was correctly described as agreement. Added the body’s 91.2% on 9,092 documents, its comparator and uncertainty; the abstract rounds this result.

<a id="typedbench"></a>

### TypedBench: A Benchmark for Calibration, Framing Sensitivity, and Cost in System One Decision Models

**Outcome:** `confirmed-conflict` · [Note](../papers/typedbench/notes.md) · [Primary material](https://arxiv.org/html/2610.11392v2)

**Inspected:** HTML and abstract-page abstracts; §3.4; Table 3.

Retained table numbers and ECE protocol match. Abstract-page versus HTML wording conflict persists and stays flagged.

<a id="labels-override-definitions"></a>

### Labels Override Definitions in Jev-Style Typed Decision Models

**Outcome:** `clarified` · [Note](../papers/labels-override-definitions/notes.md) · [Primary material](https://arxiv.org/html/2610.02586v1)

**Inspected:** Abstract; Figure 1; §7.

Numbers match. Replaced ambiguous “bidirectional prompt-rendering” with reciprocal label-rendering edits; this intervention does not change attention direction.

<a id="confidence-perturbation-audit"></a>

### Can the Confidence and Decisions of System 1 Models Be Trusted? An Explainability and Perturbation Audit of Jev-Style Decision Models

**Outcome:** `clarified` · [Note](../papers/confidence-perturbation-audit/notes.md) · [Primary material](https://arxiv.org/html/2611.12521v1)

**Inspected:** Abstract; §5.1; §6.1.

Metrics match. Separated 11.7% at N=900 from 22.4% on the N=450 subset. Added quantized single-GPU and balanced-cohort limits.

<a id="system1-arena"></a>

### System1-Arena: Which Decisions Can Be Left to System 1?

**Outcome:** `clarified` · [Note](../papers/system1-arena/notes.md) · [Primary material](https://arxiv.org/html/2610.21244v1)

**Inspected:** Abstract; §§3.3–4; Table 2.

Numbers match. Distinguish total 92,125-question corpus from 85,305-question static model comparison and retain 127 versus 138 environment distinction.

<a id="s1cogbench"></a>

### S1CogBench: What System One Decision Models Can and Cannot Do on Cognitive Experiments

**Outcome:** `clarified` · [Note](../papers/s1cogbench/notes.md) · [Primary material](https://arxiv.org/html/2611.00911v2)

**Inspected:** Table 1; §§4.3,4.5; Appendix C.

Scores match. Made explicit that timing uses 200 paired inputs in each of six modes. WCST is autonomous accuracy, distinct from RLWM evaluated under human-block histories.

<a id="probabilistic-coherence"></a>

### Do System One Decisions Add Up? A Study of Probabilistic Coherence

**Outcome:** `confirmed` · [Note](../papers/probabilistic-coherence/notes.md) · [Primary material](https://arxiv.org/html/2609.33971v1)

**Inspected:** Abstract; §5.2; Table 5.

All retained deltas, intervals and TV/ECE values match. Keep the two-system and workflow interpretation boundaries.

<a id="abacus"></a>

### ABACUS: Program-Guided Multistep Reasoning over Frozen Judgment Models

**Outcome:** `confirmed-conflict` · [Note](../papers/abacus/notes.md) · [Primary material](https://arxiv.org/html/2610.25963v2)

**Inspected:** HTML abstract; §5.1; Appendix A.2/J; versioned abstract page.

Full-text metrics and intervals match. Same-version abstract-page/full-text conflict remains; do not mix BBH claims with nine-task narrative study.

<a id="reading-right-acting-wrong"></a>

### Reading Right, Acting Wrong: Diagnosing Decision Failures of System One Models in Agent Loops

**Outcome:** `clarified` · [Note](../papers/reading-right-acting-wrong/notes.md) · [Primary material](https://arxiv.org/html/2610.18579v1)

**Inspected:** Abstract and arXiv comments; Table 2; §10.

Paired outcomes match. Located the preliminary qualifier in arXiv Comments, not the abstract. Added §10 boundaries: frozen traces, incomplete probes, known label issues and no closed-loop evaluation.

<a id="sansi"></a>

### SanSi: A Looped Typed Decision Model for System 1.5 Thinking

**Outcome:** `clarified` · [Note](../papers/sansi/notes.md) · [Primary material](https://arxiv.org/html/2610.07730v2)

**Inspected:** §§1,5.1,8; Tables 43–45; Appendix I.4.

Numbers match. Corrected the verifier locator to §8/Appendix I and added EM units and training-seed standard deviations. Graded correctness and exact match remain distinct.

<a id="nestone"></a>

### From Large Language Models to Efficient System One Models via Adaptive Computation

**Outcome:** `corrected` · [Note](../papers/nestone/notes.md) · [Primary material](https://arxiv.org/html/2611.16321v1)

**Inspected:** §5; Tables 3–4 and captions.

Corrected +0.08 pp to the decision-weighted accuracy change on the four largest benchmarks only (ΔL4). It is not weighted accuracy across all seven. The seven-benchmark macro change remains −1.56 pp.

<a id="rlid"></a>

### RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs

**Outcome:** `clarified` · [Note](../papers/rlid/notes.md) · [Primary material](https://arxiv.org/html/2611.02455v1)

**Inspected:** §6.2; Tables 6,24–25.

Numbers match. Identified 99.3% as unseen-game success and the strongest 100% row as a generative student with memory, distinct from its decision-plane teacher and the timed route.

<a id="actor-judge-teacher"></a>

### Actor, Judge, or Teacher? Understanding Decision Models in Long-Horizon Agents

**Outcome:** `clarified` · [Note](../papers/actor-judge-teacher/notes.md) · [Primary material](https://arxiv.org/html/2611.17167v1)

**Inspected:** Abstract; §3.3/Table 3; Appendix A.

Success values match. The GRPO baseline is imported from GiGPO, not a newly matched rerun. The three seeds are inference/evaluation seeds, not three independent training runs.

<a id="calibration-risk-budgeting"></a>

### Calibration and Risk-Budgeted Decisions with System One Models

**Outcome:** `clarified` · [Note](../papers/calibration-risk-budgeting/notes.md) · [Primary material](https://arxiv.org/html/2610.19811v1)

**Inspected:** §4.1; §6.2/Table 3; Appendix B.4–B.5.

All exceedance counts match. Added 47 pairs × six budgets = 282 settings, the α grid, δ=0.10 and the FOR definition. Exceedance frequency is not per-example risk.

<a id="decision-model-bias"></a>

### Are AI Decision Models Biased? A Case Study of Jev

**Outcome:** `clarified` · [Note](../papers/decision-model-bias/notes.md) · [Primary material](https://arxiv.org/html/2610.19619v1)

**Inspected:** Abstract; §9.

Counts and 54% match. Added the limited scenario diversity and separate condition runs, which cannot exclude service-state effects.

<a id="decision-models-capability-evaluation"></a>

### Decision Models: An Introduction and Capability Evaluation

**Outcome:** `corrected` · [Note](../papers/decision-models-capability-evaluation/notes.md) · [Primary material](https://arxiv.org/html/2611.32368v1)

**Inspected:** §4.1/Table 2; §6.1/Table 3; §6.4/Table 8; §7.

Corrected 0.084 s to local-service request wait. Identified the 97.1% winner as gpt-6-sol medium. Added AI-assisted labels, one response per case and the unresolved item-level overlap boundary for 370 cases from known training-source datasets.

<a id="icl-task-recognition-learning"></a>

### What In-Context Learning “Learns” In-Context: Disentangling Task Recognition and Task Learning

**Outcome:** `expanded` · [Note](../papers/icl-task-recognition-learning/notes.md) · [Primary material](https://aclanthology.org/2023.findings-acl.527.pdf)

**Inspected:** Publisher metadata/abstract; PDF §§2–4; Limitations pp.8302–8303.

The qualitative claim matches. Added 16 datasets and GOLD/RANDOM/ABSTRACT manipulations. The operational TR/TL distinction does not establish a mechanistic learning algorithm.

<a id="interpretability-blog"></a>

### Understanding System One Models Using Interpretability Tools

**Outcome:** `corrected` · [Note](../papers/interpretability-blog/notes.md) · [Primary material](https://basillabib.com/post/understanding-system-one-models-using-interpretability-tools/)

**Inspected:** Page date; decision formation; guardrails; limitations.

Corrected the date to the visible 4 October 2026. Layer 24, 40 pairs and the initial ASR change match. Retained exploratory non-paper status and failure to generalize the guardrail to fresh attacks.

<a id="jev-survey"></a>

### A Survey on Jev: Prior Research, Adaptation Costs, and Evidence of System One Models

**Outcome:** `confirmed` · [Note](../papers/jev-survey/notes.md) · [Primary material](https://evan-py-chen.github.io/jev-survey/)

**Inspected:** Landing-page metadata, abstract and citation.

Authorship and conceptual summary match. Acceptance remains author-reported, not independently publisher-confirmed.

<a id="learn-then-test"></a>

### Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control

**Outcome:** `expanded` · [Note](../papers/learn-then-test/notes.md) · [Primary material](https://arxiv.org/html/2110.01052v5)

**Inspected:** arXiv metadata; §1.1; §2.1/Theorem1.

Expanded the guarantee to simultaneous risk control under valid p-values, FWER control and the i.i.d. setup. An empty certified set is allowed; the theorem does not guarantee individual-input correctness or protection against arbitrary drift.

<a id="lev"></a>

### LEV: Thinking Fast and Deep with Looped Decision Models

**Outcome:** `clarified` · [Note](../papers/lev/notes.md) · [Primary material](https://arxiv.org/html/2610.20951v1)

**Inspected:** Abstract; §7.2; §7.4; Appendices D/F.

The depth-accuracy numbers match. Separated development savings (15–24%, 0.3–0.8 pp loss) from locked-test savings (13–22%, 0.7–1.0 pp pooled loss). Individual-panel loss exceeds one point in some settings; matched-latency gains are LevBench-specific.

<a id="modern-neural-calibration"></a>

### On Calibration of Modern Neural Networks

**Outcome:** `expanded` · [Note](../papers/modern-neural-calibration/notes.md) · [Primary material](https://proceedings.mlr.press/v70/guo17a/guo17a.pdf)

**Inspected:** Publisher metadata; PDF §4.2; Table1 (printed p.1326).

The original abstract summary matches. Added 15-bin ECE for CIFAR-100 ResNet-110: 16.53%→1.26% with temperature scaling. The validation-fitted scalar preserves the class argmax.

<a id="permutation-robust-decision-modeling"></a>

### Permutation-Robust Decision Modeling with Candidate-Independent Block-Causal Attention

**Outcome:** `confirmed` · [Note](../papers/permutation-robust-decision-modeling/notes.md) · [Primary material](https://arxiv.org/html/2610.01601v1)

**Inspected:** §V-A/Table I; arXiv record comments.

Rounded flip rates match body; technical-report/no-conference metadata confirmed by arXiv comments.

<a id="so-arena"></a>

### SO-Arena: Benchmarking the Capability Spectrum and Reliability of System One Models

**Outcome:** `confirmed` · [Note](../papers/so-arena/notes.md) · [Primary material](https://arxiv.org/html/2611.15777v1)

**Inspected:** Abstract; Table 2; §4.1.2.

Counts, seventh-place reliability statement, Score cells and stability values match; distinguish this benchmark from System1-Arena.

<a id="startlux-decision"></a>

### StartLux-Decision: AutoThink Decision Models with Reinforcement Learning for Calibrated Deliberative Decisions

**Outcome:** `clarified` · [Note](../papers/startlux-decision/notes.md) · [Primary material](https://arxiv.org/html/2610.17309v2)

**Inspected:** Abstract and arXiv Comments; §4.3; §5.2; project website.

Headline numbers match. Specified the pair-accuracy gains at 4B/9B/27B and distinguished Instant checkpoints from AutoThink with reasoning disabled. Classified the source as a technical report per arXiv Comments.

<a id="symbol-tuning"></a>

### Symbol tuning improves in-context learning in language models

**Outcome:** `expanded` · [Note](../papers/symbol-tuning/notes.md) · [Primary material](https://aclanthology.org/2023.emnlp-main.61.pdf)

**Inspected:** Publisher metadata; PDF Table1; §5/Figure5 pp.972–973.

Added exact Table 1 controls: Flan-PaLM-62B improves 57.0%→71.4% without natural labels; Flan-PaLM-8B regresses 63.9%→57.6% with labels and instructions. Pinned algorithmic headline gains to models/subsets and retained their unit ambiguity.

<a id="system-1-agents"></a>

### System 1 agents: a method for local, reliable and fast agentic AI

**Outcome:** `clarified` · [Note](../papers/system-1-agents/notes.md) · [Primary material](https://arxiv.org/html/2611.21053v1)

**Inspected:** Abstract; Results; Table 1; Extended Data Tables3,7.

Numbers match. Identified pplx-decider-27b and added fully correct requests (93.9%) and the groundedness definition. Tool/argument accuracy is distinct from complete-request correctness.

<a id="truncated-reasoning"></a>

### Truncated Reasoning Under a Budget: Evaluating System-1 Models as Decision-Makers

**Outcome:** `clarified` · [Note](../papers/truncated-reasoning/notes.md) · [Primary material](https://arxiv.org/html/2610.25768v2)

**Inspected:** Abstract; §4.2/Table 5; §5.

Numbers match. Added the tuned-cap baseline: 63.3% saving at a 0.13 pp loss. Auto adds 8.0 cost-percentage points of saving with another 0.45 pp loss; the entire 71.3% saving cannot be attributed to adaptive stopping.

<a id="what-cant-jev-decide"></a>

### What Can't Jev Decide? Probing the Limits of One-Pass Decision Models

**Outcome:** `clarified` · [Note](../papers/what-cant-jev-decide/notes.md) · [Primary material](https://arxiv.org/html/2610.24929v1)

**Inspected:** Abstract; §4.1–4.3/Table 3.

Headline rounded numbers match. Added the 646 one-pass / 92 reasoning split, Qwen3.8-27B reference and 73.9% table precision. Reference-defined item selection limits generalization to computational impossibility claims.
