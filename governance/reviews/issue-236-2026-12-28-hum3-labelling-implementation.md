# Issue #236, step 4: HUM-3 labelled again under the current rules and its remedy part divided — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-28. Base: `main` at `6a3cace`.

## Approval

- Step 4 of [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236) asks that every HUM-3 row be labelled again after the rule changes; *After a rule change* in `governance/hypothesis-evaluation.md` asks for the same.
- On 2026-12-27 at 16:59 UTC the maintainer approved the division of the remedy part as proposed in [draft 3](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8125325449). Its text is in the pre-registration record since #248. Its section 8 names the changes that follow with the labelling: the card, the matrix files, the register lines and the lines of the briefs.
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
| Fifteen briefs under `evidence/primary/` | The dated sentence on the labels of the source's HUM-3 rows, for each source whose label changed or whose row was in the remedy matrix. For P-2026-12 and P-2026-13 also the history of the reviews of #248 (point N3 of [its review 4](issue-236-2026-12-28-hum3-briefs-review.md)), and in P-2026-13 the new place of its row |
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

- Three rows on which the labellers differ, one reason code, and the two rows that have to be confirmed: for the independent reviewer (labelling record, *Where the labellers differ* and *Every row whose label changed*).
- The findings on the method and the three questions for the maintainer in the labelling record. No rule is changed on their account here.
- Small points of earlier reviews that touch other files wait for the next change of those files: `.claude/agents/strength-rater.md` and the summary templates (pointers to the duties approved on 2026-12-28), one comment of `tools/repository_validator/evidence_matrix.py`, and `tools/labelling_copies.py`. Point N6 of [review 2 of #251](issue-236-2026-12-28-rule-wording-review-2.md) is applied in `governance/memory.md`; its other points concern a merged record, which stays as it is.

## Independent review

To be done by an `independent-reviewer` session on `claude-sonnet-5-6`, which did not write this change. That model was also labeller A and rater A, in other sessions. The work record gives the outcome.

## Next

After the merge: the thread that prepares the system analyst's pass is told, and #236 goes on with its trial of the method on REQ-1.
