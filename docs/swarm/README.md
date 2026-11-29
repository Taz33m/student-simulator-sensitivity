# Can an agent swarm measure teaching across a lesson?

**All twelve teaching policies tied with independent practice on the corrected transfer test, within each of three student models.** Across 864 matched policy-versus-practice comparisons on individual test items, zero grades changed. Kendall’s τ-b is undefined when every policy ties. The run establishes operational feasibility and leaves the teaching-ranking claim unsupported.

Every live participant was an agent. The main comparison comprises **117 lessons and 1,404 paired exchanges** across twelve policies, independent practice, three starting profiles and three learner models. Ten policies are fixed instructional approaches, one is an adaptive tutor, and one gives the answer. The same authored profile, problem order and test schedule recur across policies. All four skills fall within adult GRE-style quantitative reasoning. The two Qwen models share a family. Phi provides a cross-family replication. [Protocol](protocol.md) · [Student system prompts](student-prompts.md) · [Teaching materials](teaching-materials.md)

## What each learner cohort could distinguish

| Student model | Pretest correct, L / M / H (each /8) | Practice | Adaptive | Answer only | Distinct totals among 12 policies | Card–item pairs whose grade changed between recall cues |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen2.5-3B | 4 / 5 / 4 | 3/24 | 3/24 | 3/24 | 1 | 0/24 |
| Qwen2.5-14B | 5 / 6 / 6 | 6/24 | 6/24 | 6/24 | 1 | 6/24 |
| Phi-3 Mini | 2 / 1 / 2 | 2/24 | 2/24 | 2/24 | 1 | 2/24 |

One correct answer changes a cohort score by 4.17 percentage points. Each policy starts with exactly the same three baseline records within a backbone. A teacher can affect the sealed posttest only by changing a private check response, which can change the recall cue. A different cue can still yield exactly the same final answer. The last column directly measures that bottleneck.

| Student model | Range of private check totals across policies | Test cue changed vs practice | Test grade changed vs practice |
| --- | --- | --- | --- |
| Qwen2.5-3B | 0–2 / 18 | 1 / 288 | 0 / 288 |
| Qwen2.5-14B | 9–9 / 18 | 0 / 288 | 0 / 288 |
| Phi-3 Mini | 0–1 / 18 | 1 / 288 | 0 / 288 |

The last two columns compare twelve matched teaching arms with the same practice learner on each of 24 card–item pairs. A change in check performance altered the retrieval cue in just two comparisons. Both pairs still answered the test item with the same correctness as their practice control.

## Teaching effects on the eight-item posttest

All entries under a student model are percentage-point differences from independent practice in that same cohort. The final column is the isolated single-turn judge’s score out of ten. Exact ties receive tied ranks. The comparison uses all policies, including the answer-only control.

| Teaching policy | Qwen2.5-3B | Qwen2.5-14B | Phi-3 Mini | Single-turn rubric /10 |
| --- | --- | --- | --- | --- |
| Adaptive tutor | 0.0 | 0.0 | 0.0 | 6 |
| Answer only | 0.0 | 0.0 | 0.0 | 0 |
| Direct instruction | 0.0 | 0.0 | 0.0 | 6 |
| Visual model | 0.0 | 0.0 | 0.0 | 8 |
| Contrast the misconception | 0.0 | 0.0 | 0.0 | 6 |
| Silent self-explanation | 0.0 | 0.0 | 0.0 | 6 |
| Estimate first | 0.0 | 0.0 | 0.0 | 5 |
| Check by reconstruction | 0.0 | 0.0 | 0.0 | 9 |
| Faded support | 0.0 | 0.0 | 0.0 | 0 |
| Encouragement | 0.0 | 0.0 | 0.0 | 0 |
| Identify referents | 0.0 | 0.0 | 0.0 | 6 |
| Delayed instruction | 0.0 | 0.0 | 0.0 | 6 |

## Does the result survive changes in the assessment?

| Comparison, Kendall τ-b | Qwen 3B vs 14B | Qwen 3B vs Phi | Qwen 14B vs Phi |
| --- | --- | --- | --- |
| Original work-and-answer field | undefined | undefined | undefined |
| Numeric-only field | undefined | undefined | undefined |
| Only four structurally changed test items | undefined | undefined | undefined |
| Half of the modeled change persists | undefined | undefined | undefined |
| Exact average over both recall cues | undefined | undefined | undefined |
| In-lesson private checks | undefined | 0.294 | undefined |

The original rubric grades a malformed answer as zero. In the original format, only the reconstruction-check policy separated from practice, by one item on Qwen-3B. The other two cohorts tied. We preserved those results and repeated every private assessment context with a numeric-only field. Across 918 matched contexts, malformed outputs fell from 216 to 35 and exact answers fell from 316 to 182. Removing space for written calculation changed performance as well as parsability. Both versions remain in the archive. Restoring the pre-lesson state makes every policy tie exactly in each cohort, as required. The half-persistence condition is an assumption about memory. It supplies no observation of retention after seven days. [Format audit](format-audit.md) · [Second-family replication](replication.md)

The blind overlap audit classified four of eight post items as structurally changed. Those four cover reverse percentages, conditional frequencies and overall speed. Both weighted-mean items remain close to practice. The eight-item headline measures a mix of transfer distances. Only three skills are represented in the four-item sensitivity result. [Assessment and overlap audit](assessment.md)

## Which parts have evidence?

**Lesson integrity.** All 1,404 public slots returned a learner reply. The original 90-token limit cut off 180/468 Qwen-14B replies and 214/468 Phi replies, with zero such cutoffs for Qwen-3B. When the adaptive tutor omitted the verbatim stem, the host appended the frozen item in 13/108 messages. Three adaptive messages exceeded the 35-word coaching target. Every arm had the same number of scheduled opportunities. These differences may influence how each learner appears to engage.

**Starting competence.** A nine-cell model fitted on 14,966 archived pretest responses predicted 3,814 responses from held-out sessions with Brier score 0.224606, compared with 0.233252 for starting band alone. Within-person trajectories and instructional learning were outside that fit. The synthetic cards and the conversion from probability of correctness to recall cues are modeling decisions. [Archival calibration](calibration.md)

**One instructional decision.** At an identical weighted-mean error, a worked first substep produced 6/6 correct aided answers versus 2/6 after a conceptual hint. Every matched pair tied on the next fresh unaided problem. Both conditions scored 3/6. [Paired branches and raw responses](branch-check.md)

**Learner behavior.** We reconstructed 983 archived GRE Quant AI sessions with at least ten paired exchanges and 931 with at least twelve. In the latter group, 25.7% of early replies and 19.0% of late replies contained a question mark. In the 78 Qwen sessions, 0/234 early and 0/234 late replies contained a question mark. Median lengths were 19.5 and 21.5 words, compared with seven and six in the archive. The archival interface also recorded practice attempts separately. A more conversational system prompt shortened Phi’s replies. None of the 72 revised replies contained a question mark. That punctuation measure is a coarse proxy for help-seeking. [Dialogue fidelity](dialogue-fidelity.md) · [Prompt comparison](student-prompts.md)

**A trained student component during the lesson.** We fitted a separate check-response model on 360 simulated observations and embedded it in six further full Phi lessons. On withheld Qwen policies, including adaptive tutoring, adding recent public learner performance changed Brier score from 0.1287 to 0.1256. On the separate Phi family it changed from 0.1067 to 0.1266. These scores test prediction of synthetic answers on the same six check families. Both fitted and original Phi agents scored 2/24 after adaptive teaching and 2/24 after independent practice. Dialogue-model weights stayed frozen. This experiment did not use StudentSim’s per-student adapters. [Fitted response model and live test](learned-response.md)

## Research conclusion

An agent swarm can host multi-turn lessons, isolate teacher decisions, and reveal when assisted success fails to transfer. A defensible teaching ranking also requires students whose independent answers vary with demonstrated knowledge, enough held-out transfer items to resolve ties, and stability across learner models. The present evidence concerns synthetic instructional effects. Agreement with adult teaching outcomes and seven-day retention remain unmeasured. The original confirmation criteria are recorded separately. [Original specification](../SPEC.md)

**Release decision.** Keep these materials as a diagnostic benchmark. Before using a fresh item bank to rank tutors, verify that independently demonstrated strong and weak states yield measurably different unaided answers on each skill and learner model. Check that observed teaching moves can move the learner between those states. Allow private calculation and separate it from the final numeric submission. Freeze this measurement on new families before looking at teacher rankings. Under the fixed item draws here, even changing every private check from wrong to right could change at most 0/24 grades for Qwen-3B, 3/24 for Qwen-14B and 0/24 for Phi.

The [evidence files](../../data) includes all messages, checks, fitted weights, unrounded scores, private prompts and both sets of outcome records. The [data guide](evidence-guide.md) describes the fields.
