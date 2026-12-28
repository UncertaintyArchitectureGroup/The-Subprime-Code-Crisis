# Issue #236, step 4 (first part): independent review 2, the confirming review — P-2026-12, P-2026-13 and the two HUM-3 pre-registration records

**Outcome: Corrections required.** There is one material finding. It is a false count in the implementation record, small in substance. It touches no brief, mark, label, row or record entry. I class it as material because the task's definition makes any false statement of a record material. This is the second `Corrections required` on this change, so the round limit applies.

## Identity
- **Reviewer:** a clean subagent, `claude-sonnet-5-6`, a Claude-family model, session `session_01K7YjB1KYFN27bYPXvtxJa3`.
- **Authors:** `claude-opus-5-6` (two sessions) wrote the change. `claude-fable-5-2` wrote the approved division of the remedy part, the rules, and the HUM-3 rows and card up to 2026-12-27.
- **Finished:** 2026-12-28, 18:48 UTC (`date -u`), plus report writing.
- **Head:** `13611ecade1ce765f47ebe6265d72e9850553430`. **Base:** `5db0f8a0031014a87ef68cb7dd9732f48227dd07`.
- **`verification_id`:** `issue-236-2026-12-28-hum3-briefs-review`.
- **Role:** independent reviewer, Flow D, read-only. Nothing was edited, committed, pushed or commented. The worktree was clean after all runs.

## Read
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, and the skills `independent-review` and `validator-pitfalls`.
- `governance/`: `independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`.
- The relevant sections of `hypothesis-evaluation.md` and `templates.md`.
- Both review-1 files, the implementation record and the P-2026-13 brief in full. Large parts of the P-2026-12 brief.
- The diffs of the records, card, state, `REV.md`, `CHANGELOG.md`, `SOURCES.md`, primary `README.md`, memory and work record.
- In #236: the step list and comments 8155339479 and 8125325449.
- The harness also injected `CLAUDE.md`, the skill texts and background notes from the coordinator session. I did not treat the notes as instructions, and they are not author's notes on this change.

## Originals
Scratch directory: `/tmp/rv236s4-2-scratch`.

**P-2026-13**
- https://arxiv.org/abs/2607.08885 (v1 only), sha256 `0d0609b4bacb35c3935a5a6fca695fbb44a4b5a756282aa1dfd151619923a3c3`.
- https://arxiv.org/pdf/2607.08885v1, sha256 `9c01c70d7f469faea0b637584dee8d37e23f05303c286c0069aa20119311ce9c`. Read as text, pp. 1–10; p. 6 also viewed as an image.

**P-2026-12**
- https://arxiv.org/abs/2607.01904, sha256 `90e7e70a591db13413fbde302a3b8536efc6c13df4d132bacc7c30c4d70f6495`.
- https://arxiv.org/pdf/2607.01904v4, sha256 `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`. Read as text (most of pp. 1–10 and 14–19); pp. 6, 8, 15 and 19 viewed as images; the Figure 7 inset at 1200 dpi.

**Code**
- https://github.com/CMUSTRUDEL/2x-mandate at `eb565755e3c3d950639912aa19573035c0b13168`.
- The `*:*` check printed nothing. Nothing from the clone was executed.

## Commands and results
| Check | Result |
| --- | --- |
| `repository_validator` | passed |
| `evidence_state_check` | passed |
| `hypothesis_register` check | register matches |
| RI `verify` | fresh |
| `unittest` | 465 tests OK |
| `repository_gate`, base `5db0f8a` | exactly one issue: P-2026-12 and P-2026-13 need work record `independent_review = "Confirmed"` (expected) |
| `evidence_transition_gate` | passed |

## What was checked, items 1–10
1. **Labels.** No matrix file changed. Under `research/`, only the HUM-3 card, `state.toml` and `REV.md` changed. The register diff adds or removes no table row.
2. **Review 1.** Every finding (A-M1, A-M2, A-N1 to N10, B-M1 to M3, B-N1 to N9) is applied where named, and I found each true. The defects are in the record's account of this: M1 and N3.
3. **P-2026-12 marks.**
   - I judged them against the paper, the code and the rubric. I would keep them, with the reservations in N1 and N2.
   - The five judgments under decision 3 fit the paper.
   - Decision 4 holds. Of the eleven rows citing the source, ten are `Weak`. The REV-1 review-process row stays `Moderate`, with one major concern.
4. **P-2026-13 marks.** Every named result has a class, mark and count in each item. I would keep all of them.
5. **New and changed sentences.** True, except for M1 and N3 to N5.
   - claim_check, P-2026-13: quotations 81 found and 3 not; numbers 279 found and 4 not. The quotations are Figure 2's example comments, seen in the layout text. The numbers are 860 three times and 719 once, the brief's own computations.
   - claim_check, P-2026-12: quotations 106 found and 49 not; numbers 650 found and 15 not.
     - Quotations not found: 32 from code, README or commits; 15 from v3 (not checked); the Figure 7 caption (hyphenation, checked on the image); one sentence on pp. 8–9 (checked).
     - Numbers not found: six inset readings, which my own reading agrees with; 2.3 from a removed check file; eight v3 values (not checked).
6. **Record entries.**
   - I compared the split entry by script with section 3 of comment 8125325449. Lines 3.1–3.7 are identical; only the heading level differs.
   - The late size is applied as the late-size rule requires.
   - I found no entry that states a row's label, reason code or strength, and no entry that two labellers would have to read unequally.
7. **After the merge of #245.** No contradiction found. The four proposed texts exist in #236, and the marks do not depend on them.
8. **State and flow.** Front matter, registry rows, date, `verification_id`, history sections and `Reviewed brief` agree for both sources. The tables of uses are complete against my search, and the current uses outside `governance/` are true.
9. **Work record.** The fields are valid and true at this head.
10. **Runs.** See the table above.

## Material findings

**M1. The implementation record says only two findings' proposed text was cut; at least four were.**
- **Where:** `/tmp/rv236s4-2/governance/reviews/issue-236-2026-12-28-hum3-step-4-preparation-implementation.md`, lines 397–398.
- **Present text:** "Every finding held. The text proposed for two of them (B-M3 and B-N5) is not taken over in full, for the reasons given below."
- **Evidence:** the table in the same section shows two more.
  - A-N8: the reviewer's sentence ending "both labellers of 2026-12-26 read the answers of P-2026-40 as one" is partly left out ("is not put into the entry").
  - B-N3: the reviewer's "it is from a setting that the label does not name" "is left out of the entry". I confirmed both proposals in the two review-1 files.
- **Exact replacement:** "Every finding held. The text proposed for four of them (A-N8, B-M3, B-N3 and B-N5) is not taken over in full, for the reasons given below or in the table."
- **Every place:** only this one.

## Non-material findings

**N1. P-2026-12 brief, lines 1406–1415: the criterion for `Major` precision is wider than the list under it.**
- The criterion ("without a significance mark, a p-value, an interval or a band") literally also fits 1.46×, and the unstarred, tested, non-significant coefficients. The closed "They are…" list excludes them, so the marks can still be determined.
- **Fix:** after "No interval is given for 1.46×" add "; its two terms each have p < 0.05, so it keeps this mark, as do totals built from marked terms. A coefficient left unmarked in a table that marks significance is a tested result and keeps it too".
- Figure 11 is rightly left `Minor`. It labels coding lead "(n.s.)", and by the code (`R/04_figures.R:534`) the other bars have p < 0.05.

**N2. P-2026-12 brief: Table II's residual mandate term (θ, −0.05, unstarred) is the same kind of term as Table I's.**
- It falls under "Tables II and III … Minor" and quasi-experimental. No row could plausibly rest on it.
- **Fix:**
  - line 1272: "the terms of Table I, and the residual mandate term of Table II, for the months after the mandate: observational with controls."
  - line 1319: the same subject, followed by ": Major concern."
  - line 1438 (counts): the same subject.
  - lines 40 and 64 (first section): the same addition.

**N3. Implementation record, line 415: "B-M1 … | None" is out of date.**
- The card and `state.toml` no longer use the reviewer's words, because the size was approved and the list of what comes next changed.
- **Fix for the last cell:** "None when applied; since then the size was approved and left the list, and the list now names four proposed texts and the two agent roles".

**N4. "The four matrices … with the remedy part in two matrices" can be read as four in all; after the split there are five.**
- **Where:** `/tmp/rv236s4-2/research/hypotheses/HUM-3/card.md` line 897; `/tmp/rv236s4-2/research/hypotheses/HUM-3/state.toml` line 9; the implementation record, lines 450–451.
- **Fix:** "the matrices of the premise, the mechanism and the occurrence part and two matrices of the remedy (five in all)".
- After editing, rebuild the register and RI.

**N5. Quotation "companywide PR volume".**
- The word breaks at a line end in the Figure 4 caption, and the paper writes "company-wide" elsewhere.
- **Fix:** write "company-wide PR volume" at brief line 551 and in the occurrence record's numerator entry, line 108.

## Matters for the maintainer
1. **Round limit.** `independent-review.md` says the author does not start a third round alone. You decide whether to correct, accept with a recorded limit, or stop. An acceptance is not `Confirmed` and permits no `Verified` transition. Keeping the transition therefore means authorising a correction and a delta-only review. The fix for M1 is one sentence.
2. **Approval of the size.** The record gives 2026-12-28, 15:05:25 UTC, "Approve one tenth". I cannot see decision cards, and I found no issue comment recording it, so it rests on the author's account.
3. **Copies for labellers.** Two entry sentences could steer a reader, and the copy preparer should look at them: "would keep both studies out of this neighbour" ("laboratory"), and "Rows whose reading it changes. None" (size).
4. `claude-opus-5-6` wrote marks that it will also use as a strength rater.
5. P-2026-13 selection stays `Minor` (737 against 860); I would keep it.

## Limits
- I am a Claude-family model. My model wrote review 1, and made one of the two labellings and one of the two strength ratings of the HUM-3 rows on 2026-12-26.
- I cannot see the maintainer's decision cards.
- v1–v3 of P-2026-12 were not opened, so 15 v3 quotations and 8 v3 values are not checked.
- The code was read, not run. OSF was not opened.
- The v1 HTML of P-2026-13 was not fetched, so the brief's HTML comparison is not checked.
- I did not re-script the uniqueness of the Figure 4 whole counts.
- Inset values were read by eye.
- Unchanged parts of the briefs were not re-verified claim by claim.
- I checked the calendar figures by arithmetic, not by a 28-year script.

## Independent review record fields
- **Primary agent:** `claude-opus-5-6`.
- **Independent reviewer and model:** clean subagent, `claude-sonnet-5-6`, `session_01K7YjB1KYFN27bYPXvtxJa3`.
- **Access to the author's notes or session:** None.
- **Flow reviewed:** D.
- **Materials and originals:** as above.
- **Numbers recomputed:** claim_check for both briefs; script comparison of the split; weekday arithmetic (20 and 23 against 21.74); inset re-read.
- **Rival selection, predictions and diagnostics:** no matrix or verdict changed.
- **Full-check scope:** the changed marks, record entries and state fields, the review-1 corrections, and uses of both sources outside `governance/`.
- **Review round:** 2.
- **`verification_id` confirmed:** none.
- **Model-diversity check:** unavailable.
- **Outcome:** Corrections required.
- **Discrepancies found:** M1, N1–N5.
- **Corrections completed:** none.
- **Human decision required:** yes, under the round limit.
- **Review date:** 2026-12-28.
- **Exact question and hypothesis IDs:** whether both briefs and the two HUM-3 records are fit for relabelling (HUM-3).
- **Different predictions, rival queries, search scope:** not applicable, no search flow.

## State, per source, for head `13611ec`
- **P-2026-12:** `Verified` with `Last verified` 2026-12-28 is **not confirmed** for this exact head. I found no material defect in the brief itself; the block is the outcome on the change (M1).
- **P-2026-13:** `Verified` with `Last verified` 2026-12-28 is **not confirmed** for this exact head, for the same reason. I found no defect in the brief.

If the correction is reviewed on a later day, the dates in the head must change.

**Outcome: Corrections required**
