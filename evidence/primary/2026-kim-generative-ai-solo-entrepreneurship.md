+++
source_ids = ["P-2026-23"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Kim, Kang and Song: product launches on Product Hunt before and after ChatGPT, solo founders against teams

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2605.10291 lists v1 (11 May 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 6

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K23, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-review-2.md),
which followed the corrections from review 1. See the
[batch 6 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-implementation.md).

Each finding below carries a locator and a verbatim quote, as the method
change approved in [#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)
(E7) will require.

## Citation, version and access

Hyunso Kim, Hyo Kang and Jaeyong Song (SNU Business School, Seoul National
University). *Generative AI Fuels Solo Entrepreneurship, but Teams Still Lead
at the Top*. [arXiv:2605.10291v1](https://arxiv.org/abs/2605.10291v1), 11 May
2026 (the title page is dated May 12, 2026), the only version listed on
2026-12-15. Working paper; no venue is stated. A published version was not
searched for.

Dependence note: the C2 Candidate Register describes this study as a
"Partial replication of K22's entry finding (same platform)". K22 is
registered as P-2025-20 (#147 batch 12). The two use the same platform and
must not be counted as independent observations of entry.

**P-2026-23; primary empirical research; before-and-after comparison of two
groups on one platform.** Reviewed object: arXiv **v1**. Read on 2026-12-15:
the abstract page and the v1 PDF (40 pages), downloaded with `curl` and
converted with `pdftotext` in both modes. Read in full: sections 1 to 7,
Appendix B (supplementary methods) and Appendix C (Figures A1 to A6 through
their notes, Tables A1 to A7). Appendix A (platform description) was read for the
passages on updates and ranking. The reference list was not read. Figures were read through the numbers
printed in them, their notes and the text.

## Research question, design and population

Question (§1): "does generative AI change who enters entrepreneurship, and
what are the implications for the quality of new ventures?"

- **Data (§3).** Product Hunt, a site where makers publicly launch digital
  products. "The sample includes 160,143 product launches." Monthly data from
  April 2020 to July 2025; yearly data from 2019 to 2025. How the data were
  obtained, and whether the sample is every launch in the window, is not
  described in the text read. Appendix A gives the platform's total since
  2013 as "more than 315,000 products".
- **Exposure (§5).** A date, not observed use: "the public release of
  ChatGPT-3.5 in November 2022 as a shock". No launch is identified as built
  with or without AI.
- **Groups (§4).** Solo (one listed maker) against team (two or more). Both
  groups were exposed to the release; the design estimates how differently the
  two changed.
- **Entry model (§5, Equations 1 and 2).** Difference-in-differences on log
  monthly launch counts, two groups by 64 months (128 observations), group and
  month fixed effects, standard errors clustered by month, with an event study
  by calendar year. "Identification relies on the assumption that absent the
  introduction of ChatGPT, solo and team entry would have followed parallel
  trends."
- **Outcome measures (§4).** "One-shot" entry: "no subsequent updates within
  12 months of its initial launch", on the platform. Distinctiveness: rarity of
  a product's tag combination among products launched the same day. Quality:
  the share of team launches within the daily Top 10, Top 30 and Top 50 of the
  platform's ranking, which reflects upvotes and engagement, compared before
  and after (Equation 3).
- **Not measured.** Revenue, users, funding, survival beyond platform updates,
  cost or effort per launch, and whether any launch met a validated need.

## Directly observed findings

- **Launches rose after the release.** Locator: §6.1. Quote: "rising by 40%
  from 29,326 in 2022 to 41,169 in 2023, and continued to grow toward twice
  its pre-release level by 2025". Table A1: monthly mean 1,664.53 before and
  3,339.94 after.
- **Solo launches rose more than team launches.** Locator: §6.1 and Tables A2
  and A3. Quote: "By 2025, solo entry grew nearly 90% more than team entry (β
  = 0.621, p < 0.001)." Pooled over the whole post-period the coefficient is
  0.264 (standard error 0.040; Table A2). Event-year estimates: +0.093 in
  2023, +0.205 in 2024, +0.621 in 2025 (Table A3).
- **A pre-release difference in one year (against the identifying
  assumption).** Locator: note to Table A3. Quote: "the estimate for the year
  immediately preceding the release (event year -1, 2021) is negative and
  statistically significant (-0.105, p = 0.006)." The authors attribute it to
  three months of 2021; without them the estimate is −0.069 (p = 0.053).
- **Larger shift to solo in categories that were team-heavy.** Locator: §6.2,
  Figure 2. Quote: "higher pre-shock solo-founder shares are associated with
  smaller post-shock increases in solo entry (β = −0.324, p < 0.001)".
- **More launches without a follow-up update (adverse for persistence).**
  Locator: §6.3 and Figure 4. Quote: "The one-shot rate among solo ventures
  rises from 95.1% to 97% , more than twice the increase observed for
  team-based ventures in Figure 4b." Figure 4 prints b = 0.009 (p < 0.001) in
  the solo panel and b = 0.004 (p < 0.05) in the team panel. Footnote 3: "the
  baseline one-shot rate is already relatively high at around 95%." The text
  adds: "The magnitude of the effect translates into approximately 215
  additional such entries per year."
- **More distinctive tag combinations among solo launches.** Locator: §6.3,
  Table A4. Quote: "solo ventures experienced approximately 4% larger increase
  in product distinctiveness relative to team ventures in the post-ChatGPT
  period (β = 0.036, p < 0.001". No pre-release difference in the event study
  (Table A5).
- **Team share of the daily Top 10 rose (favourable to teams).** Locator:
  §6.4 and Table A6. Quote: "teams account for the majority of the Top 10,
  with their share even increasing from 50% to 53% (p = 0.006)". Table A6:
  0.497 to 0.530, change 0.033, 95% interval [0.009, 0.056]. Top 30: 0.381 to
  0.395, interval [0.000, 0.029], p = 0.057. Top 50: 0.344 to 0.339, interval
  [−0.018, 0.007], p = 0.389.
- **Within the Top 10, the solo share fell and the share of teams of more
  than five rose.** Locator: Table A7. Solo 0.491 to 0.453 (change −0.038,
  interval [−0.061, −0.014], p = 0.002); teams of two −0.003 (p = 0.723);
  three +0.002 (p = 0.676); four +0.011 (p = 0.010); five +0.006 (p = 0.087);
  more than five +0.020 (p = 0.001). The text's "solo and duo ventures
  experience declines" rests, for teams of two, on a change of −0.3 points
  that is not significant.
- **Distinctiveness gains at entry fade.** Locator: §7. Quote: "these gains in
  distinctiveness at entry fade away gradually." No estimate accompanies this
  sentence; Table A5 shows +0.028, +0.037 and +0.037 for the three post
  years.

## Derived calculations

Recomputed by script. 41,169 / 29,326 = 1.404. exp(0.621) − 1 = 86%, the
paper's "nearly 90%"; exp(0.264) − 1 = 30% for the pooled coefficient. Table
A1 monthly means times 32 months give 53,265 launches before and 106,878
after, 160,143 in total, matching the stated sample. Team share of all
launches from Table A1: 345.75 / 1,664.53 = 20.8% before and 541.50 / 3,339.94
= 16.2% after, a fall of 4.6 points.

Three figures for the change in the team share of all launches do not agree:
§6.4 and Figure 6a give "two percentage points" (−2.0); Table A6 gives 0.342
to 0.191 (−15.1 points) on 22,405 and 58,353 launches, which together are
80,758, about half the sample; Table A1 implies −4.6 points. The paper does
not explain the "All" tier's base. Table A7's counts sum to 6,461 before and
6,703 after against 6,616 and 6,919 Top 10 launches in Table A6, and its solo
share (0.491) is not one minus Table A6's team share (0.497). The one-shot
rise in the text (95.1% to 97%, 1.9 points) is about twice the coefficient
printed in Figure 4 (0.009), and "215 additional such entries per year"
corresponds to neither figure applied to the roughly 33,600 solo launches a
year after the release in Table A1 (0.9% would be about 300, 1.9% about
640).

The team counts implied by the two tables agree (0.497 × 6,616 = 3,288 and
0.530 × 6,919 = 3,667 in Table A6; 6,461 − 3,171 = 3,290 and 6,703 − 3,036 =
3,667 in Table A7), so the difference between them is in solo launches: 155
fewer before and 216 fewer after in Table A7.

A daily Top 10 has ten places. Each window has 974 days, so the 6,616 and
6,919 Top 10 launches analysed are 6.8 and 7.1 per day, about seven of the
ten daily places; the paper does not say why. Appendix A says that "each
update undergoes the same ranking and evaluation process as an initial
launch", and the paper does not say whether updates occupying places were
excluded. In the pre-release window the "All" tier (22,405) exceeds the Top
50 tier (22,196) by 209 launches, against 31,522 after the release, so the
pre-release "All" share (0.342) is in effect the Top 50 share (0.344) and the
"All" comparison is not like for like.

Further inconsistencies: Table A3 reports an estimate for 2019 from monthly
observations, while the monthly data are said to start in April 2020, and
2025 covers January to July only; Table A2's note gives the dependent
variable as "the logarithm of one plus the number", §5 as the logarithm of
the number; the note to Figure A3 classifies categories by the median, §4 by
the mean; §6.4 says "teams account for the majority of the Top 10" where
Table A6's pre-release share is 0.497. These are the brief's observations,
not errors the authors acknowledge.

## Source-author interpretation

Abstract (verbatim): "much of this growth reflects low-commitment,
experimental entry and does not translate into greater representation among
the highest-quality outcomes." §6.3: "Generative AI therefore does not simply
lower the cost of entry, but reshapes entrepreneurial activity by enabling a
more exploratory, trial-and-error approach to idea generation and testing".
§7: "generative AI reallocates, rather than eliminates, constraints in venture
creation. It shifts bottlenecks away from early-stage development and toward
longer-term development and improvement."

## Repository interpretation

On one launch platform, launches roughly doubled after late 2022 and the
increase came mostly from single makers; slightly more of them were not
updated on the platform within 12 months, and teams held a slightly larger
share of the daily top places analysed. The link to generative AI is the date. Nothing
identifies which launches used AI, both groups were exposed, one pre-release
year already differs, and other changes over 2020 to 2025 (the platform's own
rules and ranking, the pandemic period at the start of the window, later
tools) are not examined. The largest solo-against-team gap appears in 2025,
the third year after the release, not at the release.

The quality evidence is narrower than "quality" suggests. A daily Top 10 has
a limited number of places (ten a day, of which about seven a day are in the
analysed sample), so a group whose launches double cannot double its share of
them; the measure shows who occupies the top places, not whether the
added launches were poor. The one-shot rate was already about 95% before the
release, so the reported rise is from very high to slightly higher, and the
absence of an update post within 12 months is a platform behaviour, not abandonment of a
product. The authors read the same pattern as experimentation, which is a
benefit under one account and waste under another; the paper measures neither
learning nor cost. The inconsistencies between the text and Tables A6 and A7
do not touch the Top 10 result but leave the "All" comparison unusable.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| INT-1 | Cannot distinguish (indirect; weak) | The card predicts more admission of weakly justified initiatives where selection rewards activity, with poorer need-to-admission fit or lower value per invested effort. The source observes more launches after a date, most from single makers, a slightly higher share not updated within 12 months, and no gain in solo representation at the top. That is the direction the card predicts for admissions, but AI use, the selection incentive, need and effort are all unobserved, and the card itself says "Marketplace activity is not a measurement of intent quality." The register's "May support INT-1" is not adopted as a direction. |
| ALT-3 | Cannot distinguish (indirect; weak) | More short-lived launches with more unusual tag combinations is what useful, cheap experimentation would look like, and the authors interpret it so. No learning, reuse or later outcome of an experiment is measured, so the pattern does not show the experiments were useful. |
| ALT-5 | Context | The before-and-after contrast is exposed to other changes over five years and shows a significant difference in one pre-release year; the solo-against-team contrast compares two exposed groups. |
| ALT-1 | Context | Teams' share of the daily Top 10 rose by 3.3 points (interval 0.9 to 5.6) while solo launches doubled. The authors read this as limits to substituting AI for co-founders; with a limited number of daily places and no measure of use, it shows who ranks highest on one platform. |
| ALT-4 | Context | The rank comes from "a platform-weighted algorithm that incorporates the number and velocity of user upvotes as well as user engagement" (§4). Larger teams may gather votes through larger networks whatever the product's quality, so the rank result may reflect discovery and attention as well as quality. The source does not separate these. |

**Source hypothesis comparison.** INT-1 predicts that cheaper building admits
more weakly justified initiatives and lowers value per effort; ALT-3 predicts
that the extra activity is useful experimentation; ALT-4 would place any gap
after delivery, in demand. The source observes more entry, slightly lower
persistence and unchanged or lower top representation for the group that grew.
INT-1 and ALT-3 both predict more low-commitment entry; they differ on whether
the attempts taught anything worth their cost, which the source does not
measure. It therefore does not decide between them, and it cannot attribute
the rise to cheaper implementation as distinct from other changes after 2022.

## Source strength

- Source kind: study (working paper, not peer reviewed as far as the text
  shows).
- Design (studies): quasi-experimental for the entry and distinctiveness
  results: difference-in-differences and event study around a release date,
  comparing two groups that were both exposed (Tables A2 to A5). Descriptive
  for the one-shot and rank-tier results: before-and-after comparisons
  within each group (Figure 4) or of the team share of the ranked places
  (Tables A6 and A7), with no comparison group.
- Selection: Major concern. How the 160,143 launches were obtained and
  whether they are every launch in the window is not stated; the ranking
  analyses use 22,405 and 58,353 launches (42% and 55% of the Table A1
  totals) without a stated reason; one platform whose users choose to launch
  there.
- Confounding: Major concern for the entry, distinctiveness, one-shot and
  rank-tier results alike. Exposure is a calendar date; no untreated
  group; a significant pre-release difference in 2021; no control for platform
  changes or other shocks. In the entry model month fixed effects absorb a
  shock common to both groups, but not one that affects solo and team
  launches differently; the one-shot outcome is a plain
  before-and-after comparison per group, exposed to any common shock, and
  the rank-tier outcome is a before-and-after change in a team share,
  exposed to anything that changes who ranks, such as changes in the
  platform's ranking or audience. The placebo
  tests permute group labels.
- Measurement validity: Major concern. Use of AI is not observed; quality is a
  rank among a limited number of daily places, about seven of ten of which
  are in the analysed sample; persistence is the absence of an
  update post; team size is the number of makers listed; some table figures
  disagree with the text.
- Precision and reported uncertainty: Minor concern for the entry and
  distinctiveness estimates: standard errors and p-values are reported (for
  example 0.264, standard error 0.040, Table A2); 128 group-month
  observations for the entry model. Minor concern for the one-shot result:
  Figure 4 prints a coefficient and p-value per group (b = 0.009, p < 0.001;
  b = 0.004, p < 0.05) and no interval or standard error for the coefficient
  (the quarterly shares plotted in Figure 4 carry 95% Wilson intervals, and
  Appendix B2 says standard errors are clustered by entry quarter but does not
  print them), and there is no estimate beyond those printed in Figure 4. Minor concern for the rank-tier
  results: 95% intervals are reported, and they are wide relative to the
  estimates (Top 10 change 0.033, [0.009, 0.056]; Top 30 [0.000, 0.029];
  Table A6).
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: the paper has no funding or conflict statement (none on the
  title page or in the end matter of the v1 PDF; read in the original on
  2026-12-17; not recorded elsewhere in this brief). University authors; no
  vendor or sponsor link is visible.
- Transparency of data, method or code: Major concern. No data or code is
  offered, and how the platform data were collected is not described in the
  text read.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental for the
  entry and distinctiveness results, descriptive for the one-shot and
  rank-tier results; four major concerns (selection, confounding,
  measurement, transparency) for each.

## What the source does not establish

That generative AI caused the rise in launches; that any given launch used
AI; that the added launches were weakly justified, or that they were useful
experiments; value, revenue, users or survival of any venture; effort or cost
per launch; anything about selection of initiatives inside established firms;
effects outside one platform for digital products.

## Limitations, conflicts and external validity

Authors (§7): "this study examines entrepreneurial activity within a single
digital platform focused on software product launches, which may not fully
capture venture creation in other sectors or later-stage business outcomes.
Accordingly, generalization should be made with caution." They also note that
not all launches correspond to incorporated firms (§1). Not discussed by the
authors: the limited number of top places; why the ranked sample is smaller
than the full sample; other changes on the platform; the
unobserved use of AI. No funding statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 6. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of INT-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.
- Note of 2026-12-16 (#147 follow-up): the register's Intent text states that the solo share of the daily Top 10 fell (0.491 to 0.453, Table A7), where the INT-1 row of this brief says "no gain in solo representation at the top".

## Repository integration audit

- Source ID and exact version: P-2026-23, arXiv v1 (2026-05-11), read
  2026-12-15.
- Search on 2026-12-15: "2605.10291", "Solo Entrepreneurship", "Product
  Hunt", "Hyunso" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
  `GLOSSARY.md` and `DOCTRINE.md` at the base `5df87e7`. No use before this
  PR; the #147 discovery records mention the candidate.
- Trace and script: [batch 6 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 6 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `86673e5`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `d9c5ca1`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-review-2.md).
  Its non-material observations were applied afterwards without a further
  review.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
