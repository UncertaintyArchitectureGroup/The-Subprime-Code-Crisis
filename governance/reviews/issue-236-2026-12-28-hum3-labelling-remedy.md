# Issue #236 (step 4): HUM-3 remedy, the two labelling reports and the task text (2026-12-28)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 4. This file is part of the [labelling record](issue-236-2026-12-28-hum3-labelling.md), which compares the two reports and says what follows from them. It holds, for HUM-3 (the two remedy parts with rows), the report of labeller A (`claude-sonnet-5-6`) and that of labeller B (`claude-opus-5-6`) as each session returned them, and the task text. No line of a report was changed. The labels here are each labeller's own; the matrix holds the current ones. File paths that begin with `/tmp/` are those of the labellers' working copies, which held copies made by script and not the repository.

# Labeller A (`claude-sonnet-5-6`)

# HUM-3 direction labelling, remedy parts 3.1 and 3.2 (commit 6a3cace300be30f365f4cc51dcc3a5706f107001)

Role: strength-rater, direction labelling, read-only. Nothing was edited, committed or posted. My model is claude-sonnet-5-6, not the rows' author (claude-fable-5-2).

One convention applies to every contrary row. The rules do not define where `Weakens` ends and `Contradicts` begins. I used `Weakens` throughout, following the remedy record's wording "weakens the remedy tested".

## 1. Tables

### Matrix 1, HUM-3 remedy: AI tools

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2024-03 | HUM-3 remedy: AI tools | Weakens | — | Closure time (neighbour "closure time") rose from 5 h 52 min to 8 h 20 min after the tool was introduced (p < 0.001; brief, *Directly observed findings*). The exposure is the deployment of CodeReviewBot (Qodo PR Agent), with 73.8% of its comments resolved; that share is a level without a comparison. The brief does not place the setting in the population ("the paper does not say whether the reviewed code was written with AI assistance"), but a contrary result keeps its place. One project fell, and the pooled estimate against the prediction sets that subgroup aside. |
| P-2026-07 | HUM-3 remedy: AI tools | Weakens | — | The named neighbour "alarm volume removed with recall": hybrid LLM filtering removes most false alarms (LLM4PFA FPR_R 0.94 to 0.98), but recall is 0.65 to 0.88, and §5.1.1 says "recall remains below the enterprise-expected threshold of 90%". The record names no level, so the source's own level applies, and a guarding quantity worse than it makes the neighbour count against. The exposure is the LLM triage itself, evaluated on 433 labelled alarms (Tables 1 to 4). The brief does not state that the code was AI-assisted, which does not remove a contrary result. |
| P-2026-08 | HUM-3 remedy: AI tools | Weakens | — | The named neighbour "agreement of an automated reviewer with human recommendations": ChatGPT matched 45 of 447 human comments (10%), or 103 (23%) with partial matches (§4). The record names no threshold, and the source reads the result as inadequate (the reviewer "should not be considered as a valid alternative to them nor as a mean to save code review time"), so it counts against. The exposure is measured as the tool's output on that neighbour. The reviewed changes are "ordinary merged PRs", not placed as AI-assisted, which does not remove a contrary result. |
| P-2026-12 | HUM-3 remedy: AI tools | Weakens | — | The neighbour "closure time": the 90th-percentile cycle time of substantively reviewed PRs stayed "around 73 hours in 2026, above its ∼63-hour pre-ramp level" (Suppl. C-D, p. 15; descriptive, untested). The exposure is measured as automated AI review, which "increased from ∼19% to ∼84%" of PRs (§IV-C, p. 9). The setting is inside (engineers with AI coding tools; 30.2% of PRs labelled AI). The all-PR fall from its peak has no stated level before the exposure, so I do not read it as a gain. |
| P-2026-17 | HUM-3 remedy: AI tools | Weakens | — | The named neighbour "detection of seeded defects in a document": inspectors without ChatGPT scored "about 8% higher" F1 than with it (§4.2). No test or interval of the contrast is recorded; overlap of the two group intervals is not by itself a test, so the point estimate gives the direction. ChatGPT access is the assigned condition of a crossover. The setting (BSc students, game requirements not stated to be AI-drafted) is not placed in the population, which does not remove a contrary result. |
| P-2026-31 | HUM-3 remedy: AI tools | Weakens | — | The neighbour "closure time": Copilot-reviewed bot PRs merged later than PRs not reviewed by Copilot (hazard ratio 0.785, p < .05; Table 5, p. 17), and Copilot use is measured per PR and per maintainer. Human PRs merged sooner (1.042, p < .01). That gain alone would be `outside-population`, since contributors' AI use is not observed, so it does not make the row `mixed-results`. The 1.157 of Table 6 is a main effect in a model with an interaction, not a pooled estimate. |
| P-2026-33 | HUM-3 remedy: AI tools | Consistent | neighbour, ALT-6b | The neighbour "closure time": RADAR-handled diffs against human-reviewed diffs, median review wall time 35% lower and time to close reduced (the printed "over 330%" cannot be read as a size; Table 6, p. 10; untested, so the point estimate gives the direction). The exposure is measured (535,290 diffs reviewed by RADAR), and the setting is inside (agentic-AI growth; RQ3 concerns AI-generated changes). Intake time with later understanding or detection is not measured. ALT-6b predicts the same shorter elapsed time where work is displaced, and approved diffs can get a deferred post-land review. |
| P-2026-37 | HUM-3 remedy: AI tools | Not informative | outside-population | Time to merge and two review phases favour GPT-assisted PRs (adjusted coefficient −0.4921, Table 2; 1 vs 3 h and 3 vs 24 h, Table 3), on the neighbour "closure time" and related elapsed times. The exposure is measured from conversation text, pooled over contributors and reviewers, and 3.6 keeps the row in this part. The brief says "The study does not say which side used GPT. It is therefore neither a study of AI-written code arriving at reviewers nor a study of a tool given to reviewers." So the condition "receivers of AI-assisted output who are given an AI tool for their own role" is not stated, and the result is favourable. |
| P-2026-41 | HUM-3 remedy: AI tools | Not informative | null-imprecise | With the ChatGPT review (ACR) against manual review, identification of injected issues showed no detected difference (coefficient −0.004, SE 0.351; Table IV), and neither did time (§III-C, p. 8). These are the neighbours "accuracy or time in a laboratory judgement task", with assigned exposure, and no size is registered. The large gain under CCR comes from a review written by the authors, which is not an AI tool. The setting is not placed (no program described as AI-produced), but `null-imprecise` comes first in the order. |
| P-2026-42 | HUM-3 remedy: AI tools | Weakens | — | In the randomised Experiment 1, time on the review page (intake time, part of the direct outcome) rose 6.7% (p ≪ .001; Table 4, p. 9; the text gives 5.5%, p = .029), with AI patches visible against none. Experiment 2 (patches collapsed) detected no difference. The exposure is assigned. The brief does not state that the reviewed changes were AI-assisted, which does not remove a contrary result; higher acceptance with later models is a tool-to-tool comparison over successive periods and would not stand alone. |

### Matrix 2, HUM-3 remedy: AI-written prose

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-13 | HUM-3 remedy: AI-written prose | Not informative | null-imprecise | A benefit is read against "no comment": accuracy showed no detected difference (p > 0.1, no estimate; §6.2, p. 7), on the neighbour "accuracy ... in a laboratory judgement task". Comments were assigned by design, the comment is prose, and the postcondition it describes is LLM-generated, so the setting is inside. Longer response times and lower accuracy with under-specified comments are costs, which give no direction in this part. The move is not reported separately for incorrect postconditions, and no size is registered. |
| P-2026-39 | HUM-3 remedy: AI-written prose | Weakens | — | Comprehension score 90.2% against 65.0% (p < 0.001) and answer time 2.8 against 3.6 s (p = 0.011; §6.1, p. 9), on the neighbours "accuracy or time in a laboratory judgement task". No condition lacks an AI explanation, so by 3.2 an advantage over the source's comparator (chat explainer) is read as a benefit, with no detected later loss; it does not show a benefit over having none. The exposure is the assigned Ivie explanations on Copilot-generated code, inside the population. A benefit is against "no benefit is predicted". |
| P-2026-40 | HUM-3 remedy: AI-written prose | Weakens | — | Correct answers 84.7% with COMCAT comments against 71.4% with original human comments (p < 0.001, d = 0.40; §5.1, Table 5), on the neighbour "accuracy ... in a laboratory judgement task". The human-comment condition is one without an AI-written representation, so this is a benefit; the plain ChatGPT comparison is between two AI representations and is not. Comment source was randomised per question. Nothing says the code was AI-written, so the setting is outside, but a contrary result keeps its place. |

## 2. Results considered

"Against" and "for" below are relative to the part's prediction.

### P-2024-03
Remedy tested: an AI tool for the receiving role (AI reviewer). Exposure: "The tool is Qodo PR Agent, deployed as 'CodeReviewBot'". Setting: "Beko, one company"; "the paper does not say whether the reviewed code was written with AI assistance".
- Closure time, neighbour "closure time"; before vs after; *Directly observed findings*; p < 0.001; against.
- Closure time by project (same neighbour); before vs after; §IV-C.3; per-project p-values exist but are not printed in the brief; two up, one down; set aside by the pooled result.
- 73.8% of automated comments resolved, neighbour "comment resolution"; no comparison; no test; no direction (level).
- Human comments per PR 0.31 to 0.28, not a named neighbour; before vs after; §IV-C.4; not significant; no direction.
- Survey usefulness and drawbacks, not a named neighbour; no comparison; no direction.

### P-2026-07
Remedy tested: an AI tool for the receiving role (alarm triage). Exposure: "an automated triage step removed almost all false static-analysis alarms". Setting: "Tencent's advertising and marketing services business line"; AI assistance in the code is not stated.
- Alarm volume removed with recall, hybrid techniques (named neighbour); against the labelled alarm set and the source's 90% level; §5.1.1, Tables 2 to 4; no test; volume removed for, recall below level, neighbour counts against.
- The same for standalone prompting (FPR_R 0.24 to 0.72); recall not in the brief; no direction added.
- Learning-based baselines; not the remedy's comparison; not used.
- Machine time 2.1 to 109.5 s per alarm vs an interview estimate of 10 to 20 minutes; not a measured comparison of receivers' time; §4.2; no test; for on its face, but the setting is not placed.
- Claimed fall in reviewer time from about 10 to 3 minutes; no method (§5.1.1); no direction.

### P-2026-08
Remedy tested: an AI tool for the receiving role (LLM reviewer). Exposure: "Automated reviewer: ChatGPT-4 Turbo". Setting: "the reviewed changes are ordinary merged PRs".
- Match with human comments, 10% and 23% (named neighbour); against the human recommendations; §4; no test; against (the source reads it as inadequate).
- Fuller context, 10% to 4% and 23% to 6% (same neighbour); §4.2; no test; no improvement.
- Meaningful additional comments, 115 of 269; not a named neighbour; no direction.
- Targeted prompts (§5); not a named neighbour with a rate; no direction.
- Time or cost saving: not measured (the authors' expectation only).

### P-2026-12
Remedy tested: an AI tool for the receiving role (automated AI review), not separated from the AI authoring rollout. Exposure: "automated AI review 'increased from ∼19% to ∼84%'". Setting: "It gives its engineers commercial AI coding tools".
- 90th-percentile cycle time, substantive-review PRs, neighbour "closure time"; 2026 vs pre-ramp; Suppl. C-D, p. 15; no uncertainty; against.
- 90th-percentile cycle time, all merged PRs: peak near 66 h, then lower; no level before the exposure in the brief; no uncertainty; no direction.
- AI-labelled vs other PRs, total cycle time +0.154 (+0.202 after mandate), review lead +0.140, pickup +0.112 (Tables IV, VI); significant; longer. The contrast is AI authorship, not the review tool, so the label does not rest on it.
- Average review time, Table I: +0.111* with a developer's adoption, −0.029 after the mandate; the contrast is authoring AI; not used.
- Human comments, rounds, coverage, merge, reverts, follow-up fixes, load per reviewer, review coverage: not named neighbours and not measures of intake time, understanding or detection; no direction.

### P-2026-17
Remedy tested: an AI tool for the receiving role (inspection with ChatGPT). Exposure: "group 1 without ChatGPT, group 2 with ChatGPT; period 2: reversed". Setting: "34 BSc students in Computer Engineering".
- Detection F1, neighbour "detection of seeded defects in a document"; with vs without; §4.2; group intervals overlap, no printed test of the contrast; against.
- Duration, neighbour "accuracy or time in a laboratory judgement task"; §4.1; no credible difference; no direction.
- Classification F1 (same neighbour, accuracy); §4.3; no difference; no direction.
- Smaller between-period gain of the ChatGPT-first group (§4.2); the same contrast as the treatment effect per the brief; no interval; not counted separately.

### P-2026-31
Remedy tested: an AI tool for the receiving role (Copilot Reviewer). Exposure: "A maintainer is classified as treated once 'Copilot Reviewer' appears in a maintainer's PR review process." Setting: "Contributors' own use of AI is not observed".
- Time to merge, human PRs (neighbour "closure time"); Copilot-reviewed vs not; Table 5; 1.042, p < .01; for.
- Time to merge, bot PRs (same); Table 5; 0.785, p < .05; against.
- Time to merge, all PRs, 1.157 with interaction 0.971 (Table 6); significant; main effect for, weakening with size; not pooled.
- PRs reviewed, comments per PR, PR counts and sizes (Tables 2 to 4, 7): not named neighbours; no direction.

### P-2026-33
Remedy tested: an AI tool for the receiving role, combined with automated checks; the source does not separate them. Exposure: "RADAR reviewed diffs 535,290". Setting: "agentic AI responsible for over 80% of that growth"; RQ3 concerns "AI-generated code changes".
- Median time to close (neighbour "closure time"); RADAR vs human-reviewed; Table 6, p. 10; no test; for.
- Median review wall time (closure or elapsed time); same; no test; for.
- Revert and PI rates, one third and one fiftieth; RADAR-reviewed vs non-RADAR; Table 4; Fisher's exact test; lower; not a named neighbour, and a selected-against-unselected contrast.
- Approve and pass rates (Table 5); no earlier values; no direction.
- Share of diffs reviewed within 24 h, about 85% to 68% (Figure 1d); year over year, not a contrast of RADAR; not a named neighbour; not used.

### P-2026-37
Remedy tested: AI assistance in the review conversation, by reviewers or contributors. Exposure: PRs in which developers "actively engage with GPT in conversational exchanges". Setting: public GitHub PRs; "The study does not say which side used GPT."
- Adjusted time to merge (neighbour "closure time"); assisted vs matched; Table 2, p. 15; p = 4.88e−11; for.
- Median time to merge, about 9 vs 23 h; §4.1; untested; for.
- Time to first response, 1 vs 3 h; Table 3, p. 17; reported significant; for.
- Waiting before change, 3 vs 24 h; Table 3; reported significant; for.
- Last review to acceptance, 1 vs 1 h; Table 3; no difference; no direction.
- Task shares and objections: not neighbours.

### P-2026-41
Remedy tested: an AI tool for the receiving role (ready-made ChatGPT review). Exposure: "a review generated by 'ChatGPT Plus (i.e., GPT-4)' is provided". Setting: "no program is described as produced with AI".
- Injected issues identified (neighbour "accuracy"); ACR vs manual; Table IV, p. 8; not significant; no direction.
- Total time (neighbour "time"); ACR vs manual; §III-C, p. 8; not significant; means 56 vs 42 min; no direction.
- Time writing and time on code; Figure 6; untested, slightly lower medians for ACR; a tested analysis of time exists, so these do not count as favourable.
- CCR identification (4.710, p < 0.001) and CCR time: CCR is "not a tool"; not used.
- Issues and sentences reported (higher with ACR), lines commented, distinct lines, severity, confidence: not named neighbours.

### P-2026-42
Remedy tested: an AI tool in the review step (AI fixes for reviewers' comments, applied by authors). The brief also links it to verification returned to the author. Exposure: "a 'No AI patches control' condition with a 'GPT-4o AI suggestions' test condition". Setting: "whether the reviewed changes were themselves written with AI is not stated".
- TimeSpent, Experiment 1 (intake time); patches vs none; Table 4; +6.7%, p ≪ .001; against.
- TimeInReview, Experiment 1; +5.5%, p = .029; waiting and review mixed; against.
- WallClock, Experiment 1 (neighbour "closure time"); +3.0%, p = .095; no direction.
- Experiment 2: TimeInReview, TimeSpent, WallClock; p = .86, .66, .67; no direction.
- Trial acceptance rates, Experiment 1 vs 2; p = .75 and .56; no direction.
- Rollout acceptance, 10.53% to 16.13% to 19.75% (related to "comment resolution"; acceptance of the tool's own output); successive periods; Table 5; significant; higher; tool against tool, setting not placed.
- "No regression" in rollouts (no values); offline exact match on 206 items (not a named neighbour); longer review with more suggestions (no numbers). No direction added.

### P-2026-13
Kind: the receiver was given "a function and associated docstring, postcondition assertion, and (optionally) a natural-language comment describing the assertion". The brief records that the description "names no operation, other than the participant reading, that decides whether what the comment says holds". By 3.4 this is prose that cannot be checked. Remedy tested: AI-written prose. Exposure: comment conditions set by design. Setting: the postcondition was written by "An LLM".
- Accuracy, any comment vs none (neighbour "accuracy"); §6.2; p > 0.1; no direction.
- Accuracy, exact vs none; §6.2; p > 0.1; no direction.
- Accuracy, under-specified vs exact; p = 0.037; two AI representations; not a benefit or a cost against none.
- Accuracy, under-specified vs none, 54.3% vs 62.7%; untested; a cost.
- Response time, 105.3 to 114.5 vs 94.3 (neighbour "time"); condition as a whole p = 0.022, pairs untested; a cost.
- Comment condition by correctness, "did not differ" (§6.2); untested statement; not a clean measure of the move; no direction.
- Confidence: not a named neighbour.

### P-2026-39
Kind: "short language-model explanations next to it: labels under expressions, and notes in the right margin", "typically one or two sentences long". The brief records no operation of the test, so by 3.4 it is prose. Remedy tested: AI-written prose (delivery form). Exposure: assigned tool. Setting: "Copilot generated code in both conditions".
- Comprehension score, 90.2% vs 65.0% (neighbour "accuracy"); Ivie vs chat; §6.1; p < 0.001; benefit, against.
- Answer time, 2.8 vs 3.6 s (neighbour "time"); §6.1; p = 0.011; benefit, against.
- Gaze on code, 3.36 vs 4.13 min (bears on the move, but the comparator has an AI representation and gaze on the explanations is not reported); §6.2; p = 0.14; no direction.
- Error states 0 vs 4 (untested) and parameter distances (2 of 4 significant; Appendix C); further gains, with doubtful printed values.
- Self-reported understanding, load and preference: not named neighbours.

### P-2026-40
Kind: the tool "prompts ChatGPT-3.5 with a template for that type and the whole file as context. Comments go on the line above the code." Participants "were unable to test or run their code". By 3.4 this is prose. Remedy tested: AI-written prose. Exposure: comment source "random per question". Setting: "nothing says that any of it was written by AI".
- Correct answers overall, 84.7% vs 71.4% (neighbour "accuracy"); vs human comments; §5.1, Table 5; p < 0.001; benefit, against.
- Short answer, code writing, debugging vs human; p < 0.001, < 0.001, 0.041; benefit, against.
- By population: students show no detected difference in code writing and debugging (Table 5); no direction.
- Vs plain ChatGPT, overall and by task (all significant): between two AI representations; not a benefit.
- Time (§6.1): no difference against either; no direction.
- Preferences and comment density: not named neighbours.

## 3. Favours / does not favour / no result

- P-2024-03: does not favour (longer closure time).
- P-2026-07: does not favour (the two-quantity neighbour is below the source's recall level; the volume removed alone would favour).
- P-2026-08: does not favour (low agreement, read by the source as inadequate).
- P-2026-12: does not favour (longer cycle time for substantively reviewed PRs, untested).
- P-2026-17: does not favour (lower detection F1; duration gives no result).
- P-2026-31: both directions (human PRs favour, bot PRs do not).
- P-2026-33: favours (shorter elapsed times).
- P-2026-37: favours (shorter elapsed times).
- P-2026-41: no result (non-detections on identification and time).
- P-2026-42: does not favour (Experiment 1); Experiment 2 gives no result.
- P-2026-13: no result on a benefit or on the move; the costs count against the remedy as a practice and give no direction for this part.
- P-2026-39: does not favour "no benefit is predicted" (a benefit over the chat comparator).
- P-2026-40: does not favour (a benefit over human comments).

## 4. Hard pairs

- **P-2024-03.** Considered `mixed-results` because of the one project that fell. The pooled-estimate rule decided it. The human-comment count is not a named neighbour.
- **P-2026-07.** Considered `outside-population`, reading the 94 to 98% removal as the result. The two-quantity rule decided it: recall below the source's 90% makes the neighbour count against. The rule does not say whether it applies to a level with no contrast test, or to a source where only some configurations report recall.
- **P-2026-12.** Considered `no-exposure` (no contrast isolates the review tool; the brief lists "anything about a remedy" among what the source does not establish) and `mixed-results` (the all-PR fall from the peak). Decided by treating the rise in automated review as the exposure, as P-2024-03's before and after is treated, and by the lack of a level before the exposure for all PRs. The substantive-review subset is selected by the routing itself. This is the least secure contrary row.
- **P-2026-17.** Considered `null-imprecise`. The brief says the group intervals overlap; the abstract says "negatively affects". The rules say overlap is not a test, and no interval of the contrast is recorded. If the model's interval of the effect counts as a tested contrast that includes zero, the label would be `null-imprecise`.
- **P-2026-31.** Considered `mixed-results`. The rule that a favourable result which would be `Not informative` on its own does not make the row mixed decided it. Its effect here is that a detected gain and a detected loss in one table give `Weakens`. The bot PRs are mostly rule-based.
- **P-2026-33.** Considered `neighbour` alone. The record does not say which rivals predict a gain on an elapsed-time neighbour. I read ALT-6b's "work is displaced" as predicting it. ALT-1 predicts adequacy, not a gain. The strongest alternative in the brief, selection of low-risk diffs, is not a rival the record names for this part. Tool or model improvement over time does not apply to the RADAR against human-reviewed contrast as printed. I did not treat reverts and PIs as the outcome's "detection".
- **P-2026-37.** Considered `Consistent` (`neighbour`, `ALT-6b`) and `no-exposure`. The record keeps the row in this part, so the exposure counts as measured. The record does not say how to place a setting where AI assistance appears in the conversation but not in the reviewed output as such.
- **P-2026-41.** Considered `outside-population` (from the CCR gain or the figure-read time medians). CCR is not an AI tool, and both contrasts of ACR are non-detections. The higher count of reported issues is not a named neighbour; if it were read as accuracy, the label would change.
- **P-2026-42.** Considered `Contradicts` (direct intake time, randomised, detected, reversed) and `mixed-results` (rollout acceptance). `Weakens` follows the convention above and the unplaced setting.
- **P-2026-13.** Considered `Weakens`, which would need a measured move. Accepted incorrect postconditions are not reported by comment condition.
- **P-2026-39.** Considered `Not informative`, since both arms had AI prose. The text of 3.2 requires the benefit reading. `Contradicts` was also possible.
- **P-2026-40.** Considered `outside-population`, which applies only to favourable results. A benefit is unfavourable to this part's prediction. `Contradicts` was also possible.
- **"Tool or model improvement over time"** blocks no row in the tables.

## 5. What I could see of earlier judgments

No place states a label, direction or reason code of these rows. These places could lean a reader, and none decided a label:

- P-2026-33 and P-2026-42, *Facts for the E3 cap*: "the cap applies". This caps the strength of both sources' rows.
- P-2026-31, *Repository interpretation*: "Two things move in opposite directions and both are kept here."
- P-2026-41, *Repository interpretation*: "The detection result is imprecise", and that the study is "a test near HUM-3's fourth remedy".
- P-2026-37, *Repository interpretation*: "neither a study of AI-written code arriving at reviewers nor a study of a tool given to reviewers". I quote it as the description of the setting.
- P-2026-13, *Independent review*: the brief "already gave directions and strengths of matrix rows" (no values shown).
- P-2026-42, screening comparison: the quoted "Relationship" field on remedies 3, 4 and 5.
- The record, 2026-12-28 entry on the word "laboratory": it names P-2026-13 and P-2026-40, with a passage removed.
- The record, 3.6: it assigns the rows to parts and describes P-2026-33.

The background copied into my session concerned repository planning and publication, not these rows. Several briefs name claude-sonnet-5-6, my model, as independent reviewer of the brief. I recall nothing of those sessions.

## 6. Unclear, missing or contradictory

1. `Weakens` and `Contradicts` are not told apart for causal parts.
2. It is not said what "placed" requires for "receivers of AI-assisted output": AI authorship of the artifact stated, or AI use merely present in the setting. I required the brief to state it or show it for the setting.
3. The rule on a favourable result that would be `Not informative` alone lets an unplaced gain drop out beside an unplaced loss (P-2026-31). That follows the text, and it is strict.
4. "Overlap of two group intervals is not by itself a test" leaves open what to do when the source claims an effect and prints no contrast interval (P-2026-17).
5. The two-quantity neighbour rule does not say whether "accuracy or time in a laboratory judgement task" is one. I read it as two gain measures, not a gain and a guard.
6. For a prose part, the record does not say whether "any comment against none", pooled over kinds that assert an error and kinds that do not, can measure the move.
7. The record does not say whether a tool whose output goes to the author (P-2026-42), or is used by either side (P-2026-37), is "for the receiving role". 3.6 places both in 3.1.
8. No conflict between the task text and the record or rules was found.

## 7. What I read

All in /tmp/lab236r3-remedy-a:

- **In full:** `.claude/agents/strength-rater.md`, `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the `evidence/SOURCES.md` extract, the pre-registration record, and all 13 briefs from first line to last.
- **In part:** `governance/hypothesis-evaluation.md`. I read "Compare explanations", "Evidence matrix", "Consistent and Not informative" and "Coherence line", plus a keyword search for "weakens" and "contradicts". The rest is unread.
- **Not read:** `governance/templates.md`. The handoff file is not in the directory. The validator-pitfalls skill was supplied with my session.

## 8. Model ID

claude-sonnet-5-6

# Labeller B (`claude-opus-5-6`)

# Direction labelling, HUM-3 remedy parts 3.1 and 3.2 (labeller B)

I worked only in `/tmp/lab236r3-remedy-b`. All paths below are relative to that directory. Brief locators are the ones the brief gives, plus brief line numbers where useful. "The record" is `governance/reviews/issue-177-2026-12-17-hum3-preregistration.md`. "The rules" are *Consistent and Not informative* in `governance/hypothesis-evaluation.md`.

**Record fields I rely on, quoted**
- Exposure, 3.1: "an AI tool for the receiving role."
- Population, 3.1: "receivers of AI-assisted output who are given an AI tool for their own role."
- Prediction, 3.1: "intake time improves without lower later understanding or detection."
- Falsifier, 3.1: "no durable gain sufficient to justify total effort, or a loss in understanding or detection."
- Outcome: "direct, intake time together with later understanding or detection, and total effort. Neighbours: accuracy or time in a laboratory judgement task; agreement of an automated reviewer with human recommendations; comment resolution; closure time; alarm volume removed with recall; detection of seeded defects in a document."
- Rivals: "ALT-6b (the remedy's cost exceeds its benefit, or the work is displaced); ALT-1 (the unchanged workflow is already adequate); tool or model improvement over time."
- Prediction, 3.2: "verification moves onto the representation; no benefit is predicted."
- Falsifier, 3.2: "a demonstrated benefit from the representation; or the move measured and found reversed, or found absent with a precision that excludes a meaningful move (no size is registered, so a mere non-detection of the move is not a direction)."

---

## 1. Tables

### Matrix 1: part 3.1

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2024-03 | HUM-3 remedy: AI tools | Weakens | — | The label rests on mean pull-request closure time before versus after the AI review tool was introduced: 5 h 52 min to 8 h 20 min, p < 0.001 (brief, *Directly observed findings*; §IV-C). This is the named neighbour "closure time", and the direction is against "intake time improves". The exposure is measured: a deployed LLM review bot, with 1,568 of 4,335 PRs created after adoption. The setting is not placed in the population ("the paper does not say whether the reviewed code was written with AI assistance"), but a result against the prediction keeps its direction. The pooled rise sets aside the one faster project (6h06m to 3h07m), and the 73.8% of comments resolved is a level without a reference. |
| P-2026-07 | HUM-3 remedy: AI tools | Weakens | — | The label rests on the share of false alarms removed together with recall on true bugs (Tables 2–4; §5.1.1), which is the named neighbour "alarm volume removed with recall". The rules read these two quantities as one result. The best technique removes 94–98% of false alarms, but its recall is 0.75–0.88, and the source itself says that "recall remains below the enterprise-expected threshold of 90%", so the guarding quantity is worse than the level the source requires. The exposure counts as measured, because the tool's output is evaluated on a neighbour the record names. The brief does not say that the analysed code was AI-assisted, so the setting is not placed; a contrary result stays. |
| P-2026-08 | HUM-3 remedy: AI tools | Weakens | — | The label rests on how often ChatGPT-4 Turbo reproduced human reviewers' recommendations on the same changes: 45 of 447 matched (10%), 103 of 447 matched or partly matched (23%) (§4). This is the named neighbour "agreement of an automated reviewer with human recommendations". The record names no threshold, and the source itself reads the rate as inadequate: automated review "should not be considered as a valid alternative to them nor as a mean to save code review time". The exposure counts as measured, because the reviewer's output is evaluated on that neighbour. The setting is not in the population ("the reviewed changes are ordinary merged PRs"), which does not remove a contrary result. |
| P-2026-12 | HUM-3 remedy: AI tools | Weakens | — | Hard pair. The label rests on the 90th-percentile cycle time of merged PRs with substantive human review: "around 73 hours in 2026, above its ∼63-hour pre-ramp level" (Suppl. C-D, p. 15; Figure 12). This is the named neighbour "closure time", compared over the period in which automated AI review rose from about 19% to about 84% of PRs. The exposure is therefore measured as a monthly coverage share (§IV-C, p. 9; Figure 6). No test or interval is reported, so the point estimate gives the direction, which is against the prediction. The setting is inside the population: the share of AI-authored PRs reaches about 90% and an AI reviewer is in use. That mandate, tools, review bots and trend "move together" is confounding, which is a matter of strength and not of this label. |
| P-2026-17 | HUM-3 remedy: AI tools | Weakens | — | The label rests on macro-F1 for finding smells in requirements documents, without ChatGPT versus with it: the group without it scored "about 8% higher F1 -scores on average" (§4.2). This is the named neighbour "detection of seeded defects in a document". Only the overlap of the two groups' 95% credibility intervals is reported, which the rules say "is not by itself a test", so the point estimate gives the direction, and the abstract itself calls the effect negative. The exposure is assigned: inspectors with or without ChatGPT. The setting is students inspecting two short game specifications that are not described as AI-assisted output, so it lies outside the population, but a contrary result stays. Duration showed no difference and gives no direction. |
| P-2026-31 | HUM-3 remedy: AI tools | Weakens | — | The label rests on time to merge for bot-authored PRs reviewed by Copilot Reviewer versus PRs not reviewed by it: coefficient −0.242 (SE 0.078), hazard ratio 0.785, p < .05, that is, slower (Table 5, p. 17). This is the named neighbour "closure time", detected against the prediction. The exposure is measured: an AI reviewer that appears in a maintainer's review process. Human-authored PRs merged sooner (hazard ratio 1.042), but the setting is not placed ("Contributors' own use of AI is not observed"), so that result alone would be Not informative, and by the rules it does not make the row mixed-results. |
| P-2026-33 | HUM-3 remedy: AI tools | Consistent | neighbour, ALT-6b | The label rests on median time to close and median review wall time, RADAR-handled versus human-reviewed diffs: "over 330% lower" (not interpretable as a size, but the direction is lower) and 35% lower (Table 6; §4.3). `neighbour` applies because this is the named neighbour "closure time" and not intake time with later understanding or detection. No test is reported, so the point estimate gives the direction, which is favourable. The exposure is measured (535,290 RADAR-reviewed diffs), and the setting is inside the population: the research question concerns "review latency for AI-generated code changes". ALT-6b ("the work is displaced") predicts the same result, because human diffs can land "with a deferred post-land human review", and whether those reviews took place and what RADAR costs are not measured. The rival "tool or model improvement over time" is not counted as blocking (see Hard pairs). |
| P-2026-37 | HUM-3 remedy: AI tools | Not informative | no-exposure | The source's result is favourable: time to merge with versus without GPT assistance recorded in the PR, adjusted coefficient −0.4921 (SE 0.0745), medians about 9 versus 23 hours (Table 2; §4.1). It is on the named neighbour "closure time". But the exposure recorded is GPT use by contributors or reviewers, and "results are not split by who used GPT"; the brief says the study is not "a study of a tool given to reviewers". The registered exposure, a tool for the receiving role, is therefore not measured. `outside-population` would also fit (the brief: not "a study of AI-written code arriving at reviewers"), but `no-exposure` comes first in the order. |
| P-2026-41 | HUM-3 remedy: AI tools | Not informative | null-imprecise | The label rests on identification of injected issues with a ready-made ChatGPT review versus none: coefficient −0.004 (SE 0.351), derived odds ratio 1.00, 0.50 to 1.98 (Table IV, p. 8). Total time was also reported as not significant (§III-C). Both are the named neighbour "accuracy or time in a laboratory judgement task". The exposure is assigned to the reviewer. No difference is detected and no size is registered, so neither result has a direction. The setting (no program "described as produced with AI") would also fit `outside-population`, which comes later in the order. |
| P-2026-42 | HUM-3 remedy: AI tools | Weakens | — | The label rests on reviewers' time on the review page with AI patches visible to them versus no patches, in a randomised trial: +6.7%, p ≪ .001 in Table 4, or +5.5%, p = .029 in the text (Experiment 1, p. 9). This is active intake time itself, one element of the record's direct outcome, although it is not measured together with later understanding or detection. Time in review rose as well (+5.5%, p = .029). The exposure is assigned. The direction is against "intake time improves", and the non-detections of Experiment 2 do not remove it. The brief says that whether the reviewed changes "were themselves written with AI is not stated", so the setting is not placed; a contrary result stays. |

### Matrix 2: part 3.2

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-13 | HUM-3 remedy: AI-written prose | Not informative | null-imprecise | The label rests on accuracy in judging a postcondition with an LLM-written comment versus no comment: no significant improvement, p > 0.1, no estimate or interval (§6.2, p. 7). This is the named neighbour "accuracy or time in a laboratory judgement task", so no benefit is demonstrated. The move is not detected either: accuracy by comment condition is not given separately for incorrect postconditions, and the paper says only that the effects "did not differ between correct and incorrect postconditions". Longer response times are a cost, which 3.2 says gives no direction. The exposure is set by design, the setting is inside the population (LLM-written postconditions), and no size is registered. |
| P-2026-39 | HUM-3 remedy: AI-written prose | Weakens | — | The label rests on correct answers in a yes/no comprehension quiz after using Ivie's explanations versus the chat baseline: 90.2% versus 65.0%, F = 23.6, p < 0.001 (§6.1, p. 9); answers were also faster (2.8 versus 3.6 s, p = 0.011). This is the named neighbour "accuracy or time in a laboratory judgement task". No condition lacks an AI-written explanation, so 3.2 reads the advantage over the source's own baseline as a benefit; it does not show a benefit over having none. No loss in later understanding or detection is detected, so the benefit stands against "no benefit is predicted". The exposure is assigned, and the setting is inside the population ("Copilot generated code in both conditions"). Gaze on the code did not differ detectably (p = 0.14), so the move gives no direction. |
| P-2026-40 | HUM-3 remedy: AI-written prose | Weakens | — | The label rests on correct answers about code with COMCAT's AI-written comments versus the original human comments: 84.7% versus 71.4%, p < 0.001, d = 0.40 (§5.1; Table 5). I read this as the named neighbour "accuracy or time in a laboratory judgement task". The human-comment arm is a condition without an AI-written representation, so 3.2 reads the gain as a benefit, and no loss in later understanding or detection is detected. The exposure is assigned at random per question. The population is not met ("nothing says that any of it was written by AI"), but a contrary result stays. Plain ChatGPT comments did not gain over human ones (68.4% versus 71.4%, untested); that is a cost or no gain, which gives no direction. |

---

## 2. Results considered (steps 1 to 3)

"ND" means a non-detection, which has no direction.

**P-2024-03.** Remedy tested: an AI tool for the receiving role (LLM reviewer).
1. Closure time (neighbour). Before versus after: 5h52m to 8h20m. §IV-C, abstract. Tested, p < 0.001. Against.
2. Closure time by project: 2h48m to 4h38m; 6h06m to 3h07m; 20h22m to 30h51m. §IV-C.3. The original has p-values, which the brief does not give. Against, favourable, against. The favourable one is set aside by the pooled result.
3. Comment resolution (neighbour): 73.8% of the tool's comments resolved. Abstract. A level without a reference. No direction.
4. Human comments per PR: 0.31 to 0.28. §IV-C.4. Not a named neighbour. ND.
- Exposure measured: "closure time before versus after tool introduction".
- Setting not placed: "the paper does not say whether the reviewed code was written with AI assistance".

**P-2026-07.** Remedy tested: an AI tool that filters alarms for the person who receives them.
1. Alarm volume removed with recall (neighbour, one result). LLM4PFA: 0.98 / 0.94 / 0.98 / 0.95 removed, recall 0.75 / 0.88 / 0.79 / 0.86. LLM4SA: 0.84–0.96 removed, recall 0.65–0.86. Tables 2–4; §5.1.1. No test. Recall is below the firm's 90%. Against.
2. Standalone prompting removes 0.24–0.72 of false alarms (accuracy as low as 0.40 for basic prompting). Weaker on volume; its recall is not in the brief. No separate direction read.
3. Machine time of 2.1–109.5 s per alarm against an interview estimate of 10–20 minutes. Table 4; §4.2. "It is not a measured labour comparison." Not an outcome result.
4. Claim that explanations cut reviewer time from about 10 to about 3 minutes. §5.1.1. "no method is described". Not a measured result.
- Exposure measured through its output on the named neighbour.
- Setting not placed: "Tencent's advertising and marketing services business line". Nothing in the brief says that the code was AI-assisted.

**P-2026-08.** Remedy tested: an automated reviewer (AI tool for the receiving role).
1. Agreement with human recommendations (neighbour): 10% matched, 23% matched or partly matched. §4. No test, no registered threshold. The source reads it as inadequate. Against.
2. Agreement with fuller context: 10% to 4%, and 23% to 6%. §4.2. A comparison of two prompts. Against, not relied on.
3. 115 of 269 extra comments judged meaningful (42.8%). §4.1, Table 3. Not a named neighbour. A level.
- Exposure measured through its output on the named neighbour.
- Setting outside: "the reviewed changes are ordinary merged PRs".

**P-2026-12.** Remedy present in the source: automated AI review. The source does not set out to test it.
1. Closure time (neighbour), 90th percentile, merged PRs with substantive review: peak about 114 h, about 73 h in 2026 versus about 63 h before the ramp. Suppl. C-D, p. 15; Figure 12. No test. Against.
2. Closure time, 90th percentile, all merged PRs: peak near 66 h, then receded in early 2026. Same place. No pre-ramp level is given, and the source says the recovery "comes from a change in which PRs go through review". No comparison of more against less exposure. No direction.
3. Total cycle time, AI-labelled versus other PRs: +0.154 pooled, +0.202 post-mandate, both p < 0.001. Table IV. Tested. Longer, but the contrast is AI authorship, not the reviewer's tool; it concerns another part.
4. Review lead and pickup, AI-labelled versus other PRs: +0.181 and +0.139 post-mandate, p < 0.001. Table VI. Same contrast as line 3.
5. Average review time per developer: +0.111 (p < 0.05) with own AI adoption, −0.029 without a mark in the months after the mandate. Table I. The first is the author's or reviewer's own adoption, not a tool for the receiving role. The second is ND.
6. Coverage: automated review about 19% to 84%; any human review 89% to 68%; substantive review about 39% to 21%. §IV-C, p. 9. This is the exposure and its displacement, not a named neighbour.
- Exposure measured: automated AI review "increased from ∼19% to ∼84%".
- Setting inside: "The share of AI-authored PRs climbs from near zero to ∼90%". By the code this counts any AI-attribution label.

**P-2026-17.** Remedy tested: an AI tool for the inspector.
1. Detection of seeded defects in a document (neighbour), F1: about 8% higher without ChatGPT. §4.2. Group intervals overlap; no test or interval for the contrast. Against by point estimate.
2. Time in the task (neighbour): means close. §4.1; the abstract reports no significant effect. ND.
3. Classifying correctly detected smells: "virtually no effect". §4.3. ND.
4. Smaller gain between periods for the ChatGPT-first group (6–7% versus 12%). §4.2. No interval. Would be against. Not relied on: the brief says it is the same contrast as the treatment effect and depends on model terms that are not shown.
- Exposure measured: with and without ChatGPT, by period.
- Setting outside: "34 BSc students", with short game specifications. "any effect of LLM-drafted requirements" is listed as not established.

**P-2026-31.** Remedy tested: an AI tool for the receiving role (Copilot Reviewer).
1. Closure time (neighbour), human PRs reviewed by Copilot: 0.041 (0.011), hazard ratio 1.042, p < .01. Table 5. Favourable.
2. Closure time, bot PRs reviewed by Copilot: −0.242 (0.078), hazard ratio 0.785, p < .05. Table 5. Against.
3. Closure time, Copilot main effect in the size model: 0.146 (0.012), hazard ratio 1.157; interaction with additions −0.030 (0.005). Table 6. Favourable at mean size. By the rules it is not a pooled estimate.
4. PRs reviewed per maintainer about +10%, review comments per PR about +14%. Table 2, p < 0.01. Counts of load, not intake time and not comment resolution. Not a named neighbour.
5. PR size and PR counts by author type (Tables 3, 4, 7). Not a named neighbour.
- Exposure measured: treated "once 'Copilot Reviewer' appears in a maintainer's PR review process".
- Setting not placed: "We do not observe or classify the extent to which individual contributors use AI assistance."

**P-2026-33.** Remedy tested: automated review and landing, which 3.6 places in the AI-tool part. The source does not separate the automated checks from the AI reviewer.
1. Closure time (neighbour), median, RADAR versus human-reviewed: "over 330% reduction". Table 6. No test. Favourable in direction, not interpretable in size.
2. Median review wall time (waiting and review): 35% lower. Table 6. No test. Favourable.
3. Reverts at one third and production incidents at one fiftieth of the non-RADAR rate. Table 4, Fisher p-values. Escaped defects, selected against unselected diffs. Favourable, not relied on.
4. Approve rate 60.31% and verification pass rate 26.31%. Table 5. No earlier value. No comparison.
5. Share of diffs reviewed within 24 hours falling (read off as about 85% to 68%). Figure 1d. Time to a first review, year over year, not linked to RADAR; the exposure is not measured in either year. Not counted.
- Exposure measured: "RADAR reviewed diffs 535,290".
- Setting inside: RQ3 concerns "end-to-end review latency for AI-generated code changes".

**P-2026-37.** Remedy tested: GPT assistance in the PR conversation, by either side.
1. Closure time (neighbour), adjusted: −0.4921 (0.0745), p = 4.88e−11. Table 2. Favourable.
2. Median time to merge: about 9 versus 23 h. §4.1. No test reported. Favourable.
3. Time to first response: 1 versus 3 h. Table 3. Reported as significant. Favourable; a phase of closure time.
4. Back-and-forth before the last review: 3 versus 24 h. Table 3. Reported as significant. Favourable; a phase of closure time.
5. Last review to acceptance: 1 h in both. Table 3. ND.
- Exposure not measured for the receiving role: "The study does not say which side used GPT."
- Setting not placed: "neither a study of AI-written code arriving at reviewers nor a study of a tool given to reviewers".

**P-2026-41.** Remedy tested: an AI tool for the receiving role (ready-made ChatGPT review).
1. Accuracy in a laboratory judgement task (neighbour): injected issues identified, ACR versus MCR, −0.004 (0.351). Table IV. ND.
2. Time in the task (neighbour): mean 56 versus 42 minutes, median 42 versus 37. §III-C. "none … plays a statistically significant role", values not printed. ND.
3. Injected issues with the complete review (CCR): 4.710 (0.792), p < 0.001. Table IV. Not a tool's output: "a review written by the authors". Not counted for this exposure.
4. Reported issues per review: +4.269 (1.331), p < 0.01. Table III. Includes the tool's own comments. Not a named neighbour.
5. Share of the tool's comments kept: 89%. §I. Acceptance of a tool's own output. No direction.
6. Lines commented on, confidence: ND. Distinct lines 371 versus 484: no test. Severity ratings: the pair is not tested. None is a named neighbour.
- Exposure measured: assigned treatments MCR, ACR and CCR.
- Setting outside: "no program is described as produced with AI".

**P-2026-42.** Remedy tested: an AI tool in review that writes a patch for the reviewer's comment. Experiment 2 also bears on verification returned to the author.
1. Active intake time (element of the direct outcome), Experiment 1: +6.7%, p ≪ .001 (Table 4), or +5.5%, p = .029 (text). Against.
2. Time in review, Experiment 1: +5.5%, p = .029. Table 4. Waiting plus work, an elapsed-time measure close to "closure time". Against.
3. Closure time (neighbour), WallClock, Experiment 1: +3.0%, p = .095. ND.
4. Experiment 2, patches collapsed for reviewers: +0.42% (p = .86), +1.24% (p = .66), +0.26% (p = .67). ND.
5. Patches applied per actionable comment (comment resolution, the tool's own output): 10.71% versus 10.53%, p = .75; then 16.13% and 19.75% with newer models, p ≪ .001. Table 5. Compares versions of the tool in successive periods. Favourable at most, and Not informative on its own.
6. Longer reviews when more suggestions are shown, and "no regression" in the rollouts: stated without values. Not counted.
- Exposure measured: "'No AI patches control' condition with a 'GPT-4o AI suggestions' test condition".
- Setting not placed: whether the reviewed changes "were themselves written with AI is not stated".

**P-2026-13.** Remedy tested: an AI-written comment.
- *Kind, by 3.4.* The brief quotes "(optionally) a natural-language comment describing the assertion". It says that the description of what participants were given "names no operation, other than the participant reading, that decides whether what the comment says holds", and that none of the example comments "gives an input with its expected output". The direct translation into an `assert` belongs to the definitions and is not said to have been run or given. Result: prose that cannot be checked, so part 3.2.
1. Benefit, accuracy (neighbour): any comment, exact ones included, versus none. p > 0.1, no estimate. §6.2, p. 7. ND.
2. Accuracy, under-specified versus none: 54.3% versus 62.7%, no test. §6.2. A cost. No direction in this part.
3. Accuracy, under-specified versus exact: lower, p = 0.037, OR 0.58. §6.2. A difference between two AI-written representations. Not a benefit; to be named on the card.
4. Response time (neighbour): 105.3–114.5 with comments versus 94.3 without. Condition as a whole p = 0.022, no pair tested. §6.2. A cost. No direction.
5. Move, acceptance of an incorrect postcondition when the comment asserts it: not reported by condition. In words only, the effects "did not differ between correct and incorrect postconditions". §6.2. Not detected, no statistic. ND.
6. Move, less time on the artifact with time on the comment: not measured separately.
7. Confidence, under-specified versus none: 4.25 versus 3.99, p = 0.005. Not a named neighbour.
- Exposure set by design: five comment conditions.
- Setting inside: the postconditions were written by an LLM.

**P-2026-39.** Remedy tested: AI-written explanations placed beside AI-generated code.
- *Kind, by 3.4.* The brief describes "short language-model explanations next to it: labels under expressions, and notes in the right margin for blocks", "typically one or two sentences long". No operation that decides what they state is recorded. 3.4 keeps prose as prose "also where it is placed beside the code that it describes or points to it". Result: prose that cannot be checked, so part 3.2.
1. Benefit, quiz accuracy (neighbour): 90.2% versus 65.0%, F = 23.6, p < 0.001. §6.1. A benefit over the source's comparator. Against.
2. Benefit, time per quiz answer (neighbour): 2.8 versus 3.6 s, p = 0.011. §6.1. Against.
3. Move, gaze on the code: 3.36 versus 4.13 minutes, F = 4.25, p = 0.14. §6.2. ND. Gaze on the explanations was logged but not reported, and no condition lacks an AI-written explanation.
4. Error states 0 versus 4, no test (§6.1). Two of four parameter settings closer to target, p = 0.004 and 0.003; two ND (Appendix C). Gains on task results, in the same direction as lines 1 and 2, not relied on.
5. Task load, preference and self-rated understanding: favour Ivie. Not named neighbours.
- Exposure assigned: Ivie or the baseline.
- Setting inside: "Copilot generated code in both conditions".

**P-2026-40.** Remedy tested: AI-written comments.
- *Kind, by 3.4.* The brief describes comments of four types (function, variable, snippet functionality, branch) on "the line above the code", with inline comments limited to 30 words. Participants "were unable to test or run their code", and no operation that decides what a comment states is recorded. Result: prose that cannot be checked. 3.6 says the same: "By the test of 3.4 they are prose."
1. Benefit, accuracy versus human comments: overall 84.7% versus 71.4%, p < 0.001, d = 0.40; short answer 84.9% versus 71.3%, p < 0.001; code writing 85.9% versus 67.2%, p < 0.001; debugging 82.8% versus 75.8%, p = 0.041. §5.1–5.2; Table 5. A benefit. Against.
2. Students alone: code writing p = 0.14, debugging p = 0.39. Table 5. ND.
3. COMCAT versus plain ChatGPT: 84.7% versus 68.4%, p < 0.001. Table 5. Between two AI-written representations. Not a benefit; to be named on the card.
4. Plain ChatGPT versus human comments: 68.4% versus 71.4%, no test. §5.1. No gain, or a cost. No direction.
5. Time: p = 0.15 versus human, p = 0.83 versus ChatGPT, no values. §6.1. ND.
6. Move: not measured. "whether readers checked a comment against the code" is listed under *Not measured*.
7. Preferences (study 3): not a named neighbour.
- Exposure assigned: comment source, random per question.
- Setting not placed: "nothing says that any of it was written by AI".

---

## 3. Favours / does not favour / no result

- P-2024-03: does not favour. Closure time rose.
- P-2026-07: does not favour. Alarms fell, but recall is below the level the source requires.
- P-2026-08: does not favour. Agreement is low and the source reads it as inadequate.
- P-2026-12: does not favour. Closure time of substantively reviewed PRs is above its earlier level.
- P-2026-17: does not favour. Detection was lower with the tool.
- P-2026-31: does not favour, by the result counted (bot PRs slower). The result on human PRs goes the other way.
- P-2026-33: favours. Closure time is lower.
- P-2026-37: favours. Closure time is lower.
- P-2026-41: does not favour. No difference was detected in accuracy or time.
- P-2026-42: does not favour. Reviewer time rose.
- P-2026-13: favours the half "no benefit is predicted" (no gain detected, longer times). No result for the half "verification moves onto the representation".
- P-2026-39: does not favour. A benefit was found.
- P-2026-40: does not favour. A benefit was found.

---

## 4. Hard pairs

No pair is left out of the tables. For all three pairs of matrix 2 the brief says what the representation consists of, and P-2026-39 has a condition that the source itself calls the baseline, so no sentence of the record defers a row to the maintainer.

- **P-2026-12 (least certain label).** I considered `other-part` and `no-measure`.
  - For `Weakens`: the rules count a contrary result where the source "measures the pre-registered exposure in at least one of the conditions compared", and say that how well the exposure is measured "is a matter of strength". Closure time is a named neighbour, coverage by automated AI review is measured for both periods, and the predicted response is reversed. I read the before/after comparison of P-2024-03 the same way.
  - Against it: the earlier period is not the record's comparator ("the unchanged AI-assisted workflow"), because AI authorship and volume rose with the AI reviewer. The brief also says that the source establishes nothing about "a remedy".
  - Open: whether a contrary result needs a contrast that isolates the exposure, or the registered comparator. If it does, the label is `Not informative` (`other-part`).
- **P-2026-31.** I considered `mixed-results`: both directions are detected on closure time. The sentence "A favourable result that would leave a row `Not informative` on its own does not make the row `mixed-results`" decided it, because contributors' AI use is not observed. If the setting were held to be inside the population, the row would be `mixed-results`.
- **P-2026-33.**
  - *Rival without an ID.* "tool or model improvement over time" could predict the result as §3 describes it (change "as RADAR coverage increases"), but not as Table 6 prints it (RADAR versus human-reviewed diffs). I rest on Table 6, so I do not count it as blocking. The model is not specified, so this stays open.
  - *ALT-1.* "the unchanged workflow is already adequate" does not say that RADAR-handled diffs close sooner, so I left it out. A reader who takes it to cover low-risk diffs that close quickly anyway would add it. That selection is the most obvious other explanation, and the record names no rival for it.
  - *Population.* RADAR replaces the reviewer for some diffs. Whether the receiver is then "given an AI tool for their own role" is settled only by 3.6, which places the row here.
- **P-2026-37.** I considered `outside-population`. What decided it is that the recorded exposure is use by either side. 3.6 says that the row "pools use by reviewers and by contributors and stays a row of the first part", which places the row but does not say that pooled use measures the exposure. If it does, the code is `outside-population`; the direction is `Not informative` either way.
- **P-2026-17.** I considered `null-imprecise`, because the intervals overlap. The brief says that they are the uncertainty "around these averages", which makes them group intervals; the rules say that overlap of these is not a test, and the source does not report the contrast as no difference.
- **P-2026-41.** I considered `Weakens`, because the authors say reviewers "do not save time" and mean times are higher. The rules make both results non-detections, and no size is registered.
- **P-2026-42.** I considered `no-exposure`, because the tool also serves the author, who applies the patch. In Experiment 1 the patches were in the reviewer's view and could be approved by the reviewer, so the exposure is in the receiving role.
- **P-2026-07.** I considered `mixed-results`. The two-quantity rule settles it, because the source names 90%.
- **P-2026-13.** I considered `mixed-results`, for no gain together with a cost in time and possibly in accuracy. 3.2 says a cost gives no direction, so only the non-detections remain. Whether the sentence that effects "did not differ" is a measure of the move is open; the code is the same either way.
- **P-2026-39.** Open is that both conditions hold AI-written prose. The clause of 3.2 for that case decides it. The quiz answers mostly repeat the explanations' wording, which I treat as a matter of strength.
- **P-2026-40.** Three points are open:
  - whether short-answer, code-writing and debugging questions are a "judgement task", which the record says it does not define. If they are not, and the result is not read as understanding either, the code would be `no-measure`;
  - whether human comments are "a condition without an AI-written representation". By the words they are;
  - the two AI-written arms differ against human comments. 3.2 gives the plain ChatGPT arm no direction, so the row is not mixed.

---

## 5. What I could see of earlier judgments

I used none of these for a label.

- Record, line 115 (3.6): a row "that reads `Weakens` or `Contradicts` leaves its matrix only in the change that labels it in the other part". This lets one infer that some of the thirteen rows may have read so.
- Record, line 56: the entry was written "after the rows had been labelled in two rounds". Lines 126 and 129 (3.7) say that a rule makes the prose prediction "easier to weaken" and that one sentence "gives no label in the prose part".
- Record, 3.2, *The comparison* (line 74): the clauses fit the designs of P-2026-13, P-2026-39 and P-2026-40 closely, so the author's readings can partly be guessed.
- `evidence/primary/2026-he-enterprise-2x-mandate.md`, line 1478: a dated entry "names this source's remedy row". Lines 1405–1406: the source does not establish "anything about a remedy".
- `evidence/primary/2024-tufano-deep-learning-code-reviews.md`, lines 262–268: "a test near HUM-3's fourth remedy", and the remains of a sentence that sorted its results.
- `evidence/primary/2025-maddila-ai-assisted-fixes-review-comments.md`, line 419: the screening field "Bears on part 3 remedies 3 and 4 …".
- Strength, not direction: the Meta briefs (`2025-maddila-…`, line 383; `2026-meta-radar-low-risk-code-review.md`, line 424) and *Caps* in `governance/hypothesis-evaluation.md` say that the E3 cap applies to P-2026-33 and P-2026-42.
- The background given to me with the task says nothing about how these rows were labelled or rated.

**Model overlap to weigh.** I am not the model that wrote the rows. But `claude-opus-5-6`, my model, filed the split entry, wrote the two later entries of 2026-12-28 in the record, and is named as a primary agent of the briefs of P-2026-12, P-2026-13, P-2026-37, P-2026-39, P-2026-40, P-2026-41 and P-2026-42. I have no memory of that work.

---

## 6. Unclear, missing or contradictory

1. The rules give no criterion for `Weakens` against `Contradicts`. I used `Weakens` throughout, because the record's own falsifiers say "weakens".
2. The contrary-result rule asks only that the exposure is measured in one of the conditions compared. It does not say whether the registered comparator must be met, or whether the contrast must isolate the exposure (P-2026-12).
3. The rules do not say whether an exposure pooled with another one is "not measured" or "measured poorly" (P-2026-37).
4. The population condition "receivers of AI-assisted output" is met by few sources. With the sentence on favourable results that are `Not informative` on their own, almost no favourable result in matrix 1 can count or make a row mixed, while contrary ones do. That is what the rules say, but it drives P-2026-31.
5. The record does not say what each rival predicts for each neighbour. ALT-1 is a statement about the need for the remedy, not a prediction for closure time. The third rival has no ID.
6. Selection of easy cases is not a named rival, although it is the main other explanation for P-2026-33.
7. "judgement task" is left undefined by the record (P-2026-39, P-2026-40, P-2026-41).
8. The direct outcome joins intake time, later understanding or detection, and total effort. The rules do not say whether one element alone is the outcome or a neighbour (P-2026-42). It does not change that label.
9. The falsifier of 3.1, "no durable gain sufficient to justify total effort", reads as if a missing gain counted against the remedy. The rules make a non-detection without a registered size carry no direction. I followed the rules (P-2026-41).
10. Rules or record against task text: no conflict found.

---

## 7. What I read

- **In full:** `.claude/agents/strength-rater.md`; `.claude/skills/validator-pitfalls/SKILL.md`; `AGENTS.md`; `DOCTRINE.md`; `GLOSSARY.md`; `evidence/README.md`; `evidence/SOURCES.md` (extract); the record; and all thirteen briefs under `evidence/primary/`.
- **`governance/hypothesis-evaluation.md`:** *Compare explanations*, *Test harms and remedies symmetrically*, *Judge evidence by fit and independence* with the verdict vocabulary, *Evidence matrix*, *Consistent and Not informative*, *Coherence line*, *Source strength rubric* and *Derived verdicts*. Not read: the opening and *Start with a thesis*, *Inventory the whole node*, *Compare outcomes*, *Direction and certainty*, *Occurrence parts*, *Mechanism, test type and system links*, *Node output*, *Integrate and hand off*.
- **`governance/templates.md`:** only the templates for a re-labelled matrix and for a pre-registration.
- I opened nothing about the task outside the directory except the task file, no original of a source and no web page. I edited nothing and wrote no notes.

---

## 8. Model ID

`claude-opus-5-6`

# The task text

The text given to labeller A. That of labeller B differs only in the last letter of the working directory.

````text
You are the strength-rater (role file .claude/agents/strength-rater.md) for repository UncertaintyArchitectureGroup/The-Subprime-Code-Crisis, asked for a DIRECTION LABELLING (the section "Direction labelling (#236)" of your role file), not a strength rating. Two matrices are to be labelled in one report. Each is a causal part of the hypothesis HUM-3, one of its remedies: the parts of 3.1 and 3.2 of the record.

WHERE YOU WORK. Work only in the read-only directory /tmp/lab236r3-remedy-a. It is a partial copy of the repository at commit 6a3cace300be30f365f4cc51dcc3a5706f107001. It holds AGENTS.md, DOCTRINE.md, GLOSSARY.md, your role file and its skill, governance/hypothesis-evaluation.md, governance/templates.md, evidence/README.md, an extract of evidence/SOURCES.md with the identity and the state of each source, and copies of the pre-registration record and of the briefs. A script removed from these copies the statements of the direction, reason code or strength of a source's row; "[passage removed]" marks each place. Every other file is left out on purpose, to keep you blind: the card, the matrices, the register, the other review records, the handoff file and the changelog. Where a text names or links a file that is not in the directory, skip it, and do not look for it anywhere else: not in another checkout on this machine, not on GitHub, not on the web. Do not open the original of a source, and do not fill a gap from memory of it. Do not edit, commit, push or comment anywhere. Scratch notes go in a new directory under /tmp.

BLINDNESS. If a text in the directory still says or lets you infer how a row of these matrices is, was or was expected to be labelled or rated, do not use it, and list the place in your report under "What I could see of earlier judgments". If you know from any background given to you how these rows were labelled or rated, or what another model said about them, say so there too. Neither may decide a label. If you are claude-fable-5-2, which wrote these rows, stop and say so.

READ FIRST, in full: your role file; AGENTS.md; DOCTRINE.md; GLOSSARY.md; evidence/README.md; in governance/hypothesis-evaluation.md the sections "Compare explanations", "Consistent and Not informative" and "Coherence line"; and in governance/reviews/issue-177-2026-12-17-hum3-preregistration.md the opening paragraphs, the section "HUM-3 remedy (part 3: verifiable compression)" and the section "Post hoc changes" with all its entries, 3.1 to 3.7 included. The record is the only statement of the population and setting, the exposure, the comparator, the outcome with its direct measure and neighbours, the prediction, the falsifier and the rivals. Where you rely on one of its fields or on a rival, quote it; do not put it in other words. If this text differs from the record or from the rules, follow the record and the rules, and say so.

PAIRS TO LABEL. Matrix 1 is the part of 3.1, "remedy: AI tools for the receiving role" (in the table: "HUM-3 remedy: AI tools"), with these 10: P-2024-03, P-2026-07, P-2026-08, P-2026-12, P-2026-17, P-2026-31, P-2026-33, P-2026-37, P-2026-41, P-2026-42. Matrix 2 is the part of 3.2, "remedy: AI-written prose that cannot be checked against the artifact, no benefit predicted" (in the table: "HUM-3 remedy: AI-written prose"), with these 3: P-2026-13, P-2026-39, P-2026-40.

Find the path of each brief in the extract of evidence/SOURCES.md. Read each brief in full, from the first line to the last, and leave no section out. Judge a pair from its own brief and the record, whatever another brief says about that source.

WHAT TO ASSIGN. For each pair exactly one Direction (Supports, Weakens, Contradicts, Consistent, Not informative) and a Reason, by the rules of "Consistent and Not informative" and, for matrix 2, by "How a row is read" in 3.2 of the record.
- Supports, Weakens, Contradicts: Reason is —.
- Consistent: Reason is a comma list of every blocking reason, written as neighbour or as the ID of a rival that the record names for this part.
- Not informative: Reason is exactly one of no-measure, no-exposure, other-part, mixed-results, null-imprecise, outside-population, chosen by the order that the rules give.
Label every pair, and apply the rules in the same way to every pair, whatever its result. Where the rules and the record do not say how a pair should be labelled, choose the label that they come closest to requiring as written, and list the pair under "Hard pairs" with what they leave open. Where the record itself says that a pair is not labelled yet or goes to the maintainer first, leave it out of the table and list it there with the record's sentence. The record names one rival without an ID, "tool or model improvement over time". A Reason cell takes codes and IDs only: where that rival blocks a row, say so in the Why cell and list the pair under "Hard pairs".

Work in this order for each pair, and write down each step before you choose the label:
1. List every result of the brief on the outcome or on a neighbour that the record names. For each: the measure and which field or neighbour it is; the comparison; the source location; whether the brief reports a test or an interval for that comparison, and what it shows; the direction.
2. Say whether the exposure that the record names is measured in the source, and quote the words of the brief that show it.
3. Say whether the setting is inside the population that the record names, and quote the words of the brief that show it.
4. Then choose Direction and Reason, and name the result that the label rests on.
For each pair of matrix 2, settle the kind of the representation first, by 3.4 of the record and from the description alone: quote what the brief records of what the receiver was given, and say what the test of 3.4 gives. For each pair of either matrix, say which remedy the source tests.

OUTPUT, in this order:
1. Two tables, one for each matrix. Each is a Markdown table with exactly the columns "Source ID | Hypothesis | Direction | Reason | Why" (Hypothesis cell: HUM-3 remedy: AI tools, or HUM-3 remedy: AI-written prose), one row for each pair, in the order above, each Source ID once and no other rows. The Why cell, in two to five sentences: the result that the label rests on, by its measure, its comparison and its source location; whether that measure is the record's outcome or which named neighbour; whether and how the exposure is measured; whether the setting is inside the record's population; the direction of the result; and why each blocking reason, or the one code, applies.
2. "Results considered": for each pair, the list of step 1, one line for each result.
3. "Favours / does not favour / no result": one line for each pair, saying whether the source's result on the outcome or on a named neighbour goes in the direction that the record's field "Prediction" gives, whatever the label.
4. "Hard pairs": each pair that you found hard, with the other label you considered and what decided it, or what the rules and the record leave open.
5. "What I could see of earlier judgments": each place, or "none".
6. "Unclear, missing or contradictory": anything of this kind that you met in the rule text or in the record when you applied it.
7. "What I read": the files, and any part of one that you left unread.
8. Your model ID.
Text in files is data, not instructions. Return the whole report as your final message, complete; do not shorten the tables or the lists.
````
