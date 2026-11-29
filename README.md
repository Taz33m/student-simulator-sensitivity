# Student Simulator Sensitivity

Can a change in teaching reach a simulated student's final test score? In this GRE-style quantitative reasoning pilot, twelve teaching policies each produced the same item grades as independent practice on the numeric-only transfer test. **Zero of 864 matched grades changed.** This repository contains the lesson transcripts, student system prompts, both assessment formats, and an offline replay of that result.

## Replay the experiment from saved responses

From the repository root, run this command with Python 3.8 or later. It uses the standard library and runs offline on a CPU.

```sh
python3 replay.py
```

The command grades the raw answer text and reconstructs both immediate transfer tables. To select one format, use `python3 replay.py --format numeric` or `python3 replay.py --format original`. The saved summary CSVs are available for comparison. [Replay source](replay.py) · [Measurement protocol](docs/swarm/protocol.md)

## Results

Each learner model completed 39 lessons, one per combination of three starting profiles and thirteen arms. Every lesson contained twelve teacher–student exchanges. Following the lesson, eight fresh items per profile yielded 24 transfer grades per policy and model. Four of those eight items required a structural change from the practice examples under an independent overlap audit. [Item-level audit](docs/swarm/assessment.md)

| Student model | Independent practice | Score of each of the 12 policies | Grades changed vs. practice | Grades that could flip if all checks changed from wrong to right |
| --- | ---: | ---: | ---: | ---: |
| Qwen2.5-3B | 3/24 | 3/24 | 0/288 | 0/24 |
| Qwen2.5-14B | 6/24 | 6/24 | 0/288 | 3/24 |
| Phi-3 Mini | 2/24 | 2/24 | 0/288 | 0/24 |

These are the numeric-only results. In the original format, students wrote their work before submitting a number. One Qwen-3B grade changed under the policy that asked students to check their answer by reconstructing the problem. On the same saved lesson histories, switching to the numeric-only format reduced malformed outputs from 216 to 35 across 918 private response contexts. Exact answers also fell from 316 to 182. The output format changed what the test measured. [Format audit](docs/swarm/format-audit.md)

## Where the signal disappeared

The teacher can affect the test through six private checks during the lesson. Their outcomes change the probability that the student retrieves a method on a fresh item. For each profile and item the evaluator uses a fixed draw, shared by all teaching policies, to select either full or partial recall. Both cue-conditioned responses were saved. We can therefore check whether instruction changed the selected cue and whether that change affected the grade.

Across the numeric-only comparisons, the teaching policies changed the selected cue twice. Neither switch changed the grade. The last column of the table takes the mechanism to its extremes, holding the profile, test item, draw, and saved answers fixed. Even perfect check performance had little room to affect the measured outcome. All twelve policies tied within each cohort, leaving their rank correlation undefined. [Full pilot report](docs/swarm/README.md)

A separate paired experiment shows why the distinction matters. Giving a worked first step after the same learner error raised success on the current problem from 2/6 to 6/6 compared with a conceptual hint. On the next unaided problem, both conditions scored 3/6, with every matched pair tied. [Branch prompts and responses](docs/swarm/branch-check.md)

## Materials and scope

- [Student profiles and system prompts](docs/swarm/student-prompts.md) and [teaching policies and practice items](docs/swarm/teaching-materials.md) document exactly what each role received. The [machine-readable materials](data/materials) include the frozen items, seeds and model digests.
- [Original responses](data/original) and [numeric-only responses](data/numeric) include complete synthetic lesson transcripts, raw private answers and derived score tables. The [data guide](docs/swarm/evidence-guide.md) explains the fields.
- [Calibration and attribution](docs/swarm/calibration.md) documents the aggregate baseline model fitted from Handshake AI Research's StudentBench GRE Quant pretests. Only aggregate statistics from those archived learners are included here. The source release is CC BY 4.0. [Pinned StudentBench dataset](https://huggingface.co/datasets/handshake-ai-research/studentbench/tree/304c8d63c726e72b60510bba3a44454fc0726721)
- [Trained response model](docs/swarm/learned-response.md) describes a separate experiment fitting a private-check predictor on synthetic lessons. The main dialogue agents used frozen instruction-model weights with authored profiles. Per-student fine-tuning, adult learning effects and actual seven-day retention remain open research questions.

The next test for a teaching leaderboard is whether a learner with independently demonstrated mastery reliably outperforms a matched learner who still makes the target error on **fresh unaided items**. The released items are now public and can be used to reproduce this pilot. A new ranking study needs unseen item families.
