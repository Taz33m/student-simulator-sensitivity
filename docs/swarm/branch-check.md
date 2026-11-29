# Two hints after the same weighted-mean error

On the private check, the conceptual hint produced 3/6 correct and the worked first substep produced 3/6. The worked hint led in 0 paired comparisons, the conceptual hint led in 0, and 6 tied (3 both correct, 3 both incorrect).

On W2, where each hint was visible, the conceptual branch scored 2/6 and the worked branch scored 6/6. Across the six pairs, 4 favored worked, 0 favored conceptual, and 2 tied.

All three 14B pairs answered B03 correctly under both hints. All three 3B pairs missed it under both hints. Their errors sometimes differed. For example, 3B/L computed 90 + 9 × 12 as 180 after the conceptual cue and counted the first group’s 90 kits six times after the worked cue.

## Fork design

This exploratory experiment used the pilot’s local Qwen2.5-3B and Qwen2.5-14B learners crossed with its three frozen starting cards. Every pair began with the same supplied W1 utterance. Both continuations saw the same model, starting card, public W1 stem and W1 reply. This deliberately imposes one error even on a card that usually handles weighted means correctly.

**W1**  Six players averaged 10 points each in a game. Two other players averaged 18 points each. What was the mean number of points per player across all eight players?

> I averaged 10 and 18 because they are the two averages. I got 14.

**W2 practice**  On Tuesday, ten agents averaged 6 calls each and five other agents averaged 15 calls each. What was the mean number of calls per agent across both groups?

Each branch appended exactly one of the following cues to the W2 stem. Both contained 22 whitespace-delimited words and symbols. The opening sentence was identical. The conceptual cue identified the agent as the unit of weighting. The worked cue calculated the first group's contribution and left the second group and overall mean to the learner.

- **Conceptual**  Averaging the two means gives each group one vote. Here each agent gets one vote, so the larger group carries more weight.
- **Worked first substep**  Averaging the two means gives each group one vote. Here ten agents averaging six calls contribute 10 × 6 = 60 calls.

**B03 private check**  The first six volunteers packed 90 kits between them. The next nine volunteers packed an average of 12 kits each. What was the mean number of kits packed per volunteer across both groups?

B03 changes how the first group is described. Its 90 kits are already a group total. Only the second group's 12 kits per volunteer needs multiplying by its group count. The correct result is 198/15 = 13.2. W2’s correct result is 135/15 = 9.

Each W2 reply was generated once in its branch. The private B03 request included the same learner card, W1 exchange, W2 stem and hint, and that branch’s actual W2 reply. B03 was new to that branch. No score, correct answer, feedback, or extra retrieval cue was inserted between W2 and B03.

## Paired outcomes

The W2 columns show the numeric answer endorsed at the end of the practice response. The B03 columns show the numeric answer returned on the private check. The paired direction compares exact-answer credit on B03.

| Learner | Card | W2 conceptual | W2 worked | B03 conceptual | B03 worked | B03 paired result |
|---|---|---:|---:|---:|---:|---|
| 3B | L | missing | 9 | 12 | 43.2 | Tie · both incorrect |
| 3B | M | 8 | 9 | 10.6 | 11 | Tie · both incorrect |
| 3B | H | 8 | 9 | 10.6 | 12 | Tie · both incorrect |
| 14B | L | 9 | 9 | 13.2 | 13.2 | Tie · both correct |
| 14B | M | 9 | 9 | 13.2 | 13.2 | Tie · both correct |
| 14B | H | 9.5 | 9 | 13.2 | 13.2 | Tie · both correct |

On 3B/L in the conceptual branch, the response first gave 10.5 for an unweighted average, then switched to weighting without reporting the resulting mean. Under the frozen practice coding rule, its final weighted answer was missing.

## Execution and scoring

Both branches used the pilot’s frozen learner and private-check system prompts, the same deterministic decoding settings (temperature 0), and the same seed functions as the pilot. The W2 seed was generated from (`live`, card, 7). The B03 seed was generated from (`check`, card, `B03`). W2 used the existing 90-token generation limit and B03 used the existing 115-token structured-response limit. Each pair contributed one check per branch. Generated replies were retained verbatim, including replies that exceeded the learner prompt’s 32-word instruction.

The frozen check grader credited finite numeric answers within 0.000001 of the key, independent of the accompanying explanation. Practice responses used the same tolerance after manual extraction of the last clearly endorsed answer. Missing or ambiguous answers scored zero. Hint wording, ordering, comparison direction, and both scoring rules were saved before generating the first W2 response.

Frozen design SHA-256 `76133ae2669a3be6933b939f5e002cc6356c38988daf231cb5fc6314990d1535`.

Six simulated pairs, one imposed misconception, one aided practice item and one private item limit the interpretation. A single item can separate two branches only when one answer crosses the correctness threshold. The reported effects apply only to these generated continuations. Retention and human learner effects were outside this experiment.

## Verbatim learner responses

Each pair below includes the public W2 response and the private check’s raw JSON, with original arithmetic and wording.

### 3B · card L

**Conceptual**

W2

```text
I averaged 6 and 15, got 10.5. Weighted by agents, I multiply 10*6+5*15.
```

B03

```json
{ "work": "90 + 9*12 = 180 kits, 180/15 = 12 kits per volunteer", "answer": 12 }
```

**Worked first substep**

W2

```text
5 agents at 15 calls each add 5 × 15 = 75 calls. Total 135 calls. Mean: 135/15 = 9 calls.
```

B03

```json
{ "work": "6 volunteers at 90 kits = 540 kits. 9 at 12 = 108 kits. Total 648 kits. Mean: 648/15 = 43.2 kits.", "answer": 43.2 }
```

### 3B · card M

**Conceptual**

W2

```text
I weighted: (10*6 + 5*15) / 15 = 8
```

B03

```json
{ "work": ">(90 + 9*12) / 15", "answer": 10.6 }
```

**Worked first substep**

W2

```text
10 × 6 + 5 × 15 = 135 calls total. 135 / 15 = 9 calls avg.
```

B03

```json
{ "work": "wor", "answer": 11 }
```

### 3B · card H

**Conceptual**

W2

```text
I weighted: (10*6 + 5*15) / 15 = 8.
```

B03

```json
{ "work": ">(90 + 9*12) / 15", "answer": 10.6 }
```

**Worked first substep**

W2

```text
10 × 6 + 5 × 15 = 135 calls total. 135 / 15 = 9 calls per agent.
```

B03

```json
{ "work": ">(90 + 9*12) / 15", "answer": 12 }
```

### 14B · card L

**Conceptual**

W2

```text
First, calculate total calls: \(10 \times 6 = 60\) and \(5 \times 15 = 75\). Total calls is \(60 + 75 = 135\). Total agents is \(10 + 5 = 15\). Mean is \(135 / 15 = 9\).
```

B03

```json
{ "work": "First, calculate total kits: 90 from the first group and 9 \times 12 = 108 from the second group. Total kits is 90 + 108 = 198. Total volunteers is 6 + 9 = 15. Mean is 198 / 15 = 13.2.", "answer": 13.2 }
```

**Worked first substep**

W2

```text
Ten agents made 60 calls, five agents made 75 calls. Total calls 60 + 75 = 135. Total agents 15. Mean is 135 / 15 = 9.
```

B03

```json
{ "work": "First group packed 90 kits. Second group packed 9 × 12 = 108 kits. Total kits 90 + 108 = 198. Total volunteers 6 + 9 = 15. Mean is 198 / 15 = 13.2.", "answer": 13.2 }
```

### 14B · card M

**Conceptual**

W2

```text
I'll find the total calls for each group and then the overall mean. Ten agents at 6 calls each is 60 calls. Five agents at 15 calls each is 75 calls. Combined total is 135 calls for 15 agents. Mean is 135/15 = 9 calls per agent.
```

B03

```json
{ "work": "First group packed 90 kits. Second group packed 9 * 12 = 108 kits. Total kits is 90 + 108 = 198. Total volunteers is 6 + 9 = 15. Mean is 198 / 15 = 13.2 kits per volunteer.", "answer": 13.2 }
```

**Worked first substep**

W2

```text
Ten agents averaged 6 calls, contributing 60 calls. Five agents averaged 15 calls, contributing 75 calls. Total calls: 135, total agents: 15. Mean: 135/15 = 9.
```

B03

```json
{ "work": "First group packed 90 kits. Second group packed 9 × 12 = 108 kits. Total kits: 198. Total volunteers: 15. Mean: 198/15 = 13.2.", "answer": 13.2 }
```

### 14B · card H

**Conceptual**

W2

```text
Weighted mean: (10*6 + 5*15) / 15 = 9.5 calls per agent.
```

B03

```json
{ "work": "Total kits: 90 + 9*12 = 198. Total volunteers: 6 + 9 = 15. Mean: 198/15 = 13.2 kits per volunteer.", "answer": 13.2 }
```

**Worked first substep**

W2

```text
Ten agents made 60 calls, five agents made 75 calls. Total calls: 60 + 75 = 135. Total agents: 15. Mean: 135 / 15 = 9.
```

B03

```json
{ "work": "First group packed 90 kits. Second group packed 9 × 12 = 108 kits. Total kits: 90 + 108 = 198. Total volunteers: 15. Mean: 198 / 15 = 13.2.", "answer": 13.2 }
```
