+++
source_ids = ["P-2024-06"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Asam and Heller: time to first funding and software developers at first funding for startups in software-developing business fields around the release of GitHub Copilot (Crunchbase, first rounds 2020 to 2023)

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: not possible: SSRN refuses automated requests, so the abstract page was not reopened; the version read is the PDF the maintainer supplied on 2026-12-16 (SHA-256 prefix `ead389ddafa78f0e`).
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-16, #147 C2 intake batch 14

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K48, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of the third
independent review ([record](../../governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-review-3.md)); reviews 1 and 2 returned
`Corrections required`.

Each finding below carries a locator and, where possible, a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).

## Citation, version and access

Dominik Asam (Max Planck Institute for Innovation and Competition, Munich) and
David Heller (Politecnico di Milano, corresponding author, and Max Planck
Institute for Innovation and Competition). *Generative AI and Firm-level
Productivity: Evidence from Startup Funding and Employment Dynamics*. SSRN
abstract 4877505, [doi:10.2139/ssrn.4877505](https://doi.org/10.2139/ssrn.4877505).
Working paper. The text read states no date, version number or
working-paper series or number, and no journal acceptance or peer review.

Version note. The file read was supplied by the maintainer on 2026-12-16 from
SSRN (SSRN blocks automated access; the abstract page was not opened). It has
74 pages, sha256 prefix `ead389ddafa78f0e`, and a PDF creation date of 23
March 2026. The latest dated item in the text is a reference "accessed:
2026-01-16", so this version was written in 2026. The C2 Candidate Register
screened the paper at abstract depth as "Generative AI and Firm-level
Productivity: Evidence from Startup Funding Dynamics" by David Heller and
Dominik Asam, 2024, a Max Planck Institute for Innovation and Competition
discussion paper. The version read has a longer title ("Startup Funding and
Employment Dynamics") and lists Asam first. Only this version was read;
nothing below describes the 2024 version or any other, and the register's
abstract-level figures were not checked against them. Whether the discussion
paper series still carries this paper was not checked.

Dependence note. The paper cites Peng et al., registered here as P-2023-01,
for the 56% faster task completion with Copilot, and GitHub's 2022 survey
post, registered here as D-2022-01, for users' reported productivity; it
uses both to argue that Copilot was a shock to development efficiency, not
as data. It does not cite the registered studies that use the same or a
similar event: P-2024-05 (Yeverechyahu et al.) dates Copilot's launch to
October 2021, the date this paper calls the "technical release"; P-2025-21
(Ye) uses general availability in June 2022, this paper's "public release";
P-2025-20 (Cao and Bhatia) assigns exposure by product category, as this
paper does by business field, and also studies venture financing, but on
Product Hunt launches with PitchBook data and from 2022Q4; P-2026-23 (Kim,
Kang and Song) uses the ChatGPT release and Product Hunt. No data are shared
with any of them as far as the text read shows. The acknowledgements thank
Manuel Hoffmann and Frank Nagle, the names of two authors of P-2024-07, for
comments and discussions. All five rest on a dated
event and a group-level exposure, so a change that affected software or AI
ventures at the same time would bias them alike; P-2025-20 and this paper
both observe financing of new ventures and should not be counted as
independent evidence on that outcome without that caveat.

**P-2024-06; primary empirical research; difference-in-differences between
startups in software-developing business fields and other startups, by
whether their first funding round came before or after the release of GitHub
Copilot.** Read on 2026-12-16 from the maintainer's PDF, converted with
`pdftotext` in both modes. Read in full: sections 1 to 6, Tables 1 to 5,
Appendix A (A.1, A.2) with Tables A1 to A6, Appendix B (B.1 to B.4) with
Tables A7 to A19. Figures 1 to 6 and A1 to A10 were rendered and read.
Page numbers below are those printed on the pages; the PDF's first page is
the unnumbered title page, so printed page n of the main part is PDF page
n + 1. The text read links no replication material.

## Research question, design and population

The paper asks whether generative AI raises productivity at the level of the
firm, and whether founders' experience decides who gains most (§1, §2). It
states three hypotheses (§2, pp. 4 to 6). Hypothesis 1: "Startups will
achieve given milestones faster after they adopt an efficiency-enhancing
GenAI tool." Hypothesis 2: the same milestones "with smaller teams".
Hypothesis 3: the effects are stronger "for startups led by founders that
possess more domain-specific capabilities".

- **Sample (§3.2, Appendix A.1, Tables 1 and A2).** Startups headquartered
  in the United States, Canada and Europe that raised a first funding round
  (early-stage grants and equity) between Q1 2020 and Q3 2023, from
  Crunchbase, linked by homepage address to employee profiles from Revelio
  Labs; both extracted in March 2024. Quote: "The final sample comprises
  information on 21,834 startups, 39,769 funding rounds, and 225,508
  individuals working at respective startups." 18,542 startups are found in
  the Revelio data (Appendix A.1, "85% matching rate"). 56.0% are in the
  United States (Table A2). The first round is seed for 38.6%, pre-seed for
  31.9%, series A for 14.0% and a grant for 12.4% (Table A2, Panel C).
  Observations below the 5th and above the 95th percentile are winsorized.
  Every startup in the sample received funding; startups that never raised
  a round are not observed. Quote (Appendix B.4): "a useful feature given
  that all sample startups eventually received funding at some point."
- **Exposure (§3.3, Table A3).** Startups are sorted by Crunchbase business
  field tags into three groups: software-developing (the treated group,
  "Developer"), other software and non-software. Quote (§3.3): "Examples of
  relevant labels for software-developing startups include
  software-as-a-service, software development kits, machine learning, or
  programming." The full tag list for the treated group (Table A3) also
  contains "artificial intelligence", "neural network", "deep learning" and
  "natural language processing". §3.3 gives the shares as 16.5%, 71.1% and
  12.4%. Quote (§3.3): "Notably, our classification approach is not intended
  to explicitly sort startups into Copilot adopters and non-adopters, which
  remains challenging when using large-scale observational data." The
  support offered for the classification (Figure 2) is that treated
  startups more often have a GitHub organisation account (40% against 13%
  for non-software startups), a founder with a computer science degree (43%
  against 28% and 14%) and more software developers (2.86 against 1.94 and
  0.91).
- **Event (§3.1, Table A1).** Two dates: the "technical release" in October
  2021 and the "public release" in June 2022. "Post" is 1 when the first
  funding round was announced after the date. ChatGPT was released in
  November 2022, and what the paper calls the "ChatGPT 4.0 release" came in
  March 2023, both inside the post period.
- **Outcomes (§3.3, Table A1).** Time to funding: months from incorporation
  to the announcement of the first round (days divided by 30). Number of
  software developers: people employed at the time of the first round with
  job titles related to software development. Secondary outcomes: time to
  second and third rounds, log deal size, number of investors, outcomes per
  employee, and, for startups with a GitHub organisation account, the number
  of active repositories.
- **Models (§3.4).** Ordinary least squares with fixed effects for the time
  of funding, country and industry, firm-level investor controls, and
  standard errors clustered by startup; Cox proportional hazard models on a
  startup-quarter panel limited to eight quarters after incorporation (Table
  2, footnote 7). Heterogeneity by founder experience is estimated in
  separate subsamples (Table 5), not by an interaction.
- **Not measured.** Use of Copilot or any AI tool by any startup; code,
  products, revenue, customers, survival or exits; quality of investors'
  screening; anything about how work or ventures were chosen. Quote (§5.4):
  "The topicality of our analysis limits us from exploring longer-term
  performance indicators that will only become observable over time, such
  as firm survival, successful exits, or inventive outputs."

## Directly observed findings

- **Treated startups reach their first round sooner after the release than
  other startups (favourable to the authors' productivity reading; 1%
  level).** Locator: §4.1 (p. 11) and Table 2 (p. 26). Quote, on the
  interaction of Developer and Post in column I: "is negative, significant
  at the one percent level and sizable (-4.793)." Months, full
  sample, public release: −4.793 (standard error 0.669); technical release
  −3.815 (0.629); against other software startups only (16,754 startups)
  −3.843 (0.690) and −3.073 (0.648). Cox models: 0.429 (0.050) and 0.294
  (0.047); the paper converts 0.294 to "a hazard ratio of 1.341". The paper
  expresses −3.843 as "an 18.5% decrease relative to the mean of 20.768
  months", which is the mean of the treated group (Table A4). The
  introduction gives "a four-month decrease" and "an economically
  significant reduction of 19%". Before the release, conditional on the
  controls, treated startups took longer: the coefficient on Developer is
  1.835 (0.692) in Table A7, column I.
- **Treated startups have fewer software developers at the first round
  (1% level).** Locator: §4.2 and Table 3 (p. 27). −0.579 (0.133) full
  sample, public release; −0.446 (0.131) technical; −0.568 (0.139) against
  other software startups, which the paper gives as 19.9% of the treated
  mean of 2.856. For other software startups the corresponding term is not
  significant (−0.052, standard error 0.090; −0.008, 0.086; Table 3,
  columns V and VI). Raw means (Figure 4, §3.4): treated startups had 3.1
  developers at funding before the public release and 2.3 after, with
  "t-value 6.624"; other software 2.0 and 1.9; non-software 0.9 and 0.9.
- **The developer estimate is smaller when developers are counted at a fixed
  age.** Locator: Appendix B.2, Table A13, Panel A. Counting developers two,
  four or six quarters after incorporation, instead of at the first round,
  gives −0.379 (0.148), −0.342 (0.165) and −0.352 (0.188) with the public
  release (5%, 5% and 10% level), and −0.270 (0.167, not significant),
  −0.309 (0.167) and −0.356 (0.187) with the technical release (10% level).
  Per employee, months to funding fall (−0.722, standard error 0.187) and
  deal size rises (0.512, 0.203) (Table A13, Panel B, columns I and V).
- **The estimate is about half as large without funding rounds announced
  after ChatGPT, and smaller with investor attention to AI as a control
  (still significant).** Locator: §4.3, Table 4 (p.
  28) and Table A16. With the monthly share of VC rounds in AI startups as
  a control, the estimate is −3.084 (0.800), and −2.802 (0.824) against
  other software startups, which the paper gives as 13.5%. With a separate
  term for rounds after March 2023, −2.526 (0.845), and that term is −4.378
  (1.089). Quote: "the effects of GitHub Copilot remain economically
  meaningful but are more modest in the presence of measuring dynamics in
  market sentiment." Dropping rounds after March 2023 gives −2.169 (0.836)
  and −2.093 (0.661) for the full sample; dropping rounds after the first
  ChatGPT release gives −2.023 (0.743) for the full sample and −1.785
  (0.767) against other software startups, with the technical release
  (Table A16, Panel A). The paper describes the attention
  measures as rising "in early 2023": "the attention rates oscillate at
  relatively low levels in 2021 and 2022, before surging in early 2023."
  (§4.3, Figure 5).
- **The developer-count estimate stays negative and significant with the
  attention terms, at about 62% to 79% of the matching Table 3 estimates
  (favourable to the authors' reading in sign and significance).** Locator: Appendix B.3 and Table
  A15. With the attention terms of Table 4 added, the estimate for the
  number of software developers is −0.442 (0.164), −0.442 (0.171), −0.400
  (0.179, 5% level), −0.355 (0.186, 10% level), −0.458 (0.175) and −0.500
  (0.192), against −0.579 (0.133) in the full sample, −0.568 (0.139) for
  software startups and −0.630 (0.142) with terms for both software groups
  in Table 3 (ratios 76%, 78%, 69%, 62.5%, 73% and 79%; the
  three columns with the attention interaction use fewer observations than
  the Table 3 columns they are compared with, 15,977, 12,299 and 15,977
  against 18,295, 14,139 and 18,295, and Table A15 does not state its release
  date, so the pairing with Table 3's public-release columns is the
  repository's). The interaction of the treated
  group with investor attention is −0.034 (0.023) and −0.031 (0.024), not
  significant, and −0.041 (0.024, 10% level) in the column with terms for
  both software groups; the term for rounds after March 2023 is −0.327
  (0.208), −0.386 (0.219, 10% level) and −0.222 (0.220). Quote (Appendix
  B.3): "we do not observe attention-driven effects." Quote (§4.3): "we find
  no significant effects of the market sentiment on employment dynamics".
- **Other checks the paper reports in support of its reading (favourable to
  the authors' reading).** Locator: Table A8, Panel A, columns I and II; Table A19; Table
  A16, Panel C. Against non-software startups only (8,521 startups): −5.754
  (0.849) with the public release and −5.099 (0.803) with the technical
  release. Cox models (positive means sooner funding) with the term for rounds after March 2023: 0.221
  (0.062), 0.213 (0.063), 0.205 (0.078) and 0.233 (0.078) for the treated
  group, and 0.021 (0.060) and 0.023 (0.060), not significant, for other
  software startups; the terms for rounds after March 2023 are 0.331
  (0.084) to 0.712 (0.110) for the treated group and 0.346 (0.091) and 0.332
  (0.091) for other software startups. With broader measures of the venture
  capital cycle in place of the release date (Table A16, Panel C), the
  interaction of the treated group with the measure is positive: 0.013
  (0.003) and 1.831 (0.933, 5% level) for IPOs, 0.009 (0.006, not
  significant) and 1.702 (0.870, 10% level) for acquisitions, 0.187 (0.039)
  and 2.185 (1.203, 10% level) for the venture capital index. The paper
  reads this as: "the positive coefficients on the interaction terms suggest
  that the market sentiment has limited effects on software-developing
  startups".
- **The comparison group also speeds up against non-software startups after
  the release, and both software groups move with investor attention.**
  Locator: Table A8, Panel A, and Table 4. Comparing other software with
  non-software startups (software-developing startups excluded), the
  post-release term is −2.020 (0.665) and −2.107 (0.626), both at the 1%
  level. In the full sample with separate terms, the treated term is
  −6.189 (0.836) and the other software term −2.107 (0.626). Once attention
  terms are added, the other software post-release term is not significant
  (−0.733, standard error 0.760; 0.079, 0.807), and its interactions with
  attention are significant (−0.421, standard error 0.129; −4.902, 1.095)
  (Table 4, the last two columns). The paper reads this as "software
  startups are subject to the herding of investors into specific market
  segments, independent of their exposure to the Copilot release." In Table
  A16, Panel B, the other software term is −1.265 at the 10% level in one
  of two columns.
- **Raw time to funding: the gap opens mainly through a rise in the
  comparison group's mean time to funding.** Locator: Figure A2, Panel A (rendered and read; values read off
  the figure, approximate). Indexed to Q1 2021 = 100, the mean time to
  funding of treated startups stays between about 98 and 108 from 2020Q1 to
  2023Q1 and falls to about 94 and 88 in 2023Q2 and 2023Q3. For other
  startups it rises from about 101 in 2021Q3 to about 112 in 2021Q4, about
  116 to 119 in the second half of 2022, and about 133 to 134 in 2023Q2 and
  2023Q3. The paper cites this figure only as one of its comparability checks
  (Appendix A.1) and does not discuss its post-release pattern.
- **Event study: pre-release estimates include zero; post-release estimates
  are negative and their 90% intervals reach about zero.** Locator: Appendix
  B.1 and Figure A4 (rendered and read; values approximate). Reference
  quarter 2021Q3; shaded areas are 90% intervals. Pre-release estimates for
  quarters −6 to −1 lie between about −1.5 and +0.4, all intervals
  including zero; quarter −1 is about −1.5 (interval about −4.4 to +1.3).
  After the release: quarter +1 about −0.8, +2 about −2.6, +3 about −2.3, +4
  to +6 about −2.9 to −3.0; the upper ends of the intervals are at about
  +2.0, 0.0, +0.5, 0.0, 0.0 and −0.2. The plotted post-release estimates are
  smaller than the −4.793 in Table 2. The figure shows quarters −6 to +6;
  the sample runs to 2023Q3, quarter +8, and how the last two quarters
  enter is not stated.
- **Pre-release checks: time to funding shows no pattern; developer counts
  are above the reference quarter in all six earlier quarters.** Locator:
  Appendix A.1 and Figure A3 (rendered and read; 95% intervals; values
  approximate). Panel A (time to funding), 2020Q1 to 2021Q2: about +0.3,
  +0.2, 0.0, −0.5, −1.4 and −0.9, all intervals including zero. Panel B
  (number of software developers): about +0.57, +0.17, +0.37, +0.83, +0.41
  and +0.16; the interval for 2020Q4 has its lower end at about zero, the
  others include zero. The paper's summary: "Overall, the above tests
  consistently show that the comparison group firms exhibit similar
  characteristics and trends during the pre-treatment period." No event
  study after the release is shown for the developer count.
- **Estimates are smaller with incorporation-cohort fixed effects.**
  Locator: Appendix B.1 and Table A11. By cohort (two-year windows): −0.748
  (0.391, 10% level), −1.230 (0.368) and −1.508 (0.562). With cohort fixed
  effects in place of time-of-funding fixed effects: −1.101 (0.326), −1.076
  (0.338) and −1.367 (0.426). The paper: "The results suggest that
  Copilot’s effects persist across cohorts, with stronger effects for more
  recent ones." It explains why both kinds of fixed effects cannot be used
  together: "This prevents us from including incorporation-time fixed
  effects, which are perfectly collinear when the outcome is time to
  funding." Figure A5 (rendered and read) shows coefficients for
  incorporation quarters 2020Q1 to 2022Q2 falling from about +14 to about
  −11 relative to 2021Q3; its caption names the reference as "2023Q3".
- **Later rounds and deal terms: mostly not significant, one exception.**
  Locator: Appendix B.1 and Table A12. Time to the second round: −2.354
  (0.877, 1% level) and −2.312 (0.910, 5% level) with the public release,
  −1.200 (0.799) and
  −1.276 (0.828), not significant, with the technical release; time to the
  third round: 0.753, 1.029, 0.453 and 1.054, none significant. Log deal
  size of the first round: 0.097 (0.085), 0.015, −0.046 and −0.077, not
  significant, and 0.273 (0.114, 5% level) against non-software startups
  with the public release (Panel B, column V). Log number of investors: all
  six estimates between −0.004 and 0.052, none significant. The authors
  write "we find no differential effects of GitHub Copilot on the deal
  sizes of initial funding rounds"; the estimates are not statistically
  distinguishable from zero in five of six columns, which is not an
  equivalence test.
- **Larger point estimates for startups with experienced founders; the
  difference between subgroups is not tested.** Locator: §4.4 and Table 5
  (p. 29). Time to funding: with a founder holding a computer science
  degree −6.796 (2.624; 958 startups), without −2.040 (1.878, not
  significant; 4,073); with a serial founder −4.711 (2.033), without −2.367
  (1.497, not significant). Software developers: −1.377 (0.648) with and
  −0.226 (0.417, not significant) without a computer science degree; −0.769
  (0.467, 10% level) and −0.430 (0.323, not significant) by serial founder.
  The paper gives "34.9%, or 7 months" against "8.9%, or 2 months", and
  "44.5%" against "9.1%". No test of the difference between subgroup
  coefficients is reported. Founder data cover 6,143 startups for the
  degree and 10,970 for serial founding (Table 1).
- **Alternative experience measures give mixed results, mainly for
  developers.** Locator: Appendix B.3 and Table A17. Time to funding:
  founder age above the median −6.057 (2.459) against −1.828 (2.598, not
  significant); higher Crunchbase rank −2.763 (1.319) against 0.605 (2.567,
  not significant); a founder with a prior exit −9.514 (4.937, 10% level)
  against −2.697 (1.220, 5% level). Software developers: by founder age
  0.018 (0.565) and −0.179 (0.528), neither significant; by rank −0.744
  (0.316) against 0.563 (0.437, not significant); by prior exit −1.828
  (1.340) and −0.333 (0.246), neither significant. The paper calls these
  results "comparable to those presented in Table 5".
- **Repository activity of startups with experienced founders rises more,
  by mean plots without a test.** Locator: §4.4, Figure 6 and Figure A8
  (rendered and read; values approximate). Startups with a GitHub
  organisation account and at least one active repository, all three
  groups together. Active repositories for founders with a computer science
  degree rise from about 2.8 in 2020Q3 to about 4.7 in 2023Q2; without one,
  from about 2.1 to about 2.8. The point estimates differ already before
  the release; the 95% intervals overlap in every quarter up to 2021Q4 and
  are separate from 2022Q1 on. The
  paper's wording: "Confirming our main assumption, Figure 6 shows that
  following the release of Copilot startups with more experienced founders
  exhibit a significantly larger increase in repository activity compared
  to those with less-experienced founders." No test is reported.
- **Other robustness checks.** Locator: Tables A8 (Panels B to D), A9,
  A10, A18 and A19. With a treated group defined from company descriptions,
  −4.219 (0.642); with Crunchbase's broad "software" tag, −2.434 (0.543);
  with investment-type fixed effects, −3.720 (0.644); with founder controls
  (7,887 startups), −2.737 (1.253, 5% level). Startups in five regulated
  sectors show no significant post-release term (from −2.569 to 4.045, all
  not significant; Table A9); the paper says these estimates "confirm" that
  regulation moderates the effect, though the models test sector terms, not
  a moderation of the treated estimate. The estimate is larger in startup
  hubs (triple interaction −2.763, 10% level; −2.616, 5% level, Table A10).
  Cox models over six to twelve quarters: 0.258 to 0.467, all at the 1%
  level (Table A18).

## Derived calculations

Recomputed here (`python3 -I`, from the printed coefficients). These are
repository computations, not the paper's.

- Relative sizes. 3.843 / 20.768 = 18.5% (as printed). 4.793 / 20.768 =
  23.1% and 4.793 / 24.468 = 19.6% (24.468 is the full-sample mean, Table
  1); the paper does not say which ratio gives the introduction's "19%".
  2.802 / 20.768 = 13.5%. 0.568 / 2.856 = 19.9%; 0.579 / 2.856 = 20.3%.
  exp(0.294) = 1.342 and exp(0.429) = 1.536. 6.796 / 19.495 = 34.9%, 2.040 /
  22.879 = 8.9%, 1.377 / 3.094 = 44.5%, 0.226 / 2.495 = 9.1% (as printed).
- Approximate 95% intervals (estimate ± 1.96 × standard error): −4.793,
  −6.104 to −3.482; −3.843, −5.195 to −2.491; −0.579, −0.840 to −0.318;
  −2.169, −3.808 to −0.530; −2.020 (other software against non-software),
  −3.323 to −0.717.
- Share of the headline left after the paper's own checks. Without rounds
  after March 2023: 2.169 / 4.793 = 45.3% (public release, full sample).
  Without rounds after the first ChatGPT release: 2.023 / 3.815 = 53.0%
  (technical release). With attention as a control: 3.084 / 4.793 = 64.3%.
  With cohort fixed effects: 1.101 / 4.793 = 23.0% (Table A11 does not
  state which release date it uses). Developers counted four quarters after
  incorporation: 0.342 / 0.579 = 59.1%.
- Subgroup differences in Table 5, treating the two subsamples as
  independent (difference / √(SE₁² + SE₂²)): time to funding by degree
  4.756 / 3.227 = 1.47; by serial founder 2.344 / 2.525 = 0.93; developers
  by degree 1.151 / 0.771 = 1.49; by serial founder 0.339 / 0.568 = 0.60.
  None reaches 1.96, so on this approximation the subgroup differences are
  not statistically distinguishable at the 5% level.
- Group sizes from the sample sizes in Table A8, Panel A: excluding
  software-developing startups leaves 18,127, so 21,834 − 18,127 = 3,707
  treated startups (17.0%); excluding other software leaves 8,521, so
  8,521 − 3,707 = 4,814 non-software startups (22.0%) and 13,313 other
  software (61.0%). Table 1 gives 0.165 for Developer and 0.776 for
  OtherSoftware, which Table A1 defines as "any software startup"; 1 −
  0.776 = 22.4%. These do not match the 71.1% and 12.4% in §3.3.
- Window. A startup incorporated in 2022Q2 and funded by the end of
  2023Q3 has at most about 18 months to its first round; one incorporated
  in 2020Q1 can have up to about 45 months. 18,542 / 21,834 = 84.9%
  matched to Revelio.

## Source-author interpretation

Abstract (verbatim): "We find that more exposed startups reach initial
funding rounds significantly faster and with fewer software developers,
relative to comparable startups after the Copilot release."

The authors read faster funding as reaching an unchanged milestone sooner.
§3.3: time to funding "reflects how quickly a startup meets specific
criteria required for a positive assessment of the investor, such as
presenting the business plan, the availability of prototypes, or first
customer traction". They take the lack of significant changes in deal size
and syndication as support that the milestone did not change (Appendix
B.1). They read the larger estimates for experienced founders, through the
resource-based view, as evidence that complementary capabilities let some
firms gain an advantage from a widely available tool (§2.2, §5.1). §6:
"Our preferred way to interpret these findings is that GenAI broadly
enhances organizational productivity, but firms require complementary
capabilities to translate these gains into competitive advantage."

The authors describe the estimates as intention-to-treat effects and use
causal language ("the effect of GitHub Copilot"). They state the main rival
themselves (§5.4): "we acknowledge that the presented evidence is subject
to alternative explanations that likely confound our results." They write
that investor decisions and startup strategies mediate the outcomes, that
these channels "can never be completely ruled out", and that their approach
"is to present evidence that supports our preferred interpretation". On
generality (§5.3): "Despite such limits, the implications of our results
are likely generalizable to other GenAI technologies and other types of
firms."

## Repository interpretation

The outcome is the time between a startup's incorporation and an
investor's decision to fund it, among startups that were funded. It is an
investor's decision timing. It is not a measure of what the startup built,
of how well investors or founders selected the venture, or of any value
realised later. The authors call it a milestone and argue that the
milestone did not change; the paper itself shows that the timing also
moves with investor attention to AI, for the comparison group as well.

Four features limit what the headline can carry.

First, the treated group is defined by business field tags that include
artificial intelligence, machine learning and natural language processing.
These are the fields into which investor attention moved during the post
period. The paper's own checks cut the headline estimate to about half when
rounds announced after March 2023 are excluded and to about two thirds with an
attention control (Derived calculations). A significant negative estimate
remains in each case, under the paper's assumptions. With
incorporation-cohort fixed effects the estimate is about a quarter of the
headline, but that is a different specification (cohort fixed effects replace
time-of-funding fixed effects), and the difference may be mechanical. The
checks do not all point one way: the developer-count estimate stays significant
with the attention terms, at about 62% to 79% of its baseline (Table A15), and the estimate against non-software
startups only is larger than the headline (Table A8, Panel A).

Second, in the raw series (Figure A2, Panel A) the treated group's time to
funding stays close to its 2021 level until 2023Q1, while that of other
startups rises from late 2021. In these raw means the gap comes mostly from
a lengthening for the comparison group from late 2021, and from a
shortening for the treated group only in 2023. The time fixed effects
remove changes common to both groups; they do not remove a change in
investors' preferences between fields, which the paper's own attention
analysis (§4.3) shows to matter.

Third, the sample is defined by the date of the first round, and only
funded startups are included. Among startups funded in the same month, the
time to funding depends on when they were incorporated. If the flow of new
startups in treated fields grew relative to other fields, as the paper's
Figure 5 (left panel) suggests for 2021 to 2023, treated startups funded in
a given month would tend to be younger, and their time to funding shorter,
without any change in how fast each one progressed. The paper discusses
truncation (Appendix A.2) and uses Cox models limited to eight quarters,
but does not examine this composition effect. The monotonic fall of the
cohort coefficients in Figure A5 is also what a sample ending in 2023Q3
produces for later cohorts, which can only enter with short times; the
paper presents it as confirming a Copilot effect. These two readings are
the repository's, not the authors'.

Fourth, the developer count is measured at the date of funding. A startup
funded several months younger has had less time to hire. Counting at a
fixed age (Table A13, Panel A) gives estimates of about 60% to 65% of the
main one with the public release, significant at 5% or 10%, which points to
a smaller effect than the headline. The six pre-release quarterly
estimates for the developer count are all above the reference quarter
(Figure A3, Panel B), which the paper does not discuss: part of the
measured fall may continue an earlier movement. Software development job postings also fell from mid-2022 in
general (Figure A6, which the paper presents as "anecdotal evidence").

The heterogeneity by founder experience is the paper's main claim about
competitive advantage. The subgroup estimates differ in size, but the paper
reports no test of the difference, and on a simple approximation none of
the four differences in Table 5 is distinguishable from zero at the 5%
level. The alternative experience measures (Table A17) give no significant
developer estimate for two of three measures in either subgroup. Founder
data cover under a third of the sample for the degree measure.

Nothing in the paper observes software delivery, code quality, review or
ownership. The repository's interest is in whether cheaper building changes
which initiatives are admitted and what they are worth. The source observes
admission by investors, at a faster pace, during a period of rising
investor interest in AI. That is a market observation close to INT-1's
admission step, without its selection-quality or value step.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| INT-1 | Cannot distinguish (indirect; weak) | The card concerns admission of weakly justified initiatives where selection rewards activity, and predicts poorer need-to-admission fit or lower realised value per invested effort. The source's nearest observation is that investors funded startups in software-developing fields (including AI fields) sooner after the Copilot release, relative to other startups, with fewer developers at funding. Faster funding fits both the authors' productivity reading and faster admission by investors in a market that rewarded AI and coding-intensive ventures, which the authors themselves name ("herding", weaker screening in hot markets). Justification, screening quality, survival and value are not measured; unfunded startups are not observed; exposure is a business field, not use. Funding speed is not selection quality or realised value. |
| ALT-3 | Cannot distinguish (indirect; weak) | The card says changed scope, useful experiments or counting explain an activity-to-output gap. The source has no activity-to-output gap to explain: it measures time to a funding decision and staff at that date. Reaching a funding round sooner with fewer developers is compatible with cheaper building of prototypes, which ALT-3 would read as useful experimentation, but nothing about what was built, learnt or stopped is observed. |
| ALT-4 | Context | The card places a gap after delivery in demand, discovery or adoption. The source shows a different demand: investors' attention to AI, which explains part of the funding-speed estimate for both software groups. User demand and adoption are not measured. |
| ALT-5 | Supports (for part of the headline magnitude; weak) | The card predicts that an apparent effect shrinks under a more credible comparison or follows another change. In the paper's own tables the funding-time estimate falls to about half without rounds after March 2023 and to about two thirds with an attention control; the comparison group of other software startups also speeds up against non-software startups; the developer count has positive pre-release estimates; and the treated fields include AI. Against this, the developer-count estimate also falls with the attention terms, to about 62% to 79% of its baseline (the funding estimate falls to 53% to 73% of its Table 2 baseline in the four Table 4 columns without terms for other software startups), but stays significant, and its attention interaction is not significant in two of three columns and significant at the 10% level in the third (Table A15); the paper reads its venture-cycle checks as showing limited sentiment effects on the treated group (Appendix B.3, Table A16, Panel C). A significant estimate remains in each check that re-estimates the Copilot term (Panel C replaces it with other measures), so the source does not show that the whole difference is due to these changes. The support is weak and mixed. The estimate with cohort fixed effects (about a quarter of the headline) is a different specification and is not counted here. |
| ALT-1 | Context | Fewer software developers at funding is compatible with a tool supplying some development work. Quality, review, understanding and later outcomes are not measured, so successful substitution is not shown. |
| H0-A | Context | The source reports an organisation-level milestone (funding) reached sooner, not implementation speed against the rest of delivery. It does not compare gains across delivery stages. |
| HUM-1 | Context | The authors argue that founders' technical and entrepreneurial experience is a complement to generative AI. The source measures degrees and prior founding, not understanding, learning or ownership, and the subgroup differences are not tested. |
| MKT-1 | Context | The paper uses task-level evidence (Peng et al.'s 56%, a GitHub survey) to argue for a firm-level shock, and observes fewer developers at funding. Why startups hired fewer developers, and what followed, is not observed; software job postings fell generally from mid-2022. |

Cards not applied. ALT-2: the source has no measured early mismatch to
track over time. ALT-6a, ECO-1 and ECO-2: no cost, return or net-value
measure; deal size and funding speed are not returns. VAL-1: no user
outcome. H0-B, H0-C, H0-D and INT-2: nothing in the source bears on
capacity constraints, local targets, later harm or a selection remedy.
COD-1, REV-1 and the other node cards from Requirements to Operation:
the source observes no coding activity, review, test or delivery measure.
Cards not named in this section were not assessed.

**Source hypothesis comparison.** INT-1 predicts that cheaper building
admits more weakly justified initiatives and lowers value per unit of
effort; ALT-3 predicts that cheaper building buys useful experiments; ALT-5
predicts that an apparent effect follows another change or shrinks under a
better comparison. The source finds that startups in software-developing
and AI business fields were funded sooner and with fewer developers after
October 2021 or June 2022, relative to other startups, with about half of
the estimate tied to rounds after March 2023 and to investor attention.
INT-1 and ALT-3 both accommodate faster admission; the source measures
neither justification nor value nor learning, so it cannot separate them.
It gives some support to ALT-5 for the size of the effect, and none against
INT-1 or ALT-3.

## Source strength

- Source kind: study (working paper on SSRN; no peer review stated).
- Design (studies): quasi-experimental. Difference-in-differences between
  startups in software-developing business fields and other startups, by
  whether the first round came before or after a Copilot release date, with
  fixed effects for the time of funding, country and industry; Cox hazard
  models as a check.
- Selection: Major concern. Only startups that raised a first round between
  Q1 2020 and Q3 2023 and appear in Crunchbase are included; the paper
  states that "all sample startups eventually received funding at some
  point" (Appendix B.4), so startups that were never funded are not
  observed. Post is defined by the date of funding, and later-incorporated
  startups can enter only with short times to funding; the paper argues
  truncation is "unlikely to be an issue" (Appendix A.1) and drops the last
  two quarters (Appendix A.2). Founder experience is available for 6,143
  (degree) and 10,970 (serial founding) of 21,834 startups (Table 1).
- Confounding: Major concern. Exposure is a business field, and the
  treated fields include AI. The post period contains the release of
  ChatGPT and of GPT-4, and a rise in investor attention to AI; with these
  taken into account the estimate falls to about half (Table A16, Panel A)
  or two thirds (Table 4). With cohort fixed effects in place of
  time-of-funding fixed effects, a different specification, it is about a
  quarter (Table A11). The developer-count estimate stays significant with
  the attention terms, at about 62% to 79% of its baseline (Table A15). The comparison group of other software startups speeds up
  against non-software startups (−2.020, Table A8). In the event study
  (Figure A4, 90% intervals) post-release intervals reach about zero; for
  the developer count all six pre-release estimates are positive (Figure
  A3, Panel B). The paper states that alternative explanations "likely
  confound our results" (§5.4).
- Measurement validity: Major concern. Exposure is assigned from
  Crunchbase tags; use of Copilot is not observed. Time to funding is an
  investor's decision timing; incorporation and announcement dates come
  from a database partly filled by the firms themselves, with a recency
  bias the authors document (Appendix A.2). Developers are counted from
  online profiles by job title at the date of funding, which mixes the
  effect with age at funding (Table A13). Outcomes are winsorized at the
  5th and 95th percentiles.
- Precision and reported uncertainty: Minor concern. Standard errors are
  reported, clustered by startup; exposure varies by field and period, and
  the text read does not report clustering at that level. The founder
  heterogeneity, the paper's claim about competitive advantage, rests on
  subgroup estimates with no reported test of their difference. The event
  study uses 90% intervals.
- Conflict of interest: No concern. Authors at a public research institute
  and a university; funding from the European Union's NextGenerationEU
  programme (GRINS project). A conflict-of-interest statement is not
  stated: none was found in the text read, which was read in full. No
  vendor or sponsor link is visible: the data providers (Crunchbase, Revelio
  Labs) supply data and are not described as selling AI coding tools, so a
  funding statement without a conflict statement is no concern.
- Transparency of data, method or code: Major concern. Commercial data
  (Crunchbase, Revelio Labs); data or code availability is not stated: no
  data or code availability statement was found in the text. Several tables
  and captions are inconsistent (see Limitations).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; four
  major concerns (selection, confounding, measurement, transparency).

## What the source does not establish

That any startup used Copilot or another AI tool; that startups built
anything faster; that investors selected better or worse ventures; that
faster-funded startups were more valuable, survived longer or served users
better; that the difference in funding speed was caused by Copilot rather
than by investor attention to AI fields or by the composition of funded
cohorts; that experienced founders gain more, as opposed to having larger
point estimates in smaller subsamples; anything about selection of work
inside established organisations; effects of chat assistants or coding
agents as distinct from Copilot.

## Limitations, conflicts and external validity

Authors (§5.4): "First, we do not directly observe GenAI adoption, which is
a common issue when examining large-scale observational data." Second,
alternative explanations through investor decisions and startup strategies
"can never be completely ruled out". Third, longer-term outcomes such as
survival and exits are not yet observable. §5.3 names one boundary:
"differences in data protection and privacy laws related to GenAI may
result in different outcomes across jurisdictions." The authors
nevertheless expect the results to generalise to other generative AI tools
and other firms.

Internal inconsistencies in the version read: the shares of the three
groups in §3.3 (16.5%, 71.1%, 12.4%) do not match the sample sizes in
Tables 2 and A8 (Derived calculations); Table 4 numbers its last two
columns "(VI)" and "(V)"; §3.4 and Appendix A.1 describe Table A5 as
showing that the groups have "very similar characteristics", while Table
A5 reports significant differences in GitHub accounts, developers, degrees
and founder age, and repeats identical standard errors for different
variables; Appendix A.2 refers to "Panel A of Table A5" for the truncation
test, which is Table A6; Figure A5's caption names "2023Q3" as the
reference quarter, the figure shows 2021Q3; Table A18's note says "eight
months", footnote 7 says eight quarters; a "hot market" is the "top decile"
in Table A1 and Appendix B.3 and "above the median" in the note to Table
A16; GitHub accounts are retrieved "as of May 2025" in Appendix A.1 and "as
of June 2025" in the Figure 2 note. None changes a headline estimate as far
as the text shows.

The population is funded early-stage startups in North America and Europe,
mostly seed and pre-seed, in 2020 to 2023. Funding: "This work was
supported by the European Union – NextGenerationEU, Mission 4, Component
2". No conflict statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 14. No report,
  README, map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of INT-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2024-06, SSRN 4877505, undated PDF with
  creation date 23 March 2026, sha256 prefix `ead389ddafa78f0e`, read
  2026-12-16.
- Search on 2026-12-16: "4877505", "Heller", "Asam", "Startup Funding",
  "Firm-level Productivity" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
  `GLOSSARY.md` and `DOCTRINE.md` at the base `17701c6`: no hit. The #147
  discovery records mention the candidate.
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 14 source reviewer (Claude Opus 5.5,
  `claude-opus-5-5`).
- Proposed independent reviewer: a different model in a clean session
  without the author's notes, opening the original.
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
