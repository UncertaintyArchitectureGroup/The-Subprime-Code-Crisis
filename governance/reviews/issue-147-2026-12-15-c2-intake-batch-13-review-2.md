# Issue #147, C2 intake batch 13 — independent review 2

- **Date:** 2026-12-15
- **Reviewer model:** Claude Opus 5.5 (`claude-opus-5-5`), in a clean subagent session with no session ID of its own; the calling session can record it. I did not write the change or review 1. The author model is Claude Fable 5.2, as the brief states. Review 1 was also run on Claude Opus 5.5, in a different session.
- **Author notes:** none seen. I read only the committed files.
- **Reviewed head:** `7052242`. **Base:** `b25cb86`. Corrections delta: `52b2079..7052242`. Flow A, P-2025-21 (K61). I did not review the generated files under `governance/repository-intelligence/`.
- **Original opened:** `/tmp/rev13/k61/paper.pdf`. Its sha256 is `bf8b55b4221818675eaac77c743be4a0e6c35058b639f337f924f223900c3555`, which matches the prefix `bf8b55b422181867`. I also used `k61.txt` and `k61.flow.txt`.
- **Tables read against the brief:** Tables 2 to 9 and Internet Appendix Tables IA1, IA3, IA4 and IA7.
- **Text read against the brief:** §4.2, §5.2 to §5.4, and footnotes 22 to 26.
- **Figures rendered:**
  - Figure 4 (PDF p. 42) at 200 dpi.
  - Figure IA1 (PDF p. 67) at 200 dpi and at 400 dpi, with the bottom panels cropped.
- **Not opened or not checked:**
  - §1, §2, §3, Appendix A and Internet Appendix B were not re-read; derivations were not checked.
  - I did not open the companion paper (Emery, Lim and Ye, 2024), the "Latest Version" link or issue #147. I had no network.
  - I did not read `AGENTS.md` in full. I did not run the validators, tests, RI or the gate (not required).
- **Rules read:** `governance/independent-review.md`, `governance/evidence-review.md`, `.claude/agents/independent-reviewer.md` and `.claude/skills/independent-review/SKILL.md`. In `governance/hypothesis-evaluation.md`: the matrix Direction values and the source strength rubric (concerns and derivation).
- **Scripts:** both are in `/tmp/rev13/scripts2/` and were run with `python3 -I`.
  - `quotes.py` normalises the text with NFKC, joins line breaks and hyphens, and matches every quotation in the brief against both extracted texts.
  - `nums.py` recomputes the derived values, the implied standard errors and intervals, the Table 3 and Table 6 totals, and the implied Table 9 sum.

## Outcome

**Confirmed**

I found no material discrepancy at head `7052242`. All of review 1's findings are resolved. The two departures from review 1's wording are both supported by the original. The non-material observations below are wording improvements, and **the outcome does not depend on them**.

## Review 1's findings

| Finding | Status | What I checked |
| --- | --- | --- |
| M1: Figure IA1 not read; wrong absence statement; pre-launch movement left out | Resolved | **Figure IA1, my render.** The star and issue counts are near zero before the launch, and every interval includes zero. Issues opened per star is about +0.009 to +0.018 at months −7+ to −2; the intervals at −7+, −5, −3 and −2 lie above zero. It is 0 at −1 and declines from month 2 to about −0.045 at 13+. Stars per push is about −0.008 to −0.012 at −7+ to −3 and rises to 0 at −1; its intervals include zero. **Brief.** The new bullet (lines 162–172), the Confounding item (lines 324–328) and the reading list (lines 58–60) match this. The absence statement now covers only project starts and the stars and value of new projects. That is correct: the only figures are 1 to 4 and IA1, and none shows starts or repository-level stars or value. The implementation record, line 107ff, is corrected. See O4 for a small precision point. |
| M2: nonsignificant results described as established nulls | Resolved | All seven places are reworded. A search of the brief, the registry row, the index line, REFERENCES.md and CHANGELOG.md finds no remaining "null", "no change" or "none for". "Unchanged" appears only in the explicit disclaimers (lines 239 and 366). The registry row now has −0.0065 (t = −2.66) and 0.0006 (t = 0.32), as in Table 6, col. 2. |
| N1: Figure 4 described by its adverse features only | Resolved | **Quarterly panel, my render.** −6+ ≈ −0.02 (interval includes 0); −5 ≈ 0.067, −3 ≈ 0.070 and −2 ≈ 0.049 (intervals above 0); −4 ≈ 0.03 (includes 0). Quarters 0 to 4 are ≈ 0.072, 0.096, 0.088, 0.080 and 0.064; the interval at quarter 4 includes 0. Quarter 5+ ≈ 0.19. **Monthly panel.** −7+ ≈ 0.027 (above 0); −6 ≈ 0.019 (touching 0); −5 to −2 between ≈ −0.01 and +0.006 (all include 0); after the launch ≈ 0.01 to 0.05. **Author's departure.** "Three of the four quarters from −5 to −2" is more accurate than review 1's "quarters −5 to −2", because −4 is about 0.03. The CHANGELOG phrase is narrowed. |
| N2: registry row drops the level of the value result | Resolved | "At the 10% level" is added. Table 7b: 0.0796* (1.68); 0.0747 (1.64) carries no mark. |
| N3: pre-event differences reported only where significant | Resolved | Table 7a: 0.0636 (0.24) and 0.7181 (1.09). Table 7b: 0.0557 (1.40). The Confounding item is updated. |
| N4: results left out; heading generalised | Resolved | **Table 3:** 0.0139 (1.39) and 0.0942** (2.09). **Table 8a:** 0.0025 (0.74). **Table 9a:** −4.9531* (−1.94), −8.5442* (−1.94) and −2.6533* (−1.67). **Table 9b:** 21.9545** (2.17, N = 96) and 7.8709 (0.94, N = 95). All correct. See O1 for the wording of the new heading. |
| N5: footnote 26 against Table 6 | Resolved | The quote is verbatim. See O3 for a precision point. |
| N6: exposure score understated | Resolved | A.3's heading is "Prompt Used With GPT-4 Model in April 2024", and the sample ends in December 2023. §4.2 says "Table IA4 shows that a higher usage share of AI-exposed language predicts greater coding activity". **Author's departure.** The wording "which is the study's own outcome" follows §4.2 and is accurate: the Table IA4 outcome is the number of pushes. |
| N7: unused novelty score | Resolved | "Novelty … GPT-4o" appears only in Table IA1. A search for "novel" finds no other use, and no table has such a column. |
| N8: ALT-1 paraphrase | Resolved | The comparison now uses the card's prediction and says the source does not test it. This is consistent with the `Context` direction. |
| N9: title-page label; implementation record | Resolved | "Link to the Latest Version" is verbatim. The record's list of strings not found matches my script: two repository phrases and "aivalue". |
| N10: intervals in figures | Resolved | The captions of Figures 4 and IA1 both say "with 95% confidence intervals". |

## New material findings

None.

## Non-material observations

The outcome does not depend on any of these.

**O1 — Stock-return heading (brief lines 184–187, adopted from review 1).**
- **"Trading" is not in the source.** The paper says "10/20/30 days" (Table IA1) and "event windows from 10 days to 30 days" (§5.4).
- **"Higher where exposure and alignment coincide" can be misread as a positive return.** It describes the positive interaction term relative to exposed firms without alignment. The implied 20-day point estimate for exposed, aligned firms relative to firms with neither is −8.9922 − 9.0036 + 16.3546 = −1.64. The paper does not test that sum.
- **Suggested heading:** "**Over 10 to 30 days after the Copilot launch, abnormal returns are lower for exposed firms without the paper's "alignment", and the interaction of exposure and alignment is positive (5% or 1% level at 20 days; 10% level for exposure at 10 and 30 days).**"
- **Add after the 20-day figures:** "the implied 20-day sum for exposed, aligned firms relative to firms with neither is −1.64, which the paper does not test".

**O2 — Unqualified prior-trend wording in two places.**
- **Locations:** Confounding item, brief lines 322–324 ("For coding quantity the rendered event study shows pre-launch estimates of similar size to post-launch ones"), and the registry row ("with pre-launch estimates of similar size in the event-study figure for coding quantity").
- **Why it matters:** the brief's own corrected bullet says this holds for three of five pre-launch quarters, and that the monthly panel is flat in months −5 to −2.
- **Brief replacement:** "For coding quantity, three of five pre-launch quarterly estimates in the rendered event study are of similar size to post-launch ones."
- **Registry replacement:** "with three of five pre-launch quarterly estimates of similar size in the event-study figure for coding quantity".

**O3 — Footnote 26 (brief lines 387–390).**
- **What the footnote does:** it infers the reallocation from contributions to pre-existing projects. It says contributions to newly created projects "are therefore excluded from these measures". Contributing to new projects that others started is not the same as initiating them, which is what Table 6 counts.
- **Where the clear tension is:** with its closing clause, "consistent with their increased investment in innovative activities".
- **Replacement:** "footnote 26 infers, from contributions excluded from its measures, that junior developers 'reallocate effort toward new projects launched after GenAI's introduction, consistent with their increased investment in innovative activities', while Table 6, column 2 shows junior high-exposure developers less likely to start firm-owned projects (−0.0065, t = −2.66)."
- The quoted clause is verbatim (`k61.txt` lines 1043–1044).

**O4 — Figure IA1, issues opened per star (brief lines 168–171).**
- **What the figure shows:** months 0 and 1 are slightly positive (about +0.008 and +0.003; month 0's interval appears above zero). The decline below zero starts at month 2.
- **Replacement:** "falling to zero at the reference month, slightly positive in months 0 and 1, and below zero and falling from month 2".

**O5 — Seniority splits of Tables 4 and 5 are not reported.**
- **Table 4a, junior developers:** star and issue counts are not significant (0.0164, t = 1.14; −0.0080, t = −0.70).
- **Table 4a, senior totals:** 0.0652 (5.08) and 0.0381 (4.02).
- **Table 4b, issues per star:** the senior total is −0.0381 (−2.98); junior developers −0.0112 (−0.65).
- **Table 5:** the senior total for events per hour is 0.0176 (2.55); junior developers −0.0015 (−0.17).
- **Why it matters:** the brief splits Tables 3 and 6 by seniority but not these, and the pooled quality results are driven by senior developers.
- **Optional addition to the quality bullet:** "By seniority, the count and per-star results are significant for senior developers only (Table 4)."

**O6 — Pre-period imbalance (Table 2b), relevant to Confounding for coding activity.**
- **What Table 2b shows:** before the launch, high-exposure developers had fewer coding events (mean 24.81 against 35.37) and a lower probability of coding (0.64 against 0.71).
- **Why it matters:** a later catch-up is a rival explanation for the coding result.
- **Optional addition to Confounding:** "Before the launch high-exposure developers coded less (Table 2b: 24.81 against 35.37 coding events per month)."

**O7 — Table IA4 (Measurement item).**
- **What Table IA4 shows:** the author's supporting result is significant only for languages other than the developer's main one (col. 2, Post×AI Exposure 0.0136, t = 5.50; col. 4, Post×AI Score×Share 0.3011, t = 2.33). The interaction with share is not significant in col. 2 (0.0448, t = 1.20), and nothing is significant for the main language.
- **Optional addition:** "and the share interaction is significant only for non-main languages in one of two specifications".

**O8 — Conflict of interest.** The rubric says "A missing or unstated item counts as `Major concern`". The brief rates the item `No concern` and flags the question for the maintainer. A fifth major concern would not change the derived strength, which is already `Weak` for any row with four major concerns. No change is needed now.

## Checked and found correct

- **Quotations.** All 30 quotations from the paper in the brief are verbatim in the original after NFKC normalisation (script). They include the new ones: "Link to the Latest Version" and the footnote 26 clause. The strings not found are the repository phrases "Accept for Flow A" and "Corrections required" and the search term "aivalue".
- **Every number in the added or changed sentences**, against the tables:
  - Tables 3, 4 and 6: as above.
  - Table 7a: 0.0636 (0.24), 0.7181 (1.09), 0.0357, −0.0028 and −0.3603 (−0.39).
  - Table 7b: 0.0523** (2.06), 0.0557 (1.40), 0.0796* (1.68), 0.0747 (1.64), 0.3012** (2.30) and −0.4256** (−2.27); N = 1,995 and 1,666.
  - Table 8: 0.0025 (0.74), 0.0064** (2.45), 0.0122*** (2.79) and −0.0090** (−2.04).
  - Table 9: as above, plus −8.9922*** (−2.98), −9.0036** (−2.28) and 16.3546** (2.50); N = 191.
  - Table IA3: 0.0167*** (4.60) and 0.0263*** (3.03).
- **Recomputed** (`nums.py`):
  - exp(b) − 1: 8.29%, 7.76%, 54.99% and 35.15%.
  - 0.3012 − 0.4256 = −0.1244; 0.4256 / 5 = 0.0851; 12,858 / 26,026 = 49.40%.
  - Implied SE 0.00148 gives −0.0050 to +0.0008; implied SE 0.00308 gives −0.0072 to +0.0048.
  - The senior totals in Tables 3 and 6 match the sums of their coefficients.
- **Absence statements:**
  - The baseline rate of project starts is not reported. Table 2 has no such row, and the 0.17 in Table IA7 is the share of project initiators.
  - The only figures are 1 to 4 and IA1, so there is no event study for starts or for repository stars or value.
  - The novelty score is unused (see N7).
  - The only "unreported analysis" is footnote 23.
  - There is no limitations section and no data, code or conflict statement.
- **The author's exit explanation** for the junior result is in §5.3, and Table IA3 col. 2 shows no significant senior–junior difference in exit (0.0067, t = 0.89). This is consistent with the brief.
- **Source strength:** quasi-experimental design; four major concerns (selection, confounding, measurement, transparency), each supported by the original; Precision `Minor concern`. The `Cannot distinguish (indirect; weak)` directions for INT-1 and ALT-3 and `Context` for ALT-1, ALT-5 and HUM-1 use allowed values and agree with the rubric (indirect fit, two or more major concerns). No matrix row is written.
- **Reader-facing entries:** the registry row, the index line, REFERENCES.md and the CHANGELOG agree with the brief. They carry the main caveats: exposure is not use, exits differ by exposure, public repositories only, the value result is weak, and the prior trend for coding is in doubt. The exception is the phrasing point in O2.
- **Front matter and work record:** `independent_review = "Corrections required"` is the declared placeholder. The work record's other fields were unchanged by the corrections.

## Limits

- Figure values were read by eye from 200 and 400 dpi renders and are approximate.
- The companion value paper, the later version of this paper, §2, Appendix A and Internet Appendix B were not checked.
- This repeat review checked the corrections and what they touched, plus the scan for new issues requested in item 3. It did not repeat review 1's whole first-round check.
- No validators, tests, RI or the gate were run.
- The author and both reviewers are Claude-family models, so this review does not satisfy the model-diversity check.
