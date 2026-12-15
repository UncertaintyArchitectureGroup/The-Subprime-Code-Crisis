# Issue #147, C2 intake batch 11 — independent review 3

- **Date:** 2026-12-15
- **Reviewer:** Claude Opus 5.5 (model ID `claude-opus-5-5`), in a clean session. I did not write this change, review 1 or review 2, and I did not see the author's working notes. I read the committed implementation record and review records only to find out what changed and what was claimed.
- **Author (per the record):** Claude Fable 5.2.
- **Reviewed head:** `daedfb6`. **Base:** `58b7a63` (batch 10 branch head). The corrections after review 2 are in `96584ab..54d39ae`. `daedfb6` is the merge of batch 10 plus the Repository Intelligence rebuild.
- **Flow:** Flow A, P-2025-19 (C2 candidate K01). **Review round:** 3, done because the maintainer asked for it under the round limit.
- **What I opened:**
  - The repository side: the full diff `58b7a63..daedfb6` (excluding `governance/repository-intelligence`) and the correction diff `96584ab..54d39ae`.
  - The brief in full, the registry row, the index line, the REFERENCES entry, the CHANGELOG entry and the work record.
  - Review 2, and the implementation record's round-2 section.
  - The rules: `governance/independent-review.md`, `governance/evidence-review.md`, the independent-reviewer role file and skill, and the source-strength rubric and Direction rules in `governance/hypothesis-evaluation.md`.
  - The original, arXiv 2507.00788v3: `k01.flow.txt` and `k01.txt` (read at every passage the brief cites, and at every passage changed after review 2), `k01.abs.txt` for the version history, and `paper.pdf` (82 pages per `pdfinfo`). I rendered page 28 (Figure 9 and footnote 18) at 200 dpi and read it as an image.
- **What I did not open:**
  - the published EMSE article, arXiv v1 and v2, and the registered report (arXiv 2408.10758);
  - the replication package, so no statistic was re-estimated from data;
  - figures other than Figure 9;
  - Appendices B.3–B.5 and D;
  - the hypothesis cards in `report/appendices/mechanism-hypotheses.md`. No card, matrix or verdict changed in this diff, so I checked the Direction labels against the rules, not against the card text.
  - I ran no validators or tests (not requested).

## Outcome

**Confirmed**

Review 2's material finding is resolved, and so are its five non-material observations. Every sentence changed after review 2 matches the original in wording, numbers, N and significance. Every quotation in the brief checks by script. My fresh pass over the whole brief and the four other surfaces found no material defect. The non-material observations below do not affect this outcome.

## Status of review 2's findings

| Finding | Status | What I checked myself |
| --- | --- | --- |
| **M1:** the Source hypothesis comparison said that the time, quality-score and coverage intervals all include a moderate disadvantage | Resolved | **Time, §4.2.1 summary box:** "Median difference = −37 minutes; 95% CI [−90, +38]". That is −52.0% to +22.0% of the control median of 173 (script). **CodeHealth, §4.3.1 box:** "Mean difference = +0.05; 95% CI [−0.03, +0.12]; … Cohen's d = 0.28". The SD implied by d is 0.179, which puts the interval at −0.17 to +0.67 SD. Pooled SD rebuilt from the two group CIs (n = 40 and 35) is 0.160, which gives −0.19 to +0.75 SD. Both readings support "a moderate advantage but at most a small disadvantage". **Coverage, §4.3.2 box:** "Median difference = 0; 95% CI [−0.01, 0.01]", which is narrow. The replacement text gives these values and section locators correctly. The conclusion "rules out large effects … by the authors' reading" matches §6.4. |
| **N-a:** the perceived-productivity estimate is also stable across priors | Resolved | The quote "Our sensitivity analysis shows similar results with optimistic, pessimistic, and neutral priors." is verbatim. It sits in §4.2.2, right after the −1.26 SD (CrI −2.46 to +2.31) estimate, so it is placed correctly. |
| **N-b:** CodeHealth and coverage intervals; the Bayesian coverage result | Resolved | Both box strings are verbatim. The coverage box reads: "For habitual AI users in Task 1, with high Java proficiency: P (∆ > 0) = 91%; Model-predicted mean change = +1 pp". It matches the brief. |
| **N-c:** Phase 1 simplification refactorings, documentation rules, unit tests, and "significantly" without a test | Resolved | **Unit tests, §4.4.2:** "New unit tests were added by 46% of AI-devs, compared to 31% … no clear tendency", fairly rendered as "which the authors do not read as a clear tendency". **Rule violations:** "significantly fewer violations related to algorithmic complexities" and "fewer violations related to documentation rules". There is no p-value or test anywhere in the Table 12 text; the only p-values in the paper are at the six places I listed by `grep`. **Refactorings:** "AI-Devs are more inclined to apply simplification refactorings … !AI-Devs more frequently perform structural refactorings". Table 11, Extract And Move Method: 0.00 for AI-dev against 0.19 for !AI-dev. |
| **N-d:** more than three invitations on a few occasions | Resolved | Footnote 18, page 28 (rendered), attached to "varied between 0 and 4" in §4.1.2: "On a few occasions, we assigned more than three participants to a single Task 1 solution – essentially due to rounding in the assignment logic." The locator "(§4.1.2, footnote 18)" is correct. |
| **N-e:** pointer in the implementation record | Resolved | "Six more were added in Correction round 1 (see below)." The brief lists 10 inconsistencies (4 original + 6), so the count agrees. |

Review 2 reported no round-1 finding as unresolved.

## New material findings

None.

## Non-material observations (the outcome does not depend on them)

1. **"Moderate advantage" for the time interval undersells its lower bound.**
   - **Location:** brief, Source hypothesis comparison: "The interval for time (−90 to +38 minutes) includes a moderate advantage and a moderate disadvantage".
   - **Original:** the −90-minute bound is 52% of the control median of 173 minutes; the +38-minute bound is 22%. The authors' "rule out large effects" (§6.4) is stated in standardised units (Cliff's δ = −0.079).
   - **Why it does not matter much:** the exact minutes sit in the same sentence, so a reader is not misled.
   - **Optional replacement:** `includes a moderate advantage and a moderate disadvantage` → `runs from about half the control median faster to about a fifth slower`.
2. **The Phase 1 smell bullet leaves out the paired favourable result.**
   - **Location:** brief, the bullet "Phase 1, observational: no significant difference in CodeHealth, and smell patterns in both directions".
   - **Original:** §4.4.2 pairs the removal figures with "54% of the AI-devs (21 solutions) improved smells in the Complex Method category, while 35% of the !AI-devs (13 solutions) did". The authors conclude that AI-assisted developers "are likely to improve existing Complex Methods, but less able to fully resolve them".
   - **Why it does not matter much:** the bullet heading already says "both directions", and Phase 1 is observational and used for no C2 card.
   - **Optional fix:** after `removed at least one Complex Method smell,` insert `while 54% against 35% improved one,`.
3. **The Independent review section is stale.**
   - **Location:** brief, the "Independent review" section ("Outcome: pending") and the Current state paragraph ("the pre-review placeholder").
   - **What is wrong:** two reviews have already recorded `Corrections required`.
   - **Fix:** when this review is filed, replace "Outcome: pending; …" with the three outcomes and links to the three review records. Set the front matter and the work record to the outcome of this review.
4. **Cosmetic line length.** In the Selection item, the line "(§3.3.1), and on a few occasions more (§4.1.2, footnote 18). Attrition by arm after randomisation is unstated, which the" is not re-wrapped. It has no effect on content.

## What I checked and found correct

- **Quotations.** I wrote `/tmp/rev11/scripts3/q.py` and ran it with `python3 -I`, passing the brief, `k01.flow.txt`, `k01.txt` and `k01.abs.txt` as arguments. It applies NFKC, normalises punctuation and joins text across line breaks.
  - It found 73 distinct double-quoted strings in the brief body. 71 were found in the original.
  - The two not found are repository values: "Accept for Flow A" and "Corrections required".
  - For every quotation added or changed after review 2, I also read the surrounding passage to confirm the locator and context.
- **Numbers.** I recomputed these with `/tmp/rev11/scripts3/n.py` (`python3 -I`):
  - **Participant ratios:** 151/449 = 33.6%; 118/449 = 26.3% (the paper prints 26.2%); 38/118 = 32.2%; 38/106 = 35.8%; 75/225 = 33.3%; 73/151 = 48.3%; 449 − 118 − 106 = 225; 225 − 75 = 150.
  - **Time:** 136 − 173 = −37, which is 21.4% of the control median.
  - **Table 8 shares:** 55.0 / 31.4; 17.5 / 2.9; 20.0 / 8.6; 25.7 / 7.5. I checked each against Table 8 and §4.3.1, which give 22, 11, 7, 1, 8, 3, 9 and 3 solutions.
  - **Figure 9:** 24 + 34 + 14 + 3 + 1 = 76 solutions, 52 of them evolved. Submissions are 34 + 28 + 9 + 4 = 75; with 51 evolved solutions the sum would be 74. I confirmed the figure labels from the rendered image: AI-dev 39, !AI-dev 37, Treatment 40, Control 35.
  - **Other checks:** 38 + 67 = 105; 642.74 / 216.41 = 2.97; 67 − 39 = 28; 75 − 3 = 72.
  - **CodeHealth interval in SD units:** as in the review-2 table above.
- **Statistics against the original:**
  - **Time:** medians 136 and 173, with their CIs; Wilcoxon p = 0.56; Bayesian −12.59% (CrI −45.77% to +32.68%); 76%; about 38–39% under the pessimistic prior; the optimistic prior gives a "failed sensitivity analysis" (§5.1).
  - **Perceived productivity:** means 3.95 and 4.06; p = 0.37; Bayesian 84%, −1.26 SD.
  - **CodeHealth:** means 8.49 and 8.44; p = 0.24; Bayesian +0.1 (CrI +0.02 to +0.19); Dev1 Java skill +0.16; "half a standard deviation" and "robust across priors" (§5.2).
  - **Coverage:** medians 0.70; p = 0.49.
  - **Power:** 128 participants planned and 75 reached; power 0.57 for a medium effect and 0.17 for a small one (§3.4.1).
  - **Time estimates:** 67 estimates; 11 values above 16 hours removed (3 in Task 2: 1 treatment, 2 control); 19 and 20 estimates by group in Task 1 (§6.1).
  - **Phase 1:** completion time 30.7% shorter, p = 0.0029; CodeHealth p = 0.52; Bumpy Road resolved by 72% against 46%; Complex Method removed by 18% against 32%; Code Duplication introduced by 23% against 11%; comments added by 79% against 54%.
  - **Task 1 participation:** 38 of 118 and 38 of 106 valid solutions; 16 habitual users; "remaining 67".
  - **Version history:** v1 on 1 Jul 2025, v3 on 26 Feb 2026, from the abstract page.
- **Balance.**
  - Favourable, adverse, null and limiting results are each reported. Nonsignificant results are labelled "no significant difference (null)" with their direction, never as equivalence. The brief says plainly: "It is not evidence that AI-assisted code costs the same to change".
  - Phase 1 is labelled observational throughout. Each untested "significantly" is flagged.
  - The absence statements hold. The paper says "we did not investigate security in this study" (§6), and no coupling measure appears in the text. Group-level invitation and attrition counts for Task 2 appear nowhere in §4.1.2 or §3.3.1.
- **Strength and direction.**
  - The rubric items in the brief are: Selection, Confounding, Precision and Conflict of interest as `Major concern`; Measurement and Transparency as `Minor concern`. That makes four major concerns, which is `Weak` under rule 3 of the rubric. The brief's "(within scope; weak)" on DES-1 and ALT-1 is therefore consistent.
  - `Cannot distinguish` is an allowed Direction value.
  - `Context` on the other cards follows the convention used in the existing briefs (92 such rows).
- **Surfaces.** The registry row, index line, REFERENCES and CHANGELOG were not changed after review 2.
  - They agree with the current brief on version (v3 read, published version not read), participant flow, the result for time with its interval, power for large effects only, Phase 1 not randomised, and what is not measured.
  - The registry row carries the CodeHealth gain with its caveats: a subgroup estimate, and a metric owned by the first author's employer.
  - None of these surfaces contains the wording that M1 corrected.
  - The work record and implementation record agree with the brief.

## Limits

- The published journal version and arXiv v1 and v2 were not read, so differences between versions are unknown.
- No statistic was re-estimated from the replication data.
- I read only Figure 9 as an image; I took other figures from their captions.
- I did not re-read the hypothesis card text. The Direction labels were checked against the rules and the card summaries in the brief's table only.
- I ran no repository checks.
- This outcome covers the content at `daedfb6`. It does not cover the maintainer's round-limit decision, which is recorded separately. It does not by itself permit `Verified`: the integration audit stays `In progress`, as the brief says.

Scripts: `/tmp/rev11/scripts3/q.py`, `/tmp/rev11/scripts3/n.py`. Page-28 text: `/tmp/rev11/scripts3/p28.txt`. Rendered page: `/tmp/rev11/fig3/p-28.png`. I modified no repository file.
