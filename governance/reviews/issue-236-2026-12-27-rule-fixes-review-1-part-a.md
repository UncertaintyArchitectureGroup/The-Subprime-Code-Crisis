# Issue #236: five small rule fixes and the script for the labellers' copies — independent review 1, part A (rule text and records)

**Outcome: Corrections required.** The approved words are in the three rule files exactly, and nothing else in those files changed. There are seven material findings:
- **M1 to M4** are statements in the records and harness files. The author can fix them alone.
- **M5 to M7** are defects in the approved wording. They are matters for the maintainer. In my judgment the change can merge with them recorded as limits. M5 and M7 should be settled before step 4 labels or rates anything.

- **Reviewer:** independent-reviewer role, model `claude-opus-5-6`, a **Claude-family model**, clean subagent session.
- **Author:** `claude-fable-5-2`, also Claude-family.
- **Date:** 2026-12-27.
- **Head:** `ad0fb6af98fd80355f02ff2c9eed71e352f6c9c2`. **Base:** `origin/main` `066d32de83259826c1f8b2527c1e1d9f15c1d9e6`.
- **Scope:** part A. The code and tests of `tools/labelling_copies.py` belong to part B.

## Start-of-work declaration

- **Issue and plan:** #236; live plan #143. **Flow:** governance and method change, no source flow.
- **Source IDs in scope:** none changes use or status. Evidence review: No. Integration audit: No. Content synchronization: Yes.
- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `CONTRIBUTING.md`
  - the independent-reviewer and strength-rater role files, and the two skills
  - `governance/independent-review.md`, `governance/hypothesis-evaluation.md`, `governance/templates.md`, `governance/work-records/README.md`
  - `.claude/README.md`, `research/workflow.yaml`
  - the diff without the excluded files, the tool's module documentation, the implementation record and the work record
  - review 1 of version 3, and reviews 2 and 3 of the P-2026-12 code reading
- **Read in part:**
  - The implementation record of version 3: lines cut at 2,500 characters, and no line was longer.
  - The HUM-3 card and the occurrence pre-registration record.
  - `status-model.md`, by search.
  - Two briefs, "Source strength" only.
- **Not read:** `evidence/README.md`, `evidence/SOURCES.md`, source originals, the code of the new tool.

## Primary data

I fetched comments 8125325804, 8125321258, 8125321577 and 8125692267, the issue body, and the opening of 8125325449, all with `gh api`.

- **Comment 8125325804 shows no edit after posting.** `created_at` and `updated_at` are both 2026-12-27T16:43:44Z. The other three comments also have equal times.
- **I cannot see the decision cards.** The approval rests on the author's account in comment 8125692267 and in the implementation record.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py … verify` | fresh |
| `hypothesis_register.py check` | matches |
| `unittest discover`, head | 415 tests, OK |
| `unittest discover`, base (exported copy) | 371 tests, OK |
| `repository_gate.py … --base 066d32d… --head HEAD` | passed |

The worktree was clean before and after. My scripts are `/tmp/rvA-rules/cmp.py` (text) and `/tmp/rvA-rules/cases.py` (matrices).

## 1. Rule text against the approved text: matches

Core of the script:
```python
n=lambda s:' '.join(s.split())
q=[n(re.sub(r'(?m)^\s*> ?','',m.group(0))) for m in re.finditer(r'(?m)(?:^\s*> .*\n?)+',draft3)]
for x in q: print(n(head).count(x), n(base).count(x))
# then insert each passage into the BASE file at the place draft 3 names
# (an assert requires each anchor exactly once) and compare with the head file
```

- All six block quotes and all five pointers occur once at head and not at base. There are no differences.
- The base files with the passages inserted equal the head files for all three files, white space aside. So nothing else changed, and each passage stands where draft 3 says.
- The result is choice 1 of section 8: points 1 to 4 and the rule 6 sentence of point 5, no more and no less.

## 2. The five points applied to cases

### (a) Point 1

**Terms.**
- "The label" is the matrix label, which by rule 3 names the settings observed.
- "A setting the label names" is defined in rule 3.
- "A named neighbour" is one listed in the pre-registration record (rules 2 and 4, and the `Consistent` bullet).

| Case | Result from the text |
| --- | --- |
| Neighbours only, unnamed settings, opposite signs, indicator rose | `outside-population` |
| The same, one imprecise null | `outside-population`; leaves the `null` count |
| Named setting rises, unnamed setting falls | The named result alone gives the row `Supports` or `Consistent`. The card reports the other |
| AI use not established | `no-exposure` |
| Source reports only another part's outcome | `no-measure`, never `other-part` (note 1) |
| Opposite signs in a causal matrix, both settings outside the population | `Weakens`. The favourable result would be `Not informative` alone, so it does not make the row mixed |
| Imprecise null in a causal matrix | `null-imprecise` |
| **Breaking case:** two unnamed settings, the indicator measured in only one | `no-exposure` if a code may fit one of two results; `outside-population` otherwise (note 2) |

- **Effect on counts.** The point moves a row from `null` to `not informative`. Such rows count for nothing under E1 and rule 4.
- **Validator.** I built the matrices. `outside-population` is accepted and counts under `not informative`; `null-imprecise` counts under `null`.

### (b) Point 2

Start is `Moderate` in every row where a row counts. "Retro" means retrospective, so `risk of bias` is named.

| Part | Text at head | Code |
| --- | --- | --- |
| One `Weakens`/`Moderate`, retro | `Low`, `Weakened` | same |
| The same, prospective, no downgrade | `Moderate`, `Weakened` | same |
| The same, retro, precision `Major concern` | `imprecision` named, `Very low`, `Open` | same |
| One `Contradicts`/`Strong`, retro | `Low`, `Weakened`. No precision mark is possible | same |
| Only `Weak` rows against | No row counts, no start, `Open`, not assessed | same |
| Self-report `Supports` and records `Weakens`/`Moderate` | Start `Moderate`, `Mixed` | Same verdict; the code also accepts start `Low` |
| Equal measurement, different strengths | The strongest row decides on `imprecision` | not checked |
| Equal strengths, one without the mark | `imprecision` not forced: `Low`, `Weakened` | Accepts this and also `Very low`, `Open` |
| **One `Weakens`/`Moderate` or `Contradicts`/`Strong`, written `Open · Not assessed`** | Must be graded, so `Weakened` or a graded `Open` | **Passes as `Open`** (note 3) |
| **Breaking case:** two contrary rows, both from records, with different measurement marks | Two outcomes: M6 | either passes |

### (c) Point 3

| Change made in the interim | Full labelling required? | Certain from the words? |
| --- | --- | --- |
| Row added, `Not informative` | No | Yes |
| Row added as `Supports` | Yes | Yes |
| `Weakens` to `Not informative` | Yes ("leaves") | Yes |
| `Supports`, `Weak` to `Moderate` | Only if certainty rises or the verdict moves later | Only after the new assessment is made |
| `Open` to `Weakened` | No, an earlier place in the order | Yes |
| `Provisional support` to `Mixed` | No, an earlier place in the order | Yes |
| Card wording only | No, but the wording rules bind at once | Yes |
| Brief corrected, no label change | No | Yes |
| **Breaking case:** a `Weak` contrary row is removed and no verdict moves | "leaves" may or may not cover removal | **No** (note 4) |
| **Breaking case:** a downgrade is added to a `Low` `Weakened` part, giving `Open` | Yes, a later place in the order | Yes |

- **Order of verdicts.** All six verdicts of the vocabulary appear, once each.
- **"Apply at once" against "keeps its labels".** They can collide.
  - Rule 7 is a certainty rule that applies at once, and it "returns the row to labelling" when a `Supports` row has an undefined denominator.
  - A later validator that drops a code would also reject a label that is "kept".
  - Neither happens to HUM-3 (note 5).
- **Last sentence.** It agrees with the "unless the maintainer agrees" clause at the start of the paragraph.
- **Putting a labelling off.** The passage sets no time limit. I found nothing in draft 3 that shows this was seen (matter 2).
- **HUM-3 today.** I found nothing its matrices, card or records newly fail that the passage does not cover. The missing size and card list are covered, and the validator passes.

### (d) Point 4

"The last bullet" is the checklist line "Design class and number of major concerns".

| Case | What the item requires |
| --- | --- |
| Two results measured differently, three rows on different results | A mark and a count per result in the brief. The calling session names each row's result before rating |
| The brief warns in words | The author of the row change first gives the mark, in the same change |
| The brief leaves the mark open | The same |
| **Breaking case:** results measured differently, one plain mark, no warning | Two readings: M7 |

- **Is the new mark a brief change that needs its own review?**
  - It needs independent review.
  - `status-model.md` (*Source strength checklist*) says that aligning a checklist with a changed rubric rule does not by itself trigger Flow D, if no finding, quote, number, locator, interpretation or state changes.
  - The item and `AGENTS.md` do not conflict.
- **Can naming the result reveal a direction?** Yes, if it is named by its finding. For a labeller, naming it at all steers the label (M7).
- **"P-2026-12 and P-2026-40".** I scanned all 103 measurement items. Only these two warn in words or leave a mark open. The item's first sentence reaches more briefs (M2).

### (e) Point 5

| Case | Where the concern is counted |
| --- | --- |
| Measure good, indicator assumed | `no-exposure` ("not measured") |
| Measure good, indicator self-reported and said to have risen | **Two readings**, then nowhere: M5 |
| Measure poor, indicator good | Rule 6, measurement mark |
| Indicator present, rose, poorly measured | **Nowhere**: M5 |

This is new. Before this sentence rule 6 was silent, and review 3 of #244 found that a rater "could apply either sentence".

## 3. Consistency

- The one contradiction with unchanged text is M5.
- Every cross-reference to a rule, item or paragraph resolves. The changed passages add no link in the rule file.

## 4. Templates and role file

- Both are true to the rules and add nothing beyond them.
- The role file does not tell a rater that the session names the result each row relies on (note 6).

## 5. Statements elsewhere

- In the files named, I found no statement of the order of codes, the start of certainty, the interim state or measurement marks that now disagrees. *Direction and certainty* defers to rule 7.
- The paragraph "What the validator checks …" stays true. It lacks two items (note 3).

## 6. Harness sentences

- `research/workflow.yaml` states a duty that the playbook does not: M1.
- `.claude/README.md` is descriptive, but one clause is false: M4.
- Both speak only of a labelling "after a change". A first re-labelling, such as REQ-1 in step 5, also uses the copies (note 7).
- As documented, the tool agrees with `AGENTS.md` and *After a rule change*. It is honest that prose directions can pass.

## 7. Records

- **Work record:** valid and true. **`memory.md`:** true, 72 lines.
- **Origins and quotations:** the named reviews say what the record attributes to them, and the quoted rule sentence is exact.
- **Counts reproduced:**
  - 44, 415 and 371 tests
  - 114 evidence files, 57 tables, 375 cells (135 + 92 + 148)
  - 13 "Strength if used" sentences and 29 HUM-3 sources
  - 60, 30 and 10 record fields
- **Not checked:** the 774-label trial and the 72 code changes (part B).
- **Review outcome:** no record claims one.
- **False statements:** M1 to M4 and note 8.

## 8. Governance

- Prior discussion, two red-team checks and an explicit approval are recorded.
- The script is within the issue: step 4 of its body names it. The card did not ask about the script, and the record says it is not in draft 3.
- I see no need for `AGENTS.md` text for any of the five points. The work record matches the change.

## 9. Adoption

- Nothing under `research/hypotheses/`, `report/`, `evidence/` or `protocols/` changed.
- No sentence describes the new rules as already applied to a matrix.
- The merged HUM-3 matrices and card pass the validator at head.

## 10. Checks

See the command table.

## Material findings

**M1. `research/workflow.yaml` makes the tool a duty.**
- *Location:* stage `rate`, last sentence of `does`.
- *Present:* "the calling session makes the labellers' copies with tools/labelling_copies.py from a list of passages filed with the labelling record."
- *Problem:* the playbook asks for removal "by script" and names no tool. The implementation record says both harness files "state no rule" and that "A labelling could meet *After a rule change* with another script". The sentence contradicts both.
- *Fix:* replace that clause with "the labellers work from the copies that paragraph asks for; tools/labelling_copies.py can make them from the list of passages filed with the labelling record."

**M2. The implementation record understates which briefs point 4 reaches.**
- *Location:* *Human decision*, expected consequences.
- *Present:* "Today the briefs that point 4 reaches are those of P-2026-12 and P-2026-40."
- *Problem:* the item's first sentence reaches every brief whose results are measured differently. P-2025-13 gives one mark for task correctness and self-reported experience. P-2026-15 gives one mark for blind-marked recall and self-reported ownership.
- *Fix:* "Today the briefs that warn in words or leave a mark open are those of P-2026-12 and P-2026-40. The first sentence of the item also reaches any brief that gives one mark to results measured differently, for example P-2025-13 and P-2026-15; the text does not say when such a brief is brought into line."

**M3. The implementation record says raters read the copies.**
- *Location:* *What changed*, **Tool**.
- *Present:* "that the labellers and raters of a re-labelled matrix read".
- *Problem:* E6 has raters work "from the brief". The `AGENTS.md` exception covers copies only "for a direction labelling". A strength rater given copies would depart from both.
- *Fix:* "that the labellers of a re-labelled matrix read".

**M4. Two files say the tool writes nothing while a label is left.**
- *Locations:* `.claude/README.md`, new paragraph; `CHANGELOG.md`, tool bullet.
- *Present in both:* "writes nothing while a direction value, a reason code, a strength word, or a cell under a column … is left that the list does not account for".
- *Problem:* the tool's documentation says "A label inside a field is reported and left", and the copies are then written. The author's trial left 14 such labels. A reader would think the copies hold none.
- *Fix:* in both, after "that the list does not account for" add "(a label inside a field of the record is left and reported)".

**M5. Point 5 contradicts an unchanged rule and lets a concern go uncounted. Matter for the maintainer.**
- *Present, rule 6:* "How the indicator of AI use was measured is read under `no-exposure` (rule 5) and is not counted as a concern here."
- *Against, bullet "Nulls and results against the prediction":* "How well the exposure is measured is a matter of strength, not of this test".
- *Problem:* for an occurrence row, one rule sends the quality of the indicator to strength and the other sends it away. A poorly measured indicator that is said to have risen counts nowhere. Rule 5's "not shown to have risen" gives no criterion. For a self-reported indicator, one reader gives `Supports` and another gives `no-exposure`.
- *Replacement for the second sentence:* "How the indicator of AI use was measured is not counted as a concern here, and the sentence in *Consistent and Not informative* that how well the exposure is measured is a matter of strength does not apply to an occurrence row. Whether the source shows that the indicator rose is decided under `no-exposure` (rule 5); where it did, the card states any concern about how it was measured beside the verdict."
- *Merge:* possible with the limit recorded under *What is not settled*. Settle it before step 4 labels the P-2026-12 occurrence row.

**M6. "Measured equally well" can give two verdicts. Matter for the maintainer.**
- *Present, rule 7:* "Where several rows that count are measured equally well".
- *Case:* a retrospective part with two `Weakens`/`Moderate` rows, both from records. Row A has measurement `No concern` and precision `Major concern`. Row B has `Minor concern` on both.
- *Problem:* by the three steps of rule 7 they tie, `imprecision` is not named, and the verdict is `Weakened`. By their measurement marks A is better, `imprecision` is named, and the verdict is `Open`. Draft 3's reason shows the first reading is meant.
- *Replacement:* "Where several rows that count start on the same of these three steps".
- *Merge:* possible with the limit recorded. No part today has two such rows.

**M7. Point 4 leaves two readings open. Matter for the maintainer.**
- *(i) Who "the raters" are.*
  - *Present:* "The session that calls the raters names that result for each row before they start".
  - *Problem:* *Re-labelling an existing matrix* calls the labellers "Two raters". A session could therefore tell a labeller which result a row relies on, which decides between `mixed-results` and a direction.
  - *Replacement:* "The session that calls the strength raters (E6) names that result for each row before they start, by its measure, comparison and source location and without its direction or value; a labeller is not told it."
- *(ii) A brief with one plain mark for results measured differently.*
  - *Problem:* one rater uses the source's mark. Another reads the result's mark as blank, which counts as `Major concern`.
  - *Replacement:* in the third sentence, after "or leaves the mark for that result open," add "or gives one mark to results that are measured differently,".
- *Merge:* possible with both recorded as limits. Settle (i) before step 4.

*For M5 to M7:* if the maintainer does not change the text now, add each to *What is not settled* in the implementation record, with the case above.

## Non-material points

1. **`other-part` can never apply.** `no-measure` comes first and fits every source that reports only another part's outcome. This is older than this change. *Fix:* carry it to the next rule proposal: "`no-measure` (no measure of the outcome, of a named neighbour or of another part's outcome)".
2. **Two unnamed settings, one without the indicator.** Either code gives the same counts. *Fix in a later proposal:* "`no-exposure` applies only where it fits every such result."
3. **The validator accepts a material contrary row under `Open · Not assessed`.** The gap is older, but rule 7 now gives such an occurrence part a start. *Fix:* add to step 7 of #236: "a derived matrix with a `Weakens` or `Contradicts` row of strength `Moderate` or `Strong` and certainty `Not assessed` is reported". Until then, name it under *What is not settled*. The playbook's "cannot check" list also lacks "that a change made between a rule change and the next labelling labelled every row again where it had to".
4. **Removing a contrary row in the interim.** *Fix, for the maintainer:* "or leaves `Weakens` or `Contradicts` or is removed from them".
5. **Rule 7 against kept labels.** *Fix, for the maintainer:* after "apply at once" add "; where one of them would return a row to labelling, every row is labelled again".
6. **The role file does not mention the named result.** *Fix:* in step 1 of *How you work*, after "(Source ID, hypothesis ID) pairs" add ", with the result each row relies on,". It goes beyond the approved pointer, so ask the maintainer.
7. **First re-labelling left out of the harness sentences.** *Fix:* in both files write "A matrix that is re-labelled, or labelled again after a change to the labelling rules".
8. **"Lines are wrapped again at 79 columns" is not true** of `hypothesis-evaluation.md` line 829, which has 93. *Fix:* wrap the line and rebuild RI if needed.
9. **`CHANGELOG.md`, point 3 bullet.** It omits that a row leaving `Weakens` or `Contradicts` also triggers the full labelling, even where no verdict moves. *Fix:* after "toward support" add ", or that takes a row out of `Weakens` or `Contradicts`,".
10. **The HUM-3 `state.toml` and the card's *Next* paragraph** still list the rule proposal and the split as open, and name version 3. *Fix:* update both in step 4.

## Matters for the maintainer

1. M5, M6 and M7: approve the replacement texts, or accept each as a recorded limit.
2. A full labelling can be put off without limit under the passage of point 3. Decide whether to accept that or to name the owning issue and step each time.
3. Notes 1, 2, 4, 5 and 6 can join a later rule proposal.

## Limits of this review

- I am a Claude-family model, as is the author. This is no model-diversity check.
- The approved text contains sentences proposed by red-team reports of `claude-sonnet-5-6` (on draft 1) and `claude-opus-5-6` (on draft 2). I share a model with the second, so I read its sentences (F1 to F7) with less independence. My model also wrote M1 to M3 of review 1 of version 3.
- The approval rests on the author's account.
- I did not review the tool's code. Statements about it rest on its documentation.
- My cases are constructed. How two labellers will apply the text is untested.

## Independent review record

- **Primary agent or reviewer:** `claude-fable-5-2`
- **Independent reviewer:** independent-reviewer role
- **Reviewer model ID and session:** `claude-opus-5-6`, clean subagent session of 2026-12-27
- **Access to the author's notes or session:** None. I read only the task file under `/tmp/s177h`
- **Flow reviewed:** governance and method change (#236), part A
- **Materials independently checked:** as listed above
- **Originals opened by the reviewer:** none; no source use changed
- **Numbers recomputed:** passages, test counts, evidence-table counts, record fields and line lengths, by script
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable
- **Full-check scope and sampled uses:** all eleven passages and pointers, and all changed records and harness sentences; no sampling
- **Review round:** 1
- **verification_id confirmed by this review:** none
- **Model-diversity check for the cluster:** not applicable; no verdict is merged
- **Outcome:** Corrections required
- **Discrepancies found:** M1 to M7; notes 1 to 10
- **Corrections completed:** none (read-only)
- **Human decision required:** yes, on M5 to M7
- **Review date:** 2026-12-27

**Corrections required**
