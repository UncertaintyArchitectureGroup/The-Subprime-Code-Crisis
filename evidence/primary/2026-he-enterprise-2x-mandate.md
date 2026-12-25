+++
source_ids = ["P-2026-12"]
evidence_review = "Needs re-review"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# He et al.: an enterprise "2×" mandate, AI adoption and review load

## Changed source — 2026-12-25, #177 (final review): arXiv v4 supersedes v3

2026-12-25: arXiv v4 (submitted 1 December 2026) supersedes v3. This brief and
every use describe v3 until the Flow C re-review. Evidence review is
**Needs re-review**, integration audit is **Needs re-verification** and
`Last verified` is —, reset on this date under Flow C. The newer version was
found by part B of the final independent review of #177
([record](../../governance/reviews/issue-177-2026-12-25-hum3-final-review-part-b.md)),
which compared the two versions only where the HUM-3 card relies on the
source; that comparison is not a re-review. This section supersedes every state and current-version statement below, including those in *Citation, version and access*, *Repository integration audit* and *Independent review*.

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Weakens` / `Weak` (`cmu-vasilescu-group`); COD-2 `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`); REV-1 (review-process component) `Supports` / `Moderate` (`cmu-vasilescu-group`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Moderate` (`cmu-vasilescu-group`); REV-2 `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`);
the assessment sentences that name it are traced in the
[C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md) (section "Flow D integration audit (cluster
end, same PR)"). `report/appendices/mechanism-hypotheses.md` is added to
`Current use` here and in the [Source Registry](../SOURCES.md). Source, version
and findings are unchanged; evidence review stays **Reviewed brief**.

Integration audit is proposed as **Verified / 2026-11-30** in the separate
final verification PR for #146 (verification-proposal commit of 2026-11-30). PR
#159 merged the #146 use with this source at `Needs re-verification` / —,
because its previous `Last verified` (2026-11-29, #153) left no strictly later
date on that day. The cluster-end audit of the #146 use, in the C1
implementation record, was part of the head that the #146 review 3
([record](../../governance/reviews/issue-146-2026-11-29-c1-review-3.md))
confirmed; that review did not verify this source. The final audit against
`main` at `84d32ed` (after PRs #160 and #161) is in the
[final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md):
every use, this brief, the registry row and `Current use` are unchanged since
#159, and no sentence that names this source changed on `main` after #159.
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv abstract page gives v3 (11 November 2026) as the current version; no later version.

As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, this head already carries the proposed state, the proposed date and
`independent_review = "Confirmed"` in the front matter. **No independent review
of this final verification has taken place yet**: these values are a proposal
for the review to be recorded at
`governance/reviews/issue-146-2026-11-30-final-verification-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-11-30;
any other outcome or date changes the state or date in a new commit and the
review is repeated. The #153 sections and bullets below (*Current state*, the
dated #153 search and the *Integration status* history under *Repository
integration audit*, and *Independent review*) are history: the #153
reviews confirmed this source and its earlier use with `Verified /
2026-11-29`, which #146 reset; this section supersedes them as the current
state.

**Design note, 2026-11-29 (#146 independent review, finding 3).** The review-load
and review-share figures under "Review load (RQ3, §IV-C)" below — PR volume 3.1×,
reviewer pool 1.5×, load per reviewer about 2.0×, any human review 89% → 68%,
automated AI review about 19% → 84%, substantive human review about 39% → 21% —
are organization-wide before/after series against the January–April 2025
baseline. The paper (v3, §III-C "Analysis Approach", paragraph "Downstream
models"; the figures themselves are in §IV-C; quoted from the #146 independent
review's reading of v3, and the §III-C locator checked by the author against the
[v3 HTML](https://arxiv.org/html/2607.01904v3) on 2026-11-29 after the repeat
review, finding N-3) states that "Trends in review supply across the organization
form a single time series, so we report them descriptively rather than model
them". They are not difference-in-differences estimates; the staggered
difference-in-differences design applies to authored PRs per developer (Table I).
PR volume is total volume, not volume attributed to AI. The Table IV estimates
(review lead time, total cycle time, comments, rounds, coverage, merge, revert)
are per-PR regressions on the non-randomized `created-by-ai` label. The strength
note "moderate for the review-load and coverage observations (large panel,
within-firm)" below is read accordingly: the register's `Moderate` row for the
REV-1 review-process component rests on the Table IV per-PR estimates; the load
and coverage series are one firm's descriptive observations and are not counted
as a modelled estimate.

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D03, routed "Accept for Flow A" in the
[#111 Candidate Register](../../governance/reviews/issue-111-2026-10-23-candidates.json)).
Evidence review is **Reviewed brief**; integration audit is proposed as
**Verified / 2026-11-29** in this verification-proposal commit (implementation
record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new
commit and the review is repeated. The work record keeps a non-`Confirmed` value
until the record-only commit (F-4). See the
[Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).

## Citation, version and access

Hao He, Shyam Agarwal, Yegor Denisov-Blanch, Pavel Azaletskiy, Sanmi Koyejo and
Bogdan Vasilescu. *AI Writes Faster Than Humans Can Review: A Longitudinal Study
of an Enterprise "2×" Mandate*. [arXiv:2607.01904v3](https://arxiv.org/abs/2607.01904v3),
11 November 2026 (first submitted 3 July 2026; the abstract page read here does
not list the v1 and v2 dates separately). No comment, journal reference or
publisher DOI is listed; publication state is preprint.

**P-2026-12; primary empirical research; observational longitudinal case study.**
Reviewed object: arXiv **v3**, the current version. The #111 screen read **v1**
(2 July 2026 per the Candidate Register); what changed between versions is not
stated and v1 was not reopened. Read on 2026-11-29 through WebFetch (abstract
page and v3 HTML, three passes; helper-model text conversion; quotes and numbers
confirmed by exact-string prompts; figures and supplementary appendices not
inspected as images; direct download refused by the egress proxy).

## Research question, design and population

Three research questions (§I): how much and how fast PR throughput rose after the
mandate and what produced it (RQ1); whether the gain is uniform across developers,
codebases and model generations (RQ2); how the organization absorbed the added
throughput and at what cost to review and quality (RQ3). Setting (§III-A): one
mid-sized B2B SaaS company that provided uncapped commercial AI coding tools; in
June 2025 its CTO set a "2×" goal measured as merged PRs per engineer per month.
Panel: January 2024 to April 2026; 802 developers, 196,212 non-bot PRs, 364
active repositories; estimation sample "the 564 developers with at least three
active months (451 adopters and 113 never-adopters)" (§III-B). Adoption is each
developer's first observed use of Cursor or Claude Code in usage telemetry.
Design: staggered difference-in-differences with developer fixed effects and
several estimators (two-way fixed effects; calendar-month fixed effects, the
authors' preferred variant; Callaway–Sant'Anna; Borusyak imputation; Poisson;
an accumulated-use model). **Outcome:** the dependent variable is "the number of
PRs authored by developer i in month t" (§III-C); footnote 3: "We count *authored*
PRs because whether a PR merges also depends on its reviewers." The mandate's own
metric is merged PRs per engineer (footnote 3: "The mandate's metric is *merged*
PRs."). The 196,212 PRs are all non-bot PRs, not merged PRs only. The authors
treat the mandate as a catalyst and do not estimate a separate causal mandate
effect. Footnote 1: "The company's role was limited to data sharing; it did not
participate in the analysis or writing".

## Directly observed and model-estimated findings

Every summary result of §IV, favourable, null and adverse:

- **Throughput (RQ1).** Abstract (verbatim): "the company eventually reached the
  target, but only in the tenth month"; "PR throughput barely changed at the
  mandate date"; throughput "increased by about 12% when each developer started
  using AI" (partial quote). §I: "the gain follows each developer's own AI
  adoption". §IV-A: mean PRs per active developer rose from 21.2 in the
  pre-mandate baseline to 44.3 in April 2026 (2.09×); Table VIII prints 43.4 for
  April 2026 (source-internal discrepancy, not explained). Table I: pooled
  adoption coefficient +0.354\*\*\*, mandate-date term +0.093\*. Table II
  (baseline model): adoption jump +0.143, accumulated-use slope +0.041 per unit,
  total about +0.54. Preferred calendar-fixed-effects model: total +0.38; §IV-A
  (verbatim): "We take this more conservative $1.46 \times$ as our main
  estimate." Estimator sensitivity (Table VII): +Month FE +0.201\*\*\*, dropping
  never-adopters +0.369\*\*\*, Borusyak +0.132 (p < 0.10), Callaway–Sant'Anna
  +0.162 (**not significant**). §V-C states the range as "(+0.13 to +0.35 across
  estimators, Suppl. D-D)"; Table VII's drop-never-adopters estimate (+0.369) lies
  outside that quoted range (source-internal; not resolved here). A label-based
  adoption definition gives +0.410.
- **Authored versus merged PRs (footnote 6).** The 21.2 → 44.3 figures, the Table I
  coefficient and the 1.46× estimate are authored-PR results. Footnote 6
  (verbatim, in parts): "This counts authored PRs per *active* developer"; "On the
  mandate's own metric, merged PRs per *engineer* with zero-output months
  included, the increase is larger" "(2.31×, Suppl. D-D)"; "Re-estimating Eq. 1 on
  merged PRs barely changes the adoption coefficient (+0.354 to +0.347)," "since
  the merge rate drifts down only slightly (from 91% to 85%)." The paper reports
  no merged-PR re-estimate of the calendar-fixed-effects 1.46× model; the 2.31× is
  a raw per-engineer ratio, not a model estimate.
- **Working days (abstract; §IV-A; App. E-C).** Abstract (verbatim): "extra
  working days account for at most one-fifth of the throughput increase". §IV-A
  (verbatim): "Developers gain about one active day per month (14.1 to 15.2), and
  off-hours activity rises from 7% to 11%"; "extra days account for about a third
  of the adoption jump and only a fifth of the total gain at April 2026 usage";
  "Because every added PR adds a timestamp, even that share is an upper bound."
  The decomposition (App. E-C, as extracted) models PRs per active day with
  log(active days) as an offset.
- **Is it real work? (§IV-A, App. E, as extracted).** Median PR size rose from 35
  to 61 lines; the share of PRs of ten lines or fewer fell from 31% to 22%; feature,
  fix and maintenance PRs all grew. The authors read this as evidence against
  PR splitting, not as evidence of the value of the code.
- **Heterogeneity (RQ2, Table III, as extracted).** Gains in every seniority tier
  (IC +0.235 to management +0.619; principal n = 16, management n = 42), with no
  significant differences among the IC, senior, staff and principal tiers. Newer
  (2022+) repositories +0.364\*\*\*; legacy repositories +0.117, **not
  significant**. Model releases: §IV-B (verbatim) "the gain cannot be attributed
  to particular model releases".
- **Review load (RQ3, §IV-C).** "so the load per reviewer roughly doubled (2.0×)"
  (PR volume 3.1×, reviewer pool 1.5×). Abstract (verbatim): "The cost of AI
  adoption fell on code review, where load per reviewer doubled" and "automated
  review exceeded human review in coverage within months of the mandate". Share
  of PRs with any human review "fell from 89% to 68%"; automated AI review
  "increased from ~19% to ~84%"; substantive human review "fell from ~39% to ~21%
  of PRs".
- **Per-PR effects of the created-by-ai label (Table IV, pooled / post-mandate).**
  Comments +0.073\*\*\* / +0.083\*\*\*; review lead time +0.140\*\*\* /
  +0.181\*\*\*; total cycle time +0.154\*\*\* / +0.202\*\*\*; review rounds −0.014 /
  −0.007 and human coverage −0.016 / −0.002 (**not significant**); P(merged)
  +0.006 / +0.011 (p < 0.10); P(revert) −0.059\*\*\* / −0.067\*\*\* (fewer reverts).
- **Short-horizon quality proxies (Table I; App. E-D).** Developer-level revert
  rate: adoption −0.004 (p < 0.10), mandate +0.003 (not significant), so no
  increase. The other Table I rows (adoption / post-mandate): log(1+Avg PR Size)
  +0.317\*\*\* / +0.286\*\*\*; log(1+Avg Review Time) +0.111\* / −0.029;
  log(1+Avg Review Comments) +0.037 (p < 0.10) / +0.340\*\*\*; **Merge Rate
  +0.006 / −0.013\*** (a small but significant post-mandate fall in the
  developer-level merge rate; footnote 6: 91% → 85%). §IV-C nevertheless says
  "The merge rate stayed essentially flat" and adds (verbatim) "The merge rate says
  little about quality, however, since once review becomes lenient or automated,
  the gate itself has changed." Follow-up fixes: AI-labelled PRs were followed by a fix within 7 days
  5.3 percentage points more often (base 45.5%), against a placebo outcome gap of
  4.8 points; §App. E-D (verbatim) "The fix-minus-placebo difference is 0.3
  percentage points (p=0.78)"; 14 days 0.6 points (p = 0.63). The authors call
  this suggestive only.
- **Organization-level cycle time (App. C-D, as extracted).** The 90th-percentile
  cycle time peaked near 66 hours and receded in 2026; the substantive-review
  queue stayed slower (about 73 hours in 2026 versus about 63 hours before the
  ramp).
- §V (verbatim): "a near-doubling is attainable under favorable conditions and
  over a long enough horizon".

## Derived calculations

Recomputed by script: 44.3 / 21.2 = **2.09** (43.4 / 21.2 = 2.05, so the Table
VIII value would not give 2.09); exp(0.38) = **1.46**; exp(0.354) − 1 = **42.5%**;
exp(0.093) − 1 = **9.7%**; exp(0.54) = **1.72**; exp(0.11) − 1 = **11.6%**
(the abstract's "about 12%" matches the calendar-FE adoption jump, while the
baseline jump +0.143 gives 15.4%); exp(0.181) − 1 = **19.8%** and exp(0.202) − 1
= **22.4%** (post-mandate review lead and cycle time of AI-labelled PRs);
3.1 / 1.5 = **2.07** (load per reviewer); 451 + 113 = 564. **Source-internal
discrepancy:** 5.3 − 4.8 = **0.5** points, not the stated 0.3-point
fix-minus-placebo difference; not resolved here and not adopted. The paper's
microdata are proprietary, so no estimate can be reproduced.

## Source-author interpretation

AI adoption, not the mandate date, drove the throughput gain; a near-doubling is
attainable under favourable conditions and a long horizon; the cost fell on
review, which the organization absorbed by automating review coverage while
substantive human review thinned. The authors read their estimates as an upper
bound for less AI-forward settings.

## Repository interpretation

One firm, observational: authored-PR throughput per developer rose with each
developer's own AI adoption (main estimate 1.46×; direction robust, size
estimator-dependent, one estimator not significant). On merged PRs the pooled
Eq. 1 coefficient is nearly unchanged (+0.347 versus +0.354) while the merge rate
drifted from 91% to 85%; the 1.46× main estimate was not re-estimated on merged
PRs. Extra working days account, by the authors' upper bound, for at most a fifth
of the total gain. What changed at the review gate is the composition of review: load per human reviewer about
doubled, automated review replaced much human coverage, substantive human review
roughly halved and AI-labelled PRs waited longer. Short-horizon quality proxies
(reverts, follow-up fixes) did not show harm, and reverts fell; the developer-level
merge rate fell slightly after the mandate (−0.013\*), which the authors say "says
little about quality". The
source does not measure defect detection, escaped defects, incidents,
maintainability, understanding, ownership, active review effort or user value,
so neither a preserved nor a lost review function is established.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REV-1 | Mixed (review-process component supported; quality proxies not worse) | Load per reviewer 2.0×, substantive human review ~39% → ~21%, AI-labelled PRs' review lead +0.181 and cycle time +0.202 post-mandate (§IV-C, Table IV) fit the waiting and thinner-review part. Against harm within the horizon: reverts fell, the fix-minus-placebo difference is null (p = 0.78), and the P90 cycle time receded in 2026. Merge results, kept apart: the per-PR created-by-ai label estimate of P(merged) is +0.006 / +0.011 (p < 0.10; Table IV), while the developer-level merge rate fell after the mandate (−0.013\*, Table I; 91% → 85%, footnote 6); §IV-C calls the merge rate "essentially flat" and says it "says little about quality" because the gate changed. Ownership and detection are unmeasured. |
| H0-B | Context | Authored PRs grew (the pooled coefficient is nearly unchanged on merged PRs, +0.347, with the merge rate drifting from 91% to 85%) and review was absorbed by automation; useful delivery, release and user outcomes are not measured, so attenuation of useful outcomes is neither shown nor refuted. |
| H0-A | Context | The outcome is authored PRs, an implementation-stage count; the merged-PR re-estimate (+0.347 versus +0.354) shows the count largely survives the merge gate, but the source compares no implementation-stage gain with gains at release or operation. |
| ALT-1 | Context (partly consistent) | Automated review supplied coverage while short-horizon quality proxies held, which fits functional substitution in part; the substitute's detection and ownership functions were not observed (`AGENTS.md`: fewer manual steps alone are insufficient). |
| REV-2 | Context | Automated AI review was adopted, not evaluated as a specified remedy against a comparator. |
| ALT-5 | Context | Adoption not randomized; estimator range +0.13 to +0.35 as the source states it (Table VII's drop-never-adopters +0.369 lies outside it) with Callaway–Sant'Anna not significant; label-based adoption differs; one AI-forward firm, read by the authors as an upper bound; model releases not separable from calendar trends. |
| ALT-6a | Context | No value or cost outcome; per-developer Claude Code spend rose about 20× over the window (as extracted), unpriced against benefits. |

**Source hypothesis comparison.** The thesis predicts that faster production
raises review demand and, without adaptation, waiting, thinner review or
quality loss; ALT-1 predicts that capacity or substitutes absorb the demand
without loss. The source shows higher demand, partly automated substitution,
longer waits for AI-labelled PRs and no short-horizon quality proxy harm. It
cannot discriminate between "review function preserved by automation" and
"review function weakened but not yet visible", because detection, escaped
defects and ownership were not measured and the horizon is short. Strength if
used: moderate for the review-load and coverage observations (large panel,
within-firm), weak for any quality conclusion.

**Dependence.** Hao He, Shyam Agarwal and Bogdan Vasilescu also wrote
[P-2025-12](2025-he-cursor-velocity-quality.md) and
[P-2026-02](2026-agarwal-agent-adoption.md). This study uses separate,
proprietary enterprise data, so its data are not shared with those OSS panels,
but the three share authors, research group and measurement approach; a matrix
should record them as one author family and not count them as independent
confirmations of each other's framing.

## Source strength

- Source kind: study.
- Design (studies): quasi-experimental. Staggered difference-in-differences
  with developer fixed effects and several estimators for authored PRs per
  developer (§III-C; Table I, Table VII). The review-load and review-share
  series are one firm's descriptive time series (§III-C, §IV-C); the Table IV
  per-PR estimates are observational regressions with author and calendar-month
  fixed effects and size and file controls on the non-randomized
  `created-by-ai` label (§III-C, Eq. 4; read in the original on 2026-12-17; not
  recorded elsewhere in this brief).
- Selection: Minor concern. Adoption is self-selected and not randomized; the
  estimation sample is "the 564 developers with at least three active months
  (451 adopters and 113 never-adopters)" of 802 (§III-B); one AI-forward
  company with uncapped budgets and a public target. The `created-by-ai`
  label may select safer changes.
- Confounding: Minor concern for the Table I and Table IV estimates; Major
  concern for the review-load and review-share series. The mandate coincides
  with adoption; the Table I estimates handle it by calendar-month fixed
  effects (the preferred model), several estimators and a flat pre-trend;
  Callaway–Sant'Anna +0.162 is not significant (Table VII). Model releases are
  not separable from calendar trends. The review series are one
  organization-wide time series, reported descriptively and not modelled
  (§III-C); the source does not say how the mandate, model releases or other
  changes over the same months were handled for them.
- Measurement validity: Minor concern. The outcome is authored PRs, not
  merged PRs or value (footnote 3, footnote 6); merge, revert and fix rates are
  short-horizon proxies; bots are a large share of review rows; late
  auto-approval biases per-PR latency estimates toward zero.
- Precision and reported uncertainty: Minor concern for the Table I and
  Table IV estimates; Major concern for the review-load and review-share
  series. Tables I and IV give
  coefficients with significance stars; standard errors are clustered by
  developer (Table I) or author (Table IV) but not printed (read in the
  original on 2026-12-17, Table I and Table IV captions; not recorded
  elsewhere in this brief). The load per reviewer (2.0×) and the review-share
  figures carry no interval (read in the original on 2026-12-17, §IV-C; not
  recorded elsewhere in this brief).
- Conflict of interest: Minor concern. Funding is not stated: no funding or
  acknowledgements statement appears in the arXiv v3 text (read 2026-12-17).
  Footnote 1: "The company's role was limited to data sharing; it did not
  participate in the analysis or writing". No company employee is an author.
  The company offers a software-as-a-service platform whose products include AI
  features and provides commercial AI coding tools to its engineers; the paper
  does not say that it sells AI coding tools (§III-A, read in the original on
  2026-12-17; not recorded elsewhere in this brief). Hao He is now at Microsoft
  (work done at CMU).
- Transparency of data, method or code: Minor concern. The data are proprietary
  and cannot be shared; the statistical analysis code is public (Data
  Availability statement, read in the original on 2026-12-17).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental for the
  throughput result (Table I), observational with controls for the Table IV
  per-PR estimates, descriptive for the review-load and review-share series; no
  major concern for the Table I and Table IV estimates; two major concerns
  (confounding, precision) for the review-load and review-share series.

## What the source does not establish

A causal mandate effect; that the gain generalizes to other firms or legacy
codebases; the value of the added PRs; defect detection, incidents,
maintainability, review effort in hours, understanding or ownership; that
automated review preserves the human review function; effects of particular
model releases.

## Limitations, conflicts and external validity

Observational staggered adoption with a flat pre-trend but no randomization;
accumulated-use slopes are associational; the created-by-ai label is not
randomized and may select safer changes; merge, revert and fix rates are
short-horizon proxies; bots are a large share of review rows; late in the window
auto-approval biases per-PR latency estimates toward zero; one AI-forward
company with uncapped budgets and a public target; proprietary data (code is
public). Affiliations: Carnegie Mellon University, Stanford University and an
independent researcher; Hao He is now at Microsoft (work done at CMU). No
funding or acknowledgements statement appears in the text read. No company
employee is an author.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-1 `Weakens` / `Weak` (`cmu-vasilescu-group`); COD-2 `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`); REV-1 (review-process component) `Supports` / `Moderate` (`cmu-vasilescu-group`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Moderate` (`cmu-vasilescu-group`); REV-2 `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).

## Repository integration audit

- Source ID and exact version: P-2026-12, arXiv v3 (2026-11-11), read 2026-11-29.
- Search on 2026-11-29: ID, "2607.01904", "Mandate", "2×", author names,
  "196,212", "802 developers" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`,
  `DOCTRINE.md`. "Mandate" occurs only in unrelated report text; the #111 review
  records mention the candidate as history, not as a use.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status: proposed **Verified**, Last verified 2026-11-30, pending
  the #146 final verification review named in the first section; not yet
  confirmed. History: #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

## Independent review

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the corrected head
  (correction round 1) under repeat review, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review records: the first independent review (Claude Fable 5.2, 2026-11-29,
  head `37153f9`) is recorded in two parts, [part 2](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md`, the six
  sources P-2026-11 to P-2026-16, which include this one); the other seven sources
  are in [part 1](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md`). Its outcome was `Corrections
  required`; the corrections are applied in correction round 1 of the
  [implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
  The repeat review of the corrected head is to be recorded at
  `governance/reviews/issue-153-2026-11-29-batch-b-rereview.md` (not yet written).
- Review date: — (repeat review pending; the first review on 2026-11-29 did not
  confirm head `37153f9`).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
