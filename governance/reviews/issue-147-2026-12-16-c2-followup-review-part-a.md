# Issue #147 (C2 follow-up): independent review, part A

- **Reviewer model ID:** `claude-sonnet-5-5` (Sonnet 5.5). The author is `claude-fable-5-2`, so I am not the author.
- **Date:** 2026-12-16
- **Reviewed head:** 98a9fc2 (branch `issue-147-c2-review-followups`, base main 22f3148), read-only worktree `/tmp/rvfu`.
- **Part:** A (Intent). I reviewed `research/hypotheses/nodes/INT.md`, Source IDs P-2025-20, P-2026-01, P-2025-17, P-2026-23 and P-2024-07, the dated notes in the P-2026-23 and P-2024-07 briefs, the E3 caps paragraph, and the CHANGELOG entry.
- **Disclosure:** I am the same model as the reviewer of the earlier part-A report, which this change answers. I wrote none of the work. I am not the model-diversity check.

## Outcome: Confirmed

I found no material finding. All six non-material findings (N1 to N6) of the earlier part-A review that fall in my scope are applied as that review proposed or are recorded. Five small non-material observations follow. One original (P-2026-01) could not be opened, so two qualifiers in the Demirer, Musolff and Yang sentence rest on the brief only. That does not change the outcome, because the sentence follows the brief exactly and the brief is the reviewed object.

## What I read

**In full, first line to last:**
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`.
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `evidence/SOURCES.md` (165 lines, both pages).
- `governance/independent-review.md`, `governance/status-model.md`.
- `research/hypotheses/nodes/INT.md` (139 lines).
- The five briefs under `evidence/primary/`:
  - Cao and Bhatia (391 lines).
  - Demirer, Musolff and Yang (549 lines, including the preserved May and July history).
  - Ulloa et al. (327 lines).
  - Kim, Kang and Song (354 lines).
  - Hoffmann et al. (678 lines).
- The author's record `governance/reviews/issue-147-2026-12-16-c2-followup-implementation.md`, the follow-up work record, the CHANGELOG head, and the earlier part-A review (174 lines).
- The implementation record `issue-147-2026-12-16-c2-matrices-implementation.md`, lines 160 to 275.
- `research/hypotheses/register.md`, the system-model block (lines 815 to 860).

**In `governance/hypothesis-evaluation.md`:**
- Read lines 255 to 746: verdict vocabulary, direction and certainty, the evidence matrix section, the source strength rubric with its caps (E3), derived verdicts E1 to E8 including calibrated wording (E8), the mechanism section, and node output.
- Not read: lines 1 to 254 (thesis, comparison method, inventory, symmetric testing, fit and independence). These are not among the sections you named.

**Only in part:**
- The diff outside my part (`DES.md`, `REQ.md`, `report/01_the_illusion.md`, the Onagh and Tufano brief notes) I saw only in the diff stat and in the author's record.
- I skimmed the Requirements and Design sentences only to confirm that nothing touches Intent.
- `CONTRIBUTING.md` was not read, because I opened no PR.

## Commands and originals

| Check | Result |
| --- | --- |
| `git diff 22f3148 98a9fc2 -- research/hypotheses/*/matrix-main.md` | empty (0 lines): no row, strength, assessment line or verdict changed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| RI `verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `python3 tools/repository_gate.py ... --base 22f3148 --head HEAD` | passed |

**E7 (`python3 tools/claim_check.py <brief> --source <text>`).** The unfound numbers are in unchanged brief text, not in anything this change adds. I did not check them further.

| Source | Quotes | Numbers | Text SHA-256 |
| --- | --- | --- | --- |
| P-2025-20, `/tmp/rev12/k22/k22.flow.txt` | 15 found, 0 not found | 92 found, 1 not found (−0.015, a derived interval end) | `7007350e2078…` |
| P-2026-23, `/tmp/src/2605.10291/flow.txt` | 21 found, 0 not found | 89 found, 3 not found (1,664.53; 3,339.94; 55%: Table A1 means and a derived share) | `3002a4c34337…` |
| P-2025-17, `/tmp/src/2510.02504/flow.txt` | 39 found, 0 not found | 51 found, 0 not found | `ce0a4c48087c…` |
| P-2024-07, text from `/tmp/rvfvsrc/k62/ssrn-5007084.pdf` (PDF SHA-256 prefix `d303f0132f13bb24`, matches the registry) | 41 found, 0 not found | 317 found, 45 not found (figure reads and repository ratios, flagged in the brief) | raw `a5b2dd87…`, layout `6eab4fd8…` |
| P-2026-01 | not checked: no text copy, and the NBER host returns 403 at the proxy | | |

**Hand checks against the originals (Python on the extracted text):**
- Cao and Bhatia, Table 5:
  - Columns 1 and 2: −0.035\* and −0.058\*\*\*; with venture controls −0.031 (no star) and −0.051\*\*.
  - Column 3: 2021 is −0.017 (0.014), 2023 is −0.033\*\*\*, 2024 is −0.034\*\*\*.
- Kim et al., Table A7: solo share 0.491 to 0.453, change −0.038, 95% interval [−0.061, −0.014], p = 0.002.
- Ulloa et al., §4.2.1: "Even when using GenAI, PMs still felt accountable for outcomes." P547 ("posted under my name"). P640 ("accountability must not be delegated to non-human actors"). Accountability is about outcomes of delegated work, not admission decisions.
- Hoffmann et al.: title page lists Microsoft Corporation and GitHub Inc.; acknowledgement "financial and administrative support from GitHub"; usage and eligibility "proprietary to GitHub".

## Checks of the changed text (INT.md)

1. **Cao and Bhatia.** The new parenthetical is exact: "3.5 and 5.8 percentage points for partial and full exposure (3.1, not significant, and 5.1 with venture controls; the 2021 yearly coefficient has the same sign, −1.7 points against −3.3 and −3.4 for 2023 and 2024)".
   - The coefficients are on a 0/1 outcome, so 0.017 is 1.7 points.
   - The wording equals the earlier reviewer's proposed fix.
   - It lowers no claim and raises none. It replaces an imprecise "about half the size" with the figures.
2. **Demirer, Musolff and Yang.** "slightly on SourceForge" and "new non-incumbent cohorts" match the brief (*Marketplace analysis*, lines 256 to 258) word for word.
   - The brief's preserved May history says SourceForge shows no acceleration. The September text says a slight entry increase. The sentence follows the current September text, which is the correct choice.
   - The original is unopened (see the outcome note above).
3. **INT-2 system link.** "Requirements and, through it, Design" matches the system model, which has Intent → Requirements and Requirements → Design and no Intent → Design link (`register.md` lines 826 to 842).
4. **Ulloa et al.** "accountability for AI-assisted work stays with them" is supported by §4.2.1 and is no stronger than the brief. It still carries "respondents say", so it stays stated practice.
5. **Counts.** "Seven quantitative sources" is still right (Cao, Kim, Demirer, Ye, Asam and Heller, Yeverechyahu, Hoffmann). "eight rows" and "two rows" are unchanged and match the matrices.
6. **Wording and matrices.**
   - E8: no new "shows/establishes/confirms" verb. The validator passes.
   - The built register matches the node file. The INT hunks in `mechanism-hypotheses.md` are exactly the four INT.md hunks.
   - INT-1 and INT-2 remain `Open`, and every row remains `Cannot distinguish` / `Weak` (P-2024-07 is `Weak` under both the rubric and the E3 cap).

## Dated brief notes and Flow D

- **P-2026-23 (Kim) note**, line 321, under *Repository locations using the source*.
  - Accurate. The register's Intent text does state a fall of the solo share of the daily Top 10 (0.491 to 0.453, Table A7).
  - The brief's INT-1 row (line 235) does say "no gain in solo representation at the top", verbatim.
  - The note records a difference and asserts nothing beyond the brief or the original.
- **P-2024-07 (Hoffmann) note**, line 643, under the same heading.
  - Accurate. The caps paragraph of `governance/hypothesis-evaluation.md` (lines 514 to 522) names Hoffmann et al., with "(maintainer decision of 2026-12-16, #147)". It is unchanged in this diff, so the note cites a paragraph already merged on main.
  - The brief's *Facts for the E3 cap (decision for the maintainer)* and "Whether 'a vendor runs' covers this case is not decided here" are the sentences that predate the decision.
  - The three facts the caps paragraph rests on are in the original (title page, acknowledgement, proprietary data).
- **Front matter and states.** Each brief diff is one added line (`+1`) at the end of the locations section. Front matter, state, date, `verification_id` and `current_use` are unchanged.
- **Flow D.** Under `governance/status-model.md` none of the INT edits is a material change, so Flow D is not required.
  - The register is a non-resetting `Current use` path (status model, "Hypothesis register uses").
  - The node edits add qualifiers and figures that the briefs already carry. They change no argument, verdict or source scope.
  - The brief edits are body notes that change no state, date or integration surface. `evidence_state_check` and the Gate pass.
  - Verification still needs `independent_review = "Confirmed"` for this change. The work record says `Review unavailable` until then, which is right for the head under review.

## Findings (all non-material)

**N1. Cao and Bhatia: non-significance of the 2021 coefficient is not stated.**
- *File and text:* `research/hypotheses/nodes/INT.md`, INT-1 paragraph: "the 2021 yearly coefficient has the same sign, −1.7 points against −3.3 and −3.4 for 2023 and 2024".
- *Problem:* The 2021 coefficient (−0.017, standard error 0.014) is not significant. A reader may take the sentence as a significant pre-period effect. The brief says "not significant".
- *Optional fix:* "the 2021 yearly coefficient has the same sign and is not significant, −1.7 points against …". The register is not wrong as written.

**N2. P-2025-17 (Ulloa) brief still carries the old gloss.**
- *File and text:* `evidence/primary/2025-ulloa-product-manager-genai-delegation.md`, line 220, INT-2 row: "product managers say decision accountability stays with them".
- *Problem:* The register now says "accountability for AI-assisted work". The earlier N6 noted that the brief uses the old gloss. The author's change adds notes to the Kim and Hoffmann briefs but none to this one, so brief and register diverge.
- *Optional fix:* Add a dated note under *Repository locations using the source*: "Note of 2026-12-16 (#147 follow-up): the register's Intent text says accountability for AI-assisted work stays with the respondents (§4.2.1: 'still felt accountable for outcomes'), where the INT-2 row of this brief says 'decision accountability'." It would be a body note only, as the other two.

**N3. P-2024-07 note cites no decision record.**
- *File and text:* `evidence/primary/2024-hoffmann-generative-ai-nature-of-work.md`, line 643.
- *Problem:* The note rests on the caps paragraph and the earlier work record's quotation of the project thread. I cannot verify the thread, as the earlier reviewer also could not.
- *Optional fix:* None needed beyond what exists. The citation of the caps paragraph is correct.

**N4. Formatting of the two notes.** Each is one unwrapped line, where the rest of the brief wraps near 80 columns. Cosmetic.

**N5. Author's record and CHANGELOG.**
- *File and text:* `governance/reviews/issue-147-2026-12-16-c2-followup-implementation.md`, last section: "Checks. Recorded in the pull request and the work record."
- *Problem:* The work record carries no check results, and no PR exists yet.
- *Fix:* Name the commands run and their results in the record, or say that they are recorded in the PR.
- *CHANGELOG:* "four sentences are reworded" cannot be tied to a count in my part. In Intent the changes are two rewordings (system link, Ulloa) and two qualifier additions (Demirer; Cao). I did not count the Requirements and Design edits. The Intent items in the CHANGELOG, the author's record and the diff otherwise agree. The "four briefs gain a dated note" count matches the diff (P-2024-07, P-2026-18, P-2026-19, P-2026-23).

## Sample and full-check list

- **Full check:** every changed INT.md sentence (4 hunks), the two notes, the E3 caps paragraph, the CHANGELOG entry, the author's record.
- **Sampled other uses, chosen by me:**
  - INT-1 and INT-2 rows of `Cannot distinguish` / `Weak` (all ten rows, directions and strengths read, not re-derived).
  - The system-model Intent → Requirements row.
  - `current_use` and registry rows of the five sources.
  - The Ulloa quotes at §4.2.1.
  - Kim Table A7.
- No defect found beyond N1 to N5.

**Outcome: Confirmed**
