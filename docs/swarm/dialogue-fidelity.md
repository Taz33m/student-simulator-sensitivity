# Do the simulated students converse like the archival learners?

**931 of 1,139 archival GRE Quant sessions (81.7%) reached 12 paired chat exchanges.** In those sessions, 25.7% of replies in slots 1–3 contained a question mark, falling to 19.0% in slots 10–12. Median reply length fell from seven words to six.

| Source | Sessions | Slots 1–3 with `?` | Median words | Slots 10–12 with `?` | Median words |
| --- | ---: | ---: | ---: | ---: | ---: |
| Archival human students with AI tutors | 931 | 717/2,793 (25.7%) | 7 | 530/2,793 (19.0%) | 6 |
| Swarm, all completed arms pooled | 78 | 0/234 (0.0%) | 19.5 | 0/234 (0.0%) | 21.5 |
| ↳ Adaptive tutor | 6 | 0/18 (0.0%) | 18.5 | 0/18 (0.0%) | 32 |
| ↳ Independent practice | 6 | 0/18 (0.0%) | 15 | 0/18 (0.0%) | 20 |
| ↳ Answer-only | 6 | 0/18 (0.0%) | 8.5 | 0/18 (0.0%) | 12.5 |

Across both windows, none of the 468 generated replies contained a question mark. The median generated reply was 12.5 words longer than its archival counterpart early and 15.5 words longer late. The pooled swarm row contains 39 Qwen2.5-3B and 39 Qwen2.5-14B sessions. The three named rows are subsets of the pooled row.

## Counting rules and coverage

Use every distinct session under `1_main_leaderboard_data/gre_quant/ai_arm_*/task_id_*/` in *StudentBench* by Curtis Northcutt, Inaara Hasmani, Kevin Feng, Trevor Khangi, Andreas Plesner and Jonas Mueller (Handshake AI Research), revision `304c8d63c726e72b60510bba3a44454fc0726721` (CC BY 4.0). Each of the 1,139 AI-arm sessions has one canonical `student_ai_tutor_interaction_trajectory.csv`. The Quant main cohort also contains 91 control and 61 human-tutor sessions outside this denominator. This report is an aggregate analysis of the released data. [Dataset and attribution](https://huggingface.co/datasets/handshake-ai-research/studentbench/blob/304c8d63c726e72b60510bba3a44454fc0726721/README.md) · [License](https://creativecommons.org/licenses/by/4.0/)

Retain only nonblank `ai_tutor_message` and `student_message` text. Read numeric `trajectory_position` in ascending order, breaking ties by original CSV row order. The publisher defines this field as causal order. All retained positions were valid and unique within session. Drop other events before merging consecutive messages by the same role with a space. Count each teacher run immediately followed by a student run as one paired exchange. Drop a leading student run or trailing teacher run from pairing. [Field dictionary](https://huggingface.co/datasets/handshake-ai-research/studentbench/blob/304c8d63c726e72b60510bba3a44454fc0726721/field_dictionary.csv)

Of 179,077 raw rows, 75,286 were other event types, 392 were blank tutor messages, and zero were blank student messages. The remaining 69,410 tutor and 33,989 student messages included 34,681 and 369 same-role continuations, respectively. There were 16 leading student runs and 1,125 trailing tutor runs. This left 33,604 paired exchanges. All 1,139 sessions were processed. **983 (86.3%) reached 10 exchanges**, including the 931 that reached 12. The 156 sessions below 10 and the 52 with exactly 10–11 were excluded from both behavioral windows.

For each eligible session, use the student runs in slots 1–3 and 10–12, including exactly three replies in each window. For the first measure, count a reply once if it contains at least one literal ASCII question mark and divide that count by all replies in the window. For the second, split each reply on whitespace and take the median count across all replies in the window, averaging the two central values for an even total. Each session has equal weight. The selected measures and windows were fixed before calculating the counts.

For the swarm, use the public `student` field for each of the 12 distinct numbered lesson slots in the local development logs. Require nonblank teacher and student text in every slot. Skip the six private checks and the pre/post assessments. All 78 planned lessons qualified. Each of the 13 arms used the same three starting profiles with both model sizes. [Swarm protocol](protocol.md)

## What the comparison can establish

A question mark measures punctuation. It may occur in a quotation or expression of uncertainty, and a learner can request help without using it. Whitespace counts treat mathematical notation and ordinary language alike. Archival students could volunteer chat or submit answers through a separate practice interface. The release also selected sessions for participation and completion. The swarm supplies a problem every exchange and elicits a short generated response. Differences in format, tutoring policy and model behavior prevent attribution of a gap to the learner system prompt alone. These measures do not establish reasoning fidelity or predict gains in human learners. [Archival inclusion criteria](https://huggingface.co/datasets/handshake-ai-research/studentbench/blob/304c8d63c726e72b60510bba3a44454fc0726721/include_exclude_data_criteria.md) · [Swarm lesson design](protocol.md)
