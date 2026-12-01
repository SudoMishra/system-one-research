# Discovery resources, model cards and serving interfaces

Checked 2026-12-01. These resources help discover implementations and inspect interfaces; they are not counted as empirical research papers. Live pages are not immutable snapshots, and their listed papers or benchmark numbers have not all been verified.

| Resource | Primary URL | Verification / use |
|---|---|---|
| Awesome Jev papers | [Paper catalogue](https://awesomejev.github.io/papers/) | Page retrieved; discovery only, not authority for paper results |
| System One Models | [Ecosystem catalogue](https://system-one-models.com/) | Page retrieved; taxonomy and implementation leads, not a verified census here |
| Awesome System One | [Maintainer repository](https://github.com/andyrewlee/awesome-system-one) | Repository page retrieved; third-party entries require primary checks |
| Auto Research method index | [Method catalogue](https://daiwk.github.io/auto-research/en/system-one/catalog/) | Page retrieved; method aliases must be matched to actual paper titles |
| vLLM Structured Decisions Models | [Official documentation](https://docs.vllm.ai/en/latest/models/structured_decisions_models/) | Relevant implementation sections checked; live documentation, not a research result |
| TypeSafe Jev | [Official introduction](https://docs.typesafe.ai/introduction) | Typed interface page retrieved; proprietary internals and universal calibration not established |
| vLLM-SR d3 | [Author model card](https://huggingface.co/vllm-sr/d3) | Model identity/page checked; model-card performance tables not audited |
| Base Labs Elephant-1 | [Author model card](https://huggingface.co/baselabs/elephant-1) | Identity as a Base Labs 9B decision checkpoint checked; model-card results not audited |
| Decision Index | [Leaderboard lead](https://huggingface.co/spaces/decision-index/leaderboard) | **Retrieval failed** in this pass; no live leaderboard cells adopted |

## Implementation observations to carry into experiments

The inspected [vLLM docs](https://docs.vllm.ai/en/latest/models/structured_decisions_models/) describe model-specific execution policies. Decision 3.0 uses a read per question and disables prefix caching for its declared bidirectional full-attention layers. The Mammoth/Elephant section describes shared-prefix caching with backend constraints. Therefore, an API that accepts several questions does not by itself establish one shared forward pass or a valid cache policy.

Pin checkpoint code and runtime versions before experiments. Inspect truncation, confidence computation, label normalization, question batching and attention masks. Interface support is not a benchmark of semantic accuracy or calibrated risk.

## Leads not yet resolved

- **Base Labs Joey:** present in the handoff's model examples; this pass verifies Elephant-1 and relevant vLLM serving documentation, not Joey's exact revision or architecture. Do not infer that Joey and Elephant have identical internals.
- **GLR-style latent reasoning:** acronym in the handoff is not a uniquely resolved citation. No fabricated paper or performance claim has been added. SanSi and LEV are separately verified relevant resources.
- **Causal abstraction:** the handoff points to [JMLR v26/23-0058](https://www.jmlr.org/papers/v26/23-0058.html). Not audited in this pass; resolve its exact title/authors and applicability before adding a paper note.
- **Code-based lookahead:** the actor/judge/teacher context and ABACUS related work point toward simulation plus decision evaluation. Exact primary paper and version still need resolution before a separate note.

These leads are open bibliography work, not negative findings about whether the work exists.
