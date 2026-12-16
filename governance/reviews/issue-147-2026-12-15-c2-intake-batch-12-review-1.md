# Issue #147, C2 intake batch 12: independent review 1

- Reviewer model: Claude Opus 5.5 (model ID `claude-opus-5-5`). I worked in a clean session and did not write any of this work. I read the author's implementation record, as the task allowed, but only after I had read the originals and the briefs.
- Author, per the record: the #147 batch 12 implementer (Claude Fable 5.2).
- Date: 2026-12-15.
- Reviewed commit: `ff4a64c`. Base: `54d39ae`. I worked read-only in a detached worktree; the tests and tools left it clean.
- Flow: Flow A (Add source), two objects: P-2025-20 (K22) and P-2024-05 (K49).
- Originals I opened:
  - K22: arXiv 2511.06545v3. I read the abstract page and the PDF (56 pages; sha256 prefix `2c282ea4a4cdc8df`, which matches the record). I read §§1–5, Tables 1–8 and Appendix Tables A1 (the prompt, in part) and A2–A8 in full, and Appendix B in full. I rendered Figure 1 (p. 32).
  - K49: arXiv 2409.08379v4. I read the abstract page and the PDF (53 pages; sha256 prefix `266511c03b4007b0`, which matches). I read §§1, 3–6, Tables 2–7, A1–A10, B1–B18 and Appendices C and D in full. I rendered Figures 4, 5, 7, 8 and B1/B2/B3 (pp. 16, 18, 21, 23, 46).
- Originals I did not open: K22 v1 and v2; K49 v1 to v3 and the "latest version" copy outside arXiv; the original of P-2025-03 (Xu et al.); and the original of P-2026-23. For those two I relied on their repository briefs only.

## Outcome

**Corrections required.** Every quotation is verbatim, and every number I recomputed matches. But four points need fixing:

- **K22, prior trend on survival.** The brief does not report that the pre-period survival coefficient points the same way as the effect and is about half its size.
- **K22, financing.** The brief and the registry row describe the financing increase as "confined" to ventures with a software-experienced founder and as "null for the rest". A nonsignificant estimate does not show that, and a robustness table the brief does not report shows a significant increase for ventures without such a founder.
- **K49, prior trend.** The brief omits a visible upward pre-launch drift in the main event study.
- **K49, measurement rating.** The measurement-validity item for K49 should be `Major concern`.

None of these changes the derived strength (`Weak`) or the hypothesis directions.

## Material findings

**M1 (P-2025-20): the prior trend on survival is not reported, and the reference year contains a treated quarter.**
- **Location:** `evidence/primary/2025-cao-ai-coding-digital-entrepreneurship.md` lines 201–205; `evidence/SOURCES.md` line 94.
- **What the paper says:** Table 5, Model 3 (p. 37) gives "Expo. Intensity × (Year=2021) -0.017 (0.014)", against −0.033 (0.012) for 2023 and −0.034 (0.012) for 2024. The 2021 coefficient has the same sign and is about half the size (script: 0.52 and 0.50; z = 1.21). §4.2.1 calls it "small and statistically insignificant". The omitted reference year is 2022 (§4.1.1: "using 2022 as the omitted reference year"). Treatment starts in 2022Q4, so the reference year contains one treated quarter.
- **What the repository says:** Lines 201–205 apply the prior-trend caveat to the software-experienced share only, which implies that the other outcomes pass. The registry row repeats the caveat for the share only.
- **Why it matters:** The survival decline is the source's adverse result and its nearest proxy for INT-1. A nonsignificant same-sign lead of half the size does not establish parallel trends.
- **Replacement for lines 201–205:** "On prior trends, the authors rely on yearly coefficients for 2021 that are not significant, against 2022 as the reference year, which includes the first treated quarter (2022Q4). For the software-experienced share the 2021 coefficient (0.044, standard error 0.031) is of the same order as the later ones (0.081 and 0.059). For survival the 2021 coefficient is −0.017 (0.014), the same sign as and about half the size of the post-period coefficients (−0.033 and −0.034; Table 5, Model 3). For neither outcome is the absence of a prior trend established. For financing (−0.011, 0.016) and entry (−0.017, 0.063) the 2021 coefficient has the opposite sign to the later ones."
- **Registry row (line 94):** after "(3.1, not significant, and 5.1 with venture controls)" insert "; the 2021 survival coefficient has the same sign and about half the size, not significant".

**M2 (P-2025-20): "confined to" and "null for the rest" overstate a nonsignificant result, and a contrary robustness estimate is omitted.**
- **Location:** brief lines 131–137; `evidence/SOURCES.md` line 94 ("confined to ventures with a software-experienced founder").
- **What the paper says:**
  - Table 8, column 3 (p. 40), no software-experienced founder: Partial × Post −0.006 (0.020); Full × Post 0.022 (0.019). By script, the 95% interval for full exposure is −0.015 to 0.059.
  - Table 8, column 1 triple interactions: 0.095 (0.040) and 0.098 (0.039). The brief omits them, although they are the formal moderation test.
  - Appendix Table A5, column 6 (sample without founders from top engineering universities, Sftw=0): "Expo. Full × Post … 0.038∗∗ (0.017)" (script: 95% interval 0.005 to 0.071).
- **What the repository says:** the heading reads "The financing increase is confined to ventures with a software-experienced founder (favourable for that group; null for the rest)". The registry row says "confined to".
- **Why it matters:** Nonsignificance is not a null. The one robustness estimate the brief does not report is significant in the group the brief calls null.
- **Replacement for lines 131–137:** "- **The financing increase is concentrated among ventures with a software-experienced founder (favourable for that group; not significant for the rest).** Locator: §4.3.2, Table 8 and Appendix Table A5. With such a founder: 0.110 (0.037) and 0.145 (0.038); the pooled triple interactions are 0.095 (0.040) and 0.098 (0.039). Without one: −0.006 (0.020) and 0.022 (0.019); the 95% interval for full exposure runs from about −0.015 to 0.059. Quote: "By contrast, exposure to AI coding has no effect on venture financing when no founder has prior software experience." That sentence is the authors'; the estimates are not significant, which does not show the absence of an effect. In the robustness sample without founders from top engineering universities (Appendix Table A5, column 6), the full-exposure estimate for ventures without a software-experienced founder is 0.038 (0.017), significant at 5%."
- **Registry row:** replace "confined to ventures with a software-experienced founder" with "concentrated among ventures with a software-experienced founder (not significant without one in the main table; significant under full exposure without one in one robustness table)".

**M3 (P-2024-05): the upward pre-launch drift in the cross-language event study is not reported.**
- **Location:** `evidence/primary/2024-yeverechyahu-copilot-open-source-innovation.md` lines 307–314 (Confounding) and line 57 ("figures were read for their captions and notes only"); `governance/reviews/issue-147-2026-12-15-c2-intake-batch-12-implementation.md` lines 72–74.
- **What the paper says:**
  - §4.1.1: "Figure 4 visualizes the graph and demonstrates that the parallel trends assumption is not violated". Figure 4 note (p. 15): "99% confidence interval bars." I rendered Figure 4. Its pre-launch point estimates rise from about −3.5 (quarter −8) through about −3.1, −3.9, −2.5, −1.8, −2.1 and −0.7 to 0 at the reference quarter. All intervals include zero.
  - A linear fit on these values, which I read off the rendered figure and which are therefore approximate, gives about +0.5 commits per quarter. Extrapolated, that trend gives about 1.1 commits on average over quarters 0–4, against a post-launch mean of about 4.7.
  - Figure 4 covers total commits only. No event study by contribution type is shown for the cross-language design.
  - Figure 5 (temporal controls, 95% intervals) shows some upward drift before the launch for commits without a new function and for maintenance.
  - Figure B1 (Rust against Haskell) shows no comparable drift.
- **What the repository says:** "prior trends are shown in figures, and lead coefficients are not tabulated". The implementation record states that the figures were not rendered.
- **Why it matters:** The volume result rests on parallel trends. A steady pre-launch rise, tested at 99%, could account for part of the estimated effect, and the brief presents the check as unproblematic.
- **Replacement for lines 307–314:** "- Confounding: Major concern. Exposure is assigned by language, and use of Copilot is not observed. The design assumes that, without Copilot, Python and R packages (or the two eras of Python) would have moved alike. Lead coefficients are not tabulated. In the cross-language event study (Figure 4, total commits only, 99% intervals) the pre-launch point estimates rise steadily from about −3.5 eight quarters before the launch to 0 at the reference quarter, with every interval including zero. No event study by contribution type is shown for this design. The temporal-control event studies (Figure 5, 95% intervals) show some upward drift before the launch for commits without a new function and for maintenance; the Rust and Haskell event study (Figure B1) shows none. That R contributors lacked comparable assistance is stated by the authors without a cited source. Three designs with different assumptions give estimates of the same sign, which limits this concern and does not remove it."
- **Also:** line 57 should list Figures 4, 5 and B1 as read, and the implementation record should be updated to match.

**M4 (P-2024-05): measurement validity should be `Major concern`, which makes four major concerns.**
- **Location:** brief lines 315–320 and 335–337; implementation record lines 131–136.
- **What the paper says:**
  - Appendix D.1: "Check if the line contains the substring “def” (including the space)"; "Count as a function if this substring is found". §3.3.1: "we classify a commit as a substantive contribution only if there is a positive net addition of functions across all files in the commit". No check of this rule is reported.
  - By construction, a commit that adds test functions (`def test_…`) or extracts a helper is "substantive", and a rewrite of a function body is "incremental".
  - Table C1: GPT-4o "79.50%" agreement, kappa "0.72", on "200 Python commit comments and 200 R commit comments" over five categories. Agreement on the two categories actually used, and on Rust and Haskell messages (which the same classifier labels), is not reported.
- **What the repository says:** `Minor concern`, on the ground that "one of the two classifications is benchmarked". The author flagged this as a call for the reviewer.
- **Why it matters:** The composition claim, the paper's main claim, rests on these proxies. Under the rubric, an unvalidated measure of the claimed construct is a major concern. The derived strength stays `Weak` either way.
- **Replacement for lines 315–320:** "- Measurement validity: Major concern. Commit counts come from the GitHub API. The paper's construct, the cognitive demand of a contribution, is represented by two proxies. The function rule (a substring such as "def " in an added line, net of removed definitions; Appendix D) has no reported check; by construction it counts a commit that adds test functions or extracts a helper as substantive and a rewrite of an existing function as incremental. The message classifier agrees with human annotators on 79.5% of 400 Python and R messages over five categories (kappa 0.72); its agreement on the two categories used, and on Rust and Haskell messages, is not reported. Whether commits by automated accounts were removed is not stated."
- **Lines 336–337:** replace with "quasi-experimental; four major concerns (selection, confounding, measurement, transparency)". Change decision 6 of the implementation record to match.

## Non-material findings

**N1 (P-2025-20): wrong locator for one quotation.** Brief lines 76–80. The quotation "The resulting measure captures variation…" is in §1 (p. 4, k22.txt line 105), not §3.3.1. Fix: "Quote (§1): …".

**N2 (P-2025-20): the entry increase does not grow beyond partial exposure.** Brief lines 97–102 omit that, in Figure 1's bottom panel (full against partial exposure), the post-treatment estimates are below zero with intervals including zero (§4.1.1: "close to zero in the bottom panel"). Add: "In the event study (Figure 1), fully exposed categories show no further increase over partially exposed ones after treatment, so the entry increase does not grow beyond partial exposure."

**N3 (P-2025-20): the authors do give a reason for restricting financing to survivors.** Lines 197–199 say the main text "does not discuss this". The authors justify the restriction in footnotes 3 and 11 ("this likelihood is close to zero among ventures that failed within a year"). Replace the clause with: "the authors justify the restriction by the near absence of financing among ventures that did not survive (footnotes 3 and 11), but do not discuss the selection it introduces."

**N4 (P-2025-20): the exposure scores assume later tools.** The scoring prompt, which the brief did not read (Appendix Table A1, p. 4 of the appendix), instructs: "Assume modern AI tools (2024-2025 capabilities)." It was developed with Claude Opus 4.5 and run with Claude Sonnet 4 (§3.3.1). Add to the measurement item: "The scoring prompt tells the model to assume 2024 to 2025 tool capabilities, so exposure is scored against tools later than those available at the 2022Q4 start." The item is already `Major concern`.

**N5 (P-2025-20): the moderation estimates roughly offset gaps that existed before treatment.** In Table 6, Expo. Partial × Sftw. Expr. is −0.055 (0.028) and the post-period triple interaction is +0.069. In Table 8, Expo. Partial/Full × Sftw. Expr. are −0.092 (0.038) and −0.087 (0.037), against triples of +0.095 and +0.098. I would add to the "Repository interpretation" section: "In Tables 6 and 8 the moderation estimates are close in size and opposite in sign to pre-period differences: before 2022Q4, ventures with a software-experienced founder in exposed categories survived less and raised less than such ventures in minimally exposed categories. The moderation can be read as the closing of a pre-existing gap as well as a new advantage." This is my reading and should be labelled as the repository's.

**N6 (P-2024-05): "shown for Python against R" holds firmly for the function classification only.** The same phrase appears in brief lines 251–253 and 287–288, `evidence/primary/README.md` line 71, `REFERENCES.md` line 311 and `CHANGELOG.md` line 6.
- By script (95% intervals; z computed as if the two estimates were independent):
  - Function classification: 0.397 [0.334, 0.460] against 0.186 [0.145, 0.227]; z ≈ 5.5. The intervals do not overlap.
  - Message classification: 0.259 [0.208, 0.310] against 0.191 [0.148, 0.234]; z ≈ 2.0. The intervals overlap, and no test is reported.
- Replace the brief sentence with: "On this reading the proportional shift towards incremental work is clear for Python against R under the function classification (0.397 against 0.186; the 95% intervals do not overlap), is in the same direction but untested under the message classification (0.259 against 0.191; the intervals overlap), and is not established for Rust against Haskell."
- Shorten accordingly on the other surfaces: "shown for Python against R by the function classification".

**N7 (P-2024-05): "about five times as frequent" holds for Python and R only.** Lines 242–244. By script, the ratio is 13.40/2.51 = 5.3 for Python and R, and 6.56/2.34 = 2.8 for Rust and Haskell. Replace with: "Commits that add no function are about five times as frequent as commits that add one for Python and R, and about three times for Rust and Haskell (pooled means, Tables A1 and B1)".

**N8 (P-2024-05): the dependence note on P-2025-03 overstates separation.** Lines 43–48 say "The two papers use different repositories". This was not verified. According to its registered brief, P-2025-03 uses Microsoft-owned repositories (including Python) and the same 2021 Copilot language-support event. Replace with: "It uses the same kind of comparison and the same event as P-2025-03 (Xu et al.), registered here: GitHub Copilot's 2021 language support. The samples are drawn differently (the most popular Python packages and CRAN here; Microsoft-owned repositories there), and whether they overlap was not checked. A language-specific change at the same time would bias both alike. This paper does not cite that one."

**N9 (P-2024-05): the end of the period may include ChatGPT's release.** Line 79 says "The period ends before ChatGPT's release." §1 and §6.3 give December 2022 as the end, which includes 30 November 2022; §3.2 gives October 2022. Replace with: "The period is meant to end at ChatGPT's release; with the December 2022 end given in §1 and §6.3 the last quarter would include it."

**N10 (P-2024-05): the registry row generalises the significance test and rounds one figure inconsistently.** `evidence/SOURCES.md` line 95.
- "the rise in counts is significantly larger for the routine type" holds only for the two-way fixed-effects triple differences (Tables A2, A3, B15, B17). Replace with "larger for the routine type, significantly so in the two-way fixed-effects triple-difference tests for both language pairs (not tested for the synthetic estimator or the within-Python design)".
- "39.6%" should be "39.55%": the paper prints 39.55%, and 6.816/17.235 = 39.548% by script.

**N11 (P-2024-05): a limiting result for low-activity packages is missing.** Lines 151–155 give only the two-way fixed-effects estimates for low-activity Python packages. The balanced-panel estimates are not significant: 0.093 (0.063) for function-adding commits and 0.086 (0.072) for code development (Table 6, columns 2 and 6). Add them.

**N12 (synchronization): the P-2026-23 brief is now stale.** `evidence/primary/2026-kim-generative-ai-solo-entrepreneurship.md` lines 38–41 still say "K22 is another accepted candidate, not yet registered." Replace with "K22 is registered as P-2025-20 (#147 batch 12)."

## Checks performed

**Quotations.** I extracted every double-quoted string from both brief bodies with a script (`/tmp/rev12/scripts/quotes.py`; NFKC normalisation, de-hyphenation and whitespace collapse) and matched each against the layout, flow and abstract texts.
- All paper quotations were found: 15 in K22 and 34 in K49.
- Unmatched strings, none of them quotations from the papers: "Accept for Flow A" (register wording), "Corrections required" (placeholder) and "Founder Expertise" (a search term from the v1 title).
- I checked locators by line position; the only error is N1.

**Numbers.** I re-read every table value in both briefs, the registry rows, the index lines, the bibliography and the changelog against the tables; all match, apart from the rounding in N10. Script output from `/tmp/rev12/scripts/nums.py`:

```text
K22: exp(.205)-1 22.8; .035/.424 8.3; .058/.424 13.7; .031/.424 7.3; .051/.424 12.0; .051/.343 14.9
14042/33155 42.4; 33155/41487 79.9; splits 33146, 14014
surv 2021/2023 0.52, 2021/2024 0.50, z2021 1.21; share 2021/2023 0.54, z 1.42
95% CI Sftw=0 financing: partial -0.045..0.033; full -0.015..0.059; A5 col6 full 0.005..0.071
K49: 0.800+6.016=6.816; 1.879+3.704=5.583; 1.472+2.299=3.771; 3.045 (44.7%)
6.816/17.235 39.55; 5.496 31.89; 4.894 28.40; 4.638/17.097 27.13; 4.328 25.31; 3.431 20.07
exp: .186 20.44; .397 48.74; .191 21.05; .259 29.56; .094 9.86; .099 10.41; .093 9.75; .114 12.08
1652; 29050/2374 12.24; 24739/13 1903.0
ratios 84.2 88.3 73.7 66.3 66.6 61.0 64.9 57.0; nofunc/func PyR 5.34, RH 2.80
log diffs (z computed as if independent): PyR func 0.211 z 5.51; PyR msg 0.068 z 2.00; RH func 0.005 z 0.16; RH msg 0.021 z 0.76
high activity totals 1.178 9.857 2.596 3.768; releases 10.04 10.68 12.82
Fig 4 (values read off the rendered figure, approximate): pre slope 0.507/quarter; extrapolated mean over q0-4 1.1 vs post mean 4.72
```

**Version, access and IDs.**
- arXiv submission histories match the briefs: K22 v1 9 Nov 2025, v3 8 Sep 2026, PDF dated 10 Sep 2026; K49 v1 12 Sep 2024, v2 13 May 2025, v3 10 Jun 2025, v4 24 May 2026.
- Page counts and sha256 prefixes match the implementation record.
- The ID years follow first submission and are not duplicated in `SOURCES.md`.
- Affiliations are correct; the register's "London Business School" for K22 is rightly corrected to Copenhagen Business School.
- K22 cites P-2026-01 (Demirer et al.) and does not cite P-2026-23 (it cites only "Kim and Koning"), as the brief says. The K22 dependence on P-2026-23 is stated correctly; see N12 for the stale note on the other side.

**Repository readings I tested.**
- K49, "the difference is tested on counts only": correct. Tables A2, A3, B15 and B17 are count triple differences with two-way fixed effects only. B14, B16 and B18 are pooled per-type estimates with no difference test. No test on the logarithmic models is reported anywhere.
- K49, "the logarithmic models are the proportional evidence": fair.
- K49, "shown for Python against R / not established for Rust against Haskell": holds for the function classification; needs the qualification in N6 for the message classification.
- K49, the other observations are correct: no source is cited for footnote 2; no balance table or matched-sample flow is reported; removal of automated commits is not stated (bot-triggered messages go to category 4 of the classifier only); the three internal inconsistencies are confirmed.
- K22: no human validation of the exposure scores is reported (Appendix B.4 validates the embeddings, not the scores) — correct. No data, code or conflict statement — correct. The prior-trend reading needs M1. The conditioning-on-survival reading needs N3.

**Hypothesis cards.** I checked the directions against the INT-1, ALT-3, ALT-4, ALT-5, DEBT-1 and HUM-1 texts. Neither source measures justification, the incentive practice, effort or value. `Cannot distinguish (indirect; weak)` for INT-1 and ALT-3 and `Context` for the others are appropriate. No direction depends on reading nonsignificance as equivalence.

**Strength checklist, P-2025-20.**

| Item | Brief | Reviewer |
| --- | --- | --- |
| Design | quasi-experimental | agree |
| Selection | Major | agree |
| Confounding | Major | agree; prior-trend evidence weaker than stated (M1) |
| Measurement | Major | agree (N4 adds a reason) |
| Precision | Minor | agree |
| Conflict of interest | No concern (open question for maintainer) | noted, not counted |
| Transparency | Major | agree |
| Count | 4 major | correct; derived strength `Weak` for every card |

**Strength checklist, P-2024-05.**

| Item | Brief | Reviewer |
| --- | --- | --- |
| Design | quasi-experimental | agree |
| Selection | Major | agree |
| Confounding | Major | agree; description incomplete (M3) |
| Measurement | Minor | **Major** (M4) |
| Precision | Minor | agree |
| Conflict of interest | No concern (open question for maintainer) | noted, not counted |
| Transparency | Major | agree |
| Count | 3 major | **4 major**; derived strength `Weak` either way |

**Repository uses.** Neither source has any use beyond `REFERENCES.md`, so I checked every surface in full: both registry rows, both index lines, both bibliography entries, the changelog entry, the work record and the implementation record. No sample was needed.

**Repository commands** (run in `/tmp/rev12/wt` at `ff4a64c`):
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "Repository Intelligence context is fresh."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 54d39ae --head HEAD`: "Repository Gate passed." (exit 0)
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 255 tests, OK.
- `git status` was clean afterwards.

## What I did not check

- K22 v1 and v2, and K49 v1 to v3, including the register's v1 figures for K22.
- The K49 copy outside arXiv.
- The originals of P-2025-03 and P-2026-23. I did not check whether the K49 package sample overlaps the Xu et al. repositories.
- K22 Figures A1–A2, and K49 Figures 6, A1–A3 and B3–B8 beyond the captions. I glanced at the Figure 7, 8 and B2 renders but did not check their values.
- The values I read off Figure 4 are approximate; I extracted no data from the plot.
- The references lists of either paper.
- The RI `build` command (I ran only `verify`).
- Funding and conflicts beyond the papers' own acknowledgements.
- Whether the 50-visit survival result holds at a threshold of zero (footnote 8 asserts robustness; no table was found).
