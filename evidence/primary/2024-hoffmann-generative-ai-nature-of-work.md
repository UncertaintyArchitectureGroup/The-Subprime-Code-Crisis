+++
source_ids = ["P-2024-07"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Hoffmann, Boysel, Nagle, Peng and Xu: shares of coding and project-management activity among top open-source maintainers at GitHub's eligibility threshold for free Copilot access (2022 to 2024)

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: not possible: SSRN refuses automated requests, so the abstract page was not reopened; the version read is the PDF the maintainer supplied on 2026-12-16 (SHA-256 prefix `d303f0132f13bb24`).
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-16, #147 C2 intake batch 14

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K62, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of the third
independent review ([record](../../governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-review-3.md)); reviews 1 and 2 returned
`Corrections required`. See the
[batch 14 implementation record](../../governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-implementation.md).

Each finding below carries a locator and, where possible, a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are the paper's printed page numbers; the PDF page is the printed
page plus three.

## Citation, version and access

Manuel Hoffmann, Sam Boysel and Frank Nagle (Harvard Business School, Harvard
University), Sida Peng (Microsoft Corporation) and Kevin Xu (GitHub Inc.).
*Generative AI and the Nature of Work*. Harvard Business School Working Paper
25-021, "This version: April 18, 2025" (title page); the copyright line reads
"Copyright © 2024 and 2025". Obtained from SSRN,
[doi.org/10.2139/ssrn.5007084](https://doi.org/10.2139/ssrn.5007084). No
journal, acceptance or peer review is stated. The cover says "Working papers
are in draft form."

Version note. SSRN blocks automated access, so the maintainer supplied the PDF
on 2026-12-16. The file has 75 pages, a PDF creation date of 23 April 2025
and sha256 prefix `d303f0132f13bb24`. The C2 Candidate Register screened K62
only from an MIT IDE research brief (version 2, 2025) and records the SSRN
paper as first posted on 1 November 2024, with a CESifo Working Paper 11479 as
another copy. Only the 18 April 2025 Harvard Business School version in this
file was read. Nothing below describes the November 2024 posting, the CESifo
version or the research brief, and the figures in the candidate record were
not checked against them. The text read does not print an SSRN posting date or
a CESifo working-paper number (CESifo appears only as a 2024 conference in the
acknowledgement). Whether SSRN now serves a later revision was not checked.

Dependence note. The paper's data come from GitHub and are not shared with a
registered source as far as the text states. Shared people and settings:

- Sida Peng is an author of P-2023-01 (Peng, Kalliamvakou, Cihon and Demirer),
  registered here, which this paper cites. The acknowledgement thanks Peter
  Cihon of GitHub, a co-author of P-2023-01.
- The acknowledgements of P-2024-06 (Asam and Heller), registered here,
  thank Manuel Hoffmann and Frank Nagle, the names of two of this paper's
  authors, for comments and discussions. The text of neither paper indicates
  shared data.
- P-2026-16 (Boysel and Lai, Linux Foundation Research), registered here, has
  an author of the same name, Sam Boysel, with a Linux Foundation affiliation
  there. That source is a survey, not these data.
- The tool and platform are the same as in P-2024-05 (Yeverechyahu et al.),
  P-2025-03 (Xu et al.) and P-2025-21 (Ye), all registered here: GitHub
  Copilot and public GitHub activity. The exposure differs. Here it is an
  individual's eligibility for free access at a ranking threshold, with
  GitHub's own records of use; in those three it is the programming language
  of a package, project or developer. This paper cites P-2024-05 and not the
  other two. Whether the developer populations overlap was not checked.
- The paper cites Cui et al. (2024), co-authored by Peng with Demirer and
  Musolff, who are authors of P-2026-01; Cui et al. is not registered here.

**P-2024-07; primary empirical research; regression discontinuity at the
eligibility threshold of GitHub's free-access programme for top open-source
maintainers, estimated as intent-to-treat.** Read on 2026-12-16: the PDF and
its `pdftotext` conversions in both modes. Read in full: abstract, sections 1
to 7 with footnotes, Tables 1 to 4, Appendix Tables A1 to A9 and C1 to C8.
Appendix C (the economic model) was read for its statements; the derivations
were not checked. Figures 1, 2, 3, 4, 5, 6, A2, A3, C1, C2, C3 and C4 were
rendered and read. Figure A1 (an example of a code completion) was not read.
No replication material is linked.

## Research question, design and population

Question (abstract): "How do individuals, especially those in the knowledge
economy, adjust how they work when they start using AI?" Section 1 states six
hypotheses: core work rises as a share of all tasks (H1a); the change in
managerial tasks is ambiguous (H1b); the change is driven by more independent
and less collaborative work (H2) and by more exploration and less
exploitation (H3); lower-ability workers respond more (H4a, H4b).

- **Treatment (§2.2, §4, Figure 1).** GitHub gives free Copilot access for one
  year to maintainers ("collaborators") of repositories ranked below a
  threshold in an internal ranking. Quote: "GitHub creates an internal ranking
  for OSS repositories based on criteria that remains unknown to the wider
  public." Others could use a 60-day free trial (30 days from 3 April 2023)
  and then pay $10 a month; students had free access; business licences
  started on 14 February 2023. The paper estimates the effect of eligibility
  (intent-to-treat), not of use. Developers learn their status only when they
  apply, and GitHub did not advertise it.
- **Running variable (§4).** A developer's best (cumulative minimum) rank
  across the repositories they maintain, updated weekly. The threshold is
  normalised to zero "so as not to publicly disclose program details"; the
  bandwidth is 100 ranks on each side, with a linear fit on each side
  (Equations 1 and 2).
- **Use (§3, footnote 14).** Measured from GitHub's records: "AI usage is
  measured directly when a developer uses GitHub Copilot as a plugin". Quote
  (§3): "Developer activity is publicly available while Copilot AI usage and
  eligibility for complimentary access are proprietary to GitHub."
- **Sample (§1, §3, Tables A2, A3, A5).** Active maintainers of ranked
  repositories, excluding "any developers who had Copilot experience during
  the technical preview". The introduction gives "a panel of 187,489 distinct
  developers observed weekly from June 2022 through June 2023". Table A2 gives
  50,032 developers and 2,422,916 developer-weeks from July 2022 to July 2023;
  Table A3 gives 5,521 developers and 215,169 observations within the
  bandwidth; Table A5 gives 55,496 developers and 5,381,132 observations from
  July 2022 to July 2024. The main regressions report N = 269,546 (Table 2).
- **Outcomes (§3, Table A1, footnote 15).** Weekly counts of public GitHub
  events. Coding is creating a repository, forking, opening a pull request and
  pushing. Project management is issue events (assigning, closing, labelling,
  merging, reopening, subscribing, requesting review), creating project boards
  and reviewing pull requests. The outcome is a cumulative share: the
  cumulative count of a category over the cumulative count of all activity.
  The start of the cumulation is not stated. Other events (comments,
  reactions, stars) form a residual (Table C5). Mechanism outcomes: cumulative
  exposure to repositories the developer had not engaged with before and
  revisits to earlier ones (in logs), distinct programming languages, a
  salary-weighted language measure and the cumulative mean number of distinct
  collaborators. Quality proxies: centrality, achievements and pull request
  acceptance rate for developers; critical CVEs, continuous integration and
  dependency scanning for repositories.
- **Uncertainty.** The tables and the figures that show estimates state robust
  standard errors. Clustering by developer is not stated in the text read.
- **Robustness (§5.2, Appendix B).** Quadratic fits, other bandwidths and
  kernels, bandwidths chosen by the Calonico, Cattaneo and Farrell method,
  absolute counts, winsorisation, controls (account age, achievements,
  followers, centrality), propensity-score matching (Table C7), a
  difference-in-discontinuities design and a separate student design (Table
  C8).
- **Not measured.** The code written; how Copilot was used; activity in private
  repositories; time or effort; correctness or quality of code beyond the
  proxies above; why a repository was started or joined, or what it was worth.

## Directly observed findings

- **Eligibility raises measured use of Copilot (first stage).** Locator: §5.1,
  Table 1, Figure 2. Coefficients on eligibility: total days of use 6.896
  (standard error 1.574) on a baseline of 2.146 (321.3%); ever used 0.061
  (0.023, marked p < 0.01) on 0.100 (61.0%); days per week 0.125 (0.008);
  exposure share 0.018 (0.001). N is 4,268 developers in the cross-section and
  215,169 in the panel. The printed F values are 18.0, 17.8, 435.7 and 557.5.
  Quote: "16 percent of developers used Copilot at least once". The text gives
  "6.14 percentage points (61.2% relative to the baseline)" where Table 1
  prints 0.061 and 61.0. Within the bandwidth the mean of "AI Ever Used" is
  0.13 (Table A3). In the rendered Figure 2, binned means lie between about
  3 and 12 days left of the threshold and between about 0 and 7 days right of
  it, and the fitted lines meet the threshold at about 8 and 2 days. With a
  quadratic fit (Figure C2) the printed estimate is 11.1324 (2.2911). Values
  read off figures are approximate.
- **Higher share of coding and lower share of project management among
  eligible maintainers (favourable to the authors' hypotheses; significant as
  reported).** Locator: §5.2, Table 2. Quote: "coding activities as a
  percentage of all activity increase by 5.4 percentage points (12.4% relative
  to the baseline) while project management as a percentage of all activity
  drops by 10 percentage points (24.9% relative to the baseline)". Coding
  0.054 (0.002) on 0.434; with controls 0.041 (0.002), 9.0%. Project
  management −0.100 (0.002) on 0.402; with controls −0.089 (0.002), −20.1%.
  N 269,546 and 248,032; all marked p < 0.001.
- **The plotted discontinuity is smaller than the printed estimate.** Locator:
  Figure 3 (rendered and read). The binned means scatter widely on both sides
  (coding about 0.39 to 0.51). The fitted lines meet the threshold at about
  0.47 and 0.44 for coding, a gap of about 0.03, and at about 0.31 and 0.345
  for project management, a gap of about −0.035. The figure prints 0.0537
  (0.002) and −0.1002 (0.0017). The fitted line for ineligible developers at
  the threshold (about 0.345) is also below the project-management baseline in
  Table 2 (0.402). The paper does not explain either difference. Values read
  off the figure are approximate.
- **Over two years the effects rise, peak in the third quarter and then
  shrink; no quarter before general access is shown.** Locator: §5.2, Figure 4
  (rendered and read), two-year panel to June 2024. Coding, relative to the
  baseline, in quarters 1 to 8 after general access: about +2.5%, +8%,
  +11.5%, +9%, +6.5%, +2.5%, +2.5% and +4%. Project management: about −8%,
  −24%, −27%, −23%, −19.5%, −9%, −9.5% and −8%. The intervals are very narrow.
  Quote: "stabilize around 2.5 percent for coding and 8 percent for project
  management." The text gives the third-quarter peak as "up to 10% and 27% in
  absolute terms"; the figure reads about 11.5% for coding. The figure starts at quarter 1 after general access, so it
  shows nothing about the period before. Values read off the figure are
  approximate.
- **The sign holds across the robustness checks; the size varies by a factor
  of more than two.** Locator: §5.2, Tables C2 to C8, Figures C3 and C4. Kernels: coding
  0.052 to 0.054, project management −0.100 to −0.110 (Table C2). Bandwidths
  chosen by the optimal methods (Table C3): coding 0.043 at ±47 ranks and
  0.023 at ±35 (9.4% and 5.2%); project management −0.100 at ±51 and −0.051 at
  ±38 (−28.2% and −15.0%). Winsorisation at 1%, 5% and 10%: coding 0.058 (12.1%), 0.044 (9.2%) and
  0.022 (4.6%); project management −0.112 (−31.2%), −0.089 (−25.6%) and
  −0.070 (−20.8%) (Table C6). Matching: 0.038 and 0.042 with controls; −0.099 and
  −0.083 (Table C7). Difference-in-discontinuities, comparing a year before
  and a year after general access for developers ranked below zero in its
  first week against developers never eligible in the first year: coding 0.032
  (6.5%) and 0.030; project management −0.033 (−14.5%) and −0.036 (Table C8,
  Panel A). In the rendered Figure C4, with a linear fit, coding is about
  0.045, 0.047, 0.027, 0.036 and 0.029 at 75%, 85%, 100%, 115% and 125% of the
  bandwidth, and project management about −0.117, −0.134, −0.114, −0.100 and
  −0.090; with a quadratic fit, coding is about 0.025, 0.033, 0.062, 0.042 and
  0.050 and project management about −0.076, −0.080, −0.115, −0.132 and
  −0.142. All intervals exclude zero. At the main bandwidth with a linear fit,
  Figure C4 shows about 0.027 for coding, about half of the 0.054 in Table 2.
  Figure C3 (quadratic) prints 0.0508 (0.0031) and −0.1143 (0.0026). Figure
  C4 at 100% of the bandwidth reads about −0.114 for project management with
  a linear fit and about 0.062 for coding with a quadratic fit, against
  −0.100 (Table 2) and 0.0508 (Figure C3); the paper does not reconcile
  these. Values
  read off figures are approximate. Quote: "the results are robust to
  different bandwidth selections and functional forms".
- **Students eligible for free access show smaller shifts in the same
  direction.**
  Locator: Table C8, Panel B; 23,551,792 observations, maintainers excluded.
  Coding is printed as 0.0010 (0.001) with a relative effect of 1.7%, and 0.010
  (0.000) with controls (1.5%); project management −0.013 (−5.0%) and −0.015
  (−8.9%). The first coding coefficient does not match its relative effect
  (see Derived calculations).
- **Counts as well as shares.** Locator: Tables C4 and C5. In absolute
  measures coding changes by 94.377 (22.772) and project management by
  −68.497 (10.761); the unit is not stated. The residual share rises by 0.056
  (0.002) on 0.168: comments −0.014, reactions 0.018, starring 0.045,
  unstarring 0.006.
- **Firm-affiliated developers show shifts of similar size.** Locator: §5.2,
  Table A6. Developers whose commits use a company email address: coding 0.068
  (0.005), project management −0.095 (0.004), N 28,721; others 0.059 and
  −0.118, N 240,825. Both coding estimates are larger than the pooled 0.054,
  which the paper does not discuss. Quote: "suggesting that our core results
  have plausible external validity and likely hold within firms."
- **The coding rise is in pushes; opening pull requests and reviewing other
  people's pull requests fall as shares.** Locator: §5.3, Figure 5 (rendered
  and read). Pushes about +0.066, creating repositories about +0.009, forks
  about −0.002, opening pull requests about −0.012. Requesting review about
  −0.050, subscribing to issues about −0.044, reviewing pull requests about
  −0.028, assignment about −0.010; closing and merging issues about +0.009 and
  +0.008; the rest near zero. Quote: "Copilot slightly reduces forking and the
  creation of pull requests." Values read off the figure are approximate.
- **Fewer distinct collaborators.** Locator: §5.3, Table A8, Figure A3. The
  cumulative mean number of distinct collaborators changes by −17.251 (0.346)
  on 21.759, and by −14.697 (0.351) on 29.947 with controls (−79.3% and −49.1%).
  Quote: "eligible developers work in repositories with 17 fewer peers
  relative to a baseline of 22 (79.3% lower)." In the rendered Figure A3 the
  falls are largest for issue subscriptions (about −26.5) and assignments
  (about −22); creating project boards rises (about +6). Approximate.
- **More exposure to repositories and languages new to the developer.**
  Locator: §5.4, Table 3. New repositories (log of cumulative exposure): 0.484
  (0.010), given as 62.3%; with controls 0.367, 44.3%. Revisits to earlier
  repositories: −0.087 (−9.1%) and −0.114 (−12.0%). Distinct languages: 1.753
  (0.075) on 9.245 (19.0%), and 1.152 on 5.127 with controls (22.5%); the
  text gives "21.8% relative to the baseline". Salary-weighted languages:
  0.014 (1.4%), which the text states as $1,683 on a baseline of $119,371.
  Quote: "Copliot eligible developers engage with an additional 15 new
  repositories on average relative to ineligible peers." A "new repository"
  is any repository the developer had not engaged with before, not only one
  the developer created.
- **Larger shifts for developers below the median of four proxies the paper
  calls ability.** Locator: §5.5, Table 4, Figure 6. Coding, below against
  above the median: centrality 0.061 and 0.021; achievements 0.082 and 0.046;
  followers 0.098 and 0.043; account age 0.112 and 0.025. Project management:
  −0.142 and −0.054; −0.149 and −0.084; −0.154 and −0.061; −0.160 and −0.067.
  No test of the difference is reported; in Figure 6 the intervals of the two
  groups do not overlap.
- **Quality proxies move in the favourable direction or are not
  significant.** Locator: §5.2, Table A7. Pull request acceptance rate 0.036
  (0.002) on 0.765 (4.7%), and 0.014 (0.002) on 0.718 with controls (1.9%).
  Critical CVEs (repository level) −1.060 (0.305) on 7.801 (−13.6%), and −1.405
  (0.363) on 4.218 with controls (−33.9%). Continuous integration 0.038
  (0.010), and 0.021 (0.011) with controls, marked p < 0.001. Dependency
  scanning 0.029 (0.010), and −0.005 (0.010) with controls, which is not
  statistically distinguishable from zero (not an equivalence test).
  Centrality 0.076 and achievements 1.824 also rise. Quote: "we find that the
  frequency of critical vulnerabilities is 33.9% lower for Copilot-eligible
  repositories". The text read does not define the CVE measure, its time window,
  or whether it counts the repository's own code or its dependencies.
- **Checks of the design.** Locator: §4, Table C1, Figures A2 and C1. The
  density test gives −477.607 (417.169) over 201 ranks, not significant; that
  is not a demonstration of no manipulation. In the rendered Figure A2 (eight
  bins of 25 ranks) the share per bin is about 0.095 to 0.13 on the eligible
  side and about 0.11 to 0.18 on the other, about 0.095 just below zero and
  0.11 just above (approximate). Covariates at the threshold (Figure C1):
  centrality 0.0174 (0.0232), followers 0.0068 (0.1815), achievements 0.0425
  (0.4307), account age −2.2747 (35.7684), none significant; they are
  measured from January 2021 to June 2023, partly after general access. Not
  significant here means not distinguishable from zero with these standard
  errors; it is not an equivalence test. No
  discontinuity in the outcomes before general access is reported in the text
  read.
- **Much Copilot use falls in weeks without public activity.** Locator: §6.
  Quote: "45.5% of Copilot usage happens in weeks where no public (OSS) work
  activity is observed".

## Derived calculations

Recomputed by script (repository computations; the paper's inputs).

- Relative effects: 0.054 / 0.434 = 12.4% and −0.100 / 0.402 = −24.9%, as
  printed. Approximate 95% interval for coding, 0.054 ± 1.96 × 0.002 = 0.050
  to 0.058, on the paper's standard errors.
- Shares should sum to one, so the changes in coding, project management and
  the residual should sum to zero: 0.054 − 0.100 + 0.056 = +0.010 (Tables 2
  and C5); the baselines sum to 0.434 + 0.402 + 0.168 = 1.004.
- Intent-to-treat divided by the first stage on ever use (Wald ratio,
  indicative: the first stage is a cross-section, the outcomes a panel): 0.054
  / 0.061 = 0.89 for the coding share and −0.100 / 0.061 = −1.64 for the
  project-management share. A fall of 1.64 is impossible for any share. A rise of 0.89 exceeds the
  available headroom if the baseline of the developers moved to use equals
  the baseline of 0.434 printed in Table 2 (1 − 0.434 = 0.566); it is possible only if
  their baseline is about 0.115 or lower. If eligibility acted only through measured
  use, it could not produce the printed intent-to-treat effects. The paper
  reports no scaled estimate in a table.
- F values: (6.896 / 1.574)² = 19.2 against a printed 18.0; (0.061 / 0.023)² =
  7.0 against a printed 17.8 (6.6 to 7.5 allowing for rounding); (0.125 /
  0.008)² = 244 against 435.7; (0.018 / 0.001)² = 324 against 557.5. The paper
  does not say which F statistic it prints. The same assignment gives F of
  about 18 with one row per developer and above 400 with one row per
  developer-week.
- Table 3: exp(0.484) − 1 = 62.3% and exp(0.367) − 1 = 44.3%, as printed;
  exp(−0.087) − 1 = −8.3% and exp(−0.114) − 1 = −10.8%, where the paper prints
  −9.1% and −12.0% (which equal −(exp(0.087) − 1) and −(exp(0.114) − 1)).
  exp(3.097 + 0.484) − exp(3.097) = 13.8 additional repositories at the
  baseline, against the text's "15"; the paper does not show its calculation.
  1.753 / 9.245 = 19.0% and 1.152 / 5.127 = 22.5%; the text's 21.8% matches
  neither. 1,683 / 119,371 = 1.41%.
- Table A7: −1.060 / 7.801 = −13.6% as printed; −1.405 / 4.218 = −33.3%
  against a printed −33.9%. For continuous integration with controls, 0.021 /
  0.011 = 1.9, about p = 0.06 two-sided, against the printed mark p < 0.001.
- Table A8: −17.251 / 21.759 = −79.3% and −14.697 / 29.947 = −49.1%, as
  printed.
- Table C8, Panel B: 0.0010 / 0.563 = 0.18%, against the printed 1.7%; 0.010 /
  0.563 = 1.8%, so the coefficient is probably 0.010 as printed with controls.
- Figure 4 (values read off the figure): the coding estimates for quarters 1
  to 4 average about (2.5 + 8 + 11.5 + 9) / 4 = 7.75%, below the 12.4% for
  the first year in Table 2; for project management about −20.5% against
  −24.9%. The two come from different panels (two-year and one-year).
- Difference-in-discontinuities against the main estimate: 0.054 − 0.032 =
  0.022 and −0.100 − (−0.033) = −0.067. If the two samples were comparable,
  these would be the gaps at the threshold before general access. They are
  not the same samples (Table C8 note), so these differences are indicative
  only.
- Optimal bandwidth estimates as a share of the main estimate: 0.023 / 0.054 =
  43% for coding and −0.051 / −0.100 = 51% for project management (coverage
  error rate bandwidths).

## Source-author interpretation

Abstract (verbatim): "We find that having access to Copilot induces such
individuals to shift task allocation towards their core work of coding
activities and away from non-core project management activities. We identify
two underlying mechanisms driving this shift - an increase in independent
rather than collaborative work, and an increase in exploration activities
rather than exploitation."

The authors read the project-management decline as help-seeking that is no
longer needed (§5.2): Copilot answers questions that would otherwise go to the
issue board, so that developers ask other people for help less often. They
read Figure 5 as working around "collaboration frictions" (§5.3), and Table 3 as "credible evidence for Hypothesis 3" on exploration
(§5.4). They describe the results as causal ("This indicates that overall
coding activity is increasing due to the availability of Copilot") and the
design as one that "in practice can be interpreted as a localized randomized
control trial" (§4). They state that eligibility is the only change at the
threshold: "By construction, a change in access and, therefore, ultimately an
exogenous change in adoption of GitHub Copilot is the only policy intervention
operating on a developer as one crosses the ranking threshold of zero."

On generalisation and value (§6, §7): the firm-affiliated results suggest the
findings "likely hold within firms"; "the reduction in project management
suggests substantial scope for reductions in organizational hierarchies"; and a
back-of-the-envelope extrapolation of the salary-weighted language measure to
about 300,000 maintainers suggests "GitHub Copilot can improve the aggregate
value of labor market potential by roughly $468 million per year." On
complier effects (§5.2): "we additionally find that the effect for the
compliers is qualitatively the same as the ITT approach but with substantially
higher scaled up coefficients in absolute terms." No table of those estimates
appears in the text read.

## Repository interpretation

What is compared is eligibility for free Copilot, not use. Among maintainers
of open-source repositories ranked near GitHub's threshold, those just eligible
show, in the year after general access, a higher share of pushes and a lower
share of issue handling, review requests and pull request reviews in their
public GitHub events. Within the bandwidth the mean of ever use is 0.13, and
eligibility raised ever use by about 6 percentage points.

The size of the intent-to-treat estimates is hard to reconcile with that first
stage. Under the paper's own statement that eligibility changes nothing but
access, the coding share would have to rise by almost 0.9 and the
project-management share fall by more than its whole baseline for each
developer who used Copilot because of eligibility (Derived calculations). The authors offer reasons why measured
use understates use (business licences and Copilot Chat are not captured,
footnote 20). The pattern is also what an unmeasured difference between
developers on either side of the threshold would produce, for example in the
repositories that GitHub's undisclosed ranking places there. The paper reports
no test of the outcomes before general access at the threshold, and its
difference-in-discontinuities estimates, which do use the year before, are
about a third of the main project-management estimate and three fifths of the
coding one.

The printed estimates and the paper's own figures do not agree. In Figure 3
the fitted lines differ at the threshold by about half the printed coding
estimate and a third of the printed project-management estimate. Figure C4
shows about 0.027 for coding at the main bandwidth and specification, against
0.054 in Table 2. Across bandwidths and polynomials the coding estimate ranges
from about 0.02 to 0.06. The direction is stable; the magnitude is not
established.

The standard errors are described as robust, with no clustering stated, on
weekly observations of cumulative shares for about 5,500 developers. Weekly
cumulative shares of the same developer are strongly dependent by
construction, so the printed standard errors are likely too small; the jump in
the first-stage F statistic from about 18 per developer to above 400 per
developer-week fits that reading. This judgement is the repository's.

The outcomes are shares of event counts. A push, an issue label and a pull
request review each count as one event, so a share of events is not a share
of time or effort, and a falling share of project management can come from
more pushes as well as from less management. The absolute measure (Table C4)
also falls for project management, in an unstated unit. Reviewing pull
requests and requesting review are counted as project management, and their
shares fall (Figure 5), so part of what falls is review and coordination
work that maintainers do with and for others. Whether that work was then done by someone else, done faster, or left
undone is not observed.

"Exploration" is measured as contact with repositories and languages new to
the developer. It is not a count of projects started, and it says nothing
about whether the new work was worth doing. The paper's quality proxies
(pull request acceptance, critical CVEs, continuous integration) move in the
favourable direction or are not significant, but they are repository- or
developer-level counts of undefined scope over one year, not measures of the
correctness of AI-assisted code.

The coding-share result concerns the coding node (cluster C1) and the
collaboration and review results the review node. Routing them there is left
to the final verification of this intake; C1 matrices are not changed in
this PR.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| INT-1 | Cannot distinguish (indirect; weak) | The card predicts that cheaper implementation admits more weakly justified initiatives where selection rewards activity, with lower realised value per invested effort. The source's nearest observations are more contact with repositories and languages new to the developer (Table 3) and a small rise in the share of repository creation (Figure 5). Those are exposure counts, not admitted initiatives; justification, the selection practice, effort and value are not measured; open-source maintainers choose their own work; and the treatment is eligibility, with a first stage too small to carry the estimates through measured use alone. |
| ALT-3 | Cannot distinguish (indirect; weak) | The card says changed work scope, useful experiments or counting differences explain a gap between activity and output. The source shows that the mix of recorded events changes with eligibility (a higher share of pushes, lower shares of review requests, issue subscriptions, assignments and pull-request reviews, more new repositories), so event counts before and after do not count the same kind of work. It measures no output or usefulness against which a gap could be judged. |
| COD-1 | Cannot distinguish (indirect; weak) | The card compares candidate coding activity with correct, accepted, useful change. The source has a higher coding share and a higher pull request acceptance rate (0.036; 0.014 with controls), but the coding rise is in pushes, which do not pass through pull request acceptance, and the share of pull requests opened falls. Correctness and usefulness are not measured. |
| H0-A | Cannot distinguish (indirect; weak) | The card predicts that implementation gains exceed gains elsewhere in delivery. The shift towards coding events is what the authors' model predicts when coding becomes cheaper relative to other work, but no cost, time or capacity is measured, and the same shift fits a change in what developers prefer to do. |
| REV-1 | Context | Eligible maintainers spend a smaller share of their events on reviewing pull requests and requesting review (Figure 5) and interact with fewer distinct collaborators (Table A8). REV-1 concerns review demand from AI-assisted work against review capacity; the source measures neither demand, waits nor review quality, and here the tool goes to maintainers, who also review other people's pull requests. |
| HUM-1 | Context | Fewer distinct collaborators and fewer review interactions are compatible with less knowledge transfer, and also with less friction, as the authors read them. Understanding and collective ownership are not measured. |
| HUM-2 | Context | The authors motivate the study by overburdened maintainers. Hours, workload and exhaustion are not measured. |
| ALT-1 | Context | The quality proxies (pull request acceptance, fewer critical CVEs) are compatible with adequate capability when the tool is available. Their scope is undefined and they are not measures of delivered useful change. |
| ALT-2 | Context | The effects peak in the third quarter and shrink after the fourth (Figure 4), which the authors relate to the re-check of eligibility after one year; ineligible developers could also trial or buy the tool, or receive it from an employer from February 2023. That is a change in the contrast between groups, not an observed adaptation. |
| ALT-5 | Supports (for part of the headline magnitude; weak) | The card predicts that an apparent effect shrinks under a more credible comparison. In the paper's own tables the coding estimate is 0.032 in the difference-in-discontinuities design (59% of the main 0.054) and 0.023 at the narrower coverage-error-optimal bandwidth (43%); project management is −0.033 (33%) and −0.051 (51%). Against this, several other checks leave the estimates close to the main ones: kernels give coding 0.052 to 0.054 and project management −0.100 to −0.110 (Table C2); the mean-squared-error-optimal bandwidth gives 0.043 and −0.100 (Table C3); matching gives 0.038 and 0.042 for coding and −0.099 and −0.083 for project management (Table C7); and winsorisation gives coding 0.058, 0.044 and 0.022 and project management −0.112, −0.089 and −0.070 at 1%, 5% and 10% (Table C6; at 10% the estimates are 41% and 70% of the main ones). Effects differ by four proxies the paper calls ability, and the size of the effects relative to the first stage leaves open whether something other than access differs at the threshold. The sign holds and every interval excludes zero in each check, so the source does not show that the whole difference is due to such causes. The support is weak and mixed, as for P-2024-06. |
| MKT-1 | Context | The paper, two of whose authors are listed with the tool's vendor (Microsoft Corporation and GitHub Inc.), extends its results to firms, organisational hierarchies and a $468 million figure, beyond what it measured. No decision based on these claims is observed. |

Cards not borne on: INT-2, COD-2, REV-2, HUM-3, H0-B and ALT-4, because the
source tests no remedy, measures no volume per receiver, no attenuation of
useful outcomes and no user demand. ALT-6a is not borne on: the $468 million
figure extrapolates a salary-weighted index of languages used and measures
neither benefit nor cost.

**Source hypothesis comparison.** INT-1 predicts that cheaper building admits
more weakly justified work and lowers value per unit of effort; ALT-3 predicts
that the kind of work changes, so that counts mislead, possibly through useful
exploration. The source finds that maintainers eligible for free Copilot show
a higher share of coding events, lower shares of project-management and
review events, fewer collaborators and more contact with repositories and languages new to them.
That is a change in the recorded mix of work, which both cards accommodate.
The source has no measure of why work was taken up, what it cost or what it
was worth, its estimates are of eligibility, not use, and their size is not
stable across the paper's own specifications, so it cannot separate INT-1 from
ALT-3. The exploration measures are contact counts, not selection quality or
realised value.

## Source strength

- Source kind: study (working paper; no peer review stated).
- Design (studies): quasi-experimental. Regression discontinuity at the
  eligibility threshold of GitHub's internal repository ranking, estimated as
  intent-to-treat on developer-week panels, with matching and
  difference-in-discontinuities as checks.
- Selection: Minor concern. Within the bandwidth the comparison is local, and
  covariates and density show no significant break (Table C1, Figure C1). The
  sample flow is not stated consistently (187,489 developers in §1, 50,032 in
  Table A2, 5,521 within the bandwidth in Table A3, N 269,546 in Table 2
  against 215,169 in Tables 1 and A3, 4,268 in the cross-section). Developers
  who used the technical preview are excluded; how many, on each side, is not
  stated. Figure A2 shows less mass on the eligible side in coarse bins.
- Confounding: Major concern. The ranking criteria are undisclosed, and the
  claim that access is the only change at the threshold is stated, not
  tested. The intent-to-treat estimates are too large for the measured first
  stage to carry (Derived calculations). No discontinuity in outcomes before
  general access is reported; the difference-in-discontinuities estimates are
  smaller. The models with controls include achievements and centrality,
  which Table A7 shows respond to eligibility. Ineligible developers could use
  trials, paid access, student access and business licences, and other tools
  became available during the period (footnote 9 notes that ChatGPT was not
  yet available at the start of general access); the authors argue there that
  other tools would not be adopted at "sharply different rates" near the
  threshold.
- Measurement validity: Major concern. "Task allocation" is measured as shares
  of public event counts, not time or effort, from a start of cumulation that
  is not stated; review and issue merging are counted as project management;
  "exploration" is contact with repositories and languages new to the
  developer; the CVE measure is not defined; "ability" is popularity or tenure
  on GitHub. Private activity is not observed, and the authors report that
  45.5% of Copilot use falls in weeks without public activity.
- Precision and reported uncertainty: Major concern. Standard errors are
  "robust", with no clustering stated, on weekly cumulative shares of the same
  developers; the first-stage F rises from about 18 per developer to above 400
  per developer-week. The printed F for ever use does not match its coefficient
  and standard error (about 7 against 17.8), and one significance mark does
  not match its standard error (Table A7). Estimates vary by more than a
  factor of two across bandwidths and polynomials, and the figures disagree
  with the tables. This judgement is the repository's.
- Conflict of interest: Major concern. The title page lists Sida Peng with
  Microsoft Corporation and Kevin Xu with GitHub Inc.; the paper says Copilot "was built collaboratively between
  OpenAI and Microsoft/GitHub". The
  acknowledgement reads: "The authors are grateful for financial and
  administrative support from GitHub". Copilot usage and eligibility data are
  "proprietary to GitHub" and were linked to public activity "In
  collaboration with GitHub". Harvard Business School provided funding "in
  part". A conflict-of-interest statement is not stated: none was found in
  the title page, the acknowledgement, sections 1 to 7 or the appendices
  read. The product is GitHub Copilot, the tool the study evaluates; the
  paper states that developers outside the programme pay $10 a month after a
  free trial (§2.2). Judgment: a vendor link (author affiliations, financial
  support, proprietary data) to a company that sells the tool studied, which
  makes this a major concern whatever the direction of the results. Its
  results are favourable to the vendor's product (more core work, more
  exploration, fewer critical CVEs, a $468 million estimate).
- Transparency of data, method or code: Major concern. The usage and
  eligibility data are proprietary; the threshold is normalised "so as not to
  publicly disclose program details"; data or code availability is not
  stated (no availability statement was found); complier estimates and one comment result are described but not
  shown. Sample sizes, periods (June 2022 to June 2023 in §1, July 2022 to July
  2023 in the tables) and estimates differ between text, tables and figures.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; five
  major concerns (confounding, measurement, precision, conflict of interest,
  transparency).

**Facts for the E3 cap (decision for the maintainer).** The rubric
(governance/hypothesis-evaluation.md, "Caps (#181, E3)") says:

> A study that a vendor runs on its own customers' or users' data is at most
> `Weak` for any hypothesis that the result could promote, whatever its size
> or design.

The maintainer applied it on 2026-12-16 to Chen–Stratton (P-2026-04), whose
authors analyse a vendor's customer telemetry under a data partnership. The
facts here: two of five authors are listed with Microsoft Corporation and GitHub Inc. on
the title page; the
study had GitHub's financial and administrative support; the treatment is a
GitHub programme that gives GitHub's product free to GitHub users; the usage
and eligibility data are GitHub's own, and the authors linked them to public
activity "In collaboration with GitHub"; the other three authors are listed at
Harvard Business School, and the paper does not say who ran the analysis. The
results could promote readings favourable to the tool, for example ALT-1 and
ALT-3 against INT-1 or COD-1, or readings against HUM-1. Whether
"a vendor runs" covers this case is not decided here.

## What the source does not establish

That Copilot use, as opposed to eligibility for free access, caused the
shifts, or how large they are per user; that the size of the shift is
0.054, given estimates from about 0.02 to 0.06 in the paper's own
specifications; that developers spent more time or effort coding; that the
additional contact with new repositories was useful exploration or weakly
justified work; that project-management and review work fell in amount, as
opposed to as a share of events, or that it was done by others or left
undone; the correctness or quality of AI-assisted code, or that fewer critical
CVEs follow from it; anything about private repositories or work inside firms
beyond developers with company email addresses on public repositories;
flatter organisational hierarchies; the $468 million figure; effects of chat
assistants or coding agents, which the study's tool (code completion based on
the GPT-3 series) does not include.

## Limitations, conflicts and external validity

Authors (§6): "a limitation of this study is that we are not observing the
exact code that individuals are writing and we are not precisely observing how
individuals are using Copilot." And: "Another limitation of this study is that
we are only observing contributions to public" repositories, so they expect
to be "substantially underestimating the impact". Footnote 20: "Arguably, we
are underestimating the first stage since we are not capturing uptake through
business licenses or GitHub Copilot Chat which was introduced after one
year." Footnote 7: "Crucially, GitHub Copilot is not an AI chat tool like
ChatGPT."

Internal inconsistencies in this version: developer counts (187,489, 50,032,
5,521, 55,496; "187,000 eligible maintainers" in §6) and observation counts
(269,546 against 215,169) are not reconciled; the period is June 2022 to June
2023 in §1 and the figures and July 2022 to July 2023 in the tables; the text
gives 6.14 percentage points and 61.2% where Table 1 gives 0.061 and 61.0%;
21.8% language exposure in the text against 19.0% and 22.5% in Table 3; "15
new repositories" is not reproduced from Table 3; −33.9% against a computed
−33.3% for CVEs; the student coefficient 0.0010 against its 1.7%; the
continuous-integration significance mark; the Figure 3 and Figure C4 estimates
against Table 2; the Figure C3 caption describes days of Copilot use although
the panels show coding and project-management shares; the appendix holding
Tables C1 to C8 is headed "Appendix B", while "Appendix C" is the model; the
Table C7 note refers to two panels the table does not have; "Issue Closed"
appears twice in Table A1.

The population is maintainers of popular open-source repositories near one
threshold of GitHub's ranking, 2022 to 2024, using code completion. Results
for developers far from the threshold, for paid or business users, in private
repositories and for later tools are not estimated. Funding: "Funding for
this research was provided in part by Harvard Business School"; GitHub
provided "financial and administrative support". Affiliations as stated
above. No conflict statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 14 (by the calling
  session). No report, README, map, protocol, hypothesis-register or
  attribution use.
- `evidence/primary/2026-chen-stratton-firm-production.md` names "Hoffmann et
  al." among the studies plotted in a comparison figure of P-2026-04 (its
  appendix table, row A9, marked "Not used"). That is a description of
  another source's figure, not a use of this source; whether it refers to this
  paper or another version was not checked.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of INT-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.
- Note of 2026-12-16 (#147 follow-up): the maintainer decided on 2026-12-16 that the E3 strength cap applies to this source (`governance/hypothesis-evaluation.md`, caps paragraph). The sentences in this brief that leave that question open predate the decision.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`no-measure`) / `Weak`. The row is
new; until this date the matrix had none for this source, although this brief has a
judgment for COD-1. The matrices hold the current labels, and what this brief says
elsewhere of its COD-1 rows is history. The register is a non-resetting `Current use`
path.

## Repository integration audit

- Source ID and exact version: P-2024-07, Harvard Business School Working
  Paper 25-021, version of 18 April 2025, file sha256 prefix
  `d303f0132f13bb24`, read 2026-12-16.
- Search on 2026-12-16: "5007084", "Nature of Work", "Hoffmann", "Boysel",
  "Frank Nagle", "11479" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
  `GLOSSARY.md` and `DOCTRINE.md` at the base `17701c6`: hits only for
  P-2026-16 (Boysel and Lai) and the Chen–Stratton figure description above.
  The #147 discovery records mention the candidate.
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 14 source-reviewer (Claude Opus 5.5,
  `claude-opus-5-5`).
- Proposed independent reviewer: a different model in a clean session without
  the author's notes, opening the original.
- Independent reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), three clean
  sessions.
- Outcome: `Confirmed` in review 3 on commit `14a9d92`, after
  `Corrections required` in reviews 1 and 2 and the maintainer's decision at
  the round limit ([record](../../governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-review-3.md)). Its five non-material observations (N21 to
  N25) are not applied in this change; they are carried to the final
  verification of the C2 intake.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
