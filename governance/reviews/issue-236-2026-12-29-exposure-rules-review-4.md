# Issue #236, rules on the exposure: independent review 4

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6`. I am a Claude-family model.
- **Author:** `claude-opus-5-6` wrote the change, its records and the corrections.
- **Same-model limit:** author and reviewers are all Claude-family. Most corrected words were proposed by reviewers 1, 2 and 3, other sessions of my model. I checked them as I did the author's.
- **Finished:** 2026-12-30, 12:43 UTC (`date -u`, run just before writing this report).
- **Head:** `cd0dbf56f11a54181afa14c15b3ab7ef4a95eaf2`. **Base:** `main` at `57381e12c8e008058bc695a813d6297fc26313af`. Corrections read: `9706b1c..cd0dbf5`.

## Start-of-work declaration

- **Role:** independent reviewer. Issue #236, governance change procedure. Read-only.
- **Read in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, `governance/independent-review.md`, both skills, *Consistent and Not informative* with its subsections, review 3, the implementation record, the work record, the 2026-12-29 entries of both pre-registration records, the proposal (draft 5).
- **Read in part:** review 2 (findings table onwards), the HUM-3 record (parts 3.3 and 3.4), the HUM-3 card and occurrence matrix, the diffs of the card, register, memory and CHANGELOG, the record template.

## Commands and results

All were run in `/tmp/rv254-4`.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Passed |
| `python3 tools/hypothesis_register.py check` | Register matches `research/hypotheses/` |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 57381e12c8e008058bc695a813d6297fc26313af --head HEAD` | Passed |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `git diff --check 9706b1c..HEAD` | One trailing space (N1) |

The worktree stayed clean. My script is `/tmp/rv254-4-scratch/chk.py`.

## The findings of review 3

| Finding | Corrected at every place named | Corrected text true | Departure from the reviewer's words |
| --- | --- | --- | --- |
| M1, the exception in `primary_flow` without its limit | Yes, the one place | Yes | None. The new file equals the old one with exactly that replacement, and it parses as TOML |
| N1, "for their rows" | Yes | Yes | None |
| N2, "the comparison rule" | Yes | Yes | None |

No departure, so the record needs no table for review 3. Its sentence "applied in the reviewer's words" is true.

## What I checked for each item

1. **Findings of review 3:** the table above, checked by script.
2. **Other added or rewritten sentences:**
   - **M1 against the playbook.** The new wording of `primary_flow` carries the limit on an approved entry, the two-sided condition for a new entry, the kept HUM-3 comparison and the occurrence exclusion. It agrees with the summaries in the CHANGELOG, the handoff and the implementation record. The kept comparison stands in part 3.2, on AI-written prose, so that description is right.
   - **N1 narrows a sentence, and nothing is lost.** *After a rule change* says that where the maintainer agrees no label can change, the change applies from merge. No HUM-3 occurrence row rests its direction or code on a subgroup result, and the element rules do not apply to that matrix. So it has no duty left to defer.
   - **The paragraph on review 3** matches that report: date, head, model, outcome, what M1 was, and "last row of the table above".
   - **The paragraph on the 12:40 decision** is consistent with the commit times (commit at 12:41:09 UTC). What was on the card I cannot check.
   - **Work record.** `independent_review = "Corrections required"` matches review 3 at this head.
3. **Playbook:** `governance/hypothesis-evaluation.md` is the same blob (`807f31f1...`) at `1e01ed0` and at head.
4. **Commands:** as above.

No source use changed, so I opened no original. The claim check is `not checked`.

## Material findings

None.

## Non-material points

Both are in `governance/reviews/issue-236-2026-12-29-exposure-rules-implementation.md`.

- **N1, lines 98 and 99.** No blank line separates the paragraph on review 3 from the next decision, so they render as one paragraph. Line 98 also ends in a space.
  - **Present:** "M1, N1 and N2 are applied in the reviewer's words. " followed at once by the line "**Decision of the maintainer** (2026-12-30, 12:40 UTC, on a card in the project)."
  - **Fix:** delete the space after "words." and insert one empty line before "**Decision of the maintainer** (2026-12-30".
- **N2, line 96, last sentence.** Once the work record takes the outcome of this review, this sentence will point to the wrong reading. The reading allowed at 20:53 was review 3.
  - **Present:** "The card did not name stopping. The work record gives the outcome."
  - **Replacement:** "The card did not name stopping. Review 3, below, gives the outcome of that reading."
  - Line 99 ("The work record gives the outcome of that reading.") is right once the work record is updated.

## Matters for the maintainer

- **Order of steps.** The corrections of review 3 were committed on 2026-12-29 at 20:59 UTC (`43c4c42`), before the 12:40 card of 2026-12-30. No new review round started before your choice, and the card, as recorded, offered stopping. The record does not say in words that the corrections were already made.
- **Positions.** The paragraph on the 20:53 decision records the author's and the reviewer's positions. The paragraph on the 12:40 decision does not say which findings and positions were put to you. The procedure asks that they go to you, and I cannot see whether they did.
- **If N1 or N2 is applied,** those lines change after this review. As recorded, your 12:40 choice allowed one reading.
- **Before the pull request:** the work record still says `Corrections required`. It needs the outcome of this review, with this report filed, Repository Intelligence rebuilt and the gate rerun.
- **Approved wording:** I have no new defect to add to the matters of reviews 1 and 2.

## Limits of this review

- **Approval and decisions:** I could not see the 12:47 request, the 20:08 answer or either card. Times, options and wording are the author's account. Unattributed background text in my session mentioned choices of "Цього разу" and "Звірити ще раз" on such cards. I did not use it as evidence or as approval.
- **Originals and briefs:** none opened or read.
- **Reading minimum:** `evidence/README.md` and `evidence/SOURCES.md` were not read. No source, brief or registry row changes, but the role's minimum is not fully met. `CONTRIBUTING.md` was not read because no PR is opened here.
- **Not checked:** whether review 3 was filed exactly as returned, and whether remote `main` has moved (I did not fetch). The local `main` branch in the repository is older (`eb69246`); `origin/main` is at the stated base `57381e1`.
- **Not tested:** the expected label changes, and whether the rules reduce disagreement between labellers.
- **Scope:** the corrections and what they touch, not the whole change. This is not a model-diversity check.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6`, session of #236.
- **Independent reviewer:** `independent-reviewer` role.
- **Reviewer model ID and session:** `claude-sonnet-5-6`, the session in worktree `/tmp/rv254-4`.
- **Access to the author's notes or session:** none.
- **Flow reviewed:** governance change procedure (method change of `governance/hypothesis-evaluation.md`).
- **Materials independently checked:** as under *Start-of-work declaration*.
- **Originals opened by the reviewer:** none; no source use changed.
- **Numbers recomputed:** playbook equality by blob hash; the replacements by script; test count and gate results by running them.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable; no assessment changes.
- **Full-check scope and sampled uses:** every added or rewritten passage of the corrections. No other source use changed, so there was nothing to sample.
- **Review round:** 4, on the maintainer's decision under the round limit.
- **verification_id confirmed by this review:** not applicable.
- **Model-diversity check:** not applicable to this change.
- **Outcome:** Confirmed.
- **Discrepancies found:** N1 and N2, both non-material.
- **Corrections completed:** those of review 3 (M1, N1, N2).
- **Human decision required:** confirmation at the merge of how the approval was read, and the merge itself.
- **Review date:** 2026-12-30.

## Outcome

**Confirmed**
