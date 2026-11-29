# Assessment response-format audit

29 November 2026

Across 918 paired assessment calls, a numeric answer was recoverable in **682 original responses** and **872 numeric-only responses**. A total of 216 of 216 original parse failures reached the original output limit. The rerun produced 11 explicit nulls and 35 parse failures.

## Matched comparisons

Each cell reads original → numeric-only. Numeric, explicit null, and parse failure partition each row. A length stop is counted separately and can overlap any category.

| Assessment context | Calls per format | Numeric | Explicit null | Parse failure | Hit token limit |
|---|---:|---:|---:|---:|---:|
| Pretest | 72 | 49 → 72 | 0 → 0 | 23 → 0 | 23 → 2 |
| Posttest cue | 144 | 68 → 136 | 0 → 2 | 76 → 6 | 77 → 6 |
| Lesson check | 702 | 565 → 664 | 20 → 9 | 117 → 29 | 128 → 31 |
| **All contexts** | 918 | 682 → 872 | 20 → 11 | 216 → 35 | 228 → 39 |

| Learner | Calls per format | Numeric | Explicit null | Parse failure | Hit token limit |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-3B | 306 | 250 → 297 | 11 → 9 | 45 → 0 | 46 → 0 |
| Qwen2.5-14B | 306 | 189 → 304 | 2 → 2 | 115 → 0 | 126 → 0 |
| Phi-3 Mini | 306 | 243 → 271 | 7 → 0 | 56 → 35 | 56 → 39 |

The 144 posttest calls cover both recall cues for each item, model and starting card. Selection of one cue for a particular lesson arm takes place during scoring. These counts describe the assessment renderer.

## What changed

The original assessment requested a short work field followed by a numeric answer, with a 115-token output limit. The rerun appended the following instruction to each original assessment system message and constrained output to a single JSON field accepting a number or null. The new output limit was 40 tokens.

> Submit your final numeric answer in the requested units, or null if stuck. Use only the answer field.

Every pretest and posttest call used the original model, card, item stem, recall cue, seed and temperature. Each private check used the original public teacher and learner turns through its designated checkpoint after exchange 4, 8, or 12, followed by the same check stem. No private assessment answer or scoring key entered those prompts. A single fresh response was requested per context, including contexts that had already produced a valid answer.

The pilot’s exact-answer rule credited finite answers within 0.000001 of the key. A JSON answer explicitly set to null was counted separately from malformed or incomplete output. Both received zero credit under the existing grader. Verification matched all 1,404 public lesson turns across 117 sessions and all 12 single-turn judge files to their originals.

Among the 671 assessment contexts with a finite number in both formats, the numerical value changed in 419, and its correctness changed in 165. Across all 918 raw assessment contexts, exact answers fell from 316 to 182. This count pools private checks, pretest items and both posttest cues. Removing the written-work field and changing the output cap changes the task presented to the learner model. Both measurement formats are retained.
