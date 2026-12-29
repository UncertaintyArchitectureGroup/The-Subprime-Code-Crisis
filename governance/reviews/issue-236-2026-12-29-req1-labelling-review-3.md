# Issue #236, REQ-1 labelled again: independent review 3

**Outcome: Confirmed.** No material finding. M1 and N1 to N4 of review 2 are corrected. I list three non-material points.

- **Reviewer:** independent-reviewer role, model `claude-sonnet-5-6` (session ID not known to me). I am a Claude-family model.
- **Author:** `claude-opus-5-6` wrote the change, its records and the corrections. Most words of the corrections were proposed by reviewer 2, another session of my model. Other sessions of my model were also reviewer 1, labeller A and rater A.
- **Date and time:** 2026-12-29; finished at `date -u` Tue Dec 29 12:13:14 UTC 2026.
- **Head and base:** `228e6055c004ecfc64e3163c9d7bee56164bcb27` against `main` `68ddfc749523c82157bc97482128a5e272313e46`. Corrections read as `4e4fc83..228e605`. Worktree `/tmp/rv253-3` was clean at the end. Nothing was edited, committed, pushed or commented. Scratch files are in `/tmp/rv253-3-scratch`.

## Start-of-work declaration

- **Role:** independent-reviewer. **Issue:** #236 step 5 (plan #143). PR #253, review round 3. **Flow:** re-labelling after a rule change, corrections only.
- **Read in full:** the task file; `AGENTS.md` (the output was truncated in the tool, see Limits); the role file; both skills; `governance/independent-review.md`; reviews 1 and 2; the labelling and implementation records; the HUM-3 labelling record; the correction diff (without the generated file and the filed review).
- **Read in part:** the named sections of `hypothesis-evaluation.md`; sections 1 to 4 of both labellers' reports for the rows in the question table; the C2 and HUM-3 pre-registration records; draft 4 and #236.
- **Not read this round:** `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the rating record.

## Commands and results

| Check | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | context is fresh |
| `repository_gate.py`, base `68ddfc7` | passed |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `claim_check.py`, P-2023-04 brief against arXiv 2307.07381v1 (`pdftotext`) | quotes 11 found, 0 not found; numbers 19 found, 5 not found (values the brief reads from Figure 3, not checked by me); text SHA-256 `cc1d7ac1c3ce1002e60e44cbd109ad1e56c1b86f74d45b2075034e3eb7d9489a` |

## Findings of review 2

| Finding | Corrected at every place it names | Text true | Departure stated |
| --- | --- | --- | --- |
| M1: third answer in the table | Yes; the cell is the reviewer's text word for word | Yes (see N1 and N2 below) | Yes: one sentence added under the table |
| N1: "a matrix that was not used to write the rules" | Yes: CHANGELOG, labelling record, work record; also the PR body | Yes. Draft 4 says the REQ-1 row "is unlikely to stay `Supports`". The phrase remains only in quotations of step 5 and in limit 8 | Yes |
| N2: what the task of review 1 told the reviewer | Yes | Yes (review 1, item 1) | None made |
| N3: where the two added sentences come from | Yes | Yes (review 1, matters for the maintainer and section 3) | None made |
| N4: review reports in the table of changed files | Yes | Yes | Yes |

## What I checked, by item of the task

**1. Each finding.** See the table.

**2. The question table.**
- **First answer.** No REQ-1 label changes. No row of the HUM-3 mechanism has the exposure as a whole, and P-2026-12 loses `Consistent` (HUM-3 finding 1).
- **Second answer.** The REQ-1 cell matches labeller B's table of the alternative reading and both labellers' hard pairs. P-2026-19 matches B's statement of what it would become. The HUM-3 labels stand, because both labellers already let the volume stand for the exposure.
- **Third answer.** P-2025-15, P-2023-04, P-2026-22 and P-2024-04 have results against the prediction and one part of the exposure. Their favourable results would not count, so `mixed-results` falls away. This follows the rule *Mixed, pooled and two-part results*. P-2026-12 loses `Consistent`.
- **Fourth answer and closing sentences.** Both are consistent with the rows above. The third answer does conflict with *One reading for every row*. All the rows that could turn are `Weak`.
- I found no further row that one part alone would move. Labeller B reads both parts as absent for P-2026-17 and P-2026-21.

**3. Added and rewritten sentences.**
- The account of review 2 (head, outcome, one material finding, four points) is true.
- The maintainer's choice and its time agree between the implementation record, the work record, the PR body and my task.
- Card, CHANGELOG, work record and `memory.md` agree on the verdict and labels. The one exception is N3.

**4. PR title and body.** I found no untrue sentence.

**5. Commands.** See above.

## Material findings

None.

## Non-material points

**N1. The new sentence under the table names the convention for one row only.**
- **Location:** `governance/reviews/issue-236-2026-12-29-req1-labelling.md`, line 96.
- **Present text:** "What the table says of P-2024-04 takes a rating on a single criterion as a result, as both labellers did (finding 7)."
- **Problem:** the second answer also says that P-2023-04 turns against REQ-1. Experts were rated higher in four of its 42 cells (confirmed in the original), and both labellers listed those cells as results in the predicted direction. Both still named `Weakens`. Counted one by one, the cells would arguably make the row mixed. The rules do not settle this. Finding 7 records the gap, not what the labellers did. No verdict depends on it.
- **Exact replacement** (one place):
> What the table says of P-2024-04 takes a rating on a single criterion as a result, as both labellers did for that row. For P-2023-04 both named `Weakens`, although the experts were rated higher in four of its 42 cells; counted one by one, those cells could make that row mixed under the second answer. The rules do not say how such ratings are combined (finding 7).

**N2. "The last two rows" can be misread.**
- **Location:** same file, line 93.
- **Present text:** "so it could not make either of the last two rows mixed"
- **Exact replacement:** "so it could not make P-2026-22 or P-2024-04 mixed"

**N3. One sentence about approval no longer matches the work record.**
- **Location:** `governance/reviews/issue-236-2026-12-29-req1-labelling-implementation.md`, line 8.
- **Present text:** "- No new approval is used, and no rule text is changed."
- **Problem:** the work record now says "No other new approval is used", after naming the choice of 12:08 UTC.
- **Exact replacement:** "- No new approval is used for the trial itself (the maintainer's choice under the round limit is recorded below), and no rule text is changed."

## Matters for the maintainer

These are not defects of this change.
- The record says the options put to you were to correct and check, to correct without a further reading, and to stop. `governance/independent-review.md` also allows accepting with a recorded limit. You chose an allowed option.
- The table says that what P-2026-19 becomes under the third answer is not worked out. Its one detected result against the prediction is the acceptance-criteria association, so that row might turn against REQ-1. It is `Weak`, so the verdict would stay `Open`.
- The rules do not say how ratings on several criteria or cells of one draft are combined into one direction.
- The matters raised by reviews 1 and 2 remain open.

## Limits of this review

- I am a Claude-family model, the same model as both earlier reviewers, labeller A and rater A. The author's model is that of labeller B and rater B. This is not a model-diversity check.
- I read the corrections, the question table and the PR text. I did not label the rows again or repeat the earlier reviews.
- I opened one original (P-2023-04), for the table. The other rows of the table rest on the labellers' reports and the earlier reviews.
- I could not see the decision card, so the wording of the request and the options offered are not verified. The time 12:08 fits the commit that applies the corrections (12:08:32 UTC).
- I cannot compare the filed review 2 with the text as returned.
- Several long outputs were truncated by the tool, `AGENTS.md` among them, so not every line was seen.
- The harness auto-loaded `CLAUDE.md` and skill texts from `/home/user/the-subprime-code-crisis`. I opened no file there.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (session of #236, hypothesis-steward).
- **Independent reviewer:** independent-reviewer role.
- **Reviewer model ID and session:** `claude-sonnet-5-6`; session ID not known to me.
- **Access to the author's notes or session:** none.
- **Flow reviewed:** re-labelling of the REQ-1 matrix after a rule change (#236 step 5), PR #253, corrections after review 2.
- **Materials independently checked:** the correction diff, the records, the question table, the labellers' reports for its rows, the CHANGELOG, work record, `memory.md`, the PR text, draft 4 and the commands above.
- **Originals opened by the reviewer:** arXiv 2307.07381v1. The others were not opened.
- **Numbers recomputed:** P-2023-04 cell count (4 of 42) against the original; E7 on that brief.
- **Rival selection, predictions/results and diagnostic conclusions checked:** not rechecked; the corrections change none.
- **Full-check scope and sampled uses:** every changed sentence in the correction diff and every cell of the question table; no separate sample.
- **Review round:** 3.
- **verification_id confirmed:** none; no source state changes.
- **Model-diversity check:** no (Claude family throughout).
- **Outcome:** Confirmed.
- **Discrepancies found:** N1 to N3, none material.
- **Corrections completed:** none (read-only review).
- **Human decision required:** none for this review; the method questions stay with the maintainer.
- **Review date:** 2026-12-29.

This outcome is for head `228e605`. If N1 to N3 are applied, the head changes and the applied text has not been read by me.

## Outcome

**Confirmed**
