+++
source_ids = ["P-2026-12"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# He et al.: an enterprise "2×" mandate, AI adoption and review load

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 2 passages that were wrong, imprecise
or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). On the
same day a further session compared it with the original for REV-1 and TST-2. What it
found is added under *Further results of the original, second look*, and 2 passages that
were wrong, imprecise or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-28, #236 (step 4): marks by result

This section supersedes the state sentences of the dated sections below.

- **Trigger.** The source is unchanged: the arXiv listing, read again on
  2026-12-28, gives v4 (1 December 2026) as the latest version. What changed is
  this brief, before the HUM-3 matrices are labelled again (step 4 of
  [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236)).
  Three things were open. The rubric now asks for a measurement mark for each
  named result where a source's results are measured differently
  (*Measurement by result* in the
  [source strength rubric](../../governance/hypothesis-evaluation.md#source-strength-rubric)).
  Review 3 of the change of 2026-12-27 left five small points to the next
  change of #236. And a review comment on that change found one sentence about
  the code to be too wide. A change to a brief that repository text relies on,
  with the source unchanged, is Flow D.
- **Marks.** The measurement item of the strength checklist gives a mark for
  each named result, the load per reviewer included, and the last bullet counts
  the major concerns of each. The earlier item had one mark for the source, named
  the results that would need a stricter one, and left the mark for the load
  ratio open. The design, confounding and precision items and the last bullet now
  also name results that they had left out: average review time and comments,
  merge and revert rates, follow-up fixes, the company's PR volume, the share of
  AI-labelled PRs, and the inset of Figure 7; and, since independent review 1 of
  this change, the results by group and by usage tier, PR types, the working-time
  measures, the model releases, the size of AI-labelled PRs, the raw growth per
  developer and per engineer, tool spend, the two throughput results on adopters
  only, and the terms of Table I, and the residual mandate term of Table II, for the
  months after the mandate.
- **Corrected.** The bullet on PRs flagged `is_generated` (*Review timing,
  comments and three discrepancies*) repeated the README's statement, which is
  narrower than what the code does.
- **Added from v4.** Four passages that the brief had not recorded: the caption
  and the inset of Figure 7, whose inset has a series for reviews of every kind
  taken together; the sentence of the introduction on how many PRs a reviewer
  handled (p. 2); the sentence on how the organization closed the gap between
  volume and reviewers (p. 8–9); and substantive review among merged PRs
  (p. 15).
- **Completed.** The account of what the merged labelling and rating records
  took from this brief now names both sentences corrected on 2026-12-27, and the
  passage on templated events says how far the code's flag reaches (points N1
  and N5 of review 3 of that change). The Poisson estimate of throughput is now said
  to come from a model with month effects.
- **Not changed.** Every other finding, quotation, number and locator; the
  version read; the judgments recorded for HUM-3; the marks of the other
  checklist items for every result that had one, with three exceptions (the inset of
  Figure 7, new in this brief, gets its own); every row of the register. The first
  exception is the precision mark of the values that the paper prints without any
  measure of uncertainty; the precision item lists them. By the rubric they are
  Major concern; until now they had the Minor concern of all developer-level results
  and AI-labelled PRs. Of the rows, only those of COD-1 rest on one of them (merged
  PRs, +0.347), and they are `Weak` already. The second is the confounding mark of
  the terms of Table I, and the residual mandate term of Table II, for the months after
  the mandate, which are not effects of AI use: from Minor concern, as for the rest of
  those tables, to Major concern, with their class from quasi-experimental to
  observational with controls. The third is the same change for the estimate without
  never-adopters (+0.369, Table IX), whose model has no month effects. No row rests on
  either.
- **States.** Evidence review stays **Reviewed brief**. Integration audit is
  proposed as **Verified** with `Last verified` 2026-12-28, in the same pull
  request as the change
  ([same-PR final verification](../../governance/status-model.md#same-pr-final-verification);
  [implementation record](../../governance/reviews/issue-236-2026-12-28-hum3-step-4-preparation-implementation.md)).
  The proposal stands only if the independent review of the head that carries
  it is `Confirmed` on that date (record
  `governance/reviews/issue-236-2026-12-28-hum3-briefs-review.md`, which is also
  the `verification_id`) and the pull request merges as a merge commit. The
  front-matter value `independent_review = "Confirmed"` is part of that proposal
  (the evidence-state check requires it with `Verified`). The same review and
  the same identifier serve the brief of P-2026-13, which changes in the same
  pull request. Until the merge `main` keeps `Verified` / 2026-12-27, which
  describes the brief before this change.
- **Uses found on 2026-12-28.** Those of 2026-12-27. Each was compared with what
  changed here; see *Repository locations using the source*.

## Earlier state — 2026-12-27, #236 (step 2): the authors' code read (history)

*History, kept as written. The review it awaited was filed: `Confirmed` for head
`69f1097`
([record](../../governance/reviews/issue-236-2026-12-27-p-2026-12-code-reading-review.md)),
and the pull request (#244) merged on 2026-12-27 as a merge commit. The state it
proposed, `Verified` / 2026-12-27, described the brief until the change of
2026-12-28 (above). "Above" and "below" in it are statements of that date, and
one sentence on the code that it left standing is corrected above.*

This section supersedes the state sentences of the dated sections below.

- **Trigger.** The source is unchanged: the arXiv listing, read again on
  2026-12-27, gives v4 (1 December 2026) as the latest version. What changed is
  this brief. The statistical code that v4 links was read for the first time,
  under step 2 of
  [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
  and that reading showed one sentence of the brief to be wrong. A change to a
  brief that repository text relies on, with the source unchanged, is Flow D.
  The findings went to the maintainer first
  ([report](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8119750270)).
- **Corrected.** The numerator of the review-load ratio. From 2026-12-25 the
  brief said that it was the non-bot PRs per month *of the estimation sample*.
  By the caption of Figure 4 and by the code it is the company-wide count
  (*Review load per reviewer*). The summary in the registry row now names that
  frame, and the frame of the coverage shares. Review 2 of this change found a
  second sentence to correct. Under *How reviewers were counted* the brief said
  that no rule was found in v4 beyond the words "developers acting as reviewers",
  and it left out v4's sentence on which review events are treated as automated
  (§III-B, p. 4). That sentence is now quoted, with what each computation in the
  code does with it.
- **Added.** The section *The statistical code linked by the authors*: the two
  computations of the reviewer pool and the load ratio; what the code gives and
  does not give on rules, counts, periods and measures; the label and the frame
  behind Figure 2; the frames of the other series; and what the code shows
  about three discrepancies inside the paper. Under the findings, *Share of
  AI-labelled PRs*, with the caption of Figure 2 and the paper's sentences on
  the label, which the brief had not quoted. Pointers to these from the
  findings, the derived calculations, the limitations and the HUM-3 section.
- **Reworded, marks unchanged.** Two items of the strength checklist
  (measurement validity; transparency of data, method or code).
- **Not changed.** Every other finding, quotation, number and locator; the
  version read; the judgments recorded for HUM-3, which are kept as written
  with a dated note; every label, reason, strength and verdict in the register.
- **States.** Evidence review stays **Reviewed brief**: the two sentences are
  corrected here, and the corrected and added text is under the independent
  review of this change. Integration audit is proposed as **Verified** with
  `Last verified` 2026-12-27, in the same pull request as the change
  ([same-PR final verification](../../governance/status-model.md#same-pr-final-verification);
  [implementation record](../../governance/reviews/issue-236-2026-12-27-p-2026-12-code-reading-implementation.md)).
  The proposal stands only if the independent review of the head that carries
  it is `Confirmed` on that date (record
  `governance/reviews/issue-236-2026-12-27-p-2026-12-code-reading-review.md`,
  which is also the `verification_id`) and the pull request merges as a merge
  commit. The front-matter value `independent_review = "Confirmed"` is part of
  that proposal (the evidence-state check requires it with `Verified`). The
  reset that Flow D asks for and the new verification are in one pull request:
  no merged state of the source is `Needs re-verification` in between, and
  until the merge `main` keeps `Verified` / 2026-12-25, which describes the
  brief before this change. Reviews 1 and 2 of this change (heads `d6dc310`
  and `1f04653`) were `Corrections required`
  ([record 1](../../governance/reviews/issue-236-2026-12-27-p-2026-12-code-reading-review-1.md),
  [record 2](../../governance/reviews/issue-236-2026-12-27-p-2026-12-code-reading-review-2.md)).
  With two such outcomes the round limit applied. On 2026-12-27 (14:45 UTC) the
  maintainer answered the decision card in words and took its first option,
  "Correct, then a short review": the corrections are made and then reviewed
  once more.
  The corrections of both reviews are in the head that carries this proposal.
  See *Independent review*.
- **Uses found on 2026-12-27.** Those of 2026-12-25 and the occurrence part of
  HUM-3, added on 2026-12-26: the registry row, the primary index line,
  `REFERENCES.md`, the independence note in the P-2026-20 brief, and the
  hypothesis register built from `research/hypotheses/` (eleven matrix rows in
  HUM-3, COD-1, COD-2, REV-1 and REV-2, and prose in the HUM-3, COD and REV
  cards, the system model and the gap map). Each was compared with v4 and,
  where it depends on how a number was computed, with the code; see
  *Repository locations using the source*.

## Earlier state — 2026-12-25, #177 (HUM-3) final verification (history)

*History, kept as written. The review it awaited was filed: `Confirmed` for head
`cfbd738`
([record](../../governance/reviews/issue-177-2026-12-25-p-2026-12-verification-review.md)),
and the pull request (#234) merged on 2026-12-26 as a merge commit. The state it
proposed, `Verified` / 2026-12-25, described the brief until the change of
2026-12-27 (above).*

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
of 2026-12-25 (above).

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
  | v4 | Tue, 1 Dec 2026 01:06:45 | Whole PDF text; Figures 4, 6, 7, 10 and 12 also as images. On 2026-12-27: Figure 2 as an image, and Figures 2 and 4 enlarged (rendered at 600 dpi) to read values off them |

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
  cannot be shared." (Data Availability, p. 11). "Our statistical analysis code is
  at" github.com/CMUSTRUDEL/2x-mandate (the same paragraph). The code was not
  opened for the rewrite of 2026-12-25; it was read on 2026-12-27.
- **Code copy (2026-12-27).** A clone of `https://github.com/CMUSTRUDEL/2x-mandate`
  made on 2026-12-27, when the remote head was
  `eb565755e3c3d950639912aa19573035c0b13168`; the remote has one branch, `main`,
  and no tags. Three commits: `a5f53539` and
  `315b8ff2` (both of 23 October 2026, 12 minutes apart) and the head (committed
  `2026-12-01T00:57:27Z`, nine minutes before v4 was submitted to arXiv; message
  "Update analyses to match the revised paper"). The head has 14 files: a README,
  eleven R scripts under `R/`, `reproduce.Rmd` and `.gitignore`. Every file was
  read in full, and the two earlier commits were read as differences. Nothing was
  run, and the repository holds no data and no output. Quotes from the code in
  this brief were checked against the files and messages of those commits, not
  against the PDF text; the
  [implementation record](../../governance/reviews/issue-236-2026-12-27-p-2026-12-code-reading-implementation.md)
  gives the counts.
- **Version check, 2026-12-27.** The arXiv listing gives v4 as the latest version,
  with the four submission times above, and no comment or journal reference.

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
  never-adopters)". Footnote 5 (p. 6), attached to the per-developer increase, says:
  "Like the other overview figures, this is computed on the estimation sample (the
  564 developers with 3+ active months)." One series in Figure 4 is not on that
  sample: its PR volume is company-wide by the caption (*Review load per
  reviewer*).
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
  explained in v4; the code computes this mean with and without repeated
  developer-months and does not show which computation gave 44.3 (*The
  statistical code linked by the authors*). The 246 developers active in both
  periods rose 2.15× (22.9 to 49.3; p. 6).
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
  Callaway–Sant'Anna +0.162, no difference detected. A Poisson model with month effects
  that keeps zero-output months gives +0.24 (p < 0.001; p. 7; p. 17). §V-C (p. 10) gives the range as "+0.13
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
  before/after figure with no uncertainty; by the code it is the median over the
  PRs of estimation-sample developers. PRs of ten lines or fewer fell from 31%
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

### Share of AI-labelled PRs (§III-B, p. 3–4; Figure 2, p. 4)

- **The label.** "Throughout the paper, we call PRs with this label AI-authored"
  (§III-B, p. 3); the label is the company's `created-by-ai`. "The label is sparse
  before the mandate" (p. 3) "and marks most PRs by the end of our window (Figure
  2)." (p. 4).
- **Figure 2 (p. 4).** Caption: "The share of AI-authored PRs climbs from near zero
  to ∼90%, with the steepest rise after the Opus 4.5 release." The vertical axis is
  "Share of AI PRs"; the figure has one point a month from January 2025 to April
  2026 and prints 91% at its end. §IV-C cites it: "As AI-authored PRs grew to ∼90%
  of the total (Figure 2)" (p. 8).
- ***Read off the figure.*** About zero in January to April 2025 and about 3% in
  May; about 15% in June 2025, the month of the mandate; between about 22% and 37%
  from July to December 2025; about 58% in January 2026, 79% in February and 90%
  in March.
- **Over the whole window.** 30.2% of the 196,212 non-bot PRs carry the label
  (Table V, p. 14). The only other values that v4 prints for the share of
  AI-authored PRs are those of Figure 2 (above), and by the code that series
  counts more than this label (next bullet).
- **By the code** the series in Figure 2 counts a PR that has *any*
  AI-attribution label, on the estimation sample. v4's text gives about 90% as
  the share of PRs with the `created-by-ai` label (p. 3, p. 8), but by the
  published code that number is the broader series, so it cannot be confirmed as
  the share with that label; see *The statistical code linked by the authors*.

### Review load per reviewer

- **The series (§IV-C, p. 8).** "PR volume grew 3.1× over the early-2025 baseline
  (Figure 4), while the pool of developers acting as reviewers grew only 1.5×, so the
  load per reviewer roughly doubled (2.0×)."
- **What is divided by what.** The company's non-bot PRs per month, divided by the
  pool of reviewers. The volume is company-wide: the caption of Figure 4 says
  "while the company-wide PR volume (gray area, right) grows 3.1×" (p. 6), and the
  code takes it from all PRs not flagged automated, by month of creation (*The
  statistical code linked by the authors*). The numerator includes PRs that got no
  human review, a share that grew over the window (next heading), and PRs written
  without AI. It is PRs *per available reviewer*, not PRs reviewed, and not lines.
  The introduction words the same result as PRs handled: "Each reviewer handled
  about twice as many PRs" (§I, p. 2). No other count for it is given; by §IV-C the
  2.0× is the volume over the pool.

  *Corrected 2026-12-27 (#236).* From 2026-12-25 this bullet began: *The non-bot
  PRs per month of the estimation sample (Figure 4; footnote 5), divided by the
  pool of reviewers.* That was wrong. Footnote 5 is attached to the per-developer
  increase, and the volume in Figure 4 is company-wide by its caption.
- **How reviewers were counted.** v4 gives no rule for the pool beyond the words
  "developers acting as reviewers", and prints no pool size. It does say which
  review events it treats as automated: "We also mark a review event as automated
  when its author is a flagged bot or its body matches a templated-tool pattern."
  (§III-B, p. 4). It does not say whether the pool was counted with that rule.
  The authors' code holds two computations of the pool, which differ, and no
  counts; see *The statistical code linked by the authors*.

  *Corrected 2026-12-27 (#236, after review 2 of the code reading).* From
  2026-12-25 this bullet read: *No rule was found in v4 beyond the words
  "developers acting as reviewers", and no pool size is printed.* It left out
  v4's sentence on automated review events. So did the first wording of this
  change, which review 2 read: *v4 gives no rule beyond the words
  "developers acting as reviewers", and prints no pool size.*
- **Period and uncertainty.** April 2026 against January–April 2025. No interval and
  no model. Read off Figure 4 (p. 6), most of the growth in volume comes after
  January 2026; its right-hand axis gives total PRs a month, about 6 thousand in
  January–April 2025 and about 19 thousand in April 2026.
- **Per reviewer (§IV-C, p. 9; Figure 7, p. 8).** "the median reviewer's commented
  reviews stayed flat (∼3 per month) while their silent approvals roughly doubled
  (Figure 7), so most of the added load went to approvals without comment". Figure 7
  labels April 2026 as 16 silent and 4 commented. *Read off the figure:* silent
  approvals were about 10 to 12 a month in January to May 2025, 8 in December 2025
  and 16 in April 2026. So they doubled from the December low, but rose by roughly
  half from early 2025.
- **Reviews of every kind, around a developer's own adoption (Figure 7, caption
  and inset, p. 8).** *Added 2026-12-28 (#236, step 4).* Caption: "Review activity
  rises after adoption, faster in light-touch (approve-only) than substantive
  review. Inset: a within-developer event study around their own AI adoption
  (developer fixed effects, mandate control) shows the same gap." The inset has
  two series, "all reviews" and "substantive", against "months since adoption".
  No value is printed for it, its vertical axis has no title, and the text of the
  paper does not discuss it. *Read off the inset, enlarged:* before adoption both
  series lie within about 0.1 of zero, and in the month of adoption at about −0.15
  and −0.07. After it "all reviews" stands at about +0.2 at one month, +0.3 to +0.4
  at two to six, +0.55 at seven and eight and +0.66 at nine (band about +0.5 to
  +0.8); "substantive" at about +0.1 at one month, +0.2 to +0.3 at two to six and
  +0.4 from the seventh (band at nine about +0.25 to +0.55).

  By the code the axis is in log points: the outcome is log(1 + *n*), where *n*
  is the number of PRs that the developer first reviewed in the month, or, for
  "substantive", of those on which the developer commented or requested changes.
  The developer's own PRs, and events flagged automated or templated, are left out
  (`R/figure_data.R:22-23`, `R/figure_data.R:41`, `R/figure_data.R:114-132`,
  `R/04_figures.R:469`). Only developers who adopted AI are in it, in months in
  which they authored a PR, and only those with at least three such months
  (`R/04_figures.R:433-441`, `R/04_figures.R:466-467`).
  The model has developer fixed effects, a term for the months after the mandate
  and no calendar-month effects; the points at minus six and at nine hold the
  earlier and the later months as well; the bands are 95% intervals
  (`R/04_figures.R:469-474`). *Repository reading:* this follows the
  reviewer's own use of AI, not the use of AI upstream of the review, and a rise
  that all developers shared, beyond one step at the mandate, stays in it.

### Human and automated review coverage

- **Any human review** "fell from 89% to 68%" of PRs; **automated AI review** "increased
  from ∼19% to ∼84%" (§IV-C, p. 9; Figure 6, p. 8, whose label says 85%). After June
  2025, "82% of PRs received an automated review, whether or not their author used AI
  that month" (§III-C, p. 5). By the published code both series count a review or
  comment event of any bot or template, and not of AI reviewers alone (see *Further
  results of the original, second look*).
- **Substantive review** (with a human-written comment) "fell from ∼39% to ∼21% of PRs
  while silent approvals stayed at ∼50%" (p. 9; Figure 10, p. 14). Read off Figure 10,
  silent approvals are not flat (see *Further results of the original*).
- **Timing, *read off the figures*.** Substantive review was about 29% in January
  2025, 36% in February, 45% in March, 47% in April, 28% in May and 25% in June;
  after that it stays between about 18% and 27%. So most of the fall came in May
  2025, *before* the June mandate, and the ∼39% baseline includes a March–April
  peak. The authors call March–April spikes in commented reviews recurring and
  "driven by a few" high-volume reviewers (Figure 9, p. 14, on means per reviewer).
  Human coverage stood at about 80% to 85% from May 2025 to January 2026, near 77% in
  February and March, and reached 68% only in the last month. Automated review rose from about 35% in May to about 75%
  in June 2025.
- "The organization closed this gap partly with more human review but mostly by
  moving review to automation" (§IV-C, p. 8–9; the gap between the volume and the
  reviewer pool). Automated review "replaced part of human review rather than only
  adding to it" (p. 9).
- **Frame.** The coverage shares are computed on the estimation sample. Footnote
  5 (p. 6) says so of "the other overview figures", without listing them; Figure
  10 is captioned "among non-bot PRs on the estimation sample" (p. 14); and by
  the code the figure of the coverage shares (Figure 6) is one of the overview
  figures and is drawn from the estimation-sample series (`R/04_figures.R:210-212`,
  `R/04_figures.R:258-261`, `R/04_figures.R:349`). The volume and the reviewer
  pool of the previous heading are company-wide.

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
  effect toward zero" (p. 9); it is part of an AI review and auto-approval route that
  the company introduced late in the window (see *Further results of the original*).
- Figure 11 (p. 15) labels review lead +23% and pickup +9%, where Table VI gives
  about 20% and 15% (derived). The paper does not explain this; it says that
  Figure 11 "visualizes the post-mandate column" of Table VI (Suppl. C-C, p. 15).
  By the code they are two computations (*The statistical code linked by the
  authors*).
- By developer (Table I): average review time +0.111\* with adoption, −0.029 after
  the mandate; average review comments +0.037 (p < 0.10) and +0.340\*\*\*. By the
  code, the comment outcome of Table I is not limited to human comments (the same
  section).

### Cycle time of the organisation (Suppl. C-D, p. 15; Figure 12)

The 90th-percentile cycle time of merged PRs peaked "near 66 hours" and receded in
early 2026. "However, the recovery comes from a change in which PRs go through
review." For PRs with substantive review it peaked near 114 hours and stays "around 73
hours in 2026, above its ∼63-hour pre-ramp level". Among merged PRs, substantive
review "drops from a pre-mandate peak of ∼48% to ∼21%" (Suppl. C-D). The company "kept pace by routing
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

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-01.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Reviews per reviewer, both kinds of review | Mean reviews per reviewer per month, read off. Silent approvals: January to April 2025 about 15.3, 14.3, 15.4, 16.0 (mean 15.3); April 2026 about 26 (March 27). Commented reviews: about 7.7, 9.2, 12.7, 14.0 (mean 10.9); April 2026 about 11.8. Sum of the two series (repository calculation, not printed): about 26 to about 38 (about 1.4 times). By the code the two kinds cover every review type and are averaged over the same accounts, so they can be added, unlike the medians of Figure 7. No test or interval. The March to April 2025 commented peak makes the ratio depend on the baseline (April 2025 sum about 30) | p. 14, Figure 9 |
| Reverts and merges | "the share of PRs that are reverts declined slightly company-wide (Figure 8)"; caption: "Merge and revert rates stayed stable as review was automated." Read off: revert rate about 3.2% on average in January to April 2025 and about 1.7% in April 2026; merge rate about 90% and about 85%. No test. | p. 9, text and Figure 8 (also p. 2: "Revert rates and post-merge fixes stayed flat") |
| Human-review coverage and slowest cycle times of merged pull requests | Among merged PRs, human-review coverage, read off: about 95% on average in January to April 2025 (97% in January), about 90% to 93% from May to December 2025, 76% in April 2026 (printed label). The 90th-percentile cycle time of all merged PRs, read off: about 38 hours on average in January to April 2025, about 66 at the peak in October and November 2025, about 41 in April 2026, so back near the baseline. | p. 15, Figure 12 |
| Active days, weekend days and hours of pull-request authors | Active weekend days per developer-month 0.29 to 0.59 (adoption +0.47\*\*\*, with month effects +0.27\*\*). Daily span 4.7 to 5.6 hours (+0.63\*\*\*, +0.34\*\*\*; "about 40 minutes"). PRs per active day 1.4 to 2.5 (+0.23\*\*\*, +0.08\*). The measures "overstate any change in hours". This is activity time, not checking time, and among PR authors. | p. 18 to 19, Suppl. E-C, Table XII |
| Output per developer by months since adoption, second estimator | Event study by the imputation estimator at months 1, 3, 6, 9: +0.13\*, +0.20\*\*, +0.15 (no mark), +0.19 (no mark), against +0.24\*\*\*, +0.28\*\*\*, +0.24\*, +0.34\*\* with month effects. "from six months after adoption on they are not significant"; "the effect in the months after adoption is thus between about 1.2x and 1.4x" | p. 16, Table VII and text |
| Number of developers using each tool | Developers using each tool per month, read off. Cursor: about 80 (February 2025), 99, 119, 142 (May), about 195 (January 2026), last point about 108 (February 2026). Claude Code: about 169 (July 2025) to about 439 (April 2026). "Other": near zero early 2025, about 110 at the end. Also: "In-house agents arrived near the end of our window" | p. 3, Figure 1 and §III-A |
| Size of changes, further rows of Table X | Share of PRs of 500 lines or more 0.10 to 0.14 (adoption +0.01, month effects -0.00, no marks). Commits per developer-month 79 to 150 (+0.32\*\*\*, +0.13 no mark). log(1+commits/PR) 1.40 to 1.40 (+0.00, +0.01) | p. 18, Table X |
| Pull requests per engineer, months without output included | Per engineer, zero-output months included, authored PRs rose 2.42x (merged 2.31x) | p. 17, Suppl. D-D |
| AI review and auto-approval late in the window | "late in the window the company began routing PRs through AI review and auto-approval, which reduced human-review latency for many PRs. This bypass biases the measured effect toward zero". Also: "a review process rebuilt around AI review bots and auto-approval"; "the fast bypassed lanes pull the aggregate down even as the queue stays slow"; Figure 12 caption: "PRs increasingly bypass human review". No number, test or comparison is given for the latency reduction. | p. 9, §IV-C b; p. 10, §V-A a; p. 15, Suppl. C-D and Figure 12 |
| Silent approvals by month | The text says silent approvals "stayed at ∼50%" and Suppl. C-B "roughly flat". The figure it cites does not show a flat series. Read off: 62%, 52%, 44%, 42% in January to April 2025 (mean about 50%), 54% in May, then 55% to 60% from June 2025 to March 2026, and 47% in April 2026 (printed). No test. | p. 14, Figure 10 |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 and TST-2 are labelled under the records of
2026-12-31, a session that had seen no label compared this brief with the original for
results that it did not record (rule *What a brief leaves out*,
`governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-01.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| The authors on the share of reverts | "revert shares are diluted as PR volume grows, and both proxies miss defects, incidents, and maintainability". They read the findings "as evidence against a sudden drop in quality after long-term AI adoption". (Row added after the labelling of TST-2.) | p. 9, section IV-C, last paragraph |
| How human-review coverage is counted in Table IV | By the code, the "Human Review Coverage" outcome of Table IV (-0.016 pooled, -0.002 post-mandate) counts any event that is not from a flagged account as human: `human = !is_automated` and `human_rev = any(human & identity != pr_author)`. Templated events are not excluded, although the paper marks an event as automated also when "its body matches a templated-tool pattern" (p. 4). | Code: R/data_layer.R section 2; R/03_rq3.R sections (1) and (4). Paper: p. 4, Table IV (p. 9) |
| Bug-fix and revert pull requests with calendar-month effects | Table XI, counts per developer by type, with calendar-month effects ("+Mo. FE"): bug fix +0.22\*\* (baseline model +0.48\*\*\*); revert +0.06, no mark (baseline model +0.23\*\*). So the rise in bug-fix PRs is detected under month effects and the rise in revert PRs is not. | Table XI, p. 18 |
| Fixes among AI-labelled pull requests | "Within author and month, AI-labeled PRs are 10 percentage points more likely to have a classifiable title (78% versus 63%)". "Among classifiable titles, however, AI-labeled PRs remain 8 percentage points more likely to be fixes post-mandate". For PRs without the label, the fix share is "15% in both the first half of 2024 and the first half of 2026". No test is printed. This is the share of pull requests that are fixes; the source does not say that they repair AI-written changes. | Suppl. E-B, p. 18 |
| The authors on rework and the longer times | "The delay does not appear to reflect rework or evasion: buggier PRs would go through more review rounds, and PRs merged with less scrutiny would draw less human review, yet review rounds are flat and AI-authored PRs are no less likely to receive a human review (Table IV)." | p. 9, section IV-C b |
| The authors on larger pull requests and the effect of adoption | "We interpret beta1 as the total effect of a developer's adoption, including the changes in that developer's work that follow from it, such as larger PRs that take longer to review (Table I)." | p. 5, section III-C |
| The authors on how stable the times are across models | Review lead and total cycle effects "are larger and more stable across model variants than the comment effect". The variants are not shown in v4. | p. 9, section IV-C b |
| What the code counts as an automated review | The paper calls the series "automated AI review" (about 19% to about 84%), and Figure 6 "AI review bots". By the published code the series is the share of PRs with any automated review or comment event: `is_auto = is_automated OR is_templated`, `share_auto = mean(has_auto)`, with no filter for AI reviewers. The paper's own list of bots in the review rows is "AI reviewers and deploy, coverage, and policy bots" (about 38% of review rows). The "82% of PRs received an automated review" figure also has no filter for AI reviewers, but counts events of automated accounts only, not templated ones (`auto_rev = any(!human)`, where `human = !is_automated`). By the code, neither number is therefore shown to be a share of pull requests with a review by AI. | Code: R/figure_data.R (rev_raw, pr_flags, monthly_metrics); R/03_rq3.R sections (1) and end. Paper: pp. 3, 5, 9; Figure 6, p. 8 |
| Which pull requests Figure 8 covers | The text says the revert share declined "company-wide (Figure 8)". By the code Figure 8 is drawn from the estimation-sample frame (`make_overview(fig_ov, ...)`, where `fig_ov` holds only PRs of authors with at least 3 active months), as Figures 6, 10 and 12 are. Footnote 5 also says that the "other overview figures" are computed on the estimation sample. | p. 9 text; footnote 5, p. 6; Figure 8, p. 9. Code: R/04_figures.R (make_overview); R/figure_data.R (fig_ov) |

## The statistical code linked by the authors

*Read on 2026-12-27 (#236, step 2). Everything in this section comes from the code
repository that v4 links, not from the PDF, unless a page of v4 is given. A locator
such as `R/figure_data.R:62-65` is a file and its lines at commit `eb565755`.
Nothing was run and the repository holds no data, so each statement says what the
published code does; none is a result.*

### What the code is, in the authors' words

- It lets readers "see exactly how every table, figure, and in-text number is
  computed" (`README.md:5`).
- "No data is included" (`README.md:11`). A generator of synthetic data is
  provided, and "The synthetic data exists only so the code can be run end to end"
  (`README.md:16`).
- Automated accounts and templated bot messages "are taken as given flags"
  (`README.md:29`): the columns `is_automated`, `is_templated` and `is_generated`
  of the input. "How automation is detected upstream is out of scope"
  (`R/data_layer.R:19`).
- "The paper reflects the actual research process; this code is a faithful but
  deliberately simplified rendering of the statistical analyses built on top of
  it." (`README.md:31-33`).

So the code can show how a number is computed from the input tables. It cannot
show any count, and it cannot show how the flags were made.

### The reviewer pool and the load ratio: two computations

v4 prints three numbers in §IV-C (p. 8): volume 3.1×, reviewer pool 1.5×, load
2.0×. The code computes each twice. The README's table of results maps the row
"Sec. IV-C review volume, reviewer pool, review shares, AI-PR size" to both
places (`README.md:82`), and `R/run_all.R:44` and `R/run_all.R:53` list the
paper label `sec:process` for the results of both.

| | First: the end of `R/figure_data.R` | Second: section (3) of `R/03_rq3.R` |
| --- | --- | --- |
| PRs counted | PRs not flagged automated, created from January 2024 to April 2026, by any author and in any state, by month of creation (`R/figure_data.R:27-32`, `R/figure_data.R:72`, `R/figure_data.R:103`) | The same PRs (`R/data_layer.R:72-73`, `R/03_rq3.R:39`) |
| Who is a reviewer in a month | An account, in the field `author`, with at least one review or comment event on one of the counted PRs created in that month. Events from accounts flagged automated, events flagged templated and events by the PR's own author do not count (`R/figure_data.R:35-49`, `R/figure_data.R:62-65`) | An account, in the field `identity`, not flagged automated, with at least one event dated in that month (`R/data_layer.R:76-77`, `R/03_rq3.R:40-41`). Events by the PR's own author and events flagged templated are not excluded, and the event need not be on a counted PR |
| Month of an event | The month in which its PR was created | The month of the event |
| Baseline and end | The mean of the four monthly values of January–April 2025, and April 2026 (`R/figure_data.R:175-178`) | The same months (`R/data_layer.R:31-32`, `R/03_rq3.R:43-46`) |
| Load ratio | PRs per reviewer in April 2026, over the baseline mean of PRs divided by the baseline mean of reviewers (`R/figure_data.R:184`) | PRs per reviewer in April 2026, over the mean of the four monthly values of PRs per reviewer (`R/03_rq3.R:42-46`) |
| Result names | `ov.volume_ratio`, `ov.reviewers_ratio`, `ov.load_ratio` (`R/figure_data.R:182-184`) | `rq3.volume_ratio`, `rq3.reviewers_ratio`, `rq3.load_ratio` (`R/03_rq3.R:49-50`) |

An event is one row of the review table, of one of six types: `comment`,
`review_thread`, `review:commented`, `review:changes_requested`,
`review:approved`, `review:dismissed` (`README.md:178`). The README describes
`identity` as the reviewer's account and `author` as the "reviewer account ID as
recorded on the event" (`README.md:176-177`). The code's own definition: "A human
review is a non-automated review by someone other than the PR author."
(`R/figure_data.R:14`).

### Which computation gives the printed numbers

- At the head of the repository no file says which of the two gives the numbers
  printed in §IV-C. The README's layout lists `R/03_rq3.R` as "RQ3: review shares,
  reviewer load, per-PR effects." and `R/figure_data.R` as the series behind the
  figures "and the in-text numbers read off them" (`README.md:109`,
  `README.md:112-113`). The last block of `R/figure_data.R` is headed as the
  in-text numbers read off the overview figures, with "baseline = mean of Jan-Apr
  2025, end = Apr 2026" (`R/figure_data.R:171-172`). Section (3) of `R/03_rq3.R`
  is headed "Per-reviewer load (descriptive): volume vs reviewer pool"
  (`R/03_rq3.R:38`). The section before it, on the review shares, says of itself
  "this all-PR version is a cross-check" (`R/03_rq3.R:27`); section (3) has no
  such note.
- The first commit (`a5f53539`, 23 October 2026) had a file
  `expected/paper_values.csv`, which that commit's README describes as "Every
  number the paper reports: value, tolerance implied by the paper's rounding,
  comparison, and LaTeX label." A script, `R/check_paper.R`, compared each
  computed value with it. The file gives 3.1 for `ov.volume_ratio`, 1.5 for
  `ov.reviewers_ratio` and 2.0 for `ov.load_ratio`, each with the paper label
  `sec:process`, under which it also lists the 89% and 68% of §IV-C. It has no
  row for the three `rq3.` names; the script lists names without a row as
  "Recorded but not compared (cross-checks)".
- Both files were removed in the second commit, 12 minutes later. Its message
  says: "A pass/fail check against the paper only helps someone holding the study
  data".
- So the only place that sets the printed 3.1×, 1.5× and 2.0× beside the names
  of one computation, the first, is a file that the authors removed, and that
  file is older than v2 of the paper (it gives 2.3 for the developers active
  throughout, as v3 does, where v4 prints 2.15). Its three values for the load
  are the ones v4 prints. The first computation is the same at the first commit
  and at the head, and §IV-C is the same in v3 and v4 (*Differences between v3
  and v4*); v1 and v2 were not opened.
- The file holds the paper's values, not the results of a run. Its row for 44.3
  PRs per developer has the name `ov.prs_per_author_end`, which the code records
  beside the three names of the first computation (`R/figure_data.R:180-184`),
  from the column that Figure 4 draws as its per-developer line
  (`R/04_figures.R:347-349`); read off the figure, that line ends at about 43.4
  (*Review timing, comments and three discrepancies*). So a name in the file is
  not proof of which computation gave a printed value.
- v4's own rule for automated review events (§III-B, p. 4; quoted under *Review
  load per reviewer*) marks as automated the events of flagged accounts and the
  events with a templated body. The first computation leaves out both kinds
  (`R/figure_data.R:40-41`, `R/figure_data.R:48`); the second leaves out only
  the first kind (`R/data_layer.R:77`). The code's flag for templated events is
  defined more widely than v4's words: it also covers events "flagged as a bot in
  the source export" (`README.md:181`). So v4's rule fits the first computation
  better, but v4 does not say that the reviewer pool was counted by that rule.
  The header of `R/figure_data.R` says that its series follow the
  "classifier choices of the original figure code", and that in the
  review-share and reviews-given series "a review event is automated if" its
  account is automated or the event itself is flagged (`R/figure_data.R:3-11`).
  It does not name the series of the reviewer pool.
- The value of the second computation is not given anywhere.

### Rules in the two periods

- In the first computation one function computes every month
  (`R/figure_data.R:62-65`, `R/figure_data.R:68-96`), and the baseline and the
  end value are read from its output (`R/figure_data.R:175-184`). In the code,
  April 2026 and the months of the baseline are counted by the same statements.
  The second computation also applies the same statements to every month
  (`R/03_rq3.R:39-46`).
- What those statements count depends on flags that the code takes as given:
  which PRs and review accounts are automated and, in the first computation,
  which events are templated (`README.md:168`, `README.md:180-181`). v4 says how
  automated accounts were flagged, from lexical and behavioural signals, and
  that the authors "adjudicate borderline cases manually (Suppl. B)" (§III-B,
  p. 4). For high-volume accounts that the name and email patterns miss,
  Supplement B gives the behavioural signals on the reviewer side, "a high
  fraction of templated event bodies, low body diversity, and many events with
  an empty body", and as an example of a borderline case "humans who invoke a
  review bot via a mention" (p. 14). v4 also says that an event is marked
  automated when "its body matches a templated-tool pattern" (p. 4), and does
  not print the patterns. It gives the size of the automated part: bots "account
  for about 38% of review rows" (§III-B, p. 3), and "review-bot comments account
  for about half of all comment events" (p. 4). The code cannot show whether the
  flags treat the two periods alike.
- In the first computation an event counts for the month in which its PR was
  created, whenever the event happened (`R/figure_data.R:45-49`); the second
  counts it in the month of the event (`R/03_rq3.R:40`). The window ends with
  "PRs created through Apr 2026 (drop partial May)" (`R/figure_data.R:20`;
  `R/theme.R:68` says the same). *Repository reading* (first computation): the
  data then reach into May 2026, and a PR created late in April 2026 had less
  time to collect review events before the data end than a PR of early 2025
  had. The code does not say when the data were taken, and the size of any
  difference is not known.

### Counts and units

- No number of reviewers is given for any month, in v4 or in the code. v4 prints
  the three ratios; the code repository has no data and no output files.
- For the numerator, Figure 4 has a right-hand axis, "total PRs / month". *Read
  off the figure:* about 6 thousand a month in January–April 2025 and about 19
  thousand in April 2026. Table V gives 196,212 non-bot PRs for the whole window.
- In both computations the PR units are every PR not flagged automated that was
  created in the month, in any repository and by any author. The reviewer units
  are, in the first, every account with a counted event on one of those PRs and,
  in the second, every account not flagged automated with any event dated in the
  month. Neither computation restricts the series to developers, reviewers or
  repositories present in both periods.
- v4 does give one figure for a fixed group, the 246 developers active in both
  periods (2.15×, p. 6; `R/01_rq1.R:27-35`). It is PRs authored per developer,
  not PRs per reviewer.

### Periods, baselines and measures reported

- **Plan.** No pre-registration, registered report or analysis plan is named in
  v4 or in the code repository. The v4 text was searched for "regist", "analysis
  plan", "protocol", "pre-specif" and "a priori"; the README and the three commit
  messages were read. The first commit of the repository is of 23 October 2026,
  after the end of the data window and after v1.
- **Periods.** v4 gives the load ratio for one pair of periods, April 2026 against
  January–April 2025. The code computes the monthly numbers of PRs and reviewers
  for every month from January 2024 to April 2026 (`R/figure_data.R:19-20`,
  `R/figure_data.R:68-96`) and records only the three ratios
  (`R/figure_data.R:182-184`). No figure plots the number of reviewers or the
  load, and the overview figures begin in January 2025 (`R/04_figures.R:216-217`).
- **Baselines.** No other baseline and no other end month is reported for the
  load: not the year 2024, and not the months just before the mandate.
- **Measures.** The second computation of the same ratio is in the code, and its
  value is not printed. Reviews per reviewer are reported separately (Figures 7
  and 9), from a third series: by `identity`, with one row for each reviewer and
  PR, in the month of that reviewer's first event on the PR, and with the median
  (Figure 7) or the mean (Figure 9) taken over the accounts that have at least
  one such row in the month (`R/figure_data.R:105-132`, `R/04_figures.R:448-449`,
  `R/04_figures.R:500-502`). The inset of Figure 7 is drawn from the same series,
  for the developers who adopted AI (*Review load per reviewer*; added 2026-12-28).

### The series behind Figure 2

- Figure 2 plots `ai_share` of the estimation-sample frame
  (`R/04_figures.R:236-239`, `R/04_figures.R:349`, `R/figure_data.R:102`), the
  monthly mean of a flag that is true when `ai_any_label` is true
  (`R/figure_data.R:32`, `R/figure_data.R:73`).
- The README defines `ai_any_label` as true if the PR carries any AI-attribution
  label, `created-by-ai` "or a tool-specific one", and says that it is "used only
  for the descriptive AI-share series" (`README.md:157`). Its list of definitions
  repeats that "the descriptive AI-share series uses the broader" flag
  (`README.md:218`).
- The models and Table V use the narrow label: a PR is AI-authored when its
  labels contain `created-by-ai` (`R/data_layer.R:62`), and the 30.2% of Table V
  is the mean of that over all PRs of the window not flagged automated
  (`R/data_layer.R:169`).
- In the first commit the series of Figure 2 used the `created-by-ai` label. The
  second commit changed it, saying that "the descriptive figures follow the
  original broader AI-label and bot rules (passed in as boolean flags)" (message
  of `315b8ff2`). The check file of the first commit listed 90, within 3, for the
  end of the series; it holds the paper's values, and nothing shows what the
  series with the narrow label gave on the firm's data.
- v4 does not mention a broader label. It calls PRs "with this label"
  AI-authored and cites Figure 2 for the label's rise (*Share of AI-labelled
  PRs*).
- *Repository reading.* By the README's definition, every PR with `created-by-ai`
  has the broader flag. If the figure in v4 was drawn as the published code draws
  it, the plotted share is an upper limit, month by month, on the
  `created-by-ai` share of the same PRs: near zero in early 2025 for both, and
  at most 91% in April 2026 for the narrow label. v4's text gives about 90% as
  the share with the label (§III-B, p. 3; §IV-C, p. 8), but by the published
  code that number is the broader series; no other value of the narrow share at
  the end of the window is given.

### Frames of the other series

- **Review coverage** (any human, automated, substantive, silent): the PRs of
  the estimation sample (`R/figure_data.R:102`, `R/figure_data.R:176`,
  `R/figure_data.R:185-188`).
- **Volume and reviewer pool:** company-wide (`R/figure_data.R:103`,
  `R/figure_data.R:176`, `R/figure_data.R:182-184`). In Figure 4 the
  per-developer line is from the estimation sample and "the gray volume from the
  full company-wide n_prs" (`R/04_figures.R:213`; also `R/04_figures.R:345-348`).
- **Median PR size, 35 to 61 lines:** the PRs of estimation-sample developers,
  pooled over the four baseline months and over April 2026
  (`R/05_supplement.R:86-95`).
- **90th-percentile cycle time (Figure 12):** the merged PRs of the estimation
  sample (`R/figure_data.R:82-89`, `R/figure_data.R:102`,
  `R/figure_data.R:189-194`). The caption says so: "Monthly, on the estimation
  sample, excluding bot-authored PRs" (p. 15). v4 heads the passage
  "Organization-Level Latency" (Suppl. C-D, p. 15).
- **Token spend per PR author (Figure 13, p. 16):** every developer with a PR in
  the month, in or out of the estimation sample (`R/04_figures.R:351-356`; the
  values in the text of §IV-A, `R/01_rq1.R:37-44`).
- A comment in `R/03_rq3.R:26-27` says that the overview figures and their
  in-text numbers are computed on the estimation sample. For the volume, the pool
  and the load, `R/figure_data.R:182-184` uses the company-wide frame.

### Review timing, comments and three discrepancies

- **Figure 11 against Table VI.** They are two computations. Tables IV and VI
  come from section (4) of `R/03_rq3.R` (`README.md:68`, `README.md:70`): all
  merged PRs, the timing columns of the PR table, missing values set to zero
  (`R/03_rq3.R:59-64`, `R/03_rq3.R:82-88`). Figure 11 comes from regressions of
  its own (`R/04_figures.R:514-544`), on merged post-mandate PRs that have a
  human review (`R/04_figures.R:520-521`), with pickup and review lead recomputed
  from the first event that is not flagged templated and is not by the PR's
  author (`R/figure_data.R:146-168`). v4 says that Figure 11 "visualizes the
  post-mandate column" of Table VI (Suppl. C-C, p. 15); by the code it has another
  sample and another timing variable. That is where +23% and +9% in the figure
  against about 20% and 15% from the table can come from.
- **Where review timing starts in Tables IV and VI.** v4: "we take the first
  review to be the first nonauthor human review or PR-thread comment" (§III-B,
  p. 3). The code's comments do not agree about the PR-table columns that these
  tables use. One says that the split between pickup and review lead in those
  columns is "set by the first review of ANY kind" (`R/figure_data.R:136`).
  Another speaks of "the human-bounded review-timing and coverage measures"
  (`R/data_layer.R:82`). The README calls the columns "DORA-style cycle-time
  phases (hours)" (`README.md:167`) and does not say where they start. Whether
  the review lead (+0.181) and pickup (+0.139) of Tables IV and VI start at the
  first human review is therefore not settled by the code. Total cycle time
  (+0.202) does not depend on that boundary. The same holds for average review
  time in Table I (`R/data_layer.R:129`, `R/01_rq1.R:65`).
- **Comments.** v4: "per-PR comment counts include only human comments" (§III-B,
  p. 4). In Table IV the outcome is the number of comment events on the PR from
  accounts not flagged automated (`R/data_layer.R:83-86`, `R/03_rq3.R:60`); the
  PR author's own comments are counted, and so are events flagged templated. In
  Table I the outcome is the mean of the PR table's `comment_count`
  (`R/data_layer.R:128`, `R/01_rq1.R:66`), which by the code's own comment "folds
  in automated comments" (`R/data_layer.R:80`). So, by the code, the +0.340 after
  the mandate in Table I is not a count of human comments only. Figure 11 uses the
  same column (`R/04_figures.R:517`).
- **0.3 points against 5.3 − 4.8.** The 5.3 and the 4.8 are coefficients of two
  models estimated separately (`R/05_supplement.R:297-298`). The printed
  difference is the interaction coefficient of a third, stacked model
  (`R/05_supplement.R:300-302`, `R/05_supplement.R:306`), in which the three
  control terms have one coefficient each for both outcomes. It need not equal
  the difference between the two.
- **44.3 against 43.4 PRs per developer.** The mean per developer has three
  computations on the estimation sample: (a) on the frame of the figures, as PRs
  over distinct authors (`R/figure_data.R:94`, `R/figure_data.R:180`); (b) on
  the developer-month panel, as a mean over its rows (`R/01_rq1.R:14`,
  `R/01_rq1.R:17-25`); and (c) on that panel with repeated developer-months
  removed, for Tables X and XII
  (`R/05_supplement.R:20-26`, `R/05_supplement.R:73`, `R/05_supplement.R:152`).
  The panel is joined to the tool logs (`R/data_layer.R:137-138`), and "A few
  developer-months can carry two tool-seat rows" (`R/05_supplement.R:20`). The
  removed check file gave 44.3 for (a) and 43.4 for (c), and had no row for (b).
  By the code, at the first commit as at the head, (a) and (c) hold the same
  developer-months for April 2026, apart from two edge cases: the inclusion
  rule counts panel rows for the panel (`R/data_layer.R:150-151`) and distinct
  months for the figures (`R/figure_data.R:99-100`), and Table XII keeps the
  developer-months that also have an activity event in that month as dated in
  the organization's home time zone (`R/05_supplement.R:111`,
  `R/05_supplement.R:132-133`, `R/05_supplement.R:150`). So (a) and (c) should
  give nearly the same value, and the difference that the code does show is
  between the panel with and without repeated developer-months. The README maps
  the in-text numbers of §IV-A to both `R/01_rq1.R` and the end of
  `R/figure_data.R` (`README.md:78`). The file therefore does not show which
  computation gave 44.3. *Read off Figure 4 (p. 6), enlarged:* the last point of
  the per-developer line, which the code draws from (a)
  (`R/04_figures.R:347-349`), stands at about 43.4, not at 44.3.
- **`is_generated`.** The README says that PRs flagged as machine-generated from
  human accounts are "excluded from the PR-type analysis only" (`README.md:169`).
  The code excludes them from more. The frame without them
  (`R/05_supplement.R:210-211`) is also the frame of the check on title style
  (`R/05_supplement.R:250`) and of the follow-up fixes with their feature placebo,
  both for the merged PRs and for the later ones (`R/05_supplement.R:281`,
  `R/05_supplement.R:284`). No other statistic reads the flag, so these PRs stay
  in the volume, in the other sections of that script and in the series of the
  other scripts. v4 does not mention the exclusion; it names "generated-file PRs"
  only as a reason to cap sizes (Suppl. E, introduction, p. 18).

  *Corrected 2026-12-28 (#236, step 4, after a review comment on PR #244).* From
  2026-12-27 this bullet gave the README's statement as what the code does and
  ended: *They stay in the volume and in every other series.*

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
  difference. The printed value is reported. By the code the 0.3 is not this
  subtraction but a coefficient of a third model (*The statistical code linked by
  the authors*); nothing was run, so the value itself was not reproduced.
- *Illustration, not a finding.* If the coverage shares apply to the same PRs and
  months as the volume series, PRs with any human review per reviewer rose about
  3.1 × (0.68 / 0.89) / 1.5 = 1.6 times, and PRs with substantive review per
  reviewer about 3.1 × (0.21 / 0.39) / 1.5 = 1.1 times. The second fits the flat
  median of commented reviews. *Note, 2026-12-27.* By the code the condition does
  not hold as stated: the coverage shares are computed on the estimation sample,
  and the volume and the pool company-wide, for the same months. The illustration
  joins the two frames and stays an illustration.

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

*Note, 2026-12-27.* The authors' code was read (*The statistical code linked by
the authors*). Two statements below are affected and are kept as written. "the
pool rule is not stated" holds for v4, which says only which review events it
treats as automated (p. 4); the code holds two computations of the pool.
"about 90% of PRs were AI-labelled at the end (Figure 2; p. 8)": by the code
the series in Figure 2 counts any AI-attribution label, on the estimation sample,
not the `created-by-ai` label alone. No judgment in this section was changed.

*Note, 2026-12-28.* The note of 2026-12-26 above gives the labels of that day. Every
HUM-3 row was labelled again on 2026-12-28 (#236, step 4): the mechanism row and the row
on AI tools for the receiving role no longer read `Not informative`. The labels are in
*Repository locations using the source*; the matrices hold the current ones.

*Note, 2026-12-30.* The mechanism row reads `Not informative` (`no-exposure`) again,
under the rules on the exposure that the maintainer approved on 2026-12-29 (#236); see
*Repository locations using the source*.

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

### HUM-3, occurrence part: where this brief records what rule 5 names (2026-12-27)

No label, reason or strength is set here; the row was labelled again on 2026-12-28 in
step 4 of #236. Rule 5 of
[*Occurrence parts*](../../governance/hypothesis-evaluation.md#occurrence-parts)
names, for each measurement rival, the evidence that removes it, and says that
it is "in the registered source or its published supplement or code". The table
says where this brief records what was found on each, from v4 and from the code.

| Rival | Rule 5: removed by | Recorded under *The statistical code linked by the authors* |
| --- | --- | --- |
| `denominator-undefined` | "the source's rule for counting the denominator" | *The reviewer pool and the load ratio: two computations*; *Which computation gives the printed numbers* |
| `definition-change` | "the source's rules for numerator and denominator with evidence that the same rules were applied in both periods" | The same two headings, and *Rules in the two periods* |
| `sample-change` | "the counts in both periods with evidence that every unit of the setting was counted, or by the same measure for the units of the setting present in both periods" | *Counts and units* |
| `selective-reporting` | A record "that the original was checked for it" and either "a dated public plan" or the measure "for every period its data cover", from "every baseline that series allows", with "no measure of the symptom that the source says it has" left out | *Periods, baselines and measures reported* |

The indicator of AI use that the pre-registration record names is the share of
PRs with the `created-by-ai` label; what v4 and the code give on it is under
*Share of AI-labelled PRs* and *The series behind Figure 2*. *Added 2026-12-28:* what
v4 reports on reviews per developer, reviews of every kind included, is under
*Review load per reviewer*.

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
  - the results of the within-developer models: throughput, also of merged PRs, by
    group and by form of the use term (Tables I, II, III, VII, VIII and IX; footnote 6;
    main estimate), PR size, lines and files (Tables I and X), average review time and
    comments, merge and revert rates (Table I), PR types (Table XI), the working-time
    measures (Table XII) and the model releases (Table XIII): quasi-experimental,
    staggered difference-in-differences (§III-C, p. 4–6). Not the two throughput
    results on adopters only (below);
  - the terms of Table I, and the residual mandate term of Table II, for the months after
    the mandate: observational with controls. The same models give one shift of all
    developers after June 2025;
  - throughput by usage tier (Figure 5): descriptive, as the authors treat it, because
    the tiers "are defined by actual usage after adoption" (§IV-A, p. 7);
  - AI-labelled PRs under review (Tables IV and VI), their size (§IV-C, p. 9) and the
    follow-up fixes after them: observational with controls (Eq. 4, p. 6; for the size,
    within author and month by the code, `R/03_rq3.R:93`; for the fixes, within author
    and month with size controlled, Suppl. E-D, p. 19);
  - review load, review coverage, reviews per reviewer, median PR size,
    organisation cycle time, the share of AI-labelled PRs, the raw growth in PRs per
    developer and per engineer, the merge rate over time (footnote 6), the baseline and
    April 2026 means of Tables X to XII, and tool spend: descriptive time series (for
    review, §III-C, p. 6);
  - reviews around a developer's own adoption (Figure 7, inset) and the two throughput
    results on adopters only, the event study (p. 16) and the estimate without
    never-adopters (+0.369, Table IX): observational with controls. They compare a
    developer before and after adoption, among adopters only and without month effects
    (for the inset, by the code).
- Selection: Minor concern (one mark for the source). Adoption was not randomised,
  and early adopters had much higher throughput before adopting, "nearly two standard
  deviations above other developers" (§III-C, p. 4); each developer is compared with
  their own earlier months. The estimation sample is 564 of 802 developers, by a
  stated rule (p. 4). One AI-forward firm. The label "may select toward safer
  changes" (p. 9).
- Confounding, a mark per named result:
  - developer-level throughput with month effects, or compared only with developers who
    had not adopted yet (main estimate; Tables VII and VIII; the second, fourth and fifth
    estimates of Table IX; the Poisson model, p. 17): Minor concern. Month effects absorb
    the mandate and every other shared change, and no pre-adoption coefficient of the
    throughput event study is significant (joint p = 0.28; p. 16); two estimators shrink
    the estimate, one to no difference detected (Table IX). A change of behaviour that
    starts at adoption is not excluded (p. 10). The slope for accumulated use, which is
    part of the main estimate, "is an association" (§V-C, p. 10);
  - the other results with month effects (the "+Mo. FE" column of Tables X to XII; the
    model releases, Table XIII): Minor concern. For size, lines, PR types and working
    time no pre-adoption test is printed. After each release few developers were left
    without AI (36 after Opus 4.6; p. 8), and an effect that reached every developer in
    a month is not seen;
  - developer-level results from the baseline model (Table I: monthly PRs, average PR
    size, average review time and comments, revert and merge rates; merged PRs, footnote
    6; Tables II and III, the residual mandate term of Table II apart (next bullet); the
    wider count of AI use, +0.410, Suppl. D-B; Tables X to XII, adoption column and values
    at April 2026 usage): Minor concern. Shared change is handled only by one post-mandate
    term, not by month effects; no pre-adoption test is printed for size, review time,
    comments, merge, revert, PR types or working time; and
    with month effects no difference is detected at 5% in lines per PR (+0.11, p < 0.10;
    Table X). For newer against older repositories "we cannot fully separate code age from
    technology" (p. 8);
  - the terms of Table I, and the residual mandate term of Table II, for the months after
    the mandate: Major concern. Such a term "captures any organization-wide shift after
    the mandate" (§III-C, p. 5), whatever its cause;
  - throughput by usage tier (Figure 5): Major concern. "heavy use may result from high
    productivity as much as cause it" (§IV-A, p. 7), and the coefficients of heavy users
    before adoption are not flat (joint p < 0.001);
  - reviews around a developer's own adoption (Figure 7, inset) and the two throughput
    results on adopters only: Major concern. They have no month effects and no
    never-adopters (for the inset, by the code), so a rise that all developers shared,
    beyond one step at the mandate, stays in them. For throughput the event study of this
    kind gives 1.99× at nine months (p. 16), against 1.41× with month effects and
    never-adopters (p. 7);
  - AI-labelled PRs, their size and the follow-up fixes included: Minor concern. Author,
    month and size are controlled (for the size itself, author and month);
    "unmeasured complexity" is not (p. 9);
  - the descriptive series named under *Design*: Major concern. Mandate, tools, review
    bots and calendar trend move together and nothing separates them.
- Measurement validity, a mark per named result. AI use comes from tool logs
  (§III-C, p. 4), and the outcomes are counts, sizes, elapsed times, timestamps and
  spend:
  - PRs authored and merged (raw, in the models, by group, by usage tier and around the
    model releases), PR size, lines and files changed, and the company's PR
    volume (3.1×): Minor concern. The paper says what is counted (§III-B, p. 3–4;
    footnotes 3 and 6), and that "we cannot measure how much useful work the added
    lines actually accomplish" (Suppl. E-A, p. 18). Which model a developer used is
    not observed (§IV-B, p. 8);
  - PR types (Table XI): Minor concern. The type is read from title, commit prefix and
    branch name; "33% of PRs do not match any of the patterns", AI tools "write more
    regular titles than developers do", and there is "no ground truth for what a PR
    accomplished" (Suppl. E-B, p. 18);
  - the working-time measures (Table XII): Minor concern. They are read from the
    timestamps of PRs, commits and reviews and "overstate any change in hours, because
    every additional PR, commit, or review leaves a timestamp" (Suppl. E-C, p. 18);
  - tool spend: Minor concern. Claude Code telemetry, which starts in July 2025; spend on
    Cursor is not in it (§IV-A, p. 6–7);
  - total cycle time (Tables IV and VI), coding lead (Table VI) and the 90th-percentile
    cycle time (Figure 12): Minor concern. Elapsed time, not working time. Total cycle
    time by the code, and coding lead by its definition ("first commit to PR opened",
    Suppl. C-C, p. 14), do not depend on where review timing starts;
  - human comments, review rounds, human review coverage and size of AI-labelled PRs
    (Table IV; §IV-C, p. 9): Minor concern. The authors "do not observe or control how
    the label is attached" (§III-B, p. 3), and it "may miss or misattribute AI
    assistance" (footnote 4, p. 4); by the code the comment count includes comments by
    the PR's own author and events flagged templated;
  - review lead and pickup (Tables IV and VI; Figure 11) and average review time
    (Table I), each taken alone: Major concern. The paper starts the timing at the first
    human review (§III-B, p. 3–4); the code's comments do not agree about the columns
    that these tables use, and Figure 11 has another sample and another start than
    Table VI, so what the two phases measure is not settled;
  - average review comments per developer (Table I): Major concern. By the code the
    count includes automated comments, where the paper says that only human
    comments are counted (p. 4);
  - review coverage, that is, the shares of PRs with any human, automated,
    substantive or silent review (Figures 6 and 10; among merged PRs, Suppl. C-D,
    p. 15): Minor concern. The paper says which review events it treats as automated
    (p. 4) and does not print the patterns; nothing shows that the flags treat the early
    and the late months alike;
  - reviews per reviewer (Figures 7 and 9, with the inset of Figure 7): Minor
    concern. The paper does not say which accounts enter the median, the mean or the
    inset; the code does (*Periods, baselines and measures reported*; *Review load
    per reviewer*);
  - the growth of the reviewer pool (1.5×) and the load per reviewer (2.0×): Major
    concern. The paper gives no rule for who counts as a reviewer in a month and no
    number of reviewers (§IV-C, p. 8). The code holds two computations of the pool,
    which differ in the account field that is counted, in the events left out and
    in the month an event belongs to; which one gave the printed numbers is not
    shown for certain, and the value of the second is printed nowhere;
  - the share of AI-labelled PRs at the end of the window (Figure 2), read as the
    share with the `created-by-ai` label: Major concern. By the code the series
    counts any AI-attribution label. Read as the share with any such label, and for
    the 30.2% of the whole window (Table V): Minor concern;
  - merge rate, revert rate and follow-up fixes, read as measures of quality: Major
    concern. They are short-term, "miss defects, incidents, and maintainability"
    (p. 9), and "The merge rate says little about quality" (p. 9). Read as counts of
    merges, of PRs that are reverts and of later PRs: Minor concern.

  *Marks by result since 2026-12-28 (#236, step 4). Until then the item had one
  mark for the source, Minor concern. It said that a row would need a stricter mark
  if it relied on the quality proxies for quality, on the number of reviewers in a
  month, on the comment outcome of Table I, on review lead or pickup taken alone,
  or on Figure 2 as the share of the `created-by-ai` label, and it left the mark for
  the load ratio open. Those are the results with Major concern above. Average
  review time of Table I is added to them, because it rests on the same column as
  review lead. By its README the code is a simplified rendering, so what it does is
  not proof of what was run for the paper.*
- Precision and reported uncertainty, a mark per named result:
  - developer-level results, throughput by usage tier included, and AI-labelled PRs,
    but for the values in the next bullet: Minor concern. Significance marks or
    p-values only in the tables; the event-study figures show 95% bands (Figure 5 for
    the tiers). No interval is given for 1.46×; its two terms each have p < 0.05, so it
    keeps this mark, as do totals built from tested terms, marked or not (+0.59, +0.54).
    A coefficient left unmarked in a table that marks significance is a tested result and
    keeps it too;
  - values of these models that the paper prints without a significance mark, a p-value,
    an interval or a band: Major concern. They are the values at April 2026 usage in
    Tables X to XII (for example +0.81 for lines per developer-month, 2.1× for feature
    PRs), the coefficient on merged PRs (+0.347, footnote 6), the event study on adopters
    only (1.99× at nine months, p. 16), the size of AI-labelled PRs (+0.45; medians 66 and
    41; p. 9), and the follow-up fixes and follow-up feature PRs, each taken alone (5.3 and
    4.8 points, p. 19; their difference has a p-value);
  - reviews around a developer's own adoption (Figure 7, inset): Minor concern. Bands
    are drawn, 95% by the code; no value is printed;
  - the descriptive series named under *Design*: Major concern. No uncertainty.
- Conflict of interest: Minor concern. Funding and conflicts are not stated in the PDF
  text. The firm's role "was limited to data sharing" and no employee is an author
  (footnote 1, p. 3). The firm is described as using AI coding tools and as having AI
  features in its product; the paper does not say that it sells coding tools.
  Hao He's post at Microsoft came after the work (p. 1), so it is not counted.
- Transparency of data, method or code: Minor concern. Models and rules are described
  and the statistical code is public (read 2026-12-27); by its README it is a
  simplified rendering that takes the automation flags as given, and it comes with
  no data and no output; the data cannot be shared (p. 11). *Reworded on 2026-12-27;
  the mark was not changed.*
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself is
  derived per hypothesis, with fit, beside each matrix row):
  - the results of the within-developer models, but for the next two bullets and the two
    throughput results on adopters only: quasi-experimental; none; one (measurement) where
    merge and revert rates are read as measures of quality; and one (precision) for the
    values without a measure of uncertainty that the precision item lists;
  - average review time and average review comments (Table I): quasi-experimental;
    one (measurement);
  - the terms of Table I, and the residual mandate term of Table II, for the months after
    the mandate: observational with controls; one (confounding), and two (measurement as
    well) for average review time and comments, and for merge and revert rates read as
    measures of quality;
  - throughput by usage tier (Figure 5): descriptive; one (confounding);
  - AI-labelled PRs under review and follow-up fixes: observational with controls;
    none, and one (measurement) for review lead or pickup taken alone and where
    merges, reverts and follow-up fixes are read as measures of quality; one (precision)
    for the values without a measure of uncertainty that the precision item lists;
  - load per reviewer (2.0×) and growth of the reviewer pool (1.5×): descriptive;
    three (confounding, measurement, precision);
  - the company's PR volume, review coverage, reviews per reviewer by month, median
    PR size, organisation cycle time, the raw growth in PRs per developer and per
    engineer, the merge rate over time, the means of Tables X to XII and tool spend:
    descriptive; two (confounding, precision);
  - share of AI-labelled PRs (Figure 2): descriptive; two (confounding, precision),
    and three where it is read as the share with the `created-by-ai` label
    (measurement);
  - reviews around a developer's own adoption (Figure 7, inset): observational with
    controls; one (confounding);
  - the two throughput results on adopters only: observational with controls; one
    (confounding) for the estimate without never-adopters, and two (precision as well)
    for the event study.

**Facts for the E3 cap.** The cap concerns a study that a vendor runs on its own
customers' or users' data (`governance/hypothesis-evaluation.md`, *Caps (#181,
E3)*). Here university authors and one independent researcher analyse data that one
anonymous firm shared about its own staff. The firm is a user of AI coding tools and
took no part in the analysis, as printed. On these facts the cap does not appear to
apply; the decision is not this brief's.

## What the source does not establish

- That AI use caused the 2.0× load per reviewer, or how much of the 2.09×.
- How much new content each reviewer took in, how many reviewers there were in any
  month, or how much time they spent checking. The rule by which the pool was
  counted is not in v4, which says only which review events it treats as
  automated (p. 4); the code has two rules, and only a file that the authors
  removed sets the printed numbers beside one of them.
- What share of PRs carried the `created-by-ai` label at the end of the window: by
  the published code, the about 90% of Figure 2, which v4's text gives as the
  share of PRs with that label, counts any AI-attribution label.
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
  The code shows where the third and the fifth can come from; for the first it
  holds three computations on the estimation sample and does not show which
  gave 44.3 (*The statistical code linked by the authors*). The other two stand.
- Between the paper and its code (read 2026-12-27): the series of Figure 2 uses a
  broader label than the one the paper names; the comment outcome of Table I
  includes automated comments, where the paper says that per-PR comment counts
  include only human comments; v4 marks a review event as automated when its
  account is a flagged bot or its body is templated (p. 4), and the comment
  counts of Table IV apply only the first test, so they include events flagged
  templated; Figure 11 is not a picture of the post-mandate column of Table VI,
  and its timing leaves out events by the PR's author and events flagged
  templated, but not events of accounts flagged automated, so one of those can
  start it (`R/figure_data.R:151`); PRs flagged machine-generated are left out of
  the PR-type, title-style and follow-up analyses, which the paper does not say;
  and the reviewer pool has two computations, neither of which the paper describes.
- Copy limits: v1 and v2 were not opened. The code was read, not run. It comes
  without data, and by its README it is a simplified rendering of the analysis, so
  a statement about it here says what the published code does, not what was run on
  the firm's data. Figure readings are approximate and marked.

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

**State of the HUM-3 rows on 2026-12-28,** after every row was labelled again and the
remedy part was divided (#236, step 4; [labelling record](../../governance/reviews/issue-236-2026-12-28-hum3-labelling.md)):
premise `Consistent` (`neighbour, ALT-3, ALT-5`) / `Weak`; mechanism `Consistent`
(`ALT-1, ALT-5, REV-1`) / `Weak`, on the coverage shares of §IV-C (p. 9); remedy, AI
tools for the receiving role, `Weakens` / `Weak`, on the 90th-percentile cycle time of
pull requests with substantive review (Suppl. C-D, p. 15); occurrence part, unchanged,
`Consistent` (`definition-change, sample-change, denominator-undefined,
selective-reporting`) / `Weak`. Both labellers gave each of these labels. No new reading
of the source was made. The paragraph above is history for the mechanism and the remedy.

**State of the HUM-3 rows on 2026-12-30,** after the premise, the mechanism and the
remedy matrices were labelled again under the rules on the exposure (#236;
[labelling record](../../governance/reviews/issue-236-2026-12-30-hum3-exposure-labelling.md)):
the mechanism row is `Not informative` (`no-exposure`) / `Weak`. The registered exposure
needs the volume per receiver and the checking time available to that receiver; this
brief has the first as a count of pull requests per reviewer and does not have the
second. The premise row and the row on AI tools for the receiving role keep the labels
of 2026-12-28, and the occurrence row was not labelled again. Both labellers gave each
of these labels. No new reading of the source was made.

**Change of 2026-12-27 (#236, step 2).** Every use was read again against v4 and,
where it depends on how a number was computed, against the code. No matrix row,
direction, reason, strength or verdict was changed.

| Use | What the code reading bears on | Changed on 2026-12-27 |
| --- | --- | --- |
| HUM-3 occurrence part, `Consistent` (`definition-change, sample-change, denominator-undefined, selective-reporting`) / `Weak` | The row rests on the load ratio. The brief now records v4's rule for automated review events, two computations of the reviewer pool, the company-wide numerator, the absence of counts, and what is reported for other periods and measures | The row is not changed; it is labelled again in step 4 of #236. Card prose: a dated paragraph on the code, a dated sentence in each of three bullets (the row with the measure; other measures in the same firm; what would change it), a dated parenthesis in the bullet on strength, and *Next* |
| HUM-3 occurrence part, the indicator of AI use | By the code the series of Figure 2 counts any AI-attribution label, on the estimation sample | Card prose: one dated sentence where the part is introduced |
| HUM-3 premise, `Consistent` (`neighbour, ALT-3, ALT-5`) / `Weak` | The same ratio, and median PR size 35 to 61 (its frame is now recorded) | Card prose: one parenthesis on the reviewer pool |
| HUM-3 mechanism and remedy, `Not informative` (`no-exposure`) / `Weak` | Coverage shares (estimation sample); review lead of Table IV; automated review | None |
| COD-1 (two rows), COD-2 | Merged PRs and merge rate; median PR size | None |
| REV-1 review-process component, `Supports` / `Moderate` | Table IV: total cycle time (+0.202) does not depend on where review timing starts; for review lead (+0.181) the code does not settle it | None. For the owner of REV-1 when its matrices are labelled again |
| REV-1 demand/capacity mechanism and REV-2 (two rows), `Cannot distinguish` / `Weak` | Load and coverage series; automated review | None |
| REV card, the sentences on per-reviewer load | "organization-wide PR volume 3.1×" agrees with the corrected numerator. The next sentence called the load and coverage figures "organization-level series"; the coverage shares are on the estimation sample | That sentence now names the two frames: the load on the company's pull requests, coverage on the estimation sample |
| REV card (three places) and system model (one), the "organisation-level" cycle time | The words follow v4's heading for the series, "Organization-Level Latency"; by its caption and by the code the series is on the estimation sample (*Frames of the other series*) | None |
| REV card, the account of the strength rating of 2026-12-20 | It names the result as the rating record does, "the organisation-level review-load and review-share series" | None: a dated account in the words of a merged record |
| COD and REV cards, other prose; system model | Nothing was found that rests on the corrected sentence, on the label behind Figure 2 or on the comment counts of this source | None |
| Gap map, paragraph on the HUM-3 occurrence part | Said that the code "has not been opened" | Reworded |
| Registry row | Its summary gave the 3.1× and the coverage shares without their frames | The summary now says that the pull requests are the company's and that the coverage shares are those of the estimation sample; `Last verified` 2026-12-27 |
| `REFERENCES.md`, the primary index line, the P-2026-20 brief | Nothing | None |

The pre-registration record of the occurrence part repeats both sentences corrected
in this change (the numerator of the load ratio; how reviewers were counted) and says
that the code was not opened. The labelling and strength-rating
records of 2026-12-26 took the numerator's frame from the first of these: one
labeller gave it among the grounds for `sample-change` and in a note, and both
raters, for that reason, did not take the series as a complete count of the firm.
Neither the reasons nor the strength of the row rest on it. Independent review 1
resolved the four reasons on the ground that the brief recorded no evidence that
removes any of them, and both raters gave `Weak` because the source does not
define the denominator. All three are merged records and are not changed here.
The pre-registration record is corrected by a dated entry in step 4 of #236,
where the row is labelled and rated again. The second sentence, as it read before
this change, is the ground that both labellers gave for `denominator-undefined` and
both raters for `Weak`; what v4's rule on automated review events means for that
reason and for the strength is not judged here. *Completed on 2026-12-28 (point N1 of
review 3 of this change): until then the paragraph named only the first sentence.*

**Change of 2026-12-28 (#236, step 4).** Every use above was compared with what
changed in this brief. No matrix row, direction, reason, strength or verdict was
changed.

- *The marks.* A stricter mark can only lower a strength, and every row of this
  source is `Weak` except one, the REV-1 review-process component (`Moderate`). That
  row rests on review lead (+0.181) and total cycle time (+0.202) of Table IV. Total
  cycle time keeps its mark. On review lead taken alone the result would have one
  major concern, with which the rubric's rule for `Moderate` still allows it. The
  owner of REV-1 names the result of the row when its matrices are labelled again.
- *The HUM-3 occurrence part.* The card said that this brief records no figure for
  reviews of every kind taken together. It records one now (*Reviews of every kind,
  around a developer's own adoption*), and the card says so in a dated sentence. The
  pre-registration record lists it, in a dated entry, among the measures of the same
  symptom in the same firm, and corrects its three statements.
- *The bullet on `is_generated`.* The repository repeats the README's statement
  nowhere else; no use rests on it.
- *The registry row.* Its summary stays as it is; `Last verified` 2026-12-28.
- *Nothing else* was found that rests on what changed.

No use was found that rests on a finding v4 dropped (the 2× at nine months, the v3
release analysis, or a near-doubling as attainable). No README, protocol or report
chapter names the source. Records under `governance/` and `CHANGELOG.md` mention it;
they are records, not uses.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Weakens` / `Weak`; activity versus delivery output,
`Not informative` (`no-measure`) / `Weak`. The matrices hold the current labels, and
what this brief says elsewhere of its COD-1 rows is history. The register is a
non-resetting `Current use` path.

**TST-2 on 2026-12-31,** after every row of its matrix was labelled again (#236, step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-tst2-labelling.md)):
`Not informative` (`null-imprecise`) / `Weak`. The row is new. The matrix holds the
current label, and what this brief says elsewhere of TST-2 is history. The register is a
non-resetting `Current use` path.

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
- Integration status on 2026-12-25: proposed **Verified**, `Last verified`
  2026-12-25, in the final verification PR (#234; see *Earlier state — 2026-12-25*).
  Until then it was **Needs re-verification**, `Last verified` —, from the reset of
  2026-12-25.
- **Change of 2026-12-27 (#236, step 2), Flow D.** Source ID and version
  unchanged: P-2026-12, arXiv v4, listing read again 2026-12-27. Read in addition:
  the authors' code at commit `eb565755e3c3d950639912aa19573035c0b13168`, in full,
  nothing run. Search on 2026-12-27 (read-only) for "P-2026-12", "He et al.",
  "2607.01904" and "2x-mandate" across the working tree: the locations above. One
  sentence of this brief was corrected, and after review 2 a second (*How
  reviewers were counted*); the HUM-3 card, the gap map, the `next_action` of
  HUM-3, one sentence of the REV card and the registry row (one sentence of its
  summary and the state cells) were changed in the same change.
  No matrix row, direction, reason, strength or verdict was changed.
  Protocol outcome: **No protocol change**. Integration status: proposed
  **Verified**, `Last verified` 2026-12-27, in the same pull request (#244; see
  *Earlier state — 2026-12-27*).
- **Change of 2026-12-28 (#236, step 4), Flow D.** Source ID and version
  unchanged: P-2026-12, arXiv v4, listing read again 2026-12-28 (four versions, as
  above). The whole text of v4 was read again (PDF SHA-256 as above), page 8 also as
  an image and the inset of Figure 7 enlarged (rendered at 1200 dpi) to read values
  off it; the code passages cited were read at commit `eb565755`, nothing run.
  Search on 2026-12-28 (read-only) for "P-2026-12", "He et al.", "2607.01904" and
  "2x-mandate" across the working tree: the locations above. Changed in the same
  change: the HUM-3 card and its `next_action`, the pre-registration record of the
  occurrence part (dated entries), the pre-registration record of the causal parts
  (dated entries, one of which names this source's remedy row) and the registry row
  (`Last verified`). No matrix
  row, direction, reason, strength or verdict was changed. Protocol outcome: **No
  protocol change**. Integration status: proposed **Verified**, `Last verified`
  2026-12-28, in the same pull request (see *Final verification proposal*).

## Independent review

- **This rewrite (v4).** Primary agent: #177 AC-8 source-reviewer, `claude-opus-5-6`
  (Claude Opus 5.6), 2026-12-25. Review 1 (head `e629c32`, `claude-sonnet-5-6`)
  returned **Corrections required**, since applied;
  [record](../../governance/reviews/issue-177-2026-12-25-p-2026-12-flow-c-review-1.md).
  Review 2 (head `7fbe9db`, `claude-sonnet-5-6`) returned **Confirmed**;
  [record](../../governance/reviews/issue-177-2026-12-25-p-2026-12-flow-c-review-2.md).
  Later outcomes are recorded under `governance/reviews/`.
- **Change of 2026-12-27 (#236, step 2).** Primary agent: Claude Fable 5.2
  (`claude-fable-5-2`), which read the code and wrote the change. The independent
  reviews of this change are on other models, in clean sessions that open v4 and
  the code themselves. Review 1 (head `d6dc310`, `claude-sonnet-5-6`) returned
  **Corrections required**, since applied;
  [record](../../governance/reviews/issue-236-2026-12-27-p-2026-12-code-reading-review-1.md).
  Review 2 (head `1f04653`, `claude-opus-5-6`) returned **Corrections
  required**;
  [record](../../governance/reviews/issue-236-2026-12-27-p-2026-12-code-reading-review-2.md).
  With two such outcomes the round limit applied. On 2026-12-27 (14:45 UTC) the
  maintainer answered the decision card in words and took its first option,
  "Correct, then a short review": the corrections are made and then reviewed
  once more.
  The corrections are applied.
  Review 3 (head `69f1097`, `claude-sonnet-5-6`) returned **Confirmed**, with five
  non-material points for the next change;
  [record](../../governance/reviews/issue-236-2026-12-27-p-2026-12-code-reading-review.md).
- **Change of 2026-12-28 (#236, step 4).** Primary agent: Claude Opus 5.6
  (`claude-opus-5-6`), in the session that also works on the HUM-3 card. The
  independent review of this change is on another model, in clean sessions that
  open v4 and the code themselves. Review 1 (head `3418e76`, `claude-sonnet-5-6`)
  returned **Corrections required**, since applied;
  [record](../../governance/reviews/issue-236-2026-12-28-hum3-briefs-review-1-part-b.md).
  Review 2 (head `13611ec`) and review 3 (head `7c4f8cf`), both on
  `claude-sonnet-5-6`, returned **Corrections required**, each on one material finding,
  a false statement in the implementation record of the change; since applied; records
  [2](../../governance/reviews/issue-236-2026-12-28-hum3-briefs-review-2.md) and
  [3](../../governance/reviews/issue-236-2026-12-28-hum3-briefs-review-3.md).
  Review 4 (head `f47ec27`, `claude-sonnet-5-6`) returned **Confirmed**
  ([record](../../governance/reviews/issue-236-2026-12-28-hum3-briefs-review.md)).
  The record of the review on which the proposal rests is the one named in *Final
  verification proposal*.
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
