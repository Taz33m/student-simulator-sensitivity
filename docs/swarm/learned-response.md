# A trained response model inside a live student agent

We trained a model to predict whether a simulated learner would answer its next private check correctly. It received the learner’s starting information, the identity of the upcoming check and a short summary of preceding public practice. Its frozen probability then controlled the method-recall cue in six additional Phi lessons. These tests use the corrected numeric-only assessment contract. [Design and split](learned-response-plan.md) · [Format audit](format-audit.md)

## Held-out prediction

The fit used 360 Qwen check responses across 60 lessons with ten fixed instructional policies. 90 responses were correct. Adaptive tutoring, answer-only and independent practice were reserved in both Qwen sizes. Phi contributed zero training records. The reference model uses the same card, item and difficulty information. Score is mean Brier error, where smaller is better.

| Held-out set | Checks | Correct | Reference | With public history | Change in error |
| --- | --- | --- | --- | --- | --- |
| unseen Qwen arms | 108 | 30 | 0.12866 | 0.12557 | -0.00309 |
| all Phi arms | 234 | 3 | 0.10665 | 0.12661 | +0.01995 |
| three unseen Phi arms | 54 | 1 | 0.10676 | 0.13292 | +0.02615 |

The numeric extractor found a number in 1,389/1,404 public practice replies. It uses the last numeric literal and can misread an equation, a repeated quantity or a percentage. The six probe identities recur in training and evaluation. This tests new policies and a new model family using familiar test families. The disclosure flag was zero throughout training, so the model has no learned response to a supplied answer.

## A live test with the fitted student

Each Phi lesson contains twelve public exchanges and six private checks. The trained model generates a recall probability before each check. The host samples a cue using the same card and item hash rule, and the student generates its own numeric answer. Only the generated answer supplies evidence to the final eight-item posttest. The same learner profiles, lesson order, teacher and test schedules apply to both variants.

| Phi check model | Teaching arm | Private checks | Independent posttest | Posttest correct L / M / H (each /8) |
| --- | --- | --- | --- | --- |
| original | practice | 0/18 | 2/24 | 0 / 1 / 1 |
| original | adaptive | 1/18 | 2/24 | 0 / 1 / 1 |
| fitted | practice | 0/18 | 2/24 | 0 / 1 / 1 |
| fitted | adaptive | 1/18 | 2/24 | 0 / 1 / 1 |

The adaptive-minus-practice contrast was +0.0 percentage points in the original Phi numeric run and +0.0 with the fitted predictor in the agent. On withheld Qwen policies, recent practice improved predictive Brier error by 0.00309. On the separate Phi family the change was 0.01995 in favor of the reference model. The Qwen-14B students got the same three check items correct under every teaching policy. The fitted slope on prior practice can therefore capture differences in model capability. The loss increase on Phi gives no evidence for transporting this fitted response to a new student family.

## Fitted coefficients

Apply the logistic function to the intercept plus the weighted feature sum. Use B01 and the low profile as reference levels. Inputs remain unstandardized. The non-intercept ridge penalty and extraction rule are specified in the design. [Design](learned-response-plan.md)

| Feature | Reference weight | History weight |
| --- | --- | --- |
| Intercept | -0.532132 | -2.657916 |
| Archival band/difficulty probability | 0.149794 | 0.078060 |
| Check B02 | 0.416428 | 0.175140 |
| Check B03 | -2.613305 | -2.328058 |
| Check B04 | -2.613305 | -2.327820 |
| Check B05 | 0.416428 | 0.597599 |
| Check B06 | -2.613305 | -2.074281 |
| Middle starting profile | -0.014850 | -0.028147 |
| High starting profile | -0.039504 | -0.009428 |
| Fraction of recent practice replies with correct final number | — | 2.806730 |
| Last tutor turn supplied the practice key | — | 0.000000 |

The archive contains the exact weights, held-out losses and six generated fitted-model transcripts. The archival pretest component and the synthetic-trained response predictor have different targets. Neither fit observed how individual adults learn across a lesson or retain knowledge for a week. [Evidence files](../../data)
