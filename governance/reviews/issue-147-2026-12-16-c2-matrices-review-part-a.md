# Issue #147 (C2 matrices): independent review, part A (Intent)

- **Reviewer model ID:** `claude-sonnet-5-5` (Sonnet 5.5). Author: `claude-fable-5-2`, so I am not the author.
- **Date:** 2026-12-16
- **Reviewed head:** d834ff8 (branch `issue-147-c2-matrices`, base main 7bceea9)
- **Scope:** INT-1 and INT-2, plus the E3 cap sentence for P-2024-07. Sources: P-2024-05, P-2024-06, P-2024-07, P-2025-17, P-2025-18, P-2025-20, P-2025-21, P-2026-23.

**Disclosure.** Rater A (`claude-sonnet-5-5`) and the three clean-session reviewers of the batch 14 briefs for P-2024-06 and P-2024-07 are the same model as me. I did not write any of the work, but the Claude-family limit applies. I am not a model-diversity check, which the author's record also lists as unavailable.

## Outcome: Corrections required

There is one material finding (1) and six non-material findings (2 to 7). The verdicts (INT-1 `Open`, INT-2 `Open`) follow from the rows as written. Finding 1 is a completeness gap in INT-1's rows, not an error in the verdicts.

## What I read

**In full:**
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `.claude/skills/validator-pitfalls/SKILL.md`
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`
- `evidence/README.md`
- `governance/independent-review.md`
- `governance/hypothesis-evaluation.md` from line 219 to the end. That covers *Judge evidence by fit and independence*, *Direction and certainty*, *Evidence matrix*, *Source strength rubric*, *Derived verdicts*, *Mechanism, test type and system links* and *Node output for the playbook*. I did not read lines 1 to 218.
- The eight briefs, first line to last.
- `research/hypotheses/INT-1` and `INT-2` (matrix, statement, state).
- `research/hypotheses/nodes/INT.md`
- The C2 pre-registration, implementation record, work record and the register diff.

**In part:**
- `evidence/SOURCES.md`. The tool truncated its middle. I read the header, the status definitions, the rows of the eight in-scope sources, the other C2 rows and the maintenance rules. I did not read the secondary, documentary and methodology rows line by line.
- The strength-rating record: Rater A, Rater B and the Agreement section in full for the INT rows. The Requirements and Design rows I skimmed.

## Commands and originals used

**Checks in the worktree:**
- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the register matches the cards.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- Repository Intelligence `verify`: fresh.
- Repository Gate against base 7bceea9: passed.

**E7, `python3 -I tools/claim_check.py <brief> --source <text>`**

| Source | Quotes | Numbers | Text SHA-256 (prefix) |
| --- | --- | --- | --- |
| P-2024-05 | 21 found, 0 not found | 184 found, 6 not found | `34f59a93…` |
| P-2024-06 | 43 found, 0 not found | 350 found, 49 not found (pdftotext, no layout) | `bae2cdae…` |
| P-2024-07 | 41 found, 0 not found | 317 found, 45 not found (pdftotext, no layout) | `a5b2dd87…` |
| P-2025-17 | 39 found, 0 not found | 51 found, 0 not found | `ce0a4c48…` |
| P-2025-18 | 39 found, 0 not found | 18 found, 0 not found | `0a0b1d5e…` |
| P-2025-20 | 15 found, 0 not found | 92 found, 1 not found | `7007350e…` |
| P-2025-21 | 15 found, 0 not found | 197 found, 4 not found | `a1ba28a5…` |
| P-2026-23 | 21 found, 0 not found | 89 found, 3 not found | `3002a4c3…` |

Most unfound numbers are values the briefs mark as read off figures or as rounded. I did not hand-check each one.

**Originals.** I hand-checked the figures that the INT node text relies on against the texts:
- Cao: 0.205, 3.5% (p=0.050), 5.8%.
- Kim: 95.1% to 97%, 0.497, 0.453, 0.491, 0.264.
- Ye: −0.0021 (t −1.42), 0.4382 (2.21), 0.0796 (1.68).
- Asam and Heller: −4.793, −2.169, −3.084, −0.579.
- Hoffmann et al.: the 0.054 and −0.100 shares, the first stage, the Microsoft Corporation and GitHub Inc. affiliations, the "financial and administrative support from GitHub" acknowledgement and the "proprietary to GitHub" data statement.
- Ulloa: 81%, 56%, the 885 respondents.
- Li: 22 participants.

The PDFs for P-2024-06 and P-2024-07 are `/tmp/rvfvsrc/k48/ssrn-4877505.pdf` (sha256 prefix `ead389dd…`) and `/tmp/rvfvsrc/k62/ssrn-5007084.pdf` (sha256 prefix `d303f013…`). Both match the prefixes in the registry.

## Checks that passed

- **Directions.**
  - Every `Cannot distinguish` row matches its brief's `Cannot distinguish` or `Context` bearing.
  - I judged each `Context` entry. For Li (P-2025-18) and Ulloa (P-2025-17) the sources report stated practice with no outcome or comparison, so the entry is sound.
  - For the quantitative sources, INT-1 and its rival ALT-3 predict the same pattern, so a `Cannot distinguish` row is correct under the comparison method.
  - The Ye (P-2025-21) row is defensible. It finds no admission increase, so the card's falsifier (declining selection quality under increased comparable admissions) is not tested.
- **Independence.** `product-hunt-launches` (P-2025-20 and P-2026-23) is sound. P-2025-18 carries one label in both matrices. No `Supports` row exists, so family counts do not affect the verdict.
- **Strength.** I re-derived all nine rows. Each is `Weak`: every design has several major concerns (4 or 5 in the briefs' checklists) and a neighbour-only fit, so rule 3 applies. Both raters gave `Weak` for all nine rows. The rating record exists, and the matrices carry the agreed values (E6).
- **Assessment lines and verdicts.** The rows give no `Supports` and no material `Weakens`/`Contradicts` row, so E1 derives `Open`. The `Not assessed` line with `derived: yes` is the correct form, and no pre-registration line is needed because the matrix is unassessed. The summary row and the gap-map counts (0/0/7 and 0/0/2) match the matrices.
- **Node text.** I found no E8 violation. The node figures match the briefs and the originals, with the qualifications in findings 3 to 5. The detection metrics and intervention candidates are graded no higher than `Proposed`, which is consistent with the `Open` verdicts.
- **E3 cap sentence for P-2024-07** (`governance/hypothesis-evaluation.md`, added after the Chen–Stratton sentence). It says no more than the brief and the original support.
  - Two of five authors are listed with Microsoft Corporation (Peng) and GitHub Inc. (Xu).
  - The Copilot usage and eligibility data are "proprietary to GitHub".
  - The paper thanks GitHub for "financial and administrative support".
  - The sentence does not assert who ran the analysis, which the brief says is unstated. It rests on the maintainer's decision. I could not open the project thread, so I could not verify the question the quoted reply answered. The relayed message in my task header is consistent with that quote.

## Findings

### 1. MATERIAL: a registered source with a neighbouring outcome is missing from the INT-1 matrix

- **Where:** `research/hypotheses/INT-1/matrix-main.md`. The related text is in `research/hypotheses/nodes/INT.md` ("Six quantitative sources measure neighbours", "its seven rows cannot distinguish"), `register.md` (C2 gap map, `0 / 0 / 7`) and the implementation record (the "Sources considered" bullet).
- **Problem:**
  - P-2026-01 (Demirer, Musolff and Yang) is `Verified`.
  - Its brief reports that new application supply rose across four marketplaces from mid-2025 and that total usage in the first three months did not rise. The brief adds that the supply increase is "concentrated largely among applications with little or no user base".
  - It also reports early cohort usage as flat or declining, with the low-usage share increasing (§7.2 and §8.2 of the brief).
  - This is the registered finding closest to INT-1's admitted-initiative proxy. It is the same kind as the two Product Hunt rows, and the INT card's own text and the report's Intent boundary (`report/01_the_illusion.md` line 162) already refer to marketplace evidence.
  - The implementation record states that only briefs naming INT, REQ or DES were considered. It also states: "Other C1 sources were not searched again for C2 bearings; that is a limit of this change."
  - A relevant, registered, null-or-limiting neighbour is therefore not visible in a matrix and node text that say the neighbours are listed.
  - The brief's own competing readings (demand, discovery and attention, entry selection, lag) support `Cannot distinguish`. As written, the matrix is incomplete.
- **Fix:**
  1. Add the row `| P-2026-01 | Cannot distinguish | Weak | nber-github-cohorts |` to `INT-1/matrix-main.md`, with the same family label as in the C1 matrices. The `Weak` is my derivation; the row must still be rated blind under E6 (step 3).
  2. In `nodes/INT.md`, change "Six quantitative sources" to seven and "its seven rows" to eight. Add one sentence: Demirer et al.'s marketplace series show new applications up with early usage not up, on four platforms (one without a usage series), and are not separable from demand and attention readings.
  3. Have the two blind raters rate the new row under E6 and append the result to the rating record.
  4. Update the C2 gap map row to `0 / 0 / 8` and rebuild the register.
  5. Re-run the validator and the checks above.
  6. Search the other `Verified` C1 sources for INT or REQ or DES bearings, or record the search as not done.

### 2. Non-material: INT-1 test type

- **Where:** `nodes/INT.md` (INT-1 method fields); `register.md` (C2 summary and gap map).
- **Problem:** "Test type: straw in the wind" for INT-1 is claimed from "market and repository proxies … point in both directions". But no row carries `Supports` or `Weakens`, so the registered evidence passes or fails nothing. INT-2 says `None available` on the same logic.
- **Fix:** Either change INT-1 to `None available` in all three places, or keep `Straw in the wind` and add: "direction on proxies is recorded in the text only; all rows are `Cannot distinguish`".

### 3. Non-material: Kim, Kang and Song wording

- **Where:** `nodes/INT.md`, INT-1, "no gain in solo representation at the top".
- **Problem:** Brief Table A7 gives the solo share of the daily Top 10 falling from 0.491 to 0.453 (−0.038, p = 0.002). "No gain" understates a significant fall.
- **Fix:** Replace with "a lower solo share of the daily Top 10 (0.491 to 0.453)".

### 4. Non-material: Cao and Bhatia survival range

- **Where:** `nodes/INT.md`, INT-1, "one-year survival down by 3.5 to 5.8 percentage points".
- **Problem:** With venture controls the estimates are 3.1 (no significance mark) and 5.1. The 2021 pre-period coefficient is of the same sign and about half the size (brief, *Repository interpretation*).
- **Fix:** Append "(3.1, not significant, and 5.1 with venture controls; the pre-period coefficient has the same sign)".

### 5. Non-material: Asam and Heller attribution

- **Where:** `nodes/INT.md`, "about half of the estimate is tied to rounds after March 2023 and to investor attention".
- **Problem:** The estimate falls to about 45% (−2.169) without rounds after March 2023. The attention control leaves about 64% (−3.084). The two reductions are merged into one "half".
- **Fix:** Write "about half of the estimate is tied to rounds after March 2023, and an investor-attention control leaves about two thirds".

### 6. Non-material: stale brief text on the E3 cap

- **Where:** `evidence/primary/2024-hoffmann-generative-ai-nature-of-work.md`, "Facts for the E3 cap (decision for the maintainer)" and "Whether 'a vendor runs' covers this case is not decided here".
- **Problem:** The sentence is now decided (2026-12-16) and added to the rubric, but the brief still presents it as open. This change did not edit the brief's text.
- **Fix:** Add a dated line, at the next verification event or by a record-only correction, saying that the maintainer decided on 2026-12-16 that the cap applies.

### 7. Non-material: INT-1 system-link claim

- **Where:** `nodes/INT.md`, INT-1 "System links: … upstream, market incentives (MKT-1) and outcomes (VAL-1) are owned elsewhere (inferred)".
- **Problem:** The system model diagram and table in `register.md` have no link into Intent. The link to Requirements is the only one, so the upstream claim has no table row.
- **Fix:** Either add `VAL → INT` and `MKT → INT` rows and diagram links, marked `inferred`, or delete the upstream half of the sentence.

## Sampling

All nine INT rows, the INT node text figures, the two summary and gap-map rows and the cap sentence were checked in full. No `Supports` verdict exists, so there is no load-bearing claim at `Provisional support` or above. For other uses I sampled:
- `report/01_the_illusion.md` line 162 (Intent boundary, `Open`, unchanged and consistent).
- The Intent row of the node-overview table in the register.
- The Intent verdicts-by-function table.
- The work record's Intent-related claims (E3 sentence, `current_use` paths).

I found no defect beyond the findings above.
