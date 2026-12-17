# Issue #177 (HUM-3 matrices): fifth independent review (repeat of the delta review with the full mandatory reading)

- **Reviewer model ID:** claude-sonnet-5-5. The author of the card, matrices and records is claude-fable-5-2, so I am not the author. I am the same model as blind rater A (third run), the third-review part C reviewer and the fourth reviewer, in a different session with no memory of any of them. I did not see the author's notes beyond the files named in the task. This report carries no user authority. A review by the same model family does not satisfy the cluster's model-diversity check.
- **Date:** 2026-12-17.
- **Reviewed head:** 7f68703 (branch `issue-177-hum3-matrices`, base main 51b85a7), worktree `/tmp/rv177e`, read-only. I changed nothing in it.
- **Delta range:** `git diff 1d106bf 7f68703` limited to `research/hypotheses/HUM-3`, the rating record, the implementation record, the #177 and HUM-3 lines of `CHANGELOG.md` and `governance/memory.md`, and the work record. The generated register was checked only through `hypothesis_register.py check`.
- **Start-of-work declaration (role-scoped reading):** role independent-reviewer; owning issue #177 (AC-3, AC-5 matrices); flow: hypothesis assessment under `governance/hypothesis-evaluation.md` with independent review; source IDs P-2026-12, P-2026-14, P-2026-10, P-2026-08 (briefs read) and the other nine rated sources through the rating record. No source state or `Current use` changes in the delta, so I did not read the files that cite those sources beyond the card and matrices. I had no PR to open, so `CONTRIBUTING.md` was not read. I did not read the rest of step 4 (`README.md`, `report/`, `protocols/`, `REFERENCES.md`) because the delta touches none of it.

## Outcome: Confirmed

I found no material discrepancy. I found five non-material findings (1 to 5). I made the E6 resolution for P-2026-14 (HUM-3 mechanism) at `Weak`, which is the value already in the matrix, so no row, strength, verdict or certainty changes. I wrote my findings and my resolution before reading the fourth-review report, and I compare them in the last section.

## What I read in full, from disk, first line to last

- `AGENTS.md` (511 lines, first), `DOCTRINE.md` (210), `GLOSSARY.md` (379), `evidence/README.md` (150).
- `evidence/SOURCES.md` (167 lines, all rows; the 13 row sources and the rest).
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md` (as supplied in the task), `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md` lines 454–703: the whole *Source strength rubric* (to the next `##` heading) and *Derived verdicts* (E1–E8, including E3 at line 642 and E6 at line 661). A grep showed E3 and E6 are stated only there. I did not read the rest of that file.
- The third-review part C report (126 lines).
- The whole delta: card, rating record, implementation record, CHANGELOG and memory lines, work record. I read the third-review parts A and B from their findings sections to the end only.
- Whole files: `research/hypotheses/HUM-3/card.md` (363 lines), `matrix-premise.md`, `matrix-mechanism.md`, `matrix-remedy.md`, `governance/reviews/issue-177-2026-12-17-hum3-strength-rating.md` (281 lines).
- Implementation record: *Strength (E6) and caps (E3)* (lines 162–184), *Re-rating after #208* (lines 352–380), and the *Third independent review* section (lines 312–351).
- Work record (40 lines).
- Whole briefs: P-2026-12 (`2026-he-enterprise-2x-mandate.md`, 415 lines), P-2026-14 (`2026-balepur-agent-comprehension.md`, 348), P-2026-10 (`2026-gardella-pair-programming-retention.md`, 273) and P-2026-08 (`2026-crupi-manual-vs-automated-review.md`, 271), each with its `## Source strength` section.
- Read only after my findings were written: the fourth-review report (198 lines), in full.

No mandatory item was read in part.

## Commands run

In `/tmp/rv177e`:

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/hypothesis_register.py check`: the appendix matches `research/hypotheses/`.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "context is fresh".
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 51b85a7 --head HEAD`: "Repository Gate passed."
- `python3 -I -c` TOML parse of the work record: parses.
- Rating agreement: I cut rater A's table (rating record lines 29–48) and rater B's (76–95) into `/tmp/rv5x/A.md` and `/tmp/rv5x/B.md` and ran `python3 -I tools/rating_compare.py /tmp/rv5x/A.md /tmp/rv5x/B.md`.
  - Result: "Rated by both: 18; agreed: 17 (94.4%); Cohen's kappa: 0.000; disagree: P-2026-14 / HUM-3 mechanism: A Moderate, B Weak (more cautious: Weak)". Exit 1, as the tool does when any row differs.
  - A script check of the three matrix files against both tables: the 18 (Source ID, part) pairs equal the 18 matrix rows exactly (4 premise, 8 mechanism, 6 remedy). All 18 matrix values are `Weak`. That equals the value both raters gave on 17 pairs, and on the differing pair it is the more cautious value.
  - Why kappa is 0: A gave 17 `Weak` and 1 `Moderate`, B gave 18 `Weak`, so expected agreement is 17/18 and observed is 17/18. "35 of 36 values are `Weak`" is correct.
- Whitespace-normalised substring test: the reviewer's replacement sentence against the card, the part C report and the built register.
- E7, `python3 tools/claim_check.py <brief> --source <text>`, on texts I fetched from arXiv and converted with `pdftotext` (untrusted data; only `claim_check.py` and `grep` were run on them). The hand checks follow the table.

| Brief | Text (SHA-256) | Quotes | Numbers |
| --- | --- | --- | --- |
| P-2026-14 | `b14p.txt`, v1 PDF (7e8e0876cef81014a31e1b79bc1be373dcf4225fc4d140f38e2af89ea9b0ed11) | 30 found, 2 not found | 139 found, 0 not found |
| P-2026-10 | `g10.txt`, v1 PDF (7a293fe521bd45b7964186d1e53a79bc9830024acb201641d568e18a7dae32c4) | 6 found, 1 not found | 61 found, 1 not found |
| P-2026-12 | `h12.txt`, v3 PDF (a4b5951d1a9159c6ae43417298fe2503d22ede1400dc66f06c12722dda8be6d3) | 25 found, 7 not found | 129 found, 0 not found |
| P-2026-08 | `c08.txt`, v1 PDF (cbf7209b74fbbec388975c17eed8adedd69feb53e0b0d0151b6aed7cdb35b16b) | 9 found, 0 not found | 61 found, 3 not found |

- Hand checks of the misses:
  - P-2026-14: both missed quotes are the superscript "R2" captions, present in the original at lines 659 and 694–695.
  - P-2026-10: the §7 quote is present ("be reconsidered for its power as an educational tool", line 1139); the 0.99 is not used by the card.
  - P-2026-12: the seven misses are markdown emphasis, math and "~" typography. I confirmed in the original 3.1×, 1.5× reviewer pool, "roughly doubled (2.0×)", 89% to 68%, ∼19% to ∼84%, ∼39% to ∼21%, and 35 to 61 lines.
  - P-2026-08: 269, 86 and 42.8% are derived counts; the original has "115 (43%)" and 68 not meaningful.
- I also opened the P-2026-14 original as images (PDF pages 5 and 6, Figures 4 to 7) and its HTML (Table 7).
- Brief counts: `grep -L '^## Source strength'` over `evidence/{primary,documentary,secondary,methodology}/*.md` (excluding READMEs) gives 44 of 89 briefs without a checklist; all 13 rated briefs have one.

## Third-review part C finding 1: resolved

The reviewer's exact replacement sentence is in `research/hypotheses/HUM-3/card.md` lines 299–303 and in the built register, unchanged:

> Crupi et al., Broccia et al., Cihan et al. and Du et al. do not review output known to be produced with AI assistance by a receiver using the tool, which is the remedy's own context; He et al. observe AI-labelled pull requests under automated and human review, without comparing receivers with and without a tool.

The normalised substring test returned true against the card, the register and the part C report. "The rows are therefore `Cannot distinguish`." follows it. The part C finding 3 replacement in the implementation record (P-2026-19 and P-2026-29, lines 101–107) matches the reviewer's text word for word.

**The four non-material points of the third review are applied accurately.**

- Part A, F2 (card line 179): "The difference between He et al. and the other three is small:" is exactly as proposed.
- Part B, N1 (card lines 216–219): "no detected difference on questions about changing the code (0.741 against 0.750) and no detected total difference in a later extension task (0.038, p = .712; everyone used the chatbot there)".
  - The brief and the original give change questions 0.741 ± 0.054 against 0.750 ± 0.069, Δ −0.009, p = 0.916, and the Figure 9 total effect 0.038, SE 0.103, p = .712.
  - The extension stage gave everyone the chatbot.
  - No non-significant result is called "no effect" or "no difference".
- Part B, N3, first point (card line 236): "22 novice or intermediate participants". The Gardella brief and original say 22 completed ("The remaining 22 participants completed the full study") and "novice or intermediate Python".
- Part B, N3, second point (card line 229): "no clear difference on a later or post-test measure, or an imprecise one".
- Other figures in the card sentences that the delta touched:
  - Gardella p = .054, adjusted p = .529, the same tasks retested and the human-pair comparator match the brief.
  - Balepur "three of four question types", 0.615 (n = 6) and 0.777 (n = 7), and "about 1.5 times as many lines" (124.89 / 83.08 = 1.50) match the brief.
  - He et al. 3.1 times, 1.5 times, 2.0 times, 35 to 61 lines match the brief and the original.
  - Crupi 10% and 23% of 447, and 43% of 269, match.

## Rating record, third run

- Agreement: recomputed 17 of 18, 94.4%, kappa 0.000. The disagreement table lists the one pair with `Moderate` and `Weak`, matching both rater tables.
- Three-run comparison:
  - First run, 17 of 18, P-2026-12 mechanism differed. This is the author's note of lost reports, and the record says so.
  - Second run, 16 of 18, P-2026-12 premise and P-2026-13 remedy differed. This matches the second-run tables (premise A `Moderate`, B `Weak`; remedy A `Weak`, B `Moderate`).
  - Third run, 17 of 18, P-2026-14 mechanism differed.
  - All three pairs that differed earlier are `Weak` from both raters in the third run.
- "Concern marks no longer differ": I compared the named major concerns for every pair. A and B name the same concerns on all 18 (for example P-2026-12: confounding and precision; P-2025-02: selection and precision; P-2026-15: transparency and conflict of interest; P-2026-07: selection, precision and conflict of interest; P-2026-14: none). The statement is true.
- The record says "Rater B gave `Weak` to P-2026-13 for the remedy on the same reading, and rater A reached `Weak` there too, with the same reason." Both tables confirm it. Rater A applied the "a p-value alone is not reported uncertainty" reading to P-2026-13 but not to P-2026-14.
- Limits are stated honestly:
  - both raters are Claude-family models;
  - the author knew the earlier values and the raters did not;
  - each rater worked in a clean detached checkout of `51b85a7`. It has the HUM-3 card but no matrix, and I confirmed this with `git ls-tree`. The 13 rated briefs and the rubric are unchanged between `51b85a7` and the head;
  - four pairs had "the result named" by the author, taken from the card;
  - no result was named for P-2026-14;
  - the P-2026-04 copy still contained lower-case strength words for other hypotheses;
  - the pre-registration copy had post hoc neighbour lists;
  - one run of two raters is not a stability test.
- Every statement about the rating in the card (lines 182–188, 253–261, 311–315), the implementation record, CHANGELOG line 7, memory line 29 and the work-record comment agrees with the record on 17 of 18, the differing row (P-2026-14 mechanism), and the carried value (`Weak`). The exception is the over-general wording in findings 1 to 3 below. No verdict or certainty is affected: the differing row is `Cannot distinguish` and does not enter the derivation, the premise is `Provisional support` from one `Supports` row at any strength (E1), and mechanism and remedy stay `Open`.

## E6 resolution for P-2026-14, HUM-3 mechanism

**I choose `Weak`.** This is the value already in the matrix, so nothing changes. This is a resolution, not a finding.

**The result the row relies on.** The card relies on the comprehension result: lower comprehension of one's own code with the editing agent, on three of four question types (Table 7; Figure 1 caption "(Cohen, 2013, p<0.002, Cohen's d>0.80)"). The extension result is cited only as "no detected total difference".

**What the brief records (`## Source strength`, lines 237–277).**

- Design: randomised.
- Marks: Selection Minor, Confounding Minor, Measurement Minor, Precision Minor, Conflict of interest No concern, Transparency No concern.
- Its own count is "randomised; no major concerns".
- Precision for the comprehension result: "(Cohen, 2013, p<0.002, Cohen's d>0.80)", "a bound, with per-type p and d in Table 7". There is no interval or standard error. The extension result has SE 0.103.
- Fit is indirect. It is a listed neighbour (understanding after AI-assisted work, no volume exposure, no checking-time measure, no detection). Both raters agree.

**Derivation, first match wins.**

- Rule 1, `Strong`: "randomised or quasi-experimental comparison, no major concern, reported uncertainty, and direct fit". It fails on reported uncertainty and on fit. The *Precision* bullet says: "For derivation rule 1, a result with an interval or standard error has reported uncertainty; a result with a test statistic or p-value alone does not, and such a source derives at most `Moderate`."
- Rule 2, `Moderate`:
  - "any comparison or controlled observational design with at most one major concern and direct fit" fails on fit.
  - "or a design that would be `Strong` but with indirect fit" does not match, on the reading below.
  - The grey-literature clause does not apply.
- Rule 3, `Weak`: "everything else, including ... any other source that measures only a neighbouring outcome". It matches.

**How I read "a design that would be `Strong` but with indirect fit".**

- I read it as a result that meets every condition of rule 1 except direct fit, including reported uncertainty. The words "would be `Strong` but with indirect fit" name one difference from rule 1.
- A result with p-values and an effect-size bound, without an interval or standard error, would not be `Strong` even with direct fit. With direct fit it would be `Moderate` under the first clause of rule 2. With indirect fit it falls to rule 3.
- Reason against the other reading: if "design" meant only the design class (study item 1), a p-value-only randomised study would be `Moderate` with direct fit and also `Moderate` with indirect fit. Fit would then do nothing for that class.
- Consistency: both raters applied this reading to P-2026-13 (`Weak`, third run), and rater A's own reason for P-2026-14 concedes that "a strict reader" gives `Weak`.

**Is the rubric text ambiguous? Yes.**

- "Design" is also the name of study item 1, and the clause does not say which conditions of rule 1 it holds fixed.
- "Derives at most `Moderate`" is a ceiling, and the *Precision* bullet does not say what happens when fit is also indirect.
- Proposal for the maintainer (a rule change is not mine or the author's to make). Add one sentence at the end of the *Precision* bullet, after "...derives at most `Moderate`.":
  > "In derivation rule 2, 'a design that would be `Strong` but with indirect fit' means a result that meets every condition of rule 1 except direct fit, including reported uncertainty; a result with a test statistic or p-value alone and indirect fit does not match that clause and derives `Weak` unless another clause of rule 2 applies."

  If the maintainer prefers the other reading, the sentence should say instead that the clause refers to the design class (study item 1) alone.

**Robustness.** My choice rests on what the brief records, as the rubric requires ("A rater does not fill a gap from memory of the paper"). In the original I found the following (see finding 5). If a later Flow C records any of it, E6 requires a new rating of this row.

- Table 7 prints "mean ± x" beside every per-type mean (0.741 ± 0.054 and 0.750 ± 0.069 for change questions). The paper does not say what the ± is.
- Figure 4 is a box-plot figure with means marked and p and d printed in the panels. It has no confidence interval, so the brief's "Figure 4 group means and intervals" is a misnomer.
- Figures 5 to 7 print 95% confidence intervals for regression coefficients on comprehension.
- If the ± values were standard errors, or if the adjusted comprehension coefficient with its interval were the result relied on, the row would derive `Moderate` under either reading of the clause.
- Any change could only raise the row from `Weak` to `Moderate`. The row is `Cannot distinguish`, so no verdict changes. I do not treat this as an unresolved disagreement.

## Findings

All findings are non-material. None changes a row, strength, verdict or certainty. Findings 1 to 3 edit the card, the CHANGELOG or `memory.md`, which are not record-only paths. After this `Confirmed`, applying them needs the author and maintainer to choose between a delta check and accepting the wording as recorded.

**1. Non-material. "Every brief had a source strength checklist" is false as written; it is true only of the 13 briefs rated.**

- Locations:
  - `research/hypotheses/HUM-3/card.md` line 183 (and the built register line 3324);
  - `CHANGELOG.md` line 7;
  - `governance/memory.md` line 29;
  - `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md` lines 166–167.
- Problem:
  - 44 of 89 briefs in the repository have no `## Source strength` checklist, by my count.
  - `memory.md` line 31 says "40 `Verified` briefs (44 briefs in all) still lack one".
  - The rating record is exact ("every one of the 13 now has"), so the four summaries over-generalise it.
  - A reader could take the phrase to mean that checklists exist repository-wide.
- Exact fix (replace this text; then `python3 tools/hypothesis_register.py build`, RI `build` and `verify`):
  - Card, "record, made after every brief had a source strength checklist (#208), both" becomes "record, made after each of the 13 briefs rated had a source strength checklist (#208), both".
  - CHANGELOG, "(17 of 18 agree in the rating made after every brief had a strength checklist;" becomes "(17 of 18 agree in the rating made after each of the 13 briefs rated had a strength checklist;".
  - `memory.md`, "Strength was rated blind again after every brief had a source strength checklist (#208)" becomes "Strength was rated blind again after each of the 13 briefs rated had a source strength checklist (#208)".
  - Implementation record, "after #208 gave every brief a source strength checklist and the rubric its rules for unstated items" becomes "after #208 gave each of the 13 briefs rated a source strength checklist and the rubric its rules for unstated items".

**2. Non-material. The implementation record lists three findings as "not applied" that a later section applies, and counts "four" findings where it lists three. The work-record comment repeats the count.**

- Locations:
  - the implementation record, section *Third independent review (delta)*, bullet "**Non-material findings of parts A and B, not applied**, so that no further unreviewed text is added; they are for the next change to the card:", which lists Part A F2, Part B N1 and Part B N3;
  - the same file, section *Re-rating after #208*, "Four non-material findings of the third review are applied with the reviewers' texts:", followed by three items;
  - the work-record comment "four non-material findings of round three applied".
- Problem: the earlier bullet is now false for F2, N1 and N3. "Four" holds only if the two applied points of N3 are counted separately, and the text does not say so.
- Exact fix:
  - Replace the first bullet's lead-in with "**Non-material findings of parts A and B, not applied at the time of this review**, so that no further unreviewed text was added (Part A F2, Part B N1 and Part B N3 were applied later; see *Re-rating after #208*):".
  - Replace the second lead-in with "Four non-material points of the third review are applied with the reviewers' texts (part A, F2; part B, N1; part B, N3, which has two applied points):".
  - In the work-record comment, "four non-material findings of round three applied" becomes "four non-material points of round three applied".

**3. Non-material. "Strength was rated blind three times" overstates what is on file.**

- Location: `research/hypotheses/HUM-3/card.md` lines 182–183 and the built register.
- Problem:
  - Only two runs are filed. The first run's reports were lost, and its values are the author's recollection, which the record says is "not evidence of a rating".
  - The card then says "An earlier run" in the singular for the He et al. and Kaufman et al. rows. The first run's He et al. premise values (`Moderate` from both raters, per the author's note) are not mentioned.
  - The verdict is the same with any of these values.
- Exact fix, replacing the first sentence (this combines with finding 1): "Strength was rated blind in three runs on 2026-12-17 (E6); the reports of the first were lost, so two runs are filed. In the rating of record, made after each of the 13 briefs rated had a source strength checklist (#208), both".

**4. Non-material. `CHANGELOG.md` lacks a blank line before the next heading.**

- Location: `CHANGELOG.md`, the bullet "The gap map routes all three parts to primary data or a new study ..." under "## 2026-12-17 — #177: HUM-3 evidence matrices" is followed directly by "## 2026-12-17 — #208: three company product pages registered as sources".
- Problem: the head has no blank line there; at 51b85a7 the section began after one. It is a Markdown formatting defect that came with the merge.
- Exact fix: insert one empty line between that bullet and the "## 2026-12-17 — #208: three company product pages registered as sources" line.

**5. Non-material, an observation on a brief outside the delta, for its next Flow C.**

- File: `evidence/primary/2026-balepur-agent-comprehension.md`, the Table 7 bullet under *Directly observed findings*, the *Source strength* precision item, and the "Figure 4 group means and intervals ... were not read" statements.
- Problem, checked in the original (v1 HTML and PDF):
  - Table 7 prints a "±" value beside each mean that the brief does not record, and the paper does not define it.
  - Figure 4 is a box-plot figure with markers for the means and with p and d printed in each panel; for example, Code Reasoning shows p = 0.08, d = 0.5 and Code Recall shows p = 0.00, d = 1.3. It has no interval to read.
  - Figures 5 to 7 print 95% confidence intervals for regression coefficients on comprehension and extension accuracy.
  - The brief records none of this.
- Why not material: the rubric takes marks from what the brief records, and the row is `Cannot distinguish`. See *Robustness* above.
- Exact fix at the next change of the brief:
  - In the Table 7 bullet add "each mean is printed with a '±' value whose meaning the paper does not state (read in the original on 2026-12-17)".
  - Replace "the Figure 4 group means and intervals were not read, so their width is not known" with "Figure 4 shows box plots with the group means marked and p and d printed in each panel (Code Recall p = 0.00, d = 1.3; Code Reasoning p = 0.08, d = 0.5), and no interval; Figures 5 to 7 print 95% confidence intervals for regression coefficients (read in the original on 2026-12-17)".
  - Then re-rate P-2026-14 under E6.

## Work record (check 5)

- The TOML parses.
- The comment lines are accurate:
  - Round 3 (head 1d106bf; A and B `Confirmed`, C `Corrections required`, one material finding; the replacement applied and not reviewed) matches the third-review reports.
  - The "after round 3" paragraph matches the rating record (17 of 18, one open difference, `Weak` carried).
  - The round-4 comment describes the fourth review correctly: delta `1d106bf..5fadb6f`; `Confirmed`; the open difference resolved at `Weak`; the surfaces that still say "open"; four non-material findings and one observation not applied; the same-model limit; originals of P-2026-12, P-2026-10 and P-2026-08 not opened; one proposed rubric sentence for the maintainer.
- Only the "four non-material findings" count of finding 2 is imprecise.
- `independent_review` is reset after this review and is not a finding.
- After this review the card, rating record, implementation record, CHANGELOG and memory still say that the P-2026-14 difference is unresolved, although two independent reviews have chosen `Weak`. The work record discloses this, and no value changes. Recording the resolution in those places is for the author or maintainer, and the card text cannot change without a further review.

## Fourth-review report, read after my findings

I agree with its outcome (`Confirmed`), with the status of part C finding 1, with the four applied points, and with the rating-record checks. I recomputed its E7 result for P-2026-14 and got the same counts and the same text SHA-256 (30 and 2; 139 and 0; 7e8e0876…). I also confirmed its figures 0.741 ± 0.054, 0.750 ± 0.069, and Figure 9's total effect 0.038, SE 0.103, 95% CI [−0.163, 0.239], p = .712.

**E6 resolution:** I agree with `Weak`. Its reading of "a design that would be `Strong` but with indirect fit", its ambiguity assessment and its proposed rubric sentence are substantively the same as mine, with slightly different wording.

Where I differ or add to it:

- **Its findings 1, 2 and 3:** I agree. My findings 2 and 3 repeat them, and I give full replacement text.
- **Its finding 4 (CHANGELOG blank line):** I agree; it is my finding 4.
- **Its finding 5:** I agree and add to it. It says it did not see Figure 4's error-bar definition. Figure 4 has no error bars: it is a box-plot figure with p and d printed in each panel. Figures 5 to 7 print confidence intervals, which it does not mention. See my finding 5.
- **My finding 1 is not in it:** the "every brief" wording.
- **Two inaccuracies in the fourth-review report, non-material.** The filed record cannot be edited, so I note them here:
  1. Line 134 says the reading "is also the reading rater A applied to P-2026-13 and P-2026-05 in the third run". That holds for P-2026-13 only. Rater A's reason for P-2026-05 rests on one major concern (conflict of interest), not on the p-value reading. Rater B used the p-value reading on both.
  2. Its "Statements about the rating elsewhere" cites "CHANGELOG line 3"; line 3 is the section heading. The bullet is line 7.
- **Its line 30:** it states that it did not read `AGENTS.md`, `DOCTRINE.md` or `GLOSSARY.md`. That is why this review is a repeat; I read them in full.

## Sample of other uses I checked (chosen by me)

- Premise paragraph on He et al.: 3.1 times, 1.5 times, 2.0 times, 35 to 61 lines, against the brief and the original.
- Remedy bullet: Crupi 10%, 23% and 43% of 269, and "authors treat the tool as an addition".
- The method-field text for the premise.
- CHANGELOG line 5 (18 rows from 13 sources). I counted 4, 4 and 5 distinct sources, which gives 13.
- The `models.yaml` entry for `strength-rater` (sonnet default, fable alternate, opus in its place).

## Not opened or not checked

- The originals of the other nine rated sources (P-2025-11, P-2026-04, P-2026-16, P-2025-02, P-2026-05, P-2026-15, P-2026-13, P-2024-03, P-2026-17, P-2026-07): not opened; their rows rest on the rating record and briefs only. P-2026-13's, P-2024-03's, P-2026-17's and P-2026-07's briefs were not read in this review.
- The third-review parts A and B before their findings sections, and the older review rounds.

**Outcome: Confirmed**
