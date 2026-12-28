# Issue #236, four repairs of the rule wording: independent review 1

**Outcome: Corrections required.** The playbook holds the approved texts exactly. Three statements in the records and summaries are wrong or say more than those texts.

- **Reviewer:** independent-reviewer role, model `claude-sonnet-5-6`, a Claude-family model, subagent session.
- **Author:** `claude-opus-5-6` (the change, its records and most of the approved words), also Claude-family.
- **Finished:** 2026-12-28, 20:21 UTC.
- **Head / base:** `69f496c6b19c6c88889ab9d80aa2e0e087e595d3` / `6d91369a9ddad0b496d35446c63ced9e1e28f2b9` (`main` is `ccb7d3a`). No pull request is open.

## Start-of-work declaration

- **Role:** independent reviewer. **Issue:** #236; live plan #143. **Scope approval:** as recorded (see limits).
- **Flow:** method change of the playbook, no source flow. No source's use or status changes. Evidence review: No. Integration audit: No. Content synchronization: Yes. This session is the independent reviewer.
- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`
  - the reviewer and strength-rater role files, the two skills, `governance/independent-review.md`
  - the implementation record, the occurrence pre-registration record, review 1 part A of #245
  - the section "What is not settled" of the rule-fixes implementation record
  - the diff without the generated JSON
  - comments 8155339479, 8162402713 and 8127270138
- **Read in part:**
  - `governance/hypothesis-evaluation.md`: lines 255 to the start of "Mechanism, test type and system links", which covers the four required sections
  - `governance/templates.md`: the required parts
- **Not read:** `evidence/README.md`, `evidence/SOURCES.md`, briefs, source originals.

## Commands and results

| Command | Result |
| --- | --- |
| `repository_validator` | passed |
| `evidence_state_check` | passed |
| `hypothesis_register.py check` | register matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | fresh |
| `unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `repository_gate.py ... --base 6d91369 --head HEAD` | passed |
| the same, policy root exported from `ccb7d3a` | passed |
| gate with `--base ccb7d3a` | fails on "exactly one new work record", as expected |
| `/tmp/rv236rw-1-scratch/check.py` | head equals `main` plus the approved texts |

My gate runs left `tools/__pycache__/` (ignored files) in the worktree. I removed it, and `git status --ignored` is clean.

## The seven items

**1. Labels.** Confirmed. No matrix file changed. The generated register changes in one line, the HUM-3 card's "next" paragraph.

**2. The words.** Confirmed by my own script. It takes the block quotes from the two comments as posted, puts them into the playbook of `main` at the named places and compares, white space aside: equal. The final text 4 equals draft 3's text 4 plus ", as no difference or as negligible". The longest added line is 79 columns. `6d91369` does not change the playbook.

**3. The place.** The four texts read correctly where they stand.
- Text 1 names its own tension with "How well the exposure is measured is a matter of strength".
- Text 4 is consistent with rule 3 and with *Detections and non-detections*.
- I found no sentence in `AGENTS.md`, the templates, the role files, skills, `research/workflow.yaml` or `.claude/README.md` that still states a replaced rule.
- The strength-rater role file is incomplete on text 3 (N6).

**4. Pre-registration entry.** One sentence drops a condition of text 1 (M1). The rest is true.
- The field *AI-use indicator in those settings* does say the indicator rose and names no test.
- The labeller sentence is exact.
- The entry names no row's result, direction or expected label, and changes no field.
- It leaves out text 2 (N5).

**5. Records.** See M1 to M3 and N1 to N5.
- The account of who wrote and read each text agrees with the comments.
- That text 4 changes no occurrence label matches both readings in the comments.
- HUM-3 is the only card with re-labelled matrices (four).
- "Change no label, strength or verdict that stands today" holds: under *After a rule change* labels and strengths stay, and no occurrence part has tied rows.
- The `next_action` sentence in `state.toml` is true.

**6. Duties and flow.**
- The change follows prior discussion, explicit approval (as recorded) and independent review.
- I see no need for `AGENTS.md` text: it states none of the four rules.
- *After a rule change* is handled as the paragraph says. No "no label can change" agreement is claimed, the full labelling is the next step, and the card's new duty waits for it.
- The record says nothing on reversibility (N8).

**7. Checks.** See the table.

## Material findings

**M1. The card duty of text 1 is stated without its condition, and in one place as already done.** The approved words are "Where the row is not `Not informative`, the card states ...". Without that condition, the duty would also reach the rows set aside as `no-measure` or `no-exposure`. The first red-team reading added the condition for this reason. The CHANGELOG also says the card "now states" the limits, but the card does not yet meet this duty, as the implementation record itself says.

Apply in all five places:

| Place | Present | Replacement |
| --- | --- | --- |
| `governance/reviews/issue-236-2026-12-26-hum3-occurrence-preregistration.md:118` | "and that the card states beside the verdict each limit on it that the brief records." | "and that, where the row is not `Not informative`, the card states beside the verdict each limit on it that the brief records." |
| `CHANGELOG.md:6` | "The card now states beside the verdict each limit on that measurement that the brief records." | "Where the row is not `Not informative`, the card is to state beside the verdict each limit on that measurement that the brief records; the HUM-3 card does so when its matrix is labelled again." |
| `governance/memory.md:20` | "and the card names each such limit beside the verdict" | "and, where the row is not `Not informative`, the card states beside the verdict each limit on it that the brief records" |
| `governance/reviews/issue-236-2026-12-28-rule-wording-implementation.md:18` | "the card of an occurrence part states each recorded limit on the indicator beside the verdict (text 1)" | "where a row is not `Not informative`, the card of an occurrence part states beside the verdict each limit on the indicator that the brief records (text 1)" |
| `governance/work-records/2026-12-28-issue-236-rule-wording.toml:3` | "does not lower the strength of an occurrence row and is stated beside the verdict" | "does not lower the strength of an occurrence row, and where the row is not Not informative each recorded limit on it is stated beside the verdict" |

**M2. The record says draft 3 holds the first form of text 4. It does not.**
- *Location:* implementation record, line 7: "has texts 1 to 3 and the first form of text 4".
- *Evidence:* draft 3 as posted holds the words that replaced the first form, the `claude-sonnet-5-6` replacement. The second reading quotes fragments of the first form ("excludes no rise", "where it gives one") that are not in the posted text 4. The record's own paragraph *Who wrote and read the texts* says the first form was by `claude-opus-5-6` and "the words of draft 3" by `claude-sonnet-5-6`.
- *Replacement:* "has texts 1 to 3 and text 4 without the words added later".

**M3. The handoff states text 4 as if a printed test were required.**
- *Location:* `governance/memory.md:20`: "the indicator is shown to have risen where the source reports a rise and does not call it undetected, no difference or negligible, and a printed test detects it".
- *Evidence:* the approved text asks for a detection only "where the source tests that difference or gives an interval for it". A rise without a test is accepted, as the implementation record says.
- *Replacement:* "the indicator is shown to have risen where the source reports a rise and does not call it undetected, no difference or negligible and, where it tests the difference or gives an interval for it, detects the rise".

## Non-material points

**N1. The exception for labellers is left out of four summaries.** Text 3 allows fields of the pre-registration record that the task text quotes or names. The HUM-3 *Direct measure* field names a result of P-2026-12, so the exception matters here.
- `CHANGELOG.md:8`: after "the labellers are not told" add ", apart from fields of the pre-registration record that the task text quotes or names".
- `memory.md:20`: after "and the labellers are not" add the same words.
- Implementation record, line 27: replace "Only the strength raters are told the result." with "Only the strength raters are told the result; the labellers see it only where a quoted or named field of the pre-registration record shows it."
- Implementation record, line 18: replace "does not name it (text 3)" with "does not name it, apart from fields of the pre-registration record that the task text quotes or names (text 3)".

**N2. Rule 7 summary.**
- `CHANGELOG.md:7`: replace "the highest start of certainty that any of them has" with "the highest start of certainty that any row that counts has".
- `memory.md:20`: replace "among rows with the same highest start" with "among the rows that count with the highest start".

**N3. One-mark summary.** `memory.md:20`: replace "unless the brief itself asks for a stricter one" with "unless the brief asks for a stricter one or leaves the mark open; where it does and gives the result no mark, the item counts as `Major concern`".

**N4. The handoff reads as if draft 3's text 4 was approved.** `memory.md:24`: replace "and were approved on 2026-12-28 (entry above)." with "and were approved on 2026-12-28, the fourth in its [later form](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8162402713) (entry above)."

**N5. The entry is headed "four rule texts" and describes three.** Pre-registration record, line 118: before "No field, list, measure or size of this record is changed." add "Rule 7's words on several rows with the same highest start change nothing in this record."

**N6. The role-file gap is named only in part.** Implementation record, line 58: after "and not that it names the result" add ", and its step 3 takes each mark from the checklist and speaks only of a missing or blank item, not of a warning without a mark".

**N7. Two gaps are missing from *What is not settled*.** Add:
- "**Two analyses of the rise that disagree.** *Detections and non-detections* settles this by whether a result is favourable, and a rise of AI use is neither."
- "**The validator's list.** The playbook's list of what the validator cannot check names neither the card's statement of the indicator's limits nor the rise of the indicator."

**N8. No reversibility statement.** `AGENTS.md`'s approval gate and the decision-record template ask for one. Add under *Human decision*: "Reversibility: each passage can be taken out by a later approved change; a change to text 1, 2 or 4 would again call for the labelling that *After a rule change* asks for, unless the maintainer agrees that no label can change."

## Matters for the maintainer

- **Two tests of the rise that disagree.** Two readers could code this differently. I know of no HUM-3 row where it arises. Proposed sentence, after the first sentence of text 4: "Where the source's analyses of that rise disagree, the rise is shown only if all of them detect it." This would be a further change to rule 5, so it is cheapest to decide before step 4.
- I found no case in which an approved text cannot be applied as written, or contradicts another rule without saying so.

## Limits of this review

- I am a Claude-family model, like the author, so this is not a model-diversity check.
- Other sessions on my model read earlier drafts of the four texts, and some approved words of text 4 are theirs. I read those words with less independence.
- My model is also one of the two that label and rate the HUM-3 rows.
- I cannot see the request of 19:59 UTC, the coordinator's message, the answer of 20:05 or the message of 20:08. The approval, what the request said and its linked page rest on the author's account and on my task.
- I could not check:
  - whether the `review-preparer` role or the `approval-request` skill prepared the request
  - the record's statement that the checks ran on the committed head before review
- I did not read the body of issue #236 (outside my allowed material), the briefs or the source originals. I ran no `claim_check.py`, since no source use changed.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (`hypothesis-steward` role)
- **Independent reviewer:** independent-reviewer role
- **Reviewer model ID and session:** `claude-sonnet-5-6`, subagent session of 2026-12-28
- **Access to the author's notes or session:** none. Under `/tmp/s177h` I read the task file, and listing its directory showed only that file
- **Flow reviewed:** method change of `governance/hypothesis-evaluation.md` (#236)
- **Materials independently checked:** as under *Start-of-work declaration*
- **Originals opened by the reviewer:** the three comments of #236 as primary text of the approved words; no source originals
- **Numbers recomputed:** playbook equality, line width, test count and count of re-labelled matrices, by command or script
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable
- **Full-check scope and sampled uses:** all four passages and every changed record sentence; no sampling
- **Review round:** 1
- **verification_id confirmed by this review:** none
- **Model-diversity check for the cluster:** not applicable; no verdict changes
- **Outcome:** Corrections required
- **Discrepancies found:** M1 to M3, N1 to N8
- **Corrections completed:** none (read-only)
- **Human decision required:** no for M1 to M3; optional on the matter above
- **Review date:** 2026-12-28

The work record's `independent_review = "Review unavailable"` has to be updated to the actual outcome once this report is filed.

**Outcome: Corrections required**
