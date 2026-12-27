# Issue #236: five small rule fixes and the script for the labellers' copies — independent review 2, part A (rule text and records: check of the corrections)

**Outcome: Corrections required.** There is one material finding, F1: one sentence of the implementation record says the proposed replacement texts were checked, and only an earlier draft of them was. The corrections M1 to M4 are applied exactly. The rule text is the approved text. By the author's own reading of the round limit, what remains now goes to the maintainer.

- **Reviewer:** independent-reviewer role, model `claude-sonnet-5-6`, a **Claude-family model**, clean subagent session.
- **Author:** `claude-fable-5-2`, also Claude-family.
- **Date:** 2026-12-27.
- **Head:** `fff90bc5cf85be6326ffc1ed3283858f80e23095`. **Base:** `066d32de83259826c1f8b2527c1e1d9f15c1d9e6`.
- **Scope:** part A of round 2. The code and tests of `tools/labelling_copies.py` belong to part B.

## Start-of-work declaration

- **Role and issue:** `independent-reviewer`, read-only. #236, live plan #143. Governance and method change, no source flow. No Source ID changes use or status.
- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `CONTRIBUTING.md`
  - the reviewer and strength-rater role files, and both skills
  - `governance/independent-review.md`, `governance/hypothesis-evaluation.md`, `governance/work-records/README.md`
  - `.claude/README.md`, `research/workflow.yaml`
  - the round-1 report of part A, the implementation record, the work record
  - the tool's module documentation
- **Read in part:**
  - `governance/templates.md`: its headings and the diff. I did not read the named sections whole, although the task asked for them.
  - The diff `ad0fb6a..fff90bc`: the record's part came out truncated at its end. I read the record itself whole.
  - `governance/memory.md`: the entry of this change in full in the diff; the other entries cut at 200 characters.
  - `CHANGELOG.md`: this entry and the one below it.
  - The round-1 report of part B: its opening, M1 to M3, part of the non-material list, the matters and the closing record.

## Primary data

I fetched comments 8125325804 and 8127270138, the issue body and the comment list with `gh api`.

- Neither comment was edited after posting (`created_at` equals `updated_at`: 16:43:44Z and 18:20:55Z).
- The issue body was last updated at 19:24:38Z.
- No comment follows 8127270138, so I found no decision on the proposal.
- I cannot see the maintainer's decision cards. The approval rests on the author's account.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | fresh |
| `hypothesis_register.py check` | matches |
| `unittest discover`, head | 441 tests, OK (70 in the new test file) |
| `unittest discover`, base (exported copy) | 371 tests, OK |
| `repository_gate.py ... --base 066d32d... --head HEAD` | passed |

The worktree was clean afterwards. Scratch files are in `/tmp/rv2a-scratch`.

## 1. Rule text against the approved text: no difference

Core of `/tmp/rv2a-scratch/cmp.py` (run with `python3 -I`):

```python
n=lambda s:' '.join(s.split())
def get(rev,p): return n(subprocess.check_output(['git','-C',W,'show',f'{rev}:{p}'],text=True))
# head=fff90bc, base=066d32d, r1=ad0fb6a, for the three rule files
q=[n(re.sub(r'(?m)^\s*> ?','',m.group(0))) for m in re.finditer(r'(?m)(?:^\s*> .*\n?)+',draft3)]
for x in q: print([(k,head[k].count(x),base[k].count(x)) for k in files])
# same counts for the five quoted pointers; then insert every passage into the BASE file
# at the place draft 3 names (each anchor asserted to occur once) and compare with head
for k in files: print(r1[k]==head[k])
```

- All six block quotes and all five pointers occur once at head and not at base.
- The base files with the passages inserted equal the head files for all three.
- **Since round 1:** `templates.md` and `strength-rater.md` did not change. `hypothesis-evaluation.md` has one line split ("A row" / "whose measure or"). No word, mark or order of words changed.

## 2. M1 to M4

| Finding and fix asked | At head | Exact? | Left elsewhere? |
| --- | --- | --- | --- |
| **M1.** `workflow.yaml` made the tool a duty. Replace the clause with "the labellers work from the copies that paragraph asks for; tools/labelling_copies.py can make them from the list of passages filed with the labelling record." | `research/workflow.yaml`, stage `rate` | Yes, word for word. The lead-in follows note 7 | None found. The work record's changelog reason was reworded to match |
| **M2.** Which briefs point 4 reaches. Replace with the reviewer's two sentences | record, *Human decision*, expected consequences (line 21) | Yes | None found. I opened both measurement items (P-2025-13, P-2026-15); each gives one mark to results measured differently |
| **M3.** "and raters" | record, *What changed*, **Tool** | Yes | None. The CHANGELOG bullet now also says "the labellers" |
| **M4.** Add "(a label inside a field of the record is left and reported)" in two files | `.claude/README.md` line 218; CHANGELOG tool bullet | Yes, in both | None found |

## 3. M5 to M7

- **Rule files:** they hold the approved words unchanged in these places (item 1).
- **Record, *What is not settled*:** the three defects are stated truly.
  - M5 and M6 carry the asked case. M6's arithmetic holds: `Low` gives `Weakened`, `Very low` gives `Open`.
  - M7(i) omits the consequence the report gave (N5).
- **The proposal, against comment 8127270138:**
  - "Proposed and not decided" is true in the record, in `memory.md` and in issue step 3.
  - None describes a maintainer decision.
  - "Checked by a third model" is not true of the texts as proposed (F1).
  - The "have to be settled" wording is stronger than its source and differs between the three places (N1).

**My judgment on merging and on step 4.**

| Defect | Merge with a recorded limit? | Before step 4 |
| --- | --- | --- |
| M5 | Yes. No standing label, strength or verdict depends on it | Better settled. I know of no HUM-3 strength that turns on it: the P-2026-12 occurrence row is `Weak` through the undefined denominator |
| M6 | Yes. No part has two such rows, and the occurrence part has no row against | Not required, unless step 4 produces two material rows against. Settle before such a part is assessed |
| M7(i) | Yes | Settle it, or have step 4 simply tell no labeller. The current words permit that |
| M7(ii) | Yes | Settle before any row of a one-mark brief is rated. Step 4 rates where a direction moves to or from `Supports`, `Weakens` or `Contradicts`, so it can bite |

None of this weighs in my outcome: the defects are recorded and are the maintainer's.

**The proposal's texts.** As far as their own cases go, each would repair its defect. One point for the maintainer is under *Matters*.

## 4. Notes 1 to 10

| Note and fix asked | Done | Exact? |
| --- | --- | --- |
| 1. `other-part` never applies; later proposal | record line 115 | Carried and named; the replacement text stays in the report |
| 2. Two unnamed settings; later proposal | line 115 | Stated truly |
| 3. Validator gap: add to step 7, name as unsettled, two items for the playbook list | issue step 7; record lines 114, 140, 186 | Step 7 quotes the reviewer exactly. The playbook items are not added, and the record says so. Wording: N3, N4. I confirmed the gap in `derived_verdict.py`: `Not assessed` with a material row against derives `Open` and passes |
| 4. Removed contrary row; later | line 115 | Stated truly |
| 5. Rule 7 against kept labels; later | line 115 | Stated truly |
| 6. Role file and named result; later | line 115 | Stated truly |
| 7. "A matrix that is re-labelled, or labelled again after..." | both harness files | Yes. It agrees with *Re-labelling an existing matrix*, which asks for the copies |
| 8. Wrap the long line and rebuild RI | line split; record line 52 corrected | Line yes, RI fresh. The new sentence is slightly off (N2) |
| 9. Add the clause on a row leaving `Weakens` or `Contradicts` | CHANGELOG point 3 bullet | Yes |
| 10. `state.toml` and the card's *Next*, in step 4 | table row, line 145 | Deferred as asked, but no work list carries it (N6). Issue step 4 does not name it either |

## 5. New and changed statements of the records

- **True as checked:**
  - the test counts
  - the eight places
  - that the playbook names no tool
  - round 1's head, scopes, models, outcomes and counts (part A: 7 material and 10 notes; part B: 9 material, 13 notes, 4 matters)
  - the rows for M1 to M4, 7, 8 and 9
  - the three script choices against part B's matters
- **Quotations:** I checked each double-quoted string of the record by script against the repository files and the fetched comments and issue.
  - All have an origin, except the decision-card strings "Approve the five small rule fixes?", "All but the last" and "First three only". These rest on the author's account.
  - The script shows only that the words occur, not that each is attributed correctly. For short common words that means little.
- **Not true or loose:** F1 and N1 to N5.
- **"Order of work":** true as far as it goes (N6).

## 6. The limit on rounds

The rule (`governance/independent-review.md`): "After two `Corrections required` outcomes on the same change, the author does not start a third round alone: the remaining findings, the author's position and the reviewer's position go to the maintainer, who decides whether to correct, accept with a recorded limit, or stop." `AGENTS.md`: "After two `Corrections required` outcomes on the same change, the maintainer decides how to proceed".

- **The author's reading** (the two reports are one round) is consistent with the heading "Round limit" and with "third round". It also has a precedent: `issue-177-2026-12-17-hum3-matrices-second-review-part-b.md` counts a first round with two parts at `Corrections required` as one.
- **The other reading** takes the words literally. Both texts count *outcomes*, and round 1 returned two. On that reading the maintainer should already have decided how to proceed, before this round. This reading is about as good on the words. It is the stricter one, which `AGENTS.md` (*Escalation*) says to preserve when an ambiguity cannot be resolved. The precedent is why I rank the author's reading as defensible and raise no material finding.

**What follows now.**

- **Both parts `Confirmed`:** not possible for this round, since part A is `Corrections required`.
- **`Corrections required` (this part, on either reading):** the author starts no further round alone. F1, the author's position and this position go to the maintainer. The decision is recorded with the reviews. An acceptance with a limit is not `Confirmed`. If the maintainer chooses to correct, the correction still needs an independent check.
- **`Unresolved disagreement` or `Review unavailable` from part B:** escalation to the maintainer. Neither equals `Confirmed`.

**The record should add** (N7) the other reading, so the maintainer can overrule the count.

## 7. What the corrections may have left behind

- **Tool statements** in `.claude/README.md`, `workflow.yaml`, CHANGELOG, `memory.md` and the work record agree with the module documentation at head. This includes `Judgment` and the labels left in fields.
- **Duties:** neither harness sentence adds one. Both the copies and the filed list are asked for in the playbook. The tool is "can".
- **`memory.md`:** 72 lines, within 120.
- **Work record:** all fields are valid. `independent_review = "Corrections required"` is a valid and true value at this head: it is the latest filed outcome. Update it when the round-2 reports are filed.
- **CHANGELOG:** each sentence is true against the rule text and the diff.

## 8. Governance and adoption

- `git diff 066d32d..fff90bc --stat` lists 14 files and nothing under `research/hypotheses/`, `report/`, `evidence/` or protocols.
- I found nothing beyond the approval. The script is named in step 4, and the record says it is not in draft 3.
- I found no rule, duty or status stated only in a supporting file.
- No sentence describes the new rules as applied to a matrix.
- No record claims an outcome of this round.
- I saw no pull request for this branch among the latest listed (newest #244), so the record's "Checks" line is still open.

## 9. Results

See the command table.

## Material findings

**F1. The record says the proposed replacement texts were checked; only draft 1 was.**

- **Place:** `governance/reviews/issue-236-2026-12-27-rule-fixes-implementation.md`, line 112.
- **Present:** "Replacement texts, checked by a third model in the red-team role, are [proposed to the maintainer in a comment of #236](…8127270138). No decision is recorded yet, …"
- **Problem:** the comment says it is draft 2, and that the red team (`claude-sonnet-5-6`) attacked draft 1: "do not put draft 1 to the maintainer word for word". Draft 2 takes four fixes and drops one duty that the report had kept and reworded. No model has checked draft 2 as it stands. The record marks this very distinction for draft 3 of the main proposal (line 103).
- **Replace the first sentence with:** "Replacement texts are [proposed to the maintainer in a comment of #236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8127270138). A third model in the red-team role (`claude-sonnet-5-6`) checked draft 1 of them and returned "ready after the listed fixes" for each; draft 2, which is proposed, takes those fixes but leaves out one duty of the third, and no model has checked it as it stands."
- **Other places:** none. `memory.md` and issue step 3 do not claim a check.

## Non-material points

**N1. "Have to be settled" is stronger than its source, and the three places differ.**
- Round 1 says "should be settled". The record (line 112) says "M5 and the first half of M7 have to be settled". `memory.md` (line 20) and issue step 3 say the first and the *third*, which is all of M7.
- **Fix, record:** "In the reviewer's judgment M5 and the first half of M7 should be settled before step 4 labels or rates a row."
- **Fix, memory and issue:** "and in the reviewer's judgment the first, and of the third the question who is told the result, should be settled before step 4 labels or rates a row".
- If the author means to hold step 4 until then, say "The author will not start step 4's labelling before the maintainer answers."

**N2. Line 52: "the templates and the role file keep one line for each item".** The re-wrapped paragraph after the re-labelled matrix template is wrapped over three lines.
- **Fix:** "In the playbook and in the one changed paragraph of the templates the lines are wrapped at 79 columns or less; the checklist line and the role file keep one line for each item, as before."

**N3. Line 140: "the two sentences for the playbook's list".** The report offered no two sentences. It named two missing items.
- **Fix:** "the two items that the reviewer says the playbook's list of what the validator cannot check lacks are not added".

**N4. Line 114: the list "does not name that a change made between a rule change and the next labelling labelled every row again".** The list does say the validator cannot check "that every row of a matrix was labelled, or labelled again after a rule change".
- **Fix:** "… does not name it, and names the labelling of every row only in general words ("labelled again after a rule change"), not for a change made before the next labelling".

**N5. Line 111: the M7(i) case lacks its consequence.**
- **Fix:** after "which result a row relies on" add ", which can decide between `mixed-results` and a direction".

**N6. Line 183, *Order of work*, step 4** omits note 10 and the open decisions.
- **Fix:** add to item 1: "Before the labelling, the maintainer's answer on the three replacement texts. In the same step, the HUM-3 `state.toml` and the card's *Next* paragraph (review 1, part A, note 10)." Add the second sentence to step 4 in the body of #236 too.

**N7. Line 124: the round count.**
- **Fix:** after "…what remains goes to the maintainer." add: "Both `independent-review.md` and `AGENTS.md` count outcomes ("two `Corrections required` outcomes"), and round 1 returned two; on that reading the limit was reached after round 1. The author followed the count of #177 (`issue-177-2026-12-17-hum3-matrices-second-review-part-b.md`), where the parts of one round counted as one. The maintainer may decide otherwise."

**N8. Line 179: "The fourth matter of part B … is met by this change."** That depends on the part B check of this round.
- **Fix:** "This change corrects M1 to M3; the check of round 2 (part B) says whether they are closed."

## Matters for the maintainer

1. **M5 to M7:** approve the replacement texts, or keep the approved words with recorded limits. See the table under item 3.
2. **Comment 8127270138, repair 1, premise.** It quotes "How well the exposure is measured…" as one of the rules for "detections and non-detections". That sentence stands in the bullet *Nulls and results against the prediction*, not in *Detections and non-detections*. The collision round 1 reported still reads as real to me, and the repair names the sentence correctly. No change to the replacement text is needed.
3. **The round count** (item 6).
4. **From round 1, still open:** whether a full labelling may be put off without limit.

## Limits of this review

- I am a Claude-family model, like the author. This is no model-diversity check.
- My model also ran part B of round 1 and the red team on draft 1 of the replacement texts. I therefore read those texts and F1 with less independence.
- The approval and the decision-card quotations rest on the author's account.
- I did not review the tool's code. Statements about it rest on its module documentation.
- The partial reads listed above apply.

## Independent review record

- **Primary agent or reviewer:** `claude-fable-5-2`
- **Independent reviewer:** independent-reviewer role
- **Reviewer model ID and session:** `claude-sonnet-5-6`, clean subagent session of 2026-12-27
- **Access to the author's notes or session:** none. The only file read under `/tmp/s177h` was the task file
- **Flow reviewed:** governance and method change (#236), part A, round 2
- **Materials independently checked:** as listed above
- **Originals opened by the reviewer:** none; no source use changed
- **Numbers recomputed:** passages and pointers by script, test counts, `memory.md` lines, record quotations
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable
- **Full-check scope and sampled uses:** all passages and pointers and the changed records and harness sentences; no sampling
- **Review round:** 2
- **verification_id confirmed by this review:** none
- **Model-diversity check for the cluster:** not applicable; no verdict is merged
- **Outcome:** Corrections required
- **Discrepancies found:** F1; N1 to N8
- **Corrections completed:** none (read-only)
- **Human decision required:** yes (round limit; M5 to M7)
- **Review date:** 2026-12-27

**Corrections required**
