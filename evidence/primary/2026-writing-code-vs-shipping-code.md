+++
source_ids = ["P-2026-01"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["README.md", "report/01_the_illusion.md", "report/02_broken_mechanics.md", "REFERENCES.md", "report/appendices/mechanism-hypotheses.md", "evidence/primary/2026-chen-stratton-firm-production.md"]
+++

# Writing Code vs. Shipping Code — September 2026 revision

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a session compared this brief with the original for REV-1. What it found is
added under *Further results of the original*
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-31, #236 (step 6): per-product and placebo rows

This section supersedes the state sentences of the dated sections below.

- **Trigger.** The source is unchanged (September 2026 revision, 134 pages, the pinned
  SHA256; the maintainer supplied the PDF and it was read again on 2026-12-31). What
  changed is this brief: independent review 6 of the COD-1 labelling found results in
  the original that bear on the comparison of activity with releases and that the
  brief did not record
  ([record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling-review-6.md),
  N1 and two matters for the maintainer). A change to a brief that repository text
  relies on, with the source unchanged, is Flow D.
- **Added.** The three product rows of the synchronous agents and the two placebo rows,
  for pull requests against releases; where the paper says how the asynchronous
  estimate is made.
- **Not changed.** Every other finding, number and locator, and every mark of the
  strength checklist.
- **Uses.** `README.md`, Chapters 1 and 2, `REFERENCES.md`, the brief of P-2026-04 and
  the register use the pooled estimates; none cites the placebos. The Code card now
  names the placebo row beside ALT-5.
- **States.** Evidence review stays **Reviewed brief**. Integration audit is
  proposed as **Verified** with `Last verified` 2026-12-31, in the same pull
  request as the change
  ([same-PR final verification](../../governance/status-model.md#same-pr-final-verification);
  [implementation record](../../governance/reviews/issue-236-2026-12-31-brief-corrections-implementation.md), which has the claim-to-source
  trace and the protocol outcome, **No protocol change**). It stands only if an
  independent review confirms the head that carries it.

## Cluster-end Flow D proposal — 2026-11-29, #146 (C1)

Changed use: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Supports` / `Moderate` (`nber-github-cohorts`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`nber-github-cohorts`);
the assessment sentences that name it are traced in the
[C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md) (section "Flow D integration audit (cluster
end, same PR)"). The register path was already in `Current use`; the `Current
use` set is unchanged. Source, version and findings are unchanged; evidence
review stays **Reviewed brief**.

Integration audit is proposed as **Verified / 2026-11-29** in this
verification-proposal commit (C1 item F-1), replacing the earlier date. As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification) requires, the head under review already
carries the proposed date and `independent_review = "Confirmed"` in the front
matter. **No independent review of the #146 change has taken place yet**: these
values are a proposal for that review (F-2), not its result. They stand only if
that review confirms this exact head on 2026-11-29; any other outcome or date
changes the state or date in a new commit and the review is repeated. The work
record keeps a non-`Confirmed` value until the record-only commit (F-4). The
review record is to be added at
`governance/reviews/issue-146-2026-11-29-c1-independent-review.md`. The dated
checkpoints below are history; this section supersedes them as the current state.

## Final #124 changed-use integration checkpoint — 2026-10-24

The new two-chapter report use was accepted on **actual main** [PR #138](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/138), merge commit `1979e42536813f3ea8ead0511963109f6dc7a1df`, tree `5b24aab45f5b9aedef864ec27b47fc5af4b0c00a`, identical to the independently reviewed PR candidate tree. Exact-main [Main health #40126752751](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/actions/runs/40126752751) succeeded; [independent premerge substantive review](../../governance/reviews/issue-124-2026-10-24-independent-substantive-review.md) and [separately recorded actual-main review](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/124#issuecomment-6388770523) both reported `Confirmed` for their bounded content scope. The [#124 occurrence audit](../../governance/reviews/issue-124-2026-10-24-chapter-source-route-audit.md) checked the altered uses and surviving references, including alternative explanations.

This narrow Flow D finalization restores **Evidence review = Reviewed brief / Integration audit = Verified / Last verified = 2026-10-24** for the **unchanged accepted source object** and the now-reviewed chapter use; it does **not** validate raw data independently, change the source version or assert causal review-hour overload or enterprise-wide negative value. Existing `Current use`, numeric values, prior correction history and contrary findings are unchanged. This metadata step itself still requires a distinct governed PR review, checks, merge and actual-main acceptance before issue #124 may close.

## New chapter-opening changed use — 2026-10-24, #124 (pre-merge Flow D)

The approved two-chapter editorial rewrite adds a new prominent use of the **unchanged September 2026 NBER revision** in `report/01_the_illusion.md` Chapter 1. It accurately reports **+153.2% pooled sync commits and +19.8% releases**, weeks 21–30, from **distinct outcome samples**, and states that both outcomes are positive, observational and *not* a single throughput funnel. It treats capacity migration as a **repository hypothesis**, not an identified reviewer-hour shortage or net loss. The outcome counts are not proof of realized user value; release batching, experimentation/selection and successful adaptation remain explicit competing explanations.

The 2026-10-24 #123 README integration is valid historical verification for that earlier use. This new chapter use **resets integration to `Needs re-verification / —` for #124** while retaining `Evidence review=Reviewed brief`, the accepted version and the prior source-review history. No new original evidence was obtained. The new occurrence audit and an independent implemented-content review, applicable checks, merge and exact-main source-status finalization are still required. The frontmatter `independent_review=Confirmed` refers to previously accepted brief/source work; it is **not** a new review of the #124 candidate. No protocol change is proposed.

## Final accepted README use — 2026-10-24, #123

After [PR #134](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/134) merged on `91bce0729227f8a2c4239bbc0edbf700683588fd` (tree `d83d3ea72353d26ab71ce1609f9631874da948ef`), [independent actual-main acceptance](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/123#issuecomment-6386895191) was `Confirmed` and exact-main CI passed. The [final Flow D record](../../governance/reviews/issue-123-2026-10-24-final-verification.md) and existing occurrence audit justify the proposed final integration status: **Reviewed brief / Verified / 2026-10-24**. This verifies the bounded README use of the accepted **September revision**, not the May PDF, every hypothesis, or a new source reading. Current use, figures, samples, limitations and alternatives are unchanged. The older checkpoint below records the prior pre-merge reset; it does not override the newer eligible status. Actual merge and final independent review of this metadata update remain separate acceptance steps.

## README opening changed-use checkpoint — 2026-10-24, #123

The maintainer selected the exact corrected README V2 in
[#88 comments 6383504860 and 6383542436](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/88#issuecomment-6383542436).
This unchanged **September 2026** source now supports a new condensed opening use:
the pooled synchronous-agent weeks 21–30 estimates of **153.2% more commits** and
**19.8% more repository releases**. The opening preserves the positive release
result and says the smaller gain is not measured lost work.

The accepted locator is Table 6, physical PDF page 35 / printed page 33. The
outcomes use different selected regression samples; estimates are observational
and normalized by individual pre-period means. A repository release is a
repository/date event, not deployed feature value, customer benefit or a common
conversion funnel. The source does not establish universal review overload,
ownership loss, persistent debt, negative net value or remedy efficacy. Existing
capacity/substitutes, adaptation, experimentation/selection, task mix, release
batching and positive net value remain visible alternatives.

The [#123 occurrence audit](../../governance/reviews/issue-123-2026-10-24-readme-route-audit.md)
checks the new README use and retained report/register/bibliography uses. Source
identity, findings, accepted version and `Current use` are unchanged. Flow D
retains **Evidence review = Reviewed brief** and resets integration to **Needs
re-verification / —** pending independent implemented-byte review, accepted merge,
required checks and actual-main acceptance. **Protocol outcome: No protocol
change.** Final verification is not inferred from this checkpoint.

## Final integration checkpoint — 2026-10-23, #110

Integration is **Verified / 2026-10-23** for accepted correction main
`6769de4ed9183f7c956e6980ba7fd0dce29126d8`, tree `7560a286f3e75a08a0a02a6a6affc0364e7b8876`,
merged through [PR #115](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/115). Research, faithful-recording and
[actual-main eligibility](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/115#issuecomment-6366534816)
reviews are **Confirmed**; required candidate and main checks passed.

The [final verification record](../../governance/reviews/issue-110-2026-10-23-final-verification.md) identifies the exact accepted
state and paired status/date completion. Findings, versions, limits and Current
use are unchanged. This verifies repository use, not a fresh reading of every
original, a stronger hypothesis verdict or efficacy of a proposed remedy.

This current checkpoint supersedes the dated history below. The final metadata
PR still has its own review/merge/checks; no future merge, issue closure or
next-issue authorization is asserted by this checkpoint.

## Comparison acceptance history — 2026-10-23, #110

The [independent acceptance report](../../governance/reviews/issue-110-2026-10-23-independent-acceptance.md)
confirms the comparison and integration correction at `22c4f589d7d9eb6adfa1b50138dc17e4471acd8f`.
It states which accepted original-source checks were reused and which fresh
access attempts were unavailable; it does not claim a fresh reading of every PDF.
The factual findings, accepted version, uncertainty and Current use are unchanged.

Evidence review remains **Reviewed brief**. Integration remains
**Needs re-verification / —** until the accepted content is merged and actual-main
checks pass. Independent review is **Confirmed** for the report’s stated content
scope, not for a future merge or a final Verified state. The dated notes below
are history and do not replace this current checkpoint.

## Comparative-use reset history — 2026-10-23, #110

The maintainer [approved T1–T4](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/110#issuecomment-6361681797) after the
[nine-source comparison and exact treatment proposal](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/110#issuecomment-6360324854).
The new [comparison C1](../../report/appendices/mechanism-hypotheses.md#comparison-c1)
uses this same accepted source object. Its findings, version and historical
reviews below are preserved. Flow D retains **Reviewed brief** and resets
integration to **Needs re-verification / —** for the changed use.

The separate Codex review of the new comparison returned **Corrections required**
for unauthenticated NBER access. The publisher copy was then reacquired and its
SHA-256 matched the accepted object exactly; the
[access receipt](../../governance/reviews/issue-110-2026-10-23-nber-access.json)
records that correction. Full independent original-source inspection and repeated
acceptance remain pending. Earlier Confirmed reviews certify their own uses,
not this candidate. The
[primary integration record](../../governance/reviews/issue-110-2026-10-23-integration.md)
records the review, correction and remaining acceptance. No final verification,
merge or confidence promotion is claimed. This checkpoint supersedes older
current-state wording for the new use, without erasing earlier acceptance.


## Final comparative-use checkpoint — 2026-10-22, #87

Changed-use integration is **Verified / 2026-10-22** for accepted correction main
`72a0b83798df53199341c4c3e96a2313e36c9398`, tree
`32c435ae00593075be60bf26cb1e988656a08a06` (PR #106). Separate content,
faithful-recording and actual-main eligibility reviews are **Confirmed**, and
required head/main checks passed. The [final verification record](../../governance/reviews/issue-87-2026-10-22-final-verification.md)
records the new comparison and all retained-use scope. The September original,
findings and May/July history remain unchanged. Verification covers audited
repository use, not the full SDLC hypothesis or an untested remedy.

This checkpoint supersedes the #87 reset history below. The live issue records
later acceptance of the final metadata PR; no future merge is inferred here.

## Changed comparative use — 2026-10-22, #87

The maintainer approved comparison with the newly reviewed Chen–Stratton firm
study and the README entry/navigation changes in [#87's treatment decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/87#issuecomment-6338461933).
The September original, source findings and May/July history remain unchanged.
Flow D retains **Reviewed brief** and resets integration to **Needs re-verification
/ —** for changed README/report/register use and the new comparison in
`evidence/primary/2026-chen-stratton-firm-production.md`.

The independent integration review is **Confirmed**, 2026-10-22, by separate
reviewer `/root/issue87_independent_review` for commit
`1bf92575b4804ef4834660fa24566a2e4692cfb8`, tree
`82218a60766d19846aabac25c71fd7b1620bbea1`. The current independent-review field
records that actual result. Correction merge and actual-main acceptance remain
required before a new verification checkpoint. The earlier #86 checkpoint below
is historical for its accepted repository state, not current verification of
these changed uses.

The affected-use audit started locally at **In progress / —**. The corrective
PR retains the initial **Needs re-verification / —** reset against its Verified
base, as required by the trusted changed-use transition gate. The
[#87 integration audit](../../governance/reviews/issue-87-2026-10-22-integration-audit.md)
records each changed/retained occurrence, the new comparison, full node boundaries
and the **No protocol change** disposition. No source re-review or version
substitution is required by this unchanged original.

## Final integration checkpoint — 2026-10-22, #86

Changed-use integration is **Verified / 2026-10-22** for accepted correction main
`c67eb5787838735ab670a3788db4714d5ae45ff2`. Separate content, faithful-recording
and actual-main eligibility reviews are **Confirmed**. The
[final verification record](../../governance/reviews/issue-86-2026-10-22-final-verification.md)
records the reviewed trees, actual-main checks and exact source boundary.

The source's identity, findings, limitations and Current use paths are unchanged.
Verification covers the audited repository use; it does not validate every linked
hypothesis or proposed protocol remedy. This checkpoint supersedes the reset
history below. The live #86 issue records later acceptance of the final metadata PR.

## Changed-use reset history — 2026-10-22, #86

The full SDLC register adds or materially reframes this source's bounded evidence
coverage. Flow D retains **Reviewed brief** and resets integration to
**Needs re-verification / —** until the changed use is independently confirmed,
merged and checked on main. The source findings/version below are unchanged.
The earlier review and verification records remain historical. A separate
reviewer **Confirmed** the corrected #86 content on 2026-10-22, after I86-01’s
Design-test correction. The current review field records that actual outcome;
correction merge, actual-main acceptance and final integration verification
remain separate gates. See the dated audit for the exact reviewed commit/tree.

Current use includes `report/appendices/mechanism-hypotheses.md`, in addition to
the prior paths. The [#86 audit and occurrence trace](../../governance/reviews/issue-86-2026-10-22-register-audit.md)
record original locators, scope, outcome omissions, all-use checks and placement.
**Protocol outcome for #86: No protocol change.** Existing controls do not acquire
empirical efficacy from a new hypothesis map. This checkpoint supersedes earlier
integration-state prose for the new use; it does not rewrite prior acceptance.


## Identity, access and disclosures

Mert Demirer, Leon Musolff and Liyuan Yang, *Writing Code vs. Shipping Code: Productivity Effects Across Generations of AI Coding Tools*, NBER Working Paper 35275, May 2026, **revised September 2026**, DOI 10.3386/w35275. [Official page](https://www.nber.org/papers/w35275); [publisher PDF](https://www.nber.org/system/files/working_papers/w35275/w35275.pdf). Retrieved 21 October 2026: **134 pages**, SHA256 `a11c3c7442a4299b54654ba303e791c92166e807d2b6e4f12af50087ee713711`. Locators below use physical PDF pages, with printed pages where helpful. No original PDF is redistributed.

This is a working paper. The cover says it has not undergone the NBER publication review process; the authors' current research pages list a QJE revise-and-resubmit, not an accepted journal publication. Cover funding: Mack Institute at Wharton and Chicago AI Incubator. The current official page discloses Demirer and Musolff's prior Microsoft postdoctoral positions and paid consulting. Microsoft supplied internal tool-use information. These are relevant relationships, not evidence of motive or misconduct.

The supplied **97-page May PDF**, SHA256 `edf1a41a6e4e4cf562571b5fac79eac07693281f88d460a81ee9f8ce1a1c65bb`, and the July integration record remain verbatim history below. Their numbers and verification dates do not describe the September revision. A mutable publisher URL alone does not pin a version.

## Research question, population and design

The paper compares coding activity with higher-level repository outcomes after adoption of autocomplete, synchronous and asynchronous coding tools. The abstract describes more than 500,000 developers. Section 4.3 and Table OA4 (PDF22/76) give **521,329 pre-match records across tool samples**; repeat adopters can occur in more than one sample. This is neither an established unique-person count nor the regression sample for every outcome. Public GitHub histories run from January 2020 to May 2026; tool cohorts and post-adoption windows differ.

Table2/PDF20 distinguishes Copilot subscriptions, Microsoft-recorded agent usage, first CLAUDE.md commits, bot PRs and codex-branch PRs. These signals differ in completeness and meaning. Async users also use sync tools; estimated human and agent-authored activity is not a randomized vendor comparison.

Sections 5 and Appendix D (PDF24–30/95–97) use one-to-one pre-activity matching without replacement, generally eleven pre-weeks and **controls one calendar year earlier**. Outcomes are weekly activity normalized by an individual's pre-period mean. Estimates therefore average proportional individual changes, not ratios of population totals. The **agent-authored async estimates use interrupted time series**: agent outcomes are zero before adoption and for controls by definition, normalized to the corresponding pre-period total outcome. They must not all be described as matched difference-in-differences estimates.

Activity-span restrictions, a final six-calendar-week trim, pre-period positive-outcome requirements, week-minus-one observation and unbalanced follow-up change the eligible population. Baseline normalized differences are winsorized at the 1st/99th percentiles; async positive post-period outcomes use an upper-tail rule. Standard errors cluster by developer; pooled estimates use developer-by-tool units, with some repeat adopters treated as independent units. Outcome samples differ substantially: Table OA6/PDF98 lists commit matched-pair units of **14,279 / 140,118 / 114,104** for autocomplete/sync/async, versus **1,609 / 8,912 / no async estimate** for releases. These are not the abstract's population.

**Identification limits:** adoption/trace selection, changing tools, calendar shocks, noisy pre-period normalization, rare outcomes and public-activity coverage remain material. Matching, pre-trends, placebos and sensitivity checks help, but neither design randomizes adoption. They do not identify effects in a representative enterprise population or hold human labor constant.

## Numeric findings and uncertainty

Figure1 (PDF4, printed p2) reports cumulative adoption-generation headlines: approximately **30%, 180%, 240% more commits** for autocomplete, +sync and +async; the final display reaches about **80% more distinct repositories** and **30% more releases**. Downstream gains remain positive. This is not a fixed set of commits tracked through a funnel or a measured percent of work lost.

Table6 (PDF35, printed p33) gives incremental weeks21–30 estimates; parentheses are source-reported standard errors in the same percentage units:

| Incremental generation | Lines changed | Files | Commits | PRs | Distinct repos | Releases |
| --- | --- | --- | --- | --- | --- | --- |
| Autocomplete | 234.3 (17.9) | 50.0 (4.2) | 30.2 (2.7) | 18.3 (2.2) | 11.9 (1.5) | 9.0 (5.0) |
| Pooled sync | 957.5 (23.2) | 265.0 (4.7) | 153.2 (2.7) | 86.0 (2.1) | 47.3 (0.9) | 19.8 (2.9) |
| Pooled async | 1254.9 (75.3) | 83.3 (3.5) | 60.7 (2.4) | 68.5 (3.4) | 19.2 (0.3) | **Not reported** |

Transcription checks: commits `30.2+153.2+60.7=244.1%`; repos `11.9+47.3+19.2=78.4%`; reported releases `9.0+19.8=28.8%`. These sums follow the authors' cumulative presentation; they are not compounded effects on one jointly observed adoption stack. There is **no marginal async release estimate** because releases cannot be separated into agent and human authorship; missing is not zero. Async PR growth exceeds commit growth, so attenuation is not strict monotonicity in every row.

**Per-product and placebo rows (added 2026-12-31 from the unchanged original).** Table6 (PDF35), weeks21–30, PRs created against releases, standard errors in parentheses: Claude Code 178.9 (6.6) against 39.4 (6.8); GitHub Sync 65.5 (2.3) against 17.3 (3.8); OpenAI Codex sync 61.2 (3.8) against 5.2 (5.5), the last not distinguishable from zero. Commits for the same three are 295.5 (7.7), 126.3 (3.2) and 118.8 (4.6). Async rows have no release estimate. For the two non-AI placebo tools (Table OA-10, PDF131) the same comparison is: GitHub Pro 23.4 (7.9) against 12.1 (22.1); Docker 13.6 (1.2) against −5.3 (2.6). The other activity rows of Docker point both ways: commits 6.6 (1.4), files touched 8.4 (2.4), repositories touched 3.8 (0.6), lines changed −82.5 (13.0). The authors read the placebos as showing no attenuation; in the Docker row PRs rise and releases do not, without an AI tool, so the placebos do not remove adopter selection as an explanation of such a gap (repository reading). The authors also say that Docker itself likely has a positive productivity effect (Appendix E.3), so its row is not a pure placebo.

The autocomplete release estimate is uncertain: a **derived normal 95% approximation**, `9.0 ± 1.96×5.0`, is **−0.8 to 18.8%**; pooled sync similarly gives **14.1 to 25.5%**. These intervals are calculations, not reported confidence intervals. No cumulative interval is calculated without covariance. The pooled positive release headline must not imply every tool-specific release effect is significant.

Appendix C4 (PDF82–83): lines changed count additions plus deletions; repositories are distinct weekly contributions. A release outcome counts recently contributed-to repositories with at least one GitHub release created that week, using a trailing twelve-week contribution window and counting each repository once per week. The construction uses repository/date, not a verified deployment, individual feature authorship, quality or consumer value.

**Sensitivity matters:** Table OA7/PDF128 removes activity-span restrictions and lowers pooled sync commits to **97.2%**, versus 153.2% baseline. Contemporaneous controls give **85.5%** (OA11/PDF132); possible unobserved control adoption is one explanation, not proof that the baseline magnitude is correct. Matching variants cover commits/PRs only (PDF103), so cannot validate releases by association. The common-six-outcome sample still shows broad attenuation and positive releases (OA8/PDF129: sync releases **35.0%, SE6.1**), but PRs **112.4%** exceed commits **103.0%**. Preserve both sign evidence and magnitude/sample sensitivity.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-07.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Lines added and deleted | Weeks 21 to 30, % (SE). Lines added against deleted: autocomplete 155.7 (12.9) against 244.7 (19.1); pooled sync 599.5 (12.3) against 1,115.7 (20.5). Text: deletions up 12.2 times, additions 7.0 times, "so more of what they write is rewritten or discarded", "a substantial rise in the reworking of code". These are gross deleted lines, not rework of reviewed changes. | p.39 Table 7 A; p.5, p.40 |
| Size of commits | Lines per commit, pooled sync +67.3 (7.9), autocomplete +32.7 (12.1); files per commit +22.2 (1.3) and +6.5 (2.1). "no evidence of a decline in commit size". | p.39 Table 7 A; p.32; p.39-40 |
| Branches created and deleted | Branches created +78.6 (2.4), deleted +109.0 (3.6), pooled sync. | p.39 Table 7 A |
| Human commits on pull requests that an agent opened | On agent-initiated PRs, human developers "can, in principle, contribute commits", but "such cases are extremely rare". No number. | p.82, App. C.4.3 |
| Pull requests created: sensitivity checks | Sensitivity of PR effects, pooled sync (autocomplete), against 86.0 (18.3) baseline: contemporaneous controls 63.6 (11.1); no activity window 72.9 (21.1); 0.1% winsorization 154.2 (19.5); longer pre-windows 89.9 to 142.5; balanced five-outcome sample 131.5 (18.1). | p.132 OA-11; p.128 OA-7; p.133 OA-12; p.129 OA-8 B |
| Pull requests created, by activity before adoption | Pooled sync PRs created by decile of prior activity, D1 to D10: 330.5, 239.5, 152.7, 109.5, 99.7, 83.3, 68.1, 54.4, 43.6, 21.2%. | p.130 OA-9 |
| Merged pull requests on public GitHub | Monthly merged PRs on public GitHub break from the pre-2025 linear trend around early 2025. Read off the figure, approximately: extrapolated trend about 4.5 million a month, three-month average about 12 million by mid-2026. No test. | p.44 Figure 10(b); p.45 text |
| Review and approval in the population studied | Review and approval processes "that open-source developers largely avoid"; the developers studied "work individually or in small teams and face less of this friction". | p.50; p.37 |
| The authors on review as the limit | "code review, quality control, and release capacity limit" how much reaches later stages; "the binding constraint appears to be shifting from writing code to reviewing, integrating, and distributing it"; agent PRs "still require human review before they can be merged". | p.5, p.38; p.50; p.4 |

## Additional observations and authors' interpretation

Section6.2/Table7 (PDF37–39) examines added/deleted lines, branch creation/deletion and repository abandonment. Larger release contents and more experimentation/selection can contribute to the activity pattern. Descriptive abandonment rises from **60.0% in 2021 to 69.0% in 2026** (nine percentage points); this is not an identified AI-caused defect rate. Selecting useful alternatives and abandoning others can create value. A subject-keyword bug-fix proxy changes by about **+1pp autocomplete / −1pp sync** (Figure OA16/PDF126), not evidence of uniform quality deterioration. None of these proxies measures review hours, maintainability or escaped defects directly.

## Model result, assumptions and alternatives

Sections3/6.3 and Appendix D8 (PDF11–18/40–42/101–102) represent production as nested layers combining upstream output with effective human/AI input. Review is part of the assumed effective-input technology; the baseline fixes human allocation, with extensions for reallocation. Layer weights and substitution elasticity are assumed common for calibration.

The **autocomplete-only calibration** fits gross-output gains across six layers, giving approximately **theta0.76 and sigma0.23**. Applying those parameters to later tools is a counterfactual under the model, not a direct estimate of review staffing, review hours, replacement ratios or net productivity loss. Alternatives including Cobb–Douglas, decreasing returns and reallocation are explored within a limited model class; their comparative fit does not identify actual organizations' production technology or prove they cannot adapt. The authors favor complementarity and experimentation/selection; repository interpretation keeps these distinct from an observed capacity bottleneck.

## Marketplace analysis: separate descriptive design

Section7.2/Figure11 and Appendix C7/D7 (PDF45–49/89–92/101) use four catalogs, with **usage series for only three**. iOS entry rises; Android's decline reverses; Chrome growth starts before the agentic period. SourceForge has a **slight entry increase**, but insufficient downloads for an equivalent usage analysis (footnote30/PDF47).

For new non-incumbent cohorts over three months, iOS rating totals are roughly stable, **Android download totals rise modestly**, and Chrome's usage proxy declines on a trend predating the agentic period. These specifics qualify the broader abstract/conclusion wording. iOS uses ratings, Android lower-bound install buckets, and Chrome a running maximum of observed **current-user counts**, not directly measured cumulative installs. Centered three-month smoothing, cohort exclusions and follow-up affect timing. Marketplace raw data extend to August2026, later than the GitHub estimation panel; the two designs are not matched developer-to-product outcomes.

Demand, discovery/attention, entry selection, lag and changes in app scope/value are competing explanations. The proxies omit much enterprise software and consumer surplus. Neither flat ratings nor lower Chrome usage identifies a causal AI-to-value loss, and the Android increase must remain visible.

## Source strength

- Source kind: study (NBER working paper, September 2026 revision; the cover
  says it has not undergone the NBER publication review process).
- Design (studies): (a) GitHub activity estimates (Table 6, PDF35, and the
  online-appendix sensitivity tables): quasi-experimental, a matched event
  study with one-to-one pre-activity matching and controls observed one
  calendar year earlier (Section 5, Appendix D, PDF24–30/95–97). (b)
  Agent-authored async estimates: interrupted time series, in which agent
  outcomes are zero before adoption and for controls by definition (same
  locators); classed here as quasi-experimental, with no comparison group for
  the agent-authored outcome. (c) Marketplace analysis: descriptive (Section
  7.2, Figure 11, Appendix C7/D7, PDF45–49/89–92/101). The production-model
  calibration (Sections 3 and 6.3, Appendix D8) is a model result fitted to
  the autocomplete estimates, not a separate design, and takes no class or
  count here.
- Selection: Major concern. Adoption is not randomized and is detected from
  signals that differ in completeness and meaning (Table 2, PDF20).
  Activity-span restrictions, a final six-calendar-week trim, pre-period
  positive-outcome requirements and unbalanced follow-up change the eligible
  population (Section 5, Appendix D). Outcome samples differ: release
  matched-pair units are 1,609 / 8,912 / no async estimate against commit
  units of 14,279 / 140,118 / 114,104 for autocomplete/sync/async (Table OA6,
  PDF98). The 521,329 pre-match records are not a unique-person count (Section
  4.3, Table OA4). The marketplace cohorts are new non-incumbent products in
  four catalogs, with usage series for three (Section 7.2).
- Confounding: (a) Minor concern. Calendar shocks and changing tools remain;
  matching, pre-trends, placebos and sensitivity checks are reported. The
  pooled sync commit estimate of 153.2% falls to 97.2% without activity-span
  restrictions (Table OA7, PDF128) and to 85.5% with contemporaneous controls
  (OA11, PDF132), keeping its sign. (b) Major concern. There is no comparison
  outcome: agent outcomes are zero before adoption and for controls by
  definition, so other changes after adoption are not separated from the tool.
  (c) Major concern. Descriptive series; demand, discovery/attention, entry
  selection, lag and changes in app scope/value are competing explanations;
  Chrome's entry growth starts before the agentic period and its usage proxy
  declines on a trend predating it (Section 7.2).
- Measurement validity: Minor concern. Outcomes are weekly activity normalized
  by each developer's pre-period mean, so estimates average proportional
  individual changes (Section 5). A release counts a recently contributed-to
  repository with at least one GitHub release that week, not a verified
  deployment, feature authorship, quality or consumer value (Appendix C4,
  PDF82–83). The marketplace proxies are iOS ratings, Android lower-bound
  install buckets and a running maximum of Chrome current-user counts (Section
  7.2). Review hours, maintainability and escaped defects are not measured
  (Section 6.2).
- Precision and reported uncertainty: (a) No concern. Table 6 prints a
  standard error beside each estimate, clustered by developer (PDF35; Section
  5); for pooled sync releases, 19.8 (2.9), the brief's derived normal
  approximation is 14.1 to 25.5%. The autocomplete release estimate, 9.0
  (5.0), is wide: its derived approximation of −0.8 to 18.8% includes zero, a
  Minor concern for that estimate. (b) Minor concern. Standard errors are
  clustered by developer (Section 5). Table 6 prints standard errors beside
  the pooled async row, for example commits 60.7 (2.4) (PDF35), and Section 5.2
  (PDF27, printed p25) says that the async-agent effect is estimated from
  agent-authored activity and that for agent-authored commits the specification
  reduces to an interrupted time series (read on 2026-12-31). The mark stays at
  Minor concern: no matrix row relies on this result, and it was not rated
  again. (c) Major concern. An
  interval, standard error or test for the marketplace series is not stated in
  the brief; original not opened on 2026-12-17.
- Conflict of interest: Major concern. Funding: Mack Institute at Wharton and
  Chicago AI Incubator (cover). The official NBER page discloses Demirer's and
  Musolff's prior Microsoft postdoctoral positions and paid consulting, and
  Microsoft supplied internal tool-use information (Identity, access and
  disclosures). A separate conflict-of-interest statement in the paper is not
  stated in the brief. Product: GitHub Copilot and agent tools; the exposure
  signals include Copilot subscriptions and Microsoft-recorded agent usage
  (Table 2, PDF20). Registered sources record that the tool is sold: the
  P-2024-07 brief (Treatment, §2.2 of that paper) records that developers pay
  $10 a month for Copilot after a free trial, and the D-2025-11 brief records
  that GitHub sells Copilot code review. Judgment: a vendor link through the
  data source and the authors' disclosed Microsoft roles, to Microsoft and
  GitHub, which the P-2024-07 brief records as the vendor of Copilot ("built
  collaboratively between OpenAI and Microsoft/GitHub"), a company that sells
  AI coding tools of the kind the study evaluates.
- Transparency of data, method or code: Minor concern. The method is set out
  in the 134-page paper and its appendices (Appendix C4, Appendix D); the
  activity data are public GitHub histories and the marketplace catalogs,
  while the Microsoft tool-use information is internal. Whether data or code
  are available is not stated in the brief; original not opened on 2026-12-17.
  No raw-data replication was performed (Repository use and non-findings).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): (a) GitHub activity
  estimates: quasi-experimental; two major concerns (selection, conflict of
  interest). (b) Agent-authored async estimates: quasi-experimental
  (interrupted time series); three major concerns (selection, confounding,
  conflict of interest). (c) Marketplace analysis: descriptive; four major
  concerns (selection, confounding, precision, conflict of interest).

## Repository use and non-findings

One empirical synthesis belongs in R1 Chapter1; R2 Chapter7 links there and develops conditional tests. README summarizes the source boundary; the [mechanism appendix](../../report/appendices/mechanism-hypotheses.md) separates estimates, model results and repository assumptions. Exact cells/sensitivity belong here, not in repeated chapter narratives. The [Astra occurrence audit](../../governance/reviews/issue-63-2026-10-21-astra-review.md) maps every active use and the older historical statements.

The source does not establish universal review overload, fixed verification capacity, declining quality, security harm, vendor intent, industry collapse or net enterprise TCO loss. Useful release gains, efficient selection and successful review/intake adaptation are compatible with the evidence. No raw-data replication was performed; numerical checks verify published cells, units and calculations.

Added in #147 C2 matrices, 2026-12-16: a `Cannot distinguish` / `Weak` row in the INT-1 matrix of the [mechanism appendix](../../report/appendices/mechanism-hypotheses.md) and one sentence in the Intent node text, on the marketplace analysis above. The register is a non-resetting `Current use` path.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Consistent` (`neighbour, ALT-3, ALT-5`) / `Weak`;
activity versus delivery output, `Consistent` (`ALT-3, ALT-5`) / `Weak`. The matrices
hold the current labels, and what this brief says elsewhere of its COD-1 rows is
history. The register is a non-resetting `Current use` path.

## Review and integration state

Flow C, with pre-edit treatment [6310154890](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/63#issuecomment-6310154890), following the maintainer's authorized correction/hypothesis scope. Primary Astra; independent reviewer `/root/astra_review_issue63` inspected originals and all dependent surfaces without implementing. Initial outcome **Corrections required** on Sol candidate ef5b228/tree809141fe. Corrected-candidate outcome **Confirmed**, 21 October 2026, on `317bc1a3103840866f7d353c29b55ec001cfebd0`, tree `b45614fcee03100bc58d643c5626229250755d43`, for source, argument and all-use integration scope. The dated audit preserves the correction trail. Acceptance does not establish merge or final source verification.

Identity-changing PR80 retained both reset states. Following its accepted merge at `1233ea3663f3166d20918565565a3e970ab9afb8`, exact-main checks and actual independent source/all-use confirmation, the [final verification record](../../governance/reviews/issue-63-2026-10-21-final-verification.md) records **Reviewed brief / Verified / 2026-10-21** for this bounded September integration. This does not validate raw data, universal causal claims or later revisions. Protocol disposition: **Protocol clarification**, no new control or threshold.

## Preserved May and July review history

Historical bodies below are retained verbatim, including their then-pending and then-Verified statements. The current version, source states and dated Astra audit above supersede those statements for present use.

<details>
<summary>Historical Sol audit of the supplied May PDF, before September integration</summary>

# Writing Code vs. Shipping Code — pinned May audit; revision pending

## Identity, version and publication status

Mert Demirer, Leon Musolff and Liyuan Yang, *Writing Code vs. Shipping Code: Productivity Effects Across Generations of AI Coding Tools*, NBER Working Paper 35275, **May 2026**. [Official page](https://www.nber.org/papers/w35275); [publisher PDF URL](https://www.nber.org/system/files/working_papers/w35275/w35275.pdf). Working paper, not peer reviewed according to the supplied cover.

**Version boundary (21 October 2026):** the maintainer supplied a 97-page May PDF, SHA256 `edf1a41a6e4e4cf562571b5fac79eac07693281f88d460a81ee9f8ce1a1c65bb`. All findings below refer to those bytes. Page locators give printed page, then physical PDF page where useful. The live publisher page now lists a **September 2026 revision** with a changed abstract. It is not reviewed or integrated here. The current PDF URL must not be assumed to return the supplied May bytes. Exact-version acquisition/full re-review of September remains open under Flow C; the old July verification is historical, not current.

The May cover credits Mack Institute for Innovation Management at Wharton and Chicago AI Incubator funding. The official page inspected on 21 October 2026 discloses Demirer and Musolff’s prior Microsoft postdocs and current paid consulting. These are dated disclosures to consider with tool/data support; their exact May wording is not established here, and they imply no misconduct.

## Scope, design and measurement

The May abstract describes more than 100,000 GitHub developers combined with AI-use telemetry. §§5–6 use public adoption/activity traces, Microsoft Copilot telemetry and matched observational event studies, with controls' outcomes measured one calendar year earlier. Matching, pre-trends, placebos and limited private-usage checks address some confounding; adoption is not randomized. Public trace selection, cohort/tool differences, changing models and residual adoption/calendar confounding limit causal and enterprise generalization.

Table 5 reports **weeks 21–30**, 1% winsorized outcome coefficients normalized by each developer's pre-period mean; these are average individual proportional changes, not the ratio of aggregate output totals (§6.1, pp23–25 / PDF25–27). Standard errors are clustered by developer. Outcome samples differ: developers with no pre-period releases are excluded, removing most developers from that regression. Table 3 gives outcome-specific treated counts; this is not one identical sample tracked through every layer.

Releases are a proxy: Appendix B.4.7, OA12–13 / PDF63–64, counts recently touched repositories with at least one release in a week, using a trailing twelve-week touched-repository set. It is not the developer's own deployed value, customer benefit or a full quality/cost measure.

## Direct May findings and numeric checks

Figure 1 (p3 / PDF5) explicitly combines adoption up to each generation. The abstract/introduction's rounded **40%, 140%, 180% commit increases** are cumulative autocomplete, +sync, +async stacks. The final headline is approximately **180% commits / 50% distinct repositories touched / 30% releases**. These are positive downstream gains, not evidence of zero benefit or global delivery decline.

Table 5 (p33 / PDF35), inspected visually as well as in extracted text, gives incremental generation estimates. Parentheses below reproduce the table's standard errors, in the same percentage units:

| Incremental row | Lines changed | Commits | PRs created | Distinct repos | Releases |
| --- | --- | --- | --- | --- | --- |
| Autocomplete | 228.2 (17.6) | 35.9 (2.9) | 11.0 (2.7) | 13.6 (1.7) | 10.2 (4.1) |
| Pooled sync | 741.3 (19.2) | 109.1 (2.7) | 65.5 (2.3) | 25.5 (1.0) | 20.3 (2.6) |
| Pooled async | 658.3 (74.7) | 33.6 (2.1) | 71.8 (5.6) | 13.8 (0.4) | **Not reported** |

- The §7.1 prose says **20.2%** sync releases; Table 5 says **20.3%**. Preserve that internal discrepancy; reader synthesis uses **about 20%**.
- For a transcription check, incremental commit values sum to `35.9 + 109.1 + 33.6 = 178.6%`; repos sum to `13.6 + 25.5 + 13.8 = 52.9%`, consistent with rounded Figure 1 headlines. The reported autocomplete/sync release values sum to `10.2 + 20.3 = 30.5%`. **No async release cell exists**: the cumulative release headline must not be described as a separately measured marginal async release effect. The table note and nearby prose give attribution/direct-release-construction reasons for omission; missing is not an estimated zero effect on real-world releases.
- This is an attenuation pattern across outcome estimates. Not every incremental row is monotone: async PR growth exceeds its commit growth. It does not measure a percent of commits lost at each stage or an equal-size production cohort with fixed human input.

## Model-calibrated result versus interpretation

§7.2, Figure 9 (p36 / PDF38) fits a hierarchical production model to the autocomplete pattern, assuming layer-constant parameters: approximately `theta = 0.75`, substitution elasticity `sigma = 0.25`. Figure 10 applies those parameters to sync/async predictions. **0.25 is calibrated**, not a measured review-hours coefficient, a replacement ratio or a productivity loss. The calibration and empirical outcome estimates are different claim classes.

The authors interpret attenuation as weak links/complementarity and discuss downstream human/distribution constraints. Repository interpretation is narrower: study the capacity hypothesis in Chapters 4–7; these data do not identify which stage constrains most organizations or establish review as the universal cause.

## Marketplace findings and competing explanations

§8.2 / PDF42–46 and Appendix B.6 study four marketplace catalogs. Figure 12's three-month usage series cover **iOS ratings, Android installs and Chrome installs** for new non-incumbent cohorts; SourceForge contributes an entry comparison, not an equivalent usage series. Three platforms show entry acceleration or reversal of a decline; SourceForge shows no acceleration. Early cohort usage is flat or declining, with the low-usage share increasing. Do not describe all four as an identical positive-entry/flat-usage result.

These descriptive series are not linked causal outcomes of the matched GitHub adopters. §8.2.4 explicitly allows scarce discovery/attention, entry selection, slow adoption/learning and AI-related demand. Ratings/downloads imperfectly proxy consumer value; the analysis does not measure all enterprise software, quality or total consumer surplus. Both increased releases and these limiting usage observations remain visible.

## What the source does not establish

No general quality decline, review-time multiplier, fixed verification capacity, universal bottleneck, inevitable technical debt, security effect, enterprise TCO loss, vendor motive or macroeconomic crisis. Production improvements, effective review automation and successful capacity/intake adaptation remain compatible with the May findings.

## Repository integration audit

Primary flow **C** after discovering September revision; the supplied-May use audit also satisfies the required changed-use checks. Before changed uses, both dimensions were reset and the verification date cleared. [Pre-edit treatment](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/63#issuecomment-6309465344) and [version note](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/63#issuecomment-6309440882) precede substantive edits.

The [N63 occurrence trace](../../governance/reviews/issue-63-2026-10-21-mechanism-audit.md) checks exact numbers, inference, neighboring conclusions and placement across README, R1, R2, bibliography and indexes. Main empirical synthesis is in R1 Chapter 1; R2 Chapter 7 links there and develops hypotheses instead of repeating the numbers. The [mechanism appendix](../../report/appendices/mechanism-hypotheses.md) separates findings, assumptions, hypotheses and scenarios. Protocol outcome: **Protocol clarification**, without new controls. Full current-version integration/analytical acceptance remain incomplete; no verification date.

## Independent review

- Primary reviewer: Sol; independent reviewer: `/root/sol_review_issue63` (separate Sol agent, did not implement).
- **Confirmed**, 21 October 2026, at candidate `1c0d33806824add200e5b215dd1f8194955ec441`, tree `1a8aa6b26b24b9e0901cbb8684443c3c7abd60a7`, within the **Sol preparation/source-transcription and limitation-disposition scope**. Original May PDF/table/figure, methods, calibration, marketplace limits and every current use independently checked; no material discrepancy found. Exact review/check record is in the [dated audit](../../governance/reviews/issue-63-2026-10-21-mechanism-audit.md).
- This outcome confirms neither the September original nor Astra's analytical acceptance, merge or source verification. The two reset status dimensions remain unchanged. The actual July review is preserved separately below. Faithful final recording/publication checks follow this scoped review.



</details>


The following prior brief body is retained verbatim from main `ada19312045fd859631bc6e8f230f25582eec084`. Its Verified/date/completion statements describe the earlier July state and are superseded for current status by the front matter and version boundary above.

<details>
<summary>Historical July 2026 brief and review, not current verification</summary>

# Writing Code vs. Shipping Code

## Citation

Demirer, Mert, Leon Musolff, and Liyuan Yang. **“Writing Code vs. Shipping Code: Productivity Effects Across Generations of AI Coding Tools.”** NBER Working Paper No. 35275, May 2026.

- Official paper page: https://www.nber.org/papers/w35275
- Official PDF: https://www.nber.org/system/files/working_papers/w35275/w35275.pdf

The repository links to the publisher-hosted PDF rather than redistributing the copyrighted full paper.

## Publication status

**Working paper; not peer reviewed.** The paper is circulated by the National Bureau of Economic Research for discussion and comment. It has not undergone the peer-review process or the NBER Board of Directors review associated with official NBER publications.

## Research question and scope

The paper asks two related questions:

1. How do measured productivity effects change across successive generations of AI coding tools?
2. How much of the increase in upstream coding activity propagates into higher-level outputs such as pull requests, projects, releases, new applications, and application usage?

The study focuses on software development from 2022 through 2026 and distinguishes among:

- AI autocomplete;
- synchronous or interactive coding agents;
- asynchronous or autonomous coding agents.

## Dataset and methodology

The authors combine several data sources:

- public GitHub activity for more than 100,000 developers;
- internal Microsoft telemetry on GitHub Copilot adoption and usage;
- observable adoption signals for tools from multiple vendors;
- limited internal evidence for private-repository activity;
- monthly panels from the Apple App Store, Google Play Store, Chrome Web Store, and SourceForge.

The main developer-level analysis uses a matched event-study design. Each treated developer is matched to a control developer observed in the same calendar week one year earlier. Matching uses recent activity, and the authors report pre-trend checks, placebo tests with non-AI tools, and comparisons with earlier experimental evidence.

This remains an observational design. Matching and validation reduce some sources of bias but do not make every estimate equivalent to a randomized controlled trial.

## Directly observed findings

### Coding activity rises substantially

**Observed:** The paper reports significant increases in commit activity after adoption of successive tool generations:

- autocomplete: approximately **40%** cumulative increase in commits;
- autocomplete plus synchronous agents: approximately **140%** cumulative increase;
- autocomplete, synchronous agents, and asynchronous agents: approximately **180%** cumulative increase.

These are cumulative effects because newer tools are generally adopted on top of earlier tool generations.

### Effects attenuate across the production hierarchy

**Observed:** The increase becomes smaller as measurement moves from code production toward shipped software.

For the cumulative asynchronous-agent generation, the reported effect falls from approximately:

- **180%** for commits;
- to **50%** for distinct projects or repositories touched;
- to **30%** for releases.

The paper reports similar attenuation for earlier generations. Examples include:

- autocomplete: **228.2%** increase in lines of code, **35.9%** in commits, and **10.2%** in releases;
- synchronous agents: **741%** increase in lines of code, **65%** in pull requests, and **20%** in releases.

The exact percentages refer to specific samples, outcomes, and event-study specifications. They should not be treated as universal productivity constants.

### New application supply increases, but measured usage does not

**Observed:** Across four application marketplaces, the authors find a broad increase in the number of new applications beginning around mid-2025.

**Observed:** They do not find an increase in total application usage during the first three months after launch. The supply-side increase is concentrated largely among applications with little or no user base.

This result concerns marketplace-level usage as measured in the study. It does not establish that no individual AI-assisted application creates value.

## Model-calibrated findings

**Model-calibrated:** The authors estimate an elasticity of substitution of approximately **0.25** between upstream AI-augmented output and downstream human effort.

In their production model, a value well below one indicates strong complementarity: more upstream output cannot readily substitute for human work in review, integration, release management, and other downstream stages.

This number is produced by the paper’s fitted hierarchical production model. It is not a directly observed ratio and should not be presented as a universal property of software engineering organizations.

## Repository interpretation

**Repository interpretation:** The paper provides unusually direct evidence for a central Subprime Code Crisis claim: increasing the rate at which code is produced does not automatically increase shipped, adopted, or valuable software at the same rate.

The relevant production chain is not simply:

```text
more generated code → more productivity
```

It is closer to:

```text
generated code
    ↓
integration and commits
    ↓
pull requests and review
    ↓
projects and releases
    ↓
usage and realized value
```

Capacity constraints at later stages can absorb much of the upstream gain. This makes local measures such as lines of code, generated tasks, or commits incomplete indicators of system-level productivity.

The paper strengthens the case for measuring production attenuation and complementary human capacity. It does not, by itself, prove every broader claim made in this repository about code quality, technical debt, organizational risk, or a future systemic crisis.

## What the source does not establish

**Not established:** The paper does not demonstrate that:

- AI-generated code is generally lower quality than human-written code;
- AI adoption reduces total software productivity in every organization;
- all additional commits or releases are waste;
- review is the only downstream bottleneck;
- AI coding tools cause technical debt or security vulnerabilities;
- application usage is the only valid measure of customer value;
- the observed marketplace changes were caused solely by AI adoption;
- the estimated effects will remain stable as tools, workflows, and organizations adapt.

Those claims require separate evidence.

## Limitations and external-validity risks

The paper’s main limitations include:

1. **Working-paper status.** The analysis has not yet been peer reviewed.
2. **Observational adoption design.** Tool adopters may differ from matched non-adopters in ways that are not fully observed.
3. **Public-repository emphasis.** Much of the GitHub analysis relies on public activity, although the authors provide a limited private-repository validation.
4. **Rare release outcome.** Release analysis uses a smaller selected sample because releases are infrequent and require pre-period release activity.
5. **Measurement hierarchy.** Commits, repositories, and releases are useful proxies but do not capture quality, revenue, reliability, security, or customer outcomes completely.
6. **Marketplace scope.** Four marketplaces cover a meaningful but incomplete portion of the software industry.
7. **Rapid technological change.** Estimates from tools and workflows observed between 2022 and 2026 may not generalize to later systems.
8. **Cumulative tool generations.** Estimates for newer generations often represent adoption of a stack of tools rather than the isolated causal effect of one tool.
9. **Usage interpretation.** Flat aggregate usage can coexist with redistribution, consumer-surplus gains, or value not captured by the study’s metrics.

## Use in this repository

This source is suitable for claims about:

- increased upstream coding activity after AI-tool adoption;
- attenuation between coding activity and shipped output;
- complementarity between AI-generated upstream work and downstream human effort;
- the need to measure releases and usage rather than relying only on code-production metrics.

It should be paired with separate research when making claims about code quality, defects, review burden, maintainability, security, or long-term organizational outcomes.

## Repository integration audit

- **Integration status:** Verified
- **Repository search completed:** Yes; source ID, author names, title fragments, distinctive claims, and attributed numbers were searched across `README.md`, `report/`, `protocols/`, `REFERENCES.md`, `evidence/SOURCES.md`, and evidence indexes on 2026-07-27
- **Report mentions checked:** `report/01_the_illusion.md` ("Writing Code vs. Shipping Code" section and Chapter 1 references) and `report/02_broken_mechanics.md` ("Production Attenuation," "Complementary Human Capital," and references)
- **Numeric claims checked:** Repository uses of the approximately 180% commit, 50% project, 30% release, and 0.25 model-elasticity values were checked against the reviewed brief and independently rechecked against the supplied publisher PDF
- **README claims and diagrams checked:** Yes; the Crisis Map no longer sequences heterogeneous study numbers, labels the lower-cost premise and downstream mechanism as repository synthesis, and bounds the only P-2026-01 empirical node to the studied settings
- **Protocol outcome:** No protocol change; no protocol currently attributes a threshold, control, or universal operating rule directly to P-2026-01
- **Corrections made:** Removed the Crisis Map's unrelated numeric sequence; labeled all map claim types; separated the Technical Bankruptcy warning scenario from the map's synthesis outcome; added the source boundary and non-findings; synchronized `Current use`
- **Current-use locations confirmed:** `README.md` Crisis Map and evidence boundary; `report/01_the_illusion.md`; `report/02_broken_mechanics.md`; bibliography and registry records in `REFERENCES.md` and `evidence/SOURCES.md`
- **Verification date:** 2026-07-27

### Claim-to-source trace

| Repository claim | Location | Exact source result | Relationship | Action |
| --- | --- | --- | --- | --- |
| Lower cost of producing code-like output | `README.md`, Crisis Map | The paper does not directly measure a general cost reduction for producing code-like output | Repository synthesis | Keep labeled as repository synthesis; do not attribute directly to P-2026-01 |
| Higher upstream coding activity in studied settings | `README.md`, Crisis Map | Adoption estimates increase for upstream coding-activity measures in the paper's matched event-study settings | Direct, bounded finding | P-2026-01 directly supports only this bounded empirical node; keep with source ID and scope label |
| Connection from the upstream-activity node to downstream verification and delivery-system risk | `README.md`, Crisis Map | The paper reports attenuation toward projects and releases but does not measure the complete depicted mechanism | Repository synthesis | Keep only as empirical support for the upstream-growth premise, with the downstream connection labeled by the map context as repository synthesis rather than a measured causal chain |
| Commit effects attenuate toward projects and releases | `report/01_the_illusion.md`, "Writing Code vs. Shipping Code" | Approximately 180% commits, 50% projects or repositories touched, and 30% releases for the cumulative asynchronous-agent generation | Direct finding across distinct outcomes in the paper's studied setting | Keep with nearby limitations and brief link |
| Production attenuation and complementary downstream effort | `report/02_broken_mechanics.md`, "Production Attenuation" and "Complementary Human Capital" | Attenuated outcome estimates; model-calibrated elasticity of substitution of approximately 0.25 | Direct finding plus model-calibrated interpretation | Keep with observational/model boundaries |
| Technical Bankruptcy | `README.md`, Crisis Map | Not measured or established by the paper | Warning scenario / repository hypothesis | Separate from the synthesis outcome and connect with a dashed scenario edge |

## Independent review

- **Primary agent or reviewer:** Codex primary agent
- **Independent reviewer:** GPT-5.6 Thinking
- **Flow reviewed:** Flow D — Crisis Map re-verification for P-2026-01
- **Materials independently checked:** Supplied publisher PDF; `README.md` Crisis Map and evidence boundary; `report/01_the_illusion.md`; `report/02_broken_mechanics.md`; `protocols/`; `REFERENCES.md`; `evidence/SOURCES.md`; this evidence brief
- **Outcome:** Confirmed
- **Discrepancies found:** The first draft of the map contained an unsupported `Evidence-backed inference` label and visually embedded the empirical node in a linear synthesis chain; both were corrected before verification
- **Corrections completed:** The lower-cost node is repository synthesis; P-2026-01 independently supports only the bounded upstream-activity premise; downstream bottleneck and delivery-risk connections remain repository synthesis; Technical Bankruptcy remains a dashed warning scenario
- **Human decision required:** None for this verification step; future source or repository changes must trigger the applicable re-review or re-verification flow
- **Review date:** 2026-07-27

The source is fully processed for the repository state verified on 2026-07-27:
`Evidence review = Reviewed brief`, `Integration audit = Verified`, and
`Last verified = 2026-07-27`.

</details>
