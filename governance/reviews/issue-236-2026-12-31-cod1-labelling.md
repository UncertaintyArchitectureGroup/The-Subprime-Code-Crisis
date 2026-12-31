# Issue #236 (step 6): both matrices of COD-1 labelled again under the current rules (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6. Rules: `governance/hypothesis-evaluation.md` at `39952ad` (*Consistent and Not informative*, *Re-labelling an existing matrix*, *Coherence line*). Pre-registration record: [COD-1](issue-236-2026-12-30-cod1-preregistration.md), approved by the maintainer on 2026-12-31 at 08:33 UTC, before any row was labelled. Calling session: `claude-opus-5-6` (hypothesis-steward role). The rows are by `claude-opus-5-5` and `claude-fable-5-2`.

COD-1 says that AI raises candidate coding activity more than it raises correct, accepted useful change. Its narrowed part says that activity grows more than measured delivery output (releases, resolved issues) and claims no cause.

This record has three more files, all of them part of it:

| File | Content |
| --- | --- |
| [labelling reports](issue-236-2026-12-31-cod1-labelling-reports.md) | The four reports as the sessions wrote them, and both task texts |
| `issue-236-2026-12-31-cod1-labelling-passages.toml` | The list of passages removed from the labellers' copies, and of those kept with a reason |
| `issue-236-2026-12-31-cod1-labelling-copies.txt` | SHA-256 of every file in the working copies |

The strength ratings are in the [rating record](issue-236-2026-12-31-cod1-strength-rating.md).

## Outcome

- **Both verdicts change.** Both parts of COD-1 go from `Provisional support` at `Very low` certainty to **`Open`**. No row is `Supports`.
- **What this means.** The gap between activity and releases or resolved issues is still what P-2026-01 and P-2026-04 report. It no longer counts as support, because ALT-3 (changed scope, experimentation, counting) and ALT-5 (who adopts and when) predict the same gap and neither source removes them. No source measures correct, accepted useful change.
- **Labels now.** First part, 19 rows: 1 `Consistent` (blocked by `neighbour`, ALT-3 and ALT-5), 1 `Weakens`, 17 `Not informative`, of which 16 `no-measure` and 1 `mixed-results`. Narrowed part, 5 rows: 2 `Consistent` (both blocked by ALT-3 and ALT-5), 3 `Not informative` (`no-measure`). No row is null.
- **Agreement.** Both labellers gave the same direction to every row, and the same reason to all but one.

| Labelling | Rows | Same direction | Same reason | Cohen's kappa (direction) | Rows both read as favouring the part: agreed | All other rows: agreed |
| --- | --- | --- | --- | --- | --- | --- |
| First, all rows | 24 | 24 | 23 | 1.000 | 4 of 4 | 20 of 20 |
| Second, after two briefs were corrected | 3 | 3 | 3 | 1.000 | 1 of 1 | 2 of 2 |
| The labels in the matrices (21 rows from the first, 3 from the second) | 24 | 24 | 23 | | 3 of 3 | 21 of 21 |

The columns on favouring rows use section 4 of each report. P-2026-04 in the first part is among the other rows in the second labelling, because both labellers read its results as pointing both ways.

## Every row

"First part" is correct accepted useful change, "narrowed part" is activity versus delivery output. Growths are after the adoption of AI, against the source's own comparison. A ratio is the later growth divided by the growth in activity.

| Row | Label until now | Label now | Named results |
| --- | --- | --- | --- |
| P-2026-01, first part | `Supports` | `Consistent` (`neighbour, ALT-3, ALT-5`) | Weeks 21–30: releases +9.0% against pull requests +18.3% with autocomplete (ratio 0.49), +19.8% against +86.0% added by synchronous agents (0.23) (Table 6) |
| P-2026-04, first part | `Supports` | `Not informative` (`mixed-results`) | For the prediction: merged against opened pull requests after agent adoption +26.0% against +35.7% at month 12 (0.73) and +11.5% against +16.4% pooled (0.71); resolved issues against opened pull requests for both tools. Against it: merged against opened after assistant adoption +19.4% against +20.9% at month 12 (0.93), +24.0% against +25.3% at month 16 (0.95), +14.0% against +14.5% pooled (0.97) (§4.3, p. 31; Figures 3 and 4; App. Figure A13) |
| P-2025-11, first part | `Supports` | `Not informative` (`no-measure`) | Merged pull requests +98% and completed tasks +21%, both on the later side; no growth in lines, commits or opened pull requests |
| P-2026-12, first part | `Weakens` | `Weakens` | Merged against authored pull requests +0.347 against +0.354 log points (0.98) (footnote 6; Table I) |
| P-2025-12, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Activity only: lines added +28.6%, commits +2.63% (Table 2) |
| P-2026-02, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Activity only: commits +36.25% and lines +76.59% in agent-first repositories (Table 2) |
| P-2025-03, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Activity only: lines +17.7%, commits +4.1%, pull requests submitted +4.3% (Table 5) |
| P-2025-10, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Self-reported throughput, higher with adoption; no measure of activity (pp. 38–42) |
| P-2023-01, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Time to a program that passes all tests, 55.8% less; no lines, commits or pull requests |
| P-2025-01, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Lines of code +47% (p = 0.16; App. C.2.3) and task time +19%; no growth in accepted change |
| P-2026-03, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Task time only |
| P-2025-14, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Commit-based activity only, no significant change (§4.1) |
| P-2025-13, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Correct tasks 60% against 25%; no amount of code (§4.1) |
| P-2026-14, first part | `Cannot distinguish` | `Not informative` (`no-measure`; labeller A `no-exposure`) | Lines +50.3% and +39.8% (App. A, Tables 5 and 6); the brief gives no level of accuracy, and acceptance is not measured |
| P-2026-05, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Completion of the second task 26 of 26 against 22 of 26, and task time (§5.2.2) |
| P-2026-15, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Coding scores 0.89 against 0.69 (Table 4) |
| P-2026-10, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Task performance 14.09 points higher (Table 1) |
| P-2023-03, first part | `Cannot distinguish` | `Not informative` (`no-measure`) | Correctness 80.1% against 44.4% and completion 90.9% against 79.0% (§5) |
| P-2024-07, first part | no row | `Not informative` (`no-measure`) | Shares of a developer's public events by type, and the acceptance rate of pull requests (Table 2, Figure 5, Table A7) |
| P-2026-01, narrowed part | `Supports` | `Consistent` (`ALT-3, ALT-5`) | As in the first part; releases are the outcome of this part itself |
| P-2026-04, narrowed part | `Supports` | `Consistent` (`ALT-3, ALT-5`) | Resolved issues against opened pull requests: agents +13.7% against +35.7% at month 12 and +6.3% against +16.4% pooled (0.38 each); assistants +2.2% against +25.3% at month 16 (0.09) and 0.0% against +14.5% pooled (Figures 3 and 4) |
| P-2025-11, narrowed part | `Cannot distinguish` | `Not informative` (`no-measure`) | Completed tasks +21%; merged pull requests are on neither side here |
| P-2026-12, narrowed part | `Cannot distinguish` | `Not informative` (`no-measure`) | Authored pull requests only; merged ones are on neither side here |
| P-2025-10, narrowed part | `Cannot distinguish` | `Not informative` (`no-measure`) | As in the first part |

**P-2024-07 gets a row.** Its brief has had a judgment for COD-1 and the matrix had no row. The approved record left open whether it gets one. A source with a judgment and no row is a source that a reader of the matrix cannot see, so it was labelled with the others and entered, although it changes nothing in the verdict.

## What needs the independent reviewer's confirmation

*After a rule change* asks for it when a row moves to `Consistent`. Three rows do: P-2026-01 in both parts and P-2026-04 in the narrowed part. No row leaves `Weakens` or `Contradicts`. The reviewer is also asked for the one reason code on which the labellers differ and for P-2026-04 in the first part.

**P-2026-14, `no-measure` or `no-exposure`.** Labeller A says that both groups of the study used AI, an editing agent or a chatbot, so they do not differ in the exposure. Labeller B says that the brief gives no growth in accuracy and that acceptance is not measured, so the outcome is not measured. Labeller A names `no-measure` as another label it considered, and labeller B says that `no-exposure` would fit next. When more than one code fits, the rules take the first in their order, and `no-measure` comes before `no-exposure`. The matrix has `no-measure`. The direction is the same. Labeller B added that the label is to be looked at again if the group means of Figure 4 are read. The independent reviewer took `no-exposure` at first in review 1, from the brief, then read the group means from the plot and resolved the code as the matrix has it, because acceptance is not measured; it calls this a close call.

## The second labelling, and why

Labeller B wrote in its first report that the brief of P-2026-04 gives no baseline of merged pull requests after assistant adoption, and that "someone with access to the original should read the baseline of Figure A13A before this row is settled". The approved record had said the same of the brief. The original prints the baseline (3.00) and makes the comparison in words: "the increase in merges is close to the increase in pull requests opened" (§4.3, p. 31). It is a result against COD-1, and our brief had left it out.

This was done before the labels stood:

1. **The originals were searched for results that their briefs leave out.** Fifteen of the 19 originals could be opened: 13 on arXiv and the two copies that the maintainer had supplied (P-2026-04 and P-2024-07). Each was searched by keyword for both sides of the comparison: lines, commits and pull requests on one, merged pull requests, releases, issues, acceptance and correctness on the other. Two omissions that bear on COD-1 were found: the one above, and in P-2025-01 the volume of code (+47%, p = 0.16). The originals of P-2026-01, P-2025-11, P-2026-03 and P-2025-10 could not be opened, because their hosts are refused. A keyword search is not a full reading, and P-2026-14 prints the group means of its accuracy only in a figure, which its brief marks as not read.
2. **Both briefs were corrected** (Flow D; [implementation record](issue-236-2026-12-31-cod1-labelling-implementation.md)).
3. **The three rows of the two sources were labelled again** by two new sessions, on the same two models, from copies of the corrected briefs. They had neither the first reports nor a word about them in the task. Their labels replace the first ones: P-2026-04 in the first part goes from `Consistent` in the first labelling to `Not informative` (`mixed-results`); the other two rows come out as before.

The label of P-2026-04 in the first part would be `mixed-results` in either order of the work. If the omission had not been found, the first part would have had one more `Consistent` row and one result against COD-1 fewer in its card. The verdict is `Open` both ways.

## Results on both sides, and groups

- **P-2026-12** is the one row against COD-1. The raw figures point the same way: per engineer, months without output included, merged pull requests rose 2.31× and authored ones 2.42× (p. 17), a ratio of growth of 0.92. The brief gives only the first of the two. What the source reports on quality, review and size stands beside the row in the card, as reading 5 of the record asks.
- **P-2026-04, groups.** The labels of both parts rest on the estimates for each kind of tool as a whole; the brief records no correction for the number of tools or of outcomes. Both labellers name groups in which resolved issues grew more than opened pull requests after agent adoption: senior individual contributors (+22.3% against +15.3%) and the middle tercile of prior activity (+10.4% against +4.0%). The brief marks no detected rise in pull requests there, so the last sentence of reading 3 gives them no direction. That sentence can set aside a result against COD-1, so the calling session looked at App. Figures A21 to A28 in the original on 2026-12-31. In every group with a detected rise in opened pull requests, resolved issues grew by less than nine tenths of it. An example is the group of firms for which software is an input, after agent adoption: issues +27.6% against pull requests about +39.8%, read from Figure A26, a ratio of about 0.7. In the groups in which issues grew as much or more, no rise in pull requests is detected.
- **P-2026-01.** An earlier edition of May 2026 gives releases +10.2% against pull requests +11.0% with autocomplete, which would be proportional (0.93). The brief says that the September edition supersedes those figures, and both labellers used September.

## How it was run

- **Copies.** `tools/labelling_copies.py` (SHA-256 `0204e9d8…9185a55`) made the copies of 20 files, 19 briefs and the pre-registration record, from the filed list (SHA-256 `0a8becb4…2702f56c6`): 60 listed passages and 13 sections, 86 removals in all; 22 label words were kept with a written reason, and none is unaccounted for. The copies of the first labelling were made at `39952ad`, those of the second and of the rating at `c35b9ad`. Each directory also held `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the rules, the templates, the role file with its skill, `evidence/README.md` and an extract of the source registry with the identity and state of each source.
- **What was removed from the record.** The passage that says for which pair a sentence of the readings sets aside a result, so that the labellers would meet it in the brief and not in the record. The card sections removed from the briefs also held some notes on dependence between sources.
- **Runs.** Four sessions of the `strength-rater` role with its labelling task: labeller A on `claude-sonnet-5-6` and labeller B on `claude-opus-5-6`, two sessions each. No session saw another's report, the card or a matrix. Both models read the briefs in the same shuffled order.
- **Task texts.** They name the fields of the record and have the labeller quote them. They name no result that a row relies on and no expected label.
- **Comparison.** `python3 tools/rating_compare.py <A> <B> --direction`, once for each labelling. The ratios above were computed again from the briefs.

## Limits

1. **What the labellers could see.** No report says that a label was seen for a row it was labelling. Section 6 of each report lists the places that come near. Among them: a skill file and the rules have the example "COD-1: Open. COD-2: Plausible — triangulated."; the record says that some sentences of its readings can set aside a result against COD-1; history sections of briefs speak of attenuation; and in the second labelling the brief of P-2026-04 says that a labeller asked for the baseline and what the register now says.
2. **Labeller B's model wrote the pre-registration record.** The record says of its author, `claude-opus-5-6`, that it labels no row. The calling session read this of the session and not of the model: the rules bar the session that wrote the list of elements, and the models that wrote the rows. Labeller B raises the point in both reports and leaves it to the caller. Labeller A, on another model, gave the same directions.
3. **The author's expectation.** The [proposal](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8237415790) said that both parts were likely to become `Open`. The labellers were not told. It did not expect `mixed-results` for P-2026-04; it named that label as the outcome of borrowing a baseline, which the record forbids.
4. **Two readings decide much.** That ALT-3 and ALT-5 block a row of the narrowed part is a choice that the maintainer approved with the record; without it both rows would be `Supports` and that part `Provisional support`. That merged pull requests are on the later side in the first part, and that nine tenths counts as proportional, make P-2026-12 and part of P-2026-04 count against COD-1.
5. **The record is retrospective.** It was written with every result known.
6. **The labels rest on briefs**, and four originals could not be searched (above).
7. **Both models are of the Claude family.** This is not a model-diversity check.
8. **Strengths of the other 17 rows** are those of 2026-12-20; the rules ask for no new rating of them.

## What was found about the method

These are findings and not changes. No rule and no field was changed after the labels were seen; a [dated entry](issue-236-2026-12-30-cod1-preregistration.md) in the record states the fact about P-2026-04. They go to the next proposal of rule changes. None changes a direction here.

1. **No code for "gives no direction".** Readings 3 and 4 say when a pair gives no direction and name no code. Labeller B used `no-measure`. Labeller A met the case too (P-2026-14, and the assistant merged pull requests of P-2026-04 in the first labelling) and says that it decided no label.
2. **"The pair" in readings 3 and 4** can mean a source in a matrix or one comparison of two growths. Both labellers read it as one comparison.
3. **`Weakens` or `Contradicts`.** The rules do not say how to choose.
4. **A contrary result in a group "that the source detects".** The rules do not say what this means for a difference that the source never tests.
5. **Rivals of a part that claims no cause.** The record settles it for this part; the rules say nothing in general.
6. **One kind of AI tool against another.** The record does not say whether an agent is more of the exposure than a chatbot (P-2026-14, P-2025-13).
7. **Counts that the record does not name.** Epics and completed tasks; growth per active developer against growth per engineer.
8. **Superseded editions.** The record does not say whether their results count.
9. **A code that rests on what a brief leaves out.** `no-measure` can come from a gap in the brief and not in the source, as with P-2026-04. The rules do not ask for a look at the original before such a label stands. This labelling did it because a labeller asked.
10. **Precision of a difference.** The checklists mark the precision of each growth, and no brief marks the precision of the difference between two (rater B).
