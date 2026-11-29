+++
source_ids = ["P-2026-04"]
evidence_review = "Needs re-review"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["README.md", "report/01_the_illusion.md", "report/02_broken_mechanics.md", "report/appendices/mechanism-hypotheses.md", "REFERENCES.md"]
+++

# Chen–Stratton: AI adoption and firm software production

## Flow C re-review attempt — 2026-11-29, #158: blocked by access

**Dated note, 2026-11-29.** [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158)
attempted the Flow C re-review of this source against the 19 November 2026
edition and **stopped**. The state stays **Evidence review = Needs re-review /
Integration audit = Needs re-verification / Last verified = —**; nothing in
this brief's reviewed content or in any repository use changes.

*Access.* `curl` to `fion.ac` was refused by the egress proxy (HTTP 403).
WebFetch's text conversion of `https://fion.ac/jellyfish.pdf` ends at about
94,700 characters, part-way through §4.4 (robustness, printed page 32). It
therefore does not reach §5 (the review-bottleneck results), the figures with
coefficients, standard errors and pre-period estimates, or the appendices.
Neither author page links another copy. The repository's uses rest mainly on
exactly those parts: the review-process estimates, their intervals and the
pre-period movement. A re-review from pages 1–32 alone would have to fill them
from the introduction's summary percentages, which the rule forbids.

*Observed on pages 1–32, to identify the change only (not reviewed, not used).*
Title page "Current: November 19, 2026", "First: January 7, 2026"; abstract
"for 720,542 workers at 655 firms", "covering 445M work events"; data "between
January 2021 and August 2026" (§2.1.1). The structure differs from the 4 August
edition: the model is now §3 and the effects §4. The reported estimand also
differs: §4.2 says "the estimates we report in the text are the coefficients
twelve months after adoption", not the pooled coefficients this brief records
(for example agents' PRs opened +1.73 per worker-month on a 4.83 baseline,
35.7%, §4.3). The introduction states agents' submission-to-merge time
"increases by 56.1%", but the baseline, coefficient and standard error behind
it are in §5, which was not reached. So the 4 August and 19 November figures
are not directly comparable without the full text.

*Next step.* Obtain the full 19 November PDF through a route that yields the
whole document (for example a maintainer-supplied copy, or a read-only
GitHub-hosted access check with a recorded SHA256, as #110 did for NBER), then
rerun this Flow C re-review. The
[#158 implementation record](../../governance/reviews/issue-158-2026-11-29-implementation.md)
records the attempt. This section supersedes the #146 section below only as the
latest dated note; the current state is unchanged.

## Flow C state — 2026-11-29, #146 (C1): newer edition not yet reviewed

**Dated note, 2026-11-29.** The independent review of the #146 (C1) change
([record](../../governance/reviews/issue-146-2026-11-29-c1-independent-review.md),
finding 1) found that the canonical URL (`https://fion.ac/jellyfish.pdf`) now
serves a later edition: title page "Current: November 19, 2026", "First: January
7, 2026", "Job Market Paper". Its figures differ materially from the 4 August
2026 edition reviewed in this brief: 655 firms, 720,542 workers and data from
January 2021 to August 2026 (this brief: 718 firms, 725,938 workers, data to
March 2026); with agents, pull requests opened +35.7%, issues +13.7% (called
"borderline significant"), epics +18.0%, and time from review submission to
merge +56.1%. These figures come from the reviewer's helper-model text
conversion of pages 1–32 only; the new edition's review-process section,
coefficients, standard errors and pre-period plots were not reached. **The 19
November edition has not been reviewed.** Nothing in this brief or in the
repository is based on it, and its figures are recorded here only to identify
the change. The 4 August edition (SHA256 below) is no longer served at the URL.

This is a Flow C trigger (changed or superseded source). Under the
[status model](../../governance/status-model.md#flow-c--changed-or-superseded-source)
the source is set to **Evidence review = Needs re-review**, **Integration audit
= Needs re-verification**, **Last verified = —** here and in the
[Source Registry](../SOURCES.md). The `Verified` / 2026-11-29 proposal that the
#146 verification-proposal commit (F-1) made for this source is **withdrawn**.
The statement in that commit's section that "Source, version and findings are
unchanged" is **withdrawn**: the source version changed. The front-matter
`independent_review = "Confirmed"` records the earlier reviews of the 4 August
edition and its earlier uses; it is not a review of the 19 November edition or
of the #146 use.

Repository use while re-review is pending: the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) keeps
this source's #146 matrix rows (COD-1 `Supports` / `Moderate`; REV-1
(review-process component) `Supports` / `Moderate`; REV-1 (mechanism and
consequences) `Cannot distinguish` / `Moderate`; REV-2 `Cannot distinguish` /
`Weak`; all `jellyfish-firm-telemetry`). They describe the reviewed 4 August
edition, and the register marks its Chen–Stratton figures as from that edition,
superseded by the 19 November edition pending Flow C re-review. No verdict is
raised on this source, and no figure from the new edition is used. The other
uses in `Current use` (`README.md`, `report/01_the_illusion.md`,
`report/02_broken_mechanics.md`, `REFERENCES.md`) also fall under this Flow C
re-review. Follow-up: Flow C re-review of P-2026-04 against the 19 November
edition (new brief version, then a complete re-audit of every use), recorded in
the [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
The dated checkpoints below are history; this section supersedes them as the
current state.

## Final #124 changed-use integration checkpoint — 2026-10-24

The new two-chapter report use was accepted on **actual main** [PR #138](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/138), merge commit `1979e42536813f3ea8ead0511963109f6dc7a1df`, tree `5b24aab45f5b9aedef864ec27b47fc5af4b0c00a`, identical to the independently reviewed PR candidate tree. Exact-main [Main health #40126752751](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/actions/runs/40126752751) succeeded; [independent premerge substantive review](../../governance/reviews/issue-124-2026-10-24-independent-substantive-review.md) and [separately recorded actual-main review](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/124#issuecomment-6388770523) both reported `Confirmed` for their bounded content scope. The [#124 occurrence audit](../../governance/reviews/issue-124-2026-10-24-chapter-source-route-audit.md) checked the altered uses and surviving references, including alternative explanations.

This narrow Flow D finalization restores **Evidence review = Reviewed brief / Integration audit = Verified / Last verified = 2026-10-24** for the **unchanged accepted source object** and the now-reviewed chapter use; it does **not** validate raw data independently, change the source version or assert causal review-hour overload or enterprise-wide negative value. Existing `Current use`, numeric values, prior correction history and contrary findings are unchanged. This metadata step itself still requires a distinct governed PR review, checks, merge and actual-main acceptance before issue #124 may close.

## New chapter-opening changed use — 2026-10-24, #124 (pre-merge Flow D)

The approved Chapter 1 opening adds a new summary of the unchanged **4 August 2026** firm study: approximately **+29.8% added lines, +22.8% PRs**, an uncertain smaller positive tracked-issue completion estimate, and **3.45 more days of PR submission-to-merge elapsed time over a 7.03-day baseline** (approximately 49%). The units are per active worker-month for the coding and tracked-completion results where applicable; elapsed time **is not active reviewer effort**. Different outcome samples and absent between-outcome testing prohibit treating these as a single conversion funnel. Non-random adoption, material pre-adoption movements, selection, coordination, task mix and successful adaptation remain explicit limitations and alternatives. The corrected chapter additionally treats **changing review standards or beneficial scrutiny** as a source-native alternative to a lower-draft-quality or constrained-capacity explanation, following the accepted [source-author/model interpretation](#model-and-source-author-interpretation). It asks for direct comparison of active effort versus elapsed waiting, change size/risk, defects and actual reviewer competence. The study does not itself measure those causal alternatives, active reviewer hours or competent ownership; no overload, quality loss or net-value harm is asserted.

The prior verified #123 README use is historical. For this *new* relying chapter use, reset `Integration audit=Needs re-verification` and `Last verified=—`, retain the accepted `Reviewed brief`/source version/Current use and previous source-review confirmation; an independent review of these **changed #124 bytes** has not occurred. The dated occurrence audit, content PR, main acceptance and later final verification are still required. No other source or protocol is changed.

## Final accepted README use — 2026-10-24, #123

The changed README V2 use merged in [PR #134](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/134) on accepted main `91bce0729227f8a2c4239bbc0edbf700683588fd` (tree `d83d3ea72353d26ab71ce1609f9631874da948ef`); independent [actual-main acceptance](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/123#issuecomment-6386895191) returned `Confirmed` and exact-main CI passed. The [final Flow D record](../../governance/reviews/issue-123-2026-10-24-final-verification.md) and existing occurrence audit justify the proposed final integration status: **Reviewed brief / Verified / 2026-10-24**. It concerns the unchanged **4 August 2026** study; neither raw evidence nor the causal limitations, per-active-worker-month measures, elapsed review time, alternatives and Current use are modified. The pre-merge reset checkpoint below is dated history. Final metadata PR review, merge and actual-main acceptance remain to complete.

## README opening changed-use checkpoint — 2026-10-24, #123

The maintainer selected the exact corrected README V2 in
[#88 comments 6383504860 and 6383542436](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/88#issuecomment-6383542436).
This unchanged **4 August 2026** source supports a condensed opening use that
preserves positive coding-activity estimates, the smaller uncertain tracked-
completion estimate and the reported **3.45 additional elapsed days** over a
**7.03-day** baseline, approximately **49.1%**, after agent adoption.

Coding and tracked-completion outcomes are measured per active worker-month where
applicable. The 49.1% comparison is PR submission-to-merge **elapsed time**, not
active reviewer labor. Adoption is observational and non-random; material
pre-period movement limits causal interpretation. The source supplies no formal
between-outcome test, no proof of zero completion benefit and no universal review
saturation, defect, ownership or downstream-harm result.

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
The new [comparison C2](../../report/appendices/mechanism-hypotheses.md#comparison-c2)
uses this same accepted source object. Its findings, version and historical
reviews below are preserved. Flow D retains **Reviewed brief** and resets
integration to **Needs re-verification / —** for the changed use.

Independent review of this new comparison returned **Corrections required**.
The correction distinguishes total firm coverage from the unknown regression
firm counts and restores the per-active-worker-month denominator. Repeated
independent acceptance remains pending; earlier Confirmed reviews certify their
own accepted uses, not this candidate. The
[primary integration record](../../governance/reviews/issue-110-2026-10-23-integration.md) identifies the inspected
surfaces, exact locators and remaining acceptance. No final verification, merge
or confidence promotion is claimed. This checkpoint supersedes older current-
state wording only for the new use; it does not erase earlier acceptance.


## Final integration checkpoint — 2026-10-22, #87

Integration is **Verified / 2026-10-22** for accepted correction main
`72a0b83798df53199341c4c3e96a2313e36c9398`, tree
`32c435ae00593075be60bf26cb1e988656a08a06`, merged through PR #106.
Separate source/content, faithful-recording and actual-main eligibility reviews
are **Confirmed**; required head/main checks passed. The
[final verification record](../../governance/reviews/issue-87-2026-10-22-final-verification.md)
records the exact scope and evidence. Verification concerns the source's bounded
repository uses; it does not establish every hypothesis or proposed remedy.

The maintainer's [approval](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/87#issuecomment-6338461933)
included the README entry/navigation work. The
[impact report](../../governance/reviews/issue-87-2026-10-22-source-impact.md)
preserves the proposal, approval and original review history. This checkpoint
supersedes the pre-merge audit state below; the live issue records acceptance of
the subsequent verification-metadata PR.

## Identity, exact version and access

**P-2026-04** — Fiona Chen and James Stratton, *Artificial Intelligence in the
Firm: Bottlenecks in Software Production*. Job Market Paper, **4 August 2026**;
first version dated 7 January 2026. Both authors list Harvard affiliations on the
cover. [Canonical PDF](https://fion.ac/jellyfish.pdf), linked from
[Chen's research page](https://fion.ac/) and
[Stratton's research page](https://stratton.scholars.harvard.edu/).

Retrieved 2026-10-22: **78 pages**, 3,509,397 bytes; SHA256
`27f8d1fe0a2c145e700ae8835c997533fb4483e21a11f9c2385186bdb9f7c096`.
Locators below use physical PDF pages, which match the printed page numbers after
the cover. The mutable URL's search cache also exposes an earlier January text;
its sample and numbers are not this edition. PDF metadata and HTTP modification
dates do not replace the edition date on the cover. No original PDF is redistributed.

The cover, author pages and current CV identify a working/job-market paper.
Journal acceptance or completed peer review was not established. Cover disclosures:
Stripe Economics of AI Fellowship, Harvard Kennedy School's Stone Program and
Schmidt Sciences AI at Work funding; Jellyfish data partnership. The partner's
manuscript check concerned proprietary information, not scientific validation.
These relationships are relevant context, not evidence of improper conduct.
The proprietary records and analysis code were not obtained; this review reproduces
published-value arithmetic, **not regressions or raw-data results**.

## Research question, data and population

The study asks how firm adoption of coding assistants and agents relates to coding
activity, tracked software completion, employment and the review process.

| Dimension | Original description and review boundary |
| --- | --- |
| Data period | January 2021–March 2026, Jellyfish customers consenting to research and present through the analysis window (§2.1, p7; selection in §2.2, p11) |
| Overall coverage | 718 firms; 725,938 workers, **not 725,938 software developers** (Table 1, p52) |
| Activity records | 200,945,700 commits; 49,050,030 PRs; 68,281,845 Jira issues; 21,270,247 calendar events (Table 1) |
| Unequal source coverage | Version control: 99.6% of firms; task management: 94.4%; calendars: 29.7%. These are coverage shares, not outcome-specific regression sample sizes |
| Roles | Role information for 372,912 workers; 55.2% classified as software engineering, with other roles including product, revenue and administration (Table 3, p54) |
| Firm composition | Selected software-intensive organizations; mean January 2023 total employment 1,652 (SD 6,015), active Jellyfish engineers 241 (SD 363); substantial heterogeneity (Table 2, p53) |
| Additional data | Revelio employment profiles and partial HR information; a 100-engineer Prolific time-allocation survey; qualitative interviews with an internally inconsistent reported count |

Jira resolution is the authors' output proxy: interview accounts and workflow
examples connect it with completed/deployed work. The study does not independently
verify deployment or useful functionality for every resolved item. An epic is a
larger tracked grouping; neither issue nor epic counts measure user benefit.
The researchers do not observe code contents (p10). Activity/PR metadata therefore
cannot directly establish semantic defects, security or maintainability.

## Exposure, comparator and identification

Firm adoption is the earliest observed signal for a tool category. Business-seat
activation APIs identify Copilot/Cursor assistants and Claude Code; bot accounts,
commit signatures and PR-body signatures identify agents and review tools
(§2.4, pp13–16; Appendix F.1, pp63–65). Personal accounts or unintegrated use can
be missed. Firm adoption does not mean every worker used the tool. Assistant
take-up is restricted to the earlier period to separate it from agents; plots
show up to 16 post-adoption months for assistants and 12 for agents. Agent
adoption is an increment in an environment where assistants may already be used,
not a common pure-AI-versus-no-AI experiment.

The main analysis is a **firm-month staggered-adoption event study**, using
two-way fixed effects, firm/month effects, time-varying controls for baseline firm
size and firm-clustered standard errors. Month −1 is the reference and event-time
tails are binned (§3, pp16–18). Coding and completion outcomes are firm totals
divided by active Jellyfish workers in that firm-month (Figures 6–7), not output
per active labor-hour. Outcome-specific sample sizes and covariance between
different outcome estimates are not reported alongside these figures.

Identification requires comparable untreated trajectories for earlier, later and
non-adopting firms. The authors motivate timing variation through procurement
processes; adoption is **not randomized**. Table 4 (p55) shows adoption timing
related to firm size and some other characteristics. Controls do not establish
that remaining differences are exogenous.

**Material visual diagnostic:** several agent plots have earlier pre-period
estimates below zero that rise toward the reference period, including commits/PRs
(Figure 6C/E), merge latency (11A), change requests (12A) and reviewer participation
(13C). This review does not estimate a joint pretrend test, and the manuscript
does not report one for these outcomes. The figures cannot be described as
demonstrating flat pre-trends or validated causality. Appendix Figure 1 (p56)
compares alternative DiD estimators for **agent lines of code only**; it does not
establish equivalent robustness for all review or completion outcomes.

## Published estimates and reproduced calculations

These are **pooled coefficients**, not the larger month-12/month-16 endpoint
coefficients. Parentheses contain published standard errors in the same units.
The [calculation record](../../governance/reviews/issue-87-2026-10-22-numeric-checks.json)
retains inputs, formulas, locators and checks. Relative percentages below are
derived as `100 × coefficient / baseline mean`.

| Outcome | Agents: baseline; coefficient (SE) | Assistants: baseline; coefficient (SE) | Interpretation |
| --- | --- | --- | --- |
| Added lines per active worker-month, Fig 6A/B p39 | 5,016.57; +1,494.39 (582.83) | 3,498.08; +420.10 (370.59) | Approximately +29.8% / +12.0%; assistant interval includes zero |
| Commits per active worker-month, Fig 6C/D | 22.58; +4.57 (1.12) | 14.84; +1.40 (0.64) | Approximately +20.2% / +9.4%; positive estimates with intervals above zero |
| Created PRs per active worker-month, Fig 6E/F | 5.34; +1.22 (0.29) | 3.78; +0.19 (0.17) | Approximately +22.8% / +5.0%; assistant interval includes zero |
| Resolved issues per active worker-month, Fig 7A/B p40 | 3.67; +0.12 (0.17) | 2.70; +0.09 (0.10) | Approximately +3.3% for both, with intervals spanning zero |
| Resolved epics per active worker-month, Fig 7C/D | 0.16; +0.01 (0.01) | 0.11; 0.00 (0.01) | Uncertain, coarsely rounded estimates; do not derive precise relative bounds |
| PR submission-to-merge **elapsed days**, Fig 11 p44 | 7.03; +3.45 (1.60) | 9.34; −0.38 (0.97) | Approximately +49.1% / −4.1%; only the agent estimate excludes zero |
| Share of PRs with a formal change request, Fig 12A/B p45 | 13.00%; +11.84 pp (1.01 pp) | 14.23%; +0.94 pp (0.55 pp) | Agent relative change approximately +91.1%; **not a measured defect-rate increase** |
| Review comments per PR, Fig 12C/D | 1.66; +0.58 (0.11) | 1.98; +0.05 (0.07) | Approximately +34.9% / +2.5%; comments are not labor-hours |
| Workers reviewing at least one PR/month, Fig 13C/D p46 | 29.42%; +4.14 pp (1.28 pp) | 21.07%; +1.76 pp (0.61 pp) | Approximately +14.1% / +8.4% relative; extensive participation, not FTE reassignment |

For agents' issue completion, a normal approximation from printed numbers gives
`0.12 ± 1.96 × 0.17 = [−0.2132, 0.4532]` issues per active worker-month, or about
**−5.8% to +12.4%** of baseline. This preserves both the small positive point
estimate and uncertainty. It does not establish zero output benefit. The authors'
approximately 12% upper bound applies to this issue estimate, not every output
measure or epic estimate.

The corresponding approximate intervals are **+7.0% to +52.6%** for agent lines
of code and **+0.31 to +6.59 elapsed days** for merge latency (about +4.5% to +93.7%).
These transformations use rounded published coefficients and a normal critical
value, holding the printed baseline fixed; baseline uncertainty and covariance
are unavailable. Significant coding results plus nonsignificant completion
results are **not a statistical test of their difference**. Comparing the
completion upper bound with the coding point estimate does not test equality
against the full coding interval. No literal fraction of code lost in a common
delivery funnel is calculated.

### Other results that constrain the interpretation

- **Employment (Figures 8–9, pp41–42):** agents' overall log-employment coefficient
  is +0.01 (0.02), and active-engineer log employment −0.04 (0.05). Assistants'
  overall coefficient is 0.00 (0.01); their engineer estimate +0.07 (0.03) has
  differential pre-trends. Junior/senior splits do not establish a broad job-loss
  mechanism. The authors' 13.8% engineering-decline bound is a log-point
  approximation: −0.138 log points corresponds to about −12.9% under exponentiation.
  Short-run selected-firm evidence cannot settle later or economy-wide employment.
- **Coder participation (Figure 13A/B):** agent +1.03 pp (1.24), baseline 43.12%;
  assistant +0.69 pp (0.70), baseline 38.31%. These are uncertain participation
  changes. Coders and reviewers may be the same people; the categories are not
  exclusive departments.
- **PR size (Appendix Figure 5, p60):** agent −67.99 (126.91) lines, baseline
  1,167.97; assistant +66.07 (100.90), baseline 1,167.17. Nonsignificance does not
  prove identical scope, complexity or quality.
- **Task-size checks (Appendix Figure 4, p59):** figure-specific LLM-label
  coefficients are agent +0.02 (0.04), assistant 0.00 (0.03); predicted-cycle-time
  coefficients are −0.02 (0.04) and +0.02 (0.03). The reporting and scale
  ambiguities below limit a strong composition-adjustment claim.
- **Time allocation (Figure 10, p43):** telemetry-imputed shares are coding 42.0%,
  review 18.6%, management 39.5%; survey shares 30.8%, 21.8%, 47.4%.
  The imputation assigns elapsed time since the preceding work signal, capped at
  two hours, to each event, then averages worker shares. Jira resolution counts
  as coding; PR reviews/merges as review. The survey asks 100 Prolific engineers
  about a typical week. These are descriptive allocation proxies, **not adoption
  effects on instrumented active review hours**.
- **AI review tools (Figure 14, p47):** near-80% firm take-up by March 2026;
  23.3% of comments attributed to AI and 10.8% of PRs with at least one AI comment.
  These descriptive measures are not a controlled evaluation of AI-review
  effectiveness. The review-comment treatment outcome is not clearly documented
  as excluding bots; do not relabel every comment as human effort.

## Reporting ambiguities, limitations and search

The following are recorded rather than silently resolved:

1. Main §3.2 (p18) reports **17** interviewees; Appendix B (p48) reports **21**.
   Interview observations can motivate mechanisms but are not a quantified
   prevalence estimate or a controlled ownership test.
2. Main p20 assigns −0.02/+0.02 to the LLM-size measure; Appendix Figure 4 assigns
   these to predicted cycle time and +0.02/0.00 to the LLM measure. Use the
   panel-specific values when needed and preserve the discrepancy.
3. Appendix F.2 (pp66–67) describes labels clipped to 0–3, while the LLM panels
   show baseline means 5.08/5.11 and Appendix Figure 3 labels the prediction in
   hours. The transformation is not explained. Do not invent a conversion or
   treat this as demonstrated equivalence of task size. The model is trained
   against GPT labels, not measured expert task-hours; Table 6's MSE 0.4105 and
   MAE 0.5019 concern agreement with those labels.
4. Main prose rounds assistant reviewer participation to 10%; the precise
   figure values imply about 8.4%. Use the figure values for arithmetic.

Other material limits: selected consenting customers, incomplete adoption signals,
firm rather than individual exposure, changing tools and concurrent organizational
changes, outcome-specific coverage, pre-period movements, follow-up limits,
endogenous active-worker denominators and no accessible raw-data replication.
The handling of PRs that never merge, censoring and the exact bot exclusions in
review outcomes are not adequately specified to reconstruct those estimands.
Jira text-based size estimates and elapsed cycle-time predictions do not supply
ground-truth functionality, complexity, value or quality adjustment.

A bounded 2026-10-22 search checked the canonical PDF, author pages/CV, title and
author searches with correction/critique/replication terms, and author-linked
Jellyfish write-ups. No newer author-linked edition, formal erratum or accessible
independent replication of this exact August analysis was established. The
September 2025 and January 2026 partner write-ups concern earlier work; neither
they nor cached January search text count as independent corroboration. This
search is not a systematic review of all AI development research. The
[impact report](../../governance/reviews/issue-87-2026-10-22-source-impact.md)
preserves the existing positive, null and conflicting evidence packet.

## Model and source-author interpretation

Sections 5 and Appendix G model code production and review with coding productivity,
an incoming bug probability, a review-detection function and firm optimization.
The model distinguishes more draft output from a change in draft quality. Under
its assumptions, fixed review labor can attenuate the output response; increased
bug probability can increase optimal review intensity. Reallocation or better
technology may relax the constraint. These are analytical comparative statics,
not an estimated full-SDLC production function, mediation analysis or tested remedy.

The authors interpret the activity/completion/review pattern as a review bottleneck
and the comment/change-request shifts as a bug-rate channel. Our review retains
the measured shifts without treating that channel as directly identified: the
paper also permits changing review standards, and it lacks direct code-quality
measurement. Its statement that the bottleneck persists despite AI review is
stronger than a causal effectiveness result supplied by the descriptive uptake
data. Continued human participation can coexist with effective assistance.

## Repository interpretation and comparison with NBER

**Approved treatment in #87, 2026-10-22:** this is material firm-level
evidence that larger coding-activity estimates can coexist with a much smaller,
uncertain tracked-completion estimate and a lengthening review path. It strengthens
the case for evaluating the SDLC as a coupled system. It does not measure a
universal loss of productivity or make every proposed downstream consequence true.

The comparison uses the already accepted **September 2026 P-2026-01 brief**,
[Writing Code vs. Shipping Code](2026-writing-code-vs-shipping-code.md), rather
than reopening #63 or using the uploaded May version as a second study.

| Comparison | Chen–Stratton, August | NBER P-2026-01, September |
| --- | --- | --- |
| Observation/exposure unit | Firm-month; first recorded firm tool adoption, with incomplete worker take-up | Selected individual public-GitHub tool-adopter cohorts; different subscription/telemetry/trace signals |
| Data/design | Jellyfish private organizational activity, January 2021–March 2026; staggered firm DiD | GitHub histories January 2020–May 2026 and Microsoft telemetry; matched historical controls, with async agent outcomes using interrupted time series |
| Normalization | Firm activity/completion divided by active workers | Weekly individual outcomes normalized to own pre-period means; outcome populations differ |
| Coding/output boundary | Added lines, commits, PRs versus resolved Jira issues/epics | Commits/repositories versus recently contributed-to repositories with a GitHub release |
| Main pattern | Agent coding gains, small positive uncertain completion estimates, increased review latency and process activity | Positive release gains alongside larger activity gains; no separate marginal async release estimate |
| Mechanism evidence | Direct review-process indicators; no causal active-hours/capacity or ownership measure | Complementarity model calibration, not measured review overload or ownership |
| User/economic boundary | No linked user outcome or lifecycle return | Separate marketplace series, including modest positive Android usage; no linked individual-to-user ROI chain |

The papers use different analytical data and designs; Jellyfish telemetry is not
presented as a reuse of NBER's panel. They still share parts of the tool/GitHub
ecosystem, and person/repository overlap cannot be quantified from the publications.
Do not add their participant counts or call them disjoint random samples. They
provide convergent bounded observations, not automatically a macro/micro proof
of the same causal mechanism. Chen–Stratton's own NBER citation (p74) is to May,
retrieved June 19; its Appendix Figure 2 is not a comparison to September.

The approved hypothesis treatment is H0-A/COD-1 **Provisional support** for the
observable activity/completion premise; H0-B gains review-process evidence while
its demand/capacity mechanism remains **Open**. REV-1 receives provisional support
for the agent-associated process pattern; its complete causal quality/ownership
proposition remains **Open**. REV-2 and INTG-1/2 remain **Open**. The full node
inventory and symmetric weakening/remedy tests appear in the impact report.

## What this source does not establish

It does not establish active human review hours increasing by 49%, code defects
nearly doubling, failed AI-review assistance, lost understanding/ownership,
industry-wide capacity saturation, burnout, persistent technical debt, higher
TCO, negative ROI or lost user benefit. It does not test the repository's proposed
controls. Those propositions need their own outcome evidence. Positive coding
effects, uncertain positive completion, assistant differences and the absence of
identified broad employment loss remain part of the finding.

## Known uses and repository integration audit

- **Accepted current uses:** `README.md`; `report/01_the_illusion.md`;
  `report/02_broken_mechanics.md`; `report/appendices/mechanism-hypotheses.md`;
  `REFERENCES.md`. The primary index is a navigation route. Actual-main acceptance
  of these uses is recorded in the final checkpoint above.
- **Audit owner:** primary agent `/root`; supporting analyst
  `/root/issue87_existing_evidence` inspected existing uses and all report/protocol
  layers; `/root/issue87_source_identity` assisted source acquisition and arithmetic.
- **Audit state:** Verified after completing/indexing the Reviewed brief, the
  In progress audit and accepted corrections. Original audit baseline was main
  `00d2b65c27d18b78d8f6cbe597a3a6dfe762409a`; accepted main is identified above.
- **Approval, original locators, interpretation limits and complete node outcomes:**
  [#87 impact report](../../governance/reviews/issue-87-2026-10-22-source-impact.md).
- **Occurrence trace and synchronization:**
  [#87 integration audit](../../governance/reviews/issue-87-2026-10-22-integration-audit.md).
- **Numbers:** figure transcription plus normal/relative transformations in the
  linked calculation record; no raw-data replication.
- **Protocol outcome:** No protocol change.
- **Last verified:** 2026-10-22. Report/register integration, all-use audit,
  synchronized state/current-use records, independent integration review and
  actual correction-main acceptance are complete. The newly material NBER
  comparison followed Flow D while retaining its September source/version and
  May/July history. Final metadata acceptance is recorded separately in the issue.

## Independent review

- Primary author: `/root`; source and context analysts named above are coauthors,
  not independent reviewers.
- Independent reviewer: `/root/issue87_independent_review`, who separately read the
  full pinned original, inspected key figures and recalculated core effects.
- Initial candidate assessment outcome: **Corrections required**, 2026-10-22.
  I87-01 identified imprecise deterioration/revision wording in the proposed report
  text; the proposal now names formal change requests/comments neutrally. The
  continuous-presence selection locator was also clarified to §2.2/p11.
- Corrected assessment/proposal: **Confirmed**, 2026-10-22, for brief SHA256
  `b15b7adf77560123a5d9b15a5c5fa6efc06f675fc804b4fc1153ba1e61e10a81`
  and the associated impact/numeric hashes recorded in the impact report. I87-01
  is resolved. This paragraph faithfully records that actual outcome; it does not
  expand its scope to substantive integration or maintainer approval.
- At that proposal checkpoint, source review was `Brief in progress` and
  integration was `Not started / —`. The approved implementation subsequently
  completed/indexed the brief and started the all-use integration audit.
- Independent integration outcome: **Confirmed**, 2026-10-22, by the same separate
  reviewer for commit `1bf92575b4804ef4834660fa24566a2e4692cfb8`, tree
  `82218a60766d19846aabac25c71fd7b1620bbea1`. The integration audit records its full
  scope, all-use trace and checks; no remaining material correction/disagreement.
  The Confirmed field records that actual review, not future merge, main acceptance
  or final verification.
