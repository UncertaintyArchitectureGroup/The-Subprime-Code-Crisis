# Issue #236 (step 6): TST-2 labelled again, with three new rows — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2027-01-01. Branch: `issue-236-tst2-rev1`, from `eba12c5` (pull request #258), with the branch `issue-236-hum3-req1-brief-gaps` merged into it. Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6; live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143). This is the author's record and not an independent review.

Primary flow: the re-labelling of an existing matrix. The same change carries the results that the briefs of 44 sources had left out (Flow D), which have two records of their own: [the first look](issue-236-2026-12-31-look-implementation.md) and [the second look](issue-236-2026-12-31-tst2-rev1-look-implementation.md).

## Approval

- *The conditions.* The maintainer approved the pre-registration record of TST-2 on 2026-12-31, 20:08 UTC ([record](issue-236-2026-12-31-tst2-preregistration.md)).
- *The texts.* The maintainer approved the exact texts of the matrix, the Test node and the register on 2027-01-01, 14:00 UTC ("погоджую", [decision record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8282642703)). They were proposed in [a comment on the issue](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8265359354) before they were written into the repository.
- *Fourteen readings.* The same answer approves the exact old and new words of fourteen sentences in which a brief read its source wrongly in our own words: [readings 1 to 10](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8263303135) and [readings 11 to 14](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264812692). They are written as proposed. The sources are, in that order: P-2025-11, P-2026-31, P-2026-38, P-2026-21, P-2026-22, P-2023-04, P-2024-04, P-2025-17, P-2026-20, P-2026-16, P-2026-33, P-2026-09, P-2025-12 and P-2025-10.
- No rule text changes.

## What changed

| File | Change |
| --- | --- |
| `research/hypotheses/TST-2/` | The matrix in the re-labelled form, with three new rows (P-2026-18, P-2026-33, P-2026-12); `state.toml` |
| `research/hypotheses/nodes/TST.md` | A dated section; the test type of TST-2; the function table; the opening sentence of the detection metrics; the evidence grade of two interventions; two pointers in older paragraphs; one missing fact in the text on TST-1 |
| `research/hypotheses/register.md` | The assessment history; the link Test → Code and the list of what may be stale in the system model; the C1 summary of findings and gap map |
| `report/appendices/mechanism-hypotheses.md` | Built from the files above |
| The briefs of the six sources | A dated paragraph with the current label |
| `governance/reviews/` | The approved record and its red-team reports; the [labelling record](issue-236-2026-12-31-tst2-labelling.md) with its three files; the [rating record](issue-236-2026-12-31-tst2-strength-rating.md); this record |
| `CHANGELOG.md`, `governance/memory.md`, the work record, Repository Intelligence | As every change |

**The approved words and the text in the files.** Where the proposal gives a path in code formatting, the files have a link. Nothing else differs.

## Where TST-2 is used

Search for `TST-2` over the working tree, without dated history (`CHANGELOG.md`, `governance/memory.md`, work records, review records) and generated files.

| ID | Location | Claim there | Source result and locator | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T2-1 | `research/hypotheses/TST-2/matrix-main.md` | Labels of the six rows | The named results of each row in the labelling record | Direct | Labelled again |
| T2-2 | `research/hypotheses/nodes/TST.md`, section of 2026-12-31 | What each of the six sources reports | P-2026-07 Tables 2 and 3, §5.1.1; P-2026-33 Tables 1 and 4, §2.7.4; P-2026-12 Figure 8, Table I, p. 9; P-2026-09 Tables 3 and 6 to 9; P-2026-18 Tables 2 and 4, §4.2; P-2026-13 §6.2 | Direct, and one repository calculation (105 of 433) | Added |
| T2-3 | The same file, assessment of 2026-11-29 and *Measures TST-1 and TST-2 lack* | False-alarm burden is lower at Tencent, with lost detections; `Provisional support` | P-2026-07 Table 2 | Direct; the verdict is history | Kept, with a pointer to the new section |
| T2-4 | The same file: method fields, function table, detection metrics, interventions | Verdict of TST-2 | The matrix | Synthesis | Changed |
| T2-5 | `research/hypotheses/register.md`: history, system model, summary of findings, gap map | Verdict of TST-2 | The matrix | Synthesis | Changed |
| T2-6 | `research/hypotheses/register.md`, *Hypotheses that need primary data* | TST-2 has only straws in the wind | The test type of TST-2 | Synthesis | Keep |
| T2-7 | `research/hypotheses/nodes/REV.md` (two places) | The alarm triage is adjacent to review; the measure that TST-2 lacks is on the Test card | P-2026-07 | Synthesis | Keep |
| T2-8 | The briefs of the six sources | Judgments made at intake; matrix rows | As T2-1 | Direct | A dated paragraph names the current label and says that the older words are history |

`README.md`, the report chapters and `protocols/` do not name TST-2.

**Protocol outcome: No protocol change.**

## Source states

The six sources are `Needs re-verification` since the two looks, with `Last verified` at —. They stay so until the end audit of #236, as the maintainer decided on 2026-12-31. The dated paragraph on the label is a non-resetting `Current use` path.

## What a reader should know

- **One verdict falls and no observation does.** The results of P-2026-07 stand as they were.
- **It would be `Open` in any reading of the lost detections.** False alarms are a neighbouring measure. The level of 90% decides between `Consistent` and `mixed-results`.
- **REV-1 (review-process component) is the last C1 part with `Provisional support`.** Its rows are labelled next.
- **The system model was edited and not assessed again.**

## What is not settled

The gaps in the rules are in the labelling record, *What was found about the method*.

## Next

REV-1, then the rows of HUM-3, REQ-1 and COD-1 whose briefs have changed, then the conditions of the other eight cards.
