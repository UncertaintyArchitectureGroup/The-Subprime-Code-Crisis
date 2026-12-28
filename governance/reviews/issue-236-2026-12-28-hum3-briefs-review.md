# Issue #236, step 4 (first part): independent review 4, the corrections after review 3 — P-2026-12, P-2026-13 and the two HUM-3 pre-registration records

**Outcome: Confirmed.** I found no material defect. There are three non-material points. N1 matters for how the record-only commit is made.

## Identity
- **Reviewer:** independent reviewer, `claude-sonnet-5-6`, a Claude-family model, session `session_01K7YjB1KYFN27bYPXvtxJa3`. Being Claude-family is a limit (see *Limits*).
- **Author:** `claude-opus-5-6` wrote the change and the corrections. Reviews 1 to 3 were made by other sessions on my model, and much of the corrected text is text they proposed.
- **Finished:** 2026-12-28. `date -u` read 19:47:41 just before this report was written.
- **Head:** `f47ec27448cfeb49ac0c385dd4472875b5e809e3`. **Base (`main`):** `e6de2007076f1fa7aa484cf989c1336e5f7f1e85`, merged into the head. `git ls-remote origin main` showed the same commit. Review 3 read `7c4f8cfc93099e666e00aa373842f898fd2dd783`.
- **`verification_id`:** `issue-236-2026-12-28-hum3-briefs-review`.
- **The maintainer's decision:** you report it as made on 2026-12-28 at 19:41 UTC, on a card asking "Дозволити четверту перевірку двох змін чи прийняти їх без неї?". I cannot see the card.

## Start-of-work declaration
- **Role:** independent reviewer, Flow D, read-only, limited to the corrections made after review 3. Nothing was edited, committed, pushed or commented. The worktree was clean after the runs.
- **Read in full:**
  - `AGENTS.md`, the role file, both skills, `independent-review.md`, `status-model.md`.
  - The rubric section of `hypothesis-evaluation.md`, and the two named templates.
  - The implementation record, reviews 2 and 3.
  - `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- **Read in part:**
  - The brief of P-2026-12: the first section, the strength checklist, the audit and review sections, and the changed passages.
  - The brief of P-2026-13: front matter and the passages found by search. It is unchanged since `13611ec`.
  - `evidence/SOURCES.md`: the two rows.
- **Also in my session:** the harness injected `CLAUDE.md`, the skill texts and a background note from the coordinator session about the decision card. I did not treat the note as an instruction or as approval.

## Original opened
- https://arxiv.org/pdf/2607.01904v4, one try, succeeded. PDF SHA-256 `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`. Text SHA-256 `b344e46e26f849d005fc88bdcde2390549654e8151ba43a66bce535752b22d24`.
- Read with `pdftotext`, with and without `-layout`. Page 7 (Tables I and II) and page 8 (Table III) were rendered at 200 dpi and viewed.

## Commands and results
| Command | Result |
| --- | --- |
| `repository_validator` | passed |
| `evidence_state_check` | passed |
| `hypothesis_register.py check` | register matches |
| RI `verify` | fresh |
| `unittest` | 467 tests, OK |
| `repository_gate`, base `e6de200` | exactly one issue: P-2026-12 and P-2026-13 need work record `independent_review = "Confirmed"` (expected) |
| `evidence_transition_gate`, base `e6de200` | passed |
| `claim_check.py`, P-2026-12 brief | quotations 105 found, 50 not; numbers 653 found, 15 not |
| `claim_check.py`, the same brief at `7c4f8cf` | quotations 105 and 50; numbers 651 and 15 |

## Items 1 to 7

**1. Labels.** Confirmed. No matrix file is in `git diff e6de200..f47ec27`, and the register diff adds or removes no table row. No verdict or label changed.

**2. Findings of review 3.** All five are corrected in every place they name.

| Finding | Result |
| --- | --- |
| M1 | Applied word for word. It is true against review 2: its material finding touches no brief, mark, label or row, N2 found the residual mandate mark and class wrong, and N5 found the quotation in the brief and in one record entry. |
| N1 | Applied word for word. True against Table II and the next bullet. |
| N2 | Applied word for word ("the next two bullets"). The two bullets are average review time and comments, and the mandate terms. |
| N3 | Applied word for word. True: +0.59 is built from two starred terms, and +0.54 adds θ, unmarked in a table that marks significance. |
| N4 | The first sentence differs from the reviewer's words. The difference is listed and the reason holds. The second sentence of the same point was also reworded, and that change is not listed (N2 below). |

**3. Marks.** Each result of Tables I to III, and 1.46×, +0.54 and +0.59, has a class and a mark that can be determined, consistently across the brief.
- **Table I, adoption column, and Table III:** quasi-experimental. Confounding, precision `Minor`. Measurement as named by result (`Major` for review time and comments, and for merge and revert read as quality).
- **Table I, post-mandate column, and θ:** observational with controls. Confounding `Major`, precision `Minor`.
- **Table II jump and slope, and 1.46×, +0.59, +0.54:** quasi-experimental. Confounding, measurement, precision `Minor`.
- **One observation, no fix needed:** +0.54 includes θ, whose own confounding mark is `Major`. The brief marks the total with Table II, as `Minor`. This is a judgment the text states clearly, and no row relies on +0.54.

**4. Other new or changed sentences.** True.
- The counts match the record: 653 and 15, and 651 before. The 50 quotations split as 32 + 15 + 2 + 1, and the 15 numbers as 6 + 8 + 1.
- The record's and `governance/memory.md`'s accounts of reviews 2 and 3 match the filed reports. The decision's time and option match your task.
- The sentences that Phase A of #242 is merged are true: `e6de200` is dated 2026-12-28.
- The new duty in *Next*, point 3, matches `hypothesis-evaluation.md` as merged from #248.
- **Merge resolution:** `git diff e6de200..f47ec27` touches no file of #248 other than the shared changelog, memory and RI. The two lines it removes against `main` are the corrections of N2 and N3 from #244.

**5. State and flow, both sources.**

| Condition | Result |
| --- | --- |
| Corrections in the head, gates pass | Met, apart from the gate issue expected by design |
| Head carries the state and date | Met: `Verified`, 2026-12-28, the `verification_id`, `Confirmed` in both front matters; both registry rows say `Verified`, 2026-12-28 |
| Review date equals the date in the head | Met: 2026-12-28 |
| Head up to date with `main` | Met |
| Outcome `Confirmed` for this head | Met by this report |
| Record-only commit, merge commit | Still ahead |

**6. The whole change.** Taken together with reviews 1 to 3, nothing material remains in what was read.

**7. Commands.** See the table above.

## Material findings
None.

## Non-material points
None of N2 and N3 should be applied to this head, because any such edit needs a repeated review.

**N1. The work record and the briefs name different files for this review.**
- **Where:** `governance/work-records/2026-12-28-issue-236-hum3-step-4-preparation.toml`, line 5: "-review-4.md (the corrections after review 3)."
- **The other name:** both briefs give `governance/reviews/issue-236-2026-12-28-hum3-briefs-review.md` as the record on which the state rests (P-2026-12 line 78, P-2026-13 line 91).
- **Risk:** under either single file name, one of these statements would be left pointing to nothing. The record-only commit may not edit the comment.
- **Fix, in the record-only commit, two new files under `governance/reviews/`:**
  - `issue-236-2026-12-28-hum3-briefs-review.md`: this report, as returned.
  - `issue-236-2026-12-28-hum3-briefs-review-4.md`, with exactly this text:

> # Issue #236, step 4 (first part): independent review 4
>
> Review 4, of the corrections made after review 3, read the head `f47ec27448cfeb49ac0c385dd4472875b5e809e3` on 2026-12-28. Outcome: Confirmed. The report is filed as `issue-236-2026-12-28-hum3-briefs-review.md`, the name that the two briefs give as the record and as the `verification_id`.

**N2. A sentence reworded beyond N4 drops the repeat review.**
- **Where:** `governance/reviews/issue-236-2026-12-28-hum3-step-4-preparation-implementation.md`, lines 505–506.
- **Present text:** "if that review ends on a later day, they are changed first, because the head must carry the day on which the review ends."
- **Problem:** the old sentence said the review is repeated. The new one does not, and the table under *Independent review 3* does not list this change. It is not false, and condition 2 of the status model governs. It no longer matters if this review is the confirming one of 2026-12-28.
- **Replacement, if the record is touched again before merge:** "if that review ends on a later day, they are changed in a new commit and the review is repeated on the new head (`governance/status-model.md`, *Same-PR final verification*, condition 2)."

**N3. The briefs' review history stops at review 1.**
- **Where:** P-2026-12 brief, line 1705; P-2026-13 brief, line 811.
- **Problem:** nothing there is false, and each points to the record in the first section. Reviews 2 and 3 are not listed.
- **Fix, at the next change of each brief:** add before the sentence that points to the first section: "Reviews 2 and 3 (heads `13611ec` and `7c4f8cf`, `claude-sonnet-5-6`) returned **Corrections required** on the change, since applied; records `issue-236-2026-12-28-hum3-briefs-review-2.md` and `-review-3.md` under `governance/reviews/`."

## Matters for the maintainer
1. **What `Confirmed` covers.** It holds for head `f47ec27` and 2026-12-28. After it, only the record-only commit may be added. If `main` moves, or anything else changes, before the merge, the review is repeated. Merge with a merge commit.
2. **N1** adds two review files in the record-only commit, not one. Both are review records, so I read this as within condition 3. Record the `git diff --name-only f47ec27 HEAD` check before merge and rerun the checks on the final head.

## Limits
- I am a Claude-family model. My model wrote reviews 1 to 3, and made one of the two labellings and one of the two strength ratings of the HUM-3 rows on 2026-12-26.
- I cannot see the maintainer's decision cards, or when the maintainer was asked.
- Only the corrections after review 3 were reviewed. The briefs were not re-verified claim by claim.
- The P-2026-13 original was not opened and its `claim_check` was not run. Its state rests on reviews 1 to 3; the brief is unchanged since `13611ec`.
- v1 to v3 of P-2026-12 and the authors' code were not opened.
- The content merged from #248 was not reviewed.
- I did not read the live issue, so "no answer yet on the four proposed texts" is unchecked.

## Independent review record fields
- **Primary agent:** `claude-opus-5-6`.
- **Independent reviewer, model and session:** `claude-sonnet-5-6`, `session_01K7YjB1KYFN27bYPXvtxJa3`.
- **Access to the author's notes or session:** None.
- **Flow reviewed:** D.
- **Materials and originals:** as above.
- **Numbers recomputed:** `claim_check` on two versions of the P-2026-12 brief; Tables I to III read from the page images.
- **Rival selection, predictions and diagnostics:** not applicable; no matrix or verdict changed.
- **Full-check scope:** every changed passage from `7c4f8cf` outside the merged #248 content; no one-in-five sample, as this is a delta review.
- **Review round:** fourth review, by maintainer decision under the round limit.
- **`verification_id` confirmed:** `issue-236-2026-12-28-hum3-briefs-review`.
- **Model-diversity check:** unavailable.
- **Outcome:** Confirmed.
- **Discrepancies found:** N1 to N3, all non-material.
- **Corrections completed:** none.
- **Human decision required:** none on the findings.
- **Review date:** 2026-12-28.

## State for head `f47ec27448cfeb49ac0c385dd4472875b5e809e3`
- **P-2026-12:** `Verified` with `Last verified` 2026-12-28 is **confirmed** for this exact head.
- **P-2026-13:** `Verified` with `Last verified` 2026-12-28 is **confirmed** for this exact head.

**Outcome: Confirmed**
