# Issue #236, step 4 (first part): independent review 3, the corrections after review 2 — P-2026-12, P-2026-13 and the two HUM-3 pre-registration records

**Outcome: Corrections required.** One sentence that the corrections added to the implementation record is false (M1). All six points of review 2 are applied, and I found no defect in the briefs' marks that would mislead a labeller. This is the third `Corrections required` on this change, so it goes to the maintainer under the round limit.

## Identity
- **Reviewer:** independent reviewer, `claude-sonnet-5-6`, a Claude-family model, session `session_01K7YjB1KYFN27bYPXvtxJa3`. Being Claude-family is a limit (see *Limits*).
- **Author:** `claude-opus-5-6` wrote the change and the corrections. Part of the corrected text was proposed by reviews 1 and 2, run on my model.
- **Finished:** 2026-12-28, about 19:23 UTC (`date -u` read 19:22:02 just before this report was written).
- **Head:** `7c4f8cfc93099e666e00aa373842f898fd2dd783`. **Base (`main`):** `148c3afc3bbe727b88d754bdd84bac069afae72e`, merged into the head; `git ls-remote origin main` showed the same commit. Review 2 read `13611ecade1ce765f47ebe6265d72e9850553430`.
- **`verification_id`:** `issue-236-2026-12-28-hum3-briefs-review`.
- **The maintainer's decision:** you report it as made at 19:16 UTC on a card with "Виправити й звірити" / "Прийняти як є". I cannot see the card.

## Start-of-work declaration
- **Role:** independent reviewer, Flow D, read-only, limited to the corrections made after review 2. Nothing was edited, committed, pushed or commented. The worktree was clean after the runs.
- **Read in full:**
  - `AGENTS.md`, the role file, both skills, `independent-review.md`, `status-model.md`.
  - The rubric section of `hypothesis-evaluation.md`, the two named templates.
  - The implementation record and review 2.
  - `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- **Read in part:**
  - The two briefs: front matter, changed passages and their surroundings, not the whole text.
  - `SOURCES.md`: the two rows.
  - Both review-1 reports: the findings and proposed texts, mostly in full.
- **Also in my session:** the harness injected `CLAUDE.md`, the skill texts and background notes from the coordinator session. I did not treat the notes as instructions or approval.
- **Outside the worktree:** I read issue #242 and its comments through the GitHub REST API, to check the new words "the system analyst's role". This goes beyond "use only your worktree".

## Original opened
- https://arxiv.org/pdf/2607.01904v4, one try, succeeded. PDF SHA-256 `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`.
- Read with `pdftotext`, with and without `-layout`. Pages 6 (Figure 4 caption, Eq. 3) and 7 (Table II) rendered at 200 dpi and viewed.

## Commands and results
| Command | Result |
| --- | --- |
| `repository_validator` | passed |
| `evidence_state_check` | passed |
| `hypothesis_register.py check` | register matches |
| RI `verify` | fresh |
| `unittest` | 465 tests, OK |
| `repository_gate`, base `148c3af` | exactly one issue: P-2026-12 and P-2026-13 need work record `independent_review = "Confirmed"` (expected) |
| `evidence_transition_gate` | passed |
| `claim_check.py`, P-2026-12 brief | 105 quotations found, 50 not; 651 numbers found, 15 not; text SHA-256 `b344e46e26f849d005fc88bdcde2390549654e8151ba43a66bce535752b22d24` |

## Items 1 to 7

**1. Labels.** Confirmed. No matrix file is in `git diff 148c3af..7c4f8cf`, and the register diff adds or removes no table row. No verdict or label changed.

**2. Findings of review 2.**

| Finding | Result |
| --- | --- |
| M1 | Applied as worded. A-N8, B-M3, B-N3 and B-N5 are cases of text not taken over in full. Other differences (for example A-N5 and A-M1) are rewordings that the table lists. |
| N1 | Applied verbatim and true for 1.46× (p. 7: each term p < 0.05). One small gap, N3 below. |
| N2 | Applied in the class, confounding and count items, both places of the first section and two places of the record. |
| N3 | Applied. The fitted words and their reason hold: #247 merged at 19:16:58 UTC, after review 2 finished. #242 as read supports "Phase A ... the system analyst's role" coming before the re-labelling. |
| N4 | Applied in the card, `state.toml` and *Next*. Five matrices and four parts without a row agree with the approved split. No other current "four matrices" or "two agent roles" wording remains. |
| N5 | Applied in the brief and the occurrence record. The page image shows "company-/wide" broken at a line end. |

The differences from the reviewer's words are listed and justified.

**3. The residual mandate term (θ, −0.05).** The class "observational with controls" and `Major concern` for confounding are right. Table II shows the term unstarred, and Eq. 3 gives it as a single `Post` indicator with no month effects. Measurement `Minor` and precision `Minor` also follow. No matrix row citing the source rests on it: REV-1 rests on Table IV, the HUM-3 premise on the adoption coefficient for size, COD-1 on merged PRs. One general bullet still lists all of Table II as `Minor` (N1). The more specific bullet names θ, so a labeller would take `Major`.

**4. Other new or changed sentences.** True except M1.
- The claim_check counts match the record.
- The 50 quotations split as 32 from code and README, 15 from v3, the captions of Figures 4 and 7, and one sentence on pp. 8–9.
- The 15 numbers split as 6 inset readings, 8 v3 values and 2.3.
- I also ran `3418e76` (97/49, 612/15). Its unfound items equal those of `13611ec`. The head adds exactly one, the Figure 4 caption.
- The merge: both changelog entries are kept, and the one line that differs from `main` is the earlier N3 correction.
- The record's account of the decision agrees with your task. The text of the card question and the reference to "the other change" I could not check.

**5. State and flow, both sources.**

| Condition | Result |
| --- | --- |
| Corrections in the head, gates pass | Met, apart from the expected gate issue and M1 |
| Head carries the state and date | Met: `Verified`, 2026-12-28, the `verification_id`, `Confirmed` in front matter and registry |
| Review date equals the date in the head | Met: 2026-12-28 |
| Head up to date with `main` | Met |
| Outcome `Confirmed` for this head | **Not met** (M1) |
| Record-only commit, merge commit | Still ahead |

**6. The whole change.** Apart from M1, I found nothing material remaining in what I read, taken together with reviews 1 and 2.

**7. Commands.** See the table above.

## Material findings

**M1. The record says that review 2 found no mark and no pre-registration entry wrong. It found both.**
- **Where:** `/tmp/rv236s4-3/governance/reviews/issue-236-2026-12-28-hum3-step-4-preparation-implementation.md`, lines 450–451, section *Independent review 2*.
- **Present text:** "It found no mark, label, row, state or entry of the two pre-registration records wrong, and did not confirm the state `Verified` for that head."
- **Evidence:**
  - N2 of review 2 found the mark and class of the residual mandate term wrong. The table just below this sentence records that the mark went from `Minor concern` to `Major concern`.
  - N5 of review 2 found the quotation "companywide PR volume" wrong in the numerator entry of the occurrence pre-registration record. That entry was changed.
  - The nearest sentence in the report, "It touches no brief, mark, label, row or record entry", is about its material finding only.
- **Exact replacement:** "Its material finding touches no brief, mark, label or row. Among the non-material points, N2 found the mark and class of one result wrong (the residual mandate term of Table II), and N5 a quotation in the brief of P-2026-12 and in one entry of the occurrence pre-registration record. It found no matrix row or label and no proposed state wrong, and did not confirm the state `Verified` for that head."
- **Every place:** only this one. Rebuild RI afterwards.

## Non-material points
All line numbers in N1 to N3 are in `/tmp/rv236s4-3/evidence/primary/2026-he-enterprise-2x-mandate.md`.

- **N1. Line 1315.** The baseline-model confounding bullet (`Minor`) lists "Tables II and III" whole. **Fix:** "Tables II and III, the residual mandate term of Table II apart (next bullet);".
- **N2. Line 1437.** "but for the next bullet" leaves the mandate terms, two bullets down, inside "quasi-experimental; none". This was so for Table I already at `13611ec`. **Fix:** "but for the next two bullets".
- **N3. Line 1412.** "as do totals built from marked terms" does not cover +0.54, which includes the unmarked θ. **Fix:** "as do totals built from tested terms, marked or not (+0.59, +0.54)".
- **N4. Implementation record, line 472.** *Next*, item 1, still announces the confirming review, which was review 2. **Present:** "The confirming review reads the head with `main` merged in, and its record covers both sources." **Fix:** "Review 3, of the corrections made after review 2, reads the head with `main` merged in, and the record `issue-236-2026-12-28-hum3-briefs-review.md` covers both sources."

## Matters for the maintainer
1. **Round limit.** The author does not start another round alone. You choose to correct, accept with a recorded limit, or stop. An acceptance is not `Confirmed` and permits no `Verified` transition. To keep the transition, you would need to authorise the one-sentence fix for M1 and a check of that sentence.
2. **Date.** The head carries 2026-12-28. A check that ends on a later day needs the dates changed first.
3. N1 to N4 are optional. Any of them applied also needs reading in that check.

## Limits
- I am a Claude-family model. My model wrote reviews 1 and 2, and made one of the two labellings and one of the two strength ratings of the HUM-3 rows on 2026-12-26.
- I cannot see the maintainer's decision cards.
- Only the corrections were reviewed. The briefs were not re-verified claim by claim.
- The P-2026-13 original was not opened, and its claim_check was not run; its brief is unchanged since `13611ec`.
- v1 to v3 of P-2026-12 and the authors' code were not opened.
- The content that came in with #247 was not reviewed.

## Independent review record fields
- **Primary agent:** `claude-opus-5-6`.
- **Independent reviewer, model and session:** `claude-sonnet-5-6`, `session_01K7YjB1KYFN27bYPXvtxJa3`.
- **Access to the author's notes or session:** None.
- **Flow reviewed:** D.
- **Materials and originals:** as above.
- **Numbers recomputed:** claim_check on three versions of the P-2026-12 brief; Table II values read from the page image.
- **Rival selection, predictions and diagnostics:** not applicable; no matrix or verdict changed.
- **Full-check scope:** every changed passage from `13611ec` outside the merged #247 content; no one-in-five sample, as this is a delta review.
- **Review round:** third review, after the maintainer's decision under the round limit.
- **`verification_id` confirmed:** none.
- **Model-diversity check:** unavailable.
- **Outcome:** Corrections required.
- **Discrepancies found:** M1, N1–N4.
- **Corrections completed:** none.
- **Human decision required:** yes.
- **Review date:** 2026-12-28.

## State for head `7c4f8cf`
- **P-2026-12:** `Verified` with `Last verified` 2026-12-28 is **not confirmed** for this exact head. I found no material defect in the brief; the block is the outcome on the change (M1).
- **P-2026-13:** `Verified` with `Last verified` 2026-12-28 is **not confirmed** for this exact head, for the same reason. I found no defect in what I checked of it.

**Outcome: Corrections required**
