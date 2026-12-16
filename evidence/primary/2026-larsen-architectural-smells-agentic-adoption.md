+++
source_ids = ["P-2026-28"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Larsen and Moghaddam: architectural smells after agentic tool adoption in 151 Java repositories

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2606.13298 lists v1 (11 June 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 9

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K40, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of the
[independent review](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-9-review-1.md).
See the
[batch 9 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-9-implementation.md).

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).

## Citation, version and access

Oliver Aleksander Larsen and Mahyar T. Moghaddam (SDU Software Engineering,
University of Southern Denmark). *Mining Architectural Quality Under Agentic
AI Adoption: A Causal Study of Java Repositories*.
[arXiv:2606.13298v1](https://arxiv.org/abs/2606.13298v1), 11 June 2026, the
only version listed on 2026-12-15. The first page states that the manuscript
"has been accepted for presentation at the 52nd Euromicro Conference on
Software Engineering and Advanced Applications (SEAA) 2026" and for the
Springer LNCS proceedings, and that this is the authors' accepted manuscript.
The proceedings version was not searched for or read.

Dependence note. The paper says it follows the mining design of He et al.
(registered here as P-2025-12) "one abstraction level higher", and cites
Agarwal et al. (P-2026-02). The authors and the outcome (Arcan architectural
smells) differ from both. The repository sample was drawn for this study
(Java only, with its own detection patterns); the paper does not report
whether any repositories overlap with the earlier samples. The two earlier
papers are cited; their data are not re-used. The paper also cites the Stack
Overflow 2024 survey (P-2024-01) for background ("AI tools are now used by
63.2% of professional developers", §2.1).

**P-2026-28; primary empirical research; staggered difference-in-differences
with matched controls on a repository-month panel.** Reviewed object: arXiv
**v1**. Read on 2026-12-15: the abstract page and the v1 PDF (16 pages),
downloaded with `curl` and converted with `pdftotext` in both modes. Read in
full: sections 1 to 7, Tables 1 and 2, the captions and printed numbers of
Figures 1 to 4, and Data Availability. The reference list was read. The
replication package was not opened.

## Research question, design and population

Questions (§1): whether adoption of agentic AI coding tools affects
architectural smell density (RQ1), which smell types change most (RQ2), how
the effect evolves (RQ3), and whether it comes from smell counts, code
volume or both (RQ4).

- **Treatment (§3.2).** The first detectable sign of an agentic tool in a
  repository: a tool configuration file (Cursor, Copilot, Claude Code, Aider,
  Codex) or a matching `Co-Authored-By` commit trailer. It marks adoption by
  a repository, not how much code agents wrote. Autocomplete use leaves no
  such sign.
- **Sample (§3.2, §3.3).** From 204 treatment candidates, 90 meet the
  inclusion criteria (Java, size, activity, six months before and three
  after adoption) and are matched one to one with 90 of 580 Java
  repositories without markers. After repositories without resolvable
  commits or successful analysis are dropped, "the final panel of 1,811
  observations across 151 repositories (74 treatment, 77 control)" remains.
- **Window.** Thirteen months per repository: six before adoption, the
  adoption month and six after.
- **Outcome.** Architectural smells detected by Arcan (cyclic dependency,
  unstable dependency, hub-like dependency, god component) per thousand
  lines of code (ASD), log-transformed; also raw smell counts, lines of code,
  package count and three coupling metrics.
- **Estimation (§3.4).** Borusyak imputation as primary estimator, with
  repository and month fixed effects and standard errors clustered by
  repository; a Sun and Abraham estimator and an event study as checks.
- **Not measured.** Later change or maintenance effort, defects, review,
  ownership, design intent, and the share of code written by agents.

## Directly observed findings

- **Smell density falls after adoption (favourable in appearance).** Locator:
  §4.2 and Table 1. Quote: "The Borusyak imputation estimator yields β̂ =
  −0.070 (SE = 0.024, 95% CI [−0.117, −0.023], p = 0.004), corresponding to
  6.7% lower ASD in repositories with observable agentic AI adoption." The
  second estimator gives −6.6%.
- **Smell counts show no significant change, with a wide interval (null; not
  equivalence).** Locator: §4.5 and Table 2. Quote: "Raw smell counts are
  unchanged (+1.1%, p = 0.82) while code volume grows significantly faster in
  adopters than controls (+12.8%, p = 0.003)." Table 2: raw smell count
  0.0108, 95% CI [-0.0845, 0.1061]; LOC growth 0.1201 [0.0415, 0.1986];
  smells per package -0.0318 [-0.0653, 0.0018], p = 0.0636.
- **One smell type rises in count without surviving correction (adverse,
  unconfirmed).** Locator: §4.5. Quote: "UD shows a suggestive increase
  (+5.8%, raw p = 0.032; Holm-adjusted p = 0.128), the strongest per-type
  signal though non-significant after multiplicity correction." For the
  other three types the paper reports "no significant absolute changes (all
  p > 0.25)".
- **Coupling metrics and package count.** Locator: §4.5. Quote: "Coupling
  metrics (Ce, I, D) are similarly stable (all p > 0.05). Package count also
  grows (+9.7%, p = 0.032)". No estimates or intervals are given for the
  coupling metrics.
- **Density by smell type.** Locator: §4.3. Quote: "Hub-like dependency
  density decreases by 5.0% (p = 0.001; Holm-adjusted p = 0.003), the only
  type surviving multiplicity correction."
- **The density gap is still widening at six months.** Locator: §4.4. Quote:
  "The effect is still expanding at h = 6, so longer post-adoption windows
  are needed to see whether smell counts eventually grow in step with LOC and
  the density gap closes."
- **No divergence before adoption.** Locator: §4.4. The Wald test on the five
  pre-adoption coefficients gives "χ2 = 1.64, df = 5, p = 0.896". The authors
  add that this "cannot exclude smooth pre-treatment effects absorbed by
  repository fixed effects" (§6).
- **Attrition differs between groups and limits the density result.** Locator:
  §6. Quote: "Differential attrition is the most serious concern." Of the
  matched 90 and 90, 16 treatment and 13 control repositories were lost, 24
  of them in the Arcan analysis, "concentrated among the largest projects".
  Lee bounds are −9.9% and −2.3%, and "Under worst-case attrition, the effect
  cannot be distinguished from null."
- **Other sensitivity results.** Locator: §4.7, §6 and Table 2. Placebo at a
  fake adoption date: null (p = 0.427). Wild cluster bootstrap: −6.0% (p =
  0.010). Stale observations: "19.3% of consecutive month-pairs share
  identical commits"; excluding repositories with three or more such months
  (N = 94) gives -0.0413 [-0.1078, 0.0252], p = 0.2234. Package-level smells
  alone: −3.0%, p = 0.074. Control contamination: "8/90 matched controls
  (8.9%) showed AI markers during their study windows".
- **By tool (exploratory).** Locator: §4.6. Claude Code −5.1%, Copilot −4.0%,
  Cursor −13.5%; the authors write that "the larger Cursor effect is a
  hypothesis for replication, not a finding."

## Derived calculations

Recomputed by script. Sample: 90 − 16 = 74 treatment; 90 − 5 − 8 = 77
control; 29 / 180 = 16.1%; 16 / 90 = 17.8% and 13 / 90 = 14.4%; 1,811 / 2,241
= 80.8%; 1,811 / 151 = 12.0 of 13 possible snapshots per retained
repository. Tool counts: 52 + 21 + 16 + 1 = 90 matched and 44 + 14 + 15 + 1 =
74 retained.

Effects from coefficients, 100 × (exp(β) − 1): −0.0698 gives −6.7%; 0.1201
gives +12.8%; 0.0108 gives +1.1%. The interval for the raw smell count,
[-0.0845, 0.1061], corresponds to −8.1% to +11.2%; for lines of code,
[0.0415, 0.1986], to +4.2% to +22.0%. The paper prints the intervals as
coefficients only.

The three main coefficients do not add up as a ratio would: 0.0108 − 0.1201
= −0.109, against −0.070 for density under log(x + 1) and −0.139 under the
strict-log specification "on positive observations". The paper explains that
log(x + 1) only approximates the ratio identity; the strict-log model is
estimated on a different set of observations, whose size is not given.

Contamination correction: −6.7 / (1 − 0.089) = −7.4, as printed.

## Source-author interpretation

Abstract (verbatim): "the resulting 6.7% ASD decline (p = 0.004) is
therefore a denominator effect rather than an architectural improvement."

Conclusion (verbatim): "We find no evidence that the observed agentic AI
tools degrade software architecture in established projects over a six-month
window, though under worst-case attrition the confidence interval includes
zero."

§5.3: "These findings do not support escalating architectural safeguards in
response to agentic AI adoption in the short term", with three monitoring
practices, among them to "treat 6-month windows as preliminary". §5.1
offers, as "a candidate, untested reconciliation" with He et al., that "AI
tools may write more complex code within modules while respecting
between-module boundaries."

The title and abstract call the study causal. The authors' own threats
section names what that rests on: parallel trends, no unobserved
time-varying change, and that "the treatment may capture a modernization
bundle".

## Repository interpretation

In established open-source Java projects, in the six months after a
repository first showed signs of agentic tool use, code and package count
grew faster than in matched repositories (a difference-in-differences
estimate under the assumptions the authors state in §6), with no detectable
change in the number of architectural smells or in three coupling metrics. Smells per line
therefore fell. The authors read the fall as arithmetic, not improvement,
and this brief follows them.

For this repository the result of interest is the count, not the density.
It is a null with an interval from about 8% fewer to about 11% more smells,
so it does not show that smells stay level. An increase of +30%, the size
this paper cites from He et al. for a different measure (code-level
static-analysis warnings, §2.3) in a different sample, lies well outside the
interval; that figure is a reference size, not a like-for-like comparison.
The closer yardstick is this paper's own code growth (+12.8%), and whether
smells kept pace with code is what the density estimate tests (−6.7%), which
under worst-case attrition cannot be distinguished from zero (§6). One smell
type (unstable dependency)
rose in count by 5.8% before correction for four tests and not after it.

Three limits bear on how far the null reaches. Repositories were lost
unevenly, and the losses in the Arcan analysis were, in the authors' words,
"concentrated among the largest projects". The window is six
months and the authors themselves ask for twelve or more. And the treatment
is the appearance of a configuration file or commit trailer: how much of the
added code agents wrote is unknown, and 8 of the 90 matched controls showed
the same markers.

Arcan smells are a structural proxy. The paper says erosion itself "requires
comparison against an intended architecture", which it does not have, and
that its measure "does not capture design intent, conformance, or semantic
violations". Later change effort is not observed at all.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| DES-1 | Cannot distinguish (indirect; weak) | The card's chain runs from faster local implementation through expanded coupling or dependencies to higher later change effort, and asks for output and structural exposure to be measured separately from effort. The source measures the first two: output grows (+12.8% lines, +9.7% packages) and structural exposure, as Arcan smell counts and coupling metrics, shows no significant change (smell count +1.1%, interval −8.1% to +11.2%). That is against a large early structural effect, not evidence of none; later effort, assessment and ownership are not measured; the window is six months; and the losses in analysis were concentrated among the largest projects. The register's "May weaken DES-1 at the architectural-smell level" is not adopted as a direction. The card itself says "Static complexity alone measures neither human load nor money-valued debt". |
| ALT-1 | Cannot distinguish (indirect; weak) | Adequate existing capability would predict growth without structural decay. The counts are compatible with that and, given the interval and the limits above, do not establish it. |
| ALT-3 | Context | Broader work or added functionality (ALT-3; DES-1 also lists "purposeful added functionality" among its alternatives) is one reading of faster code growth without more smells; what the added code does is not examined. |
| ALT-5 | Context | Adopters are a purposive subset of mature Java projects; the authors name a possible "modernization bundle" and survivorship; effects may differ in new projects, which the authors propose to study. |
| DEBT-1 | Context | Smell counts are static structure. No persistence beyond six months, cost or effort is measured. |

**Source hypothesis comparison.** DES-1 predicts that faster implementation
expands coupling and then raises later effort; ALT-1 predicts that existing
capability absorbs the growth. The source observes growth without a
detectable rise in architectural smells over six months. That is the pattern
ALT-1 predicts for the structural link, but the estimate is a null whose
interval admits an increase of up to about 11%, the effort endpoint of DES-1
is not measured, and DES-1 does not say how soon structure should change.
The source therefore narrows the size of any early structural effect without
deciding between the two.

## Source strength

- Source kind: study (accepted conference paper according to the manuscript;
  the reviewed object is the authors' accepted manuscript on arXiv).
- Design (studies): quasi-experimental comparison. Staggered
  difference-in-differences with matched controls, repository and month
  fixed effects, an event study and a placebo test.
- Selection: Major concern. 29 of 180 matched repositories were lost, more
  from the treatment group (16 against 13); the 24 lost in the Arcan
  analysis (16 treatment, 8 control) were "concentrated among the largest
  projects"; the authors call
  this "the most serious concern" and under worst-case bounds the density
  effect is not distinguishable from zero. Treated repositories are those
  that left visible markers.
- Confounding: Minor concern. Fixed effects, matching, flat pre-trends and a
  placebo test are reported; two matching covariates remain imbalanced and
  are adjusted for; unobserved changes that coincide with adoption are not
  excluded, as the authors state.
- Measurement validity: Minor concern. The detector's precision is cited as
  70 to 100% from other studies and was not checked here; 19.3% of
  consecutive month-pairs are identical snapshots; treatment is a binary
  marker of adoption. The gap between smells and later effort is recorded as
  fit, not as measurement.
- Precision and reported uncertainty: Minor concern. Standard errors,
  intervals, multiplicity-adjusted p-values and a bootstrap are reported;
  the interval for the raw smell count is wide; no estimates are printed for
  the coupling metrics.
- Conflict of interest: No concern. University authors who, as far as the
  paper shows, sell nothing the result promotes; the paper has no funding or
  conflict statement. Under the strict reading of the rubric this unstated
  item would be a second major concern, which would make the derived
  strength Weak even with direct fit; the reading is open for the
  maintainer.
- Transparency of data, method or code: Minor concern. A replication package
  with the monthly panel is archived on Zenodo; it was not opened in this
  review. The paper says two robustness checks were "Pre-registered" and
  does not say where.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; one
  major concern.

## What the source does not establish

That agentic tools leave architecture unharmed; that smell counts are
equivalent between adopters and controls; anything about later change or
maintenance effort; effects beyond six months, in new projects, in closed
source or outside Java; effects per unit of agent-written code; that
architectural safeguards are unnecessary.

## Limitations, conflicts and external validity

Authors (§6): "Differential attrition is the most serious concern."
"unobserved time-varying changes could confound the estimate." "findings
apply to short-term effects under agentic AI usage. The effect may differ in
greenfield projects where AI influences architecture from inception".
"Survivorship is a further threat: repositories abandoned before sampling
are invisible, potentially biasing toward neutrality." "Treated repositories
are a purposive subset, restricting external validity." The trial edition of
Arcan was used. No funding statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 9. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of DES-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2026-28, arXiv v1 (2026-06-11), read
  2026-12-15.
- Search on 2026-12-15: "2606.13298", "Mining Architectural Quality",
  "Larsen", "Moghaddam" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
  `GLOSSARY.md` and `DOCTRINE.md` at the base `8bec611`: no hit. The #147
  discovery records mention the candidate.
- Trace and script: [batch 9 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-9-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 9 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `66a80ce`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-9-review-1.md).
  Its non-material observations were applied afterwards without a further
  review.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
