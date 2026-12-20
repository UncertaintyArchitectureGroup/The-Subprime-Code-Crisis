### Code — COD-1 and COD-2

**Boundary and comparison:** requirements/design become executable candidate behavior, implementation feedback and maintainable change. Compare assigned tasks with similar capability/risk under specified tool versions, including actual baseline assistance. Separate generation, acceptance, production and user-outcome windows; include discarded exploration and failed work.

| Intended function/outcome | Actual baseline | AI change or possible substitute and owner | Proposed observable and cost |
| --- | --- | --- | --- |
| Produce correct executable behavior and expose implementation realities | U for the local workflow; source-specific task outcomes remain bounded observations | Generation reduces or shifts author work; engineer and product/domain owner validate behavior and return discoveries upstream | Correct completion per assigned task, accepted/retained/discarded change and semantic errors; active work versus elapsed time |
| Develop implementation/debugging knowledge and make assumptions visible | U: writing code is not proof of retained understanding | Agent exploration/explanations may supply learning or displace practice; engineer/mentor owns demonstrable capability | Held-out explanation, diagnosis and modification success after a stated delay; assisted and independent performance; learning effort |
| Produce change another maintainer can understand, own and safely modify | U: actual maintainability and knowledge distribution unknown | Smaller/generated patches, tests or tools may substitute for manual narration; receiving maintainer owns the handoff | Recipient comprehension/change tasks, rejection/rework and dependence on producer/tool; handoff/review burden |
| Feed feasibility, defects and unused work back to selection/design | U: actual feedback and reuse of exploration unknown | Cheap variants can improve exploration; technical/product owners decide retain, revise or stop | Useful learning and later avoided work per experiment; total effort for both successful and abandoned paths |

<!-- include: COD-1/statement.md -->

<!-- include: COD-2/statement.md -->

**Critical outcomes and decision:** technical and product owners set behavior, security and maintainability floors and accept explicit speed/learning tradeoffs. Coding time and preserved engineering capability are distinct outcomes; neither alone proves user benefit or ROI.

**Starting #86 verdict, 2026-10-22:** COD-1 **Provisional support**, limited to the bounded activity-to-release attenuation in [the September NBER evidence](#e-nber); correct useful change, ownership and causal explanation remain incompletely measured. COD-2 **Open**, with no direct assessed comparison of this intervention. [Peng](#e-peng), [METR task productivity](#e-metr-productivity) and [its update](#e-metr-update) retain their positive/negative or uncertain local results and context differences; this verdict is not an overall negative productivity judgment.

**Assessment after #87, 2026-10-22:** COD-1 remains **Provisional support**, now also
covering [Chen–Stratton's distinct coding/tracked-completion observations](#e-chen-stratton).
Correct useful change and retained knowledge remain incompletely measured, and
uncertain positive completion is preserved. COD-2 remains **Open**. Next owner:
[#92](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/92),
with #4 for skill formation.

**Coverage after #4, 2026-10-22:** [Shen–Tamkin](#e-shen-tamkin) adds an immediate
individual-learning measure alongside task completion and an inconclusive mean
time comparison. This informs Code's learning function; it does not measure the
candidate-to-useful-delivery relationship or test task selection and constrained
change size. COD-1 retains its existing **Provisional support**; COD-2 remains
**Open**. Durable understanding and maintainable team handoff remain separate
gaps. #92 continues to own the full Code-node assessment.

**Assessment after #146 (C1), 2026-11-29:** COD-1 retains **Provisional support**;
COD-2 remains **Open**. The assessment uses only sources that were `Verified` in the
[Source Registry](../../evidence/SOURCES.md) on this date, including the phase 1
intake (#153), before the #146 per-cluster Flow D reset (the registry shows each
source's current state); each linked brief owns the figures below. The
[implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md)
lists every source considered and why it was included or left out.

*COD-1.* Two independent observational families carry the support. NBER's
selected public-GitHub cohorts show commits rising far more than releases
(headline about +240% versus +30%), with positive releases. Chen–Stratton's
Jellyfish firm telemetry, in the reviewed 4 August 2026 edition, shows about
+23% PRs per active worker-month with agent adoption against an uncertain +3%
resolved-issue estimate (about −6% to +12%); that edition is superseded by a
19 November 2026 edition, not yet reviewed, with different estimates, pending
Flow C re-review ([edition note](#e-chen-stratton)).
Faros's vendor telemetry adds a third, weak and descriptive family: within-team
gains (+98% merged PRs) with no significant company-level correlation for
throughput, DORA metrics or quality KPIs. The verdict is not raised. Neither
moderate family measures correct, accepted useful change: releases of recently
contributed-to repositories and resolved Jira issues are later-stage output
proxies, NBER's outcome populations differ, and Chen–Stratton supplies no formal
test of the difference. Against the claim at an acceptance boundary, He et al.'s
enterprise panel finds the adoption coefficient nearly unchanged when re-estimated
on merged PRs (+0.347 versus +0.354, with the merge rate drifting from 91% to 85%);
correctness was not measured there and the merge gate itself changed as automated
review grew. The task experiments — Peng; METR's 2025 trial and its 2026 update;
Chen et al.; Balepur et al.; Shen–Tamkin; Bergh et al.; Gardella et al.;
Kazemitabaar et al. — report favourable, adverse or uncertain local results on
task time, correctness or learning. None compares candidate activity with accepted
change, so they cannot distinguish COD-1; they stay visible as local evidence, not
as an overall productivity verdict. Stray et al. find no significant commit change
at NAV, an absent trigger rather than a test. He et al.'s Cursor panel, Agarwal
et al. (one author family with the enterprise study) and Xu et al. report activity,
rework or static-structure proxies without an accepted-change endpoint. DORA 2025
associates adoption with higher self-reported throughput and code quality and with
higher instability; it has no activity-to-accepted-change contrast. Rivals: ALT-3
(scope, experimentation, counting) and ALT-5 (selection, calendar) remain live for
every supporting row; ALT-1/2 fit where merged or released counts keep pace. A
comparison of candidate activity with an independently assessed correct and
accepted change measure in two independent settings would test the claim directly;
proportional gains at comparable quality would weaken it there.

*COD-2.* No `Verified` source evaluates task selection or a constrained change-size
intervention against actual practice. Average PR size rose with adoption in Faros
(+154%) and median PR size in He et al.'s enterprise panel (35 to 61 lines): this
describes exposure, not the remedy. Armesto and Kolb's agentic configurations
all have more granular backlogs than the traditional baseline (5,850 versus 3,200
tasks), yet only the later ones (V3, V4) coincide with lower validation issue
load, while V1 (tool-centric agent use) and V2 (CLI-orchestrated pipelines) had higher load; the versions are
cumulative, retrospective and vendor-authored, not ablations. DORA 2025 names small batches as a moderator, with its capabilities
chapter unread. Descriptive adoption is not counted as an evaluation. Next owner:
[#92](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/92)
under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146).

**Assessment after #158, 2026-11-29:** COD-1 and COD-2 and their matrix rows are
retained unchanged. COD-1 is not reassessed against Chen–Stratton's 19 November
2026 edition: that edition could not be read beyond page 32, so its estimates
were not re-reviewed (see the
[#158 record](../../governance/reviews/issue-158-2026-11-29-implementation.md)).
The Chen–Stratton row still describes the 4 August 2026 edition, superseded and
pending Flow C re-review.

**Assessment after #158 (part 2), 2026-11-29:** COD-1 retains **Provisional
support**; COD-2 remains **Open**; every matrix row is retained. Chen–Stratton is
now assessed against its 19 November 2026 edition (maintainer-supplied text
extract; see [E-CHEN-STRATTON](#e-chen-stratton)). Twelve months after agent
adoption, PRs opened rise about 36% and commits about 36% per active
worker-month, while resolved Jira issues rise a marginally insignificant 13.7%
(approximate interval −3% to +31%) and PRs merged rise less than PRs opened;
the pooled post-adoption coefficients give about +16% PRs against +6%
issues. Jira bug reports show no significant change. The row stays `Supports` /
`Moderate`: the contrast still compares activity with a later-stage completion
proxy, not correct accepted useful change; the edition supplies no test of the
difference (the month-12 issue upper bound lies inside the PR interval); the text
states a pre-trend result only for added lines (in the plots, inspected in the
PDF on 2026-11-30, PRs opened are flat before adoption, while resolved issues
drift upward from about −0.15 to near zero with every interval including zero,
so, in the brief's linear-extension illustration (not a test or an authors' result), a continued drift would account for much of the month-12 issue estimate);
and the estimand changed from pooled to
month-12 coefficients. The reasons the verdict was not raised after #146 (no
family measures correct accepted change; NBER's outcome populations differ;
ALT-3 and ALT-5 remain live) are not affected by the new edition, so no change
is proposed. The source's state stays `Needs re-review` in this change because
its registry identity changed ([#158 part 2 record](../../governance/reviews/issue-158-2026-11-29-part-2-implementation.md)).

**Update after the #158 Chen–Stratton final verification, 2026-11-30:** the
maintainer supplied the 19 November PDF, and its event-study plots were read
(pre-period wording above updated; readings in the
[brief](../../evidence/primary/2026-chen-stratton-firm-production.md#research-question-design-and-identification)).
For COD-1 they do not weaken the row: PRs opened are flat before adoption,
while commits and resolved issues drift upward within their intervals, which
would shrink the completion estimate more than the PR estimate. COD-1 keeps
**Provisional support** and the row stays `Supports` / `Moderate` (superseded:
`Weak` under the E3 cap, 2026-12-16, see below). P-2026-04 is
proposed `Reviewed brief` / `Verified` / 2026-11-30 in that change
([record](../../governance/reviews/issue-158-2026-11-30-chen-stratton-final-implementation.md)).

**Method fields, #163 Phase 2b, 2026-11-30.** These restate the card in the
fields of the [evaluation method](../../governance/hypothesis-evaluation.md#mechanism-test-type-and-system-links).
They change no verdict and no matrix row. Certainty grades the existing verdict
([direction and certainty](../../governance/hypothesis-evaluation.md#direction-and-certainty)).

*COD-1.*

- Context: teams adopting AI coding assistants or agents, in settings like the
  observed public-GitHub cohorts and firms. Not expected where merged or
  released counts keep pace with activity (ALT-1, ALT-2).
- Mechanism (hypothesised; activity growth alone identifies no harmful
  mechanism): generation lowers the cost of candidate change faster than the
  capacity to accept, release or complete that change grows.
- Outcome: growth in correct, accepted useful change relative to growth in
  candidate coding activity, per assigned task or per active worker-month. The
  registered evidence measures only later-stage proxies: releases, resolved
  issues and merged PRs.
- Test type: straw in the wind. The supporting rows compare activity with
  later-stage proxies in non-randomised designs, and ALT-3 and ALT-5 remain
  live. The comparison named above, candidate activity against an independently
  assessed correct and accepted change measure in two independent settings,
  would test the claim directly.
- Certainty: starts at `Moderate`, because Chen–Stratton's staggered adoption is
  a quasi-experimental design in the
  [rubric's design classes](../../governance/hypothesis-evaluation.md#source-strength-rubric)
  (the card's "observational" means non-randomised). It is lowered two levels
  to `Very low`: one for indirectness (no family measures correct accepted
  change) and one for risk of bias (selection into adoption; ALT-5 remains live
  for every supporting row). The upward pre-period drift in resolved issues
  biases against the claim, as the card notes, and lowers nothing. The flag is
  `no`: the verdict was not raised to the triangulated verdict, for the reasons
  above.
- System links: upstream, Design and Requirements decide which work is
  generated; downstream, more candidate changes reach Review (REV-1), and in
  the descriptive Faros and He et al. series they are larger. That they then
  reach Test (TST-1) is inferred. If only Code speeds up, the constraint is expected to move
  to Review or a later acceptance stage; this is inferred, because REV-1's
  demand/capacity mechanism is Open. See the [system model](#system-model).

*COD-2.*

- Context: teams that can choose which tasks receive AI generation and can cap
  change size. Not expected where work cannot be split, or where coordinating
  many small changes costs more than it saves.
- Mechanism: suitable tasks and smaller changes lower verification and rework
  effort per useful change.
- Outcome: correct useful completions per total generation and verification
  effort, counting rejected and failed tasks.
- Test type: none available. No `Verified` source evaluates the intervention
  against actual practice; rising PR size in Faros and He et al. describes
  exposure. Routing: primary data or a new published study comparing a
  predefined task-selection and change-size policy with actual practice. No
  further public search is planned without a known source that evaluates the
  intervention.
- System links: smaller items reach Review (REV-1, REV-2) and their number may
  rise; more items may add Integration coordination cost. If only Code changes,
  review effort per item may fall while the review queue count rises
  (inferred).

**E3 cap for Chen–Stratton, maintainer decision of 2026-12-16.** The maintainer
decided that the E3 cap on vendor data covers Chen–Stratton (P-2026-04), whose
data are Jellyfish customer telemetry supplied under a data partnership. Its
`Supports` row in the matrix below is therefore `Weak`, not `Moderate`. Two blind
raters on different models (E6) both rated it `Weak`
([rating record](../../governance/reviews/issue-181-2026-12-16-strength-rating.md)).
The certainty start follows study design and is unchanged. Certainty stays
`Very low`, and the derived verdict stays **Provisional support**. Earlier dated
paragraphs of this node that call this row or the Chen–Stratton family
`Moderate` are history.

**Blind re-rating from the checklists, 2026-12-20 (#208, AC-7).** Every row of
the matrix below was rated again by blind raters on different models (E6),
from the briefs' source strength checklists ([rating record](../../governance/reviews/issue-208-2026-12-20-c1-strength-rating.md)).
The first two raters (claude-sonnet-5-5 and claude-opus-5-5) agreed on every row. Rater B's model authored C1 rows, so a third rater on claude-haiku-5-5 rated every row too, and the pair that meets E6's non-author condition (the first and the third) agrees on every row of this matrix except Balepur et al. (P-2026-14), which the third rater gave `Weak` on the initial-task reading; the independent reviewer's resolution below stands. Six rows change. The NBER row
(P-2026-01) is now `Weak`, not `Moderate`: its GitHub activity estimates carry
two major concerns in the checklist (selection, conflict of interest), and
commits against releases is a neighbouring measure for this part. Five
`Cannot distinguish` rows are now `Moderate`, not `Weak`: Agarwal et al.
(P-2026-02), METR's 2025 trial (P-2025-01), Chen et al. (P-2025-13), Gardella
et al. (P-2026-10) and Balepur et al. (P-2026-14) are randomised or
quasi-experimental results with no major concern and reported uncertainty,
which the rubric rates `Moderate` with indirect fit. For Balepur et al. both
raters gave `Moderate` on the condition that the row relies on the extension
result, the only one with a recorded standard error (total effect 0.038, SE
0.103); the independent reviewer took that reading on 2026-12-20, because the
brief's own COD-1 entry names that result and the initial-task and
comprehension results carry no recorded interval. A `Cannot distinguish` row
counts for no verdict, so these five change nothing but the cell. Every
supporting row is now `Weak`. `Supports` rows count at any strength (E1), so
the derived verdict stays **Provisional support** at `Very low`; the certainty
start follows study design and is unchanged. Earlier dated paragraphs of this
node that call the NBER row or family `Moderate` are history.

<!-- include: COD-1/matrix-correct-accepted-useful-change.md -->

**Narrowed COD-1, maintainer decision of 2026-12-12.** The maintainer chose to
narrow hypotheses to what the registered evidence can test
([#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)).
The original COD-1 and its matrix above are kept unchanged. The narrowed part
drops the claim about *correct, useful* change, which no registered family
measures:

*COD-1 (activity versus delivery output):* in the observed settings, after AI
coding-assistant or agent adoption, measured coding activity (commits, PRs
opened) grows more than measured later-stage delivery output (repository
releases, resolved tracked issues). It makes no claim about the quality or
usefulness of the change, about the cause of the gap (ALT-3 scope,
experimentation and counting stay open explanations of it), or about the merge
step.

- Two independent families measure both sides. NBER's public-GitHub cohorts
  show commits rising far more than releases (pooled synchronous tools,
  weeks 21–30: +153.2% against +19.8%, with releases positive; the commit
  estimate falls to 97.2% without activity-span restrictions and to 85.5% with
  contemporaneous controls). Chen–Stratton's firm telemetry (19 November 2026
  edition) shows PRs opened and commits up about 36% per active worker-month at
  month 12 against a marginally insignificant +13.7% in resolved Jira issues
  (pooled: about +16% PRs against +6% issues).
- Limits: NBER's activity and release samples differ; on the common
  six-outcome sample the gap persists (commits +103.0%, PRs +112.4%, releases
  +35.0%, SE 6.1). Chen–Stratton gives no
  formal test of the difference, and its issue interval (about −3% to +31%)
  overlaps its PR interval. Its resolved-issue pre-period drifts upward, a
  bias against the claim; its commits also drift upward before adoption (about
  +0.19 a month), a bias toward the claim on that measure, while PRs opened are
  flat. Selection into adoption and calendar effects (ALT-5) remain, so the
  claim is an association after adoption, not a causal estimate.
- Faros's vendor telemetry (+98% merged PRs against +21% completed tasks
  within teams, no significant company-level correlation) measures activity as
  merged PRs, outside this part's definition, so its row is `Cannot
  distinguish`. He et al.'s enterprise panel (P-2026-12) finds merged PRs
  growing in step with authored PRs; merging is an acceptance step, not a
  release or completion output, so its row is `Cannot distinguish` too. It
  bounds the claim: the gap is not observed at the merge step there. DORA 2025
  associates adoption with higher self-reported throughput without an activity
  measure (`Cannot distinguish`).
- Certainty starts at `Moderate` (Chen–Stratton's staggered
  difference-in-differences; NBER is a matched event study) and is lowered two levels to `Very low`: one for risk of
  bias (selection; ALT-5) and one for imprecision (Chen–Stratton reports no
  interval for the difference, and its intervals overlap). Indirectness is not
  named, because the narrowed outcome is the one measured.
- Verdict: **Provisional support**. Two independence families have `Supports`
  rows, but the Chen–Stratton row derives `Weak` under the
  [source strength rubric](../../governance/hypothesis-evaluation.md#source-strength-rubric)
  (marks below), so the convergence rests on one `Moderate` row and one `Weak`
  row and the triangulation assessment is not met. The maintainer decided on
  2026-12-12, before the derivation, that a `Weak` Chen–Stratton row keeps this
  part at provisional support. The verdict stands only if independent review
  is `Confirmed`.
- Row strength, derived from the rubric on 2026-12-12 from the reviewed briefs.
  The briefs carry no `Source strength` section yet, so the marks for study
  items 2–7 are recorded here, beside the rows; no brief is changed. Marks:
  N = `No concern`, m = `Minor concern`, M = `Major concern`. Transparency is
  marked the same way in every row: public inputs with code or labels not
  stated in the brief are `m`; proprietary data without access is `M`.

  | Source | Design | Selection | Confounding | Measurement | Precision | Conflict of interest | Transparency | Fit to this part | Derived |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | P-2026-01 | Observational with controls: matched event study, controls one calendar year earlier | M: adoption and trace selection; release sample far smaller than commit sample | m: calendar shocks; sign holds with contemporaneous controls, size falls | m: a release is a repository with a GitHub release that week, not a verified deployment | N: standard errors reported | m: authors' earlier Microsoft roles; Microsoft supplied usage signals | m: public GitHub histories and full appendices; usage signals not public | Direct | Moderate (one major concern) |
  | P-2026-04 | Quasi-experimental: staggered difference-in-differences | M: consenting Jellyfish customers; adoption timing follows firm size | m: pre-trend test stated for added lines only; PRs opened flat, commits and resolved issues drift upward | m: resolved Jira issues per active worker-month; endogenous denominator | m: standard errors reported; issue interval wide (about −3% to +31%); outcome sample sizes not reported | m: data partner sells engineering analytics | M: proprietary data, no raw-data access | Direct, but the source gives no test of the PR-against-issue difference | Weak (two major concerns) |
  | P-2025-11 | Grey literature: vendor telemetry, comparison without a stated design | — | — | — | — | — | — | Indirect: activity is merged PRs | Weak (grey items: objectivity M, the vendor sells the analytics; own sources not cited M; method stated m, full report unread) |
  | P-2026-12 | Quasi-experimental: staggered difference-in-differences, one firm | m: one AI-forward firm; 451 adopters, 113 never-adopters | M: company-wide "2×" mandate during adoption | m | N | m | m: code public, data proprietary | Indirect: no release or completion outcome | Weak (neighbouring outcome) |
  | P-2025-10 | Survey, cross-sectional | M: self-selected respondents | M | M: self-reported throughput | m: credible intervals reported | m: Google sells AI coding tools | M: methodology chapter unread | Indirect: no activity measure | Weak (survey design) |

**Blind re-rating from the checklists, 2026-12-20 (#208, AC-7).** The marks
table above is history: the briefs now carry source strength checklists, and
blind raters on different models rated every row of the matrix below from
them ([rating record](../../governance/reviews/issue-208-2026-12-20-c1-strength-rating.md)).
They agreed on every row. One row changes: the NBER row (P-2026-01) is now
`Weak`, not `Moderate`. Its fit is direct, but its GitHub activity estimates
carry two major concerns in the checklist (selection, and conflict of interest,
marked `Major concern` under the #208 rule; the table above has it at minor),
and the rubric allows `Moderate` at most one. Both supporting rows are now
`Weak`. `Supports` rows count at any strength (E1), so the derived verdict
stays **Provisional support** at `Very low`. The sentence 'the convergence
rests on one `Moderate` row and one `Weak` row' in the verdict bullet of the
2026-12-12 section above is history: both supporting rows are now `Weak`.

<!-- include: COD-1/matrix-activity-versus-delivery-output.md -->

<!-- include: COD-2/matrix-main.md -->

**Verdicts by function (Code)**

| Function | Verdict | Matrix label |
| --- | --- | --- |
| Produce correct executable behavior and expose implementation realities | Provisional support for activity growing more than release or completion output (narrowed, 2026-12-12); Provisional support for the original COD-1, for the bounded attenuation only; correctness is not measured | COD-1 (activity versus delivery output); COD-1 (correct accepted useful change) |
| Develop implementation and debugging knowledge | Open; Shen–Tamkin informs it, and HUM-1 owns the capability question | — (no Code hypothesis) |
| Produce change another maintainer can understand, own and safely modify | Open | — (no Code hypothesis; HUM-1 and DEBT-1 are related) |
| Feed feasibility, defects and unused work back to selection and design | Open | — (no Code hypothesis) |

**Detection metrics (Code).** COD-1 (correct accepted useful change) has
`Provisional support` only for a bounded attenuation, and COD-1 (activity
versus delivery output) covers activity against later-stage output only, so
these are framed as "measure this to find out".

| Metric | Exact definition and unit | Data source | Problem signal (direction) | Leading or lagging | Minimum window | Gaming risk |
| --- | --- | --- | --- | --- | --- | --- |
| Accepted-change ratio | PRs merged ÷ PRs opened, per team per month | Git/PR | Falls as activity grows | Leading | Two release cycles | Splitting or auto-merging trivial changes |
| Activity-to-completion gap | Growth in PRs opened per active developer minus growth in resolved tracker issues per active developer, same period | Git/PR, tracker | Gap widens | Lagging | One quarter, with a pre-adoption baseline | Splitting issues; closing issues without resolving them |
| Discarded-change share | (PRs closed unmerged + reverted commits) ÷ PRs opened | Git/PR | Rises | Leading | 8 weeks | Abandoning branches before opening a PR |
| Handoff check | Share of sampled merged changes that a second engineer can explain and modify within a stated time, without the producer or the assistant | Structured exercise or survey | Falls | Lagging | Quarterly sample | Choosing easy samples |

**Intervention candidates (Code)**

| Intervention | Function supplied | Evidence grade | Target metric and direction | Cost and preconditions | Protocol layer | Experiment (baseline, comparison, duration, stop rule) |
| --- | --- | --- | --- | --- | --- | --- |
| Task selection and change-size limits (COD-2) | Correct useful change per total effort | Proposed (COD-2 is Open) | Accepted-change ratio up; discarded-change share down | Upkeep of the eligibility rule; possible fragmentation; tasks must be splittable and a baseline measured | Protocol 2 | Baseline: 8 weeks of current practice; comparison: the predefined policy on eligible tasks, keeping rejected tasks in the count; 8 weeks; stop if the accepted-change ratio does not rise or coordination cost erases the gain |
| Handoff check on sampled changes | Maintainable change and shared ownership | Proposed | Handoff check up | Reviewer time for the sample | Protocol 2 | Baseline: one quarterly sample; comparison: the next quarter with the check in place; stop if no change after two quarters |
