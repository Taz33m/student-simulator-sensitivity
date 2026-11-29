# Fitting the simulated learner’s baseline accuracy

On **3,814 held-out, pre-tutoring item responses**, a model using a nine-item diagnostic score and item difficulty achieved a Brier score of **0.224606**. A model using the diagnostic band alone scored **0.233252**. Lower scores indicate more accurate probabilities. These results support using the table below to set initial correctness probabilities for simulated adult GRE Quant learners. The fit supplies no estimate of how tutoring changes those probabilities.

## Frozen probabilities

For an agent with an assigned diagnostic band, look up the probability for the target’s difficulty. The first column counts correct answers out of nine. Difficulty uses the source bank’s 1–5 scale. Each probability is (training correct + 1) / (training responses + 2). Keep the cell fixed during evaluation. For a stochastic baseline, mark the response correct when a seeded uniform draw on [0, 1) falls below the cell probability. A generated learner’s conditional reasoning or response to instruction needs its own evaluation.

| Diagnostic score | Item difficulty | Training correct / responses | Frozen probability | Held-out correct / responses | Held-out fraction correct |
|---|---|---:|---:|---:|---:|
| 0–3 | 1–2 | 283 / 470 | 0.601695 | 93 / 147 | 0.6327 |
| 0–3 | 3 | 258 / 848 | 0.304706 | 90 / 271 | 0.3321 |
| 0–3 | 4–5 | 640 / 2,326 | 0.275344 | 198 / 745 | 0.2658 |
| 4–6 | 1–2 | 630 / 895 | 0.703456 | 151 / 226 | 0.6681 |
| 4–6 | 3 | 786 / 1,693 | 0.464307 | 211 / 436 | 0.4839 |
| 4–6 | 4–5 | 1,773 / 4,770 | 0.371752 | 481 / 1,235 | 0.3895 |
| 7–9 | 1–2 | 397 / 484 | 0.818930 | 65 / 84 | 0.7738 |
| 7–9 | 3 | 663 / 921 | 0.719393 | 130 / 178 | 0.7303 |
| 7–9 | 4–5 | 1,679 / 2,559 | 0.655994 | 316 / 492 | 0.6423 |

## Source and split

The archival data come from Handshake AI Research’s *StudentBench*, by Curtis Northcutt, Inaara Hasmani, Kevin Feng, Trevor Khangi, Andreas Plesner and Jonas Mueller (2026). The calculations use Hugging Face dataset `handshake-ai-research/studentbench`, revision `304c8d63c726e72b60510bba3a44454fc0726721`. The publisher distributes the data under CC BY 4.0. This report contributes a new aggregation and grouped holdout analysis. [Pinned dataset card](https://huggingface.co/datasets/handshake-ai-research/studentbench/blob/304c8d63c726e72b60510bba3a44454fc0726721/README.md) · [License](https://creativecommons.org/licenses/by/4.0/)

1. Select every file matching `1_main_leaderboard_data/gre_quant/*/task_id_*/student_data/pretest_responses.csv` and join `question_id` to `question_bank_quant.csv` for difficulty. This yields 1,291 Quant sessions, each with 27 distinct pretest items from one of two forms. The publisher retains the first same-instrument attempt per account. Restricting the analysis to Quant avoids cross-section repeats. Session folders support a grouped split. The release does not expose identity linkage to independently verify distinct people across accounts. [Question bank](https://huggingface.co/datasets/handshake-ai-research/studentbench/blob/304c8d63c726e72b60510bba3a44454fc0726721/question_bank_quant.csv) · [Inclusion rules](https://huggingface.co/datasets/handshake-ai-research/studentbench/blob/304c8d63c726e72b60510bba3a44454fc0726721/include_exclude_data_criteria.md)
2. Take the basename of each session folder, including its literal `task_id_` prefix and leading zeros. Prepend the UTF-8 string `studentbench-quant-pretest-v1|`, compute SHA-256 on the result, and sort the 1,291 sessions by ascending digest bytes. Assign the first 1,032 to training and the remaining 259 to holdout before examining response labels. All rows for one session stay together. Both sets draw from the same 54-item bank.
3. Take the nine distinct rows with `presented_position` 1 through 9. Require a nonmissing `response_recorded_server_elapsed_seconds` on each. Use the sum of their binary `is_correct` values for the diagnostic band. Set the diagnostic cutoff to the latest of those nine recorded response times. All 1,291 sessions had the nine timed diagnostic rows.
4. A target must have `presented_position` greater than 9. Require both `question_opened_client_elapsed_seconds` and `question_open_event_received_server_elapsed_seconds` to be present and **strictly later** than the diagnostic cutoff. This excludes targets opened while a diagnostic answer still awaited recording. Score each eligible item with the released binary `is_correct` field, retaining presented skips graded zero. Diagnostic and target rows are disjoint. The bank’s difficulty and the previously recorded diagnostic score are the only prediction inputs. [Timing field definitions](https://huggingface.co/datasets/handshake-ai-research/studentbench/blob/304c8d63c726e72b60510bba3a44454fc0726721/field_dictionary.csv)
5. Count correct and total training target responses in each of the nine cells. Add one success and one failure to each count pair to get its probability. Apply the same smoothing once per group for each comparator. Score the held-out rows using the unrounded training probabilities.

| Coverage | Training | Holdout |
|---|---:|---:|
| Assigned Quant sessions | 1,032 | 259 |
| Possible later items, 18 per session | 18,576 | 4,662 |
| Later items never opened | 433 | 104 |
| Opened later items missing an opening time | 54 | 19 |
| Opened later items failing the diagnostic cutoff | 3,123 | 725 |
| Eligible target responses | 14,966 | 3,814 |
| Correct among eligible targets | 7,109 | 1,735 |
| Presented skips included among eligible targets | 312 | 82 |
| Sessions contributing at least one eligible target | 915 | 237 |
| Contributing sessions by band, low / middle / high | 221 / 450 / 244 | 71 / 118 / 48 |

## Held-out score

Compute the Brier score as the mean of (predicted probability − observed correctness)² over eligible test responses, weighting each item response equally.

| Predictor | Frozen training estimate | Held-out Brier |
|---|---|---:|
| Pooled | 0.475013 | 0.248371 |
| Diagnostic band | 0.324191 / 0.433424 / 0.690872 in ascending band order | 0.233252 |
| Diagnostic band and difficulty | Nine cells above | **0.224606** |

Adding difficulty reduced Brier error by **0.008646** versus diagnostic band alone. A paired, session-clustered 95% bootstrap interval for the reduction was **0.005430 to 0.011830**. Each of 5,000 replicates sampled 237 contributing holdout sessions with replacement, retaining all their eligible responses. For reproduction, order the contributing sessions by the hash above, use Python’s `random.Random(20261129).choices` with equal weights, pool each replicate’s item-level losses, and take the 125th and 4,875th sorted reductions. The interval quantifies held-out session variation conditional on this training split and bank.

## Interpretation and limits

The source reports adult Quant participants, with 1,087 of 1,291 aged 18–24. Main-cohort selection required a starting score of 5–24 out of 27, sufficient assessment effort, completion, and arm-specific participation. The timing filter also favors sessions that finished the diagnostics before opening other items. Generalization to other age distributions, assessment workflows, proficiency extremes or newly authored questions remains unmeasured. [Aggregate age distribution](https://huggingface.co/datasets/handshake-ai-research/studentbench/blob/304c8d63c726e72b60510bba3a44454fc0726721/6_population_demographics/age_distribution_by_section.csv) · [Inclusion rules](https://huggingface.co/datasets/handshake-ai-research/studentbench/blob/304c8d63c726e72b60510bba3a44454fc0726721/include_exclude_data_criteria.md)

This analysis used aggregate response counts from the public evaluation bank to fit the table. The publisher asks users to report exposure and avoid training on evaluation data. The reported score measures prediction for held-out sessions on familiar items. The model supplies a baseline for a separate agent-only benchmark with original items and preassigned difficulty. The raw questions, individual answers, transcripts, demographics and posttests are unnecessary for running the table. A simulation using it can report synthetic outcomes. Estimating human treatment effects, delayed retention, reasoning fidelity or accuracy on a new bank would require additional evidence. [Publisher’s research-use note](https://huggingface.co/datasets/handshake-ai-research/studentbench/blob/304c8d63c726e72b60510bba3a44454fc0726721/README.md)
