+++
source_ids = ["P-2026-26"]
evidence_review = "Reviewed brief"
integration_audit = "In progress"
last_verified = "—"
independent_review = "Corrections required"
current_use = ["REFERENCES.md"]
+++

# Xia and Miller: what happens to agentic and human code after merge in 182 repositories

## Current state — 2026-12-15, #147 C2 intake batch 8

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K43, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Corrections required"` is the pre-review placeholder
used in this intake; it is replaced by the outcome of the independent review.
See the
[batch 8 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-8-implementation.md).

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).

## Citation, version and access

Chunqiu Steven Xia (University of Illinois Urbana-Champaign) and Courtney
Miller (George Washington University). *Do These Violent Delights Have
Violent Ends? Measuring the Post-Merge Fate of Agentic Code*.
[arXiv:2607.09902v1](https://arxiv.org/abs/2607.09902v1), 10 July 2026, the
only version listed on 2026-12-15. Preprint; no venue is stated. Not peer
reviewed as far as the text shows. Figure 2 still carries an editing note
("TODO: repo the same as the commit"), which suggests a draft.

Independence notes. Courtney Miller is a co-author of P-2025-12 and
P-2025-17; the data here (the Agents in the Wild dataset) are different from
both. [P-2026-25](2026-rahman-survival-measurement-choices.md) re-runs an
approximation of this paper's design on other data and discusses its
measurement choices; that brief does not stand in for this one, and the two
papers are by different authors on different repositories.

**P-2026-26; primary empirical research; observational comparison of merged
code within repositories, with a repository-month panel and a project-level
meta-regression.** Reviewed object: arXiv **v1**. Read on 2026-12-15: the
abstract page and the v1 PDF (13 pages), downloaded with `curl` and converted
with `pdftotext` in both modes. Read in full: sections I to IX, Tables I to
VI and the captions and printed numbers of Figures 1 to 8. The reference list
was read only for entries [47], [49], [58], [84] and [85]. The artifact
repository was not opened.

## Research question, design and population

Questions (§I): whether agentic code needs more post-merge maintenance than
human code (RQ1a), of different types (RQ1b), with more corrective
maintenance and defects (RQ1c); whether corrective burden rises as the share
of agentic code rises (RQ2); and which project characteristics go with a
higher agentic maintenance burden (RQ3).

- **Data (§III).** Public GitHub projects from the Agents in the Wild
  dataset. From 2,860 projects with at least 10 stars and at least one human
  and one agentic pull request, filters for sustained agentic activity and
  size leave "182 total projects". All commits merged from 1 May 2025 to 31
  May 2026.
- **Exposure.** A commit is agentic when its author name, email or signature
  matches a known agent (for example a co-author trailer); 15 agents are
  targeted (Table II). No audit of this attribution is reported.
- **Outcome.** For each added line: survived, or "terminated: modified or
  removed by a future commit", found by replaying later diffs and checked with
  `git blame`. How moved lines, renamed files or whitespace-only edits are
  treated is not stated.
- **Intent of the terminating commit.** Rules on file types, commit prefixes
  and keywords; a language model reclassifies commits the rules leave unknown
  or mixed. Validation: "one author manually labeled a random sample of 100
  commits and compared the human labels against the classifier outputs,
  yielding a Cohen’s kappa [65] of 0.94."
- **Models (§IV-A).** Cox and Fine-Gray models stratified by repository, with
  file role as a covariate and standard errors clustered by repository;
  Poisson mixed models for static-analysis findings per changed line; a
  binomial mixed model on repository-months with agentic code share lagged
  one month (§V); a two-stage meta-regression of per-project hazard ratios on
  six project characteristics (§VI).
- **Not measured.** Hours or cost of any maintenance, review effort, coupling
  or dependencies between components, and the size of fixes.

## Directly observed findings

- **Overall termination does not differ (null; not equivalence).** Locator:
  §IV-B, RQ1a. Quote: "Agentic lines are not significantly more or less
  likely to be terminated than human lines (HR = 1.11, 95% CI: 0.85–1.45, p =
  0.45)." In raw shares more agentic lines survive (75.8% against 65.6%). The
  authors add: "The flat HR is not evidence that authorship does not matter
  but rather that its effect is highly project-dependent."
- **More corrective maintenance for agentic lines (adverse).** Locator: §IV-B,
  RQ1b and RQ1c, Tables IV and V. Quote: "We find that agentic lines receive
  corrective maintenance at a 49% higher rate than human lines (cf. Table
  V)." Table V (Cox): corrective 1.49 [1.05, 2.12], bug fix 1.51 [1.06,
  2.16], security fix 1.20 [0.82, 1.75], revert 1.42 [0.57, 3.54]. Table IV
  (Fine-Gray): corrective 1.46 [1.02, 2.08], bug fix 1.45 [1.02, 2.07]. By
  180 days, "4.0% of agentic lines changed by a bug-fixing commit" against
  "2.7% of human lines".
- **Fewer terminations by housekeeping commits (favourable or neutral).**
  Locator: Table IV. Style or formatting 0.48 [0.33, 0.68]; management 0.39
  [0.25, 0.60]. Quote: "Adaptive, perfective, and preventive maintenance, by
  contrast, are indistinguishable once file role is accounted for." Feature
  work 0.71 [0.49, 1.02] and refactoring 0.75 [0.54, 1.04] are lower without
  reaching significance.
- **The mix of maintenance differs slightly.** Locator: §IV-B, RQ1b. Quote:
  "Agentic and human code receive significantly different mixes of
  maintenance (Rao-Scott chi-square = 910.6, p < 0.001, Cramér’s V = 0.07)".
  Within corrective work the split between bug fixes, security fixes and
  reverts does not differ (p = 0.385).
- **Agents make close to half of the terminations of agentic lines.** Locator:
  §IV-B. Quote: "nearly half of agentic line terminations are performed by
  agentic commits themselves (cf. Figure 3a)." For bug fixes: "more than half
  of agentic bug fixes are performed by humans" (Figure 6b prints 54% and 46%
  for agentic lines).
- **More static-analysis findings per changed line (adverse).** Locator: §IV-B
  and Table V. Quote: "Agentic contributions introduce Semgrep
  security-related findings at 1.14 times and high-severity findings (ERROR)
  at 1.51 times the human per-source-line rate". Table V: 1.14 [1.08, 1.21]
  and 1.51 [1.33, 1.70]; dependency findings 1.10 [1.06, 1.15] and 1.15
  [1.08, 1.23].
- **Corrective commit rate rises with the previous month's agentic share
  (adverse association).** Locator: §V-B. Quote: "Repositories with more
  existing agentic code are more likely to spend the following month on both
  overall corrective maintenance (OR = 1.08, 95% CI: 1.05– 1.12, p < 0.001)
  and human corrective maintenance (OR = 1.09, 95% CI: 1.05–1.13, p <
  0.001)." The text reads these as about 8.0% and 8.6% higher odds per 10
  percentage points of lagged share.
- **Projects that merge more without review show a higher agentic burden
  (association; little variance explained).** Locator: §VI-B and Table VI.
  Quote: "each 10 percentage-point increase in a project’s no-review rate is
  associated with roughly a 6% increase in agentic maintenance burden, on
  average." Table VI: no-review rate 1.75 [1.01, 3.04]; technical debt 1.47
  [0.92, 2.36]; test file change share 1.90 [0.85, 4.26]; number of
  contributors 1.00 [1.00, 1.00]; agentic source code share 0.72 [0.46,
  1.13]; agentic line churn share 0.73 [0.40, 1.34]. The table caption gives
  "I 2 = 100%, R2 = 6.0%". The six covariates were chosen after "several
  exploratory analyses, including data visualization and LASSO-based
  screening".

## Derived calculations

Recomputed by script. Funnel: 2,860 − 29 − 2,631 − 1 − 17 = 182; 182 − 5 = 177
projects in the meta-regression. 1.75 to the power 0.1 is 1.058, the paper's
"roughly a 6%" per 10 points of no-review rate. Maintenance actions analysed
for the mix: 157,388 + 13,729 = 171,117; the 46,320 excluded cross-group
actions are 21.3% of all 217,437. Table I means: 169.8 agent-co-authored and
1,860.7 human commits per project, so agentic commits are 8.4% of the two;
the mean total of 2,273.5 leaves 243.0 commits per project in neither
column, which the table does not explain (Figure 3 has a "Bot" group).

Two sets of figures for the same claim: §I says "a 46% higher corrective
maintenance rate and a 45% higher bug-fixing rate" (the Fine-Gray estimates
of Table IV); §IV-B says 49% and 51% (the Cox estimates of Table V). Both
tables are reported; the text does not say why the introduction uses one and
the results the other. The lower confidence bounds of all four are between
1.02 and 1.06.

## Source-author interpretation

Abstract (verbatim): "While the overall maintenance rates are similar,
agentic contributions require significantly higher rates of corrective
maintenance and introduce more security weaknesses and dependency
vulnerabilities."

§VII argues for a "generation-review velocity asymmetry that exists by
construction: generation has been severed from the human constraint that
used to pace it, while review remains bound to human comprehension." The
authors mark the limits of this themselves: "Although we do not measure the
generation-review asymmetry directly, we do measure its consequences", and
later "At this point our argument moves from what we measured to what we
believe the mechanism implies." The statement that review time rises and
thoroughness declines as teams adopt agentic tools is cited to a vendor blog
([84]), not measured here.

## Repository interpretation

Within repositories that use coding agents steadily, lines from agentic
commits were changed about as often as human lines overall, but more often by
commits classified as bug fixes; agentic commits also introduced more
static-analysis findings per changed line; and months that began with a
larger agentic share had a higher share of corrective commits, among human
commits too. These are the adverse results, and they are within-repository
or within-project comparisons with repository-clustered uncertainty.

Their weight is limited in four ways. The corrective estimates are just
distinguishable from no difference (lower bounds 1.02 to 1.06). They depend
on classifying the intent of the terminating commit, validated by one author
on 100 commits; P-2026-25 reports that an approximation of this design on
other data gave corrective estimates of opposite sign under two classifier
families, neither significant. The outcome is lines changed and commits
counted: the authors say their corrective commit rate measures one aspect of
corrective burden "but not the size, complexity, or review effort to perform
those fixes". And agents
themselves make close to half of the changes to agentic lines, so more
corrective activity on agentic code is not the same as more human work,
although the human corrective commit rate also rises with agentic share.

The no-review result is an association across 177 projects from a model
whose covariates were chosen after exploratory screening and which explains
6% of the variation between projects. It fits the idea that weak review goes
with later cost, and does not test it.

The discussion section states, as an argument, the same imbalance between the
speed of generation and the speed of human review that this repository
studies under H0-B and REV-1. It is the authors' reading, not a result, and
is recorded here as such.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| DES-1 | Supports (very weak; indirect proxy) | The card predicts more later change or maintenance effort where implementation outruns assessment and ownership. Within repositories, agentic lines are terminated by bug-fixing commits at a higher rate (1.51 [1.06, 2.16]) and corrective commit rates rise with agentic share. This is the direction the card predicts, on a proxy: neither coupling nor effort is measured, overall termination does not differ, and the estimates depend on an intent classifier. DEBT-1 adds that "Changed lines, short-term rework and throwaway code are not debt stock". |
| ALT-1 | Weakens (very weak; indirect proxy) | Adequate existing capability would predict that merged agentic code needs no more correction than human code. More bug-fix terminations and more static findings per line are against that, on the same proxies and with the same limits. The null on overall termination is not evidence of equivalence (interval 0.85 to 1.45). |
| REV-1 | Context | A project's rate of merging without review is associated with a higher agentic burden (1.75 [1.01, 3.04]). Review demand, capacity and waiting are not measured, and the association comes from an exploratory model across projects. |
| DES-2 | Context | The card's remedy (boundaries, ownership, architectural checks) is not studied; the no-review, test-share and technical-debt covariates are adjacent, and two of the three are not significant. |
| ALT-5 | Context | Effects differ widely between projects (I² = 100%), agentic lines are younger, and the sample is projects with sustained agentic activity. |

**Source hypothesis comparison.** DES-1 predicts later cost from agent-written
code; ALT-1 predicts none beyond that of human code. The source finds no
difference in how often lines are changed and a higher rate of change by
bug-fixing commits. On the proxy nearest to later corrective work it
therefore leans to DES-1 and against ALT-1, weakly: the mechanism DES-1 names
(coupling outrunning assessment) is not observed, effort is not measured, and
the same family of result was not stable to the classifier in another
cohort. ALT-3 (different mix of work) is partly addressed by the file-role
covariate and not by task difficulty.

## Source strength

- Source kind: study (preprint; not peer reviewed as far as the text shows).
- Design (studies): observational with controls. Survival models stratified
  by repository with a file-role covariate; mixed models with repository
  effects; a lagged panel; a meta-regression of project estimates.
- Selection: Minor concern. The funnel from 2,860 to 182 projects is
  reported; the sample is deliberately projects with sustained agentic and
  human activity, and 17 very large projects are dropped for tractability.
- Confounding: Major concern. Observational; file role stands in for task;
  difficulty and the reason a task was given to an agent are uncontrolled;
  the panel uses a one-month lag without other time-varying controls; the
  project covariates were selected after exploratory screening.
- Measurement validity: Major concern. Attribution by commit signature is
  not audited; how the line tracker treats moves, renames and whitespace is
  not stated; intent labels were validated by one author on 100 commits;
  21.3% of maintenance actions are excluded from the mix comparison;
  static-analysis findings may include false positives, as the authors note.
- Precision and reported uncertainty: Minor concern. Intervals are reported
  and clustered by repository; the main corrective estimates have lower
  bounds close to 1; a proportional-hazards violation in the corrective
  model is reported with a robustness check.
- Conflict of interest: No concern. University authors who, as far as the
  paper shows, sell nothing the result promotes; the paper has no funding or
  conflict statement.
- Transparency of data, method or code: Minor concern. An artifact
  repository is cited; it was not opened in this review. The language model
  used for reclassification is named.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): observational with controls;
  two major concerns.

## What the source does not establish

That agentic code costs more hours or money to maintain; that review causes
the difference between projects; anything about coupling or architecture;
that the generation-review asymmetry exists or has the consequences the
discussion describes, which the authors say they do not measure directly;
effects in closed-source projects or in projects with little agentic
activity; effects beyond thirteen months.

## Limitations, conflicts and external validity

Authors (§IV-A): "our authorship classification relies on commit-level
heuristic signals which may misclassify authorship in either direction."
"not every line termination necessarily reflects a defect or quality
problem". "longer-horizon maintenance beyond our observation window is
unobserved, and our findings may not generalize to closed-source software or
projects with minimal agentic adoption." §V: "our metric of corrective commit
rate only measures one aspect of corrective burden but not the size,
complexity, or review effort to perform those fixes." §VI: "the
meta-regression should be interpreted as identifying associations rather
than fully explaining cross-project variation". No funding statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 8. No report, README,
  map, protocol, hypothesis-register or attribution use.

## Repository integration audit

- Source ID and exact version: P-2026-26, arXiv v1 (2026-07-10), read
  2026-12-15.
- Search on 2026-12-15: "2607.09902", "Violent Delights", "Post-Merge Fate",
  "Chunqiu" across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and
  `DOCTRINE.md` at the base `1d74638`. One prior use: the P-2026-25 brief
  names "Xia and Miller, K43" as a study that paper re-runs. The #147
  discovery records mention the candidate.
- Trace and script: [batch 8 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-8-implementation.md).
- Protocol outcome: **No protocol change**.
- Integration status: **In progress**; `Last verified` —. Not proposed as
  `Verified` in this PR.

## Independent review

- Primary agent: #147 batch 8 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Outcome: pending; recorded here and in the front matter after the review.
