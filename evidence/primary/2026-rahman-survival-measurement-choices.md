+++
source_ids = ["P-2026-25"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Rahman, Begoug and Shihab: how measurement choices change the verdict on the survival of agent-attributed code

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2611.21784 lists v2 (19 November 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 7

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K42, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-7-review-2.md),
which followed the corrections from review 1. See the
[batch 7 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-7-implementation.md).

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).

## Citation, version and access

Musfiqur Rahman, Mahi Begoug and Emad Shihab (Concordia University,
Montréal). *Revisiting the Survival of Agent-Attributed Code: How Measurement
Choices Decide the Verdict*. [arXiv:2611.21784v2](https://arxiv.org/abs/2611.21784v2),
19 November 2026 (v1: 16 November 2026). Preprint; no venue is stated. Not
peer reviewed as far as the text shows. v2 is the version the C2 Candidate
Register screened at abstract depth.

Dependence note: this paper re-measures the cohort of
[P-2026-24](2026-rahman-fate-of-agent-authored-code.md), by the same three
authors. The two are one evidence family and must not be counted as
independent observations. The paper also re-runs, on its own data, the
designs of five other studies; these are the authors' approximations ("These
are approximations, not reproductions"), not readings of those studies. Two
of them are accepted C2 candidates not yet registered (Xia and Miller, K43;
Sawada et al., K44); nothing here stands in for their briefs.

**P-2026-25; primary empirical research; observational comparison with a
specification curve and manual validation samples.** Reviewed object: arXiv
**v2**. Read on 2026-12-15: the abstract page and the v2 PDF (60 pages),
downloaded with `curl` and converted with `pdftotext` in both modes. Read in
full: sections 1 to 13, the Data Availability and Acknowledgement paragraphs,
Tables 1 to 19 and the captions and printed numbers of Figures 1 to 10. The
reference list was read only for entries [82] and [83]. The replication
package was not opened.

## Research question, design and population

Question (§1): how much nine measurement choices decide whether code from
coding agents is reported as retained longer than human code, modified
sooner, or no different.

- **Data (§4.2).** The cohort of P-2026-24: "2,802 PRs in 215 repositories,
  which add 854,139 lines", from the AIDev dataset, merged before 1 August
  2025 and followed to 31 December 2025 (§4.5). After removing vendored and
  generated code: 2,794 PRs and 644,177 verified lines (378,756 human,
  177,787 from human-supervised agents, 87,634 from Devin).
- **Groups (§4.4).** "Human-supervised" agents (Copilot, Cursor, Claude Code,
  Codex) and the "fully-autonomous" agent Devin, each against human PRs. The
  tier follows the product, not observed supervision.
- **Choices varied (§1, §4).** Line tracker (three), files kept, unit and
  weighting (line, PR-weighted line, hunk), definition of a modification
  (any change, or a change to the structure of the enclosing function or
  class), intent classifier (keyword rules, three language models, three
  combinations), comparison across or within repositories, variance estimator
  (model-based, clustered by PR, clustered by repository), observation
  window, and how the modifier is identified.
- **Analysis (§4.8).** Cox models per tier against human code; within
  repositories the baseline hazard is stratified by repository, with 128
  repositories contributing for human-supervised code and 31 for Devin.
  Headline within-repository intervals come from 500 resamples of whole
  repositories. A specification curve of 88 analyses (44 per tier) is
  compared with 500 permutations of the tier labels.
- **Manual validation.** By the first author: 300 tracked units; 383 plus 100
  modification classifications; 618 commit intents (100 also labelled by a
  second rater). For 200 human-baseline PRs, rules labelled the PRs opened
  by bots, those with an empty description and those with no AI signal; the
  first author reviewed the remaining 26 by hand and then labelled 100 of the
  200 from their pages (§4.3).
- **Declared after seeing results.** The window dimension: "We added the
  window dimension after seeing the results of the other dimensions, so it is
  not a pre-planned choice."
- **Not measured.** Effort or cost of any later change, defects, coupling or
  dependencies, and review effort.

## Directly observed findings

- **With all lines and repository-clustered errors, neither tier differs from
  human code across repositories (null).** Locator: §5.2. Quote: "Neither
  difference is significant once the standard errors are clustered by
  repository (95% CI [0.612, 1.289] and [0.425, 1.889]). With model-based
  errors, which treat every line as independent, both would be significant".
  Point estimates: human-supervised 0.888, Devin 0.896; 20.1%, 21.5% and
  25.0% (human) of lines are modified within the window.
- **Line-number tracking roughly doubles recorded modifications and is mostly
  wrong.** Locator: §4.5 and §5.2, Table 5. Quote: "Identity tracking is right
  in 98.7% of its “modified” claims (95% CI [95.2, 99.9], 99 of 100 in the
  sample) and finds 92.8% ([83.3, 96.9], 99 of 133) of the modified lines."
  "Line-number tracking is right in only 35.9% ([34.2, 38.5], 69 of 150) of
  them". The tracker of P-2026-24 "is right in 93.3% ([90.0, 95.0], 131 of
  197) of its “modified” claims"; 26,963 lines it records as modified are
  retained under identity tracking, "against 121 in the other direction".
- **Vendored and generated files dominate a pooled comparison.** Locator:
  §5.2, Step 2. Quote: "With vendored files kept, human code thus looks
  modified almost three times as often as agent code, simply because projects
  regenerate their bundled files." Hazard ratios 0.376 and 0.389 with these
  files, 0.888 and 0.896 without.
- **For Devin, the unit decides the direction of the point estimate.**
  Locator: §5.2, Step 4. Quote: "When each line counts once, the point
  estimate shows Devin code retained slightly longer than human code (HR =
  0.896). When each PR counts once, it shows Devin code modified sooner (HR =
  1.187), and when each hunk counts once, sooner still (HR = 1.56). With
  clustered standard errors, only the hunk estimate is significant (95% CI
  [1.07, 2.28], against [0.425, 1.889] per line and [0.910, 1.548] per PR)."
  One PR "adds 36,537 lines, 41.7% of all Devin lines in the cohort, and only
  4.8% of them are modified within the window."
- **Human-supervised code: direction stable, significance not.** Locator:
  §5.2 Step 4 and §7.2. Quote: "For human-supervised code, all three units
  give HR below 1 (0.888, 0.722, 0.834), and the PR-weighted estimate is
  significant ([0.556, 0.939])." Across the curve: "human-supervised code is
  retained longer than human code in 13 of the 22 across-repository
  specifications and in 11 of the 22 within-repository specifications", more
  than permuted labels give (p = 0.008 for both).
- **Within repositories, all lines, each line counted once: the
  human-supervised difference is significant under the structural definition,
  not the syntactic one.** Locator: §6.2 and Figure 5. Quote: "It is not
  significant under the syntactic definition, but significant under the
  structural one (HR = 0.717, 95% CI [0.477, 0.921])." Figure 5 prints the
  syntactic estimate as 0.81 [0.54, 1.03]. With each PR counted once the
  within-repository difference is also significant (§7.2: "human-supervised
  code is retained longer when each PR counts once (HR = 0.765) and under the
  structural definition"), and the structural estimate holds with file
  covariates (0.742 [0.487, 0.967]).
- **In the first month both tiers are modified slightly sooner than human
  code (descriptive; not significant).** Locator: §5.2
  and §7.2. Quote: "In the first weeks after merge, lines of both tiers are
  modified slightly sooner than human lines: 30 days after merge, 88.8% of
  human-supervised lines, 88.2% of Devin lines, and 90.4% of human lines are
  still unmodified." Piecewise, human-supervised code is 1.20 [0.67, 2.15] in
  the first 30 days and 0.45 [0.23, 0.90] from 30 to 90 days across
  repositories.
- **The effect is carried by one agent.** Locator: §7.2 and Table 11. Quote:
  "Copilot code is retained longer than human code in the same 53
  repositories (0.653, [0.459, 0.954])." Codex 0.831 [0.468, 1.218], Cursor
  0.379 [0.150, 3.695], Claude Code 0.934 [0.136, 1.950], Devin 1.059 [0.409,
  2.076].
- **Devin: the variance estimator decides the verdict, and within
  repositories nothing is detectable (null with low power).** Locator: §7.2
  and Table 10. Quote: "Across repositories, 15 of the 22 specifications
  report Devin code modified sooner than human code with model-based errors,
  9 with errors clustered by PR, and 3 with errors clustered by repository,
  all of them hunk-level (HR about 1.6)." "With only 31 shared repositories,
  we would detect a difference only if Devin code were modified at less than
  a third, or more than three times, the rate of human code (hazard ratios
  below 0.32 or above 3.13). Therefore, “no difference” here means that a
  difference smaller than about threefold cannot be detected, not that there
  is none."
- **The cohort implied by a longer window moves the Devin estimate.**
  Locator: §5.2, Step 5. Quote: "On this cohort, Devin’s line-level estimate
  moves from 0.896 to 1.704 (95% CI [1.00, 2.90])". Dropping the same 142 PRs
  and censoring at 150 days gives 1.717 [1.010, 2.916]; dropping the single
  largest PR gives 1.423 [0.866, 2.339].
- **Under some window variants the adverse Devin pattern across repositories
  exceeds chance (adverse; post hoc).** Locator: §10.1, Table 16 and Figure
  6b. Quote: "Against permuted labels, the median across-repository hazard
  ratio is beyond chance in every variant (𝑝 = 0.008 to 0.040) except the full
  window (𝑝 = 0.052). The count of “sooner” verdicts under repository
  clustering is beyond chance only with eight months of follow-up (𝑝 = 0.046,
  Figure 6b). Within repositories, no variant differs from chance (𝑝 ≥ 0.21
  for the median)." The window dimension was added after seeing the other
  results (§4.8). Devin hunks of 2 to 10 lines and of 11 or more lines are
  also modified sooner across repositories under repository clustering (1.736
  [1.11, 2.71] and 1.440 [1.01, 2.05]; Table 6).
- **An early adverse signal for Devin did not replicate on held-out
  repositories.** Locator: §7.2. Quote: "Devin code is modified sooner within
  repositories (HR = 1.72, 𝑝 = 0.007)" in the first week, a window chosen
  after seeing the curves; "The effect replicates in none of 5 such splits."
- **Keyword rules agree poorly with manual intent labels; language models
  agree about as well as a second person.** Locator: §8.2 and Table 12. Quote:
  "Keyword rules agree with the 618 human labels at 𝜅 = 0.38 (95% CI [0.33,
  0.42]), the three LLMs at 0.69 to 0.71, and their combinations at 0.71 to
  0.72". The two human raters agree with each other at 0.68 on 100 commits.
- **No more defect fixing for agent code after correction for classifier
  error (null).** Locator: §8.2 and Table 13. Quote: "the corrected corrective
  share is 24.0% [19.8, 27.6] for human-supervised code, 24.4% [19.5, 29.3]
  for Devin code, and 23.6% [20.6, 26.7] for human code." "The data therefore
  do not show that agent code is modified more often to fix defects, nor less
  often."
- **The manual labels themselves show one adverse difference that the authors
  set aside.** Locator: §8.2. Quote: "Human-supervised code receives more
  corrective (28.1% against 21.1%) and fewer perfective modifications (19.3%
  against 30.0%). This difference is not significant after a Bonferroni
  correction for the two tier comparisons (𝑝 = 0.076)". On the 4,155
  unlabelled commits the model vote finds no difference (p = 0.88), and the
  authors "read the human-label difference as a property of the labeled
  sample".
- **People make most later changes to agent code.** Locator: §9.2 and Table
  14. Quote: "Human developers make 88.6% of the modifications to
  human-supervised code and 85.7% of those to Devin code, against 96.9% of
  the modifications to human code." Across units and windows the largest
  agent share in Table 15 is 29.9% (follow-up PRs to Devin code within 7
  days; "37.7% when each pair of original and follow-up PR counts once").
- **When an agent changes agent code, it is nearly always its own, and for
  Devin within days.** Locator: §9.2. Quote: "Devin does so soon after merge
  (median 2.8 days), whereas Copilot does so weeks later (median 42.0 days
  after the merge of its own PR)". In a sample of 20 Devin self-modifications,
  14 "belong to the work of the original PR rather than to later
  maintenance"; of 20 Copilot ones, 6 do. The authors add a conjecture
  (§11.5) that a follow-up from the same agent "may be reviewed less
  carefully than a new contribution."
- **The human baseline is not purely human.** Locator: §4.3. Quote: "21.0%
  (two-stage bootstrap 95% CI [14.7, 27.4]) come from an automation bot" and
  "In 5.5% (CI [2.8, 8.9]), the PR shows that an AI tool wrote its code or its
  description although AIDev did not flag it." Bot-authored PRs hold 676 of
  the 378,756 human-baseline lines.
- **Re-runs of other designs on this cohort.** Locator: §10.2 and Table 17.
  Quote: "Like Xia and Miller [109], we find no significant difference for
  pooled agent code within repositories (HR = 0.92 here, 1.11 there)." For
  their corrective-maintenance result the re-run gives 0.68 with keyword-first
  labels and 1.37 with model labels, "although neither estimate is
  significant on our data."

## Derived calculations

Recomputed by script. 854,139 − 205,180 − 4,102 = 644,857 tracked lines; minus
680 unverified = 644,177. 378,756 + 177,787 + 87,634 = 644,177; 67,398 +
48,867 + 48,182 + 13,340 = 177,787. 854,139 − 205,180 = 648,959, the line count
of P-2026-24's primary design. 36,537 / 87,634 = 41.7%. Table 10 sums to the
counts in Figure 10: human-supervised 13 + 11 = 24 longer, 9 + 10 = 19 none, 0
+ 1 = 1 sooner; Devin 1 + 0 = 1, 18 + 22 = 40, 3 + 0 = 3. Repositories: 140 +
21 + 10 + 44 = 215; 10 / (150 + 31 − 10) = 0.058. Modification commits: 1,453
+ 617 + 3,230 = 5,300; agents make 166 + 88 = 254 of the 2,070 to agent code,
so people make 1,816, 87.7%. Intent labels: 224 + 144 + 250 = 618. The
standard errors quoted for the Devin line model (0.008 against 0.38) differ
by a factor of 47.5, the paper's "about 50 times".

Differences from P-2026-24 on the same cohort: within repositories with each
line counted once, Devin is 1.06 [0.41, 2.08] here (identity tracking,
intervals from resampled repositories) against 1.06 [0.65, 1.71] in
P-2026-24's Table 3 row "Line, unweighted" (earlier tracker, PR-clustered
errors): the same point estimate with a wider interval. The modification
commits number 5,303
here, where P-2026-24 speaks of "the 5,600 commits that modify our lines".
The two papers also define the intent classes differently: new functionality
is "adaptive" here and part of "perfective" there, so their intent shares are
not comparable.

Two reporting gaps. §8.2 refers to Section 4.6 for the agreement between two
human raters on 100 commits (0.68), but Section 4.6 describes labelling by
the first author only and does not describe the second rater. §12.1 says of
the 200 human-baseline PRs that "two raters labeled 100", and Figure 1 says
"(100 by two raters)", while §4.3 says "the first author labeled 100 of the
200 PRs".

## Source-author interpretation

Abstract (verbatim): "Whether agent code survives longer than human code is
therefore decided as much by the measurement as by the code." §11.2 on Devin:
"this is the absence of a detectable difference, not evidence that Devin code
is retained as long as human code." Table 19 states what is not claimed,
including "That agent code and human code are retained equally long" and
"Effects of agents in general, or of fully-autonomous agents other than
Devin."

## Repository interpretation

This is a methods paper with a substantive remainder. The methods result:
on one fixed cohort, defensible choices about tracking, counting, clustering
and the cohort implied by the window change, for Devin, whether agent code is
reported as changed sooner or later than human code; for human-supervised
code they change the size and significance of the effect, not its direction,
apart from two specifications that combine hunk units with line-number
tracking (§10.1).
Intent verdicts change with the classifier. A single post-merge survival estimate, including P-2026-24's,
should be read as one point on such a curve. For this repository that is a
reason to hold every post-merge source in the Design cluster to the same
questions: within or across repositories, clustered how, which unit, which
tracker, which window.

The substantive remainder is modest. Lines from human-supervised agents stay
unchanged longer than human lines in more analyses than chance gives; per
agent, within repositories, only Copilot's interval excludes 1. For
Devin nothing is detectable within repositories, and the design could detect
only a threefold difference, so the null is uninformative about moderate
effects in either direction. Across repositories some adverse Devin estimates
do hold under repository clustering (hunks; lines on the cohort with at
least eight months of follow-up), in comparisons the paper itself shows to
mix project differences with agent differences. Corrected intent shares do not show more defect
fixing for agent code, with intervals several points wide.

As in P-2026-24, the outcome is the first change to a line, not the effort of
later work, and only merged PRs are followed. One result does bear on who
carries later work: about nine in ten later modifying commits to agent code
are made by people. That is a count of commits, not hours, and it does not
show that the work is larger or smaller than for human code.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| DES-1 | Cannot distinguish (indirect; weak) | The card predicts more later change or maintenance effort where implementation outruns architectural assessment and ownership. Across repositories, Devin hunks (1.56 [1.07, 2.28]) and, on the cohort with at least eight months of follow-up, Devin lines (1.70 to 1.72, lower bound about 1.00) are modified sooner under repository clustering; in the full window the count of such verdicts is no more than permuted labels give, and within repositories nothing is detectable. Human-supervised lines are retained longer in more specifications than chance gives, and corrected defect-fix shares overlap across groups. DEBT-1 adds that "Changed lines, short-term rework and throwaway code are not debt stock". Coupling and later effort are not measured, the Devin comparison can detect only hazard ratios below 0.32 or above 3.13, and the authors state that no difference is not equality. The source mainly limits what line-survival evidence can show for the card. |
| ALT-1 | Cannot distinguish (indirect; weak) | Adequate existing capability would predict that reviewed, merged agent code holds up like human code. That is the direction of the Copilot result and is not contradicted for the others, on a proxy, among merged PRs, with low power for Devin. |
| ALT-3 | Context | The card's general point, that counting practice can create or remove an apparent effect, is demonstrated here for post-merge survival and intent (tracker, unit, clustering, classifier). The card's own claim concerns an activity-to-output gap, which this source does not study. |
| ALT-5 | Context | The two agent tiers sit in largely different repositories (10 of 215 contain both), repositories with Devin code have more contributors, and only merged PRs enter. The source shows that pooled comparisons mix project differences with agent differences. |

**Source hypothesis comparison.** DES-1 predicts later cost from agent-written
code; ALT-1 predicts none beyond that of human code. On time to first change
of merged lines, this source finds a favourable difference for
human-supervised code (carried by Copilot), and for Devin adverse estimates
across repositories at the hunk level and on the longer-follow-up cohort that
are not detectable within repositories and, in the full window, are no more
frequent than chance. Both hypotheses are compatible
with that: DES-1's cost would be effort and change propagation, which are not
measured. The source's stronger contribution is to ALT-3 and ALT-5 as cautions
about measurement and project differences when other post-merge sources are
read.

## Source strength

- Source kind: study (preprint; not peer reviewed as far as the text shows).
- Design (studies): observational with controls. Survival comparison within
  and across repositories, repeated over 88 specifications with permutation
  tests, plus manually labelled validation samples.
- Selection: Minor concern. The cohort and its funnel are stated; only merged
  PRs are followed, and the authors note that "the agent code we observe is a
  positively selected subset"; two validation samples come from an earlier
  mining of 142 of the 215 repositories.
- Confounding: Major concern. Observational; the type and difficulty of task
  are unmeasured; the fully-autonomous tier is one product in 31
  repositories, so tool and tier cannot be separated; supervision of the
  other four agents is not observed.
- Measurement validity: Minor concern. The tracker, the structural rule and
  the intent classifiers are each checked against manual labels with
  intervals. The labels are by the first author, with a second rater on 100
  commit intents; attribution rests on PR metadata, and an estimated 5.5% of human-baseline PRs show undetected AI
  use. That the outcome is a proxy for later effort is a matter of fit to the
  hypothesis, recorded in the cards above.
- Precision and reported uncertainty: Minor concern. Intervals, cluster
  bootstrap, Bonferroni correction, permutation tests and minimum detectable
  effects are reported. The Devin comparison is imprecise (31 repositories),
  which the authors state.
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: the paper has no funding or conflict statement (none in the
  front matter or end matter of the v2 PDF). University authors; no vendor
  or sponsor link is visible. They reassess their own earlier study.
- Transparency of data, method or code: Minor concern. A replication package
  with data, labels, guides and scripts is cited at a public repository
  ([82]); it was not opened in this review. The language models were called
  through a hosted service whose model names "do not refer to dated
  snapshots".
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): observational with controls;
  one major concern.

## What the source does not establish

That agent code costs the same, less or more to maintain than human code;
that Devin code and human code are retained equally long; anything about
coupling, dependencies or architecture; anything about agent code that was
not merged; effects for autonomous agents other than Devin, for closed-source
projects, or beyond five to twelve months after merge; that the other five
studies' own results are wrong, since the re-runs use different data and in
two cases different outcomes.

## Limitations, conflicts and external validity

Authors (§12): "our cohort contains merged PRs only, and agent PRs are
rejected more often than human PRs [27], so the agent code we observe is a
positively selected subset." "All our data come from one dataset, AIDev, and
from 215 public GitHub repositories in which TypeScript (25.6%) and Python
(20.0%) dominate." "Schoenfeld residual tests [91] reject proportional hazards
in every model". "The human labels, not the classifiers, therefore limit how
precisely intent can be measured." Every line has at least five months of
follow-up, "which is short for code that may live for years." The
Acknowledgement says AI tools (Claude and Grammarly) assisted manuscript
revision. No funding statement.

Repository remark: the specification curve varies measurement on one cohort
with one attribution source. The authors say as much (§12.2: "The curve
covers measurement choices, not modeling choices such as covariates"; §12.3:
"Whether the agent effects themselves generalize needs replication on other
datasets"), so the range of verdicts shown describes this cohort only.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 7. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of DES-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2026-25, arXiv v2 (2026-11-19), read
  2026-12-15.
- Search on 2026-12-15: "2611.21784", "Revisiting the Survival",
  "Agent-Attributed", "Rahman" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
  `GLOSSARY.md` and `DOCTRINE.md` at the base `022a710`. No use before this
  PR; the #147 discovery records mention the candidate.
- Trace and script: [batch 7 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-7-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 7 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `d8dc4f2`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-7-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `a020e14`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-7-review-2.md).
  Its non-material observations were applied afterwards without a further
  review.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
