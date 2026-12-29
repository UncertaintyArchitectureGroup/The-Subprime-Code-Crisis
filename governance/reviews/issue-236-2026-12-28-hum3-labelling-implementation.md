# Issue #236, step 4: HUM-3 labelled again under the current rules and its remedy part divided — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-28. Base: `main` at `6a3cace`.

## Approval

- Step 4 of [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236) asks that every HUM-3 row be labelled again after the rule changes; *After a rule change* in `governance/hypothesis-evaluation.md` asks for the same.
- On 2026-12-27 at 16:59 UTC the maintainer approved the division of the remedy part as proposed in [draft 3](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8125325449). Its text is in the pre-registration record since #249. Its section 8 names the changes that follow with the labelling: the card, the matrix files, the register lines and the lines of the briefs.
- No new approval is used, and no rule text is changed.

## What changed

| File | Change |
| --- | --- |
| `research/hypotheses/HUM-3/matrix-premise.md`, `matrix-mechanism.md` | New labels and coherence lines |
| `research/hypotheses/HUM-3/matrix-remedy-tools.md`, `matrix-remedy-prose.md` | New: the two remedy parts that have rows (10 and 3). `matrix-remedy.md` is removed |
| `research/hypotheses/HUM-3/matrix-occurrence.md` | The pre-registration line only; no label changed |
| `research/hypotheses/HUM-3/card.md` | Part 3 in six parts; a dated section on this labelling; the statements beside the occurrence verdict; the test types; *Next* |
| `research/hypotheses/HUM-3/state.toml` | `next_action` |
| `research/hypotheses/register.md` | The gap map (counts and the rows of the six remedy parts), one sentence of the history, and the list of what this change may have made stale in the system model |
| `report/appendices/mechanism-hypotheses.md` | Built from the files above |
| Fifteen briefs under `evidence/primary/` | The dated sentence on the labels of the source's HUM-3 rows, for each source whose label changed or whose row was in the remedy matrix. For P-2026-12 and P-2026-13 also the history of the reviews of #249 (point N3 of [its review 4](issue-236-2026-12-28-hum3-briefs-review.md)), and in P-2026-13 the new place of its row |
| `governance/reviews/` | The [labelling record](issue-236-2026-12-28-hum3-labelling.md) with its six files, the [rating record](issue-236-2026-12-28-hum3-strength-rating.md) and this record |

The labels, every changed row with its old and new label, the agreement and the limits are in the labelling record and are not repeated here.

**Not changed.** No verdict, certainty or strength; no class or mark of a source strength checklist; no finding, quotation or locator of a brief; no source state, `Last verified` date or registry row; no rule, template, role file, tool or test; neither pre-registration record.

**Source states.** The edited sentences of the briefs are in *Repository locations using the source*, in notes that name the current labels, and in the review history. The register is a non-resetting `Current use` path, as on 2026-12-26, so the sources stay as they are. The independent review of this change covers these edits.

## What a reader should know

- **The dated sentence is not in every brief.** The briefs of the HUM-3 sources whose labels did not change, and which had no row in the remedy matrix, keep their sentence of 2026-12-26. It is still true, and it says that the matrices hold the current labels.
- **The row P-2026-12 now reads against the remedy with AI tools.** It is the firm's 90th-percentile cycle time for pull requests with substantive human review, about 73 hours in 2026 against about 63 before the rollout. Much else changed in the firm at the same time, both labellers call it their least certain pair, and it is `Weak`.
- **`Weakens` counts of 2026-12-26 are not comparable with those of today.** The rules, the division of the remedy and two briefs (P-2026-12 and P-2026-13) changed between them.
- **The system model.** The names of the HUM-3 verdicts in it are current, since none changed. The list under it names three sentences that rest on what changed; the `system-analyst` role updates them in its pass.

## What is not settled

- One row on which the labellers differ (P-2026-14, mechanism) and one reason code (P-2026-37, AI tools): review 1 found that the rule text does not decide them. Both are among the questions for the maintainer in the labelling record. The other rows on which they differ are resolved there, and the two that had to be confirmed are confirmed.
- The findings on the method and the questions for the maintainer in the labelling record. No rule is changed on their account here.
- **The brief of P-2026-07 leaves out a result.** Review 1 (A-N1) found that Table 2 of the original gives the recall of prompts without static analysis, 0.54 to 0.94, and that two of them reach the 90% the firm asks for (0.94 and 0.90) while they remove about a quarter of the false alarms. By the reviewer no label changes, because a favourable result from a setting that the brief does not place does not make the row mixed. Adding a finding to the brief of a `Verified` source is a Flow D change with its own review, so it waits for the next change of that brief.
- Small points of earlier reviews that touch other files wait for the next change of those files: `.claude/agents/strength-rater.md` and the summary templates (pointers to the duties approved on 2026-12-28), one comment of `tools/repository_validator/evidence_matrix.py`, and `tools/labelling_copies.py`. Point N6 of [review 2 of #251](issue-236-2026-12-28-rule-wording-review-2.md) is applied in `governance/memory.md`; its other points concern a merged record, which stays as it is.

## Independent review

Review 1 (2026-12-28, head `8dde86b`) was done in two parts by two `independent-reviewer` sessions on `claude-sonnet-5-6`. That model did not write this change; it was also labeller A and rater A, in other sessions.

- [Part A](issue-236-2026-12-28-hum3-labelling-review-1-part-a.md), the labels, strengths, originals and the labelling record: `Confirmed`, with three non-material points. It confirmed the two rows and resolved the differences as the labelling record says.
- [Part B](issue-236-2026-12-28-hum3-labelling-review-1-part-b.md), the card, the register, the briefs, the records and the flow: `Corrections required`, with seven material findings in texts and none on a label, a strength, a count or a verdict.

| Finding | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| B-M1: P-2026-04 missing among the rows set aside | Added | None |
| B-M2: who read P-2023-03 as against | Replaced | None |
| B-M3: the rise in merge time is against firms that had not yet adopted | Replaced | "in the same comparison" added for the pull requests. The same comparison is now also named for the four subgroups, and in the labelling record's table |
| B-M4: the reason given in the changelog for P-2026-13 | Replaced | None |
| B-M5: #248 in place of #249 | Replaced in this record and in the pull request | None |
| B-M6: the counts in the changelog without what must stand beside them | Replaced | None |
| B-M7: P-2026-17 reports an F1 score, not a count | Replaced | At first "in finding defects in requirements" for "in finding seeded requirement defects"; review 2 found that wrong too (below) |
| B-N1 to B-N4, B-N7 | Applied | None |
| B-N5: the changelog for a reader who does not know the codes | One sentence added | `Open` and `Weak` are explained in other words, since strength belongs to a result and not to a source |
| B-N6: review 4 in the histories of two briefs | Added, with its head and model | None |
| A-N1: the brief of P-2026-07 | Not applied here (*What is not settled*) | — |
| A-N2: the resolutions in the labelling record | Added, as a table with the reasons; the card, the brief of P-2026-04, the rating record, the changelog and the handoff now say the resolutions too | The reviewer's own first reading of eleven rows is reported too |
| Part A, matters for the maintainer, 3: a count per repository read as output per author | Added to the findings on the method in the labelling record | Shortened |
| A-N3: which techniques of P-2026-07 the recall is about | Applied | None |

[Review 2](issue-236-2026-12-28-hum3-labelling-review-2.md) (2026-12-28, head `1ce2a23`, a new session on the same model) read the corrections: `Corrections required`, with one material finding and six small points. No label, strength, count or verdict is concerned.

| Finding | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: P-2026-17 measures requirement smells and not defects | Corrected in the card and in the table above | The card says "requirement smells" without "seeded". By the original one author extended two earlier documents and "injected additional smells"; it does not say that every smell was put in on purpose. Earlier passages of the card and the brief say "seeded" and are left as they are |
| N1 to N6 | Applied | In N5 for the handoff the words fit the sentence in brackets |

With two such outcomes the round limit applied. On 2026-12-29 (08:40 UTC) the maintainer chose, on a request with the old and the new wording, to have the corrections made and then read once more ("Виправити й звірити", "correct and check"); the other option was to correct without a further reading. The request showed the wording "requirement smells". The corrections go to a new session on the same model, which reads only them. The work record gives the outcome.

## Next

After the merge: the thread that prepares the system analyst's pass is told, and #236 goes on with its trial of the method on REQ-1.
