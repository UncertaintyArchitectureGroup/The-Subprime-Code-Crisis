# Issue #236, rules on the exposure: independent review 1

- **Reviewer:** `independent-reviewer` session, `claude-sonnet-5-6` (Claude family).
- **Author:** `claude-opus-5-6`, who wrote the change, its records and most of the present rule text. Rows are by `claude-fable-5-2`.
- **Same-model limit:** the three red teams on the drafts were my model, and some approved sentences are in their words. I did not take them as right for that reason.
- **Finished:** 2026-12-29, 20:17 UTC (`date -u`, run just before this report was sent).
- **Head:** `1e01ed0e357f4fc29ae327eca5dfc8dc2d9af4cc`. **Base:** `main` at `57381e12c8e008058bc695a813d6297fc26313af`.

## Start-of-work declaration

- **Role:** independent reviewer. Issue #236, under the governance change procedure. Read-only.
- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`
  - the role file, both skills (as given to me) and `governance/independent-review.md`
  - *Consistent and Not informative*, *Coherence line*, *Occurrence parts* and *Derived verdicts*
  - the change's diff without `agent-context.json`, the implementation record and the work record
  - the HUM-3 pre-registration record, the general part, REQ-1 and post hoc entries of the C2 record, and both labelling records
  - the proposal and the three red-team reports
- **Read in part:** `governance/memory.md`, `templates.md`, the HUM-3 card, the register, briefs and labellers' reports.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Passed |
| `python3 tools/hypothesis_register.py check` | Register matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | Fresh |
| `repository_gate.py ... --base 57381e1 --head HEAD` | Passed |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |

The worktree stayed clean. My comparison script is `/tmp/rv254-1-scratch/cmp.py`; the proposal and red-team copies are beside it.

## What I checked

1. **Playbook.** I took the four texts from the proposal as posted, applied them to the base file at the named places, and compared with head, white space aside. The two files are equal. The old sentence is gone and nothing else changed. No line in the changed region exceeds 79 columns.
2. **Lists.**
   - The elements, readings and additions match the approved table.
   - Both entries are marked `post hoc`, and older text is untouched.
   - One added sentence in the HUM-3 entry is false (M1).
3. **Texts in force.** I found no contradiction that the change creates outside the approved wording. The wording problems are under *Matters for the maintainer*. `AGENTS.md`, the templates, `strength-rater.md` and the skills contain no statement that the change makes false.
4. **Added sentences.** Findings M1 to M5 and the N points.
5. **Not changed.** Confirmed: the diff touches no matrix file and nothing under `evidence/`. No row, label, reason, strength, checklist mark, verdict, brief or source state changes. The generated register matches its sources.
6. **Commands.** As above.

No source use changes, so no original was opened and no claim check applies (`not checked`).

## Material findings

### M1. The HUM-3 entry says something false about parts without a source

- **Location:** `governance/reviews/issue-177-2026-12-17-hum3-preregistration.md:154`.
- **Present text:** "The remedy parts without a source get their lists with their other fields, before the first source for one of them is labelled (3.5)."
- **Evidence:**
  - By 3.5 of the same record, four parts have no row. These include the part of 3.3 (checkable representation).
  - This entry gives that part its list two paragraphs above.
  - 3.5 says that only "the last three" still need fields.
  - The sentence is not in the proposal.
- **Replacement:** "The three remedy parts that have no fields of their own yet (smaller batches, automated tests or checks before handoff, verification returned to the author) get their lists with their other fields, before the first source for one of them is labelled (3.5)."

### M2. The Requirements node still calls the answered question open

- **Location:** `research/hypotheses/nodes/REQ.md:136-139`, and the generated register, `report/appendices/mechanism-hypotheses.md:1465-1468`.
- **Present text:** "*What this reading rests on.* The exposure has two parts, a quick draft and assumptions in it that are found to be unresolved. Both labellers asked for both parts, and the rules do not say that they must. If a draft made with AI were enough, P-2025-15 and P-2023-04 would weaken REQ-1, P-2026-22 would weaken it or be mixed, and P-2024-04 would be mixed."
- **Evidence:**
  - "The rules do not say that they must" is now false.
  - The approved REQ-1 list has three elements, not two parts.
  - The sentences added below it contradict this passage.
- **Replacement:** "*What this reading rests on.* The labellers read the exposure as two parts, a quick draft and assumptions in it that are found to be unresolved. Both asked for both parts, and the rules of that labelling did not say that they had to. If a draft made with AI had been enough, P-2025-15 and P-2023-04 would have weakened REQ-1, P-2026-22 would have weakened it or been mixed, and P-2024-04 would have been mixed."
- **Also replace** the last added sentence ("On the same day the maintainer approved ... ([record](...)).") with: "On the same day the maintainer approved that a source must measure every needed element of the exposure, and that REQ-1 needs three: requirements drafted quickly with AI assistance, intent or domain assumptions left unresolved, and the mistaken assumptions identified independently before downstream failures are scored ([record](../../governance/reviews/issue-236-2026-12-29-exposure-rules-implementation.md))."
- Then rebuild the register.

### M3. Summaries of *The conditions compared* drop the conditions that keep P-2026-39

- **Locations:** `CHANGELOG.md:7` and the new 2026-12-29 entry at `governance/memory.md:20`.
- **Evidence:**
  - The rule lets an approved record entry say how a difference between conditions alike in the exposure is read.
  - It keeps *The comparison* of 3.2 in force.
  - It does not apply to occurrence matrices.
  - A reader applying either summary would set aside the `Weakens` row P-2026-39, where both conditions had AI-written prose.
- **Replacement, `CHANGELOG.md:7`:** "- *The conditions compared.* A difference between two groups or periods gives a direction only where they differ in the exposure. A result read against a threshold, a reference on the same items or a level that the source requires needs the exposure only in what is evaluated. An entry of the pre-registration record that the maintainer approves before the labelling may say how a difference between conditions alike in the exposure is read. The comparison rule for AI-written prose in the HUM-3 record stays in force. Neither rule applies to an occurrence matrix."
- **Replacement, `memory.md`:** after "A difference between conditions gives a direction only where they differ in the exposure" insert " (an approved entry of the record may say how another case is read, and the comparison rule of the HUM-3 record for AI-written prose stays in force; neither rule applies to an occurrence matrix)".
- **Also:** in the implementation record's table (line 31), replace "An approved entry of the record may say how another difference is read" with "An approved entry of the record may say how such a difference is read; the comparison rule of 3.2 of the HUM-3 entry of 2026-12-28 stays in force".

### M4. Summaries of the subgroup duty drop half of it

- **Evidence:** the playbook requires the number of subgroups examined **and whether the source corrected for it**, or a statement that the brief does not record this. A reader of these summaries would give only the number.

| Location | Present text | Replacement |
| --- | --- | --- |
| `CHANGELOG.md:8` | "Where a row rests on a subgroup result, the card gives the number of subgroups examined, or says that the brief does not record it." | "Where the direction or the code of a row rests on a subgroup result, the card gives the number of subgroups examined and whether the source corrected for it, or says that the brief does not record this." |
| Implementation record, line 20 | "the card gives the number of subgroups examined where a row rests on one." | "where the direction or the code of a row rests on a subgroup result, the card gives the number of subgroups examined and whether the source corrected for it, or says that the brief does not record this." |
| `research/hypotheses/HUM-3/card.md:1135` (register line 4611) | "and a duty to state how many subgroups were examined" | "and a duty to state how many subgroups were examined and whether the source corrected for it" |
| Work record, `primary_flow` | "a duty to give the number of subgroups examined" | "a duty to give the number of subgroups examined and whether the source corrected for it" |

### M5. The implementation record attributes a gap-map deferral to a rule that has none

- **Location:** `governance/reviews/issue-236-2026-12-29-exposure-rules-implementation.md:53`.
- **Present text:** "Until then they keep their labels, and their cards and gap maps need not yet meet the new duties (*After a rule change*)."
- **Evidence:** *After a rule change* defers only for "its card and its pre-registration record". It does not mention gap maps.
- **Replacement:** "Until then they keep their labels, and their cards and pre-registration records need not yet meet what the change asks of them (*After a rule change*). The duty of the gap map to name the missing element is met in the same change that labels them."

## Non-material points

- **N1.** `HUM-3/card.md`, about line 1001 (register 4477), still ends the P-2026-37 passage at "does not decide between them."
  - **Fix:** add "The maintainer approved on 2026-12-29 that use which the source does not separate from the use by another role does not measure the exposure, so `no-exposure` stands."
- **N2.** `HUM-3/card.md:949-950` says "(see *Next*)", but *Next* does not mention the time limit.
  - **Fix:** replace with "([record](../../governance/reviews/issue-177-2026-12-17-hum3-preregistration.md), entry of 2026-12-29)".
- **N3.** The REQ-1 entry says "Both labellers of 2026-12-29 read P-2025-16 so." The next labellers receive this record, and *After a rule change* withholds earlier readings.
  - **Fix:** add to *Next* in the implementation record: "That sentence of the REQ-1 entry goes on the list of passages removed from the labellers' copies."
- **N4.** Implementation record, line 17, says "the texts below", but only a summary follows.
  - **Fix:** "the texts of the proposal, summarised below".
- **N5.** `memory.md` says "COD-1, REV-1 and TST-2 need a record file with a list". The other C1 matrices (COD-2, REV-2, TST-1) have no record file either.
  - **Fix:** "Every C1 card needs a record file with a list before its rows are labelled; COD-1 is proposed first."
- **N6.** The proposal as posted does not state the signal classification that governance step 5 asks for. It does cover the existing rule, the gap, the alternatives and the migration.
  - **Fix:** after line 16 of the record add "The proposal as posted did not name this classification; it is given here."
- **N7.** Implementation record, line 42, adds "each with its own request", which the approved proposal does not say.
  - **Fix:** delete those words and the comma before them.

## Matters for the maintainer

These are in the approved wording or lie outside the change. None moves a label today, unless a labeller reads strictly as in item 2.

1. **The reading of "Злив в так".** The approval rests on reading it as "merged, and yes". The record says so and asks you to object. Please confirm it at the merge.
2. **The replaced sentence in *Nulls and results against the prediction* has no exception.**
   - It says a contrary difference counts where the conditions differ in the exposure.
   - P-2026-39 is contrary, and both its conditions had AI-written prose.
   - The exception in *The conditions compared* is the more specific text, but a strict labeller could give P-2026-39 `no-exposure`.
3. **"One has more of it" is undefined for the two-element mechanism exposure.**
   - More checking time means less exposure.
   - If volume and checking time both rise, the conditions "differ", but the rule does not say which has more exposure.
   - A future source could be given either direction. No registered source measures checking time.
4. **The deferral clause does not cover gap maps** (see M5).
5. **The new duties have no listed check.**
   - The playbook's list of what the validator cannot check, followed by "Independent review checks those", omits them.
   - The template and the skill have no line for the elements, as the record discloses. `research/workflow.yaml` also lists the pre-registration fields without it.

## Limits of this review

- **Approval:** I could not see the request or the answer. The times, the request's content and the two threads are the author's account. A copy of the same message appeared in background text in my session, with no established author; I did not use it as evidence.
- **Originals:** none opened. Statements about sources were checked against briefs in excerpts, labellers' reports and records.
- **Partial reading:** `evidence/SOURCES.md` was not read; I relied on the diff showing no registry change. The HUM-3 card, the register and most briefs were searched, not read whole, so the role's reading minimum is not fully met. `CONTRIBUTING.md` was not read because no PR is opened here.
- **Author's scripts:** the two named in the record are not filed. My own comparison confirms their result.
- **Not tested:** the expected label changes, and whether the rules reduce disagreement between labellers.
- **Model diversity:** this is not a model-diversity check.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6`, session of #236.
- **Independent reviewer:** `independent-reviewer` role.
- **Reviewer model ID and session:** `claude-sonnet-5-6`, a new session in worktree `/tmp/rv254-1`.
- **Access to the author's notes or session:** none.
- **Flow reviewed:** governance change procedure (method change of `governance/hypothesis-evaluation.md`).
- **Materials independently checked:** as under *Start-of-work declaration*.
- **Originals opened:** none; no source use changed.
- **Numbers recomputed:** text equality by script; the 49 rows from the matrix row counts (13, 23, 10, 3).
- **Rival selection, predictions and diagnostic conclusions:** not applicable; no assessment changes.
- **Full-check scope and sample:** every added or rewritten passage of the diff. No other source use changed, so there was nothing to sample.
- **Review round:** 1.
- **verification_id:** not applicable.
- **Model-diversity check:** not applicable to this change.
- **Outcome:** Corrections required.
- **Discrepancies found:** M1 to M5, N1 to N7.
- **Corrections completed:** none yet.
- **Human decision required:** confirmation of the approval reading; matters 2 to 5 at your discretion.
- **Review date:** 2026-12-29.

## Outcome

**Corrections required**
