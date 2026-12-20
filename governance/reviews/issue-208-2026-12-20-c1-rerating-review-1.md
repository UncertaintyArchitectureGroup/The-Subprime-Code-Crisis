# Issue #208 AC-7: independent review of the C1 re-rating

- **Reviewer model ID:** claude-sonnet-5-5. This is the same model as rater A. I ran in a separate session that did not rate, and I had no access to the author's notes or the raters' prompts. Rater B is claude-opus-5-5. The author is claude-fable-5-2.
- **Review date:** 2026-12-20
- **Reviewed head:** c39b421 (worktree `/tmp/rvc1a`, read-only). **Base:** 52fde9c.
- **Scope source:** statements about maintainer decisions (the "Так роби", "Роби далі" and "Так звісно" approvals of 2026-12-17) come from the author's records. I could not verify them.

## Outcome: Corrections required

Findings 1 and 3 are material. Finding 2 is non-material under your test, but the matrix must carry the resolved value. Findings 4 to 6 are non-material. The matrices otherwise carry the agreed values (68 of 69 rows). The validator, the gate and the tests pass.

## Start-of-work declaration (role: independent-reviewer)

- **Issue and plan:** active issue #208, AC-7. Live master plan #143. Scope approval is the author's unverified statement.
- **Flow:** independent review of a hypothesis-assessment change (E1 derived verdicts, E6 blind double rating). No source flow applies.
- **In scope:**
  - The nine C1 matrices: COD-1 ×2, COD-2, REV-1 ×2, REV-2 ×2, TST-1, TST-2.
  - The Code, Review and Test node text, one summary row in `register.md`, the rebuilt register, and the two author records.
  - The work record, `CHANGELOG.md`, `governance/memory.md` and the Repository Intelligence (RI) output.
  - 26 Source IDs: D-2025-11; P-2023-01, 03; P-2024-03; P-2025-01, 02, 03, 10, 11, 12, 13, 14; P-2026-01, 02, 03, 04, 05, 07, 08, 09, 10, 12, 13, 14, 15, 16.
- **Evidence review:** not required. **Integration audit:** not required for a state change, because the register is a non-resetting path.
- **Content synchronization assessment:** required of the author. I checked it.
- **Independent reviewer:** I am the reviewer.
- **Substantive-change discussion:** may be triggered by the rubric reading in finding 1. I record my choice as E6 allows. The maintainer may overrule it.

## What I read in full

I read every item below with the Read tool, first line to last, paging where needed. Nothing was read in part.

- `AGENTS.md` (1–511), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`, both skills, `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md` lines 454–710: the whole *Source strength rubric* and *Derived verdicts* sections.
- The 26 `evidence/SOURCES.md` rows.
- The rating record (412 lines, in three reads), the implementation record and the work record.
- The whole diff. This includes all 60 changed lines of `agent-context.json` and the full generated-register diff.
- The nine matrix files, `nodes/COD.md`, `REV.md` and `TST.md`, and the six statement files.
- The `## Source strength` section of all 26 briefs.
- Whole briefs for P-2026-01, 02, P-2025-01, 13, P-2026-10, 12, 08, 13 and 14.

## Originals and E7

I did not open any original, because no network was used. I ran no E7 `claim_check`: the result is `not checked`, since I have no original text and no SHA-256.

This is acceptable for this change for two reasons:

- It makes no new claim about a source. No quote or number is added to any brief.
- The rubric says a mark "is taken from what the brief records", so the correct test is brief-to-rubric.

The limit is that marks resting on unopened originals are not independently validated. They are the P-2026-01 selection and conflict-of-interest marks, the P-2025-13 conflict-of-interest default, the unread P-2026-14 figures, and the four originals the author lists as not opened.

## Commands run and results

Everything ran in a scratch copy, `/tmp/rvc1-scratch/wt`. I did not write to `/tmp/rvc1a`.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| RI `verify` | fresh |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 52fde9c --head c39b421` | passed |
| `python3 tools/rating_compare.py` on the two tables | 69 rated by both, 69 agreed (100%), kappa 1.000 |

I also ran my own script, `/tmp/rvc1-scratch/cmp.py`. It compares the 69 matrix cells with both raters' tables. 68 are identical. The one difference is P-2026-14 in COD-1 (correct accepted useful change): both raters gave `Moderate`, the matrix has `Weak`.

- The raters' tables hold 7 `Moderate` and 62 `Weak` each. The matrices hold 6 `Moderate`.
- The discarded sessions match the tables of record on 29 of 30 pairs, as the author says. The difference is P-2026-14.
- `git diff --stat` shows only the stated files. No brief, registry row, report chapter or protocol changed.
- The work record's `independent_review = "Review unavailable"` is a non-confirming placeholder.
- I applied my proposed fixes to the scratch copy and rebuilt the register. The validator passed.

## Rows re-derived (first match wins; #208 *Concerns* rules, precision rule and E3 caps)

| Source | Matrix | Matrix | Mine | Reason |
| --- | --- | --- | --- | --- |
| P-2026-01 | COD-1 (activity) | Weak | Weak | Result (a) is quasi-experimental. Selection and conflict of interest are major, so there are 2 major concerns. Fit is direct, but rule 2 allows at most 1, so rule 3. No cap (academic authors). |
| P-2026-01 | COD-1 (correct) | Weak | Weak | Same 2 major concerns. Commits against releases is a neighbour. |
| P-2026-02 | COD-1 (correct) | Moderate | Moderate | Quasi-experimental, 0 major, standard errors printed, neighbour fit. This is the "would be Strong, indirect fit" clause of rule 2. |
| P-2025-01 | COD-1 (correct) | Moderate | Moderate | Randomised, 0 major, 95% CI +2 to +39%, neighbour fit. |
| P-2025-13 | COD-1 (correct) | Moderate | Moderate | Randomised, 0 major for each named result, standard errors reported, neighbour fit. No cap, because this is a user study. It hinges on the open conflict-of-interest default (note 6). |
| P-2026-10 | COD-1 (correct) | Moderate | Moderate | Quasi-experimental (counterbalanced), 0 major, wild-bootstrap 95% CIs, neighbour fit. |
| P-2026-12 | REV-1 (mechanism) | Weak | Weak | The review-load series is descriptive with 2 major concerns. The short-horizon proxies (Table IV, Table I) are neighbours and have no reported uncertainty, so Weak under any result. |
| P-2026-12 | REV-1 (process) | Moderate | Moderate | Table IV is observational with controls, 0 major, direct fit. Rule 2, first clause. |
| P-2026-08 | REV-2 (combination) | Weak | Weak | Descriptive, 1 major (precision). A single aid used alone is a neighbour. |
| P-2026-13 | REV-2 (tested aids) | Moderate | **Weak** | See 2a and finding 1. |
| P-2026-14 | COD-1 (correct) | Weak | **Moderate** | See 2b and finding 2. |

## Resolutions of the two open points (E6)

### 2a. P-2026-13 in REV-2 (tested AI review aids): my value is Weak

The part's statement says "review detection or judgment accuracy". The raters read "judgment accuracy" as direct, but the card's own text classes assertion judgment as a neighbour:

- The summary-of-findings outcome cell says "measured only by neighbours: recommendation overlap, assertion judgment, PR closure time".
- The gap-map paragraph says the same.
- The 2026-12-12 marks table in `REV.md` marks the row "Indirect: assertion judgment, not review".
- The scopes given to the raters list "judgment of single generated assertions outside review" as neighbouring. Kaufman's task is exactly that: judging a single `assert` postcondition. The brief says it is "not production review".
- The matrix's own assessment line still names `indirectness` among its downgrades. Keeping the sole material contrary row at direct fit contradicts that line.

With indirect fit, the stricter precision sentence applies: a p-value and odds ratio with no interval derives Weak, not Moderate. E6 also says the more cautious value applies while a reading is in doubt.

The consequence is that no material contrary row remains. The matrix takes the ungraded `Open` form, as REV-2 (specified combination) did. That changes an assessment line's form, so the finding is material.

### 2b. P-2026-14 in COD-1 (correct accepted useful change): my value is Moderate

Both raters of record gave `Moderate` on the extension result. The author's reason for `Weak` is that "the card names no such result" and that the row rests on correctness and comprehension results with no recorded uncertainty. The brief contradicts the second part:

- The brief's own COD-1 entry (the hypothesis-cards table, COD-1 row) names the initial-task completion gain and the extension comparison with "total effect 0.038, p = .712".
- The extension accuracy is a task-correctness result, and the brief records its standard error: 0.038, SE 0.103.
- The initial-task means are figure-only and unread. The brief records no statistic for them, so no row can rest on them.
- Comprehension is the HUM-1 and REV bearing, not the COD-1 one. The raters rightly rated it Weak in the REV rows.

So the row derives rule 2, second clause: randomised, 0 major, standard error reported, neighbour fit. It is `Cannot distinguish`, so it changes no verdict or assessment form. That makes it non-material by your test. The matrix must still carry the resolved value, and E6 gives the choice to the reviewer or the maintainer, not the author.

## Check-by-check results

- **Spot-checks (item 3).** I re-derived 25 unchanged `Weak` rows. All are Weak:
  - P-2026-12: COD-1 (activity), COD-1 (correct), COD-2, REV-2 (combination), REV-2 (aids).
  - P-2025-12: COD-1 (correct), REV-1 (mechanism), TST-1.
  - P-2025-02: REV-1 (mechanism), REV-2 (combination).
  - P-2026-01: REV-1 (mechanism).
  - P-2026-13: TST-1, TST-2, REV-1 (mechanism), REV-2 (combination).
  - P-2023-03, P-2026-05, P-2026-14 (REV-1 mechanism and REV-2 combination).
  - P-2026-04 (REV-1 process), P-2025-11 (REV-1 process), P-2023-01, P-2026-09 (TST-1, TST-2), P-2026-07, P-2025-03.

  The named result matches the card for P-2026-01, P-2025-02 and the P-2026-12 rows in COD-1 and REV-1 and REV-2. There are two small mismatches (finding 5).
- **Derived verdicts (item 5).** I derived all nine under E1 and every label holds:
  - COD-1 (activity): 2 `Supports` rows at Weak, no Moderate-or-Strong contrary row, certainty Very low, so Provisional support.
  - COD-1 (correct): 3 `Supports` rows at Weak plus one non-material Weak `Weakens`, so Provisional support.
  - COD-2, REV-1 (mechanism) and TST-1: no `Supports` row and no material contrary row, so Open (`Not assessed`).
  - REV-1 (process) and TST-2: Provisional support.
  - REV-2 (combination): three `Weakens` rows, all Weak, so no material row. `Open · Not assessed` is the E1 form.
  - REV-2 (aids), as submitted: P-2026-13 at Moderate is a material contrary row at Very low, so a graded Open.
- **Pre-registration line.** Removing it from REV-2 (combination) is right under E5, which requires the line only on "assessed" matrices. COD-2, TST-1 and REV-1 (mechanism) are in the same state and carry none.
- **Summary row.** The `register.md` row `Not assessed | — | —` matches COD-2. Supporting-family counts and the gap-map counts are unchanged and correct.
- **Card sentences (item 6).** Checked against the briefs and the rating record:
  - COD "Five rows change", "Four … Moderate", "Every supporting row is now Weak": true.
  - REV "Two rows change": true.
  - CHANGELOG "eight rows", "69", "agreed on every row": true.
  - Memory "69 of 69": true.
  - "29 of 30": true.
  - The 7-Moderate and 62-Weak split: true.
  - The only count that is wrong is the superseded-briefs count (finding 3).
- **Blindness and process (item 7).**
  - The scopes text names no source, row, direction or strength. The only match of a name-like term was "weaken" in card text.
  - It adds no condition that changes a value. One gloss is the call session's: "a source is direct only if it measures both sides" (and the matching line for COD-1 correct). It is not a card sentence and is non-material.
  - I could not open `/tmp/rate5`, so sanitization and prompts rest on the record. The raters' reading statements all say no strength was seen.
  - The three discarded sessions were discarded on process grounds (mandatory files unread). They are disclosed in full with tables, and the decision was made before the replacements ran. Discarding is defensible.
  - The one value that differs, P-2026-14, is also the pair on which the author later chose the discarded value. The calling session had seen that value. The record discloses this, and I resolved the pair independently.
  - The remaining partial reads are not material: the P-2026-04 and P-2025-02 checklists were read whole by the raters, and both are Weak on design and concern count regardless.
- **Item 8.** Nothing outside the stated scope changed. No brief was edited.

## Findings

**1. MATERIAL. P-2026-13 in REV-2 (tested AI review aids) should be `Weak`.** Matrix value `Moderate`, mine `Weak` (2a above). Fix:

- In `research/hypotheses/REV-2/matrix-tested-ai-review-aids.md`:
  - Line 6: `| P-2026-13 | Weakens | Weak | kaufman-assertion-study |`
  - Line 10: `**Assessment —** direction: Open · certainty: Not assessed · derived: yes`
  - Delete the pre-registration line and the blank line before it.
- In `research/hypotheses/register.md`, summary row of REV-2 (tested AI review aids): replace `| Open | Open | Very low | indirectness, imprecision, risk of bias | no | 0 |` with `| Open | Open | Not assessed | — | — | 0 |`.
- In `research/hypotheses/nodes/REV.md`, new 2026-12-20 paragraph: replace everything from "Unchanged: He et al.'s row" to the end of the paragraph with:

  "Unchanged: He et al.'s row in REV-1 (review-process component) stays `Moderate` (Table IV: observational with controls, no major concern, direct fit). In REV-2 (tested AI review aids) the Kaufman et al. row (P-2026-13) is now `Weak`, not `Moderate`, and the Crupi et al. row stays `Weak`. Both blind raters judged Kaufman et al.'s fit direct and gave `Moderate`, each noting that an indirect reading gives `Weak`; the independent reviewer chose the indirect reading on 2026-12-20, because the card itself lists assertion judgment among the neighbouring measures of this part (summary of findings, evidence gap map and the 2026-12-12 marks table) and a result with a p-value and odds ratio but no interval does not meet the clause for a design that would be `Strong`. No material contrary row remains in that matrix, so it takes the ungraded form (`Not assessed`) and stays **Open**; the 2026-12-15 re-derivation paragraphs below are history."
- In `REV.md`, the "Verdicts by function (Review)" table cell for the quality gate: replace "(2026-12-15 re-derivation; the rows lean against them at Very low certainty)" with "(2026-12-15 re-derivation; ungraded since 2026-12-20, because no contrary row is `Moderate`)".
- Rebuild with `python3 tools/hypothesis_register.py build`.

The dependent text needs these changes:

- `CHANGELOG.md`.
- The `governance/memory.md` line.
- The work record: `[changelog].reason`, which should say "ten changed row strengths and two assessments that move to the ungraded form".
- Both author records:
  - Move P-2026-13 from "Rows that were expected to change and do not" to "Rows whose strength changes".
  - Update the derived-verdict table entry for REV-2 (aids) to "Open, `Not assessed`".
  - Remove the "closest call" open point.

**2. NON-MATERIAL (no verdict or assessment form changes), but the matrix must carry the resolved value. P-2026-14 in COD-1 (correct accepted useful change) should be `Moderate`.** The E6 chooser is the reviewer or the maintainer, and the author took neither role. Fix:

- In `research/hypotheses/COD-1/matrix-correct-accepted-useful-change.md`: `| P-2026-14 | Cannot distinguish | Moderate | balepur-comprehension-rct |`
- In `research/hypotheses/nodes/COD.md`, the first new paragraph: replace "Five rows change." with "Six rows change.". Replace from "Four `Cannot distinguish` rows" to "four change nothing but the cell. Balepur et al. (P-2026-14) stays `Weak`: … until the reviewer or the maintainer decides." with:

  "Five `Cannot distinguish` rows are now `Moderate`, not `Weak`: Agarwal et al. (P-2026-02), METR's 2025 trial (P-2025-01), Chen et al. (P-2025-13), Gardella et al. (P-2026-10) and Balepur et al. (P-2026-14) are randomised or quasi-experimental results with no major concern and reported uncertainty, which the rubric rates `Moderate` with indirect fit. For Balepur et al. both raters gave `Moderate` on the condition that the row relies on the extension result, the only one with a recorded standard error (total effect 0.038, SE 0.103); the independent reviewer took that reading on 2026-12-20, because the brief's own COD-1 entry names that result and the initial-task and comprehension results carry no recorded interval. A `Cannot distinguish` row counts for no verdict, so these five change nothing but the cell."
- Update `CHANGELOG.md` (the five rows, with P-2026-14 added), the `governance/memory.md` line, and the rating record. In the rating record, rewrite the *Resolution* section and the clause "enters the matrix as `Weak`", and add a row to the "Rows whose strength changes" table. Change "four rows that rise" to "five".
- If the maintainer prefers `Weak`, record that as a maintainer decision. The author's own choice does not satisfy E6.

**3. MATERIAL under the count rule (no strength or verdict is affected). The "three briefs" statement is wrong.** Where the statement appears:

- Work record `[synchronization.non_applicable].evidence`.
- The implementation record, "Content synchronization assessment", Evidence bullet.
- The `governance/memory.md` entry: "the briefs of P-2026-01, P-2026-08 and P-2026-12 still state the earlier matrix values".

The briefs of P-2026-02, P-2025-01, P-2025-13 and P-2026-10 (line 16, and lines 244 and 225 of two of them) state COD-1 `Cannot distinguish` / `Weak`. The matrix now says `Moderate`. After fix 2, the P-2026-14 brief is stale too. Replace the work-record text with:

"No brief is edited. Eight briefs carry dated matrix values (after #146 (C1), 2026-11-29) that this change supersedes: P-2026-01 (COD-1 `Moderate`), P-2026-08 (REV-2 `Moderate`), P-2026-12 (REV-1 mechanism `Moderate`), and P-2026-02, P-2025-01, P-2025-13, P-2026-10 and P-2026-14 (COD-1 `Weak`, now `Moderate`). They are left for each brief's next Flow C and governance/memory.md records it."

Make the same count change in the implementation record and the memory entry. The P-2026-13 brief already states REV-2 `Weak`. That matches the matrix again after fix 1.

**4. NON-MATERIAL. Stale sentence not marked as history.** `nodes/COD.md` line 275–276 says "the convergence rests on one `Moderate` row and one `Weak` row". Append this sentence to the COD-1 (activity) 2026-12-20 paragraph:

"The sentence 'the convergence rests on one `Moderate` row and one `Weak` row' in the verdict bullet of the 2026-12-12 section above is history: both supporting rows are now `Weak`."

**5. NON-MATERIAL. Two "result named" entries in the rating record do not match the card's text.** Both values are unaffected: every candidate result derives Weak. Add the following text to the "Results named for pairs" table.

- **P-2026-12 in COD-2.** The card relies on median PR size 35 to 61 lines (§IV-A, App. E), not the review-load series. Add: "The card's COD-2 text relies on median PR size (35 to 61 lines, §IV-A, App. E), a descriptive change-size figure; the value is Weak for this result too, as a neighbour with no policy evaluated."
- **P-2025-12 in TST-1 and REV-1 (mechanism).** The card relies on the authors' "quality assurance as a bottleneck" interpretation, not Table 2. Add: "The cards' TST-1 and REV-1 (mechanism) text relies on the authors' interpretation, with no testing or capacity measure; the value is Weak for that and for the Table 2 result."

**6. NON-MATERIAL observation, no change required.** P-2025-13's `Moderate` depends on the open conflict-of-interest default. The paper does not say what All Hands AI sells. Its brief says in two places that All Hands AI "develops OpenHands", the tool studied. If a maintainer decision records that as a seller of tools of the kind studied, the mark becomes Major and the row Weak. Add it to the author's open points. It does not change any verdict.

## Limits

- No originals opened, and no network (see above).
- The sanitized brief copies, prompts and scopes files under `/tmp/rate5` were off limits. Blindness is assessed from the rating record only.
- The model-diversity check of `governance/independent-review.md` is not provided by this review. It runs on the same family as the author, and on the same model as rater A.
- Marks are the checklists' marks. The reading questions left with PR #216 and #217 carry through. I did not re-mark any item.
- This is the first review round. The outcome is not a verification, and it does not promote any source.

**Outcome: Corrections required.**
