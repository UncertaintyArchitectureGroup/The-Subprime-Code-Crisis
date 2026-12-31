# Issue #236 (step 6): COD-1 labelled again, and the briefs of P-2026-04 and P-2025-01 corrected — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-31. Branch: `issue-236-cod1-preregistration`, from `d21fec3` (pull request #255). Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6; live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143). This is the author's record and not an independent review.

Primary flow: the re-labelling of an existing matrix, with Flow D for P-2026-04 and P-2025-01 and [same-PR final verification](../status-model.md#same-pr-final-verification) of both.

## Approval

- On 2026-12-31 (08:33 UTC) the maintainer approved the pre-registration record of COD-1 with the answer "А" in the project thread; what the answer covers is in the first paragraph of the [record](issue-236-2026-12-30-cod1-preregistration.md). The request said that both parts were expected to become `Open`, that no source measured correct changes, that the gap itself stays in the report, and that the narrowed part and the link from Code to Review in the system model would lose their support. It did not name the pair of P-2026-04 whose baseline was thought to be missing; the proposal on the issue and the record did.
- No rule text changes, and no new approval is used.

## What changed

| File | Change |
| --- | --- |
| `research/hypotheses/COD-1/` | Both matrices in the re-labelled form, with one new row, P-2024-07; `state.toml` |
| `research/hypotheses/nodes/COD.md` | A dated section for each part; the certainty and test-type fields; the function table; the opening sentence of the detection metrics; one pointer at the verdict of 2026-12-12 |
| `research/hypotheses/register.md` | The history paragraph; the entries on P-2026-01, P-2026-04, P-2023-01 and P-2025-01; the link Code → Review queue, two sentences and the list of what may be stale in the system model; the C1 summary of findings and gap map |
| `research/hypotheses/nodes/REV.md`, `research/hypotheses/H0-A/card.md`, `research/hypotheses/H0-B/card.md` | One system link of REV-1 that named COD-1; a dated note in each of the two H0 cards that COD-1 changed and that the card was not assessed again |
| `report/appendices/mechanism-hypotheses.md` | Built from the files above |
| `evidence/primary/2026-chen-stratton-firm-production.md`, `evidence/primary/2025-metr-experienced-developer-productivity.md`, their rows in `evidence/SOURCES.md` | Flow D, below |
| The briefs of the 19 sources with a COD-1 row | A dated paragraph with the current label |
| `governance/reviews/` | The approved record with its approval and one dated entry; the [labelling record](issue-236-2026-12-31-cod1-labelling.md) with its three files; the [rating record](issue-236-2026-12-31-cod1-strength-rating.md); this record; the reports of its reviews |
| `CHANGELOG.md`, `governance/memory.md`, the work record, Repository Intelligence | As every change |

## Flow D: two briefs that left out a result

Both sources are unchanged: P-2026-04 in the edition of 19 November 2026 (the copies that the maintainer supplied; its host is refused, so whether a later edition is served was not checked) and P-2025-01 in arXiv v2.

| Source | Added | Where the original has it |
| --- | --- | --- |
| P-2026-04 | Pull requests merged after the adoption of AI assistants: +19.4% on a baseline of 3.00, against +20.9% for pull requests opened; the values for month 16 and the pooled ones, with the derived intervals; the baseline in the figure inventory | §4.3, p. 31; App. Figure A13A, p. 81 |
| P-2025-01 | The amount of code on issues where AI was allowed, +47% (p = 0.16), and its marks in the strength checklist: measurement `Major concern`, precision `Minor concern` | App. C.2.3, p. 22 |

No other finding, quotation, number, locator, class or mark of either brief changes. How the two gaps were found is in the labelling record.

**Every use was traced.**

- P-2026-04: `README.md`, Chapters 1 and 2 and `REFERENCES.md` state the coding and completion estimates for the adoption of agents and none on merged pull requests; nothing in them changes. Two entries of the register said without a condition that merged pull requests rise less than opened ones; both now say that this is after the adoption of agents and give the values for assistants.
- P-2025-01: `README.md`, Chapters 1 and 3, `REFERENCES.md`, the briefs of P-2023-01 and P-2026-03 and the register use the results on task time and perception; nothing in them changes.

## Integration audit trace (2026-12-31, final tree)

Search for `P-2026-04`, `Stratton`, `jellyfish` and `merged`, and for `P-2025-01`, `METR`, `Becker` and `2507.09089`, over the working tree. Mentions of METR that stand for its task-horizon paper (P-2025-02) or its follow-up (P-2026-03) are not uses of P-2025-01. `CHANGELOG.md`, `governance/memory.md`, work records and review records are dated history and are not in the table; test fixtures that use the two Source IDs and the generated files are not in it either. Each place was read for what the two added results bear on; the numbers of the unchanged claims were not derived again.

| ID | Location | Claim there | Source result and locator | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| C04-1 | `README.md`, lines 19 and 110 | After the adoption of agents: more coding activity, a smaller and uncertain completion estimate, longer time to merge. Line 110: "assistant estimates differ" | Figures 3, 4 and 7, pp. 51–55; no estimate of merged pull requests is named | Direct | Keep |
| C04-2 | `report/01_the_illusion.md`, lines 42, 404, 406 and 408 | +36% pull requests and commits, about +14% resolved issues, +1.99 days to merge, all after the adoption of agents; design limits | The same figures; §4.5, p. 34; App. Figure A12, p. 80 | Direct and derived | Keep |
| C04-3 | `report/01_the_illusion.md`, lines 58 and 475 | The authors' reading of the review results; the citation | Brief, *Model and source-author interpretation* | Direct | Keep |
| C04-4 | `report/02_broken_mechanics.md`, lines 16, 91, 127 and 154 | Review-process observations after the adoption of agents; citations | Figure 7, p. 55 | Direct and synthesis | Keep |
| C04-5 | `research/hypotheses/register.md`, *E-CHEN-STRATTON* and comparison *C2* | Merged pull requests rise less than opened ones | §4.3, p. 31; App. Figure A13, p. 81 | Direct | Qualified here: after the adoption of agents, with the values for assistants |
| C04-6 | `research/hypotheses/COD-1/` and `nodes/COD.md` | Rows and prose of COD-1 | As C04-5; Figures 3 and 4 | Direct and synthesis | Labelled again and rewritten here |
| C04-7 | Rows and prose of REV-1, REV-2 and HUM-3; H0-A and H0-B | Time to merge, comments, change requests, backlog; coding against completion | Figures 3, 4 and 7, pp. 51–55; App. Figure A14 | Direct and synthesis | Keep: none names the growth of merged pull requests of this source. The cards of H0-A and H0-B get a dated note on COD-1 |
| C04-8 | `REFERENCES.md`, `evidence/SOURCES.md`, `evidence/primary/README.md`; the briefs of P-2026-01, P-2025-02, P-2025-11 and P-2024-07 | Citation, registry row, index line, comparisons and pointers | Identity of the edition; no estimate of merged pull requests | Direct | `Last verified` changed in the registry; the others keep |
| C04-9 | `research/hypotheses/register.md`, system model (link Code → Review queue, current constraint, how the constraint moves) | Activity grows faster than later-stage completion; opened pull requests rise after adoption | Figures 3 and 4, pp. 51–52 | Synthesis | Keep: none rests on the growth of merged pull requests |
| C04-10 | `research/hypotheses/register.md`, assessment history, independence and version notes, comparison rules and the COD-1 gap map | Identity of the study and edition; the row of COD-1 has results in both directions | §4.3, p. 31; identity | Direct | Keep; the gap map changed here |
| C04-11 | `governance/hypothesis-evaluation.md`, *Caps* | A cap on the strength of this source | Data partnership (identity) | Direct | Keep |
| M01-1 | `report/01_the_illusion.md`, lines 313, 453 and 467 | Task time 19% longer with AI allowed; the forecasts of the developers; the citation | Figure 1; App. D.2 | Direct | Keep |
| M01-2 | `report/01_the_illusion.md`, lines 380, 427 and 744; `report/03_the_aftermath.md`, line 15 | A bounded negative result on task time; perceptions can differ from it; the trial measures task time | As M01-1 | Synthesis | Keep: line 744 says what the trial measures beside activity metrics of other sources, and it uses no result on code volume |
| M01-3 | `README.md`, line 109 | Names the trial of task time | Identity | Direct | Keep |
| M01-4 | `research/hypotheses/register.md`, *E-METR-Productivity* and comparison *C4*; H0-A, HUM-1 and MKT-1 | Task time and perception; not a learning outcome (HUM-1) | As M01-1 | Direct and synthesis | *E-METR-Productivity* says here what the source is for COD-1; the others keep |
| M01-5 | `research/hypotheses/COD-1/` and `nodes/COD.md` | The row and the prose of COD-1 | App. C.2.3, p. 22, for the amount of code | Direct | Labelled again and rewritten here |
| M01-6 | `REFERENCES.md`, `evidence/SOURCES.md`, `evidence/primary/README.md`; the briefs of P-2023-01, P-2026-03, P-2025-10 and P-2025-12 | Citation, registry row, index line, comparisons and pointers | Task-time result (P-2023-01, P-2026-03); a pointer only (P-2025-10, P-2025-12) | Direct | `Last verified` changed in the registry; the others keep |
| M01-7 | `research/hypotheses/register.md`, *E-PENG*, independence and version notes, comparison rules and *Independence and contrasting results*; `research/hypotheses/HUM-3/card.md` | The accepted version; one research programme with its follow-up; the difference from the trial of Peng et al. isolates no cause; a reading of the original for HUM-3 is still to do | Identity; task time as M01-1 | Direct and synthesis | Keep |

No file under `protocols/` names either source.

**Protocol outcome: No protocol change.**

## Source states

Both sources keep `Reviewed brief`, and `Verified` is proposed with `Last verified` 2026-12-31 and the event `issue-236-2026-12-31-cod1-briefs-review`. It stands only if the independent review confirms the head that carries it. The other 17 briefs get a dated paragraph on where the source is used, in a non-resetting `Current use` path, and keep their state and date.

## What a reader should know

- **Two verdicts fall and no observation does.** The results that the earlier verdicts rested on stand as they were.
- **Our brief had left out a result against COD-1.** It now makes the row of P-2026-04 in the first part mixed. It would not have changed either verdict.
- **The narrowed part is `Open` because of a choice.** The maintainer approved with the record that ALT-3 and ALT-5 block a row of a part that claims no cause. The card says what the other choice would give.
- **H0-A and H0-B were not assessed again.** They have `Provisional support` from the same studies and no matrix. REV-1 (review-process component) and TST-2 still have `Supports` rows labelled under the earlier rules.
- **For the next edition.** A load-bearing claim that rests on COD-1 must be labelled open (*Edition criterion* in `AGENTS.md`).
- **The system model was edited and not assessed again.** The words of one link and two sentences say what is observed and what is inferred; the list of what may be stale names them for the system analyst.

## What is not settled

The gaps in the rules are in the labelling record, *What was found about the method*. They go to the next proposal of rule changes.

## Independent review

Review 1 (2026-12-31, head `8138c8d`) was done by two `independent-reviewer` sessions on `claude-sonnet-5-6`, which did not write this change; other sessions of that model were labeller A and rater A. [Part A](issue-236-2026-12-31-cod1-labelling-review-1-part-a.md) read the added results against the originals and judged the labels, the strengths and the labelling record. [Part B](issue-236-2026-12-31-cod1-labelling-review-1-part-b.md) read the card, the register, the briefs' notes and the other records. Outcome of both: `Corrections required`.

**Confirmed in review 1:** all 24 labels, among them the three rows that move to `Consistent`, the mixed row of P-2026-04 and the code of P-2026-14; the seven strengths; both verdicts; both added results; and the reading of App. Figures A21 to A28. For P-2026-01, P-2025-11, P-2026-03 and P-2025-10 the reviewer had the brief only. Part A did not open the originals of P-2026-15, P-2026-10 and P-2023-03 either.

| Point | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| A, M1: no trace of each use and no protocol outcome | The section *Integration audit trace* above, and a sentence in each of the two briefs | The reviewer's table was checked place by place. Rows were joined and split; lines 406, 408 and 744 of Chapter 1, the briefs by name, H0-A, H0-B, HUM-1 and MKT-1 were added; locators were written out; two search terms (`Chen`, `19%`) were left out |
| A, M2: the labelling record said that both labellers used `no-measure` where a reading gives no direction | Replaced | None |
| B, M1: the card did not give what P-2026-04 reports on quality, review and size beside the result on assistants | Added in the Code card | None |
| B, M2: the register read as if results on merged pull requests were consistent with the narrowed part | Replaced | None |
| A, N1 to N4 | Applied in the labelling record; N3 also in the Code card | N2: a sentence on how the reviewer resolved the code is added. N4: "The removed card sections" is "The card sections removed from the briefs" |
| B, N1 to N3 and N5 to N10, N13 | Applied | N10: "edition criterion" is given as the heading in `AGENTS.md` |
| B, N4: the gap map does not name the mixed row and the contrary row | Applied, shorter | "more readings of merged pull requests alone would not give it one direction" is left out, because it says what later evidence would do |
| B, N11: no protocol outcome in the two briefs | Applied with A, M1 | One sentence in place of a line of its own |
| B, N12: no checkpoint since the labelling | Posted in the issue before the pull request | |

Two matters that the reviewers put to the maintainer:

- **P-2026-14 depends on two readings.** The matrix has `no-measure`, because accuracy scored by a rubric is not accepted change. If it were taken as the outcome, the code would be `no-exposure`, since both groups used AI. If, further, an agent counted as more of the exposure than a chatbot, the row would be `Weakens`: the reviewer reads accuracy of about 0.95 against 0.55 from Figure 4 for the first task, a larger growth than that of lines (about 50%). The row is `Moderate`, so the verdict of the first part would have to be derived again. This is the first task alone. In the extension task, which both groups did with a chatbot, the difference in accuracy is not detected (p = 0.45), while the files still differ in lines (+39.8%, initial code included). The approved record does not say either.
- **H0-A and the attenuation premise of H0-B** keep `Provisional support` from studies that the present rules would not count in the same way.

[Review 2](issue-236-2026-12-31-cod1-labelling-review-2.md) (2026-12-31, head `da83808`) was done by the session of part A of review 1 on `claude-sonnet-5-6` and read the corrections of both parts. Outcome: `Corrections required`, with two material findings: the brief of P-2025-01 says that the two briefs that name it use its results, while four name it and two of these only point to it (M1); and the trace above leaves out uses of both sources in the register, the HUM-3 card and the labelling rules (M2). No label, strength, verdict or added result is in question. This is the second such outcome, so by the [round limit](../independent-review.md) the maintainer decides how to go on. On 2026-12-31 (11:32 UTC) the maintainer chose "Звірити ще раз" ("Check once more") on a decision card in the project thread: the points of review 2 are corrected, and a model that did not write this change reads only these corrections. The permission is for this time.

| Point of review 2 | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: which briefs use P-2025-01 | Replaced in the brief, in *Every use was traced* and in row M01-6 | None |
| M2: uses missing from the trace | Rows C04-9 to C04-11 and M01-7 added, and the sentence on what the table leaves out | C04-10 also names the assessment history. M01-7 also names *E-PENG*, the independence and version notes, the comparison rules and *Independence and contrasting results*, which M01-4 named in part or not at all; it does not name §5.3, because in the HUM-3 card that section belongs to P-2026-14. The sentence also names test fixtures and generated files |
| N1 to N6 | Applied | N4: the cell keeps the difference on N10, so it does not say "None" |
| N7: `review_rounds = 2` | Set in the commit that filed the review | |

The outcome of the review of these corrections is in the work record and in its own report beside this record.

## Next

The other matrices in the order of step 6 of #236. Each card without a pre-registration record gets one, with the maintainer's approval of its elements, before its first row is labelled.
