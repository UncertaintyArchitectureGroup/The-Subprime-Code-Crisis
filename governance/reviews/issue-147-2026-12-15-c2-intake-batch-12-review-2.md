# Issue #147, C2 intake batch 12: independent review 2

- Reviewer model: Claude Opus 5.5 (model ID `claude-opus-5-5`). I worked in a clean session. I did not write this work or the round-1 review. I read the round-1 review and the author's implementation record, as the task allowed.
- Author, per the record: the #147 batch 12 implementer (Claude Fable 5.2).
- Date: 2026-12-15.
- Reviewed commit: `40c68e9`. Base: `54d39ae`. Round-1 head: `ff4a64c`. I worked read-only in the detached worktree `/tmp/rev12/wt2`. `git status` was clean after all the commands ran.
- Flow: Flow A (Add source), two objects: P-2025-20 (K22) and P-2024-05 (K49).
- Review round: 2. This review checks the corrections and what they touched, plus the fresh pass the task asked for.
- Originals I opened:
  - **K22, arXiv 2511.06545v3.** The PDF has 56 pages and sha256 prefix `2c282ea4a4cdc8df`, which matches the record. I used the layout and reading-order texts and the abstract text. I read §1, §§3.3, 4.1–4.4.1 and §5.1 for the touched passages, Tables 3 to 8, Appendix Tables A4, A5 and A6 (part), the scoring prompt in Appendix Table A1 (part), and footnotes 3 and 11. I rendered Figure 1 (p. 32).
  - **K49, arXiv 2409.08379v4.** The PDF has 53 pages and sha256 prefix `266511c03b4007b0`, which matches the record. I used the same three texts. I read §1, §§3.2, 4.1.1, 4.3, 5.1 and 6.3, Tables 6, A1–A6, B1, B2, B8, B9 and C1, and Appendices C and D (part). I rendered Figure 4 (p. 16), Figure 5 (p. 18, also at 300 dpi with each panel cropped), Figures B1–B3 (p. 46) and Figures A1a, A1b and A2a (p. 36).
- Not opened: K22 v1 and v2; K49 v1 to v3 and the copy outside arXiv; the originals of P-2025-03 and P-2026-23. For those two I relied on their repository briefs.

## Outcome

**Corrections required.** Every round-1 finding is resolved, every quotation is verbatim, and every recomputed number matches. One material problem remains, and it came in with the round-1 text that the author adopted. The K22 prior-trend paragraph and the registry row flag the 2021 lead for survival, the adverse result. They present the 2021 lead for financing, the favourable result, as a contrast. But the financing lead is the same relative size, and its yearly estimates rise steadily from 2021 through 2024. Read as a trend, that pattern is the one that could account for a post-period estimate; the survival pattern is not. A reader is therefore left believing the adverse result is the less robust of the two, which the coefficients do not show. Material finding 1 gives the fix. The derived strength (`Weak`) and the hypothesis directions do not change.

This is the second `Corrections required` outcome on this change. Under the round limit in `governance/independent-review.md` (#163, M9), the author does not start a third round alone. The remaining finding, the author's position and this reviewer's position go to the maintainer, who decides whether to correct, accept with a recorded limit, or stop.

## Status of round-1 findings

| Finding | Status | Corrected location | Paper locator and my check |
| --- | --- | --- | --- |
| M1 (K22 survival lead; reference year includes a treated quarter) | Resolved as proposed. The adopted text makes the framing asymmetric (see material finding 1). | Brief lines 222–230; `SOURCES.md` line 94 | Table 5, Model 3: −0.017 (0.014), −0.033 (0.012), −0.034 (0.012). Table 7, Model 3: −0.011 (0.016). Table 3, Model 2: −0.017 (0.063). §3.3.2: treatment "2022Q4"; §4.2.1: "2022 serving as the omitted baseline year". All numbers match. |
| M2 (K22 "confined to" / "null for the rest") | Resolved | Brief lines 135–147; `SOURCES.md` line 94; README line 70 | Table 8: 0.110 (0.037), 0.145 (0.038), −0.006 (0.020), 0.022 (0.019); triple interactions 0.095 (0.040) and 0.098 (0.039). Table A5, column 6: "0.038∗∗ (0.017)". Quotation verbatim (§4.3.2). Interval −0.015 to 0.059 recomputed. |
| M3 (K49 pre-launch drift in Figure 4) | Resolved. The author's departure on Figure 5 is accurate (see below). | Brief lines 58–60 and 321–336; implementation record lines 72–75 | Figure 4 rendered: the pre-launch points are about −3.5, −3.1, −3.9, −2.5, −1.8, −2.1, −0.7 and 0. Every 99% interval includes zero, so the brief's description holds. Figure B1 rendered: the points are about −2.1, −0.4, −2.7, 0, −1.5, −1.6, −1.0 and 0, so "no steady rise" holds. |
| M4 (K49 measurement is a `Major concern`) | Resolved | Brief lines 337–347 and 362–364; implementation record decision 6 | Appendix D.1: "Check if the line contains the substring “def” (including the space)". Table C1: "79.50%", "0.72". 200 Python and 200 R messages (Appendix C). |
| N1 (K22 locator) | Resolved | Brief line 77, "Quote (§1)" | §1, p. 4 (k22.txt line 105) |
| N2 (K22 entry does not grow beyond partial exposure) | Resolved. The author's wording is accurate and does not overshoot. | Brief lines 103–106 | §4.1.1: "close to zero in the bottom" (verbatim). In my render of Figure 1, every bottom-panel post-treatment point lies below zero, at about −0.5 to −2.0, and every 95% band includes zero. "Not shown to grow" is true. It understates slightly; see non-material observation 4. |
| N3 (K22 restriction to survivors) | Resolved | Brief lines 208–211 | Footnote 3 and footnote 11 (p. 20) confirmed. The text has no other discussion of the selection this restriction introduces. |
| N4 (K22 prompt assumes 2024–2025 tools) | Resolved | Brief lines 57–58 and 273–276 | Appendix Table A1, guideline 1: "Assume modern AI tools (2024-2025 capabilities)." (verbatim) |
| N5 (K22 moderation offsets pre-period gaps) | Resolved. The added sentence misstates the comparison (non-material observation 3). | Brief lines 213–220 | Table 6: −0.055 (0.028) and +0.069. Table 8: −0.092, −0.087 and +0.095, +0.098. Numbers match. |
| N6 (K49 proportional shift clear for the function classification only) | Resolved on all six surfaces | Brief lines 261–266, 300–302 and 371–373; README line 71; `REFERENCES.md` line 311; `CHANGELOG.md` line 6 | Tables A5 and A6. Intervals recomputed: [0.334, 0.460] against [0.145, 0.227], which do not overlap; [0.208, 0.310] against [0.148, 0.234], which overlap. |
| N7 (K49 five times / three times) | Resolved | Brief lines 251–254 | Tables A1 and B1: 13.40/2.51 = 5.34; 6.56/2.34 = 2.80 |
| N8 (K49 dependence on P-2025-03) | Resolved | Brief lines 43–50 | The P-2025-03 brief, line 133, confirms "Microsoft-owned". |
| N9 (K49 end of period and ChatGPT) | Resolved | Brief lines 81–84 | §1: "October 2019 to December 2022"; §3.2: "October 2022"; §6.3: "(October 2021 to December 2022)" |
| N10 (K49 registry row) | Resolved | `SOURCES.md` line 95 | The paper prints 39.55%, 31.89%, 28.40%, 27.13%, 25.31% and 20.07% (§5.1). The test scope stated in the row is correct (Tables A2, A3, B15, B17). |
| N11 (K49 balanced-panel low-activity estimates) | Resolved | Brief lines 160–164 | Table 6, columns 2, 4, 6 and 8: 0.093 (0.063), 1.279***, 0.086 (0.072), 0.473** |
| N12 (stale note in the P-2026-23 brief) | Resolved | `2026-kim-generative-ai-solo-entrepreneurship.md` lines 39–40 | Not applicable |

**The author's departure on Figure 5 (M3).** Round 1 proposed "some upward drift". The author wrote instead that the pre-launch estimates "lie below zero and most of their intervals include zero". I rendered the figure at 300 dpi.
- Commits without a new function: the pre-launch points are about −3.0, −1.0, −1.2, −3.0 and −0.5. They are not monotone.
- Maintenance: the points are about −1.9, −0.75, −0.8, −1.35 and −0.85.
- So there is no steady rise. Every pre-launch point is below zero, which suggests the reference quarter is high rather than a trend. The author's wording is more accurate than the reviewer's.
- "Most" is also correct. By pixel measurement, one of the ten intervals (quarter −3, commits without a new function) ends at about −0.2 and excludes zero. The brief does not say so explicitly (non-material observation 1).

**The author's departure on N2.** The author kept to the paper's words and did not render the figure. The sentence is accurate.

## Material findings

**1. P-2025-20: the prior-trend paragraph and the registry row flag the adverse result's lead and present the favourable result's lead as a contrast. Read as a trend, it is the other way round.**

- **Location:** `evidence/primary/2025-cao-ai-coding-digital-entrepreneurship.md` lines 222–230, and the confounding item at lines 267–270. `evidence/SOURCES.md` line 94.
- **What the paper says:**
  - Table 5, Model 3 (p. 37), survival: "Expo. Intensity × (Year=2021) -0.017 (0.014)", against −0.033 (0.012) for 2023 and −0.034 (0.012) for 2024.
  - Table 7, Model 3 (p. 39), financing: "Expo. Intensity × (Year=2021) -0.011 (0.016)", against "0.021∗∗ (0.010)" and "0.024∗∗ (0.010)".
  - Table 4, Model 3, share: 0.044 (0.031), against 0.081 (0.037) and 0.059 (0.035).
  - §4.3.1 says of financing: "Consistent with the parallel trends assumption, the coefficient estimate for 2021 is small and statistically insignificant."
- **The two patterns, recomputed by script:**
  - Financing runs −0.011 → 0 (reference) → 0.021 → 0.024. It rises steadily, and the 2021 lead is 0.52 and 0.46 of the later coefficients. If the 2021-to-2022 change continued, it would give a mean of about +0.017 over 2023–2024, against the 0.022 estimated.
  - Survival runs −0.017 → 0 → −0.033 → −0.034. The movement from 2021 to 2022 is upward, against the effect, so a continuing trend would make the decline larger, not explain it. What the same-sign lead does show is sensitivity to the reference year: measured from 2021, the post-period difference is about −0.017, half the reported size.
  - The share behaves like survival. Measured from 2021 the differences are 0.037 and 0.015.
- **What the repository says:**
  - The brief: "For survival the 2021 coefficient is −0.017 (0.014), the same sign as and about half the size … For neither outcome is the absence of a prior trend established. For financing (−0.011, 0.016) and entry (−0.017, 0.063) the 2021 coefficient has the opposite sign to the later ones."
  - The registry row adds the survival lead only.
- **Why it matters:** Each sentence is true. But the paragraph reads the same-sign lead as the warning sign and offers the opposite-sign lead as reassurance. For financing, the source's favourable result, the opposite-sign lead is exactly the pattern a continuing prior trend would produce. A reader of the brief or the registry will think the adverse survival result is weaker on prior trends than the favourable financing result. The coefficients do not support that ordering, and the repository's rule is that favourable and adverse results are treated alike. No 2021 coefficient is significant, so neither result is shown to be a trend.
- **Replacement for brief lines 222–230:**
  "On prior trends, the authors rely on yearly coefficients for 2021 that are not significant, against 2022 as the reference year, which includes the first treated quarter (2022Q4). Such tests cannot establish the absence of a prior trend, and the 2021 coefficients point to different risks for different outcomes. For survival (−0.017, standard error 0.014, against −0.033 and −0.034 after; Table 5, Model 3) and for the software-experienced share (0.044, 0.031, against 0.081 and 0.059; Table 4, Model 3) the 2021 coefficient has the same sign as the later ones: measured from 2021 instead of 2022 the post-period differences would be about half as large for survival and smaller still for the share, while a continuing trend from 2021 to 2022 would run against these effects. For financing (−0.011, 0.016, against 0.021 and 0.024; Table 7, Model 3) the 2021 coefficient has the opposite sign and about half the size, so the yearly estimates rise steadily from 2021 to 2024; a continuation of the 2021-to-2022 change would be of similar size to the post-period estimates, so a prior trend is not excluded for the financing result either. For entry the 2021 coefficient (−0.017, 0.063) is small against the later ones (0.169 and 0.219; Table 3, Model 2)."
- **Replacement for the last sentence of the confounding item (line 269–270):** "Checks on prior trends rest on non-significant 2021 coefficients that are about half the size of the post-period ones for survival, the software-experienced share and financing."
- **Registry row, `SOURCES.md` line 94.** Make two changes:
  - Replace "(3.1, not significant, and 5.1 with venture controls; the 2021 survival coefficient has the same sign and about half the size, not significant)" with "(3.1, not significant, and 5.1 with venture controls; the 2021 survival coefficient has the same sign and about half the size, not significant, so the decline measured from 2021 would be about half as large)".
  - Replace "and more venture financing among one-year survivors, concentrated" with "and more venture financing among one-year survivors (yearly estimates rising from 2021 to 2024, so a continuing prior trend is not excluded), concentrated".

## Non-material observations

**1. P-2024-05: Figure 5 has one pre-launch interval that excludes zero.**
- **Location:** brief lines 329–333.
- **What the paper shows:** In Figure 5 (p. 17 of the paper, PDF p. 18), "Commits without new function addition", quarter −3 has a point estimate of about −3.0. Its 95% interval ends at about −0.2: the cap is 5 pixels below the zero line at 300 dpi, at about 27 pixels per commit. The paper's text says: "Figure 5 shows that the parallel trends for this specification hold across all contribution types". Its stated criterion (§4.1.1, after Autor) is that all pre-period coefficients are not significant.
- **What the brief says:** "most of their intervals include zero". This is accurate but leaves the reader to infer the exception.
- **Fix:** replace "lie below zero and most of their intervals include zero" with "lie below zero throughout; one interval (quarter −3, commits without a new function, about −3.0) excludes zero, against the paper's statement that parallel trends hold for all contribution types".

**2. P-2024-05: unclear phrase in the registry row.**
- **Location:** `SOURCES.md` line 95, "each within its 99% interval". A point estimate always lies within its own interval.
- **Fix:** replace it with "with every 99% interval including zero".

**3. P-2025-20: the repository reading of the moderation terms misstates what they compare.**
- **Location:** brief lines 216–218.
- **What the paper reports:** With category fixed effects, the "Expo. × Sftw. Expr." terms in Tables 6 and 8 compare the gap between ventures with and without a software-experienced founder across categories. They do not compare the level of software-experienced ventures across categories. For survival under full exposure the term is +0.011 (0.029).
- **What the brief says:** "Before 2022Q4, ventures with a software-experienced founder in exposed categories survived less and raised less than such ventures in minimally exposed categories."
- **Fix:** replace it with "Before 2022Q4, the advantage in survival and financing of ventures with a software-experienced founder over ventures without one was smaller in exposed categories than in minimally exposed ones (for survival under partial exposure only; under full exposure the pre-period term is 0.011, standard error 0.029)."

**4. P-2025-20: Figure 1 could be described from the render.**
- **Location:** brief lines 103–106.
- **What I saw in Figure 1:** in the bottom panel (full against partial exposure), every post-treatment point estimate is below zero, at about −0.5 to −2.0 launches. The 95% bands include zero.
- **Optional addition:** "; in the figure the post-treatment point estimates for full against partial exposure are below zero throughout, with 95% intervals including zero". The current text is correct without it.

**5. P-2024-05: there are synthetic-DiD plots by contribution type for the cross-language design.**
- **Location:** brief line 328–329, "No event study by contribution type is shown for this design". This is true of lead-lag event studies.
- **What the figures show:** Figures A1a–A2b (Appendix A, PDF p. 36) are synthetic-DiD trajectory plots by type, and the brief read them for captions only. In my reading of Figure A1b, the treated line and the synthetic-control line converge over the pre-launch quarters, which matches Figure 4.
- **Optional addition:** "; the synthetic difference-in-differences plots by type (Figures A1 and A2) were read for captions only."

**6. Implementation record: four lines are stale after the corrections.**
- **Location:** `governance/reviews/issue-147-2026-12-15-c2-intake-batch-12-implementation.md`.
  - Lines 62–66 still say the classification prompt was "Not read" and do not list Appendix Table A5.
  - Decision 3 (lines 123–124) says K49 shares "a kind of comparison, not data" with P-2025-03. After N8, overlap is "not checked".
  - Decision 10 (lines 155–156) says "the main text does not discuss it". After N3, the authors justify the restriction in footnotes 3 and 11.
- **Fix:**
  - Lines 62–66: add "Appendix Table A5 and the first guideline of the prompt in Appendix Table A1 were read after independent review 1".
  - Decision 3: "shares the comparison and the 2021 Copilot event with P-2025-03; whether the samples overlap was not checked".
  - Decision 10: "that the financing models condition on an outcome that exposure changes, which the authors justify by the rarity of financing among non-survivors (footnotes 3 and 11) without discussing the selection".

**7. P-2024-05: the precision item says intervals are absent.**
- **Location:** brief lines 348–349, "without intervals". The tables report no intervals, but the event-study figures show them: 99% in Figures 4 and B1, 95% in Figure 5.
- **Fix:** "reported in tables without intervals; the event-study figures show 99% (Figures 4, B1) and 95% (Figure 5) intervals".

**Not counted (as instructed).** Conflict of interest is marked `No concern` for university authors without a conflict statement. Both briefs flag this as an open question for the maintainer. K22 also acknowledges partial funding of its data collection from a data vendor's programme.

## Checks performed

**Quotations.** `/tmp/rev12/scripts2/quotes.py` (NFKC normalisation, curly quotes folded, de-hyphenation, whitespace collapse) extracted every double-quoted string of four or more characters from each brief body and matched it against the layout, flow and abstract texts.
- K22: 23 quotes; 3 not found: "Accept for Flow A", "Corrections required", "Founder Expertise". None of these is a quotation from the paper.
- K49: 36 quotes; 2 not found: "Accept for Flow A", "Corrections required".
- I checked by eye that each new quotation added in the corrections sits at its stated locator:
  - "close to zero in the bottom": k22.txt line 593, §4.1.1.
  - "Assume modern AI tools (2024-2025 capabilities)": line 4517, Table A1.
  - "By contrast, exposure to AI coding …": lines 700–702, §4.3.2.
  - "def": k49.txt line 2426, Appendix D.1.

**Numbers** (`/tmp/rev12/scripts2/nums.py`):

```text
K49 PyR func log 0.186(0.021) (0.145, 0.227) 0.397(0.032) (0.334, 0.46)
K49 PyR msg 0.191(0.022) (0.148, 0.234) 0.259(0.026) (0.208, 0.31)
PyR func diff 0.211 z_indep 5.51
PyR msg diff 0.068 z_indep 2.0
RH func diff 0.005 z_indep 0.16
RH msg diff 0.021 z_indep 0.76
ratios nofunc/func PyR 5.34 RH 2.8
K22 Sftw0 full 0.022(0.019) (-0.015, 0.059) partial -0.006(0.020) (-0.045, 0.033) A5c6 0.038(0.017) (0.005, 0.071)
K22 surv lead ratios 0.52 0.5 z 1.21
K22 fin lead ratios 0.52 0.46 z 0.69
K22 share lead ratios 0.54 0.75 z 1.42
K22 entry lead ratios 0.1 0.08
survival path [-0.017, 0, -0.033, -0.034] post mean vs 2022 -0.034 post mean vs 2021 -0.017 linear 2021->2022 slope extrapolated mean 2023-24 0.026
financing path [-0.011, 0, 0.021, 0.024] post mean vs 2022 0.022 post mean vs 2021 0.034 linear 2021->2022 slope extrapolated mean 2023-24 0.017
share path [0.044, 0, 0.081, 0.059] post mean vs 2022 0.07 post mean vs 2021 0.026 linear 2021->2022 slope extrapolated mean 2023-24 -0.066
entry path [-0.017, 0, 0.169, 0.219] post mean vs 2022 0.194 post mean vs 2021 0.211 linear 2021->2022 slope extrapolated mean 2023-24 0.026
K49 pct 39.547 31.89 28.4 27.13 25.31 20.07
```

The "z_indep" values treat the two estimates as independent. The paper reports no such test.

**Figures.**
- `/tmp/rev12/scripts2/bars.py` located the red zero line and the blue interval bars in the 300-dpi crops of Figure 5.
  - Commits without a new function: zero line at row 232. The quarter −3 bar spans rows 237–388, so its upper end is below zero.
  - Maintenance: zero line at row 259. The pre-launch bar tops are at rows 250, 211, 225, 246 and 235, all above zero.
- Figures 4, B1 and 1 I read by eye from 110-dpi renders. Those values are approximate.

**Fresh pass.**
- Headings against the outcomes they cover: all now hold.
- Directions against the INT-1, ALT-3, ALT-4, ALT-5, DEBT-1 and HUM-1 rows in the briefs: `Cannot distinguish (indirect; weak)` and `Context` remain appropriate. No direction rests on reading nonsignificance as equivalence.
- Strength checklists:
  - K22: four major concerns (selection, confounding, measurement, transparency). Agree. Material finding 1 strengthens the confounding reason without changing the item.
  - K49: four major concerns after M4. Agree.
  - Design is quasi-experimental for both. Precision is `Minor` for both; agree.
- Dependence and version notes: correct.
- Consistency across the two registry rows, two index lines, two bibliography entries, the changelog, the P-2026-23 sentence, the work record and the implementation record: consistent, apart from material finding 1 and non-material observations 2 and 6.

**Repository commands** (in `/tmp/rev12/wt2` at `40c68e9`):

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | "Repository Intelligence context is fresh." |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 54d39ae --head HEAD` | "Repository Gate passed.", exit 0 |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 255 tests, OK |

`git status --short` was empty afterwards.

## What I did not check

- K22 v1 and v2; K49 v1 to v3 and the copy outside arXiv.
- The originals of P-2025-03 and P-2026-23, and whether the K49 sample overlaps that of Xu et al.
- Parts of both papers outside the passages listed in the header. For K22 that includes Tables A2, A3 and A6–A8 beyond what I note above, Appendix B and Figures A1–A2. For K49 that includes Tables 2–5 and 7, A7–A10, B3–B7 and B10–B18, and Figures 6–8, A2b, A3 and B4–B8. These were checked in round 1 and the corrections did not touch them.
- Values read from figures are approximate. I extracted no plot data.
- The RI `build` command (I ran only `verify`).
- Funding and conflicts beyond the papers' own acknowledgements.
- Whether the robustness to a zero-visit survival threshold, claimed in K22 footnote 8, is tabulated anywhere.
