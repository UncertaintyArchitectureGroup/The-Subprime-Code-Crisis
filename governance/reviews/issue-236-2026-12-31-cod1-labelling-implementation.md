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
| `research/hypotheses/register.md` | The history paragraph; the entries on P-2026-01, P-2026-04 and P-2023-01; the link Code → Review queue, two sentences and the list of what may be stale in the system model; the C1 summary of findings and gap map |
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
- P-2025-01: `README.md`, Chapters 1 and 3, `REFERENCES.md`, two other briefs and the register use the results on task time and perception; nothing in them changes.

**Source states.** Both sources keep `Reviewed brief`, and `Verified` is proposed with `Last verified` 2026-12-31 and the event `issue-236-2026-12-31-cod1-briefs-review`. It stands only if the independent review confirms the head that carries it. The other 17 briefs get a dated paragraph on where the source is used, in a non-resetting `Current use` path, and keep their state and date.

## What a reader should know

- **Two verdicts fall and no observation does.** The results that the earlier verdicts rested on stand as they were.
- **Our brief had left out a result against COD-1.** It now makes the row of P-2026-04 in the first part mixed. It would not have changed either verdict.
- **The narrowed part is `Open` because of a choice.** The maintainer approved with the record that ALT-3 and ALT-5 block a row of a part that claims no cause. The card says what the other choice would give.
- **H0-A and H0-B were not assessed again.** They have `Provisional support` from the same studies and no matrix. REV-1 (review-process component) and TST-2 still have `Supports` rows labelled under the earlier rules.
- **The system model was edited and not assessed again.** The words of one link and two sentences say what is observed and what is inferred; the list of what may be stale names them for the system analyst.

## What is not settled

The gaps in the rules are in the labelling record, *What was found about the method*. They go to the next proposal of rule changes.

## Independent review

The reports are filed beside this record as `issue-236-2026-12-31-cod1-labelling-review-<n>.md`, and the work record has the outcome.

## Next

The other matrices in the order of step 6 of #236. Each card without a pre-registration record gets one, with the maintainer's approval of its elements, before its first row is labelled.
