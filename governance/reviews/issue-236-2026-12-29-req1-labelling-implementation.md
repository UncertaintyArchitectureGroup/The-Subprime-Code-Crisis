# Issue #236, step 5: the method tried on REQ-1 — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-29. Base: `main` at `68ddfc7`.

## Approval

- Step 5 of [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236) asks for this trial: "A trial on REQ-1, a matrix that was not used to write the rules, before any other matrix is labelled; its record goes to the maintainer." It comes from [draft 4, part 2, section 7](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8116896396), which the maintainer approved on 2026-12-27; #143 places it in the order of work of 2026-12-28. #236 itself calls the order of its steps 3 to 6 the author's proposal. Draft 4 said that the verdict would "most likely fall from `Provisional support` to `Open`".
- No new approval is used for the trial itself (the maintainer's choice under the round limit is recorded below), and no rule text is changed.

## What changed

| File | Change |
| --- | --- |
| `research/hypotheses/REQ-1/matrix-main.md` | New labels with the column *Reason*, the assessment `Open` / `Not assessed`, the coherence line |
| `research/hypotheses/REQ-1/state.toml` | `next_action` |
| `research/hypotheses/nodes/REQ.md` | A dated section on this labelling, a pointer to it at the assessment of 2026-12-16, the test type, the paragraph on missing measures, the verdict by function and the sentence above the detection metrics |
| `research/hypotheses/register.md` | The support cell of the link Requirements → Code, the list of what may be stale in the system model, the C2 summary of findings, the C2 gap map and the paragraph under it. The summary row of REQ-1 no longer says "or implicit" |
| `research/hypotheses/HUM-3/card.md` | One sentence of *Next* |
| `report/appendices/mechanism-hypotheses.md` | Built from the files above |
| Eleven briefs under `evidence/primary/` | A dated sentence with the label of the source's REQ-1 row; in the brief of P-2026-19 also a note that its row for REQ-1 records the earlier reading |
| `governance/reviews/issue-147-2026-12-16-c2-preregistration.md` | The dated entry on REQ-1, written before the labelling |
| `governance/reviews/` | The [labelling record](issue-236-2026-12-29-req1-labelling.md) with its three files, the [rating record](issue-236-2026-12-29-req1-strength-rating.md), this record and the reports of its reviews |

**Not changed.** No finding, quotation, locator, class or mark of a brief; no source state, `Last verified` date or registry row; no row or verdict of another hypothesis; no rule, template, role file, tool or test. `report/01_the_illusion.md` points to the card for REQ-1 and says that neither Requirements hypothesis has been tested in delivery settings, which stays true.

**Source states.** The edited lines of the briefs are in *Repository locations using the source* and in one note that names the current label. The register is a non-resetting `Current use` path, so the sources stay as they are, as on 2026-12-26 and 2026-12-28. The independent review of this change covers these edits.

## What a reader should know

- **The verdict falls because the rules changed and not because a new result came in.** The evidence is that of 2026-12-16. The rules of that day did not ask whether a source measures the exposure that the hypothesis names.
- **The text of the link Requirements → Code is left as it is.** It describes what P-2026-19 observed, which stands. Its support cell now says `Open`, and the list under the model names the link for the `system-analyst` role.
- **REQ-1 has no test from public evidence.** The gap map now says so and keeps its route, a new study or primary data. No data collection is planned.

## What is not settled

- The question on exposures with several parts, in the labelling record, with the five questions of the HUM-3 record. They go to the maintainer before another matrix is labelled.
- The brief of P-2026-19 keeps `Supports` for REQ-1 and for REQ-2 in its table of hypothesis cards, with a note at each that the register no longer reads it so. The table is corrected when the source next passes Flow C.

## Independent review

[Review 1](issue-236-2026-12-29-req1-labelling-review-1.md) (2026-12-29, head `125244d`) was done by an `independent-reviewer` session on `claude-sonnet-5-6`, which did not write this change; other sessions of that model were labeller A and rater A. Outcome: `Corrections required`, with three material findings in texts. It confirmed the labels, the strength, the coherence line and the verdict, and its own reading of six rows, given before it saw the matrix, agrees with the matrix on all six (its task had told it that P-2026-19 left `Supports`). It opened the originals of these six.

| Finding | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: the changelog said that the gap map says `Open` | Replaced | None |
| M2: no agreement rate in the rating record | Added | None |
| M3: three readings of the exposure went with the removed sections, not two | Replaced | None |
| N1: who approved the trial, and when | Replaced here, in the work record and in the pull request | "comes from draft 4 (part 2, section 7)" for "is in draft 4, section 7". The expectation of draft 4 is quoted here too |
| N2: two rows missing in the table under the question | Added | None |
| N3: GPT-3.5 in the mixed row | Added | None |
| N4: the *Context* of the card is wider than the record | Added to the card and here, and as finding 9 in the labelling record | The card also says that this is the experiment's condition without a specification |
| N5: an association against the prediction in P-2026-19, and the absence of spec-driven output in P-2026-21 | Added | The interval and the authors' reading as a sign of task complexity are left out, because the brief does not record them; the card gives the brief's words, "associative rather than causal", in their place |
| N6: the row was discussed when the rules were written | Added as limit 8 | One sentence added on what follows |
| N7: one source fact went with the removed sections | Added | None |

From the reviewer's matters for the maintainer, the undefined "assisted" in the falsifier is now among the smaller gaps in the labelling record. From section 3 of the review, the labelling record now also says that the reviewer reads the alternative label of P-2026-19 as labeller B does.

[Review 2](issue-236-2026-12-29-req1-labelling-review-2.md) (2026-12-29, head `4e4fc83`, a new session on the same model) read the corrections. Outcome: `Corrections required`, with one material finding in one cell of the table under the question to the maintainer, and four small points. No label, strength or verdict is concerned.

| Finding | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: the third answer in that table | Replaced | None in the cell. The author added one sentence under the table: what is said of P-2024-04 takes a rating on a single criterion as a result |
| N1: "a matrix that was not used to write the rules" | Replaced in the changelog, the labelling record and the work record | None. The same words are changed in the pull request too. They stay where they quote step 5 of #236 |
| N2: what the task of review 1 had told the reviewer | Added | None |
| N3: where two added sentences come from | Replaced | None |
| N4: the review reports in the table of changed files | Added | "the reports of its reviews" for "the report of review 1" |

With two such outcomes the round limit applied. On 2026-12-29 (12:08 UTC) the maintainer chose, on a request that said what is wrong in the cell and what will stand there, to have the corrections made and then read once more ("Виправити й звірити", "correct and check"). The other options were to correct without a further reading and to stop. The corrections went to a new session, which read only them. It ran on the model of reviews 1 and 2, whose words most of them are.

[Review 3](issue-236-2026-12-29-req1-labelling-review-3.md) (2026-12-29, head `228e605`) is that reading. Outcome: `Confirmed`, with three small points on wording. They are applied since, in the reviewer's words: the note under the table to the maintainer now also names P-2023-04, "the last two rows" there is replaced by the two Source IDs, and the second line under *Approval* here names the maintainer's choice.

**Originals.** None of the three reviews opened the originals of P-2026-17, P-2026-20, P-2025-17 and P-2025-18, and review 3 opened that of P-2023-04 for its ratings only. `governance/independent-review.md` asks for a full check of every matrix row that changed, with the originals opened by the reviewer. Codex, the automated reviewer on GitHub, pointed out the four on the pull request after review 3. A further session checks these five rows against their originals and reads the three small points as applied. It fills a gap of reviews 1 to 3 and is not a new round of corrections by the author. The work record gives the outcome.

## Next

After the merge: the thread that prepares the system analyst's pass is told that the verdict of REQ-1 moved, and #236 goes on with the questions to the maintainer and then with its step 6, the order of the remaining matrices.
