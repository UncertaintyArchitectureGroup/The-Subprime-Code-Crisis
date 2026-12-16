# Issue #147, C2 intake batch 11: independent review 2

- **Reviewer:** Claude Opus 5.5 (model ID `claude-opus-5-5`). I worked in a clean session and did not author this work. I did not see the author's working notes. I read only the committed implementation record and the round-1 review record, as instructed.
- **Author (per the record):** Claude Fable 5.2.
- **Date:** 2026-12-15. **Reviewed commit:** `96584ab`. **Base:** `77c1440`. **Round-1 head:** `a687d1b`.
- **Flow:** Flow A (Add source), P-2025-19 (C2 candidate K01). **Review round:** 2.
- **Originals opened:** arXiv 2507.00788v3, as downloaded to `/tmp/rev11/k01/`. I read `k01.flow.txt` and `k01.txt`, read `k01.abs.txt` for the abstract-page quote, and rendered pages 27 and 28 of `paper.pdf` to images to read Figure 9. I also extracted page 28 as layout text, which gave footnote 18. I did not read the published EMSE version.

## Outcome

**Corrections required**

All three material findings and all twelve non-material findings from round 1 are resolved. Every added or changed quotation is verbatim, and every new number checks. The corrections are accurate and do not overshoot:
- The CodeHealth result is not overstated after M1. The brief keeps the three caveats and adds the authors' own stability and size statements.
- The participant flow after M3 matches §4.1.2 and Figure 9.

The surfaces are consistent with each other, and the repository checks pass. One material finding comes from the fresh pass over the whole brief, in a sentence round 1 did not change. The "Source hypothesis comparison" says that the intervals for time, quality score and coverage all "include a moderate advantage and a moderate disadvantage". That holds for time only.
- The CodeHealth interval includes at most a small disadvantage.
- The coverage interval is ±1 percentage point.

The error repeats, in another place, the one-sidedness that round 1's M1 corrected. The fix is one sentence, and no direction label changes.

This is the second `Corrections required` on this change. Under the round limit in `governance/independent-review.md`, the author does not start a third round alone. The remaining finding and both positions go to the maintainer.

## Status of round-1 findings

| Finding | Status | Locator in brief (HEAD `96584ab`) | Locator in paper | Note |
| --- | --- | --- | --- | --- |
| M1 CodeHealth prior stability omitted | Resolved | CodeHealth bullet, lines 143–145; Repository interpretation, lines 300–302; registry row "stable across the priors tried" | §4.3.1 ("These estimates are small but stable under the alternative priors considered in our sensitivity analysis."); §5.2 ("this signal corresponds to half a standard deviation … the effect is robust across priors"); §3.4.2 gives three prior types (neutral, pessimistic, optimistic) | Not overstated. The three caveats remain. "about half a standard deviation" fairly renders "corresponds to half a standard deviation". |
| M2 Selection `Major concern`, four major concerns | Resolved | Source strength, Selection, lines 334–342; count, lines 377–379; implementation record decision 6 | §4.1.2 ("75 out of 225 (33.3%) assigned participants"); §3.3.1 ("three new !AI-dev participants were continuously invited") | See N-d for footnote 18. |
| M3 Phase 2 flow on registry and index | Resolved | `evidence/SOURCES.md` P-2025-19 row; `evidence/primary/README.md` P-2025-19 line | §4.1.2; Figure 9 (rendered: AI-dev 39, !AI-dev 37; No evolution 24, One 34, Two 14, Three 3, Four 1; Treatment 40, Control 35); §3.3.2 (anon126 completed Task 1 twice) | 225 assigned, 75 valid (40/35), 24 not evolved, 76 solutions from 75 people: all correct. |
| N1 More internal inconsistencies | Resolved | Derived calculations, lines 221–235 | Fig. 9; §3.3.2; §4.1.3 versus Table 7 (medians 123 and 166); §4.1.1 (38 of 106, "remaining 67"); App. A.3 versus §4.4.1; Fig. 17 caption versus §4.2.2; §4.2.2 anon144/anon100 | Each item checked against the text. |
| N2 Independence wording | Resolved | lines 286–289 | §3.4 | Quote verbatim. |
| N3 "unknown Task 1 developer" | Resolved | lines 291–294 | §4.1.2 | Quote verbatim. |
| N4 Who the evolving developers were | Resolved | lines 85–86 | §3.3.1; §4.1 ("The remaining 225 participants were reserved for the RCT") | Consistent with the pilot, where habitual users who did not meet both criteria could go to Phase 2. |
| N5 Self-estimated times by group | Resolved | lines 355–359 | §6.1 ("19 AI-devs and 20 !AI-devs", "generally overestimated"); §3.3.2 (67 estimates) | 67 − 39 = 28 by subtraction; 75 − 3 = 72. |
| N6 Task 2 Java skill imbalance | Resolved | lines 347–351 | §4.1.2; Table 3 (Dev2: "Unobserved; assumed balanced by randomization") | Accurate. |
| N7 Phase 1 code-level results | Resolved (see N-c on balance) | lines 191–199 | §4.4.2, Tables 11 and 12 | Quotes verbatim; 79% against 54% correct. |
| N8 Bayesian completeness | Resolved | lines 119–121, 131–134 | §4.2.1 (76%); §4.2.2 (−1.26 SD, CrI [−2.46, +2.31]; "The effects are small.") | "The effects are small." is placed correctly, on the Figure 17 predicted answers. |
| N9 He et al. is P-2025-12 | Resolved | lines 51–53 | — | — |
| N10 ALT-5 recruitment wording | Resolved | ALT-5 row | §6.3 | Quote verbatim. |
| N11 Author order | Resolved | lines 30–33 | Title page | Matches the registry and REFERENCES order. |
| N12 Direction labels | Resolved | DES-1 and ALT-1 rows; implementation record decision 5 | — | — |

## Material findings

### M1. The source hypothesis comparison says that all three outcome intervals include a moderate disadvantage; that is true only for time

- **Location:** `evidence/primary/2025-borg-echoes-of-ai-maintainability.md`, "Source hypothesis comparison", lines 319–322: "finds no significant difference in time, quality score or coverage, with intervals that include a moderate advantage and a moderate disadvantage."
- **What the paper says:**
  - Time, §4.2.1 summary box: "Median difference = −37 minutes; 95% CI [−90, +38]". This includes a moderate advantage and a moderate disadvantage (−52% to +22% of the control median).
  - CodeHealth, §4.3.1 summary box: "Mean difference = +0.05; 95% CI [−0.03, +0.12]; Welch’s t-test p = 0.24; Cohen’s d = 0.28." The implied standard deviation is about 0.05 / 0.28 ≈ 0.18, so the interval runs from about −0.17 to +0.67 standard deviations (my calculation; it is approximate because the inputs are rounded). It includes a moderate advantage but at most a small disadvantage.
  - Coverage, §4.3.2 summary box: "Median difference = 0; 95% CI [−0.01, 0.01]; Wilcoxon p = 0.49". This is a narrow interval, ±1 percentage point.
- **What the repository says:** All three outcomes share the description "intervals that include a moderate advantage and a moderate disadvantage". The brief nowhere reports the CodeHealth or coverage intervals. The CodeHealth bullet gives the group means and p-value, and the coverage bullet gives only "Both medians are 0.70; Wilcoxon p = 0.49".
- **Why it matters:** This is the brief's discriminating judgment between DES-1 and ALT-1, and later matrix rows will draw on it.
  - It misstates the source's reported intervals for two of the three outcomes.
  - It overstates the room for an adverse effect on the quality score, the same outcome where round 1's M1 found the favourable result talked down.
  - It hides that the coverage null is precise.
  - The conclusion for time, "rules out large effects … cannot decide … for smaller ones", is unaffected. No direction label needs to change.
- **Exact fix:** Replace
  `The source tests this at the scale of one feature on a small application and finds no significant difference in time, quality score or coverage, with intervals that include a moderate advantage and a moderate disadvantage.`
  with
  `The source tests this at the scale of one feature on a small application and finds no significant difference in time, quality score or coverage. The interval for time (−90 to +38 minutes) includes a moderate advantage and a moderate disadvantage; the interval for the quality score (mean difference +0.05 points, 95% CI −0.03 to +0.12; Cohen's d 0.28) includes a moderate advantage but at most a small disadvantage; the interval for coverage is narrow (median difference 0, 95% CI −0.01 to +0.01) (§4.2.1, §4.3.1, §4.3.2).`
  Make the matching additions to the bullets, as in N-b.

## Non-material observations

- **N-a. The stability of the adverse perceived-productivity estimate across priors is not reported (mirror of round 1's M1).** §4.2.2: "Our sensitivity analysis shows similar results with optimistic, pessimistic, and neutral priors." In the perceived-productivity bullet (lines 131–134), after `with a credible interval from −2.46 to +2.31.`, insert: `The authors add: "Our sensitivity analysis shows similar results with optimistic, pessimistic, and neutral priors."`
- **N-b. Intervals and the Bayesian coverage result are missing from the bullets.**
  - In the CodeHealth bullet, after `Welch's test p = 0.24.`, insert `The summary box gives "Mean difference = +0.05; 95% CI [−0.03, +0.12]" and Cohen's d = 0.28.`
  - Replace the coverage bullet's body `Both medians are 0.70; Wilcoxon p = 0.49.` with `Both medians are 0.70; "Median difference = 0; 95% CI [−0.01, 0.01]"; Wilcoxon p = 0.49. Bayesian, for habitual AI users with high Java proficiency: P(∆ > 0) = 91%, a model-predicted change of +1 percentage point.` (§4.3.2 summary box).
- **N-c. The Phase 1 bullet added for N7 leaves out two results that favour the AI group, and the paper's "significantly".** §4.4.2 also says:
  - "AI-devs are more inclined to apply simplification refactorings";
  - "AI-devs also produced fewer violations related to documentation rules";
  - new unit tests were added by 46% of AI-devs against 31%;
  - the complexity result is described as "significantly fewer violations" with no test reported.

  In lines 194–199, replace `and had fewer violations of complexity rules, with more variation in style violations.` with `and had fewer violations of complexity and documentation rules, with more variation in style violations; the paper says "significantly fewer" for complexity and reports no test.` Replace `Participants without AI did more structural refactoring;` with `Participants with AI did more simplification refactorings and those without AI more structural ones;`.
- **N-d. Three invitations per solution was not always the case.** Footnote 18 (page 28): "On a few occasions, we assigned more than three participants to a single Task 1 solution – essentially due to rounding in the assignment logic." In the Selection item, replace `three participants were invited for each submitted Task 1 solution (§3.3.1).` with `three participants were invited for each submitted Task 1 solution (§3.3.1), and on a few occasions more (§4.1.2, footnote 18).`
- **N-e (optional). The implementation record's list of inconsistent figures still names the original four.** In "Differences from the C2 Candidate Register", the "Inconsistent figures inside the paper" bullet still names only the original four. Append `Six more were added in Correction round 1 (see below).` The correction table already records N1, so this only aligns the record.

## What I checked and how

- **Diff:** I read `git diff a687d1b 96584ab` in full on every surface, and the CHANGELOG, REFERENCES and work-record parts of `git diff 77c1440 96584ab`. I read the whole brief and the whole implementation record at `96584ab`.
- **Quotations:** I checked every double-quoted string in the brief body by script (`/tmp/rv11b/q.py`, run with `python3 -I`; it normalises Unicode punctuation, hyphenation across line breaks and whitespace) against `k01.flow.txt`, `k01.txt` and `k01.abs.txt`. That is 71 distinct strings. 69 were found. The two not found are repository values: "Accept for Flow A" and "Corrections required". Every quotation added in `a687d1b..96584ab` is among those found. I read the surrounding text for each new quotation to check its locator and context.
- **Numbers recomputed** (`/tmp/rv11b/n.py`, `python3 -I`):
  - 225 − 75 = 150; 75/225 = 33.3%; 449 − 118 − 106 = 225.
  - Figure 9: 24 + 34 + 14 + 3 + 1 = 76 solutions, 52 evolved; 34 + 2·14 + 3·3 + 4 = 75 submissions.
  - Self-estimates: 67 − (19 + 20) = 28 in Task 2; 75 − 3 = 72 times analysed.
  - Task 1 flows: !AI-dev 38 + 36 + 23 + 8 = 105; AI-dev 38 + 51 + 20 + 9 = 118.
  - 151 − 1 = 150 people; 3 × 76 = 228 nominal invitations, against 225 assigned (consistent with footnote 18 and attrition before submission, but not reconcilable from the text).
  - 642.74 / 216.41 = 2.97; 0.10 / 0.5 = 0.2 (the SD implied by "half a standard deviation").
  - The CodeHealth interval in SD units (for M1) comes from the reported d and difference, so it is approximate.
- **Paper passages read for this round:** §3.3.1–3.4 (including the pilot and the invitation rule), §3.4.2 (priors), §4.1–4.1.3 with Table 7, §4.2.1 and §4.2.2 with their summary boxes and the Figure 17 caption, §4.3.1 and §4.3.2 with their summary boxes, §4.4.1 and §4.4.2 with Tables 11 and 12, §5.2, §6.1, Table 3, Appendix A.3, and page 28 including footnote 18. Figure 9 I read as an image.
- **Consistency across surfaces:**
  - **Version:** arXiv v3 read and the published version not read, on the brief, registry, index, REFERENCES, CHANGELOG and implementation record.
  - **Participant flow:** brief and registry agree (225 assigned, 75 valid, 40/35, 24 not evolved, 76 solutions from 75 people). The index line agrees in short form. REFERENCES and CHANGELOG give no flow numbers and do not contradict it.
  - **Major concerns:** four, in the brief and in implementation record decision 6.
  - **Directions:** DES-1 and ALT-1 `Cannot distinguish (within scope; weak)`, and ALT-3, ALT-5, DEBT-1 and HUM-1 `Context`, in the brief and implementation record decision 5. No other surface states directions.
- **Balance (fresh pass):** I checked that favourable, adverse, null and limiting results are each reported. The gaps I found are M1, N-a, N-b and N-c.
  - No nonsignificant result is described as equivalence.
  - Phase 1 results are described without causal verbs and labelled observational.
  - Absence claims are framed as "not stated" or "not reported".
- **Repository checks,** run in `/tmp/review147x`:
  - `python3 -m tools.repository_validator` → `Repository contract passed.` (exit 0)
  - `python3 -m tools.evidence_state_check` → `Evidence-state integrity passed.` (exit 0)
  - `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` → `Repository Intelligence context is fresh.` (exit 0)
  - `git diff 77c1440 96584ab -- report protocols | wc -c` → `0` (empty).
  - `git status --short` was empty before and after. I modified no repository file; scratch files are in `/tmp/rv11b/`.
- **Not checked:**
  - the published EMSE article; arXiv v1 and v2; the registered report (arXiv 2408.10758);
  - the replication package or data, so no statistic was re-estimated from data;
  - figures other than Figure 9, read only through their captions;
  - Appendices B.3–B.5 beyond what round 1 recorded, and Appendix D;
  - the unit tests and the Repository Gate (not requested);
  - `governance/repository-intelligence/agent-context.json`, beyond RI `verify` reporting it fresh.

  I did not re-verify the round-1 quotations individually beyond the script run above, which covered all quoted strings in the current brief.
