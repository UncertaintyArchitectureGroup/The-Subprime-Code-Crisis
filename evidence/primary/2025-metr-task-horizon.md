+++
source_ids = ["P-2025-02"]
evidence_review = "Needs re-review"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["README.md", "report/02_broken_mechanics.md", "REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# METR: long-task capability, measurement and verification boundaries

## Flow C state — 2026-11-29, #146 (C1): later arXiv versions not yet reviewed

**Dated note, 2026-11-29.** The repeat independent review of the #146 (C1)
change ([record](../../governance/reviews/issue-146-2026-11-29-c1-rereview.md),
finding N-1) found that arXiv 2503.14499 has versions after the v1 that this
brief reviews. The author confirmed the version history on the
[arXiv abstract page](https://arxiv.org/abs/2503.14499) on 2026-11-29: v1
18 March 2025 (27,258 KB), **v2 30 March 2025** (27,258 KB), **v3 25 February
2026** (6,625 KB) and **v4 10 July 2026** (6,625 KB; the listing's comment says
v4 adds Chris Painter as an author, to match the PDF). The reviewed v1 remains
served at its own URL ([arXiv:2503.14499v1](https://arxiv.org/abs/2503.14499v1)),
so the pinned object below is still identifiable. **Versions 2, 3 and 4 have
not been reviewed.** This brief does not say whether they change the methods,
findings, figures or the v1 internal count differences recorded below.

The one finding that the #146 matrix rows use (the internal-PR "Time to score"
result: mean manual scoring of 3.5 minutes per run for maintainers and 8 minutes
for contractors, all issues faster to score than to complete; v1 Appendix B2,
p31) is reported by the repeat reviewer as still present in v4, in Appendix
C.2. That report comes from the reviewer's helper-model reading of the first
part of the v4 HTML; it is not a re-review, and this brief does not adopt the
v4 text.

This is a Flow C trigger (changed or superseded source). Under the
[status model](../../governance/status-model.md#flow-c--changed-or-superseded-source)
the source is set to **Evidence review = Needs re-review**, **Integration audit
= Needs re-verification**, **Last verified = —** here and in the
[Source Registry](../SOURCES.md). The `Verified` / 2026-11-29 proposal that the
#146 verification-proposal commit (F-1) made for this source is **withdrawn**.
The statement in that commit's section that "Source, version and findings are
unchanged" is **withdrawn**: later versions exist that the repository had not
recorded. The front-matter `independent_review = "Confirmed"` records the
earlier reviews of v1 and its earlier uses; it is not a review of v2–v4 or of
the #146 use.

Repository use while re-review is pending: the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) keeps
this source's #146 matrix rows (REV-1 (mechanism and consequences) `Weakens` /
`Weak`; REV-2 `Cannot distinguish` / `Weak`; both `metr-horizon`). They rest
on v1, and the register marks the E-METR-Horizon entry and the #146 sentences
that cite the source as resting on v1, pending Flow C re-review. No verdict
rests on these rows. The other uses in `Current use` (`README.md`,
`report/02_broken_mechanics.md`, `REFERENCES.md`) also fall under this Flow C
re-review. Follow-up: Flow C re-review of P-2025-02 against v4 (new brief
version, then a complete re-audit of every use), recorded with P-2026-04's in
the [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
The dated checkpoints below are history; this section supersedes them as the
current state.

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
The new [comparison C8](../../report/appendices/mechanism-hypotheses.md#comparison-c8)
uses this same accepted source object. Its findings, version and historical
reviews below are preserved. Flow D retains **Reviewed brief** and resets
integration to **Needs re-verification / —** for the changed use.

Independent review of this new comparison is **Corrections required**. The
[separate review](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/115#discussion_r4359943405) inspected all nine comparisons, their accepted
briefs and prior source checks, the synthesis and retained-use trace. It found
the reused factual premises of C3–C9 adequately covered by accepted original
checks and required synchronization of the stale review outcomes. This note
records that review, not final acceptance of this correction. Earlier
Confirmed reviews retain their dated scope; they do not certify the new
comparison by themselves. The
[primary integration record](../../governance/reviews/issue-110-2026-10-23-integration.md) identifies the inspected
surfaces, exact locators and remaining acceptance. No final verification, merge
or confidence promotion is claimed. This checkpoint supersedes older current-
state wording only for the new use; it does not erase earlier acceptance.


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


## Identity, original and publication status

Thomas Kwa, Ben West, Joel Becker et al. / METR, *Measuring AI Ability to Complete Long Tasks*, [arXiv:2503.14499v1](https://arxiv.org/abs/2503.14499v1), **18 March 2025**; [original PDF](https://arxiv.org/pdf/2503.14499v1), [HTML](https://arxiv.org/html/2503.14499v1). Retrieved 21 October2026: **45 pages**, SHA256 `a630a66414b2e7651c7c7473de0aecf2c2161fca88c7d7d2f16e92c5ae0864c5`. Preprint; peer-reviewed publication not established. Locators use PDF pages, matching printed numbering.

This is a historical v1 assessment, not current frontier performance. The [19 March author post](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) now includes later TH1.0/TH1.1 data; its date does not date every chart point. No GPT-5.2/6–7-hour threshold is adopted.

## Design, baselines and reporting discrepancies

Sections3–4 fit model/agent success to log human-baseline task duration using logistic regression. Tasks come from HCAST, SWAA and RE-Bench, with task-family weighting and suite-specific pass criteria. Runs generally repeat about eight times per model/task, with some infrastructure failures; scaffold/elicitation effort differs between models. GPT-2 long-task failures are partly imputed. This measures an elicited system on a selected suite, not a model in every deployment.

V1 has unresolved internal count differences: Section3.1 says **170 tasks (97 HCAST, 7 RE-Bench, 66 SWAA)**; Table2/p8 says **169 (97, 6, 66)**, with **148 baselined / 21 estimated**. Appendix B1/p28 instead states **149 total / 133 baselined**. Introduction says thirteen models, summary/Appendix D says eleven, while Table7/p32 lists twelve. These are source-internal discrepancies, not numbers reconciled by guessing a single total. They limit exact cohort reconstruction; no repository claim depends on a chosen total.

Human times are noisy and suite-specific: successful HCAST completions use geometric means; some times are estimates; RE-Bench thresholds reflect roughly eight-hour expert performance and those human baseliners **had AI access**. SWAA timing excludes some instruction/context overhead. Successful-only baselines and encouragement to stop unpromising attempts can select durations (§8.2/p21). Skill and context vary. These lengths do not represent a universal employee's unaided time.

## Findings, uncertainty and positive evidence

The **50% horizon** is a fitted human-baseline task length at a chosen benchmark success level. It is not a 50% defect rate for every task, agent elapsed time, or an amount of necessary human review. Section4.2/p10 reports a **212-day doubling estimate**, 95% hierarchical bootstrap interval **171–249 days** from 10,000 resamples, about seven months. Capability improves in the studied period. The chosen success level matters: 80% horizons are substantially shorter while the historical trend is similar (p12). Neither curve supplies a production reliability threshold.

Sections5–6 describe improved tool use/recovery and lower performance on messier tasks, without clearly slower improvement trends in that split. SWE-bench comparisons have different task-time estimation and trend sensitivity. These are bounded positive and mixed findings, not evidence that capability progress is irrelevant.

**Contrary evidence for an inevitable verification burden:** Section6.4/Appendix B2 (pp16/29–31) tests five internal repository issues, split into six tasks. Maintainers and contractors differ sharply in implementation speed and context; scores also differ. Appendix B2’s “Time to score” prose (p31, following Table6) reports mean manual scoring times of **3.5 minutes for maintainers and 8 minutes for contractors**; all issues took less time to score than to complete. This small manual evaluation is a real counterexample to equating verification time with task duration. It is not a representative estimate of production security, maintenance, comprehensive review or net benefit of long autonomous work.

## External validity and forecasts

Sections6–8/Appendices B–D discuss task selection, success-only baselines, elicitation, weighting and extrapolation sensitivity. The suite is largely automatically scored, static, comparatively tolerant of mistakes and limited in interaction/coordination. Longer realistic tasks and very high reliability require additional measurement. Context differences in the internal PR experiment caution against treating low-context contractor hours as employee labor replaced.

The authors extrapolate future horizons, but their statistical bands omit important trend-change and external-validity uncertainty. This repository adopts no forecast date, job-automation prediction or current vendor ranking. The historical trend cannot calibrate code volume, review demand or liability. Full-source assessment here means review of methods, findings, limits and actual uses, not reproduction of benchmark runs or resolution of every internal reporting discrepancy.

## Funding and relationships

The paper's affiliation notes include Daniel Ziegler (Anthropic) and Luke Harold Miles (Ohm Chip), with work performed while at METR; acknowledgments thank draft reviewers, graphic design and scoring-method contributors; they do not establish project funding or token/access support. A complete project-specific funding/conflict allocation is **not established from v1**, not assumed absent. METR's [current About page](https://metr.org/about), inspected 21 October2026, says it is donation-funded with a small EU AI Office contract, receives no AI-company funding, and receives substantial free tokens/access from AI companies. This current organizational disclosure must not be backdated into proof of v1 project funding. Relationships imply no misconduct.

## Repository interpretation, placement and state

R2 Chapter5 uses the definition and bounded scoring counterexample beside the proposed verification-demand test; it does not use the paper to support exponential liability. [H3](../../report/appendices/mechanism-hypotheses.md) measures verification/rework separately from total human effort. Implementation savings can yield net benefit even when review demand grows. README, bibliography and the primary index route to this bounded source assessment.

The [Astra audit](../../governance/reviews/issue-63-2026-10-21-astra-review.md) supersedes the earlier pending-full-review disposition. Initial independent analytical outcome **Corrections required** on ef5b228/tree809141fe; corrected-candidate review **Confirmed**, 21 October 2026, at `317bc1a3103840866f7d353c29b55ec001cfebd0`, tree `b45614fcee03100bc58d643c5626229250755d43`, for source/argument/all-use scope. The two precise locator/disclosure corrections and actual outcome are recorded there. PR80 retained both reset states during identity correction. Following accepted merge `1233ea3663f3166d20918565565a3e970ab9afb8`, exact-main checks and actual independent source/all-use confirmation, the [final verification record](../../governance/reviews/issue-63-2026-10-21-final-verification.md) records **Reviewed brief / Verified / 2026-10-21** for this historical v1 integration. Internal reporting and project-funding gaps remain explicit; no current-model threshold or raw benchmark replication is certified.

## Preserved Sol review history

The following record describes the earlier bounded definition check, not the subsequent full source assessment or its final outcome.

<details>
<summary>Sol preparation review, 21 October2026</summary>

## Independent review

Independent reviewer `/root/sol_review_issue63` (separate Sol agent) returned **Confirmed** on 21 October 2026 at `1c0d33806824add200e5b215dd1f8194955ec441`, tree `1a8aa6b26b24b9e0901cbb8684443c3c7abd60a7`, for the bounded definition/limitation-disposition and implementation check. See the [dated audit](../../governance/reviews/issue-63-2026-10-21-mechanism-audit.md). This does not complete the full source review, establish original-book access, accept current model results, or replace Astra analytical acceptance. Both canonical source dimensions remain reset and no verification date is proposed.

</details>
