# Issue #177 (HUM-3 matrices): fourth independent review (delta after the re-rating)

- **Reviewer model ID:** claude-sonnet-5-5. The author of the card, matrices and records is claude-fable-5-2, so I am not the author. I am the same model as blind rater A of the third run, in a different session with no memory of it. I did not see the author's notes beyond the files named in the task brief. This report carries no user authority.
- **Date:** 2026-12-17.
- **Reviewed head:** 5fadb6f (branch issue-177-hum3-matrices, base main 51b85a7), worktree `/tmp/rv177d`, read-only.
- **Delta range:** `git diff 1d106bf 5fadb6f` limited to `research/hypotheses/HUM-3`, the rating record, the implementation record, the #177 and HUM-3 lines of `CHANGELOG.md` and `governance/memory.md`, and the work record. The generated register was checked only through `hypothesis_register.py check`.

## Outcome: Confirmed

I found no material discrepancy. I found four non-material points (findings 1 to 4) and one observation on a brief (finding 5). I resolved the one open blind-rating difference at `Weak`, which is the value already in the matrix, so no matrix row, verdict or certainty changes.

## What I read in full

I read these files from disk, first line to last, with no partial reads:

- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `governance/independent-review.md`.
- In `governance/hypothesis-evaluation.md`:
  - Lines 454–705, which hold the whole *Source strength rubric* and *Derived verdicts* sections, including E1–E8.
  - E3 is at line 642 and E6 at line 661. I read E6 in full.
  - I did not read the rest of that file.
- The third-review part C report (126 lines).
- The whole delta named above. I read the card, work record and implementation-record diffs in full, and the CHANGELOG and memory diffs in full.
- The whole files `research/hypotheses/HUM-3/card.md` (363 lines), `matrix-premise.md`, `matrix-mechanism.md`, `matrix-remedy.md`, and `governance/reviews/issue-177-2026-12-17-hum3-strength-rating.md` (281 lines).
- In the implementation record: the sections "Strength (E6) and caps (E3)" (lines 162–184) and "Re-rating after #208" (lines 352–380). I also read the "Third independent review" section (lines 312–351), because the Re-rating section depends on it.
- The work record (40 lines; it parses as TOML).
- The whole briefs of P-2026-12 (`2026-he-enterprise-2x-mandate.md`), P-2026-14 (`2026-balepur-agent-comprehension.md`), P-2026-10 (`2026-gardella-pair-programming-retention.md`) and P-2026-08 (`2026-crupi-manual-vs-automated-review.md`), including their `## Source strength` sections.
- The retrospective pre-registration record (50 lines), to check what counts as a neighbouring outcome.
- Only the findings sections of the third-review parts A and B, to check how the four applied wording points were meant to read.

I did not read `AGENTS.md`, `DOCTRINE.md` or `GLOSSARY.md` in this session. The task brief's mandatory list did not include them.

## Commands run and originals opened

- In the worktree:
  - `python3 -m tools.repository_validator`: "Repository contract passed."
  - `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
  - `python3 tools/hypothesis_register.py check`: "matches research/hypotheses/".
  - `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
  - `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "context is fresh".
  - `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 51b85a7 --head HEAD`: "Repository Gate passed."
- Rating agreement:
  - I extracted rater A's table (rating record lines 29–48) and rater B's table (lines 76–95) with `awk` into `/tmp/rv4out/A.md` and `B.md`, then ran `python3 tools/rating_compare.py /tmp/rv4out/A.md /tmp/rv4out/B.md`.
  - Result: "Rated by both: 18; agreed: 17 (94.4%); Cohen's kappa: 0.000". The one disagreement is "P-2026-14 / HUM-3 mechanism: A Moderate, B Weak (more cautious: Weak)". This matches the record. The tool exits 1 when there is a disagreement.
- Original of P-2026-14:
  - I fetched arXiv:2607.26375v1 (PDF SHA-256 `774a575510539b7ca3b7b3e91927eccb67fae537e86a23ea455841c3f5ae5e30`).
  - I converted it with `pdftotext` to `/tmp/rv4src/raw.txt` (SHA-256 `7e8e0876cef81014a31e1b79bc1be373dcf4225fc4d140f38e2af89ea9b0ed11`).
  - I ran `python3 tools/claim_check.py evidence/primary/2026-balepur-agent-comprehension.md --source /tmp/rv4src/raw.txt`. This is E7.
  - Result: **quotes 30 found, 2 not found, 0 not checked; numbers 139 found, 0 not found.**
  - The two quotes not found are from the Figure 5 and Figure 6 captions (the "Adj. R^2 = 0.05" and "0.40 → 0.42" quotes). Neither is used by the card or the matrix row.
  - In the original I confirmed:
    - Table 7: change questions 0.741 ± 0.054 against 0.750 ± 0.069, Δ −0.009, p = 0.916, d 0.030.
    - Figure 9: total effect 0.038, SE 0.103, 95% CI [−0.163, 0.239], p = .712.
    - Figure 1 caption: "p < 0.002, Cohen's d > 0.80".
    - "We randomly assign users one of two prompt-based AI".
- E7 for P-2026-12, P-2026-10 and P-2026-08: **not checked**. I did not open those originals. The delta changes only wording around figures that I checked against the briefs, and the briefs are unchanged by the delta. Every figure I compared on the card for those three sources matches the brief, and none was checked against an original.

## Status of third-review part C finding 1

**Resolved.** The reviewer's exact replacement sentence is in `research/hypotheses/HUM-3/card.md` lines 299–303, unchanged:

> Crupi et al., Broccia et al., Cihan et al. and Du et al. do not review output known to be produced with AI assistance by a receiver using the tool, which is the remedy's own context; He et al. observe AI-labelled pull requests under automated and human review, without comparing receivers with and without a tool.

I checked this by a whitespace-normalised substring test of the reviewer's text against the card. The sentence "The rows are therefore `Cannot distinguish`." follows it, as before. It agrees with the P-2026-12 brief (Table IV, AI-labelled pull requests) and with the Crupi brief ("ordinary merged PRs").

The part C finding 3 replacement in the implementation record (the P-2026-19 and P-2026-29 entry, lines 101–107) also matches the reviewer's text word for word.

## The four non-material points of the third review: applied accurately

- **Part A, F2.** Card line 179 reads "The difference between He et al. and the other three is small:". This is exactly as proposed.
- **Part B, N1.** Card lines 216–219 read "no detected difference on questions about changing the code (0.741 against 0.750) and no detected total difference in a later extension task (0.038, p = .712; everyone used the chatbot there)".
  - This is exactly as proposed.
  - The figures match the brief and the original (Table 7 and Figure 9).
  - No non-significant result is called "no effect" or "no difference".
- **Part B, N3, first point.** Card line 236 reads "22 novice or intermediate participants". The Gardella brief says 22 completed and that the sample was "novice or intermediate Python".
- **Part B, N3, second point.** Card line 229 reads "no clear difference on a later or post-test measure, or an imprecise one". This is as proposed.
- **Other Gardella figures in the card.** The brief supports p = .054, p_adj = .529 and the same-task retest.
- **Other Balepur and He et al. figures in the card.** I checked the brief's 1.5 times as many lines (124.89 / 83.08 = 1.50), the 0.615 (n = 6) and 0.777 (n = 7) figures, "three of four question types", 3.1 times, 1.5 times, 2.0 times, and 35 to 61 lines.
- **Not applied, as the implementation record says.** The Xu F1 and F3 points, the Faros per-pull-request carry-over, and N2 and the P-2023-03 detail of N3 are not applied. The card text agrees with this.

## Rating record: third run

- **Agreement.** I recomputed 17 of 18, 94.4%, kappa 0.000 (see above). The record's "35 of 36 values are `Weak`" is correct.
- **Disagreement table.** It lists the one pair, rater A `Moderate`, rater B `Weak`. This matches both rater tables.
- **Three-run comparison.**
  - Run 1, 17 of 18: P-2026-12 mechanism differed. This is the author's note of the lost reports, and the record says so.
  - Run 2, 16 of 18: P-2026-12 premise and P-2026-13 remedy differed. This matches the second-run section.
  - Run 3, 17 of 18: P-2026-14 mechanism differed.
  - All three pairs that differed earlier are `Weak` from both raters in run 3.
- **"Concern marks no longer differ".** I compared the major-concern lists in the reasons for P-2026-12 (three parts), P-2025-11, P-2026-16, P-2026-04, P-2025-02, P-2026-05, P-2026-14, P-2026-15, P-2026-13, P-2024-03, P-2026-08, P-2026-17 and P-2026-07. A and B name the same concerns on every pair, so the record's statement is true.
- **Limits are honest.**
  - The record says both raters are Claude-family models.
  - It says the author knew the earlier values and the raters did not.
  - It says no result was named for P-2026-14.
  - It says the P-2026-04 copy still had lower-case strength words for other hypotheses.
  - It says the pre-registration copy had post hoc neighbour lists.
  - It says one run of two raters does not show stability.
- **Results named for the pairs.** The author supplied "which result each row relies on" for four pairs, taken from the card. This is disclosed in the record. It is a partial steer, but the record says so.
- **Matrix values.** All 18 matrix rows are `Weak`. This equals the value both raters gave on 17 pairs. On the differing pair the matrix carries the more cautious value, as E6 requires. The 18 (Source ID, part) pairs equal the matrix rows exactly (4 premise, 8 mechanism, 6 remedy).

## Statements about the rating elsewhere

The card (lines 182–188, 253–261, 311–315), implementation record, CHANGELOG line 3, memory line 29 and work-record comment all say 17 of 18, one difference at P-2026-14 mechanism, `Weak` carried, and no verdict affected. They agree with the rating record. No verdict or certainty is affected:

- The differing row is `Cannot distinguish` and does not enter the derivation.
- The premise is `Provisional support` from one `Supports` row at any strength (E1).
- Mechanism and remedy stay `Open`.

## E6 resolution for P-2026-14, HUM-3 mechanism

**I choose `Weak`.** This is the value already in the matrix, so nothing changes.

**The result the row relies on.** The card relies on the comprehension result: lower comprehension of one's own code with the agent, on three of four question types. The extension result is cited only as "no detected total difference".

**What the brief records for that result:**

- Design: randomised.
- Concern marks: Selection Minor, Confounding Minor, Measurement Minor, Precision Minor, Conflict of interest No concern, Transparency No concern. Its own count is "randomised; no major concerns".
- Precision: the comprehension result is "(Cohen, 2013, p<0.002, Cohen's d>0.80)", a bound, with per-type p and d in Table 7 and no interval or standard error.

**Fit:** indirect. Understanding after AI-assisted work, with no volume exposure and no checking-time measure, is a listed neighbour in the pre-registration. Both raters agree on this.

**Applying the derivation, first match wins:**

- Rule 1, `Strong`, needs "randomised or quasi-experimental comparison, no major concern, reported uncertainty, and direct fit". It fails on reported uncertainty and on fit.
  - The rubric's *Precision* bullet says: "For derivation rule 1, a result with an interval or standard error has reported uncertainty; a result with a test statistic or p-value alone does not, and such a source derives at most `Moderate`."
- Rule 2, `Moderate`, has three clauses.
  - "any comparison or controlled observational design with at most one major concern and direct fit" fails: fit is indirect.
  - "or a design that would be `Strong` but with indirect fit" fails: see my reading below.
  - The grey-literature clause does not apply.
- Rule 3, `Weak`, "everything else, including ... any other source that measures only a neighbouring outcome". It matches.

**How I read "a design that would be `Strong` but with indirect fit".** I read it as a result that meets every condition of rule 1 except fit. Rule 1 lists four conditions: design, no major concern, reported uncertainty, and direct fit. The clause removes one of them, fit. The *Precision* bullet says for rule 1 that p-value alone is not reported uncertainty. A result with p-values and an effect-size bound but no interval or standard error therefore would not be `Strong` even with direct fit. The clause does not match, and rule 3 gives `Weak`.

**Consistency.** This reading is the one both raters applied to P-2026-13, which part C of the second review resolved at `Weak` for the same reason. It is also the reading rater A applied to P-2026-13 and P-2026-05 in the third run. Rater A's `Moderate` for P-2026-14 reads "design that would be `Strong`" as the design class (randomised, no major concern) alone, and its own reason concedes that "a strict reader" gives `Weak`.

**Is the rubric text ambiguous? Yes, slightly.**

- "A design that would be `Strong`" does not say which conditions of rule 1 it holds fixed. "Design" is also the name of study item 1.
- "Derives at most `Moderate`" in the *Precision* bullet can be read as a ceiling that applies only when fit is direct. It does not say what happens when fit is also indirect.
- The strict reading leaves a p-value-only result with indirect fit at `Weak`, while an interval-reporting result with indirect fit gets `Moderate`. That follows from the rubric, but it is not stated.

**Proposal for the maintainer; a rule change is not mine or the author's to make.** Add one sentence at the end of the *Precision* bullet, after "...derives at most `Moderate`.": 

> "In derivation rule 2, 'a design that would be `Strong` but with indirect fit' means a result that meets every condition of rule 1 except fit, including reported uncertainty; a result with a test statistic or p-value alone and indirect fit does not match that clause and derives `Weak` unless another clause of rule 2 applies."

If the maintainer prefers the other reading, the sentence should instead say that the clause refers to the design class (study item 1) alone.

**Robustness.** My choice depends on the brief's mark, because the rubric says "a rater does not fill a gap from memory of the paper". See finding 5: Table 7 of the original prints "mean ± x" beside each per-type mean, and the paper does not say what the ± is.

**Follow-up to record the resolution (not a finding).** The caller should record the resolution in these places:

- The card paragraph at lines 253–261.
- The disagreement table in the rating record (lines 134–140).
- The implementation record, "Strength (E6) and caps (E3)" and "Re-rating after #208".
- The CHANGELOG line, memory line 29 and the work-record comment.

Suggested card text for lines 258–261, replacing "The more cautious value, `Weak`, applies until the independent review or the maintainer resolves the difference (E6). The row is `Cannot distinguish`, so the verdict is the same with either value.":

> "The independent review of 2026-12-17 (fourth review) resolved the difference at `Weak` (E6): the comprehension result is reported with p-values and an effect-size bound, without an interval or standard error, so it does not meet the reported-uncertainty condition of the first derivation rule, and the second clause of the second rule does not apply; with indirect fit the third rule gives `Weak`. The row is `Cannot distinguish`, so the verdict is the same with either value."

## Findings

All findings are non-material. None changes a row, strength, verdict or certainty.

**1. Non-material. The implementation record lists three findings as "not applied" that a later section applies.**
- File and lines: `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md`, lines 333–349 (section "Third independent review (delta)"). The bullet "Non-material findings of parts A and B, not applied" lists Part A F2, Part B N1 and Part B N3. The section "Re-rating after #208" (line 369) says these were applied.
- Problem: a reader of the file sees both statements, and the first is now false for those three.
- Exact fix: replace "- **Non-material findings of parts A and B, not applied**, so that no further unreviewed text is added; they are for the next change to the card:" with "- **Non-material findings of parts A and B, not applied at the time of this review**, so that no further unreviewed text was added (Part A F2, Part B N1 and Part B N3 were applied later; see *Re-rating after #208*):".

**2. Non-material. "Four non-material findings" lists three items.**
- File and lines: the same file, line 369, "Four non-material findings of the third review are applied with the reviewers' texts:", followed by part A F2, part B N1 and part B N3.
- Problem: the count of four holds only if N3's two applied points are counted separately, which the text does not say.
- Exact fix: replace the lead-in with "Four non-material points of the third review are applied with the reviewers' texts (part A, F2; part B, N1; part B, N3, which has two applied points):".

**3. Non-material. "Rated blind three times" overstates what is on file.**
- File and lines: `research/hypotheses/HUM-3/card.md`, lines 182–183, and the built register text.
- Problem: the rating record says the reports of the first run were lost and the first run's values are the author's recollection, "not evidence of a rating". Only two runs are filed.
- Exact fix: replace "Strength was rated blind three times on 2026-12-17 (E6). In the rating of record, made after" with "Strength was rated blind in three runs on 2026-12-17 (E6); the reports of the first were lost, so two runs are filed. In the rating of record, made after". Then rebuild with `python3 tools/hypothesis_register.py build`, then RI `build` and `verify`.

**4. Non-material. The CHANGELOG lacks a blank line before the next heading.**
- File and line: `CHANGELOG.md`, the fourth bullet under "2026-12-17 — #177", which begins "The gap map routes all three parts...", is followed directly by "## 2026-12-17 — #208: three company product pages registered as sources". This came from the merge. The diff against 51b85a7 shows the heading follows the bullet with no blank line.
- Exact fix: insert one blank line between the end of that bullet and the "## 2026-12-17 — #208: three company product pages registered as sources" line.

**5. Non-material, observation on a brief (outside the delta; for the brief's next change).**
- File: `evidence/primary/2026-balepur-agent-comprehension.md`, "Directly observed findings", the Table 7 bullet, and the *Source strength* precision item ("per-type p and d in Table 7").
- Problem: Table 7 of the original prints a dispersion value beside each mean, for example 0.741 ± 0.054 and 0.750 ± 0.069. The brief does not record it. Neither the caption nor the text I searched says whether the ± is a standard error, a standard deviation or something else. The card's claim "without an interval or standard error" therefore holds only as "none stated". I also did not see Figure 4's error-bar definition.
- Why it is not material: the rubric takes marks from what the brief records, the paper does not name the ± as a standard error, and the row is `Cannot distinguish`. If a later reading shows that the ± are standard errors, the per-type results would have reported uncertainty, and the row would derive `Moderate` under the same reading of the clause. It would still not change any verdict.
- Exact fix: at the brief's next change, add to the Table 7 bullet "each mean is printed with a '±' value whose meaning the paper does not state (read in the original on 2026-12-17)", and in the precision item add "Table 7 prints a dispersion beside each mean; the paper does not say whether it is a standard error".

## Other checks

- **Work record.** It parses as TOML. The comment lines match the records: round 3 (head 1d106bf; A and B `Confirmed`, C `Corrections required`, one material finding), and the three-run narrative with 17 of 18 and P-2026-14 carrying `Weak`. Its `independent_review` is set after this review and is not a finding.
- **Register.** `hypothesis_register.py check` passes. The card changes agree with the built appendix.
- **Verdicts and certainty.** The premise is unchanged (`Provisional support`, `Very low`, start `Moderate`, downgrades indirectness and risk of bias). The mechanism and the remedy are `Open`. E8 wording still holds, because the validator passes.
- **Sample.** Beyond the changed sentences, I also checked the Crupi 10% / 23% / 43% of 269 figures and "authors treat the tool as an addition", the He et al. 3.1 / 1.5 / 2.0 / 35 to 61 figures, and the 1.5 times lines figure for P-2026-14.
- **Not opened.** The originals of P-2026-12, P-2026-10 and P-2026-08. They are checked against the briefs only.

**Outcome: Confirmed**
