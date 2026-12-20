+++
source_ids = ["P-2024-05"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Yeverechyahu, Mayya and Oestreicher-Singer: commit volume and commit types in Python and R packages around the launch of GitHub Copilot (2019 to 2022)

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2409.08379 lists v4 (24 May 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 12

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K49, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 3](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-12-review-3.md),
which the maintainer decided on under the round limit after two reviews
returned `Corrections required`.
See the
[batch 12 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-12-implementation.md).

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).

## Citation, version and access

Doron Yeverechyahu (Coller School of Management, Tel Aviv University),
Raveesh Mayya (Stern School of Business, New York University) and Gal
Oestreicher-Singer (Coller School of Management, Tel Aviv University). *The
Impact of Large Language Models on Open-Source Innovation: Evidence from
GitHub Copilot*. [arXiv:2409.08379v4](https://arxiv.org/abs/2409.08379v4),
24 May 2026; the PDF carries the same date. The abstract page lists v1 (12
September 2024), v2 (13 May 2025), v3 (10 June 2025) and v4. Working paper;
no journal acceptance is stated. The title page says the authors contributed
equally and are listed in reverse order of academic seniority.

Version note. Only **v4** was read here; nothing below describes v1 to v3.
The title page links to a later copy outside arXiv, which was not opened.

Dependence note. It uses the same kind of comparison and the same event as
P-2025-03 (Xu et al.), registered here: GitHub Copilot's 2021 language
support. The samples are drawn differently (the most popular Python
packages and CRAN here; Microsoft-owned repositories there, per that
source's brief), and whether they overlap was not checked. A
language-specific change at the same time would bias both alike. This paper
does not cite that one. It cites Peng et al., registered here as P-2023-01, as an example of
evidence from guided tasks.

**P-2024-05; primary empirical research; difference-in-differences between
matched open-source packages in a language GitHub Copilot supported and one
it did not.** Reviewed object: arXiv **v4**. Read on 2026-12-15: the abstract
page and the v4 PDF (53 pages), downloaded with `curl` and converted with
`pdftotext` in both modes. Read in full: sections 1 and 3 to 6, Tables 2 to
7, Appendix Tables A1 to A10 and B1 to B18, and Appendices C and D. Section
2 (theory) was read for the research questions. Figures 4, 5 and B1 (the
event studies) were rendered and read after independent review 1; the
other figures were read for their captions and notes only. No replication material is linked.

## Research question, design and population

Questions (§2.3): "RQ1: How do LLMs affect the volume of contributions in
open-source innovation?" The second asks whether the effect differs between
"substantive" and "incremental" contributions, and the third whether that
difference varies with project context and model capability.

- **Comparison (§3.1).** Python packages (treated) against R packages
  (control). The paper states that Copilot supported Python and not R, and
  that Copilot "was launched in October 2021". On the reason, footnote 2:
  "the decision to exclude support was strategic, driven by the feasibility
  of corporate licensing and the viability of dedicated customer support."
  No source is cited for that footnote in the text read.
- **Sample (§3.2, §4.1).** The 2,000 most popular Python packages as of 2021
  and the full list of R packages on CRAN, less 348 Python and 7,965 R
  packages not updated in the two years before the launch. Each treated
  package is matched to one control by propensity score on commit activity
  before the launch (nearest neighbour, without replacement): 1,187 pairs.
  Commits are counted per package and quarter.
- **Period.** §1 gives October 2019 to December 2022; §3.2 gives October
  2019 to October 2022. The period is meant to end at ChatGPT's release;
  with the December 2022 end given in §1 and §6.3 the last quarter would
  include it.
- **Contribution types (§3.3).** Two classifications. By code: "we classify
  a commit as a substantive contribution only if there is a positive net
  addition of functions across all files in the commit"; a function is found
  by a text pattern such as "def" in an added line (Appendix D). By commit
  message: GPT-4o assigns one of five categories, of which "Code
  Development" stands for substantive and "Maintenance" for incremental
  work. Maintenance includes bug fixes, clean-up, dependency changes,
  refactoring and merges (Appendix C).
- **Estimators (§4).** Two-way fixed effects on the unbalanced panel, the
  same on a balanced panel, and synthetic difference-in-differences.
  Standard errors are clustered by package.
- **Second design (§4.3).** The same Python packages in an earlier window
  (2016 Q2 to 2018 Q4) serve as their own controls for 2020 Q2 to 2022 Q4.
- **Third design (§5.4.1).** Rust (supported) against Haskell (not
  supported): 1,373 matched pairs.
- **Not measured.** Whether any contributor used Copilot; who the
  contributors were; the size, correctness or later fate of a commit; why a
  change was made or whether it was wanted; anything inside an
  organisation.

## Directly observed findings

- **More commits in Python packages than in matched R packages after the
  launch (favourable for volume; significant).** Locator: §5.1 and Table 3.
  Quote: "Copilot increases commits by 6.816 per quarter in the TWFE
  specification (p<0.001), a 39.55% increase relative to the pre-treatment
  mean of the treated group of 17.235 commits per quarter". Balanced panel:
  5.496 (31.89%). Synthetic difference-in-differences: 4.894 (28.40%).
- **The within-Python design gives smaller estimates, significant at lower
  levels.** Locator: §5.1 and Table 3, columns 4 to 6. 4.638 commits
  (27.13%, p<0.01), 4.328 (25.31%, p<0.05) and 3.431 (20.07%, p<0.05).
- **Both commit types rise by the code classification; the rise in counts is
  larger for commits that add no function.** Locator: §5.2.1 and Table 4,
  Panel A. Commits adding a function: 0.800 (standard error 0.190), 0.626
  and 0.600. Commits adding none: 6.016 (0.761), 4.870 and 4.226. All are
  marked p<0.001. Quote: "both contribution types increase, with larger
  effects for commits without new functions."
- **Both commit types rise by the message classification; the rise in counts
  is larger for maintenance.** Locator: §5.2.2 and Table 5, Panel A. Code
  development: 1.472 (0.257), 1.270 and 1.105. Maintenance: 2.299 (0.371),
  2.023 and 1.873. All are marked p<0.001. Quote: "As with the function
  analysis, both contribution types increase and the effect is larger for
  the more routine activity (maintenance)."
- **The difference between types is tested on counts, for two estimators.**
  Locator: Appendix Tables A2 and A3. The added effect for commits without
  a new function is 4.979 (0.653) and 4.244 (0.697); for maintenance against
  code development it is 0.822 (0.267) and 0.753 (0.280). The columns are
  two-way fixed effects, unbalanced and balanced. The text read reports no
  such test for the synthetic estimator or for the within-Python design.
- **In the within-Python design the estimates by type are less precise.**
  Locator: Tables 4 and 5, Panel B. Commits adding a function: 1.069
  (0.439, p<0.05), 0.795 (0.490, no significance mark) and 0.575 (0.341,
  marked "+"). Commits adding none: 3.606 (1.323), 3.511 (1.534) and 2.722
  (1.400, marked "+"). Code development: 1.404 (0.536), 1.351 (0.618) and
  0.835 (0.404). Maintenance: 2.349 (0.775), 2.356 (0.904) and 2.010
  (0.931).
- **In logarithms both types rise, and the ordering is the same for Python
  against R.** Locator: §5.4.3, Appendix Tables A5 and A6. Quote: "commits
  with a new function definition increase by 0.186", which the paper
  converts to 20.43%, against 0.397 (48.73%) for commits without one; code
  development 0.191 (21.05%) against maintenance 0.259 (29.57%).
- **For Rust against Haskell the count results have the same ordering and
  the logarithmic coefficients are close to each other.** Locator: §5.4.1,
  Appendix Tables B2 to B4, B8 and B9. Total commits: 5.583 (1.081), 4.062
  and 3.458. Adding a function: 1.879 (0.284); adding none: 3.704 (0.841).
  Code development 1.755 (0.306); maintenance 2.330 (0.409). In logarithms:
  0.094 (0.019) against 0.099 (0.025) by code, and 0.093 (0.018) against
  0.114 (0.021) by message. The paper describes the logarithmic results for
  this pair as "consistent". The difference in counts is tested in Appendix
  Tables B15 and B17 (1.905, standard error 0.618; 0.678, standard error
  0.222).
- **Effects are larger in packages with above-median activity before the
  launch.** Locator: §5.3.1 and Table 6. For low-activity Python packages
  the text gives 0.276 and 1.915 (function added, not added) and 0.254 and
  0.676 (code development, maintenance); for high-activity packages the
  totals are 1.178, 9.857, 2.596 and 3.768. On the balanced panel the
  low-activity estimates for function-adding commits (0.093, standard error
  0.063) and for code development (0.086, standard error 0.072) carry no
  significance mark; those for commits adding no function (1.279) and for
  maintenance (0.473) do. For Rust against Haskell the
  low-activity coefficients are −0.011 (0.050), 0.115 (0.120), −0.075
  (0.048) and 0.003 (0.078), none marked significant, and the added effects
  for high-activity packages are 3.846, 7.301, 2.878 and 3.583 (Appendix
  Table B5).
- **After the model upgrade of June 2022 the estimates rise further; by
  message classification the further rise is significant for maintenance
  and not for code development in Python against R.** Locator: §5.3.2 and
  Table 7. Quote: "the additional effect on code development is not
  statistically significant (0.288), while maintenance sees a statistically
  significant further increase (0.948)." By code the further rises are 0.345
  (0.157) and 1.762 (0.717). For Rust against Haskell the further rise is
  marked significant for both message categories: 0.538 (0.178) for code
  development and 0.751 (0.291) for maintenance (Appendix Table B6).
- **More package releases (favourable; 5% level).** Locator: §5.4.2 and
  Appendix Table A4. 0.094 (0.046), 0.100 (0.044) and 0.120 (0.041) more
  releases per quarter at a mean of 0.936, which the paper gives as 10.04%,
  10.68% and 12.82%. For Rust against Haskell: 0.069, 0.062 and 0.059, each
  marked p<0.05 (Appendix Table B7).
- **Results hold when the first three quarters are dropped or the start is
  moved to June 2021.** Locator: §5.4.4, §5.4.5, Appendix Tables A7 to A10.
  Quote: "The coefficients in these models are generally larger than in our
  main specification".
- **The message classifier agrees with human annotators on about four
  messages in five.** Locator: Appendix C and Table C1. GPT-4o: agreement
  79.50%, Cohen's kappa 0.72, on 200 Python and 200 R commit messages tagged
  by three annotators. Quote: "The Cohen’s Kappa is above 0.6 for gpt4o and
  deepseek models". How the three annotators' tags were combined, and their
  agreement with each other, are not stated. No comparable check of the
  function detector is reported in the text read.

## Derived calculations

Recomputed by script. 0.800 + 6.016 = 6.816 and 1.879 + 3.704 = 5.583, the
totals in Tables 3 and B2. 1.472 + 2.299 = 3.771, so 3.045 of the 6.816
additional commits (44.7%) fall in the three message categories the paper
does not report (documentation and style, testing and quality assurance,
other). exp(0.186) − 1 = 20.4%, exp(0.397) − 1 = 48.7%, exp(0.191) − 1 =
21.0%, exp(0.259) − 1 = 29.6%; for Rust against Haskell exp(0.094) − 1 =
9.9%, exp(0.099) − 1 = 10.4%, exp(0.093) − 1 = 9.7% and exp(0.114) − 1 =
12.1%. Sample flow: 2,000 − 348 = 1,652 eligible Python packages, of which
1,187 are matched; 29,050 observations over 2,374 packages is 12.2 quarters
per package, and 24,739 / 13 = 1,903 packages in the balanced panel.

Share of the increase against share of the level, using the pooled sample
means in Appendix Tables A1 and B1 (both languages of a pair, all
quarters; the paper gives pre-launch means only for total commits).
Commits without a new function are 13.40 / 15.91 = 84.2% of Python and R
commits and 6.016 / 6.816 = 88.3% of the estimated increase. For Rust and
Haskell they are 6.56 / 8.90 = 73.7% of commits and 3.704 / 5.583 = 66.3%
of the increase. Maintenance is 6.41 / (3.22 + 6.41) = 66.6% of the two
reported message categories for Python and R and 2.299 / 3.771 = 61.0% of
their increase; for Rust and Haskell 3.93 / (2.13 + 3.93) = 64.9% and 2.330
/ (1.755 + 2.330) = 57.0%. These ratios are the repository's, on pooled
means, and carry no interval.

## Source-author interpretation

Abstract (verbatim): "we find that Copilot availability increases the volume
of open-source contributions by 28 to 40 percent. The increase in
incremental contributions is significantly larger than the increase in
substantive contributions across all specifications."

§6.1: the authors read the pattern as a "compositional shift" in which
language models "accelerate the exploitation of established codebases and
conventions" and contribute "comparatively less to the exploratory work
that generates novel functionality." They attribute it to models working
better where existing code and discussion define the problem, and expect
the gap to grow as models improve "unless incentives for substantive
feature creation are introduced."

The authors use causal verbs for difference-in-differences estimates and
call the split between languages "exogenous". They also write (§4.1): "the
choice for the package to be on a programming language is likely
endogenous."

## Repository interpretation

The paper compares packages by the language they are written in. After
October 2021, matched Python packages receive more commits than R packages,
and Rust packages more than Haskell packages; the same Python packages also
receive more commits than the pattern of 2016 to 2018 would give. Commits of
each type the paper reports rise. Nothing in the data says which commits
were written with Copilot.

The paper's main claim concerns composition: incremental work rises more
than substantive work. The tests of that difference compare increases in
counts between categories of different size. Commits that add no function
are about five times as frequent as commits that add one for Python and R,
and about three times for Rust and Haskell (pooled means, Appendix Tables
A1 and B1), so an equal proportional rise in both would also give a larger rise
in counts for the first. The logarithmic models are the paper's
proportional evidence. For Python against R they show a larger rise for the
incremental category under both classifications (0.397 against 0.186; 0.259
against 0.191). For Rust against Haskell the two coefficients are close
(0.099 against 0.094; 0.114 against 0.093), with standard errors of about
0.02, and the text read reports no test of the difference between
logarithmic coefficients for either pair. On this reading the proportional
shift towards incremental work is clear for Python against R under the
function classification (0.397 against 0.186; the 95% intervals, computed
here from the standard errors, do not overlap), is in the same direction
but untested under the message classification (0.259 against 0.191; the
intervals overlap), and is not established for Rust against Haskell. The abstract's phrase "across all
specifications" covers the ordering of the count estimates; the difference
is tested in four tables, all with two-way fixed effects.

"Substantive" is measured by proxy. Under the first classification a commit
is substantive when it adds more function definitions than it removes; a
commit that rewrites the body of an existing function is incremental by
construction, whatever it took to write. Under the second, a language model
reads the commit message, and agrees with human annotators on 79.5% of 400
messages. The two classifications give the same ordering, and neither
measures the paper's construct, the cognitive input a task demands, which
the authors say they cannot observe.

The period ends in 2022 and the tool is code completion. The authors mark
both limits.

The total-volume result also concerns the coding-node cards of cluster C1.
Routing it there is left to the final verification of this intake; C1
matrices are not changed in this PR.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| INT-1 | Cannot distinguish (indirect; weak) | The card concerns admission of weakly justified initiatives where selection rewards activity, and predicts lower realised value per invested effort. The source's nearest observation is the mix of commits in open-source packages after Copilot became available for their language: commits of both reported types rise, and maintenance and non-function-adding commits rise by more in counts. Justification, the selection practice, effort and value are not measured; contributors choose their own work; and a maintenance commit is not a weakly justified one. |
| ALT-3 | Cannot distinguish (indirect; weak) | The card says that changed work scope, useful experiments or counting differences explain a gap between activity and output. The source shows that the mix of commit types differs after the launch, so commit counts before and after do not count the same kind of work. It measures no output or value against which a gap could be judged. |
| ALT-5 | Context | Estimates differ by language pair, by project activity and before and after a model upgrade. Exposure is the language of the package, not use of the tool. |
| DEBT-1 | Context | Maintenance commits include bug fixes, refactoring and dependency changes, which the source does not separate. A count of maintenance commits is not a stock of obligations or a later cost. |
| HUM-1 | Context | The authors propose that language models lower the cost of comprehending existing code. Comprehension is not measured; the authors say they cannot observe developers' cognitive processes. |

**Source hypothesis comparison.** INT-1 predicts that cheaper building
admits more weakly justified work; ALT-3 predicts that the work itself
changes in scope or kind, so that counts mislead. The source finds more
commits of each reported type and a larger rise in counts for the routine
types, with a proportional shift for one language pair that is clear under
one of the two classifications, and close logarithmic coefficients for the
other pair. That is evidence that the mix of
recorded work changed, which both cards can accommodate. The source has no
measure of why work was admitted or what it was worth, so it cannot
separate them.

## Source strength

- Source kind: study (working paper; no peer review stated).
- Design (studies): quasi-experimental. Difference-in-differences between
  matched packages in supported and unsupported languages, with package and
  quarter fixed effects; a within-language design with an earlier period as
  control; a second language pair.
- Selection: Major concern. The treated pool is the 2,000 most popular
  Python packages and the control pool is every CRAN package, each less the
  inactive ones. Of 1,652 eligible Python packages 1,187 are matched; the
  text read does not say why the others are not, and reports no table
  comparing matched treated and control packages. The Rust and Haskell flow
  is given only as starting pools and matched pairs. Results are reported
  for both the unbalanced and the balanced panel.
- Confounding: Major concern. Exposure is assigned by language, and use of
  Copilot is not observed. The design assumes that, without Copilot, Python
  and R packages (or the two eras of Python) would have moved alike. Lead
  coefficients are not tabulated. In the cross-language event study (Figure
  4, total commits only, 99% intervals) the pre-launch point estimates rise
  from about −3.5 eight quarters before the launch to 0 at the reference
  quarter, with every interval including zero; the values are read off the
  rendered figure and are approximate. No event study by contribution type
  is shown for this design; the synthetic difference-in-differences plots
  by type (Figures A1 and A2) were read for captions only. In the temporal-control event studies (Figure
  5, 95% intervals) the pre-launch point estimates for commits without a
  new function and for maintenance lie below zero throughout; one interval
  (three quarters before the launch, commits without a new function)
  reaches zero at most and by the reviewer's measurement excludes it, while
  the paper states that parallel trends hold for all contribution types; the Rust and Haskell event study (Figure B1)
  shows no steady rise before the launch. That R contributors lacked
  comparable assistance is stated by the authors without a cited source.
  Three designs with different assumptions give estimates of the same sign,
  which limits this concern and does not remove it.
- Measurement validity: Major concern. Commit counts come from the GitHub
  API. The paper's construct, the cognitive demand of a contribution, is
  represented by two proxies. The function rule (a text pattern such as
  "def" in an added line, net of removed definitions; Appendix D) has no
  reported check; by construction it counts a commit that adds test
  functions or extracts a helper as substantive and a rewrite of an
  existing function as incremental. The message classifier agrees with
  human annotators on 79.5% of 400 Python and R messages over five
  categories (kappa 0.72); its agreement on the two categories used, and on
  Rust and Haskell messages, is not reported. Whether commits by automated
  accounts were removed is not stated.
- Precision and reported uncertainty: Minor concern. Clustered standard
  errors and significance marks are reported in tables without intervals;
  the event-study figures show 99% (Figures 4 and B1) and 95% (Figure 5)
  intervals. The
  difference between contribution types is tested on counts only. Several
  within-Python estimates are significant at 5% or 10%, and one is not
  marked.
- Conflict of interest: No concern. University authors; funding from the
  European Union's Horizon 2020 programme and a university research centre
  (located on the title page: read in the original on 2026-12-17, v4 PDF;
  not recorded elsewhere in this brief). A conflict-of-interest
  statement is not stated: none was found in the title page or the text
  read. No vendor or sponsor link is visible, so a funding statement without
  a conflict statement is no concern.
- Transparency of data, method or code: Major concern. Data or code
  availability is not stated: no data or code availability statement was
  found in the text. The classification prompt,
  model settings and function-detection rules are printed in appendices.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; four
  major concerns (selection, confounding, measurement, transparency).

## What the source does not establish

That any contributor used Copilot, or how much; that the additional commits
were valuable, wanted, correct or retained; that additional maintenance
commits were unjustified, or that they were upkeep caused by earlier
AI-assisted changes; a proportional shift towards incremental work in the
Rust and Haskell pair, or under the message classification for Python and
R; anything about how organisations select work;
effects of chat assistants or coding agents, which postdate the sample.

## Limitations, conflicts and external validity

Authors (§6.3): "Not every contributor to Python packages necessarily used
Copilot during our study period, meaning our estimates likely represent a
lower bound of the true effect." "Generalizing these findings beyond
open-source also requires caution". And: "we cannot directly observe the
cognitive processes of individual developers as they interact with LLM
tools." They also leave open whether the difference arises from the tool or
from developers choosing tasks where it helps.

Internal inconsistencies in v4: the data period ends in December 2022 in §1
and October 2022 in §3.2; the temporal-control commits number 272 thousand
in §1 and 273,000 in §3.2; the corpus is "roughly 720 million tokens" in
§3.3.2 and about 638 million input plus 60 million output tokens in
Appendix C. None changes a reported estimate.

The packages are popular or actively maintained open-source libraries in
four languages. Funding: "G. Oestreicher-Singer gratefully acknowledges the
funding from the European Union’s Horizon 2020 research and innovation
program (#759540)." The second author acknowledges the Center for Global
Economy and Business at NYU Stern. No conflict statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 12. No report,
  README, map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of INT-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2024-05, arXiv v4 (24 May 2026; first
  submitted 2024-09-12), read 2026-12-15.
- Search on 2026-12-15: "2409.08379", "Yeverechyahu", "Oestreicher",
  "Open-Source Innovation" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
  `GLOSSARY.md` and `DOCTRINE.md` at the base `54d39ae`: no hit. The #147
  discovery records mention the candidate.
- Trace and script: [batch 12 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-12-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 12 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Reviews 1 and 2 (Claude Opus 5.5): **Corrections required**;
  [record 1](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-12-review-1.md),
  [record 2](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-12-review-2.md).
  The findings are applied in this text.
- Maintainer's decision under the round limit, 2026-12-15, in the project
  thread: a third review of the corrected text.
- Review 3 (Claude Opus 5.5, head `b25cb86`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-12-review-3.md).
  Of its non-material observations, 1, 4 and 6 were applied afterwards\n  without a further review; 2 and 3 were not applied; 5 was not accepted\n  (see the implementation record).
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
