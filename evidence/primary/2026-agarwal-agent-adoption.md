+++
source_ids = ["P-2026-02"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-29"
independent_review = "Confirmed"
current_use = ["README.md", "report/01_the_illusion.md", "REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Agarwal: agent adoption, activity and code structure

## Cluster-end Flow D proposal — 2026-11-29, #146 (C1)

Changed use: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`);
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

## Final #133 Design-chapter integration checkpoint — 2026-10-24

The approved Chapter 5 Design source use was merged through [PR #141](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/141) as `480c01901f81e16e71671b57a36b2b8d907f4f78`, tree `97b8e75d5bbd124cca5ce03b8dc81fb9ea176da5`, identical to independently reviewed candidate head `1982b3509a78780e1ab247501b1a8a567646de90`. Post-merge [Main health #40133864628](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/actions/runs/40133864628) **Success**. Independent non-author Gemma-4 reviewer `82cf2d83097d4e2ba23ba83bb3d22816` confirmed candidate content/source-use logic; Llama agent-reader `chatcmpl-738740a5-b516-4d45-b461-04facae3548c` assessed reader comprehension separately. The independent model read the supplied first-party original Table 2/Figure 2 extracts and complete patch, not raw GitHub/PDF through its own browsing.

**Flow D:** this final, metadata-only #133 PR proposes restoring `Evidence review = Reviewed brief / Integration audit = Verified / Last verified = 2026-10-24` for the *unchanged* arXiv v2 source and its accepted new Chapter 5 use. Previous historical reviews and resets are preserved below. The source was not upgraded to an independently checked final ACM version; observational AF/IF results, pretrend limits and absence of measured human cognitive load, monetary debt and competent ownership remain. No source ID, finding, estimate, bibliography object or `Current use` path set changes. This narrow status PR itself still needs separate independent review, CI, merge and actual-main verification before #133 closure.

## Changed Design-chapter integration checkpoint — 2026-10-24, #133 (candidate Flow D)

An approved **new relying use** of the unchanged **27 January 2026 arXiv v2** source is added in `report/01_the_illusion.md` **Chapter 5 Design**. The chapter cites **repository-month** observational Table 2 results from the selected agent-first (AF) and IDE-first (IF) groups: AF **+36.25% commits / +34.85% code-complexity measure**, IF **+42.87% complexity measure**, with **IF +3.06% commits inconclusive**. The chapter retains both positive AF activity and structural metrics as outcomes, without converting them into per-feature technical debt, human comprehension loss, active reviewer hours, incident risk, or money-valued maintenance cost.

The primary reviewed [arXiv v2 original PDF](https://arxiv.org/pdf/2601.13597v2), physical p3 **Table 2** and physical p4 **Figure 2**, was read and visually inspected again 2026-10-24. The effects remain observational staggered comparisons, sensitive to imperfect exposure attribution, source selection and pre-adoption movements (including IF complexity at t=−2). The publisher-final edition was not claimed to have been independently authenticated; no new source version or result was substituted. The accepted source's existing historical `independent_review=Confirmed` refers to prior independently reviewed uses, **not to the pending #133 candidate**.

**Flow D treatment:** retain `Evidence review = Reviewed brief`; reset **Integration audit = Needs re-verification / Last verified = —** in this brief and the canonical `evidence/SOURCES.md` row. `Current use` already contains the same `report/01_the_illusion.md` path; the in-file placement now includes **Ch5** alongside historical Ch1/Ch4. The original accepted Table 2, limitations, alternate explanations and historical Verified reviews below are preserved. A dated #133 all-use/route audit and independent content review must occur before merge, and **only the accepted actual-main use** may be restored to `Verified` in a separate narrow PR. No protocol, hypothesis verdict or source identity change.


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
The new [comparison C7](../../report/appendices/mechanism-hypotheses.md#comparison-c7)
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


## Citation, version and acquisition

Shyam Agarwal, Hao He and Bogdan Vasilescu. *AI IDEs or Autonomous Agents? Measuring the Impact of Coding Agents on Software Development*. Reviewed text: [arXiv:2601.13597v2](https://arxiv.org/abs/2601.13597v2), 27 January 2026 (v1: 20 January). **P-2026-02; primary empirical research.** MSR 2026 Mining Challenge conference paper, Rio de Janeiro, 13–14 April 2026; [ACM DOI 10.1145/3793302.3793589](https://doi.org/10.1145/3793302.3793589). Title/authors are listed in the [official accepted-paper/program record](https://conf.researchr.org/track/msr-2026/msr-2026-mining-challenge).

Full five-page [v2 PDF](https://arxiv.org/pdf/2601.13597v2), including Table 2/Figure 2, inspected 2026-10-20. SHA-256: `b6a59f6989710c6ed67e4b0bf8c69eac1bed600aa481d246789a426d00c9819a`. Publisher full text returned access denial; byte/content equivalence to the final proceedings edition was not established. The conference record does not upgrade the inspected v2 to an independently checked final edition. No replication code or raw data was rerun.

## Design and measured findings

| Item | Source-reported detail | Locator (PDF) |
| --- | --- | --- |
| Population/window | AIDev v3 OSS activity, January 2024–November 2025; ≥10 stars, ≥10 agent-attributed PRs per treated repository | §3.1, pp2–3 |
| Exposure | First observable agent PR, inferred from branch/login/commit/text signals. Agent-first (AF): no detected AI-IDE configuration traces during collection; IDE-first (IF): traces before first agent PR. Absence of traces is not absence of AI use | §3.1, pp2–3 |
| Matched samples | AF: 401 treated/606 controls; IF: 117/73. These are separate matched panels, not developer counts | §3.1, p3 |
| Unit/outcomes | Repository-month commits, lines added and SonarQube warnings, cognitive complexity, duplication/comment density; LOC and other time-varying covariates included | §3.2, p3 |
| Identification | Propensity/language matching, staggered imputation DiD with later/never-adopter comparisons, repository-clustered SEs and event-study diagnostics; conditional counterfactual-trend assumptions remain | §3.3, p3 |

Table 2 (p3) reports the following log-scale coefficients, SEs and percentage changes. Percentages below are the table's reported values (unrounded inputs unavailable), not a pooled effect or an independently recomputed estimate.

| Repository-month outcome | AF: β (SE); reported change | IF: β (SE); reported change | Table significance |
| --- | --- | --- | --- |
| Commits | .309 (.051); +36.25% | .030 (.092); +3.06% | AF p<.001; IF inconclusive |
| Lines added | .569 (.103); +76.59% | −.066 (.189); −6.34% | AF p<.001; IF inconclusive |
| Static-analysis warnings | .163 (.048); +17.73% | .174 (.114); +19.00% | AF p<.001; IF inconclusive |
| Cognitive/code complexity | .299 (.059); +34.85% | .357 (.114); +42.87% | AF p<.001; IF p<.01 |
| Duplicate-line density | .076 (.044); +7.92% | −.009 (.056); −.94% | Neither p<.05 |
| Comment-line density | .042 (.028); +4.34% | .201 (.055); +22.30% | IF p<.001; AF inconclusive |

“Inconclusive” means not significant at the table's 5% threshold, not evidence of exactly zero. The abstract's approximate +18%/+39% shorthand hides mode-specific effects and the IF-warning uncertainty; do not use it as one universal or per-feature rate. LOC adjustment does not turn a repository-month aggregate into a per-feature outcome.

## Source strength

- Source kind: study (arXiv v2; MSR 2026 Mining Challenge paper; equivalence
  to the proceedings edition not established).
- Design (studies): quasi-experimental. Propensity and language matching and
  staggered imputation difference-in-differences with later- and never-adopter
  comparisons, repository-clustered standard errors and event-study
  diagnostics, estimated separately for the agent-first (AF, 401 treated / 606
  controls) and IDE-first (IF, 117 / 73) panels (§3.1, §3.3, pp2–3).
- Selection: Minor concern. AIDev v3 repositories with ≥10 stars and ≥10
  agent-attributed PRs (§3.1); first agent use is inferred from
  branch/login/commit/text signals and AF/IF from detected configuration
  traces, whose absence is not absence of AI use (§3.1); separate matched
  panels.
- Confounding: Minor concern. Matching, LOC and other time-varying covariates
  and event-study diagnostics are used, and conditional counterfactual-trend
  assumptions remain (§3.2, §3.3). Isolated significant pre-treatment
  coefficients for warnings and complexity, with IF complexity already
  elevated at t=−2, are acknowledged by the authors as a design/data concern
  (Figure 2, §4, p4); time-varying confounding is not ruled out.
- Measurement validity: Minor concern. Repository-month commits, lines added
  and SonarQube warnings, cognitive complexity and duplication/comment density
  (§3.2); PR and configuration attribution is imperfect and actual exposure
  and intensity are unknown; the outcomes are not review hours, defect rates,
  functional correctness or TCO.
- Precision and reported uncertainty: No concern for the AF estimates and
  Minor concern for the IF estimates. Table 2 (p3) prints each coefficient
  with its standard error; the AF commits, lines added, warnings and
  complexity estimates are significant at p<.001, while the IF standard errors
  are wider and only complexity and comment density are significant at the 5%
  level.
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: no study-specific funding or conflict declaration was identified
  in the inspected text. Authors affiliated with Carnegie Mellon University;
  no vendor or sponsor link is visible.
- Transparency of data, method or code: No concern. "The replication package
  for this study is publicly available" at a GitHub repository (read in the
  original on 2026-12-17, v2 PDF, abstract, p1; not recorded elsewhere in this
  brief); the package was not opened, and no replication code or raw data was
  rerun.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; no major
  concerns.

## Interpretations, limitations and conflicts

**Source-author interpretation:** Increased structural metrics signal agent-induced complexity debt; prior AI exposure may moderate gains through coordination/review costs. **Repository interpretation:** Positive AF activity and higher complexity can coexist. These estimates motivate a maintainability investigation without measuring its human cost or proving the coordination mechanism.

Selection, imperfect PR/configuration attribution, unknown actual exposure/intensity and time-varying confounding restrict causal/general scope. In Figure 2/§4 (p4), IF complexity is already significantly elevated at t=−2; the authors acknowledge isolated pre-treatment warning/complexity coefficients as a design/data concern. Do not declare the parallel-trends assumption established. Short follow-up cannot settle lifecycle effects. Outcomes are not review hours, cognitive load, defect rates, functional correctness or TCO. No comparison labels entire codebases as purely AI- versus human-authored. Authors are affiliated with Carnegie Mellon University; no study-specific funding/conflict declaration was identified in the inspected text, which does not establish absence of conflicts.

**Not established:** +39% debt per feature, universal harm from agents, a measured senior-review bottleneck, or that AF/IF class membership proves actual first AI use. The study's positive gains and inconclusive outcomes remain central, rather than being dismissed because they do not fit a single crisis narrative.

## Repository use and placement

- `report/01_the_illusion.md`: Ch1 adoption-mode table and limitations, transition/conclusion/references; legacy Ch4 structural-risk hypothesis and bounded cross-reference; **new Ch5 Design** bounded structural indicators and explicitly unmeasured future ownership/cost comparison.
- `README.md`: Evidence Map brief navigation.
- `REFERENCES.md`: versioned citation, conference metadata/access boundary and brief link.
- `report/appendices/mechanism-hypotheses.md`: C1 matrix rows (#146); added in #147 C2 matrices, 2026-12-16, a `Cannot distinguish` / `Weak` row in the DES-1 matrix and one sentence in the Design node text. The register is a non-resetting `Current use` path.

Detailed coefficients stay in this brief; the report retains the heterogeneous activity/structure result without repeating a false per-unit rate. The [#58 trace](../../governance/reviews/issue-58-2026-10-20-xu-agarwal-audit.md) records all-use and placement checks. **No protocol change:** local complexity/review/quality controls remain diagnostic proposed practices, not validated thresholds from this study.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`no-measure`) / `Moderate`. The
matrices hold the current labels, and what this brief says elsewhere of its COD-1 rows
is history. The register is a non-resetting `Current use` path.

## Repository integration audit and independent review

- Integration: Verified; Last verified: 2026-10-20. Independently Confirmed corrections merged in PR #68; default branch `bc0e4621d87e28137215573f963ae66b9a78da2b` checked on that date. The #58 trace records every completion gate, exact CI and source-state acceptance; this does not resolve the original study's stated limitations.
- Primary agent: /root; flow: B; reviewer: /root/review_issue58; date: 2026-10-20.
- Outcome: Confirmed on corrected candidate `48f9292881ce9d9df5f7277dfce5a91cb6741eb5`, tree `e25e689db69a2f7a675e4e9c84a0602b4ee1538a`. Reviewer independently reopened both full originals, checked methods/tables/uncertainty, every relying occurrence, positive/null findings, synchronization, source states and live-status evidence; ran 119 tests and trusted checks in a separate worktree.
- Initial review required R1–R3: unsupported Xu placebo assertion, CI-step attribution and missed Ch4 relying framing. All independently rechecked and resolved; no new human decision. The #58 trace preserves the correction loop and later main acceptance.
