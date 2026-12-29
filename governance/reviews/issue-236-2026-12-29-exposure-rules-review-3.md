# Issue #236, rules on the exposure: independent review 3

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6`. I am a Claude-family model, in a session separate from reviews 1 and 2.
- **Author:** `claude-opus-5-6` wrote the change, its records and the corrections.
- **Same-model limit:** author and reviewers are all Claude-family. Most corrected words were proposed by reviewers 1 and 2, other sessions of my model. I checked them as I did the author's.
- **Finished:** 2026-12-29, 20:56 UTC (`date -u`, run just before writing this report).
- **Head:** `9706b1c6c4fad88f24d908799f06b20b71c16608`. **Base:** `main` at `57381e12c8e008058bc695a813d6297fc26313af`. Corrections read: `8ef606e..9706b1c`.

## Start-of-work declaration

- **Role:** independent reviewer. Issue #236, governance change procedure. Read-only.
- **Read in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, `governance/independent-review.md`, the skill, *Consistent and Not informative* with its subsections, review 2, the implementation record, the work record, the 2026-12-29 entries of both pre-registration records, the proposal (draft 5).
- **Read in part:** review 1 (from its command table to the end), the changed passages of the card, node and state files, searches of the register and the gap maps.

## Commands and results

| Command (in `/tmp/rv254-3`) | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Passed |
| `python3 tools/hypothesis_register.py check` | Register matches `research/hypotheses/` |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh |
| `python3 tools/repository_gate.py ... --base 57381e1... --head HEAD` | Passed |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |

The worktree stayed clean. My script is `/tmp/rv254-3-scratch/chk.py`.

## The findings of review 2

| Finding | Corrected at every place named | Corrected text true | Departure stated |
| --- | --- | --- | --- |
| M1, the permission for a new entry without its limit | Yes, all three, word for word | Yes. The same fault is now in a fourth summary (M1 below) | None to state |
| N1, checking time | Yes | Yes, as far as records and the proposal show | None to state |
| N2, the note on P-2026-37 in the file list | Yes | Yes, it matches the card diff | None to state |
| N3, duties for the ten REQ-1 rows | Yes | Yes (one gap-map row for REQ-1; wording, N1 below) | None to state |
| N4, matter 1 in the table | Yes | Yes | None to state |
| N5, the N3 departure | Yes | Yes | None to state |

## What I checked for each item

1. **Findings of review 2:** the table above. The replacement texts were found verbatim by script or in the diff.
2. **Other added or rewritten sentences:**
   - The section *Independent review* agrees with the review 2 report: head, outcome, one material and five smaller findings, the unchanged playbook and the stated position.
   - The departures table of review 1 (the N3 quotation) is accurate.
   - In the account of the 20:53 decision, the commit order fits (the commit is at 20:54:03). Its content I cannot check.
   - The new `primary_flow` wording has the fault in M1.
3. **Playbook:** `governance/hypothesis-evaluation.md` is the same blob at `1e01ed0` and at head (`807f31f1...`).
4. **Commands:** as above.

No source use changed, so I opened no original. The claim check is `not checked`.

## Material findings

### M1. The work record's new exception has no limit, the fault that review 2 named

- **Location:** `governance/work-records/2026-12-29-issue-236-exposure-rules.toml`, line 3, `primary_flow`.
- **Present text:**

  > with an exception for a dated entry of the record that the maintainer approved before the labelling; neither applies to an occurrence matrix

- **Evidence:**
  - The playbook lets an approved entry say how a difference is read only where the measure shows both conditions alike or is reported for neither.
  - It also says: "A new entry of this kind treats a difference for and against the hypothesis the same way."
  - As written, any approved dated entry can make an exception, including a one-sided one. Review 2 rated this omission material in three summaries. The correction of this round added it in a fourth.
- **Weight:** the playbook governs, a work record is unlikely to be what a labeller reads, and no label changes today. I rate it material because your criterion covers a dropped condition, and for consistency with review 2.
- **Replacement** (I checked that the file still parses as TOML):

  > except as a dated entry of the record, approved by the maintainer before the matrix is labelled, may say for a difference where the measure shows both conditions alike or is reported for neither, a new entry of this kind treating a difference for and against the hypothesis the same way, and except for the comparison rule of the HUM-3 record for AI-written prose, which stays in force; neither new item applies to an occurrence matrix

- **Where to apply:** this one place. Then rebuild and verify Repository Intelligence.

## Non-material points

Both are in `governance/reviews/issue-236-2026-12-29-exposure-rules-implementation.md`.

- **N1, line 54.** "for their rows" follows a mention of both the HUM-3 occurrence matrix and the ten REQ-1 rows.
  - **Present:** "The duties of the card and of the gap map for their rows are met"
  - **Replacement:** "The duties of the card and of the gap map for the ten rows of REQ-1 are met"
- **N2, line 92.** In this record "the comparison rule" means *The comparison* of the HUM-3 entry, but here it means *The conditions compared*.
  - **Present:** "gave the comparison rule without its exception and without the matrices it leaves out"
  - **Replacement:** "gave the rule on the conditions compared without its exception and without the matrices it leaves out"

## Matters for the maintainer

- **Round limit:** this is another `Corrections required`. The 20:53 choice, as recorded, allowed one reading "this time" and no standing permission. So the next step is yours: correct, accept with a recorded limit, or stop. A limited acceptance is not `Confirmed`.
- **My position:** the fix for M1 is one phrase in the work record and touches no rule, label or list. I would correct it.
- **The options on the card:** the record lists three, all about further readings. It does not say whether "accept with a recorded limit" or "stop", which the procedure names, were put to you.
- **Approved wording:** I have no new defect to add to the matters of reviews 1 and 2.

## Limits of this review

- **Approval and decision:** I could not see the 12:47 request, the 20:08 answer or the 20:53 card. The times, options and wording are the author's account. Unattributed background text in my session mentioned a choice of "Цього разу" on such a card. I did not use it as evidence.
- **Originals and briefs:** no originals were opened and no briefs read, beyond one search for time limits.
- **Reading minimum:** `evidence/README.md` and `evidence/SOURCES.md` were not read. No source, brief or registry row changes, but the role's minimum is not fully met. `CONTRIBUTING.md` was not read because no PR is opened here.
- **Not checked:** whether review 2 was filed exactly as returned; whether remote `main` moved.
- **Not tested:** the expected label changes, and whether the rules reduce disagreement between labellers.
- **Scope:** corrections and what they touch, not the whole change. This is not a model-diversity check.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6`, session of #236.
- **Independent reviewer:** `independent-reviewer` role.
- **Reviewer model ID and session:** `claude-sonnet-5-6`, a new session in worktree `/tmp/rv254-3`.
- **Access to the author's notes or session:** none.
- **Flow reviewed:** governance change procedure (method change of `governance/hypothesis-evaluation.md`).
- **Materials independently checked:** as under *Start-of-work declaration*.
- **Originals opened:** none; no source use changed.
- **Numbers recomputed:** playbook equality by blob hash; test count and gate results by running them.
- **Rival selection, predictions and diagnostic conclusions:** not applicable; no assessment changes.
- **Full-check scope and sample:** every added or rewritten passage of the corrections. No other source use changed, so there was nothing to sample.
- **Review round:** 3, after the maintainer's decision following two `Corrections required`.
- **verification_id:** not applicable.
- **Model-diversity check:** not applicable to this change.
- **Outcome:** Corrections required.
- **Discrepancies found:** M1; N1 and N2.
- **Corrections completed:** none yet.
- **Human decision required:** yes, under the round limit; also confirmation of how the approval was read.
- **Review date:** 2026-12-29.

## Outcome

**Corrections required**
