+++
source_ids = ["P-2025-20"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Cao and Bhatia: first-time venture launches, one-year survival and financing by product-category exposure to AI coding (Product Hunt, 2021 to 2024)

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2511.06545 lists v3 (8 September 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 12

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K22, routed "Accept for Flow A" in the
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

Ruiqing Cao (Stockholm School of Economics) and Abhishek Bhatia (Copenhagen
Business School). *AI Coding Tools and Digital Entrepreneurship: The Role of
Software Expertise*. [arXiv:2511.06545v3](https://arxiv.org/abs/2511.06545v3),
8 September 2026; the PDF is dated 10 September 2026. The abstract page
lists v1 (9 November 2025), v2 and v3. Working paper; no journal acceptance
is stated.

Version note. The C2 Candidate Register records that the versions differ
materially and that v1, under an earlier title, reported different headline
figures. Only **v3** was read here; nothing below describes v1 or v2, and
the register's v1 figures were not checked.

Dependence note. The paper cites Demirer, Musolff and Yang, registered here
as P-2026-01, for the statement that task-level gains translate only partly
into product releases; it uses that study as an argument, not as data.
P-2026-23 (Kim, Kang and Song), registered here, also studies launches on
Product Hunt around the arrival of generative AI, with a different design;
this paper does not cite it. The two draw on the same platform and must not
be counted as independent observations of entry.

**P-2025-20; primary empirical research; difference-in-differences across
product categories with different exposure to AI coding.** Reviewed object:
arXiv **v3**. Read on 2026-12-15: the abstract page and the v3 PDF (56
pages), downloaded with `curl` and converted with `pdftotext` in both modes.
Read in full: sections 1 to 5, Tables 1 and 3 to 8, Appendix Tables A2 and
A4, Appendix Table A5 (after independent review 1) and Appendix B. Table 2,
Figure 1 and the other appendix figures and tables were read for their
captions and notes only; of the classification prompt (Appendix Table A1)
only the instruction quoted under Source strength was read. No replication material is linked.

## Research question, design and population

Questions (§1): "First, how does AI coding tools affect the entry, survival,
and financing of new ventures? Second, how does founders’ software expertise
shape ventures’ strategic responses to AI coding tools and their subsequent
performance?"

- **Sample (§3.2, Appendix B).** First-time launches on Product Hunt between
  2021Q1 and 2024Q4 by ventures for which most listed makers could be
  matched to career histories: 41,487 ventures, of which 33,155 have their
  own website and enter the venture-level analyses. Launch data are linked
  to website traffic (Semrush), financing (PitchBook) and founders' careers
  (Revelio Labs).
- **Exposure (§3.3.1).** About 60,000 launches from before mid-2022 are
  grouped into 310 product categories by clustering text embeddings. A
  language model scores up to 15 sampled products per category from 0 to 4
  for how far AI-assisted development could build them; the category takes
  the median, grouped as minimal, partial or full exposure. Quote (§1): "The
  resulting measure captures variation across product categories’ overall
  exposure (Felten et al., 2021) to AI coding, rather than across ventures’
  adoption or usage of specific AI tools which cannot be observed in our
  data."
- **Timing (§3.3.2).** Treatment starts in 2022Q4, about three months after
  GitHub Copilot became generally available.
- **Outcomes.** Log number of first-time launches per category and quarter;
  share of launches with a founder recently employed in a software role;
  survival, defined as at least 50 monthly website visits one year after
  launch; log of one plus venture financing in millions of dollars raised
  within a year, analysed only among ventures that survived a year.
- **Models.** Two-way fixed effects with standard errors clustered by
  product category; yearly interaction terms and an event-study figure as
  checks on prior trends.
- **Not measured.** Use of any AI tool by any venture; revenue, profit or
  product quality; how launches were selected or justified; anything inside
  established organisations.

## Directly observed findings

- **More first-time launches in exposed categories (adverse or favourable
  depending on the reading; significant).** Locator: §4.1.1 and Table 3.
  Quote: "In Model 1, partial or full AI coding exposure increases the
  number of new ventures launched after treatment by 21% (p = 0.002)." The
  coefficient is 0.205 (standard error 0.067) on the log count. The 2021
  interaction is −0.017 (0.063). For full against partial exposure the
  paper describes the post-treatment event-study estimates (Figure 1) as
  "close to zero in the bottom" panel, so the entry increase is not shown to
  grow beyond partial exposure.
- **A larger share of launches by founders with software experience
  (significant at 5%).** Locator: §4.1.2 and Table 4. The share rises by 5.1
  percentage points more in exposed categories (coefficient 0.051, standard
  error 0.025; average share 0.343). The yearly coefficients are 0.044
  (0.031) for 2021, 0.081 (0.037) for 2023 and 0.059 (0.035) for 2024,
  against 2022 as the reference year.
- **Lower one-year survival in exposed categories (adverse).** Locator:
  §4.2.1 and Table 5. Quote: "Model 1 shows that in the post-treatment
  period, the probability of ventures surviving one year after first launch
  suffered declines of 3.5% (p=0.050) in partially exposed categories and a
  larger 5.8% (p=0.003) in fully exposed categories." The coefficients are
  −0.035 and −0.058 on a 0/1 outcome with a mean of 0.424, so they are
  percentage points. With venture controls they are −0.031 (0.019, no
  significance star) and −0.051 (0.020).
- **Founders' software experience offsets the survival decline under partial
  exposure only (mixed; 10% level).** Locator: §4.2.2 and Table 6. The
  triple interaction for partial exposure is 0.069 (0.036), which the text
  reports with p = 0.057; for full exposure it is 0.011 (0.037). Quote:
  "However, we do not find a commensurate moderating effect for" full
  exposure. In the split sample with a software-experienced founder the
  coefficients are 0.007 (0.033) for partial and −0.048 (0.035) for full
  exposure, neither significant; without one they are −0.051 (0.020) and
  −0.057 (0.021).
- **More financing among ventures that survived a year (favourable;
  conditional on survival).** Locator: §4.3.1 and Table 7. Coefficients on
  the log of one plus funding in millions: 0.036 (0.021) for partial and
  0.068 (0.020) for full exposure; outcome mean 0.032. Of the survivors,
  3.8% raised any venture financing in the year.
- **The financing increase is concentrated among ventures with a
  software-experienced founder (favourable for that group; not significant
  for the rest).** Locator: §4.3.2, Table 8 and Appendix Table A5. With such
  a founder: 0.110 (0.037) and 0.145 (0.038); the pooled triple interactions
  are 0.095 (0.040) and 0.098 (0.039). Without one: −0.006 (0.020) and 0.022
  (0.019); the 95% interval for full exposure runs from about −0.015 to
  0.059. Quote: "By contrast, exposure to AI coding has no effect on venture
  financing when no founder has prior software experience." That sentence is
  the authors'; the estimates are not significant, which does not show the
  absence of an effect. In the robustness sample without founders from top
  engineering universities (Appendix Table A5, column 6), the full-exposure
  estimate for ventures without a software-experienced founder is 0.038
  (0.017), significant at 5%.
- **Founder characteristics of entrants do not move towards weaker
  credentials on the measures tried (limits one adverse reading).** Locator:
  §4.4.1 and Appendix Table A4. No significant differential change in the
  share of solo (−0.005, 0.017) or serial founders (0.002, 0.023), which the
  authors call "no differential change"; the share with a degree from a top engineering
  university rises by 3 percentage points (p = 0.011) and the share with
  employment in a leading startup ecosystem by 4 (p = 0.098); the share with
  a female founder falls by 3.6 points (p = 0.061).
- **Exposure is associated with products described as built around AI, for
  ventures with a software-experienced founder (authors' mechanism).**
  Locator: §4.4.3 and Appendix Table A8. The outcome is a score from a
  language model reading the product description.

## Derived calculations

Recomputed by script. exp(0.205) − 1 = 22.8% (the paper says 21%). The
survival coefficients as shares of the mean survival rate: 0.035 / 0.424 =
8.3% and 0.058 / 0.424 = 13.7%; with controls 0.031 / 0.424 = 7.3% and
0.051 / 0.424 = 12.0%. 0.051 / 0.343 = 14.9% of the average
software-experienced share. 14,042 / 33,155 = 42.4% of ventures survive a
year; 33,155 / 41,487 = 79.9% have their own website. Split samples: 11,743
+ 21,403 = 33,146 and 4,961 + 9,053 = 14,014, slightly below the pooled
33,155 and 14,041.

## Source-author interpretation

Abstract (verbatim): "we show that exposure to AI coding increases
first-time venture launches after 2022Q4, while entrants are less likely to
survive but raise more financing conditional on one-year survival."

§5: "From a practical and managerial standpoint, clearly many of the new
digital products created in categories exposed to AI coding may not enable
the creation of products with durable value or lead to a lasting viable
business." The authors explain lower survival by competition: wide access to
the tools raises entry and lowers demand from users who can build the
product themselves (§2.2.2). They explain higher financing by ventures that
put AI at the core of the product (§2.2.3, §4.4.3).

The authors use causal verbs ("increases", "decreases") for
difference-in-differences estimates that rest on an assumption they state:
"The identifying assumption is that any effects of using AI for other
activities such as ideation or marketing must arise similarly across the
treatment and control groups."

## Repository interpretation

The paper observes a market, not an organisation's decision to start work.
In product categories that a language model judged buildable with AI
assistance, more ventures launched after late 2022, a smaller share of them
still had website traffic a year later, and the survivors raised more
venture money when a founder had software experience. Those are three
different outcomes with different signs, and the paper reports all three.

Three features limit what the estimates can carry. First, exposure is a
property of the product category, assigned by a language model from product
descriptions; no venture's use of AI coding tools is observed, and the text
read here reports no human check of the scores. Second, the treatment period
begins in the quarter in which general-purpose chat assistants also became
widely available; the authors name this and rely on the assumption quoted
above. Third, financing is analysed only among ventures that survived a
year, and survival itself falls with exposure in the same models, so the
financing comparison is between groups of survivors that were selected
differently; the authors justify the restriction by the near absence of
financing among ventures that did not survive (footnotes 3 and 11), but do
not discuss the selection it introduces.

In Tables 6 and 8 the moderation estimates are close in size and opposite
in sign to pre-period differences (survival, partial exposure: −0.055
before against +0.069; financing: −0.092 and −0.087 before against +0.095
and +0.098). Before 2022Q4, the difference in survival and financing
between ventures with a software-experienced founder and ventures without
one was lower in exposed categories than in minimally exposed ones (for survival
under partial exposure only; under full exposure the pre-period term is
0.011, standard error 0.029). The moderation can be read as the closing of
a pre-existing gap as well as a new advantage. This reading is the
repository's, not the authors'.

On prior trends, the authors rely on yearly coefficients for 2021 that are
not significant, against 2022 as the reference year, which includes the
first treated quarter (2022Q4). Such tests cannot establish the absence of a
prior trend, and the 2021 coefficients point to different risks for
different outcomes. For survival (−0.017, standard error 0.014, against
−0.033 and −0.034 after; Table 5, Model 3) and for the software-experienced
share (0.044, 0.031, against 0.081 and 0.059; Table 4, Model 3) the 2021
coefficient has the same sign as the later ones: measured from 2021 instead
of 2022 the post-period differences would be about half as large for
survival and smaller still for the share, while a continuing trend from
2021 to 2022 would run against these effects. For financing (−0.011, 0.016,
against 0.021 and 0.024; Table 7, Model 3) the 2021 coefficient has the
opposite sign and about half the size, so the yearly estimates rise
steadily from 2021 to 2024; a continuation of the 2021-to-2022 change would
be of similar size to the post-period estimates, so a prior trend is not
excluded for the financing result either. For entry the 2021 coefficient
(−0.017, 0.063) is small against the later ones (0.169 and 0.219; Table 3,
Model 2).

Survival here means that a website still receives at least 50 visits a
month by a traffic estimator. It is not revenue, and a venture that stops
may have been a cheap test that answered its question.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| INT-1 | Cannot distinguish (indirect; weak) | The card concerns admission of weakly justified initiatives where selection rewards activity, and predicts lower realised value per invested effort. The source's nearest observations are market entry and one-year survival: launches up by about a fifth in exposed categories and survival down by 3.5 to 5.8 percentage points. That is the card's direction on a proxy. Justification, the incentive practice, effort and value are not measured; the setting is founders entering a market, not selection inside an organisation; and financing among survivors moves the other way. |
| ALT-3 | Cannot distinguish (indirect; weak) | More launches with lower survival and higher financing among survivors is also what cheaper experimentation would produce. The source does not observe whether ventures that stopped were useful tests. |
| ALT-4 | Context | The authors explain lower survival by more competition and by users building products themselves. Demand is not measured separately from supply. |
| ALT-5 | Context | Effects differ by founders' software experience, and the mix of entrants shifts towards graduates of top engineering universities. Exposure is assigned to categories, not ventures, and other AI tools spread in the same period. |
| HUM-1 | Context | The authors argue that software expertise complements AI coding tools. The source measures founders' prior employment, not understanding or learning. |

**Source hypothesis comparison.** INT-1 predicts that cheaper building
admits more weakly justified work and lowers value per unit of effort;
ALT-3 predicts more, cheaper experiments, some of which should fail; ALT-4
places the gap in demand. The source finds more entry and lower survival,
which INT-1 and ALT-3 both predict, and higher financing among surviving
ventures with software-experienced founders, which neither card addresses
directly. It has no measure of justification or of what a failed venture
cost or taught, so it cannot separate the three.

## Source strength

- Source kind: study (working paper; no peer review stated).
- Design (studies): quasi-experimental. Difference-in-differences across
  product categories by exposure, before and after 2022Q4, with category and
  quarter fixed effects.
- Selection: Major concern. The sample is Product Hunt launches whose makers
  could mostly be matched to career records, after exclusions that "retain
  82% of all first-time launches by ventures for which the majority of
  founders can be identified"; the share of all launches this represents is
  not stated. The financing models condition on one-year survival, an
  outcome that exposure changes in the same study.
- Confounding: Major concern. Other generative AI tools spread from the same
  quarter, and the design assumes that they affect exposed and unexposed
  categories alike; the assumption is stated and not tested. Checks on prior
  trends rest on non-significant 2021 coefficients that are about half the
  size of the post-period ones for survival and financing and between a
  half and three quarters for the software-experienced share.
- Measurement validity: Major concern. Exposure comes from a language
  model's scores of up to 15 products per category, and the text read
  reports no human validation of them. The scoring prompt (Appendix Table
  A1) tells the model to "Assume modern AI tools (2024-2025 capabilities)",
  so exposure is scored against tools later than those available at the
  2022Q4 start. Survival is a traffic threshold from
  a commercial estimator; the authors say results are robust to a threshold
  of zero. Software experience is recent employment in a software role.
- Precision and reported uncertainty: Minor concern. Standard errors
  clustered by category and p-values are reported. Several results the
  conclusions rest on are at the 10% level (partial-exposure survival,
  p = 0.050 without controls and not significant with them; the survival
  moderation, p = 0.057).
- Conflict of interest: No concern. University authors. A
  conflict-of-interest statement is not stated: none was found in the title
  page or the text read. The funding statement, a title-page footnote (read
  in the original on 2026-12-17, v3 PDF; not recorded elsewhere in this
  brief), reads "We acknowledge Bright Data’s Bright Initiative for partially
  funding the data collection." Product and judgment: the paper names Bright
  Data only as a funder of data collection and does not say that it sells AI
  coding tools or a service of that kind, so no link of the kind the study
  evaluates is visible, and a funding statement without a conflict statement
  is no concern.
- Transparency of data, method or code: Major concern. Commercial and
  scraped data; data or code availability is not stated: no data or code
  availability statement was found in the text. The classification prompt is
  printed in an appendix.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; four
  major concerns (selection, confounding, measurement, transparency).

## What the source does not establish

That any venture used AI coding tools; that the launches which did not
survive were poorly justified or wasteful; that AI coding tools caused the
changes in entry, survival or financing, as opposed to other tools that
spread at the same time; anything about selection of work inside existing
organisations; value, revenue or cost per launch; effects of the coding
agents that became common after the sample period.

## Limitations, conflicts and external validity

Authors (§5.1): "Data limitation prevents us from observing venture-level
adoption and usage of specific AI coding tools." "Another limitation is that
the treatment captures the early wave of AI coding practices", those that
began in mid-2022, before agentic systems. Product Hunt launches are a self-selected set of digital
ventures that seek early adopters. Funding: "We acknowledge Bright Data’s
Bright Initiative for partially funding the data collection." No conflict
statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 12. No report,
  README, map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of INT-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2025-20, arXiv v3 (8 September 2026; first
  submitted 2025-11-09), read 2026-12-15.
- Search on 2026-12-15: "2511.06545", "Digital Entrepreneurship", "Founder
  Expertise", "Bhatia" across `report/`, `README.md`, `protocols/`,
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
