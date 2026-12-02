# The state of SystemOne model research

*1 December 2026 · A research review of typed decision models*

A support system often needs to choose between answering a request, escalating it, and asking for more information. A tool-using agent needs to select its next action. A document router needs to choose a destination. In each case, the immediate job is a decision over a small, declared set of possibilities.

SystemOne models make that decision the model's output. Give them a state, a question, and allowed answers; receive scores or probabilities that a program can use directly. This is an appealing interface for software that makes many repeated judgments. It also makes some difficult questions unusually visible: Does the model follow the supplied rule? Does changing the answer order change its decision? Can its probabilities support a useful risk policy?

**The strongest case for SystemOne today is as a reusable decision component. Research has demonstrated useful direct readouts, architectures with explicit structural properties, and ways to spend more computation on difficult cases. Reliable rule transfer, trustworthy uncertainty, and long-horizon decision-making remain uneven.** The evidence supports studying these as separate capabilities.

This review draws on the repository's 35-note collection and targeted primary-source checks through 1 December 2026, with two supplementary studies. It focuses on the typed decision interface rather than every model described as fast or intuitive. Most recent studies discussed here are preprints or technical reports; results are author-reported, without independent replication in this repository. The [source companion](state-of-systemone-research-2026-12-01-sources.md) records versions, quantitative evidence, and unresolved conflicts.

## What makes a model SystemOne

The useful common contract is:

```text
model(state, question, options) → probabilities over allowed outcomes
```

For example, a caller might supply a customer message, an escalation policy, and three possible actions. The model assigns probability to each action. An illustrative output might be `answer: 0.20, escalate: 0.70, clarify: 0.10`. These numbers describe the interface, not measured performance.

Common interfaces include a categorical choice, a yes/no judgment, and an ordered score. The contract lets software separate prediction from the policy that uses it: selecting the most likely answer, applying asymmetric costs, requesting more computation, or falling back to another process. The typed-contract survey provides a useful account of this distinction and the research traditions behind it. [System One Decision Models survey](https://pozapas.github.io/system-one-models-survey/)

There is substantial architectural freedom behind this contract. A model can read answer-token logits from an existing language model, train a small scoring head, encode candidates separately, or iterate through hidden states before returning its distribution. The broader literature also includes cascades and hybrid systems. “SystemOne” therefore identifies a useful family of interfaces and execution strategies, with scope varying between authors. [The Hitchhiker's Guide](https://arxiv.org/html/2610.33775v2)

A normalized distribution guarantees that its entries sum to one. Calibration requires an additional empirical property: among comparable predictions assigned probability 0.8, the event should occur about 80% of the time. The interface makes probability quality testable; it does not establish that quality by itself.

## Strong baselines change the architecture story

An early question is how much new machinery this interface needs. *Releasing the Inner Jev* starts with a simple baseline: read the logits of answer letters from an instruction-tuned language model, then improve the model with supervised adaptation and a decision head. Its fine-tuned Gemma 4 31B reaches an OpenDecisions Capability score of 89.0, compared with 79.6 for the zero-shot version and 80.1 for Jev. Capability combines chance-corrected accuracy and calibration; 89.0 is not 89% accuracy. OpenDecisions is described as a validation set, which limits claims about independent generalization. [Inner Jev, Sections 3–5](https://arxiv.org/html/2610.17205v2)

*Small Heads, Strong Decisions* makes the comparison more controlled. With Qwen3-0.6B and matched training, a 0.53-million-parameter cosine head reaches 82.0% in-domain source-macro accuracy, while a 27.3-million-parameter joint schema head reaches 81.9%. Their reported inference times are 6.4 and 13.6 milliseconds per row, respectively, under saturated, length-sorted batching on one H100. Those are throughput-oriented measurements, not isolated request latencies. The controlled head comparison uses one training seed; its bootstrap intervals describe test-set uncertainty. [Small Heads, Tables 3–4](https://arxiv.org/html/2611.15592v4)

These results make simple readouts essential experimental controls. A proposed architecture needs to show what it adds beyond the backbone's existing ability to distinguish answers, with training data and prompt format held comparable. Possible benefits include variable candidate counts, explicit missing-answer handling, reusable computation, and structural symmetry even when average classification accuracy changes little.

The baseline set should also include ordinary trained classifiers when task labels exist. A supplementary decision-gate study reports that fine-tuned DeBERTa-v3-large has the highest observed accuracy on all but one of its labeled benchmarks. That bounded result makes access to labels a consequential part of the comparison. [Benchmarking automated decision gates](https://arxiv.org/html/2610.00346v2)

## Architecture determines what can be reused and what can interact

The most useful architectural distinction is where information can meet. If a candidate's representation depends on the current state, it must generally be recomputed when that state changes. If it is independent, it may be reusable, while later computation must supply the necessary interaction.

| Design | Where interaction happens | Research question |
|---|---|---|
| Joint text encoding | State, question, and options interact inside the backbone | How much accuracy requires repeated joint computation? |
| Candidate-independent attention | Candidate branches share permitted context while blocking other paths | Which order effects can the mask and positions remove? |
| Independent encodings with refinement | Reusable option representations feed a decision stack | How much context-dependent reasoning survives factorization? |
| Isolated question branches | Questions share a state but have restricted cross-question access | When is independence useful, and when do questions need to interact? |

These are overlapping design choices rather than a ranking. Candidate-independent block-causal attention, for example, combines candidate isolation with reset positions and reports substantial reductions in permutation-induced flips across three backbones. Reduced flip rates and exact mathematical equivariance are different claims. [Permutation-Robust Decision Modeling](https://arxiv.org/html/2610.01601v1)

Jeva independently encodes requests and options, keeps option memory fixed, and refines the request through symmetric interaction. It also estimates whether the candidate set contains an answer separately from competition among candidates. In its tested permutations, Jeva-4B has no decision flips to numerical precision. In a long-document reuse experiment with 50 matched queries and full individual-option reuse, median request latency falls from 2,102.0 to 75.1 milliseconds. Cache priming is excluded from those request timings; maximum absolute probability difference across cache conditions is 0.00736 despite unchanged decisions. These are specific workload results, not universal cache savings. [Jeva, Sections 3–4](https://arxiv.org/html/2610.18773v2)

Narrow Decision Models explore an organization-specific alternative using block attention, logical positions, and isolated branches. Their legal-document validation reports 91.2% agreement with a production LLM classifier, against 90.2% for TF-IDF plus logistic regression on 9,092 documents. Agreement with a reference model leaves its own mistakes unresolved. [NDM, Sections 4 and 10.6](https://arxiv.org/html/2610.25553v1)

The counterpressure comes from *Can a Cacheable Decision Model Follow Rules?* Its tested conversion of Certo from joint scoring to cacheable scoring loses substantial rule sensitivity. Counterfactual training recovers synthetic-task performance, but transfer to unseen-source human rules is not established. The repository's extraction is limited to the abstract and introduction, so its quantitative results do not serve as headline evidence here. [Cacheable rule-following study](https://arxiv.org/abs/2609.37832v1)

Together, these studies suggest a concrete research question: how much interaction should remain after reusable encoding? Structural invariance can remove an unwanted dependency on answer order. Semantic adequacy still depends on preserving the relationships that the task needs.

## The capability boundary depends on the operation being tested

Broad benchmark scores can hide very different demands. Selecting an explicitly stated fact, tracking repeated updates, acquiring information, and planning a sequence of actions all fit a finite-answer interface. They need different computations.

*What Can't Jev Decide?* illustrates the distinction. Its controlled record-selection tasks report no errors in tested conditions reaching 20,000 tokens and 64 options. With 16 updates to one user's record, accuracy instead ranges from 53% to 80% across conditions. Retrieving an entry and composing its current state from a history are different operations. These diagnostics do not establish a universal computational limit for one-pass models. [What Can't Jev Decide, Sections 3–4](https://arxiv.org/html/2610.24929v1)

S1CogBench extends evaluation to cognitive experiments, separating prediction of human responses from autonomous task execution and adaptation to feedback. Its task-level analysis is useful because human-like behavior and successful behavior are distinct objectives. [S1CogBench, Sections 3–4](https://arxiv.org/html/2611.00911v2)

SO-Arena separately tests capability and reliability under option-set changes and missing answers. In its comparison, the strongest SystemOne model by overall performance ranks seventh in reliability. That rank is specific to the benchmark's models and reliability definition, but it demonstrates why a single capability leaderboard cannot answer every deployment question. [SO-Arena](https://arxiv.org/html/2611.15777v1)

My reading is that progress should increasingly be reported by operation: factual selection, unfamiliar-rule application, state updating, uncertainty recognition, and sequential control. A model may improve one substantially while leaving another unchanged.

## Reliability starts before the probability head

One striking result concerns the text actually shown to the model. *Labels Override Definitions* tests cases where familiar labels contradict their supplied definitions. Reciprocal changes to prompt rendering create or remove the tested label effect without changing model weights. In one configuration, adding contradictory labels to the rendered input reduces von's accuracy from 0.8511 to 0.2281. The intervention localizes this particular failure to serialization; it does not explain every failure to follow a rule. [Labels Override Definitions, Section 5](https://arxiv.org/html/2610.02586v1)

This makes the request renderer part of the model's effective behavior. A caller may believe it has supplied neutral identifiers, while the implementation places familiar label words into the model's semantic input. Evaluations that vary only the API payload can miss that distinction.

Question bundling creates another dependency. In a perturbation audit, Tev1-0.8B changes its binary answer on 11.7% of a 900-input cohort when two questions are bundled; the rate is 22.4% on a separate 450-input subset. These are different cohorts, not an uncertainty range. The same study finds much less interference for Tev1-4B, so model size alone does not explain the pattern. It also shows that inspected confidence fields can encode distribution concentration rather than measured correctness. [Confidence and perturbation audit, Section 5.1](https://arxiv.org/html/2611.12521v1)

Behavioral framing matters beyond label strings. A Jev bias study finds conjunction judgments sensitive to formulation and answer order. A supplementary shopping experiment with three decision models finds that defaults and social-influence cues steer choices. These are bounded behavioral studies, but both show that restricting output format leaves sensitivity to the supplied evidence and presentation as an empirical question. [Jev bias study](https://arxiv.org/html/2610.19619v1), [Nudging Decision Models](https://arxiv.org/html/2611.09264v1)

## Probability quality has several distinct meanings

A model can choose the right answer often and still give probabilities that lead to poor decisions. It can be calibrated on average while ranking its hardest cases badly. A confidence threshold can look conservative while accepting many out-of-scope requests.

Four measurements help separate these properties:

| Property | What it asks |
|---|---|
| Accuracy | How often is the chosen answer correct? |
| Calibration | Do stated probabilities match observed frequencies? |
| Error ranking | Do low-confidence cases contain more errors? |
| Decision risk and coverage | What loss does the policy incur, and how often can it act usefully? |

TypedBench evaluates policy adherence, wording sensitivity, probability quality, and induced decision outcomes together. Its finite-sample calibration reference is especially useful: even samples from a perfectly calibrated predictor can have nonzero estimated calibration error. The retrieved abstract page and HTML disagree over which architecture is weakest on policy questions, so that architecture comparison is excluded here. [TypedBench, Section 3.4](https://arxiv.org/html/2610.11392v2)

Temperature scaling is established prior work for improving probability calibration on held-out data. It preserves the selected class under a shared positive temperature. It cannot repair a wrong ranking of options, and calibration on one population does not establish reliability after a change in policy or data. [Guo and colleagues](https://proceedings.mlr.press/v70/guo17a.html)

Risk-budgeted decision policies go further by evaluating whether a threshold meets an explicit loss target. In the reviewed LTT application, target-risk exceedances occur in 12 of 153 evaluable settings, or 7.8%; another 129 settings do not deploy. The 7.8% is a fraction of evaluated model–dataset–budget settings, not a per-example error rate. Lower exceedance comes with a coverage tradeoff. [Calibration and Risk-Budgeted Decisions, Table 3](https://arxiv.org/html/2610.19811v1)

The underlying Learn then Test framework provides finite-sample population-risk control under its sampling and valid-testing assumptions, and its returned policy set can be empty. A distribution shift requires reconsidering those assumptions. [Learn then Test](https://arxiv.org/html/2110.01052v5)

For SystemOne research, the consequential question is whether a model's probabilities let a policy make more useful decisions at a fixed risk. Calibration metrics help diagnose that question; they do not replace it.

## Composing judgments can change both accuracy and uncertainty

Typed decisions invite decomposition. A classifier can first predict a broad category, then a fine label within it. A program can ask several local questions and combine their answers. A workflow can ask whether prerequisites are satisfied before selecting an action.

But separately requested probabilities need not describe a single coherent joint distribution. In *Do System One Decisions Add Up?*, reconstructing fine-label predictions through a hierarchy changes CLINC150 accuracy by −22.9 percentage points for Jev and +21.3 points for Laya, with paired 95% bootstrap intervals of [−24.9, −20.9] and [18.0, 24.5]. On MASSIVE, Laya's accuracy improves by 9.2 points while its expected calibration error rises from 0.046 to 0.124. Decomposition helps some model–task combinations and harms others; better classification can accompany worse uncertainty. [Probabilistic coherence study, Tables 4–5](https://arxiv.org/html/2609.33971v1)

ABACUS explores reusable programs constructed by a generative teacher and executed through a frozen judgment model. That separation is an interesting way to amortize procedure design across many instances. However, the retrieved versioned abstract and full text describe different evaluations, and the full text acknowledges selection issues. This review therefore treats ABACUS as a research direction and omits its headline accuracy and speedup claims. [ABACUS full text](https://arxiv.org/html/2610.25963v2), [conflict record](../sources/conflicts.md)

The next step is to test composition as its own learned or designed component. Useful controls include a direct judgment, repeated direct judgments at a matched budget, a fixed program, and an adaptive program. Correlated mistakes and procedure-selection data belong in that comparison.

## Agents expose the gap between a good answer and a good trajectory

System1-Arena makes the gap unusually clear. Jev 1.13 and Decision-2.0-Vega-27B both reach 67.8% recorded-step accuracy, but their closed-loop success rates are 17.4% and 26.5%. The step metric averages seven tasks over 3,481 steps; closed-loop evaluation covers 127 environments. These are different protocols rather than two measurements of the same prediction set. Errors during interaction alter future states, so equal step scores need not imply equal agent performance. [System1-Arena, Table 2](https://arxiv.org/html/2610.21244v1)

*Reading Right, Acting Wrong* probes the problem behaviorally. Across 19,663 paired test states, 73.1% of JEV's decision errors occur when it separately answers every measured factual probe correctly. That suggests a failure beyond the tested reading questions. It does not prove that those facts were represented correctly during action selection: probes are separate calls, may omit relevant information, and the study uses frozen states rather than closed-loop execution. [Reading Right, Table 2 and limitations](https://arxiv.org/html/2610.18579v1)

A decision model can also occupy a different role in an agent system. *Actor, Judge, or Teacher?* uses whole-trajectory hindsight to score action progress during policy training. Its 1.5B policy reaches 82.9% ALFWorld success, compared with a published 72.8% outcome-only GRPO baseline. The comparator is imported from prior work, and the reported seeds concern evaluation rather than independent training runs. More fundamentally, a hindsight teacher has information unavailable to an online actor. [Actor, Judge, or Teacher, Section 3.3](https://arxiv.org/html/2611.17167v1)

Constrained tool execution offers a complementary route. *System 1 agents* compiles tool and argument choices into typed decisions. For pplx-decider-27b, 1,832 of 1,952 requests are fully correct, or 93.9%, with a reported 95% interval of [92.7%, 94.8%]. Its stronger tool-selection figure uses a different criterion. Restricting available values helps prevent invented content, but can still omit a correct value or bind an existing value to the wrong argument. [System 1 agents, Extended Data Table 3](https://arxiv.org/html/2611.21053v1)

RLiD instead optimizes action probabilities through reinforcement learning, then transfers the resulting policy into a generative model. Its complete timed ALFWorld route reaches 99.3% unseen success in 12.70 H100 GPU-hours, against 86.6% in 17.34 GPU-hours for token-level RL of the same final LLM in the same runner. This is one timed run of a pipeline involving memory, decision-policy training, and distillation. Its separately reported 100% memory configuration is a different setting. [RLiD, Table 25](https://arxiv.org/html/2611.02455v1)

These results point toward several useful roles: actor, verifier, compiler-guided selector, and training teacher. Research needs to identify which role fits the available information and the model's actual strengths.

## Extra computation can preserve the typed interface

The final output can remain a probability distribution even when producing it requires several rounds of computation. Recent work explores at least four routes.

| Route | Representative work | What changes at inference |
|---|---|---|
| Hidden-state recurrence | SanSi and LEV | Shared layers run repeatedly |
| Early exit | NestOne | A gate chooses how much network depth to execute |
| Conditional text reasoning | StartLux AutoThink | Selected cases generate reasoning before a decision |
| Reading partial reasoning | Truncated Reasoning Under a Budget | A decision reader consumes an unfinished external trace |

SanSi reaches 72.0% accuracy on 10,027 test decisions, a reported 13.5-point gain over a non-looped model of the same shape trained with the same recipe. Its backbone was pretrained for recurrence, and eight loops spend substantially more computation. In a separate verifier-training experiment, graded answer correctness improves while exact match does not, showing why a claimed reasoning gain must retain its scoring rule. [SanSi, Section 5 and Appendix I](https://arxiv.org/html/2610.07730v2)

LEV provides a clean within-checkpoint depth comparison: its 2.6B model rises from 63.2% at one loop to 76.2% at four on JevBench. Its latency results also qualify the efficiency story: advantages depend on the comparison budget, and do not persist against the best dense alternative at equal FLOPs in the inspected analysis. [LEV, Sections 5–7](https://arxiv.org/html/2610.20951v1)

### NestOne: how much inherited depth does a decision need?

Replacing an LLM's output head can leave its full backbone running. NestOne tests whether that depth remains necessary. In Intern-Decision-4B, removing layers 24–29 without retraining preserves reported accuracy: 90.1%, with a change of +0.0 percentage points and a 95% interval [−0.9, +0.9]. The intervention retains layers 30–31; it does not remove the final six layers. [NestOne, Section 3.1 and Table 1](https://arxiv.org/html/2611.16321v1)

NestOne then trains shared prefixes with a common final block and head, using self-distillation. A gate chooses whether to continue. This supports investigating removable inherited computation, but does not identify instruction tuning as its cause or establish the same redundancy in d3-mini or proprietary Jev.

At one gate setting, execution falls from 24 to 21.6 mean layers. Seven-benchmark macro accuracy drops 1.56 points; the four-largest-benchmark subset, containing 96% of decisions, improves 0.08 points when weighted by decisions. The task-level losses qualify the aggregate efficiency claim. Executed depth alone does not establish end-to-end service savings. [NestOne, Table 4](https://arxiv.org/html/2611.16321v1)

StartLux AutoThink reports gains of 11.5–18.4 percentage points over size-matched Instant checkpoints on DecisionPivot pair accuracy, which requires both members of a contrast pair to be correct. These are separately trained checkpoints, so the comparison does not isolate switching reasoning on in an otherwise identical model. [StartLux, Section 4.3](https://arxiv.org/html/2610.17309v2)

Finally, *Truncated Reasoning Under a Budget* estimates 71.3% cost saving with a 0.58-point accuracy loss against full reasoning runs. Its tuned static cap already saves 63.3% with a 0.13-point loss; adaptive stopping contributes the remaining increment. The results use offline replay, and strong question-only controls mean the trace's own contribution needs care. [Truncated Reasoning, Table 5](https://arxiv.org/html/2610.25768v2)

The research opportunity is to allocate computation where it changes useful decisions. Success requires comparing recurrence, deeper models, textual reasoning, and fallback policies at the same measured resource budget.

## Speed claims need a workload

Removing a long generated response can save substantial work. The size of that saving depends on what the alternative was doing.

S1CogBench's matched control compares a legal-choice forward pass with greedy one-token generation on the same Llama and Qwen checkpoints, prompts, precision, hardware, and cache settings. Generation takes 1.0024–1.0202 times as long. This measures the incremental timing of that protocol; one generated token is not necessarily a valid answer. It does show that a speedup over long reasoning cannot be attributed entirely to replacing token decoding with a decision head. [S1CogBench, Section 4.5 and Appendix C](https://arxiv.org/html/2611.00911v2)

Operational evaluations measure something else again. The bilingual capability study includes complete service paths with different engines and network conditions; its StartLux request timing is from a local service. Such measurements answer practical questions about those configurations, while leaving hardware-normalized architectural comparisons open. [Decision Models capability evaluation](https://arxiv.org/html/2611.32368v1)

Serving support is also model-specific. The inspected vLLM documentation distinguishes Decision 3.0's per-question execution and cache restrictions from shared-prefix paths for Mammoth/Elephant. Accepting several questions in one API call does not establish a single shared forward pass. [vLLM structured decisions documentation](https://docs.vllm.ai/en/latest/models/structured_decisions_models/)

A convincing efficiency study should state the alternative execution policy and charge the complete path: tokenization, prefill, repeated judgments, cache misses, reasoning, and any compiler or program execution. Cold and warm workloads, throughput and request latency, and online and amortized construction costs answer different questions.

## Research questions with the most explanatory value

The literature suggests several tractable experiments. These are priorities inferred from the reviewed evidence, not certified novelty claims.

**Can specialization preserve the ability to acquire unfamiliar rules?** Compare the same backbone before and after decision tuning. Cross familiar and arbitrary answer labels with familiar and unfamiliar rules, while controlling rendering and readout. Earlier work on task recognition versus task learning, and on symbol tuning, supplies relevant experimental foundations. It does not itself establish a specialization tradeoff in today's decision models. [Pan and colleagues](https://aclanthology.org/2023.findings-acl.527/), [Symbol tuning](https://aclanthology.org/2023.emnlp-main.61/)

**Which interactions must remain after caching?** Hold the backbone, data, and candidate menu fixed while varying interaction depth and actual cache hit rate. Test human-authored rules from held-out sources and counterfactual changes that reverse the correct answer. The useful outcome would be a measured relationship between reuse, rule transfer, and latency.

**Why does correct reading fail to produce the correct action?** Use states where decisive facts are specified, then intervene on evidence, intermediate representations, and action cues. Exploratory interpretability work offers probes and activation-patching leads, but its small-scale repairs include failures to generalize. A causal explanation needs successful predictions and interventions on fresh cases. [Labib's interpretability study](https://basillabib.com/post/understanding-system-one-models-using-interpretability-tools/)

**When does another judgment justify its cost?** Compare direct, fixed-program, and adaptively composed decisions under a shared latency or compute budget. Freeze the router before evaluation and measure error dependence, final accuracy, calibration, and decision risk together.

**When should questions interact?** Contrast complete isolation, unrestricted bundling, and an explicit dependency structure. Test whether any benefit survives matched token counts and counterbalanced order. Independent questions need protection from interference; related questions may benefit from controlled information sharing.

For a small team, my preferred starting experiment is the first: a matched-checkpoint study of unfamiliar rules, labels, and rendering. It can begin without training, has clear failure controls, and directly tests whether apparent adaptation is recognition of familiar task cues. A stronger composition or architecture project can then target a demonstrated bottleneck.

## What the current evidence supports

SystemOne research has made the typed decision interface concrete enough to compare implementations, expose hidden dependencies, and experiment with reusable computation. The strongest architecture studies increasingly ask which structural properties can be guaranteed and which semantic capabilities survive the resulting constraints.

The harder claims require broader evidence. Returning probabilities does not establish calibrated risk. Strong local choices do not establish successful trajectories. Reusable representations do not establish transfer to unfamiliar rules. More computation can help, but its value depends on the task, metric, and alternative use of the same budget.

My assessment is that the most productive next phase will connect these pieces: models that retain the interactions their tasks require, probabilities evaluated through explicit decision policies, and computation allocated according to measured benefit. The resulting systems may combine a fast judge, reusable representations, a program, and a slower reasoning path. Their value will be established by the decisions they improve and the resources those decisions actually consume.
