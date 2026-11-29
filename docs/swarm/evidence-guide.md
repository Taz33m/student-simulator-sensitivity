# Reading the archived evidence

The [evidence files](../../data) contains data, frozen prompts and scoring inputs. Each lesson record contains twelve ordered teacher messages and learner responses, plus the six private checks. The identifier 3 denotes Qwen2.5-3B, 14 denotes Qwen2.5-14B, and 4 denotes Phi-3 Mini. A card combined with a model identifies a synthetic starting condition. Each teaching policy receives a separate copy.

| Directory under `data/` | Contents |
| --- | --- |
| materials/ | All private card and system text, both model families, generation settings, the twelve practice items, policy texts, sealed-during-run forms and answer keys. The input digests identify the frozen materials. |
| original/ | Original lesson transcripts and checks, raw baseline and cue-conditioned test responses, derived item and policy scores, single-turn ratings and rank comparisons. |
| numeric/ | Identical public lesson histories. Every private check and exam context was assessed again with a numeric-only response field. Raw responses include both recall conditions on post-test items. |
| learned/ | The fitted lesson-history predictor coefficients, held-out predictive accuracy, and the six additional Phi lessons using the fitted check predictor. |
| prompt-revision/ | The six additional 12-exchange lessons using the conversational student prompt. |
| branch/ | Frozen matched teaching moves and resulting synthetic responses to the same imposed starting error. |

In each score table, policy effect is posttest percent correct less the independent-practice percentage for the same model. Each of the three card profiles has eight items and equal weight. For item outcomes, `persistence=1` is immediate, `0.5` retains half the estimated change, and `0` restores the common baseline. `integrated` weights the two observed cue-conditioned grades by the modeled recall probability. `structural=1` identifies the four items the independent overlap audit classified as structurally changed.

Study data and authoring decisions are attributed in the [calibration note](calibration.md), [assessment appendix](assessment.md), and [replication note](replication.md). The repository contains the swarm-generated lessons and aggregate learner calibration. Raw archival human records and model weights stay outside the evidence package.

The pre-run digest list retains the original working paths. Its four JSON inputs are now under [data/materials](../../data/materials), alongside the digest list. Its fifth input is the [frozen protocol](protocol.md). The [reference specification](../SPEC.md) describes the broader proposed study. The [replay command](../../README.md) implements the saved-response analysis for this pilot.
