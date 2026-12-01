# Research proposal working area

No experiment is claimed here. Use the [candidate gap matrix](../synthesis/open-research-gaps.md) to choose a pilot before expanding it into a proposal.

## Pilot A: adaptability after decision specialization

**Hypothesis:** matched decision post-training changes novel-rule acquisition after controlling rendering and readout.

**Initial deliverable:** paired accuracy/log-loss and rule-override curves across demonstrations, arbitrary labels and held-out rule families. Begin without training by comparing available matched checkpoints. Add equal-budget adaptation only if the pilot exposes a repeatable effect.

**Stop criterion:** the apparent effect disappears under rendering/readout controls, or no adequately matched checkpoint is available.

## Pilot B: causal evidence-to-action failures

**Hypothesis:** a repeatable, intervenable computation distinguishes evidence representation from action composition.

**Initial deliverable:** exact fact/rule/option counterfactual sets and an intervention that repairs held-out cases. Probe predictability alone is insufficient.

**Stop criterion:** repairs depend on known examples or arbitrary prompt-specific features.

## Pilot C: budgeted judgment composition

**Hypothesis:** an independent router can choose useful additional judgments under cost and correlated errors.

**Initial deliverable:** direct versus fixed-program versus adaptive accuracy–cost curves on untouched source groups. Resolve ABACUS provenance and closest-work coverage before making a novelty claim.

**Stop criterion:** the adaptive method fails to beat matched-cost fixed methods, or program/gate selection leaks evaluation labels.

For a full proposal, add a nearest-paper comparison, precise falsifiable hypothesis, datasets/splits, controls, compute budget, week-by-week milestones and go/no-go conditions. The 1–2 month target is a planning constraint, not a promised publication timeline.
