# Issue #147, C2 intake batch 12 — independent review 3

- **Date:** 2026-12-15
- **Reviewer model:** Claude Opus 5.5 (model ID `claude-opus-5-5`). I ran in a clean session as a subagent and worked read-only. I did not write this change, review 1 or review 2. As the task allowed, I read review 2 and the implementation record. Both are author or reviewer notes; I checked every claim I rely on against the originals.
- **Author, per the record:** the #147 batch 12 implementer (Claude Fable 5.2).
- **Reviewed head:** `b25cb86`. **Base:** `daedfb6`. Worktree: `/tmp/rev12/wt3`, detached.
  - Content commits: `ff4a64c`, `40c68e9` and `c145d24`. The last round is `git diff 40c68e9 c145d24`.
  - `git diff c145d24 b25cb86` changes none of the batch 12 files. That merge brings in batch 11 and #146/#181 records only.
  - `git status --short` was empty at the end.
- **Flow:** Flow A, for P-2025-20 (K22) and P-2024-05 (K49).
- **Review round:** 3. This is the review of the corrected text that the maintainer decided on under the round limit.
- **Originals opened:**
  - **K22 (arXiv 2511.06545v3):** 56 pages, sha256 prefix `2c282ea4a4cdc8df`. I used `k22.txt` and `k22.flow.txt`, and `k22.abs.txt` for quotation matching.
    - Read: §§4.1.1–4.4.1 (pp. 18–22); Tables 3, 4, 5, 6, 7 and 8 (pp. 35–40); Appendix Tables A4 and A5, and the top of A6; footnotes 3, 8 and 11.
    - Rendered Figure 1 (PDF p. 32, 200 dpi).
  - **K49 (arXiv 2409.08379v4):** 53 pages, sha256 prefix `266511c03b4007b0`. I used `k49.txt`, `k49.flow.txt` and `k49.abs.txt`.
    - Read: §4.1.1, the §4.3 passage on Figure 5, and the captions of Figures A1a–A2b.
    - Rendered Figure 4 (PDF p. 16), Figure 5 (PDF p. 18, at 200 and 400 dpi) and Figures B1–B3 (PDF p. 46).
- **Not opened:**
  - Earlier versions: K22 v1 and v2; K49 v1 to v3, and the K49 copy outside arXiv.
  - The originals of P-2025-03 and P-2026-23.
  - The K49 tables, which this round did not touch: Tables 2–7, A1–A10 and B1–B18.
  - The K22 sections and tables that this round did not touch, beyond those listed above.
  - I ran no validators, tests, RI or gate, as instructed. I used no network.

## Outcome

**Confirmed.**

- Review 2's material finding is resolved. I checked the replacement text against Tables 3, 4, 5 and 7 and against Figure 1. The prior-trend paragraph now treats the favourable result (financing) and the adverse result (survival) by the same standard, and every coefficient, standard error and comparison in it is correct.
- Review 2's observations 1, 2, 3, 5, 6 and 7 are resolved accurately against the originals. Observation 4 was optional and was not applied; the sentence it concerns is correct as it stands.
- Every quotation in both briefs is verbatim.
- I found no new material discrepancy. The six non-material observations below are wording and completeness improvements, and **the outcome does not depend on them**.
- This outcome covers the corrections, what they touched and the fresh scan described below. It is not a `Verified` transition. Integration audit stays `In progress`.

## Status of review 2's findings and observations

| Item | Status | What I checked against the original |
| --- | --- | --- |
| **Material 1** (K22 prior trends treated unevenly; brief paragraph, confounding item, `SOURCES.md` row) | **Resolved** | See "Check of material finding 1" below. The brief text is the same as review 2's replacement, and I checked that replacement myself; I did not take it on review 2's word. |
| **Obs. 1** (K49 Figure 5, one pre-launch interval excludes zero) | **Resolved**; wording could be clearer (my observation 3) | I rendered PDF p. 18 at 400 dpi and located the bars by pixel colour (`scripts3/bars.py`). Panel "Commits without new function addition": the zero line is at rows 1937–1938. The quarter −3 bar spans rows 1943–2146. About 35.6 px is one commit, so the upper end is about −0.15. It excludes zero narrowly. Every other pre-launch bar in that panel and in the Maintenance panel reaches above zero. Every pre-launch point in both panels is below zero. The paper's sentence "Figure 5 shows that the parallel trends for this specification hold across all contribution types." is verbatim at k49.txt line 891. |
| **Obs. 2** (K49 registry phrase) | **Resolved** | Figure 4 (99% bars): the pre-launch points are about −3.5, −3.1, −3.9, −2.5, −1.8, −2.1 and −0.7, then 0 at reference quarter −1. Every 99% bar crosses zero. "with every 99% interval including zero" is correct. |
| **Obs. 3** (K22: what the moderation terms compare) | **Resolved**; slight wording point (my observation 4) | Table 6: Expo. Partial × Sftw. Expr. −0.055∗∗ (0.028); Expo. Full × Sftw. Expr. 0.011 (0.029). Table 8: −0.092∗∗ (0.038) and −0.087∗∗ (0.037). With category FE, Post × Sftw and the triple terms in the model, these are pre-period differences in the software-experience gap between exposed and minimally exposed categories. The new sentence describes them correctly, including "for survival under partial exposure only" and "0.011, standard error 0.029". |
| **Obs. 4** (K22 Figure 1 from a render; optional) | **Not applied, deliberately**; acceptable | Rendered p. 32. Bottom panel: the post-treatment points are about −0.7 to −1.9, and every 95% band includes zero. "close to zero in the bottom" is verbatim (k22.txt line 593). "not shown to grow beyond partial exposure" is accurate. |
| **Obs. 5** (K49 synthetic-DiD plots by type) | **Resolved** | The captions of Figures A1a, A1b, A2a and A2b exist (k49.txt lines 1764–1780). The brief now says these figures were read for captions only, which agrees with its own access paragraph (lines 58–60). |
| **Obs. 6** (stale lines in the implementation record) | **Resolved** | The three passages are updated. Footnotes 3 (k22.txt lines 420–422) and 11 (lines 665–669) justify the restriction as the record now says. |
| **Obs. 7** (K49 precision item) | **Resolved** | Captions: Figure 4 "99% confidence interval bars"; Figure B1 "99% confidence interval bars"; Figure 5 legend "95% CI". |

### Check of material finding 1

**The coefficients.** I read Table 3, Model 2; Table 4, Model 3; Table 5, Model 3; and Table 7, Model 3 at k22.txt lines 1240–1395.

| Outcome | 2021 (SE) | 2023 | 2024 |
| --- | --- | --- | --- |
| Entry | −0.017 (0.063) | 0.169∗∗∗ | 0.219∗∗∗ |
| Share | 0.044 (0.031) | 0.081∗∗ | 0.059∗ |
| Survival | −0.017 (0.014) | −0.033∗∗∗ | −0.034∗∗∗ |
| Financing | −0.011 (0.016) | 0.021∗∗ | 0.024∗∗ |

Every value in the new paragraph matches.

**Each claim in the paragraph, recomputed by `scripts3/nums.py`:**

- Survival, measured from 2021: −0.016 and −0.017, which is 0.49 of the reported size. The text's "about half as large" is correct.
- Share, measured from 2021: 0.037 and 0.015, which is 0.37 of the reported size. The text's "smaller still" is correct.
- A linear continuation of the 2021-to-2022 change would give +0.026 for survival and −0.066 for the share. Both are opposite to the effects, so "would run against these effects" is correct.
- Financing:
  - The 2021 coefficient is 0.52 and 0.46 of the post-period coefficients, so "about half the size" holds.
  - The series −0.011 → 0 → 0.021 → 0.024 is monotone.
  - The extrapolated mean, +0.0165 against an estimated mean of 0.0225, is "of similar size".
- Entry: the 2021 coefficient is 0.10 and 0.08 of the post-period coefficients, so "small" is correct.
- As a further check on symmetry, I computed the 2021 coefficient that a purely linear prior trend would need to produce each post-period mean:
  - Survival: the needed coefficient is +0.022; z = −2.8 against the observed one.
  - Share: −0.047; z = +2.9.
  - Financing: −0.015; z = 0.25.
  - Entry: −0.129; z = 1.8.
  - The paragraph's ordering of risks matches this: a trend fits the financing pattern and does not fit survival or the share.

**The registry row** (`SOURCES.md` line 94).

- "so the decline measured from 2021 would be about half as large" is correct.
- "yearly estimates rising from 2021 to 2024, so a continuing prior trend is not excluded" is correct.

**The confounding item.** Correct for survival and financing. "About half" is loose for the share; see observation 1.

## New material findings

None.

## Non-material observations

The outcome does not depend on any of these.

**1. P-2025-20: the confounding item says "about half" for the share, and the registry row says "of similar size".**

- **Location:** brief lines 281–283; `SOURCES.md` line 94.
- **What the original shows:** the share's 2021 coefficient is 0.044.
  - Against 0.081 and 0.059 (Table 4, Model 3), that is 0.54 and 0.75.
  - Against the pooled 0.051 (Table 4, Model 1), it is 0.86.
- **Why it matters:** both statements are defensible against different comparators. But they describe the same coefficient differently, and "about half" understates it for 2024.
- **Replacement for the last sentence of the confounding item:** "Checks on prior trends rest on non-significant 2021 coefficients that are about half the size of the post-period ones for survival and financing and between a half and three quarters for the software-experienced share."

**2. P-2025-20: the entry outcome gets a point-estimate statement only. It is also the only outcome in the registry row with no prior-trend note.**

- **Location:** brief lines 239–241; `SOURCES.md` line 94.
- **What the original shows:**
  - Table 3, Model 2: 2021 is −0.017 (0.063). Its 95% interval runs from −0.14 to 0.11. That interval does not exclude a linear trend large enough to produce the post-period estimates; such a trend would need a 2021 coefficient of about −0.13.
  - Figure 1, top panel (partial against minimal exposure; reference quarter 2022Q3), pre-period points by my render: about 0.9, 1.4, 0, 0, 0.8 and −0.15. They do not rise towards the reference quarter.
- **Why it matters:** this would complete the symmetric treatment for the paper's headline result. The brief's opening sentence already says such tests cannot establish the absence of a trend, so the current text is not misleading.
- **Optional replacement for brief lines 239–241:** "For entry the 2021 coefficient (−0.017, 0.063) is small against the later ones (0.169 and 0.219; Table 3, Model 2) but imprecise; in the quarterly event study (Figure 1, top panel, reference 2022Q3) the pre-treatment estimates do not rise towards the reference quarter."
- **Further optional step:** add "(2021 coefficient −0.017, not significant)" after "which the paper gives as 21%" in the registry row.

**3. P-2024-05: the Figure 5 sentence attributes a measurement to an unnamed reviewer, and it describes two of the four panels.**

- **Location:** brief lines 330–335.
- **What the original shows:**
  - My 400-dpi measurement puts the upper end of the quarter −3 bar ("Commits without new function addition") at about −0.15.
  - The two panels the brief leaves out:
    - "Commits with new function addition": pre-launch points about −0.75, 0.05, −0.25, −0.4 and −0.5.
    - "Commits with Code Development": about −0.95, 0, 0.1, −0.5 and −0.1.
    - Every 95% bar in these two panels includes zero.
- **Why it matters:**
  - "by the reviewer's measurement" does not say which reviewer.
  - The composition claim compares the two types. A reader is better served by knowing that the pre-launch estimates sit below zero for the routine types only.
- **Replacement** for "lie below zero throughout; one interval (three quarters before the launch, commits without a new function) reaches zero at most and by the reviewer's measurement excludes it, while the paper states that parallel trends hold for all contribution types;":
  "lie below zero throughout, while those for commits adding a function and for code development lie close to zero; one interval (three quarters before the launch, commits without a new function) ends just below zero (about −0.15, measured from the rendered figure in independent reviews 2 and 3), while the paper states that parallel trends hold for all contribution types;"

**4. P-2025-20: "advantage" in the moderation sentence.**

- **Location:** brief lines 216–218.
- **What the original shows:**
  - In minimally exposed categories the pre-period survival gap is Sftw. Expr. 0.007 (0.024) (Table 6). That is not a significant advantage.
  - Under partial exposure the gap is 0.007 − 0.055 = −0.048.
- **Fix:** replace "the advantage in survival and financing of ventures with a software-experienced founder over ventures without one was smaller" with "the difference in survival and financing between ventures with a software-experienced founder and ventures without one was lower".

**5. P-2025-20: a derived count is off by one.**

- **Location:** brief line 166, "14,042 / 33,155 = 42.4%".
- **What the original shows:** the survivor sample in Tables 7 and 8 and Table A6 has N = 14,041. The value 14,042 does not occur in the text.
- **Arithmetic:** 14,041 / 33,155 = 0.42350, which rounds to 42.3% or 42.4%.
- **Fix:** "14,041 / 33,155 = 42.3%".

**6. P-2025-20: a non-significant result is stated as "no differential change".**

- **Location:** brief lines 148–151. The heading reads "Founder characteristics of entrants do not move towards weaker credentials…" and the text says "No differential change in the share of solo or serial founders".
- **What the original shows:**
  - Appendix Table A4: solo −0.005 (0.017); serial 0.002 (0.023).
  - "no differential change" is the authors' wording (§4.4.1, k22.txt lines 715–718).
- **Fix:** "No significant differential change in the share of solo (−0.005, 0.017) or serial founders (0.002, 0.023); the authors call it 'no differential change'". The heading can stay.

## What I checked and found correct

**Quotations.**
- Script: `/tmp/rev12/scripts3/quotes.py`. It normalises with NFKC, folds quotation marks and dashes, collapses whitespace, and tries both with and without hyphens.
- Every double-quoted string of four or more characters in each brief body was matched against the layout, flow and abstract texts.
- **K22:** 23 quotations, all found except "Accept for Flow A", "Corrections required" and "Founder Expertise". None of these three is from the paper; they are register, state and search terms.
- **K49:** 36 quotations, all found except "Accept for Flow A" and "Corrections required".
- A first run misaligned the quotation pairs at `marked "+"`. I fixed the extraction and reran; the counts above are from the second run.

**Numbers** (output of `/tmp/rev12/scripts3/nums.py`):
- Lead ratios: survival 0.52 and 0.50; financing 0.52 and 0.46; share 0.54 and 0.75; entry 0.10 and 0.08.
- Measured from 2021: survival −0.016 and −0.017; financing 0.032 and 0.035; share 0.037 and 0.015.
- exp(0.205) − 1 = 0.2275.
- 95% interval for financing under full exposure without a software-experienced founder: −0.015 to 0.059.
- Split-sample sums in the brief are correct: 33,146 and 14,014.

**Tables and figures against the text.**
- K22 Tables 3–8: every value quoted in the corrected passages and in the findings bullets matches.
- K22 Appendix Table A5, column 6: 0.038∗∗ (0.017).
- K22 Figure 1: matches the brief and the authors' description.
- K49 Figures 4, 5 and B1: match the brief after the corrections, apart from observation 3.
  - Figure B1 pre-launch points: about −2.1, −0.5, −2.7, −0.1, −1.5, −1.6 and −1.1, then 0. "No steady rise" holds.

**Other surfaces.**
- The two registry rows, two index lines, two bibliography entries, the changelog entry, the P-2026-23 sentence and the work record agree with the briefs.
- The registry rows carry the main caveats: no observed use, confounding by other tools, the survival definition, the survivor-only financing sample, platform dependence, the proportional-shift scope and the K49 measurement concern.
- The shorter index, bibliography and changelog entries leave out the prior-trend notes. That is acceptable for their length.
- The implementation record's round-2 table matches what was changed.

**Headings and absence statements.**
- K22: "not significant for the rest" and "not significant, which does not show the absence of an effect" are properly hedged.
- K49: "not established for Rust against Haskell" is supported, since the text reports no test of the logarithmic difference.
- No heading overstates its table, apart from observation 6.

**Strength checklists.**
- Both briefs: quasi-experimental design, four major concerns, precision `Minor`.
- These follow from the stated reasons. The round-2 corrections strengthen the confounding reason for K22 without changing the item.
- As in earlier rounds, conflict of interest `No concern` with no conflict statement is left to the maintainer, as both briefs say.

**Directions per card.**
- K22: INT-1 and ALT-3 `Cannot distinguish (indirect; weak)`; ALT-4, ALT-5 and HUM-1 `Context`.
- K49: INT-1 and ALT-3 `Cannot distinguish (indirect; weak)`; ALT-5, DEBT-1 and HUM-1 `Context`.
- These are unchanged in this round. They use the allowed direction vocabulary, and none rests on reading a non-significant result as equivalence.

## Limits

- Values read from figures are approximate, from renders. I measured pixels only for Figure 5.
- I did not re-derive the card directions against the full hypothesis cards. I confirmed the vocabulary and that the reasons did not change in this round.
- I did not re-check K49 tables or K22 passages outside those listed in the header. The corrections did not touch them; reviews 1 and 2 cover them.
- I checked no earlier versions of either paper, and nothing outside arXiv.
- Whether the K49 and P-2025-03 samples overlap remains unchecked, as the brief says.
- Funding and conflicts were not checked beyond the papers' own acknowledgements.
- Validators, tests, RI and the gate were not run, as instructed.
- Scripts and renders are in `/tmp/rev12/scripts3/` (`find.py`, `quotes.py`, `nums.py`, `bars.py`) and `/tmp/rev12/fig3/` (`k22p-32.png`, `k49p-16.png`, `k49p-18.png`, `k49p-46.png`, `h-18.png` at 400 dpi).
