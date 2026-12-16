# Issue #147 (C2 matrices): second independent review, part A (Intent)

- **Reviewer model ID:** `claude-sonnet-5-5` (Sonnet 5.5). The author is `claude-fable-5-2`, so I am not the author.
- **Date:** 2026-12-16
- **Reviewed head:** 8a4bacc (branch `issue-147-c2-matrices`, base main 7bceea9)
- **Scope:** INT-1 and INT-2. Sources: P-2024-05, P-2024-06, P-2024-07, P-2025-17, P-2025-18, P-2025-20, P-2025-21, P-2026-23, P-2026-01. Also the E3 sentence for P-2024-07 and the dated use note in the P-2026-01 brief.

**Disclosure.** I am the same model as the first-round reviewers, the strength-rater "Rater A" and the batch 14 brief reviewers. I wrote none of the work, but the Claude-family limit applies. I am not the model-diversity check, which the author's record lists as not provided.

## Outcome: Confirmed

I found no material finding. The verdicts (INT-1 `Open`, INT-2 `Open`) follow from the rows. The first-round material finding is resolved. There are six non-material findings (N1 to N6). I did not complete one source check: I could not open the original of P-2026-01, so its row and sentence stand on the brief only (see *Originals and checks*).

## What I read

**In full, first line to last:**
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `evidence/SOURCES.md` (164 lines, in two pages).
- `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md` (746 lines, all sections, not only the five named).
- `.claude/agents/independent-reviewer.md` and the skills `independent-review` and `validator-pitfalls`.
- The nine briefs under `evidence/primary/`, first line to last. For P-2026-01 that includes the preserved May and July history.
- `research/hypotheses/INT-1` and `INT-2` (statement, matrix, state).
- `research/hypotheses/nodes/INT.md`.
- The first-round report `governance/reviews/issue-147-2026-12-16-c2-matrices-review-part-a.md`.
- The implementation record up to and including *First independent review*.
- The work record.
- The retrospective pre-registration.
- The strength-rating record sections *Agreement*, *Limits*, *Addition after the first review*, *Resolution*, *Result after the first review*, and Rater A's table in full.
- The C2 rows and system-model rows of `research/hypotheses/register.md`.
- `git diff d834ff8 8a4bacc` for my files, and the E3 diff.

**Only in part:**
- Rater B's table. I saw the nine INT rows and the P-2026-01 addition. The output was cut after the first Design rows, and those rows are not mine.
- The rating-record rows for Requirements and Design.
- `report/01_the_illusion.md`: only the Intent passages, lines 80 and 120 to 162, and the diff.

**Not read:** `CONTRIBUTING.md` (no PR opened), `README.md`, `REFERENCES.md`.

## Originals and checks

**Commands run in the worktree.**

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| Repository Intelligence `verify` | fresh |
| `python3 tools/repository_gate.py ... --base 7bceea9 --head HEAD` | passed |

**E7: `python3 -I tools/claim_check.py <brief> --source <text>`.**

| Source | Quotes | Numbers | Text SHA-256 (prefix) |
| --- | --- | --- | --- |
| P-2024-05 | 21 found, 0 not found | 184 found, 6 not found | `34f59a93…` |
| P-2024-06 | 43 found, 0 not found | 350 found, 49 not found | `bae2cdae…` (raw), `8da404b7…` (layout) |
| P-2024-07 | 41 found, 0 not found | 317 found, 45 not found | `a5b2dd87…` (raw), `6eab4fd8…` (layout) |
| P-2025-17 | 39 found, 0 not found | 51 found, 0 not found | `ce0a4c48…` |
| P-2025-18 | 39 found, 0 not found | 18 found, 0 not found | `0a0b1d5e…` |
| P-2025-20 | 15 found, 0 not found | 92 found, 1 not found | `7007350e…` |
| P-2025-21 | 15 found, 0 not found | 197 found, 4 not found | `a1ba28a5…` |
| P-2026-23 | 21 found, 0 not found | 89 found, 3 not found | `3002a4c3…` |
| P-2026-01 | not checked: the NBER PDF is not among the supplied texts, and the host is blocked at the proxy (HTTP 403) | | |

I checked the unfound numbers I sampled by hand. They were figure reads (the brief marks them approximate) or repository ratios, such as 62% and 79%, 49.4%, and −33.3%.

**Hand checks against the originals of the figures the node text relies on.**
- Cao and Bhatia: 0.205 and "21%" (line 563); 3.5% (p=0.050) and 5.8% (p=0.003) (line 599).
- Table 5, columns 1 and 2: −0.035* and −0.058***, and with venture controls −0.031 (no star) and −0.051**.
- Table 5, column 3: 2021 is −0.017 (0.014), 2023 is −0.033, 2024 is −0.034.
- Kim, Kang and Song: 95.1% to 97%, and Table A7 solo 0.491 to 0.453. I recomputed that solo launches are 88% of the rise in launches from Table A1.
- Ye: −0.0021 (t −1.42); 0.4382 (2.21); 0.0796* (1.68); −0.0065 (−2.66).
- Asam and Heller: −4.793, −2.169 (45% of the headline), −3.084 (64%), −0.579.
- Hoffmann et al.: 0.054 and −0.100; first stage 0.061; Microsoft Corporation and GitHub Inc. on the title page; "financial and administrative support from GitHub"; usage and eligibility "proprietary to GitHub".
- Ulloa et al.: the accountability passages.

**Unresolved.**
- The original of P-2026-01 (NBER WP 35275) could not be opened. The row and the sentence are checked against the brief only.
- I could not open the project thread for the maintainer's decision. The quotation in the work record is "згоден з послабленням доказів", and the question it answered is not verifiable by me.

## Part A: checks on the current text

**Rows and directions.**
- **Directions.** All 10 rows (8 in INT-1, 2 in INT-2) are `Cannot distinguish`. This is sound.
  - For the quantitative sources, INT-1 and ALT-3 predict the same pattern. None measures justification, selection quality or value.
  - For P-2025-17 and P-2025-18 on INT-2, and P-2025-18 on INT-1, the brief says `Context`. That is stated practice without an outcome or comparison.
  - For Ye (P-2025-21), the trigger (more comparable admissions) is not observed, so an absent trigger is not a disconfirmation.
- **Independence.** `product-hunt-launches` (P-2025-20 and P-2026-23) is correct. The other families are distinct. The Asam and Heller caveat about overlap with P-2025-20 on financing is respected, because no `Supports` row exists. The same label for P-2025-18 appears in both matrices.
- **Strength, re-derived.** All 10 rows are `Weak` under rule 3.
  - No row has direct fit. Each of the nine INT-1 sources, and each of the two INT-2 rows, measures a neighbour.
  - Each also has two or more major concerns (4 to 5 in the briefs), or is descriptive.
  - P-2024-07 is `Weak` under both the rubric and the E3 cap.
  - Both raters gave `Weak` for all nine original pairs, and for P-2026-01 (rated in fresh sessions after round 1, with the concerns taken from the brief's prose).
  - The matrices carry the agreed values (E6). The record exists. Agreement is 41 of 42 for the cluster, and the one disagreement is not mine.
- **Assessment lines and verdicts.**
  - `direction: Open · certainty: Not assessed · derived: yes` is the correct unassessed form.
  - No pre-registration line is required for an unassessed matrix.
  - The pre-registration record exists and names P-2026-01 among the sources added after the first review.
  - E1 derives `Open` (no `Supports` row, no material `Weakens` or `Contradicts` row).
  - The summary row (0 supporting families, `Straw in the wind` / `None available`) and the gap-map counts (0/0/8 and 0/0/2) match the matrices.
  - The built register matches (`check` passed).
- **Omitted sources.**
  - Only the eight C2 briefs name INT-1 or INT-2.
  - The author's keyword screen of the other briefs is acknowledged as a limit. I scanned independently for incentive and admission terms.
  - P-2026-12 (mandate metric: merged PRs per engineer) is the nearest candidate. Its outcome is authored PRs, an implementation count, not admission of initiatives, so its omission is defensible (N5).

**E3 sentence for P-2024-07** (`governance/hypothesis-evaluation.md`, added after the Chen–Stratton sentence).
- It says three things: two of the authors are listed with Microsoft Corporation and GitHub Inc.; the study uses GitHub's proprietary usage and eligibility data; it acknowledges financial and administrative support from GitHub.
- All three are supported by the brief and by the original.
- The sentence does not assert who ran the analysis, which the brief says the paper does not state. It rests on the maintainer's decision and says no more than the brief supports.

**P-2026-01 dated use note.**
- The note says the INT-1 row is `Cannot distinguish` / `Weak` and that one sentence in the node text rests on the marketplace analysis.
- This matches the matrix, the node and the brief section *Marketplace analysis*.
- The register is a non-resetting `Current use` path, already listed. Front matter is unchanged (`Verified`, 2026-11-29), and `evidence_state_check` passes.

**Node text for INT.**
- No E8 violation (the validator passed).
- Figures match the briefs and the originals, apart from the qualifications in N1 and N3.
- "Seven quantitative sources" and "eight rows" are correct.
- Method fields, verdicts by function, detection metrics and interventions are consistent with `Open`. Both interventions are graded `Proposed`, and INT-2 is explicitly labelled "no registered comparison".

## First-round findings: status

| First-round finding | Status |
| --- | --- |
| 1 (material): P-2026-01 missing from INT-1 | **Resolved.** The row is added with family `nber-github-cohorts` (as in the C1 matrices). Two blind ratings gave `Weak`. The node text says seven sources and eight rows. The sentence follows the brief. The gap map reads 0/0/8. The pre-registration lists the late addition. The screen of the other briefs is recorded. |
| 2: INT-1 test type | **Resolved.** The clause "the directions on proxies are recorded in the text only, and every row is `Cannot distinguish`" is added. |
| 3: Kim wording | **Resolved.** Node text now reads "a lower solo share of the daily Top 10 (0.491 to 0.453)", matching Table A7. |
| 4: Cao survival range | **Partly resolved.** The pre-period coefficient is added. The venture-control figures are not (N1). |
| 5: Asam and Heller attribution | **Resolved.** "About half as large without rounds after March 2023, and about two thirds remain with an investor-attention control" matches the computed 45% and 64%. |
| 6: stale E3 text in the P-2024-07 brief | **Not applied** (N2). The author discloses it as open item 3. |
| 7: INT-1 system links | **Resolved.** The upstream half is removed, and the sentence says MKT-1 and VAL-1 are not drawn in the model. |

## Findings (all non-material)

**N1. Cao and Bhatia survival range, wording.**
- *File and text:* `research/hypotheses/nodes/INT.md`, INT-1 paragraph: "one-year survival down by 3.5 to 5.8 percentage points (the 2021 pre-period coefficient has the same sign and about half the size)".
- *Problem:* The author declined the first-round fix because the controls figures were "not re-verified". I checked them in the original (Table 5, columns 1 and 2): with venture controls the partial-exposure estimate is −0.031 with no significance mark, and full exposure is −0.051**. The brief states the same. The range 3.5 to 5.8 is the no-controls Model 1. "About half" holds against the 2023 and 2024 yearly coefficients (−0.033, −0.034), not against 5.8 (0.017 / 0.058 = 29%).
- *Fix:* Replace with "one-year survival down by 3.5 and 5.8 percentage points for partial and full exposure (3.1, not significant, and 5.1 with venture controls; the 2021 yearly coefficient has the same sign, −1.7 points against −3.3 and −3.4 for 2023 and 2024)".

**N2. Stale statements in briefs that the node text has since corrected or the playbook has decided.**
- *Files and text:*
  - `evidence/primary/2024-hoffmann-generative-ai-nature-of-work.md`, "Facts for the E3 cap (decision for the maintainer)" and "Whether 'a vendor runs' covers this case is not decided here." This contradicts the E3 sentence now in `governance/hypothesis-evaluation.md`.
  - `evidence/primary/2026-kim-generative-ai-solo-entrepreneurship.md`, INT-1 row: "no gain in solo representation at the top". Its own Table A7 entry (solo 0.491 to 0.453, p = 0.002) shows a fall, and the node text was corrected.
- *Fix:* Add a dated note to each brief, as this change already did for P-2026-01. For Hoffmann: "2026-12-16: the maintainer decided that the E3 cap applies (hypothesis-evaluation.md, Caps)". For Kim: "2026-12-16: the solo share of the daily Top 10 fell, 0.491 to 0.453 (Table A7); the node text states this." Editing a body note does not reset state.

**N3. Demirer, Musolff and Yang sentence, two small overstatements against the brief.**
- *File and text:* `nodes/INT.md`: "entry rises on iOS and SourceForge".
- *Problem:* The brief (*Marketplace analysis*) says SourceForge has a "slight entry increase". It also says the usage statements concern "new non-incumbent cohorts". The sentence drops both qualifiers. The original was not available to me.
- *Fix:* "entry rises on iOS and slightly on SourceForge, … over three months new non-incumbent cohorts' iOS rating totals are roughly stable…".

**N4. INT-2 system link names a link the model does not draw.**
- *File and text:* `nodes/INT.md`, INT-2 *System links*: "earlier stops lower the load on Requirements and Design (inferred)".
- *Problem:* The system model has only Intent → Requirements. This is the same issue first-round finding 7 raised for INT-1.
- *Fix:* "earlier stops lower the load on Requirements and, through it, Design (inferred)".

**N5. Recording of the screen for other sources.**
- *File and text:* the implementation record's *How rows were chosen*.
- *Problem:* The screen is by keyword (the record says so). P-2026-12's mandate, which measures merged PRs per engineer, is an activity-rewarding practice that the screen could miss. I judge its exclusion defensible, because its outcome is implementation volume.
- *Fix:* One sentence in the record: "P-2026-12 was considered for INT-1 and not entered, because its outcome is authored and merged PRs, not admitted initiatives."

**N6. Ulloa wording.**
- *File and text:* `nodes/INT.md`, INT-2: "respondents say decision accountability stays with them".
- *Problem:* The original (lines 627 to 647) concerns accountability for outcomes and outputs of work delegated to GenAI ("accountable for outcomes", "posted under my name"), not accountability for deciding what to admit. The brief uses the same gloss.
- *Fix:* "respondents say accountability for AI-assisted work stays with them".

## Sample, by location

- Full check: all ten rows; INT-1 and INT-2 summary and gap-map rows; the node's figures, method fields, function verdicts, metrics and interventions; the E3 sentence; the P-2026-01 note.
- Sampled other uses: `report/01_the_illusion.md` lines 80, 150, 154 and 162 (Intent boundary, `Open`, consistent); the system-model row Intent → Requirements; the CHANGELOG entry; `SOURCES.md` rows and `current_use` for the nine sources.
- No defect was found beyond N1 to N6.
