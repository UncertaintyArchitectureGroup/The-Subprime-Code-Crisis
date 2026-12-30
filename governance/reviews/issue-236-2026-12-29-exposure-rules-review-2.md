# Issue #236, rules on the exposure: independent review 2

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6` (Claude family), a session separate from review 1.
- **Author:** `claude-opus-5-6` wrote the change, its records and the corrections. Most words of the corrections were proposed by reviewer 1, another session of my model.
- **Same-model limit:** author, reviewers and me are all Claude-family models. I checked reviewer 1's sentences as I did the author's, and found faults in some of them (M1, N1).
- **Finished:** 2026-12-29, 20:22 UTC (`date -u`, run just before this report was sent).
- **Head:** `8ef606eb2ed06503d03f2d2e507d31dd16fac040`. **Base:** `main` at `57381e12c8e008058bc695a813d6297fc26313af`. Corrections read: `1e01ed0..8ef606e`.

## Start-of-work declaration

- **Role:** independent reviewer. Issue #236, governance change procedure. Read-only.
- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, `governance/independent-review.md`, both skills (as given to me)
  - *Consistent and Not informative* in the playbook
  - the review 1 report and the implementation record
  - the entries of 2026-12-29 in both pre-registration records, the C2 record, and the proposal (draft 5)
- **Read in part:** the HUM-3 record (3.1 to 3.7), the HUM-3 card, the Requirements node, the register, `CHANGELOG.md`, `governance/memory.md`, the REQ-1 and HUM-3 labelling records.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Passed |
| `python3 tools/hypothesis_register.py check` | Register matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | Fresh |
| `repository_gate.py ... --base 57381e1 --head HEAD` | Passed |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |

The worktree stayed clean. My scripts are `/tmp/rv254-2-scratch/cmp.py` (playbook against the proposal) and `/tmp/rv254-2-scratch/chk.py` (reviewer 1's replacement texts in the files).

## The findings of review 1

| Finding | Corrected at every place named | Corrected text true | Departure stated |
| --- | --- | --- | --- |
| M1, remedy parts without a source | Yes | Yes | No departure |
| M2, Requirements node | Yes, both passages and the register | Yes | No departure |
| M3, summaries of *The conditions compared* | Yes, all three | What it says is right, but a condition is still missing (M1 below) | No departure |
| M4, subgroup duty | Yes, all four and the register | Yes | No departure |
| M5, gap-map deferral | Yes | Yes; REQ-1's ten rows are not covered (N3) | No departure |
| N1, P-2026-37 in the card | Yes | Yes; the record's file list was not updated (N2) | No departure |
| N2, the "see *Next*" pointer | Yes | Yes | No departure |
| N3, sentence to remove from labellers' copies | Yes | Yes | Slightly reworded, table says "None" (N5) |
| N4, "texts below" | Yes | Yes | No departure |
| N5, C1 record files | Yes | Yes: no C1 card has a record file | No departure |
| N6, signal classification | Yes | Yes: the proposal does not name one | No departure |
| N7, "each with its own request" | Yes | Yes | No departure |

## What I checked for each item

1. **Findings of review 1:** the table above.
2. **Other added or rewritten sentences:**
   - The new points under *What is not settled* hold against the playbook, `research/workflow.yaml` and *After a rule change*, except for the wording in N1.
   - The section *Independent review* of the record agrees with the review 1 report, except for N4 and N5.
   - The work record's `Corrections required` matches review 1.
   - `state.toml` of HUM-3 and REQ-1, the generated register, the card and the node agree with each other.
3. **Playbook:** `governance/hypothesis-evaluation.md` is identical at `1e01ed0` and head. By my script the three quoted texts of the proposal are each in it once, the replaced sentence is in and the old one out, and the rest equals the base file, white space aside.
4. **Commands:** as above.

No source use changed, so I opened no original, and the claim check is `not checked`.

## Material findings

### M1. The summaries state the permission for a new entry without its limit

- **Evidence:**
  - The playbook says an approved entry may say how "such a difference" is read, meaning one where the measure "shows both alike, or is reported for neither".
  - It then says: "A new entry of this kind treats a difference for and against the hypothesis the same way."
  - All three summaries give the permission and leave out that sentence, so a reader could take a one-sided entry to be allowed. The next lists and entries (COD-1) are still to be written.
  - `CHANGELOG.md` also drops "reported for neither". `memory.md` says "another case", which is wider than the rule.
- **Judgment:** no label changes by this today, since no new entry exists or is proposed. I call it material because your criterion covers a summary that drops a condition so that a reader would apply the rule wrongly, and this condition is the rule's guard against bias. These words are largely the ones reviewer 1 proposed.

**`CHANGELOG.md:7`**

Present text:

> An entry of the pre-registration record that the maintainer approves before the labelling may say how a difference between conditions alike in the exposure is read. The comparison rule for AI-written prose in the HUM-3 record stays in force. Neither rule applies to an occurrence matrix.

Replacement:

> A dated entry of the pre-registration record that the maintainer approves before the matrix is labelled may say how a difference between conditions is read where the source's measure shows both alike in the exposure or is reported for neither; a new entry of this kind treats a difference for and against the hypothesis the same way. The comparison rule for AI-written prose in the HUM-3 record stays in force. Neither of the two new rules applies to an occurrence matrix.

**`governance/memory.md:20`**

Present text:

> (an approved entry of the record may say how another case is read, and the comparison rule of the HUM-3 record for AI-written prose stays in force; neither rule applies to an occurrence matrix)

Replacement:

> (a dated entry of the record, approved by the maintainer before the matrix is labelled, may say how a difference is read where the source's measure shows both conditions alike or is reported for neither, and a new entry of this kind treats a difference for and against the hypothesis the same way; the comparison rule of the HUM-3 record for AI-written prose stays in force; neither of the two new rules applies to an occurrence matrix)

**`governance/reviews/issue-236-2026-12-29-exposure-rules-implementation.md:31`**

Present text:

> An approved entry of the record may say how such a difference is read; the comparison rule of 3.2 of the HUM-3 entry of 2026-12-28 stays in force

Replacement:

> A dated entry of the record, approved by the maintainer before the matrix is labelled, may say how a difference is read where the measure shows both conditions alike or is reported for neither, and a new entry of this kind treats a difference for and against the hypothesis the same way; the comparison rule of 3.2 of the HUM-3 entry of 2026-12-28 stays in force. Neither this item nor *An exposure with several elements* applies to an occurrence matrix

Then rebuild Repository Intelligence.

## Non-material points

All line numbers below are in the implementation record.

- **N1, line 65.** "No registered source measures checking time, so no label depends on it today." Some sources do record time spent checking (P-2026-42, time on the review page). The HUM-3 labelling record's claim is about the time *available*.
  - **Fix:** "No registered source records the checking time available to a receiver (some record the time spent), so no label depends on it today."
- **N2, line 46.** The list of card changes omits the passage that the corrections added.
  - **Fix:** replace "(the note on P-2026-14 and the paragraph on what comes next)" with "(the notes on P-2026-14 and P-2026-37 and the paragraph on what comes next)".
- **N3, line 54.** The record does not say when the gap map names the missing element for REQ-1's ten rows that are not labelled again. The new sentence on line 53 covers only the matrices that are.
  - **Present:** "The duty of the card to name the missing element of their rows is met in the change that labels P-2025-16 again, because it is one card."
  - **Fix:** "The duties of the card and of the gap map for their rows are met in the change that labels P-2025-16 again, because it is one card and one gap-map row."
- **N4, line 81.** The table covers matters 2 to 5 and is silent on matter 1, the confirmation of how the approval was read.
  - **Fix:** add the row "| Matter 1: how the approval was read | Stays with the maintainer, to be confirmed at the merge; see *Approval* | — |".
- **N5, line 80.** "None" is not quite right for N3: "That sentence of the REQ-1 entry" became a quotation of the sentence.
  - **Fix:** replace the last cell with "None, except that for N3 the sentence is quoted".

## Matters for the maintainer

- **Round limit:** this is the second `Corrections required` on this change. Under `governance/independent-review.md` the author does not start a third round alone. You decide whether to correct, accept with a recorded limit, or stop.
- **Position:** the fix for M1 is three sentences and touches no rule, label or list. I would correct it and have only those lines read again.
- **Review 1's matters 1 to 5** still stand. I have no new defect in the approved wording to add.

## Limits of this review

- **Approval:** I could not see the request or the answer. The times, the content of the request, the two threads and the reading of the words are the author's account. Unattributed background text in my session quoted a similar message and other project messages; I did not use it as evidence.
- **Originals:** none opened. N1 rests on briefs and records.
- **Partial reading:** `evidence/README.md` and `evidence/SOURCES.md` were not read, and neither were the briefs, beyond searches. No source, brief or registry row is changed, but the role's reading minimum is not fully met. `CONTRIBUTING.md` was not read because no PR is opened here.
- **Not checked:** whether review 1 was filed exactly as returned; the items "carried from #251" beyond a search of that record; whether remote `main` moved.
- **Not tested:** the expected label changes, and whether the rules reduce disagreement between labellers.
- **Scope:** I checked the corrections and what they touch, not the whole change again. This is not a model-diversity check.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6`, session of #236.
- **Independent reviewer:** `independent-reviewer` role.
- **Reviewer model ID and session:** `claude-sonnet-5-6`, a new session in worktree `/tmp/rv254-2`.
- **Access to the author's notes or session:** none.
- **Flow reviewed:** governance change procedure (method change of `governance/hypothesis-evaluation.md`).
- **Materials independently checked:** as under *Start-of-work declaration*.
- **Originals opened:** none; no source use changed.
- **Numbers recomputed:** playbook text equality by script; the test count and gate results by running them.
- **Rival selection, predictions and diagnostic conclusions:** not applicable; no assessment changes.
- **Full-check scope and sample:** every added or rewritten passage of the corrections. No other source use changed, so there was nothing to sample.
- **Review round:** 2.
- **verification_id:** not applicable.
- **Model-diversity check:** not applicable to this change.
- **Outcome:** Corrections required.
- **Discrepancies found:** M1; N1 to N5.
- **Corrections completed:** none yet.
- **Human decision required:** yes, under the round limit; also confirmation of the approval reading.
- **Review date:** 2026-12-29.

## Outcome

**Corrections required**
