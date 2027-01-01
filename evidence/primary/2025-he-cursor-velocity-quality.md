+++
source_ids = ["P-2025-12"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# He et al.: Cursor adoption, transient velocity and persistent complexity

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a session compared this brief with the original for REV-1. What it found is
added under *Further results of the original*, and one passage that was wrong, imprecise
or out of date is corrected
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`); TST-1 `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`);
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
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv submission history lists v1 (6 November 2025), v2 (13 November 2025) and v3 (26 January 2026) only, with the MSR '26 journal reference.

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

## Current state — 2026-11-29, #153

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(R0 candidate C54 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145)).
Evidence review is **Reviewed brief**; integration audit is proposed as **Verified / 2026-11-29** in this
verification-proposal commit (implementation record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. These values are
a proposal, not a review result. The first independent review (head `8e48c5c`)
returned `Corrections required`; the repeat review confirmed head `bf92f4d`. After
that, this brief was changed in **correction round 2** (an automated review
finding on §4.2: the null and codebase-size results were missing), so that
confirmation does not cover the current head. The proposed state and date stand
only if a repeat review confirms the new head on 2026-11-29; any other outcome or
date changes the state or date in a new commit and the review is repeated. The
work record keeps a non-`Confirmed` value until the record-only commit. See the
[implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).

## Citation, version and access

Hao He, Courtney Miller, Shyam Agarwal, Christian Kästner and Bogdan Vasilescu.
*Speed at the Cost of Quality: How Cursor AI Increases Short-Term Velocity and
Long-Term Complexity in Open-Source Projects*.
[arXiv:2511.04427v3](https://arxiv.org/abs/2511.04427v3), 26 January 2026
(v1 6 November 2025; v2 13 November 2025). arXiv journal reference: MSR '26,
Rio de Janeiro, 13–14 April 2026; related DOI 10.1145/3793302.3793349.

**P-2025-12; primary empirical research.** Reviewed object: arXiv **v3**, the
current version (R0 read v2). The ACM version was not opened; equivalence is not
confirmed. What changed between versions is not stated on arXiv and was not
compared. Read on 2026-11-29 through WebFetch (abstract page and v3 PDF; §4.2 and Table 3 re-read from the v3 HTML page in correction round 2;
helper-model text conversion; quotes and table values confirmed by exact-string
prompts; direct download refused by the egress proxy). Replication package:
Zenodo 10.5281/zenodo.18368661 (not opened).

## Research question, design and population

RQ: how adoption of LLM agent assistants affects project-level development
velocity and software quality. Treated: **806** GitHub repositories that
committed Cursor configuration files (`.cursorrules`); controls: **1,380**
propensity-matched never-adopters; period January 2024 to August 2025.
Velocity: commits and lines added. Quality: SonarQube static-analysis warnings,
duplicate-line density and code complexity. Design: staggered
difference-in-differences (average effect on the treated and by month since
adoption), then panel GMM relating warnings and complexity to later velocity.
Estimates are intent-to-treat on observable adoption; usage intensity is unknown.

## Directly observed and model-estimated findings

- Abstract (verbatim): a "large, but transient increase in project-level
  development velocity" and "a substantial and persistent increase in static
  analysis warnings and code complexity"; "Our study identifies quality assurance
  as a major bottleneck for early Cursor adopters".
- Table 2 (average effect on the treated): lines added about **+28.6%**
  (significant); commits **+2.63%**, not significant; static-analysis warnings
  coefficient 0.2644, **+30.26% (±6.66%)**; code complexity coefficient 0.3481,
  **+41.64% (±7.62%)**; duplicate-line density +7.03%, not significant.
- By month (§4.1.1): significant velocity gains only in the first two months
  (commits +55.4% and +14.5%; lines added +281.3% and +48.4%).
- GMM (§4.2, Table 3), adoption to velocity (verbatim): "The adoption of Cursor
  results in a 1.84x baseline increase in lines added post adoption." Table 3
  Cursor coefficient in the two velocity models: **1.044\*\*\*** (0.124) and
  **1.048\*\*\*** (0.124). This is the "velocity gain from Cursor adoption"
  referred to in the next bullet; it is a GMM baseline estimate, not the DiD
  monthly estimates above.
- GMM (§4.2, Table 3), quality to later velocity (verbatim): "A 100% increase in
  code complexity and static analysis warnings causes a 64.5% and 50.3% decrease
  in development velocity as measured by lines added, respectively."; "the
  velocity gain from Cursor adoption would be fully cancelled out by a ∼5x
  increase in static analysis warnings or a ∼3x increase in code complexity,
  according to the dynamic panel GMM estimations." Table 3 main effects:
  complexity → next-period lines added **−0.718\*\*\*** (0.098); warnings →
  next-period lines added **−0.588\*\*\*** (0.092).
- GMM (§4.2, Table 3), velocity and adoption to quality — **null and control results**
  (verbatim): "An increase in development velocity does not produce a significant effect
  on static analysis warnings and code complexity." "Cursor adoption does not have a
  significant effect on static analysis warnings." "Notably, increases in codebase size
  are a major determinant of increases in static analysis warnings and code complexity,
  and absorb most variance in the two outcome variables." "However, even with strong
  controls for codebase size dynamics, the adoption of Cursor still has a significant
  effect on code complexity, leading to a 9% baseline increase on average compared to
  projects in similar dynamics but not using Cursor." Table 3 (L = lines added, W =
  warnings, C = complexity; standard errors in parentheses; \*\*\*p<0.001, \*\*p<0.01,
  \*p<0.05): main effect L → W **−0.000** (0.015) and L → C **−0.006** (0.016), both not
  significant; Cursor in L → W **−0.011** (0.033), not significant, and in L → C
  **0.086\*\*** (0.030); lines of code (codebase size) in L → W **0.845\*\*\*** (0.073)
  and in L → C **0.852\*\*\*** (0.059). 14,755 observations per model; Sargan p 0.248 /
  0.141 / 0.633 / 0.639, AR(2) p 0.734 / 0.438 / 0.393 / 0.330.
- §4.2 summary (verbatim): "To summarize, the dynamic panel GMM models suggest
  that: (1) The adoption of Cursor leads to an inherently more complex codebase;
  and (2) The accumulation of static analysis warnings and code complexity
  decreases development velocity in the future."

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-07.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Warnings, complexity and duplicates under the other two estimators | Two-way fixed effects (TWFE): warnings +18.48% (±4.92), complexity +26.04% (±5.62), both significant. Callaway and Sant'Anna: warnings -10.49% (±11.2), complexity -3.80% (±10.9), duplicates -0.34%, none significant. Authors: quality estimates "vary significantly" and should be read "with appropriate caution". TWFE complexity shows marginally significant pre-trends. | pp.15-16, App. B.3, Table 6, Figure 6 |
| Output under the other two estimators | Lines added: TWFE +82.74%, Callaway and Sant'Anna +53.60%. Commits: TWFE +17.83% (significant), Callaway and Sant'Anna -0.73% (not). | p.16 Table 6 |
| Warnings and complexity in subsets | Warnings and complexity effects "stronger" in high-adoption and config-change subsets; weaker in very active repositories; consistent by language and cohort (slightly weaker in some cohorts); heavy adopters "may exhibit modest increases" in duplication; velocity gain persists longer where Cursor files keep changing. | pp.9-10, 16-17, Figures 4 and 7, Table 7 |
| Kinds of warning | New warnings per repository per month, before and after: 16 of 20 categories up; Logic Error 7.57 to 9.66; Security 1.78 to 3.76; Error Handling 5.28 to 6.44; API Usage down 17.77 to 13.42. A convenience sample, descriptive only; authors call security ones "critical bugs". | pp.18-19, App. D, Table 8 |
| The authors on complexity and understanding | Cognitive complexity "quantifies code understandability". Conjecture: a "comprehension tax", code that is "structurally valid but semantically opaque". No direct measure of anyone's understanding. | p.5; p.11 |
| The authors on review effort | Warnings "should be viewed as an estimate of the effort required to review potential issues"; open-source coordination is "potentially reducing systematic code review"; AI code should get "extra scrutiny during review". | p.5; p.10 §5.1.3; p.11 |
| Pull requests and contributors for each repository | Per repository over its life: pull requests median 18 (25th percentile 1, mean 719.6); contributors median 3 (25th percentile 1). Before adoption, treated against control means: PRs 1,075.58 against 266.03; users involved 1,247.79 against 414.90. No change in PRs after adoption is estimated. | p.4 Table 1; p.14 Table 5 |
| Repositories in the estimates | The estimation settings have 801 treated and 1,172 control repositories (21,699 observations, "Original"); 806 and 1,380 are the counts at identification and matching. | p.17 Table 7; p.2 |

## Derived calculations

Recomputed by script: exp(0.3481) − 1 = **41.64%** and exp(0.2644) − 1 =
**30.26%**, matching Table 2. Control-to-treated ratio 1,380 / 806 = 1.71.
Table 3 Cursor coefficient in the velocity models: exp(1.044) = **2.84** and
exp(1.048) = **2.85**, so exp(β) − 1 = **1.84** to **1.85**, matching the
"1.84x baseline increase" read as an increase of 1.84 times the baseline; this
GMM estimate is not reconciled with the DiD month-by-month gains (§4.1.1) and the
two are not compared here. Table 3 Cursor coefficient on complexity: exp(0.086) − 1 = **8.98%**, matching
the "9% baseline increase" in §4.2. The 64.5% and 50.3% figures were not
reproduced from the printed coefficients −0.718 and −0.588 with the simple
transformations tried (1 − 2^β, 1 − e^β); §4.2 does not state the transformation,
so they are quoted, not recomputed. The Table 2 averages (+41.64% complexity,
+30.26% warnings) and the Table 3 adoption coefficients come from different
models with different controls; they are not directly comparable and are not
reconciled here.

**Source-internal discrepancy:** §5.1.2 cites a 25.1% complexity increase
"(Table 2)" and §5.2 a 25% increase "(Table 3)", while Table 2 and §4.1.2 give
41.6%. Not resolved here; this repository should use the Table 2 value with the
discrepancy disclosed.

## Source-author interpretation

Cursor brings a short burst of velocity in OSS projects, followed by accumulated
warnings and complexity that the authors estimate slow later velocity; quality
assurance is a bottleneck that should be addressed alongside adoption.

## Repository interpretation

An observational quasi-experimental estimate in OSS: activity rises briefly in the DiD
estimates, while the GMM models estimate a 1.84x baseline increase in lines added after
adoption, static-quality proxies rise persistently in the authors' main estimate, and a
model-based estimate links those proxies to later activity loss. The rise depends on the
estimator. Two of the authors' three find it; one of these two, two-way fixed effects,
is prone to bias by the authors' own account and has marginally significant pre-trends
for complexity. The third finds no significant change (warnings −10.49%, complexity
−3.80%), and the authors say that its small cohorts likely reduce the power to find one.
They prefer the main one, with reasons, and ask that the quality findings "be
interpreted with appropriate caution" (Appendix B.3). The causal path from complexity to
slowdown rests on GMM assumptions. Static metrics are proxies for maintainability, not
measured defects, review labour, understanding or cost.

The same GMM models limit a volume-to-debt reading. Higher development velocity
(lines added) has no significant effect on warnings or complexity; codebase-size
growth absorbs most variance in both; and with size controlled, adoption has no
significant direct effect on warnings. Only complexity keeps a direct adoption
effect, about 9% in that model (the 41.64% Table 2 average comes from a different
model and is not directly comparable). The warnings rise is therefore mainly associated with larger codebases,
not shown to be a per-change quality loss caused by added volume; the source does
not separate how much of the size growth is due to adoption. The slowdown link
(quality proxies to later lines added) is a separate model estimate and does not
remove these limits.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| H0-A | Supports (bounded) | Short-run activity gains without matching persistent velocity in the DiD estimates, in OSS with one tool; the GMM models estimate a 1.84x baseline lines-added increase that, by the authors' estimate, a ∼5x warnings or ∼3x complexity increase would cancel. |
| COD-1 | Mixed (bounded) | A large transient activity gain supports the activity premise, but correct useful change is not measured, and in GMM added lines have no significant effect on warnings or complexity (§4.2, Table 3), so the quality-proxy rise is not shown to be lower-quality output per unit of activity. |
| DEBT-1 | Mixed (proxy, model-dependent) | Persistent complexity in the authors' main estimate (not in one of their two others), with a direct adoption effect of about 9% after size controls, and a GMM estimate that warnings and complexity lower later velocity, support a retained-obligation reading by proxy. Against it: the direct adoption effect on warnings is not significant, codebase-size growth absorbs most variance in both proxies, and velocity has no significant effect on either (§4.2). |
| H0-D | Context (proxy, model-dependent) | The downstream cost is a modelled future-velocity loss from quality proxies, not a measured outcome (no TCO, incidents or human outcomes). The proxy rise is mostly tied to codebase size, the warnings rise has no significant direct adoption effect, and only complexity keeps a ~9% direct effect (§4.2), so the source does not show a persistent-mismatch cost beyond added scope. |
| ALT-2 | Weakens (within scope) | Quality proxies persist through the observed window rather than recovering, in the authors' main estimate and not in one of their two others; the window is short (≤ ~20 months). Persistence is mostly tied to codebase size (§4.2). |
| ALT-3 | Partly consistent (warnings) | Lines added may reflect scope or counting changes, and commits show no overall effect. Codebase-size growth absorbing most variance in warnings and complexity, with no significant direct adoption effect on warnings (§4.2), fits an added-scope explanation of the warnings rise; it does not explain the ~9% complexity effect. |
| ALT-5 | Context | Matched DiD reduces but does not remove selection; adoption is observed via config files; other AI tools may contaminate controls. The GMM models add codebase-size controls; the direct complexity effect survives them, the warnings effect does not. |
| TST-1 / REV-1 | Context | "Quality assurance as a bottleneck" is an interpretation; testing and review were not measured. |

**Dependence.** Shyam Agarwal, Hao He and Bogdan Vasilescu also wrote
[P-2026-02](2026-agarwal-agent-adoption.md) (agent adoption, SonarQube-type
structure metrics, OSS repositories, MSR 2026). The two share authors, research
group, data family and measurement approach. A matrix must place them in **one
independence family**; they do not triangulate each other.

## Source strength

- Source kind: study (arXiv v3; arXiv journal reference MSR '26; the ACM
  version was not opened).
- Design (studies): (a) Table 2 and §4.1.1 estimates: quasi-experimental,
  staggered difference-in-differences of 806 treated repositories against
  1,380 propensity-matched never-adopters, intent-to-treat on observable
  adoption (Research question, design and population). (b) §4.2 and Table 3
  estimates: observational with controls, dynamic panel GMM with codebase-size
  controls, 14,755 observations per model.
- Selection: Minor concern. Treatment is observable adoption, a committed
  Cursor configuration file; usage intensity is unknown; controls are
  propensity-matched; observable-adoption selection and imperfect matching are
  stated limits (§3.5).
- Confounding: (a) Minor concern. Matched never-adopters and staggered timing;
  unobserved confounders, model and version heterogeneity and contamination of
  controls by other assistants remain (§3.5). (b) Minor concern. Codebase-size
  growth is controlled and absorbs most variance in warnings and complexity;
  Sargan p 0.248 / 0.141 / 0.633 / 0.639 and AR(2) p 0.734 / 0.438 / 0.393 /
  0.330 are reported (Table 3); the path from complexity to later slowdown
  rests on GMM assumptions (Repository interpretation).
- Measurement validity: Minor concern. Velocity is commits and lines added;
  quality is SonarQube static-analysis warnings, duplicate-line density and
  code complexity, proxies for maintainability, not measured defects, review
  labour, understanding or cost (Repository interpretation).
- Precision and reported uncertainty: (a) No concern. Table 2 prints each
  estimate with its standard error, for example warnings 0.2644 (0.0511) and
  complexity 0.3481 (0.0538), and the ± percentages beside them (the column
  head is "Estimate (Std. Error)": read in the original on 2026-12-17, v3 PDF,
  Table 2; not recorded elsewhere in this brief); lines added, ±13.7%, is
  wider. (b) No concern. Table 3 prints standard errors in parentheses, for
  example −0.718 (0.098) and −0.588 (0.092).
- Conflict of interest: Major concern. Funding (Acknowledgments): NSF awards;
  research awards from Google and the Digital Infrastructure Fund for
  Vasilescu's and Agarwal's work; Google Cloud research credits for
  BigQuery-based analysis. All authors at Carnegie Mellon University. A
  conflict-of-interest statement is not stated: none appears beside the Data
  Availability and Acknowledgments sections (read in the original on
  2026-12-17, v3 PDF p. 11; not recorded elsewhere in this brief). A sponsor
  link to Google is visible. The paper does not say what Google sells.
  Product and judgment: Google sells, in paid Google Cloud plans, Google
  Antigravity, "our agentic development platform built for software
  engineers", offered as "enterprise AI coding" (Google Cloud page,
  [D-2026-16](../documentary/2026-google-cloud-gemini-for-business-page.md),
  https://cloud.google.com/gemini, opened on 2026-12-20). The study evaluates
  the adoption of an AI coding tool (Cursor, not a Google product; the
  product need not be the one studied), so the author judges this a sponsor
  that sells tools of the kind studied, which makes this a major concern for
  both results whatever their direction. The mark rises from `Minor concern`
  (2026-12-17) and each count of major concerns from none to one.
- Transparency of data, method or code: No concern. A replication package is
  deposited at Zenodo 10.5281/zenodo.18368661 (Citation, version and access;
  not opened); the repositories studied are public GitHub projects.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): (a) quasi-experimental for
  the difference-in-differences estimates; one major concern (conflict of
  interest). (b) observational with controls for the GMM estimates; one
  major concern (conflict of interest).

## What the source does not establish

Effects in proprietary or enterprise code; effects of other tools or later
models; defect or incident rates; review effort; that complexity causes slowdown
beyond the GMM assumptions; that higher development velocity raises warnings or
complexity (the GMM estimates are null, §4.2); that adoption raises warnings
beyond codebase growth (null with size controls, §4.2); user value or cost.

## Limitations, conflicts and external validity

Observable-adoption selection, imperfect matching, unobserved confounders, model
and version heterogeneity, contamination from other assistants (§3.5). OSS only.
Funding (acknowledgements): NSF awards, research awards from Google and the
Digital Infrastructure Fund, and Google Cloud research credits; Google sells AI
coding tools (disclosed support, not alleged influence). All authors at Carnegie
Mellon University.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-1 `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`); TST-1 `Cannot distinguish` / `Weak` (`cmu-vasilescu-group`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
  Added in #147 C2 matrices, 2026-12-16: a `Cannot distinguish` / `Weak` row in the
  DES-1 matrix and one sentence in the Design node text. The register is a
  non-resetting `Current use` path.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`no-measure`) / `Weak`. The matrices
hold the current labels, and what this brief says elsewhere of its COD-1 rows is
history. The register is a non-resetting `Current use` path.

## Repository integration audit

- Source ID and exact version: P-2025-12, arXiv v3 (2026-01-26), read 2026-11-29.
- Search on 2026-11-29: ID, "2511.04427", "Speed at the Cost", "Cursor", author
  names and the Table 2 percentages across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`. The only reader
  "Cursor" mentions concern METR's tooling (P-2025-01), not this paper.
- Trace and script: [implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry and, dependence notes or review-record pointers in other
  briefs; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status: proposed **Verified**, Last verified 2026-11-30, pending
  the #146 final verification review named in the first section; not yet
  confirmed. History: #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

## Independent review

- Primary agent: #153 implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the
  verification-proposal head, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review records: [first review](../../governance/reviews/issue-153-2026-11-29-independent-review.md)
  of `8e48c5c` (`Corrections required`, no correction to this brief) and
  [repeat review](../../governance/reviews/issue-153-2026-11-29-rereview.md) of
  `bf92f4d` (`Confirmed`). This brief changed afterwards in correction round 2
  (§4.2 null and codebase-size results; card directions for COD-1, DEBT-1, H0-D,
  ALT-2, ALT-3 and ALT-5), so a repeat review of the new head is required.
- Review date of the current head: — (pending).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
