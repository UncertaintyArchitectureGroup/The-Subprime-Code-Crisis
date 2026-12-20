# Issue #208 AC-7: second independent review of the C1 re-rating

- **Reviewer model ID:** claude-sonnet-5-5. I run on the same model as rater A and as the first reviewer. This session did not rate and had no access to the author's notes or the raters' prompts. Rater B is claude-opus-5-5. The author is claude-fable-5-2.
- **Review date:** 2026-12-20
- **Reviewed head:** d54a83a. **Previous reviewed head:** c39b421. **Base:** 52fde9c. Worktree `/tmp/rvc1b`, read-only. Commands that write ran in a copy at `/tmp/rvc2-scratch/wt`.
- **Statements about maintainer decisions** (the "Так роби", "Роби далі" and "Так звісно" approvals) come from the author's records. I could not verify them.

## Outcome: Corrections required

- **One material finding (Finding 1):** a stale certainty statement in `REV.md` line 132.
- **One non-material finding (Finding 2):** the implementation record leaves unmarked false statements.
- **Everything else holds:**
  - All matrix values are correct.
  - The six findings of the first review are applied, with one exception: the implementation record was not edited in place (Finding 2).
  - Every command passes.
- **Round limit:** this is the second `Corrections required` on this change. Under `AGENTS.md` and `governance/independent-review.md` (M9), the author does not start a third round alone. The maintainer decides whether to correct, accept with a recorded limit, or stop.

## Start-of-work declaration (role: independent-reviewer)

- **Issue and plan:** active issue #208, AC-7. Live master plan #143. Scope approval is the author's unverified statement.
- **Flow:** independent review of a hypothesis-assessment change (E1 derived verdicts, E6 blind double rating). No source flow applies.
- **In scope:**
  - The nine C1 matrices.
  - `nodes/COD.md` and `nodes/REV.md`, one status sentence in `register.md`, and the rebuilt register.
  - The author's two records, the first review file, the work record, `CHANGELOG.md`, `governance/memory.md` and the RI output.
  - The 26 Source IDs of the matrices. The briefs of P-2026-13 and P-2026-14 were read whole.
- **Evidence review:** not required. **Integration audit:** not required, because the register is a non-resetting path.
- **Content synchronization assessment:** required of the author. I checked it.
- **Independent reviewer:** I am the reviewer.
- **Substantive-change discussion:** not triggered by my review. The two resolved rows remain open to maintainer overrule.

## What I read in full (Read tool, first line to last, paged where long)

- `AGENTS.md` (1–511), `DOCTRINE.md`, `GLOSSARY.md` and `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md` and `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md` lines 454–710: the whole *Source strength rubric* and *Derived verdicts* sections.
- The `evidence/SOURCES.md` rows of P-2026-13, P-2026-14, P-2025-13, P-2026-12 and P-2025-12.
- The first review (219 lines).
- The implementation record (179 lines), the rating record (417 lines, in three reads) and the work record (27 lines).
- The whole `git diff c39b421 d54a83a`: CHANGELOG, memory, work record, both author records, the three research files, the `register.md` diff, the generated-register diff and the `agent-context.json` diff.
- The nine matrix files.
- `research/hypotheses/nodes/COD.md` (341 lines) and `REV.md` (480 lines).
- The briefs of P-2026-13 (302 lines) and P-2026-14 (349 lines).

Nothing was read in part.

I also searched or sampled these, without reading them in full:

- The matrix-row lines of all 26 briefs.
- `register.md` lines 120–160 and 876–930.
- The repository text for leftovers.

## Originals and E7

- I opened no original and used no network.
- E7 `claim_check`: **not checked**. I have no original text and no SHA-256.
- This change adds no quote or number to any brief. The rubric says a mark is "taken from what the brief records", so the test I applied is brief-to-rubric.
- Marks that rest on unopened originals are not independently validated. This limit carries over from the first review.

## Commands run and results

All ran in the scratch copy. I wrote nothing into `/tmp/rvc1b`.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | context is fresh |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 52fde9c --head d54a83a` | Repository Gate passed |
| `/tmp/rvc2-scratch/cmp.py` (my script) | see item 3 below |
| `/tmp/rvc2-scratch/briefs.py` and manual `grep` (my scripts) | see item 5 below |

## The six findings of the first review

| # | First-review finding | State at d54a83a |
| --- | --- | --- |
| 1 | P-2026-13 in REV-2 (tested AI review aids) to `Weak` (material) | **Applied with the reviewer's text** in the matrix row, the assessment line (`Not assessed`), the removed pre-registration line and its blank line, the `register.md` summary row, the `REV.md` card paragraph (the replacement text is word for word) and the verdicts-by-function cell (word for word). CHANGELOG, memory, the work-record `reason` and the rating record are updated. The "Three rows change" edit in the REV paragraph is correct. **Not applied inline:** the implementation record (see Finding 2). **Missed by both reviews:** `REV.md` line 132 (Finding 1 below). |
| 2 | P-2026-14 in COD-1 (correct accepted useful change) to `Moderate` (non-material) | **Applied with the reviewer's text.** The matrix row is changed. The COD.md paragraph ("Six rows change" and the replacement text) is word for word. CHANGELOG (five rows, P-2026-14 added), memory, the rating record (resolutions section, outcome clause, new row, "five rows that rise", derived-verdict table) are updated. |
| 3 | The "three briefs" count is wrong (material under the count rule) | **Work record: applied word for word. Memory: applied** (eight briefs). **Implementation record: not edited in place.** The Evidence bullet (line 96) still says "Three briefs". The record adds an item 3 stating that the bullet is superseded (Finding 2). |
| 4 | Stale "one `Moderate` row and one `Weak` row" sentence | **Applied word for word** in the COD-1 (activity) 2026-12-20 paragraph (`COD.md` lines 307–309). |
| 5 | Two "result named" entries do not match the cards | **Applied** with the reviewer's two sentences, word for word. The author placed them as one paragraph after the "Results named for pairs" table (rating record line 37) instead of in the table. The text is identical, so this is a placement difference only. |
| 6 | P-2025-13's `Moderate` depends on the All Hands AI default | **Applied** as open point 6 in the implementation record, with the review-1 reference and no verdict impact. |

## Re-derivation of the two resolved rows

### P-2026-13 in REV-2 (tested AI review aids): `Weak`. I agree with the first reviewer.

- **Checklist marks.** The brief marks the design as quasi-experimental with no major concern. Precision is Minor (p-value and odds ratio, no interval). So the result is a controlled comparison with no major concern, no reported uncertainty, and fit as the only open question.
- **Direct fit would give `Moderate`** under rule 2, first clause.
- **Indirect fit gives `Weak`.** The stricter sentence applies: a p-value alone with indirect fit does not meet the clause for a design that would be `Strong`.
- **The card itself classes assertion judgment as neighbouring**, in three places. I verified each:
  - the summary-of-findings outcome cell ("measured only by neighbours: recommendation overlap, assertion judgment, PR closure time");
  - the gap-map paragraph;
  - the 2026-12-12 marks table (`REV.md` line 414, "Indirect: assertion judgment, not review").
- **The brief says the task is "not production review"** (lines 175–176, 215).
- **E6 prefers the cautious value** while a reading is in doubt.
- **One residual ambiguity, in the card, not in the row.** The part statement reads "review detection or judgment accuracy", which supports the raters' direct reading. I weigh the card's own three neighbour classifications above the statement's wording. The maintainer may overrule. I record no disagreement.

### P-2026-14 in COD-1 (correct accepted useful change): `Moderate`. I agree with the first reviewer, with a recorded caveat.

- **Checklist marks.** The design is randomised with no major concern. The extension result has a recorded standard error (total effect 0.038, SE 0.103, p = .712, brief line 153 and the checklist line 264), marked Minor. Fit is neighbouring. Rule 2, second clause: it would be `Strong` with direct fit and has reported uncertainty, so `Moderate`.
- **Which result the row relies on.** The brief's own COD-1 entry (line 221) names the extension comparison with its statistics. The initial-task means are figure-only and carry no recorded statistic. The comprehension result has p and d bounds only.
- **Both raters of record gave `Moderate`.** Each stated the condition that the row rests on the extension result.
- **Caveat.** The same COD-1 entry also names the initial completion gain. If the row were taken to rest on that unread result, it would be `Weak`. The rubric says a mark is taken "from what the brief records", so an unread figure cannot ground a mark. I therefore take the extension result. This is the one value in the change that depends on a reading. It is a `Cannot distinguish` row, so it affects no verdict or assessment form.
- **No disagreement between reviewers.**

## Matrices against the raters' tables

I ran `/tmp/rvc2-scratch/cmp.py`. It parses both raters' tables of record from the rating record and the nine matrix files.

- **Pairs:** 69 pairs in each table and in the matrices; the key sets are identical.
- **Agreement:** 68 matrix cells equal both raters' value. One differs: P-2026-13 in REV-2 (tested AI review aids). Both raters gave `Moderate`, the matrix has `Weak`, and that is the first reviewer's resolved value.
- **P-2026-14 in COD-1 (correct accepted useful change)** is `Moderate` in both tables and in the matrix. It equals the first reviewer's value.
- **`Moderate` rows in the matrices: 6** (the record says six). `Weak`: 63. Each rater's table holds 7 `Moderate` and 62 `Weak`.
- **Rows that differ from base 52fde9c: 10.** I got this by reading the nine matrix files at the base commit. They are P-2026-01 ×2, P-2026-02, P-2025-01, P-2025-13, P-2026-14, P-2026-10, P-2026-12 (REV-1 mechanism), P-2026-08 and P-2026-13. The records say ten.
- **No matrix value is neither a rater value nor the resolved value.**

## E1 verdicts and assessment forms (nine matrices)

| Matrix | Rows | Derived verdict | Form |
| --- | --- | --- | --- |
| COD-1 (activity versus delivery output) | 2 `Supports` at `Weak` | Provisional support | graded, `Very low` |
| COD-1 (correct accepted useful change) | 3 `Supports` at `Weak`, 1 non-material `Weakens` | Provisional support | graded, `Very low` |
| COD-2 | no `Supports`, no material contrary row | Open | `Not assessed` |
| REV-1 (review-process component) | `Supports` rows including one `Moderate` | Provisional support | graded, `Very low` |
| REV-1 (demand/capacity mechanism) | one `Weakens` at `Weak` | Open | `Not assessed` |
| REV-2 (specified combination) | three `Weakens` at `Weak` | Open | `Not assessed`, no pre-registration line |
| REV-2 (tested AI review aids) | three `Weakens` at `Weak` | Open | `Not assessed`, no pre-registration line |
| TST-1 | none | Open | `Not assessed` |
| TST-2 | `Supports` at `Weak` | Provisional support | graded, `Very low` |

- The validator also passes.
- Both REV-2 summary rows in `register.md` read `Open | Open | Not assessed | — | — | 0`. The gap-map counts are unchanged and correct (0 / 3 / 8 and 0 / 3 / 1).
- The status sentence in `research/hypotheses/register.md` (lines 150–152) is correct. Ten rows change, no verdict changes, and both REV-2 matrices take the ungraded `Open` form.

## Sentences added or changed in `git diff c39b421 d54a83a` (outside the review file)

I checked each against the briefs, the first review and the rating record. Every other sentence is supported, including the following:

- COD.md "Six rows change" and "Five `Cannot distinguish` rows" (verified count: six, five). The Balepur sentence is supported by brief lines 153, 221 and 264 and by the brief's statement that the initial-task means are not read.
- REV.md "Three rows change". The REV.md reasons are supported by the card's own neighbour classifications.
- The `Not assessed` cell text.
- CHANGELOG: "Ten rows", the list of five `Cannot distinguish` rows, and "no material contrary row remains in either".
- Memory: "69 of 69", the eight named briefs, and the P-2025-13 and P-2026-14 notes.
- Work record: `reason` ("ten changed row strengths and two assessments that move to the ungraded form") and the eight-brief `evidence` text.
- Rating record: the "Rows whose strength changes" table (ten rows), the "Resolutions" section, "six `Moderate` rows and 63 `Weak` rows" and "the five rows that rise".

## Briefs carrying superseded dated values

I used a script plus manual `grep` on the "matrix rows" statements of all 26 briefs. The eight named briefs **do** carry values this change supersedes:

- P-2026-01: `Supports` / `Moderate`.
- P-2026-08: REV-2 `Weakens` / `Moderate`.
- P-2026-12: REV-1 mechanism `Cannot distinguish` / `Moderate`.
- P-2026-02, P-2025-01, P-2025-13, P-2026-10 and P-2026-14: COD-1 `Cannot distinguish` / `Weak`.

Other briefs:

- **No other brief of the 26** carries a value this change supersedes. The brief of P-2026-13 states REV-2 `Weak`, which matches again.
- **One related fact:** the brief of P-2026-04 states `Moderate` for its rows. The 2026-12-16 E3 cap superseded that, not this change. `governance/memory.md` records it. The "eight" is therefore correct as scoped.

## Findings

### 1. MATERIAL. `REV-2 (tested AI review aids)` is still described as graded at `Very low` certainty in an unmarked present-tense sentence

- **Location:** `research/hypotheses/nodes/REV.md` line 132. It appears in the generated `report/appendices/mechanism-hypotheses.md` at line 2259.
- **Text now:** "(Dated 2026-11-29; since 2026-12-15 REV-2 (tested AI review aids) is `Open`: the rows lean against the aids at `Very low` certainty.)"
- **Problem:**
  - The matrix is now `Not assessed`, and the summary row says `Not assessed | — | —`.
  - The sentence is not marked as history. The new 2026-12-20 paragraph marks only the "2026-12-15 re-derivation paragraphs below" as history, and line 132 lies above.
  - The first review required the same kind of statement to be corrected in the verdicts-by-function cell (its finding 1). This is the sibling statement, and neither review caught it.
- **Exact fix** (edit the file under `research/hypotheses/`, then run `python3 tools/hypothesis_register.py build`): replace the parenthetical with
  "(Dated 2026-11-29; since 2026-12-15 REV-2 (tested AI review aids) is `Open`. Its assessment has been ungraded (`Not assessed`) since 2026-12-20, because no contrary row is `Moderate`.)"
- **Follow-on:** rebuild the register, rebuild RI, and re-check `CHANGELOG.md` and memory. Neither mentions line 132, so I expect no change there.

### 2. NON-MATERIAL. The implementation record keeps false first-submitted statements; the warning sits only at its end

- **Location:** `governance/reviews/issue-208-2026-12-20-c1-rerating-implementation.md`.
- **The reviewer's fix was not applied inline.** The first review asked for the count change in the implementation record, for the P-2026-13 and P-2026-14 changes and for removal of the "closest call" open point. The author chose to keep the first-submitted sections and append a section instead.
- **Statements that are now false but are not marked where they stand:**
  - line 54: "Eight rows change strength";
  - line 59–62: "P-2026-14 … stays `Weak`";
  - line 76: "**P-2026-13 stays `Moderate`**";
  - line 96: "Three briefs state dated matrix values";
  - line 109–112: open points 1 and 2;
  - line 113: "four `Cannot distinguish` rows".
- **The only markers** are in the appended section *First independent review and corrections*, at line 136 and below. A reader who stops before it sees the old statements first. The appended section is well formed. Its item 3 explicitly marks the Evidence bullet as superseded.
- **Judgment on whether it is clear enough:** it is adequate as history, because a record "written before independent review" is legitimately kept. It is not clear enough for a skim of the upper sections. This is non-material, because the appended section is accurate and no matrix or register text depends on the old statements.
- **Exact fix:** insert after line 8 (the intro paragraph), as a new paragraph:
  "**Current state after the first review (2026-12-20).** The sections from *What was done* to *Least-sure judgments* describe the change as first submitted (head `c39b421`). Where they differ from the section *First independent review and corrections* below, that section is current: ten rows change strength, not eight; P-2026-13 is `Weak` and P-2026-14 `Moderate`; eight briefs, not three, carry superseded dated matrix values; both REV-2 matrices are `Not assessed`; open points 1 and 2 are resolved by the reviewer."
- **Optional but closer to the first review:** also replace line 96–103 of the Evidence bullet with the reviewer's text from review 1, finding 3.

### Observations (no change required)

- Finding 5's two sentences sit in a paragraph after the table, not in the table cells. The wording is identical to the reviewer's.
- The 2026-12-17 memory line (line 33) still lists open items that this change closes. It is dated history. The new 2026-12-20 line follows it.

## Scope and other checks (items 6–7)

- `git diff --stat 52fde9c d54a83a` lists 16 files, all within the stated scope. No brief, registry row, report chapter or protocol changed. `git diff --stat` shows no `evidence/` path.
- The work record's `independent_review = "Review unavailable"` is a non-confirming placeholder. Its comments are updated and name the first review.
- The first review file is in place. I cannot verify that it is verbatim. Its content is consistent with this change.
- **Leftover search** outside the history of earlier changes, for:
  - "Kaufman `Moderate`";
  - "P-2026-14 `Weak`" or "stays `Weak`";
  - "four rows";
  - "eight rows";
  - "Very low" with tested aids.
- The only stale statement found outside dated-history text is Finding 1 above. The "Kaufman `Moderate`" and "Very low" statements in `REV.md` lines 418 and 427 sit in the 2026-12-12 and 2026-12-15 paragraphs, which the new paragraph marks as history.

## Limits

- No originals opened, no network, and E7 not checked (see above).
- I did not open `/tmp/rate5` or any sanitized copy, so blindness rests on the rating record.
- I re-marked no checklist item. Marks are the briefs' marks, and the reading questions carried from PR #216 and PR #217 pass through.
- I am the same model as rater A and the first reviewer. This is not a model-diversity check, and the model-diversity check of `governance/independent-review.md` is not provided here.
- This review is not a verification and promotes no source.

**Outcome: Corrections required.**

The only material correction is Finding 1 (one sentence in `REV.md`, plus the register rebuild). Finding 2 is non-material. Because this is the second `Corrections required` on this change, the maintainer decides how to proceed (correct, accept with a recorded limit, or stop). My review does not hold at d54a83a as `Confirmed`.
