# Issue #236 (step 6): eight briefs corrected from their originals after the COD-1 labelling — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-31. Branch: `issue-236-brief-corrections`, from `7b06ab4` (pull request #256). Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6; live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143). This is the author's record and not an independent review.

Primary flow: Flow D for eight sources with [same-PR final verification](../status-model.md#same-pr-final-verification), and the labelling of two existing rows again.

## Why

Independent reviews 4 to 6 of the COD-1 labelling opened seven originals and listed where our briefs say less than the source, or say it wrongly. None of these points changed a label, so they were left for this change. The eighth source is P-2026-14: a labeller had asked for its group means, which the brief had marked as not read.

**Approval.** No approval of its own was asked. The author treats these corrections as work inside the approved step 6 of #236; they change no rule, verdict, label or strength. The maintainer was told on 2026-12-31 (12:37 UTC), in the project thread, that these corrections come next and that the question on P-2026-14 comes with the other gaps in the rules. Telling the maintainer is not an approval, and the new text of the Code card and of the briefs is for the maintainer to accept or reject at merge.

## What changed

Every point was checked against the original before it was written. The source of each point is the review that raised it: [review 4](issue-236-2026-12-31-cod1-labelling-review-4.md), [review 5](issue-236-2026-12-31-cod1-labelling-review-5.md), [review 6](issue-236-2026-12-31-cod1-labelling-review-6.md).

| Source | Change in the brief | Where the original has it | Raised by | Difference from the reviewer's words |
| --- | --- | --- | --- | --- |
| P-2025-11 (Faros) | The 91% is median review time; the number of teams and the error bars behind each percentage; the "modest correlation" with fewer code smells and higher test coverage belongs to the section on code quality and not to the company-level result | The three charts of the report page; its section on code quality | Review 5, M1 and M2 | A list of the seven chart values with their number of teams, the width of the widest bar (about 52% to about 142%) and the measures that no chart shows are added |
| P-2026-03 (METR) | The interval of the returning developers has no stated level; a heading is quoted as it stands; a row on completed tasks and on quality, which the page reports without figures | Opening results; "Wider adoption of AI has made it more difficult to measure task-level productivity" | Review 5, N1 to N3 | N3: the row says that some developers were less likely to complete tasks assigned to the AI-disallowed condition and that one completed none |
| P-2025-10 (DORA 2025) | The 89% intervals of Figure 28, among them that of throughput, which includes zero, and the brief's own statements that rested on higher throughput; two second-hand quotations | Figure 28, p. 38; p. 10 | Review 5, N4 and N5 | N4: Adidas's "little or no AI benefits at all" for teams with slower feedback is added; the book is not named. N5: all ten intervals and not one. After review 1 of this change: the interpretation, three rows of the table of cards, the section on derived findings and the date of the refused download |
| P-2026-01 (NBER) | Pull requests against releases for each synchronous agent and for the two placebo tools; where the paper says how the asynchronous estimate is made | Table 6; Table OA-10; §5.2 | Review 6, N1 and matters 1 and 3 | Added: the other activity rows of Docker, which point both ways, and a sentence, marked as a repository reading, that the placebos do not remove adopter selection as an explanation. The precision mark stays: no matrix row relies on the asynchronous estimate. After review 1 of this change: that Docker itself likely has a positive productivity effect (Appendix E.3) |
| P-2026-10 (Gardella et al.) | What the performance score is, and that most teams completed all tasks in both conditions | §3.6.3, Eq. 2; §4.1 | Review 4, N1 | None |
| P-2023-03 (Kazemitabaar et al.) | The completion rate counts tasks seen, solved or skipped | Table 2; §5.1.1 | Review 4, N2 | None |
| P-2026-15 (Bergh et al.) | The recall test asks about general concepts too; "no difference detected" in place of "equal" | §3.5.3; §4 | Review 4, N3 and N4 | None |
| P-2026-14 (Balepur et al.) | The group means of Figure 4 with the printed p and d; what task accuracy is; the ratios; a precision mark for the initial-task results; its row for COD-1 in the table of cards | Figure 4; §3.2 | Labeller B of the COD-1 labelling; review 1, part A | — |

All other findings, quotations, numbers and locators, every design class and every other checklist mark stay. `Last verified` of the eight sources becomes 2026-12-31.

**Text that follows.**

| File | Change |
| --- | --- |
| `research/hypotheses/nodes/COD.md` | The placebo row of P-2026-01 beside ALT-5; the interval of P-2025-10; a paragraph on the result of P-2026-14 that points against COD-1 and is not counted |
| `research/hypotheses/HUM-3/card.md` | One cell: the recall test of P-2026-15 is not on one's own code alone |
| `research/hypotheses/register.md` | Comparison *C5*: the level of the interval of P-2026-03 |
| `research/hypotheses/COD-1/state.toml` | `review_rounds` counts the third round of the merged change |
| `REFERENCES.md`, `evidence/SOURCES.md` | The entry of P-2026-14 in `REFERENCES.md` no longer says that its means are not read; its registry row says in *Can support* that they were read; the dates |
| `report/appendices/mechanism-hypotheses.md` | Built from the files above |
| `governance/reviews/` | The [labelling record](issue-236-2026-12-31-p-2026-14-labelling.md) of P-2026-14 with its three files; this record; the reports of its reviews |
| `CHANGELOG.md`, `governance/memory.md`, the work record, Repository Intelligence | As every change |

## Integration audit trace (2026-12-31, final tree)

Search over the working tree for each Source ID and for `Faros`, `METR` with `follow-up`, `update` or `uplift`, `DORA 2025`, `NBER`, `Demirer`, `Gardella`, `Kazemitabaar`, `Bergh` and `Balepur`. `CHANGELOG.md`, `governance/memory.md`, work records and review records are dated history and are not in the table; test fixtures, generated files and the notes of briefs that only list the Source IDs of one intake batch are not in it either. Each place was read for what the changed text bears on. "Listing" is the entry in `REFERENCES.md`, the registry row and the index line in `evidence/primary/README.md`.

| ID | Location | Claim there | Source result and locator; what changed in the brief | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| F-1 | `nodes/COD.md` (dated sections and the row of P-2025-11), `nodes/REV.md` (review time +91%, average PR size +154%), `HUM-3/card.md`, `register.md` (PR size), the rows in COD-1, COD-2, REV-1 and HUM-3 | The percentages, and no significant company-level correlation | Faros page, three charts and the section on the company level; the brief gained unit, number of teams and error bars, and the place of the correlation with quality indicators | Direct | Keep: none gives a unit, says that counts are missing, or names that correlation |
| F-2 | `TERMINOLOGY_AND_ATTRIBUTION.md`, the briefs of P-2026-04, P-2026-33 and S-2025-04, listing | Public statement; comparison of direction; pointers | As F-1 | Direct | Keep |
| M-1 | `register.md`, comparison *C5* | The two estimates with their intervals | METR, opening results: −18% (−38% to +9%), −4% (−15% to +9%); the page states no level | Direct | Changed here |
| M-2 | `README.md` (line 109), `report/01_the_illusion.md` (lines 314, 453 and 468), `report/03_the_aftermath.md` (line 15), `nodes/COD.md` (task time), the row in COD-1, the briefs of P-2025-01, P-2023-01 and P-2025-10, listing | The current size of the effect is unreliably estimated; no interval | METR, the authors' account of selection and measurement; as M-1, and the row on completion and quality | Direct | Keep |
| D-1 | `nodes/COD.md`, the bullet on the other 15 rows | Self-reported throughput | DORA, Figure 28, p. 38: about −0.001 to 0.059 | Direct | Changed here |
| D-2 | `nodes/COD.md`, the paragraphs of 2026-11-29 and 2026-12-12; the brief of P-2024-02 (the sign of throughput reversed) | Adoption goes with higher self-reported throughput | DORA, pp. 38 and 42; as D-1 | Direct | Keep: dated text, and a sentence on what the 2025 report states. D-1 stands in the same card |
| D-3 | `nodes/COD.md` (small batches), `nodes/REV.md` (no relationship with friction), the rows in COD-1, COD-2, REV-1 and REV-2, `TERMINOLOGY_AND_ATTRIBUTION.md`, D-2026-16, listing without the registry row | Other associations; the row labels | DORA, Figure 28 and the two posts; the interval of friction includes zero, as the text says | Direct; the row labels are repository judgments | Keep |
| D-4 | The brief itself (repository interpretation; rows for H0-A, H0-B and ALT-2; source hypothesis comparison) and its registry row | Higher throughput | As D-1 | Direct and synthesis | Qualified here |
| N-1 | `nodes/COD.md`, *What this means* | ALT-5 also predicts the gap | NBER, Table 6 and Table OA-10; the placebo rows are new in the brief | Synthesis (repository reading) | Changed here |
| N-2 | `README.md` (lines 17, 109, 135, 159 and 161), `report/01_the_illusion.md` (lines 40, 390 to 400 and 474), `report/02_broken_mechanics.md` (lines 125 and 153) | Pooled estimates; selection, experiments and scope as open explanations | NBER, Table 6, pooled estimates; as N-1, and the per-tool rows | Direct | Keep: no pooled number changes, none cites a placebo, and the open explanations are named |
| N-3 | `register.md` (*E-NBER*, comparison *C1*, independence notes, system model, comparison rules), `H0-A`, `H0-B`, `BAL-1`, `nodes/INT.md`, `nodes/VAL.md`, the rows in COD-1, REV-1 and INT-1 | The same, and marketplace series | NBER, Table 6, the marketplace series and the calibration; as N-2 | Direct and synthesis | Keep: *C1* says that selection stays relevant to the developer estimates |
| N-4 | The briefs of P-2026-04, P-2025-11, P-2024-07, P-2025-20 and P-2026-31; listing | Comparison, authorship and citation | NBER, identity and pooled estimates; none of it changed | Direct | Keep |
| G-1 | `HUM-3/card.md` (first-session score and the retest), `nodes/COD.md` (scores), the rows in COD-1 and HUM-3, listing | Higher performance; an imprecise retest | Gardella et al., §3.6.3, §4.1 and Table 1; the brief gained what the score combines | Direct | Keep: no place says that the score is one of correctness alone |
| K-1 | `HUM-3/card.md` (the unaided tests), `nodes/COD.md` (completion, in a list), the rows in COD-1 and HUM-3, the brief of P-2026-38, listing | The unaided tests; the names of measures | Kazemitabaar et al., Table 2 and §5; the brief gained what the completion rate counts | Direct | Keep: no place gives the completion rate |
| B-1 | `HUM-3/card.md`, the table of nodes | Recall of one's own code | Bergh et al., §3.5.3; the recall test is wider | Direct | Changed here |
| B-2 | `HUM-3/card.md` (lower cued recall), `nodes/COD.md`, `nodes/REV.md`, the rows in COD-1, REV-1 and HUM-3, the brief of P-2026-13, D-2026-16 (a conflict-of-interest item), listing | Recall or comprehension; scores | Bergh et al., Table 4; as B-1 | Direct | Keep |
| P-1 | `nodes/COD.md`, the bullet on the other 15 rows | No level of accuracy in the brief | Balepur et al., Figure 4(b) | Direct | Changed here, with the paragraph on the result |
| P-2 | `HUM-3/card.md` (comprehension, lines, the extension task), `nodes/REV.md`, `nodes/COD.md` (the rating of 2026-12-20), the rows in REV-1, REV-2 and HUM-3, the brief of P-2025-13 | Comprehension; about 1.5 times as many lines; the extension result | Balepur et al., Figures 4 and 9, Tables 5 to 7; Figure 4 adds the means and changes none of these | Direct; "1.5 times" is derived | Keep |
| P-3 | Listing | The main-outcome means are not read | Balepur et al., Figure 4 | Direct | `REFERENCES.md` and *Can support* in the registry changed here; the index line keeps |

No file under `protocols/` names one of the eight sources.

**Protocol outcome: No protocol change.**

## Source states

The eight sources keep `Reviewed brief`, and `Verified` is proposed with `Last verified` 2026-12-31 and the event `issue-236-2026-12-31-brief-corrections-review`. It stands only if the independent review confirms the head that carries it.

## What a reader should know

- **One result points against COD-1 and is not counted.** In P-2026-14 accuracy grew more than lines in the first task. The Code card says so and says on which three readings it would count. If all three were decided so, with the score as the outcome itself, the row would be `Moderate` and material against the first part, and its verdict would have to be derived again.
- **One placebo shows the gap without an AI tool.** The card says that such a gap can therefore appear without AI. It is an observation in the paper's own table; the paper finds no attenuation in the placebos and says that Docker itself likely has a positive productivity effect.
- **The throughput gain of DORA 2025 is weaker than our brief let a reader think.** Five places in that brief use the association as the report's text gives it: its rows for H0-A, H0-B and ALT-2, its repository interpretation and its source hypothesis comparison. They and the registry row are qualified here.
- **Two sentences of merged records need a note.** The [implementation record of COD-1](issue-236-2026-12-31-cod1-labelling-implementation.md) says of P-2026-14 that the verdict would have to be derived again if the row were `Weakens`, because "The row is `Moderate`". That strength belongs to the result on the extension task. The accuracy of the first task has a p and a d and no interval; on that reading, with the fit taken as a neighbour, rater C and a discarded rater A session rated the row `Weak` in #208 ([rating record](issue-208-2026-12-20-c1-strength-rating.md)). If the score were decided to be the outcome itself, the fit would be direct and rule 2 of the rubric would give `Moderate`: the row would then be material against the first part, and its verdict would have to be derived again. The [labelling record](issue-236-2026-12-31-cod1-labelling.md) lists the throughput of P-2025-10 as "higher with adoption"; that is the report's text, and the interval of its Figure 28 includes zero. Merged records are not edited.

## Not in this change

- **The registry's *Source* cell of P-2026-14** still says "main-outcome group means are figure-only and not read". The transition gate takes any change of that cell for a changed source, and the source is unchanged (as in the final verification of P-2026-04, [record](issue-158-2026-11-30-chen-stratton-final-implementation.md)). *Can support* in the same row says that they were read. The cell is corrected when the identity of the source next changes.
- **P-2026-07.** Its brief leaves out results of its Table 2 on recall. They bear on TST-2 and on the HUM-3 part on AI tools, so they come with the labelling of TST-2.
- **The three questions on P-2026-14** and the other gaps in the rules go to the maintainer in one proposal.

## Independent review

Review 1 (2026-12-31, head `f46eae0`) was done by two `independent-reviewer` sessions on `claude-sonnet-5-6`, which did not write this change; another session of that model was labeller A. [Part A](issue-236-2026-12-31-brief-corrections-review-1-part-a.md) opened all eight originals, labelled the two rows of P-2026-14 from the original first, and read the briefs. [Part B](issue-236-2026-12-31-brief-corrections-review-1-part-b.md) read the card, the other texts, the trace and the records. Outcome of both: `Corrections required`. Both labels are confirmed, and neither part asks for a change of a strength or a verdict in this change; what each leaves open goes to the maintainer.

| Point | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| A, M1: one mean of Figure 4 rounded wrongly | 0.69 in the brief; a limit in the labelling record | None |
| A, M2: the brief of P-2025-10 used higher throughput without its interval | Nine places of the brief and the registry row | The bullet *Added* of the brief says it too |
| A, M3: "no standard error for any of these results" is false | Replaced | None |
| A, M4: the bullet on uses of P-2026-14 left out two changed uses | Replaced | The registry row is described as it is: its *Source* cell keeps the older words. The bullet also says which state of the brief the labellers had |
| B, M1: the lines of P-2026-14 count a whole file with starter code | The card and the brief say that the starter code is included; the card, the labelling record, the changelog, the handoff and this record name three readings in place of two | §3.2 in place of §3. *Derived calculations* of the brief says it too. The threshold of about 32 lines was computed again |
| B, M2: "no person accepted or rejected the code" is false as written | Replaced in the card, the brief, the changelog, the labelling record and the handoff | The sentence on the two authors' scoring is joined with A, N2 |
| B, M3: a strength for the first task had been given in #208, and what follows from the first question was left out | Replaced in both records | "says" and "because" are added before the quotation |
| B, M4: no relationship in the trace; four places in the brief of P-2025-10 and not two | A column in the trace, and a row for the four places | The source results are joined with what changed, in one column |
| B, M5: a rule that the repository does not have | Replaced | The sentence that no approval is used is left out, because the new text says it. The work record says "Telling is not an approval" |
| A, N1 to N3 and N5; B, N1 to N7 | Applied | B, N1: A's sentence on Docker is used, with B's last sentence; B, N6: the registry row stands in D-4 and not in D-2, because it is changed |
| A, N4: the note of 2026-12-20 on rating the row again | Added in the labelling record | None |
| A, N6: the event is not the name of a report | The work record names the reports that the event covers | |

[Review 2](issue-236-2026-12-31-brief-corrections-review-2.md) (2026-12-31, head `f37dd81`, another session of `claude-sonnet-5-6`) read these corrections. Outcome: `Corrections required`. It was the second such outcome on this change, so the maintainer decided how to go on: on 2026-12-31 (13:21 UTC), on a decision card in the project thread, the maintainer chose "Звірити ще раз" ("Check once more"), for this case: everything is corrected and another model reads only the corrections.

| Point | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: one more use of higher throughput in the brief of P-2025-10 without its interval, called "activity" | Replaced; the bullet on uses, trace row D-4 and two counts of this record follow | None |
| M2: this record said that the work record names the reports that the event covers, and it did not | The sentence is added to the work record | None |
| N1 to N7 | Applied | None |

The outcome of the review that follows a correction is in the work record and in its own report beside this record.

## Next

The other matrices in the order of step 6 of #236. Each card without a pre-registration record gets one, with the maintainer's approval of its elements, before its first row is labelled.
