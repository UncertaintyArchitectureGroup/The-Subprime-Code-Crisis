+++
source_ids = ["P-2026-12"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-25"
verification_id = "issue-177-2026-12-25-p-2026-12-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# He et al.: an enterprise "2×" mandate, AI adoption and review load

## Final verification proposal — 2026-12-25, #177 (HUM-3)

This section supersedes the state sentences of the dated sections below.
Evidence review is **Reviewed brief** and integration audit is proposed as
**Verified** with `Last verified` 2026-12-25 in the final verification PR for
this source
([implementation record](../../governance/reviews/issue-177-2026-12-25-p-2026-12-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-177-2026-12-25-p-2026-12-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit. The
front-matter value `independent_review = "Confirmed"` is part of that proposal
(the evidence-state check requires it with `Verified`). The reviews of the
Flow C rewrite were `Corrections required` (review 1) and `Confirmed`
(review 2); review 1 of this change was `Corrections required`
([record](../../governance/reviews/issue-177-2026-12-25-p-2026-12-verification-review-1.md));
see *Independent review*.

- Version check on 2026-12-25: the arXiv listing gives v4 (1 December 2026) as
  the latest version and no journal reference.
- Uses found on 2026-12-25: the registry row, the primary index line,
  `REFERENCES.md`, the independence note in the P-2026-20 brief, and the hypothesis register built from
  `research/hypotheses/` (ten matrix rows in HUM-3, COD-1, COD-2, REV-1 and
  REV-2, and prose in the HUM-3, COD and REV cards and the system model); see
  *Repository locations using the source*. Each was compared with v4.

## State at the Flow C change — 2026-12-25, #177 AC-8: re-read from arXiv v4

This section describes the rewrite and supersedes every state and
current-version statement in the dated sections below it, which are history.
Its *States* and *Review* paragraphs are history since the final verification
proposal above.

- **Trigger.** This brief was written from arXiv v3. arXiv v4 (1 December 2026)
  supersedes v3. Part B of the final independent review of
  [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
  found it
  ([record](../../governance/reviews/issue-177-2026-12-25-hum3-final-review-part-b.md)),
  after comparing the versions only where the HUM-3 card relies on the source.
  The source was reset the same day. A changed version of a registered source is
  Flow C, under the same Source ID.
- **What changed.** Both versions were read whole and compared. Data, sample,
  Tables I to VI, the review findings and the abstract are the same. v4 changes
  how the throughput gain is explained: the gain "levels off after the first
  month of use" instead of growing to 2× at nine months; the model-release
  analysis is replaced; the shift to automated review is no longer counted as
  part of the adoption effect; and the effect of AI on company throughput is given
  as a range from about 1.5× to 2.09×. See *Differences between v3 and v4*.
- **What each statement rests on.** Every finding, author interpretation,
  repository interpretation, hypothesis judgment and strength mark below rests on
  **v4**. v3 is used only in the differences section and where a sentence names it.
- **States.** Evidence review **Needs re-review**; integration audit **Needs
  re-verification**; `Last verified` —. They stay reset in this change because the
  evidence-state gate does not accept `Reviewed brief` or `Verified` in the change
  that replaces the cited version. A later change proposes them, after an
  independent review of this rewrite. Nothing here proposes `Verified`.
- **Review.** **No independent review of this rewrite is claimed.** The
  front-matter value `independent_review = "Corrections required"` is a schema
  placeholder, not an outcome. The earlier reviews (*Independent review*) covered
  the text written from v3 and do not cover this one.

Locators are sections, tables, figures, footnotes and PDF pages of v4 unless
marked "v3".

## Earlier state — 2026-11-30, #146 (C1) final verification (history)

*History, kept as written. It describes the text written from v3 and the state then
proposed; "current version", "no review has taken place yet" and "below" are
statements of that date, and the passages it points to have been replaced. The review
it awaited was filed (see* Independent review*). The `Verified` / 2026-11-30 state ended
with the reset of 2026-12-25. One rating in the row list is out of date: the REV-1
mechanism row is now `Weak`. The design note still holds for v4.*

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

## Earlier state — 2026-11-29, #153 Batch B (history)

*History, kept as written. It describes the text written from v3; the review it
awaited was filed (see* Independent review*).*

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
of an Enterprise "2×" Mandate*.
[arXiv:2607.01904v4](https://arxiv.org/abs/2607.01904v4) [cs.SE], 1 December 2026,
19 pages. Affiliations as printed (p. 1): Carnegie Mellon University (He, Agarwal,
Vasilescu), Stanford University (Denisov-Blanch, Koyejo), Independent Researcher
(Azaletskiy).

**P-2026-12; primary empirical research; observational longitudinal case study.**

- **Version history** (arXiv listing, UTC, read 2026-12-25):

  | Version | Submitted | Read for this brief |
  | --- | --- | --- |
  | v1 | Thu, 2 Jul 2026 09:03:32 | Not opened (the #111 screen read it) |
  | v2 | Tue, 27 Oct 2026 16:28:21 | Not opened |
  | v3 | Tue, 10 Nov 2026 00:29:06 | Whole PDF text, for the comparison |
  | v4 | Tue, 1 Dec 2026 01:06:45 | Whole PDF text; Figures 4, 6, 7, 10 and 12 also as images |

  The PDFs carry the same dates for v3 and v4. Earlier texts of this repository
  gave "11 November 2026" for v3 and "3 July 2026" for the first submission; the
  listing gives 10 November and 2 July.
- **Copies.** v4 PDF SHA-256
  `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`; v3 PDF
  SHA-256 `93ce175ade29f909fffb0985f8c3647b75fc5bb8b3fab8f9a313c8df101a0076`;
  both fetched from arXiv on 2026-12-25. The HTML versions were fetched and used
  to check symbols and tables. `tools/claim_check.py` was run against the plain-text
  extraction of each PDF (`pdftotext`, default mode; v4 text SHA-256 prefix
  `b344e46e26f849d0`, v3 text `a4b5951d1a9159c6`): every quote attributed to v4 is
  found in the v4 text and every quote attributed to v3 in the v3 text.
- **Publication state.** Preprint. The listing shows no comment, journal reference
  or publisher DOI, and v4 names no venue. Peer review is not established.
- **Funding and conflicts.** No funding, acknowledgements or conflict-of-interest
  statement was found in the v4 PDF text. Printed instead: "Hao He is now at
  Microsoft; work done while at Carnegie Mellon." (p. 1) and "The company's role was
  limited to data sharing; it did not participate in the analysis or writing, and no
  company employee is an author." (footnote 1, p. 3).
- **Data and replication.** "The data analyzed in this study are proprietary and
  cannot be shared." (Data Availability, p. 11). The statistical code is said to be
  at github.com/CMUSTRUDEL/2x-mandate; it was not opened.

## Research question, design and population

- **Setting (§III-A, p. 3).** One mid-sized B2B software company, anonymised,
  whose software-as-a-service products "include AI features". It gives its
  engineers commercial AI coding tools without seat limits or token budgets. The
  authors say its effects are "better interpreted as an upper bound than as a
  representative industry average".
- **The goal (§III-A, p. 3).** In June 2025 the CTO sent an email with an
  "explicit goal to double engineering productivity through AI adoption over
  twelve months, naming merged pull requests per engineer per month as the metric".
- **Data (§III-B, p. 4; Table V, p. 14).** January 2024 to April 2026; 802
  developers; 196,212 non-bot pull requests (PRs) in 364 active repositories;
  30.2% of the PRs carry the `created-by-ai` label. "Our estimation sample keeps the 564
  developers with at least three active months (451 adopters and 113
  never-adopters)". The overview figures are computed on that sample (footnote 5,
  p. 6).
- **AI use (§III-C, p. 4).** Measured from tool logs: a month counts as AI use if
  it has at least one accepted Cursor line or any Claude Code lines or spend; "a
  later month with no recorded use counts as not using AI". Other tools leave no log.
- **Outcome (Eq. 1 and footnote 3, p. 4).** PRs a developer *authored* in a month:
  "We count authored PRs because whether a PR merges also depends on its
  reviewers."
- **Developer-level design (§III-C, p. 4–5; Eq. 6, p. 17).** Staggered
  difference-in-differences with developer fixed effects, errors clustered by
  developer. The baseline model has one term for the months after the mandate. The
  authors' preferred model replaces it with calendar-month fixed effects (below:
  "month effects"), so each adopter is compared with colleagues in the same month.
- **Per-PR design (Eq. 4, p. 6).** AI-labelled against other PRs of the same author
  in the same month, controlling for lines and files, errors clustered by author.
  The label is the company's: "we do not observe or control how the label is
  attached" (§III-B, p. 3–4), and the authors call these comparisons correlational.
- **Review series (§III-C, p. 6).** "Trends in review supply across the
  organization form a single time series, so we report them descriptively rather than
  model them."
- **The mandate (§III-C, p. 4).** "We do not estimate a separate direct effect of
  the mandate." Its effect "cannot be separated from any other organization-wide
  change at that time".

Significance marks as in the paper: + p < 0.10, \* p < 0.05, \*\* p < 0.01,
\*\*\* p < 0.001. The tables print no standard errors or intervals. "No difference
detected" below means not significant at 5%; it never means equivalence.

## Directly observed and model-estimated findings

All from v4. Percentages in brackets marked "derived" are computed in *Derived
calculations*.

### Throughput: authored and merged PRs

- **Raw growth.** "mean PRs per active developer rose from 21.2 in the pre-mandate
  baseline (January–April 2025) to 44.3 in April 2026, a 2.09× increase" (§IV-A,
  p. 6). Tables X and XII (p. 18–19) print 43.4 for April 2026, which is not
  explained. The 246 developers active in both periods rose 2.15× (22.9 to 49.3;
  p. 6).
- **Merged PRs.** Per engineer, months without output included, merged PRs rose
  2.31× (footnote 6, p. 6). "Re-estimating Eq. 1 on merged PRs barely changes the
  adoption coefficient (+0.354 to +0.347), since the merge rate drifts down only
  slightly (from 91% to 85%)." (footnote 6). No merged-PR version of the preferred
  model was found.
- **Adoption effect, single step (Table I, p. 7).** Log monthly PRs: AI adopted
  +0.354\*\*\* (about +42%); months after the mandate +0.093\*.
- **Main estimate (§IV-A, p. 7).** With month effects, the adoption jump (+0.11)
  and accumulated use (slope +0.025), each p < 0.05, "predict +0.38 (1.46×"; "We
  take this more conservative 1.46× as our main estimate." It is the implied change
  at April 2026 usage; no interval is printed for it. The baseline model
  gives +0.59 (1.81×), or +0.54 (1.72×) with the mandate term (Table II: jump
  +0.143\*\*\*, use +0.041\*\*\*, mandate −0.05).
- **Other estimators (Table IX, p. 17).** Month effects +0.201\*\*\*; without
  never-adopters +0.369\*\*\*; Borusyak et al. imputation +0.132 (p < 0.10);
  Callaway–Sant'Anna +0.162, no difference detected. A Poisson model that keeps
  zero-output months gives +0.24 (p < 0.001; p. 7). §V-C (p. 10) gives the range as "+0.13
  to +0.35 across estimators"; +0.369 lies outside it. Counting a month as AI use when
  either the logs or a `created-by-ai` PR show it gives +0.410 in the baseline model, against +0.354 (p < 0.001; Suppl. D-B,
  p. 15–16).
- **Time since adoption (§IV-A, p. 7; Suppl. D-C, Table VII, p. 16).** "On average,
  the gain levels off after the first month of use. In the event study with
  calendar-month fixed effects, it is 1.32× at three months, 1.27× at six, and 1.41×
  at nine". The coefficients for months one to nine run from +0.16 to +0.37, all
  p < 0.05 except month five (p = 0.06). Before adoption none is significant (joint
  p = 0.28). A version on adopters only, without month effects, reaches 1.99× at
  nine months.
- **Form of the use term (Table VIII, p. 17).** The implied gain runs from 1.40×
  (linear) to 1.59× (square root).
- **Usage tiers (§IV-A, p. 7; Figure 5, p. 8).** Heavy users gain about 3×, average
  users 5–26%, "and light users gain nothing" (authors' wording). Heavy users'
  coefficients before adoption swing between −0.7 and +0.6 (joint p < 0.001). The
  authors treat the tiers as descriptive.
- **Groups (Table III, p. 8).** IC +0.235\*\*\* (n = 163), senior +0.352\*\*\* (110),
  staff +0.330\*\*\* (55), principal +0.323 (16, p < 0.10), management +0.619\*\*\*
  (42). Repositories created since 2022 +0.364\*\*\*; older ones +0.117, no
  difference detected; the two differ (+0.25, p < 0.01).
- **Model releases (§IV-B, p. 8; Table XIII, p. 19).** "AI users did not gain more
  than non-users after any model release": Sonnet 4.5 +0.16 (p = 0.06), Opus 4.5
  −0.01, Opus 4.6 −0.25 (p = 0.16), joint p = 0.12. "These estimates are imprecise",
  with 36 developers working without AI after the last release.
- **Cost.** Claude Code spend per PR author rose from $42 to $856 a month, "about
  20×", from July 2025 to April 2026, while PRs per developer rose about 1.7×
  (p. 6–7). No benefit is priced against it.

### Size of changes

- **Median PR size.** "Median PR size nearly doubled from the baseline to April 2026
  (35 to 61 lines)" (§IV-A, p. 7; Suppl. E-A, p. 18). This is a descriptive
  before/after figure with no uncertainty. PRs of ten lines or fewer fell from 31%
  to 22%.
- **Developer-level models.** The size result depends on the model:

  | Outcome | Baseline model, adoption | With month effects | Source |
  | --- | --- | --- | --- |
  | log(1+average PR size) | +0.317\*\*\* (months after mandate +0.286\*\*\*) | not in Table I | Table I, p. 7 |
  | log(1+lines) per PR | +0.28\*\*\* | +0.11 (p < 0.10) | Table X, p. 18 |
  | Lines changed per developer-month | +0.36\*\*\* | +0.06, no mark | Table X |
  | Files changed per developer-month | +0.29\*\*\* | +0.10, no mark | Table X |
  | Files per PR | +0.04, no mark | −0.00, no mark | Table X |
  | Share of PRs of ten lines or fewer | −0.03\*\*\* | −0.01, no mark | Table X |

  With month effects, therefore, no difference is detected at 5% in lines per PR or
  in lines per developer. Mean lines per developer-month rose from 5,246 to 12,505
  (Table X; not attributed). At April 2026 usage the authors compute +0.81 log
  points for lines per developer-month and +0.57 for PRs (Table X; p. 7).
- **AI-labelled PRs** have "about 56% more lines changed post-mandate, +0.45 log
  points; median 66 versus 41 lines" (§IV-C, p. 9).
- **Real work or splitting (§IV-A, p. 7–8; Suppl. E, p. 17–19).** Four checks: the
  mandate-date step is small; PRs did not shrink; feature PRs grew 2.1× and bug
  fixes 2.6× against 1.8× for all PRs; and extra days are "about a third of the
  adoption jump and only a fifth of the total gain at April 2026 usage", an upper
  bound (active days 14.1 to 15.2; off-hours activity 7% to 11%). "They do not show
  the value of the added code."

### Review load per reviewer

- **The series (§IV-C, p. 8).** "PR volume grew 3.1× over the early-2025 baseline
  (Figure 4), while the pool of developers acting as reviewers grew only 1.5×, so the
  load per reviewer roughly doubled (2.0×)."
- **What is divided by what.** The non-bot PRs per month of the estimation sample
  (Figure 4; footnote 5), divided by the pool of
  reviewers. The numerator includes PRs that got no human review, a share that
  grew over the window (next heading), and PRs written without AI. It is PRs *per
  available reviewer*, not PRs reviewed, and not lines.
- **How reviewers were counted.** No rule was found in v4 beyond the words
  "developers acting as reviewers", and no pool size is printed.
- **Period and uncertainty.** April 2026 against January–April 2025. No interval and
  no model. Read off Figure 4 (p. 6), most of the growth in volume comes after
  January 2026.
- **Per reviewer (§IV-C, p. 9; Figure 7, p. 8).** "the median reviewer's commented
  reviews stayed flat (∼3 per month) while their silent approvals roughly doubled
  (Figure 7), so most of the added load went to approvals without comment". Figure 7
  labels April 2026 as 16 silent and 4 commented. *Read off the figure:* silent
  approvals were about 10 to 12 a month in January to May 2025, 8 in December 2025
  and 16 in April 2026. So they doubled from the December low, but rose by roughly
  half from early 2025.

### Human and automated review coverage

- **Any human review** "fell from 89% to 68%" of PRs; **automated AI review**
  "increased from ∼19% to ∼84%" (§IV-C, p. 9; Figure 6, p. 8, whose label
  says 85%). After June 2025, "82% of PRs received an automated review, whether or not
  their author used AI that month" (§III-C, p. 5).
- **Substantive review** (with a human-written comment) "fell from ∼39% to ∼21% of
  PRs while silent approvals stayed at ∼50%" (p. 9; Figure 10, p. 14).
- **Timing, *read off the figures*.** Substantive review was about 29% in January
  2025, 36% in February, 45% in March, 47% in April, 28% in May and 25% in June;
  after that it stays between about 18% and 27%. So most of the fall came in May
  2025, *before* the June mandate, and the ∼39% baseline includes a March–April
  peak. The authors call March–April spikes in commented reviews recurring and
  "driven by a few" high-volume reviewers (Figure 9, p. 14, on means per reviewer).
  Human coverage stood at about 80% to 85% from May 2025 to January 2026, near 77% in
  February and March, and reached 68% only in the last month. Automated review rose from about 35% in May to about 75%
  in June 2025.
- Automated review "replaced part of human review rather than only adding to it"
  (p. 9).

### AI-labelled PRs under review (Table IV, p. 9; Table VI, p. 15)

| Outcome | Pooled | Post-mandate |
| --- | --- | --- |
| log(1+comments), human only | +0.073\*\*\* | +0.083\*\*\* |
| log(1+review lead): first human review to merge or close | +0.140\*\*\* | +0.181\*\*\* |
| log(1+pickup): opened to first human review | +0.112\*\*\* | +0.139\*\*\* |
| log(1+coding lead) | −0.042\*\* | −0.028\* |
| log(1+total cycle) | +0.154\*\*\* | +0.202\*\*\* |
| Review rounds (Poisson) | −0.014 | −0.007 |
| Human review coverage | −0.016 | −0.002 |
| P(merged) | +0.006 | +0.011 (p < 0.10) |
| P(is a revert) | −0.059\*\*\* | −0.067\*\*\* |

- In words (p. 9): "about 9% more human comments post-mandate", and AI-authored PRs
  "take about 20% longer from first human review to merge and 22% longer in total
  cycle time". No difference is detected in rounds or in human coverage.
- These are elapsed times, not reviewing time. Late auto-approval "biases the measured
  effect toward zero" (p. 9).
- Figure 11 (p. 15) labels review lead +23% and pickup +9%, where Table VI gives
  about 20% and 15% (derived). The paper does not explain this.
- By developer (Table I): average review time +0.111\* with adoption, −0.029 after
  the mandate; average review comments +0.037 (p < 0.10) and +0.340\*\*\*.

### Cycle time of the organisation (Suppl. C-D, p. 15; Figure 12)

The 90th-percentile cycle time of merged PRs peaked "near 66 hours" and receded in
early 2026. "However, the recovery comes from a change in which PRs go through
review." For PRs with substantive review it peaked near 114 hours and stays "around 73
hours in 2026, above its ∼63-hour pre-ramp level". The company "kept pace by routing
work around human review rather than by reviewing faster" (§IV-C, p. 9). Descriptive,
no uncertainty.

### Quality proxies

- **Merge rate.** By developer: +0.006 with adoption, −0.013\* after the mandate
  (Table I). "The merge rate says little about quality, however, since once review
  becomes lenient or automated, the gate itself has changed." (p. 9).
- **Reverts.** By developer: −0.004 (p < 0.10) with adoption and +0.003 after the
  mandate (Table I), so no increase in the revert share is detected. AI-labelled PRs are less often
  reverts (Table IV). Revert PRs per developer do increase, more slowly than all
  PRs (1.4× against 1.8× at April 2026 usage; p. 9, Table XI). The outcome is
  whether a PR *is* a revert, not whether it was later reverted.
- **Follow-up fixes (Suppl. E-D, p. 19).** AI-labelled PRs are followed within 7
  days by a fix 5.3 percentage points more often (base 45.5%) and by a feature PR 4.8
  points more often (base 58.0%). "The fix-minus-placebo difference is 0.3 percentage
  points (p = 0.78) at 7 days and 0.6 points (p = 0.63) at 14 days." No difference
  detected.
- **Limits stated.** Both proxies "miss defects, incidents, and maintainability"
  (p. 9); "we cannot rule out quality costs" (§V-C, p. 10).

## Derived calculations

Repository computations by script from numbers printed in v4; none is printed there
unless said.

- 44.3 / 21.2 = 2.09 (printed); with Table X's 43.4 the ratio is 2.05. 49.3 / 22.9 =
  2.15 (printed).
- Load: 3.1 / 1.5 = 2.07; the paper prints 2.0×.
- exp(b): +0.38 gives 1.46; +0.54 gives 1.72; +0.59 gives 1.80 (printed 1.81).
- exp(b) − 1: +0.354, 42.5%; +0.093, 9.7%; +0.11, 11.6% (the abstract's "about
  12%"); +0.143, 15.4%; +0.181, 19.8%; +0.202, 22.4%; +0.139, 14.9%; +0.083, 8.7%;
  +0.45, 56.8%.
- 61 / 35 = 1.74; 12,505 / 5,246 = 2.38; 451 + 113 = 564.
- 5.3 − 4.8 = 0.5 points, where the paper prints 0.3 for the fix-minus-placebo
  difference. Not resolved here; the printed value is reported.
- *Illustration, not a finding.* If the coverage shares apply to the same PRs and
  months as the volume series, PRs with any human review per reviewer rose about
  3.1 × (0.68 / 0.89) / 1.5 = 1.6 times, and PRs with substantive review per
  reviewer about 3.1 × (0.21 / 0.39) / 1.5 = 1.1 times. The second fits the flat
  median of commented reviews.

No estimate can be recomputed, because the data are not shared.

## Differences between v3 and v4

Both PDF texts were compared sentence by sentence, then by table. "v3" locators are
pages of the v3 PDF.

**The same in both:** title, authors, affiliations, abstract, data window, sample,
Tables I to VI, the preferred model's +0.38 (1.46×), the splitting, PR-type and working-time
values, all of §IV-C, the quality proxies, the data statement, and the absence of a
funding statement.

| Topic | v3 | v4 |
| --- | --- | --- |
| Heading of §IV-A | "A Near-Doubling That Grows with Accumulated Use" (p. 6) | "A Near-Doubling, Partly Explained by AI Adoption" (p. 6) |
| Introduction | "the gain follows each developer's own AI adoption" and "2× only after roughly nine months' usage" (p. 2) | "own" is dropped from the first sentence, and the 2× at nine months is gone (p. 2) |
| What the adoption effect contains | "including the process changes that adoption set in motion, most visibly the shift of code review onto automation" (§III-C, p. 5) | The shift "reached all developers at once, around the mandate", is absorbed by the month effects, "and it is not part of β1"; the 82% figure is new (§III-C, p. 5) |
| Developers active throughout | 246 developers, 2.3× (p. 6) | The same 246, defined as active in the baseline and in April 2026, 2.15× (22.9 to 49.3; p. 6) |
| Baseline prediction | +0.54 (1.72×) (p. 7) | +0.59 (1.81×), or +0.54 (1.72×) with the mandate term (p. 7) |
| Gain over time | "The gain grows with time on tool."; 1.51× at three months, 1.55× at six, 1.99× at nine (p. 7; Suppl. Figure 14) | "levels off after the first month of use"; 1.32×, 1.27×, 1.41× with month effects (p. 7). 1.99× survives only in the adopters-only version (p. 16). Table VII and Eq. 5 are new |
| Usage tiers before adoption | "indistinguishable from zero in every tier" (p. 7) | Heavy users swing between −0.7 and +0.6 (joint p < 0.001; p. 7) |
| Form of the use term | Not tested | Table VIII (p. 17), 1.40× to 1.59× |
| Model releases (§IV-B; Suppl. F) | "the gain cannot be attributed to particular model releases" (p. 8). Release terms without month effects: −0.123\*\*, −0.208\*\*\*, +0.613\*\*\*; use +0.039\*\*\*; placebo −0.236\*\*\* (Table XI and Figure 15, p. 19), with a month-of-year check and three further variants | **Analysis replaced.** AI users against non-users with month effects (Eq. 2, p. 6): +0.162 (p < 0.10), −0.007, −0.253; use +0.024\*\*\*; placebo +0.093. "AI users did not gain more than non-users after any model release" (p. 8; Table XIII, p. 19). Figure 15 and the variants are gone |
| Size of the gain against industry claims (§V, p. 9) | 2× "by nine months on tool"; "approaches the doublings that AI's enterprise proponents claim" | "smaller than the doublings that AI's enterprise proponents claim" |
| Company-level effect of AI (§V, p. 10) | No range | "between about 1.5×, if none of the shared increase came from AI, and 2.09×, if all of it did, and our data cannot place it within this range" |
| Conclusion of §V | "a near-doubling is attainable under favorable conditions and over a long enough horizon" (p. 9) | "a large gain from AI is possible under favorable conditions and with sustained use" (p. 10) |
| Advice to practitioners (§V-A) | "a doubling arrived only after about nine months on tool" (p. 10) | "the gain reached about 1.5× only as developers accumulated use" (p. 10) |
| Threats (§V-C) | "model effects are not identified" (p. 10) | "model effects are identified only as differences between AI users and non-users" (p. 10) |

Tables were renumbered: v3 VII, VIII, IX and X are v4 IX, X, XI and XII. v3 XI is
replaced by v4 XIII. In Figure 11 the axis label "AI premium" became "Effect of AI
authorship". The preferred model became Eq. 6, and Figure 5 (usage tiers) is now
estimated with month effects against never-adopters. The first of the four "real
work" checks no longer cites the nine months. The rest is wording.

**Quotes of the earlier brief that v4 no longer contains:** "the gain follows each
developer's own AI adoption"; "the gain cannot be attributed to particular model
releases"; "a near-doubling is attainable under favorable conditions and over a long
enough horizon".

**Part B's three points, checked in both originals:** the release analysis was
replaced; the "all developers at once" passage and the 1.5× to 2.09× range are new
in v4. All three hold.

## Source-author interpretation

- **Headline conclusion.** The authors read the results as "strong evidence that the
  adoption and sustained usage of AI raises PR throughput in an enterprise setting",
  with the caveats that throughput is a proxy and the size is uncertain without
  randomized assignment (abstract, p. 1).
- **Attribution.** Company-wide throughput "did nearly double (2.09×), but the rest of
  that increase arrived in early 2026 for all developers at once" (§V, p. 10). "We
  do not estimate any effect of AI that reached all developers in the same month"
  (p. 10): better models, AI review bots and unlogged tools are examples. Hence the
  range from about 1.5× to 2.09×.
- **Response to the target.** The authors name a response that begins exactly at
  adoption as "the main alternative explanation" (§V-C, p. 10). They argue against
  it: never-adopters faced the same target, and little added work time and no
  splitting were found.
- **Lines of code.** Larger PRs with the same number of files "may reflect more
  verbose AI-generated code" (Suppl. E-A, p. 18).
- **Review.** Work piles up downstream when AI speeds authoring "while human review
  capacity stays fixed" (p. 9). "Human attention and judgment become the bottleneck
  once AI makes authoring cheap" (§V-A, p. 10). They read more comments without more
  rounds as "more reviewer engagement" (p. 9).
- **Quality.** "evidence against a sudden drop in quality after long-term AI adoption"
  (p. 9), with quality costs not ruled out.
- **What stays open.** "how much a human must understand before code ships" (§V-A,
  p. 10).

## Repository interpretation

*Repository inference, not the authors' statements.*

- **Throughput.** Within this firm, authored PRs per developer rose with logged AI
  adoption: 1.46× in the main estimate, positive in every estimator, not
  significant in one. The rest of the 2.09× is common to all developers and the
  source cannot say how much of it is due to AI.
- **Load.** The "2.0×" says that PRs grew faster than reviewers. It does not say
  that each reviewer took in twice the content or did twice the reviewing. Two
  things pull it apart: a growing share of PRs had no human review, and size per PR
  rose. The source does not combine them.
- **Attribution of the load.** v4 makes this weaker than v3 did. Much of the growth
  in volume came in early 2026 for users and non-users alike, and automated review
  arrived for everyone at once around the mandate.
- **Thinner review.** The ~39% to ~21% fall is real as printed, but by Figure 10
  most of it precedes the mandate and the main growth in volume. Reading it as a
  response to rising load is not supported by its timing.
- **Waiting.** AI-labelled PRs take longer within author, month and size. This is
  elapsed time on a label that is not random.
- **Quality.** No difference detected on short proxies is not evidence of no harm;
  detection, escaped defects, incidents, understanding and ownership are not measured.

## Hypothesis cards this source bears on (HUM-3, #177)

Judgments for the calling issue; no matrix row, strength or verdict is set here.

### HUM-3

| Part | Judgment | Finding and locator |
| --- | --- | --- |
| Premise: more new content per receiving person | `Supports`, indirect and narrow | PRs per reviewer about 2.0× (§IV-C, p. 8) and median PR size 35 to 61 lines (p. 7) |
| Mechanism and consequences | `Cannot distinguish`, indirect | Longer waits (Table IV), thinner and automated review (p. 9); no checking time, understanding or later detection |
| Remedy | `Cannot distinguish`, indirect | Automated review was adopted, not compared (p. 5, 9) |

*Note, 2026-12-26.* The judgments in this table, and in the paragraphs under it,
are those of the rewrite of 2026-12-25 and are kept as written. The HUM-3
matrices no longer carry these labels. After a check by a model outside the
Claude family, the maintainer decided on 2026-12-26 to follow it, and the
premise row became `Cannot distinguish`. Since the re-labelling of the same day
(#236) it is `Consistent` (`neighbour, ALT-3, ALT-5`): consistent with the
premise, but on a neighbour of the outcome and also predicted by ALT-3 and
ALT-5. The mechanism and remedy rows are `Not informative` (`no-exposure`). The
matrices hold the current labels; see *Repository locations using the source*.

**Premise, element by element.**

- *New content:* PR counts and PR size, separately. Content per reviewer is not
  computed.
- *Per receiving person and period:* yes for counts, as a ratio of two growth
  factors; the pool rule is not stated and PRs with no human review are included.
- *At a handoff:* code to review only.
- *Against a comparator:* the same firm in January–April 2025; no concurrent
  comparison group.
- *Under measured upstream AI use:* AI use is logged, and about 90% of PRs were
  AI-labelled at the end (Figure 2; p. 8), but the ratio is not attributed to it. In the
  models with month effects, no difference is detected at 5% in lines per PR
  (+0.11, p < 0.10) or lines per developer (+0.06).

ALT-3 predicts the same series: the goal counted merged PRs, so more PRs per
reviewer is what a response to the target would also give. The authors' checks argue
against splitting, but not against longer code for the same work. ALT-5 predicts it
too: the mandate, the arrival of Claude Code and review bots, and an increase shared
by all developers in early 2026 fall in the same window. The source does not
separate these from AI use, so the support is for "volume per reviewer rose where AI
use rose", not for "AI use raised it".

**The mechanism's four distinguishing predictions.**

| Prediction (HUM-3 card) | Judgment | Why |
| --- | --- | --- |
| 1. Responses scale with new content per receiver, not with the number of changes | `Cannot distinguish` | Eq. 4 controls for lines and files, but their coefficients are not printed and content per reviewer is not measured; the load series is a count and is not linked to waits |
| 2. Active checking time per unit of content falls as changes grow, more steeply under higher volume, with later loss | `Not applicable` | Only elapsed time; no later understanding or detection |
| 3. The effect appears without a handoff, in self-checking | `Not applicable` | Self-checking is not studied |
| 4. The effect is stronger where machine checking is thinner | `Not applicable` | One handoff; no comparison by strength of machine checking was found |

The same source does show three of the card's listed responses side by side: longer
waits for AI-labelled PRs, a smaller share with human comments, and a hand-off to
automated review. It does not scale any of them to volume per reviewer.

**The five remedies.**

| Remedy | Judgment | Why |
| --- | --- | --- |
| Smaller batches | `Not applicable` | PR size rose; no size policy was tested |
| Automated tests or checks before handoff | `Not applicable` | Not studied |
| AI-written summary or explanation | `Not applicable` | Not studied |
| AI tools for the receiving role | `Cannot distinguish` | Automated review spread, with no comparison of receivers with and without it |
| Verification returned to the author | `Not applicable` | Not studied |

**Rivals.**

| Rival | Judgment | Finding |
| --- | --- | --- |
| ALT-1: functions preserved by substitutes | `Cannot distinguish` | Automated review replaced human coverage and short proxies did not worsen, which fits; detection and understanding are not measured |
| ALT-2: temporary, then recovery | `Cannot distinguish` | The 90th-percentile cycle time receded, but by routing PRs around human review; substantive review stayed slower than before (Suppl. C-D) |
| ALT-3: task mix, scope, counting | `Cannot distinguish` | As above |
| ALT-5: selection or concurrent change | `Cannot distinguish` | As above. For the throughput estimate, month effects remove shared change but not selection into adoption at a given date |
| ALT-6b: cost exceeds benefit | `Cannot distinguish` | Spend per author about 20×, with no value or review-time cost (p. 6–7) |

### Other cards (not re-assessed)

The source also has rows in COD-1, COD-2, REV-1 and REV-2. Those cards were not
judged again; *Repository locations using the source* says for each row whether its
basis changed. In v3 terms the earlier brief also listed H0-A, H0-B, ALT-1, ALT-5
and ALT-6a as context. That stays true: no delivery, release or user outcome is
measured.

**Dependence.** Hao He, Shyam Agarwal and Bogdan Vasilescu also wrote
[P-2025-12](2025-he-cursor-velocity-quality.md) and
[P-2026-02](2026-agarwal-agent-adoption.md). The data here are separate and
proprietary, but the three share authors, group and approach: one family
(`cmu-vasilescu-group`), not independent confirmations.

## Source strength

Appraises v4. Marks that differ by named result are given per result.

- Source kind: study (preprint).
- Design (studies), a class per named result:
  - developer-level throughput and PR size (Tables I, IX, X; main estimate):
    quasi-experimental, staggered difference-in-differences (§III-C, p. 4–5);
  - AI-labelled PRs under review (Tables IV and VI): observational with controls
    (Eq. 4, p. 6);
  - review load, review coverage, reviews per reviewer, median PR size and
    organisation cycle time: descriptive time series (§III-C, p. 6).
- Selection: Minor concern (one mark for the source). Adoption was not randomised,
  and early adopters had much higher throughput before adopting, "nearly two standard
  deviations above other developers" (§III-C, p. 4); each developer is compared with
  their own earlier months. The estimation sample is 564 of 802 developers, by a
  stated rule (p. 4). One AI-forward firm. The label "may select toward safer
  changes" (p. 9).
- Confounding, a mark per named result:
  - developer-level throughput with month effects (main estimate; Table IX): Minor
    concern. Month effects absorb the mandate and every other shared change, and no
    pre-adoption coefficient of the throughput event study is significant (joint
    p = 0.28; p. 16); two estimators shrink the estimate, one to no difference detected
    (Table IX). A change of behaviour that starts at adoption is not excluded (p. 10);
  - developer-level results from the baseline model (Table I: average PR size,
    revert and merge rates; merged PRs, footnote 6; Table X, adoption column): Minor
    concern. Shared change is handled only by one post-mandate term, not by month
    effects; no pre-adoption test is printed for size, merge or revert; and with month
    effects no difference is detected at 5% in lines per PR (+0.11, p < 0.10; Table X);
  - AI-labelled PRs: Minor concern. Author, month and size are controlled;
    "unmeasured complexity" is not (p. 9);
  - the descriptive series: Major concern. Mandate, tools, review bots and
    calendar trend move together and nothing separates them.
- Measurement validity: Minor concern. AI use comes from logs. Outcomes are counts,
  sizes and elapsed times; the rule for counting reviewers was not found; the quality
  proxies are short-term and, by the authors, miss defects. A row that relied on the
  proxies for quality would need a stricter mark.
- Precision and reported uncertainty, a mark per named result:
  - developer-level results and AI-labelled PRs: Minor concern. Significance marks or
    p-values only in the tables; the event-study figures show 95% bands. No interval is
    given for 1.46×;
  - the descriptive series: Major concern. No uncertainty.
- Conflict of interest: Minor concern. Funding and conflicts are not stated in the PDF
  text. The firm's role "was limited to data sharing" and no employee is an author
  (footnote 1, p. 3). The firm is described as using AI coding tools and as having AI
  features in its product; the paper does not say that it sells coding tools.
  Hao He's post at Microsoft came after the work (p. 1), so it is not counted.
- Transparency of data, method or code: Minor concern. Models and rules are described
  and code is linked (not opened); the data cannot be shared (p. 11).
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself is
  derived per hypothesis, with fit, beside each matrix row):
  - developer-level throughput and PR size: quasi-experimental; none;
  - AI-labelled PRs under review: observational with controls; none;
  - review load, coverage, reviews per reviewer, median PR size, cycle time:
    descriptive; two (confounding, precision).

**Facts for the E3 cap.** The cap concerns a study that a vendor runs on its own
customers' or users' data (`governance/hypothesis-evaluation.md`, *Caps (#181,
E3)*). Here university authors and one independent researcher analyse data that one
anonymous firm shared about its own staff. The firm is a user of AI coding tools and
took no part in the analysis, as printed. On these facts the cap does not appear to
apply; the decision is not this brief's.

## What the source does not establish

- That AI use caused the 2.0× load per reviewer, or how much of the 2.09×.
- How much new content each reviewer took in, how reviewers were counted, or how
  much time they spent checking.
- That larger PRs hold more useful work, or that PR size did not change with AI use:
  the model with month effects detects no difference at 5%, which is not equivalence.
- That review became thinner because load rose.
- That automated review keeps the functions of human review, or that quality held:
  defects found, escaped defects, incidents, maintainability, understanding and
  ownership are not measured.
- A direct effect of the mandate, an effect of any model release, or anything about
  a remedy.

## Limitations, conflicts and external validity

- One AI-forward firm with uncapped budgets, many new repositories and a public
  target; the authors call their estimates an upper bound (§V-C, p. 10).
- The target counts the outcome studied.
- The slope for accumulated use is an association (§V-C, p. 10); few developers were
  left without AI late in the window.
- The label is the company's, and how it is attached was not observed.
- The window ends in April 2026, with volume still rising and human coverage falling.
- Discrepancies inside the paper: 44.3 against 43.4 PRs; +0.369 outside the stated
  range; 0.3 points against 5.3 − 4.8; 84% against 85%; Figure 11 against Table VI.
- Copy limits: v1, v2 and the code repository were not opened. Figure readings are
  approximate and marked.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry, with the registry row and the line in
  `evidence/primary/README.md`. All three were changed to name v4, with v3 as
  history, in the same change as this rewrite.
- `report/appendices/mechanism-hypotheses.md`, built from `research/hypotheses/`. For
  each use, whether the finding it rests on changed between v3 and v4 (cards other
  than HUM-3 were not re-assessed):

| Use | Rests on | In v4 |
| --- | --- | --- |
| HUM-3 premise, `Supports` / `Weak` | PRs per reviewer 2.0×; median size 35 to 61; Table I size +0.317 | Unchanged. The size result with month effects (+0.11, p < 0.10) was in both versions and was not in the brief. Attribution is weaker |
| HUM-3 mechanism, `Cannot distinguish` / `Weak` | Coverage series; Table IV; revert rate | Unchanged |
| HUM-3 remedy, `Cannot distinguish` / `Weak` | Automated review adopted, not compared | Unchanged |
| COD-1 correct accepted useful change, `Weakens` / `Weak` | Merged PRs +0.347 against +0.354; merge rate 91% to 85% | Unchanged |
| COD-1 activity against delivery output, `Cannot distinguish` / `Weak` | The same | Unchanged |
| COD-2, `Cannot distinguish` / `Weak` | Median PR size 35 to 61 | Unchanged |
| REV-1 review-process component, `Supports` / `Moderate` | Table IV: +0.181 and +0.202 | Unchanged |
| REV-1 demand/capacity mechanism, `Cannot distinguish` / `Weak` | Load and coverage series; quality proxies | Unchanged |
| REV-2 specified combination, `Cannot distinguish` / `Weak` | Automated review adopted, not isolated | Unchanged |
| REV-2 tested AI review aids, `Cannot distinguish` / `Weak` | Automated review 19% to 84%, fewer reverts | Unchanged |
| COD card, prose | "the merge gate itself changed as automated review grew"; size "describes exposure" | Unchanged |
| REV card, prose | Lead and cycle time, load, coverage, quality proxies, receding 90th-percentile cycle time | Unchanged. The receding time comes from PRs routed around human review, in both versions |
| System model (register) | Larger PRs; coverage; "peaking and receding" cycle time | Unchanged, with the same caution |
| HUM-3 card, prose | The version sentence, the pull-request-size sentence and *Next* | Rewritten in the same change as this rewrite: the version sentence now says the figures are the same in v3 and v4; the size sentence names the baseline model and the result with month effects; *Next* names the final verification |

**State of the HUM-3 rows on 2026-12-26.** The table gives the labels of
2026-12-25. The three HUM-3 rows have changed since, without a new reading of
the source: the premise row went from `Supports` to `Cannot distinguish` on
2026-12-26 (see the note under the table of judgments above). State on
2026-12-26, after the re-labelling under #236 and the addition of an occurrence
part: premise `Consistent` (`neighbour, ALT-3, ALT-5`) / `Weak`; mechanism
`Not informative` (`no-exposure`) / `Weak`; remedy `Not informative`
(`no-exposure`) / `Weak`; occurrence part (pull requests per available reviewer;
one firm) `Consistent` (`definition-change, sample-change,
denominator-undefined, selective-reporting`) / `Weak`, the four reasons as
resolved by independent review 1 of the occurrence part (both labellers named
`denominator-undefined`, and one named all four). The matrices hold the current
labels. The seven rows for the other cards in the table are unchanged.

No use was found that rests on a finding v4 dropped (the 2× at nine months, the v3
release analysis, or a near-doubling as attainable). No README, protocol or report
chapter names the source. Records under `governance/` and `CHANGELOG.md` mention it;
they are records, not uses.

## Repository integration audit

- Source ID and exact version: P-2026-12, arXiv v4 (1 December 2026), PDF SHA-256
  prefix `3a72cd9584da0db1`; v3 (prefix `93ce175ade29f909`) as history. Both read
  2026-12-25.
- Search on 2026-12-25 (read-only) for "P-2026-12", "He et al." and "2607.01904"
  across the working tree: the locations above.
- The registry row, the index line, the `REFERENCES.md` entry, three sentences of the
  HUM-3 card and its `next_action` were changed in the same change as this rewrite.
  No matrix row, direction, strength or verdict was changed.
- Protocol outcome: **No protocol change**.
- Integration status: proposed **Verified**, `Last verified` 2026-12-25, in the final
  verification PR (see *Final verification proposal*). Until then it was
  **Needs re-verification**, `Last verified` —, from the reset of 2026-12-25.

## Independent review

- **This rewrite (v4).** Primary agent: #177 AC-8 source-reviewer, `claude-opus-5-6`
  (Claude Opus 5.6), 2026-12-25. Review 1 (head `e629c32`, `claude-sonnet-5-6`)
  returned **Corrections required**, since applied;
  [record](../../governance/reviews/issue-177-2026-12-25-p-2026-12-flow-c-review-1.md).
  Review 2 (head `7fbe9db`, `claude-sonnet-5-6`) returned **Confirmed**;
  [record](../../governance/reviews/issue-177-2026-12-25-p-2026-12-flow-c-review-2.md).
  Later outcomes are recorded under `governance/reviews/`.
- *History: reviews of the text written from v3, all by Claude Fable 5.2
  (`claude-fable-5-2`) in clean sessions. They do not cover this text.*
  - #153, first review, part 2 (2026-11-29, head `37153f9`): **Corrections required**,
    since applied;
    [record](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md).
  - #153, repeat review (2026-11-29, head `0132044`): **Confirmed**;
    [record](../../governance/reviews/issue-153-2026-11-29-batch-b-rereview.md). A
    further check of head `ad1f91b` was also **Confirmed**;
    [record](../../governance/reviews/issue-153-2026-11-29-batch-b-review-4.md).
  - #146, final verification (2026-11-30): review 1 **Confirmed**
    ([record](../../governance/reviews/issue-146-2026-11-30-final-verification-review.md)),
    reviews 2 and 3 **Corrections required**
    ([2](../../governance/reviews/issue-146-2026-11-30-final-verification-rereview.md),
    [3](../../governance/reviews/issue-146-2026-11-30-final-verification-review-3.md)),
    review 4 **Confirmed** for head `b46d376`
    ([record](../../governance/reviews/issue-146-2026-11-30-final-verification-review-4.md)).
    The source was `Verified` / 2026-11-30 until the reset of 2026-12-25.
- Part B of the #177 final review (2026-12-25) compared v3 and v4 where the HUM-3 card
  relies on the source; it did not re-review the source.
