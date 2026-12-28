# Issue #236, four repairs of the rule wording: independent review 2, the corrections after review 1

**Outcome: Confirmed.** All findings of review 1 are corrected in every place it named, the playbook holds the approved texts, and I found no material defect. There are six non-material points.

- **Reviewer:** independent-reviewer role, model `claude-sonnet-5-6`, a Claude-family model, subagent session.
- **Author:** `claude-opus-5-6` (the change, its records and most of the approved words), also Claude-family.
- **Finished:** 2026-12-28, 20:25 UTC (`date -u`).
- **Head / base:** `3e03f307a80c2e087ccef3fb93ef7c8e6e90d0e6` / `6d91369a9ddad0b496d35446c63ced9e1e28f2b9` (`main` is `ccb7d3a`). Corrections reviewed: `69f496c..3e03f30`. No pull request is open.

## Start-of-work declaration

- **Role:** independent reviewer. **Issue:** #236; live plan #143. **Scope approval:** as recorded (see limits).
- **Flow:** method change of the playbook, no source flow. No source's use or status changes. Evidence review: No. Integration audit: No. Content synchronization: Yes.
- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`
  - the reviewer and strength-rater role files, the two skills, `governance/independent-review.md`
  - the four named sections of `hypothesis-evaluation.md`, and the named parts of `templates.md`
  - the implementation record, the occurrence pre-registration record, review 1 part A of #245, review 1 of this change
  - "What is not settled" of the rule-fixes implementation record
  - comments 8155339479 and 8162402713
- **Searched only:** comment 8127270138.
- **Not read:** `evidence/README.md`, `evidence/SOURCES.md`, briefs, source originals.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | fresh |
| `unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `repository_gate.py ... --base 6d91369 --head HEAD` | passed |
| `/tmp/rv236rw-2-scratch/check.py` | playbook equals `main` plus the approved texts |
| `/tmp/rv236rw-2-scratch/rep.py` | all 17 replacements of review 1 are in place |

The test run or the gate run left the ignored `tools/__pycache__/` in the worktree although I set `PYTHONDONTWRITEBYTECODE=1`. I removed it, and `git status --ignored` is clean.

## The five items

**1. Playbook.** Confirmed by my own script.
- The file is identical to the one at `69f496c`.
- With the block quotes of the two comments put into the playbook of `main` at the named places, it is equal, white space aside.
- The playbook at `6d91369` is that of `main`.
- The later text 4 differs from draft 3's only by "as no difference or as negligible, ".
- No matrix file is in the diff.

**2. Findings of review 1.**

| Finding | Result |
| --- | --- |
| M1 | Corrected in all five places. Each now carries the condition, and the CHANGELOG no longer says the card already states the limits. |
| M2 | Corrected. The new words match the posted draft 3. |
| M3 | Corrected. A test is required only where the source tests or gives an interval. |
| N1, N2, N3 | Added in every place named. |
| N4, N5, N8 | Added. |
| N6 | Added word for word (see N1 below). |
| N7 | Both gaps added. |

The record lists two differences from review 1's words: the semicolon in the handoff and the second sentence on the first gap. I found no other.

**3. Other new or changed sentences.** They are true, apart from the looseness in N1 and N5 below.
- The *Independent review* section gives review 1's head, model, outcome and counts correctly, and quotes its proposed sentence exactly.
- "Text 1, 2 or 4" under *Reversibility* is right: these are in *Occurrence parts*, and text 3 is not.
- The work record's changed flow line is true. `Corrections required` is the right value until this report is filed.

**4. Summaries.** None says more or less than the approved words in a way that would mislead a labeller. N2 and N3 are small imprecisions in the implementation record's table. I found nothing material for the whole change.

**5. Checks.** See the table.

## Material findings

None.

## Non-material points

All are in `governance/reviews/issue-236-2026-12-28-rule-wording-implementation.md`, except N6.

**N1. Line 61, "only" is loose.**
- *Present:* "and speaks only of a missing or blank item, not of a warning without a mark".
- *Problem:* step 3 of the role file also says what to do with what the source itself does not state. The point of the sentence, that step 3 does not cover a warning without a mark, is true. I read "missing" as able to cover the unstated case, so I class this as wording. The words are review 1's, from my own model.
- *Replacement:* "and says what to do with a missing or blank item and with what the source does not state, but not with a warning without a mark".

**N2. Line 27, "that count" is missing.**
- *Present:* "Among the rows with the highest start, the strongest decides."
- *Replacement:* "Among the rows that count with the highest start, the strongest decides."

**N3. Line 28, what labellers can see.**
- *Present:* "the labellers see it only where a quoted or named field of the pre-registration record shows it."
- *Problem:* the approved words limit what the calling session tells the labellers. They do not limit what labellers can infer from the briefs.
- *Replacement:* "the calling session tells the labellers nothing of it, apart from fields of the pre-registration record that the task text quotes or names."

**N4. Line 19, a dependency is not stated.**
- *Problem:* "each passage can be taken out" leaves out that the last sentence of text 4 rests on text 1, as the comment with the final text 4 said.
- *Fix:* after "can be taken out by a later approved change" add " (taking out text 1 means taking out the last sentence of text 4 too)".

**N5. Line 84, which review.**
- *Present:* "Before the review the unit tests".
- *Replacement:* "Before review 1 the unit tests".

**N6. `governance/memory.md:20`, form.**
- *Problem:* "quotes or names; and a brief's one mark" puts "and" in the middle of a list of clauses.
- *Fix:* delete that "and".

## Matters for the maintainer

- **Two analyses of the rise that disagree.** This is carried from review 1 and is now recorded under *What is not settled*. The proposed sentence, after the first sentence of text 4, is: "Where the source's analyses of that rise disagree, the rise is shown only if all of them detect it." It is a further rule change, so it is cheapest to decide before step 4.
- I found no case in which an approved text cannot be applied as written or contradicts another rule without saying so.

## Limits of this review

- I am a Claude-family model, like the author, so this is not a model-diversity check.
- Other sessions on my model read earlier drafts of the four texts, and some approved words of text 4 are theirs.
- Review 1 was made on my model and proposed most of the corrected words, so I judge them with less independence.
- My model is also one of the two that label and rate the HUM-3 rows.
- I cannot see the request of 19:59 UTC, the coordinator's message, the answer of 20:05 or the message of 20:08. The approval and what the request said rest on the author's account and on my task.
- I could not check that the filed report of review 1 is what that session returned. I also could not check that the checks the record describes ran on the committed head before review 1.
- This time I did not run the gate under the policy of `main`.
- I did not read the issue body, the briefs or the originals. I ran no `claim_check.py`, since no source use changed.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (`hypothesis-steward` role)
- **Independent reviewer:** independent-reviewer role
- **Reviewer model ID and session:** `claude-sonnet-5-6`, subagent session of 2026-12-28, not the session of review 1
- **Access to the author's notes or session:** none. Under `/tmp/s177h` I read only the task file
- **Flow reviewed:** method change of `governance/hypothesis-evaluation.md` (#236), the corrections after review 1
- **Materials independently checked:** as under *Start-of-work declaration*
- **Originals opened by the reviewer:** the two comments of #236 with the approved words; no source originals
- **Numbers recomputed:** playbook equality, replacement counts and test count, by script or command
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable
- **Full-check scope and sampled uses:** all four passages and every sentence changed since `69f496c`; no sampling
- **Review round:** 2
- **verification_id confirmed by this review:** none
- **Model-diversity check for the cluster:** not applicable; no verdict changes
- **Outcome:** Confirmed
- **Discrepancies found:** N1 to N6, all non-material
- **Corrections completed:** none (read-only)
- **Human decision required:** no; optional on the matter above
- **Review date:** 2026-12-28

To file this, the work record's `independent_review` changes to `Confirmed`. Any of N1 to N6 applied afterwards is text that this review did not read in its changed form.

**Outcome: Confirmed**
