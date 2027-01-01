+++
source_ids = ["P-2026-21"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Hill: specification artifacts in open-source pull requests and defects

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). The
source and the version read are unchanged, and evidence review stays **Reviewed brief**.
Integration audit is **Needs re-verification** and `Last verified` is —, reset on this
date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: the DOI 10.4230/LIPIcs.ESEM.2026.84 resolves to the publisher's page with the same title and the publication date 5 October 2026; no later version is listed.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.
- The intake reviews of this brief returned `Corrections required` twice and the maintainer accepted the corrected text with that limit on 2026-12-15; the final verification review therefore reviews this brief in full against the original.

## Current state — 2026-12-15, #147 C2 intake batch 4

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K39, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Corrections required"` records the outcome of
[independent review 1](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-4-review-1.md);
the repeat review (review 2) also returned `Corrections required`, with one
material finding on one phrase. Both sets of findings are applied in this
text; the corrections after review 2 have not been reviewed, and under the
round limit the next step is the maintainer's decision. See the
[batch 4 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-4-implementation.md).

Each finding below carries a locator and a verbatim quote, as the method
change approved in [#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)
(E7) will require.

## Citation, version and access

Brenn Hill (independent researcher, Germany). *Specification Artifacts in
Open-Source Pull Request Workflows Do Not Reduce Defects: An Empirical Test of
Spec-Driven Development Claims*. 20th International Symposium on Empirical
Software Engineering and Measurement (ESEM 2026), LIPIcs, article 84, pages
84:1–84:20, Software Engineering in Practice track.
[DOI 10.4230/LIPIcs.ESEM.2026.84](https://doi.org/10.4230/LIPIcs.ESEM.2026.84),
published 5 October 2026 under CC BY 4.0. The paper names a full version
(zenodo.org/records/19432099) and a replication package (DOI
10.5281/zenodo.19415187); neither was opened.

**P-2026-21; primary empirical research; observational study with
within-author and matched comparisons.** Reviewed object: the published
proceedings PDF (20 pages, sha256 prefix `c28a29ded7936c57`), downloaded with
`curl` from the publisher on 2026-12-15 and converted with `pdftotext` in both
modes. The text from the abstract to the end of the conclusion was read in
full. The reference list was not checked.

## Research question, design and population

The paper tests five hypotheses derived from tool vendors' claims: that pull
requests with specification artifacts have fewer defects (H1) and less rework
(H2), that higher specification quality predicts fewer defects (H3) and less
rework (H4), and that specifications reduce code churn more for AI-tagged
pull requests (H5).

- **Data (§4.1).** 88,052 merged pull requests from 119 open-source
  repositories over about one year to early April 2026, after excluding 12,195
  bot-authored pull requests.
- **Sampling (§4.1.1).** Purposive, stratified on issue-linking practice and
  AI adoption, and enriched for strong specification practice. "the sample
  size was not fixed in advance. Repositories were added while no effect was
  evident, and collection stopped at 119 once the null appeared stable".
- **Treatment (§4.2.1).** A pull request counts as specified if its title or
  description references an issue, ticket or document, or has a filled
  requirements section; 24,298 pull requests (27.6%). "97.5% of spec'd PRs are
  identified by a reference to a tracking issue or ticket, while structured
  requirements text written directly into the PR body accounts for 24 PRs."
- **Quality score (§4.2.2).** Seven dimensions scored by an LLM (Claude Haiku)
  for 25,209 pull requests; validated against human ratings on 38 pull
  requests: "Overall agreement was moderate (Spearman ρ = 0.42".
- **Outcomes.** Defect introduction by the basic SZZ algorithm in 103
  repositories (§4.2.3); rework as a later corrective pull request on
  overlapping files within 30 days (§4.2.4).
- **AI tagging (§4.2.5).** Pattern matching on co-author tags and disclosures:
  "98.8% precision (1 false positive) but 24.2% recall"; 5,989 tagged pull
  requests.
- **Analysis (§4.3).** Three levels: a pooled raw comparison; a logistic
  regression with size controls and, where it converged, repository fixed
  effects; and a within-author linear probability model. Propensity score
  matching on just-in-time risk features is among the robustness checks and
  supplies the estimates the author treats as primary. "We do not apply multiple-comparison corrections across the five
  hypotheses".

## Directly observed findings

- **Defects, matched (primary; no detected difference).** Locator: §5.1 and
  Table 4. Quote: "spec'd and unspec'd PRs are indistinguishable in
  defect-introduction rate (−0.6pp, p = 0.133, 17,375 matched pairs". §5.6.9
  gives the rates: 14.7% against 15.2%. No interval is reported for the
  matched estimate.
- **Defects, within-author (adverse association).** Locator: Table 4.
  Within-author with size controls: +0.014 [+0.005, +0.024], p = 0.003; with
  just-in-time controls +0.006, p = 0.229. Quote (§5.1): "This is confounding
  by indication – developers write specs for their hardest work, and harder
  work produces more defects."
- **Rework (no protective association; adverse within-author).** Locator:
  §5.2 and Table 5. Quote: "the same author's spec'd PRs have a 1.2
  percentage-point higher rework rate than their unspec'd PRs (p = 0.001)";
  interval [+0.005, +0.019]. Matched: +0.005, p = 0.146 (15.2% against 14.7%,
  19,648 pairs, §5.6.9).
- **Specification quality and defects (no detected association).** Locator:
  §5.3. Quote: "−0.0003 (95% CI [−0.0007, +0.0001], p = 0.164)". With size
  controls only the coefficient is −0.002 (p = 0.080), a trend in the
  remedy's direction that does not survive within-author estimation; two
  single dimensions come close (scope boundaries p = 0.053, behavioural
  specificity p = 0.083; §5.6.4). The author
  treats H3 and H4 "as exploratory rather than confirmatory, because the
  measure has limited construct validity".
- **Specification quality and rework (no detected association).** Locator:
  §5.4. Quote: "The within-author coefficient is effectively zero, +0.000 (95%
  CI [−0.000, +0.000], p = 0.860)".
- **AI-tagged pull requests (no detected interaction).** Locator: §5.5. Quote:
  "The spec × AI interaction is +0.000 (95% CI [−0.101, +0.102], p = 0.997,
  identified from 366 authors)." Table 6: among AI-tagged pull requests the
  coefficients are +0.011 (p = 0.424) for defects (5,324 pull requests in
  SZZ-covered repositories) and +0.010 (p = 0.399) for rework (5,989).
- **One subgroup in the remedy's direction (favourable; not robust).**
  Locator: §5.6.6 and Table 6. Quote: "In repositories with no detected AI
  use, specifications are associated with less rework (−3.3pp, nominal p =
  0.014)." It is one of six subgroup tests and does not meet the corrected
  threshold; the subgroup has 3,562 pull requests.
- **High-quality specifications (no detected gradient).** Locator: §5.6.7 and
  Table 7. Quote: "The top-quartile result (−0.7pp, p = 0.190) and top-decile
  result (−0.5pp, p = 0.545) are both non-significant". For rework the
  association is adverse for high-quality and ordinary specifications alike:
  "for rework both tiers are positive (+0.017, p = 0.006; +0.010, p = 0.012)".
- **Issue-linked specifications and the most recent months (adverse
  associations).** Locator: §5.6.12 and Table 8: issue-linked against no
  specification, defects +0.011 (p = 0.037) and rework +0.014 (p < 0.001).
  Locator: §5.6.10: in January to March 2026, rework +0.016 (p = 0.001).
- **Other outcomes and levels (no detected association).** Locator: §5.6.5.
  Quote: "specification rate has no relationship with either defect rate
  (Spearman ρ = −0.11, p = 0.27) or rework rate (ρ = −0.05, p = 0.64)"
  (98 repositories; the wording is the author's, and a nonsignificant
  correlation is not evidence of no relationship).
  Escaped defects are directionally adverse and not significant (§5.6.2).
- **Hardest tasks (adverse association).** Locator: §5.6.11. Quote: "In the
  top quintile, specifications are associated with substantially more defects
  and more rework".
- **No spec-driven tool output in the sample.** Locator: §6.3. Quote: "The
  sample contains no SDD tool output to measure, established two ways."

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REQ-1 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-09.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| What the text of a pull request cannot show | "we cannot observe whether a tool generated it or whether an agent consumed it"; "we cannot distinguish specifications written before implementation from descriptions written after" | Section 3, p. 3; Section 4.2.2, p. 6; Section 7.1 |
| Defects and rework in six subgroups | Human-only: defects +0.015 (p=0.003), rework +0.011 (p=0.004). High-AI repos: rework +0.018 (p=0.003), defects +0.010 (p=0.185). Low-AI: defects +0.019 (p=0.001), rework +0.009 (p=0.061). Zero-AI defects -0.016 (p=0.377) | Table 6, p. 13 |
| Variants with a linked issue | AI+issue: defects +0.014 (p=0.436), rework +0.017 (p=0.192). Human+issue: +0.012 (0.035), +0.013 (0.002). Top-20% quality issue: -0.007 (0.363), +0.019 (0.007). Issue vs ticket only: +0.007 (0.637), +0.026 (0.025) | Table 8, p. 15 |
| AI-tagged work, January to March 2026 | Defects +0.003 (p=0.822), rework +0.016 (p=0.212), interaction +0.011 (p=0.861); all pull requests: defects +0.004 (p=0.435) | Section 5.6.10, p. 15 |
| Largest and most complex changes | Top quintile defects / rework: churn +0.040 / +0.051; entropy +0.024 (p=0.057) / +0.039; JIT risk +0.028 / +0.039. Bottom 80% defects: +0.007, +0.000, +0.002, none significant. | Section 5.6.11, p. 15 |
| Defects by quality tier | Raw: high quality 12.6%, no spec 12.0%, ordinary 14.5%. Within author: high -0.4pp (p=0.566), ordinary +2.0pp (p<0.001) | Section 5.6.7, p. 14 |
| Other thresholds of quality | High quality vs no spec -0.006 (p=0.348; 1,117 authors); AI-tagged plus high quality -0.005 (p=0.790; 175 authors) | Table 7, p. 14 |
| Other levels of the model | Pooled OR 1.20 (defects), 1.18 (rework), both p<0.001. Logistic 0.067 (p=0.006) defects; 0.178 (p<0.001) rework with repository fixed effects, "persists" | Tables 4, 5, pp. 9-10 |
| Added value for predicting defects | Presence adds to the JIT model (p=0.003; delta R2 0.0002); quality adds nothing (p=0.142). Direction not stated. | Section 5.6.3, p. 12 |
| Quality scores and their agreement with people | Score distribution median 48, p75 58, p90 66; issue-linked median 50 vs description-only 47. Agreement with humans is significant on four dimensions (0.39-0.45), weak on error states, data contracts, acceptance criteria (0.17-0.22) | pp. 6, 13 |
| Time at which the specification was written | The paper defines the measure as a reference to "an upfront specification artifact" but states it "cannot distinguish specifications written before implementation from descriptions written after" | pp. 5-6 |

## Derived calculations

Recomputed by script from figures in the paper: 24,298 / 88,052 = 27.6%;
(11,348 + 7,252 + 5,112) / 24,298 = 97.6% by the three reference criteria
(the paper states 97.5%; summing the printed percentages 46.7 + 29.8 + 21.0
gives 97.5); 11,348 + 7,252 = 18,600 issue-linked pull requests, 76.5% of the
treatment; 100,247 − 12,195 = 88,052; 5,989 / 88,052 = 6.8%; 9,754 / 77,814 =
12.5%; 11,820 / 88,052 = 13.4%; 25,209 / 88,052 = 28.6%; 1 / 0.012 = 83 pull
requests per extra rework event; matched defect difference 14.7 − 15.2 = −0.5
points from the rounded rates against the stated −0.6. The paper reports no
interval for the matched estimates. A normal approximation from each estimate
and its p-value gives roughly [−1.4, +0.2] points for defects (−0.6, p =
0.133) and [−0.2, +1.2] points for rework (+0.5, p = 0.146); these are the
brief's approximations, affected by rounding, not figures from the paper.

## Source-author interpretation

Locator: §6.1. Quote: "The null admits two readings – specifications genuinely
have no effect, or a small protective effect is concealed by residual task
selection – and observational data cannot separate them." and "Any protective
effect is smaller than this study can detect." Locator: §7.1. Quote: "Our
result concerns specification artifacts in ordinary pull request workflows and
should not be read as a measurement of SDD tool adoption". Locator: §8. Quote:
"Specification presence proxies for task complexity, not quality improvement."

## Repository interpretation

The largest observational test located so far of whether an upfront specification
artifact goes with fewer defects or less rework. The paper says that it "cannot
distinguish specifications written before implementation from descriptions written
after" (§4.2.2); for pull requests linked to an issue, its closest proxy for a
specification written before the code, it finds the same pattern (§5.6.12). It detects
no protective association that survives correction: its only nominally significant
protective estimate, less rework in the 3,562 pull requests of repositories with no
detected AI use (−3.3 points, nominal p = 0.014; Table 6), is one of six subgroup tests
and fails the corrected threshold. Other estimates point in the protective direction
without reaching significance, among them the matched defect estimate (−0.6 points), the
high-quality tiers for defects and the size-only quality coefficient. Its
size-controlled within-author intervals lie wholly on the adverse side, which the author
attributes to developers specifying their hardest work; with just-in-time controls the
defect estimate loses significance (+0.006, p = 0.229) while rework stays adverse
(+0.009, p = 0.024). Three limits bound its use here. First, the treatment is almost
entirely the presence of an issue or ticket reference; it is not the remedy REQ-2
describes (independently grounded examples, acceptance oracles, traceability) and not
spec-driven tooling. Second, the matched estimates, which the author treats as primary,
are reported with p-values and no intervals. They show no detected difference; the
approximate intervals derived above leave room for a defect reduction of up to about 1.4
points on a base of about 15%, and for rework they leave room for a reduction of no more
than about 0.2 points. The title's "Do Not Reduce Defects" is stronger than the body,
which says a small protective effect cannot be excluded. Third, both outcomes are noisy
proxies (SZZ attribution; corrective titles on overlapping files), AI use is detected
with 24.2% recall, the sample was extended while no effect was evident, and all analyses
are post hoc. The paper's wording "indistinguishable" and "the null holds" is the
author's; this brief reads the matched results as no detected difference.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REQ-2 | Cannot distinguish (indirect; weak) | The treatment is a reference to an issue or ticket in 97.5% of cases, not independently grounded examples or oracles, and total effort is not measured. Within that weaker form, the rework estimates (size-controlled within-author interval +0.5 to +1.9 points; matched +0.5 points, the brief's approximate interval −0.2 to +1.2) weigh against a rework reduction larger than about 0.2 points, subject to confounding by indication and apart from one nominal subgroup estimate (−3.3 points where no AI use is detected). For defects the primary matched estimate (−0.6 points, p = 0.133) points in the claimed direction, is not significant, and does not exclude a reduction of up to about 1.4 points. The register's "may weaken REQ-2" is not adopted, because the intervention is not the card's remedy. |
| ALT-6b | Cannot distinguish (indirect; weak) | No benefit of the artifact is detected, which is what the card predicts for a remedy of little incremental value, but the remedy observed is not the one a C2 card specifies, cost is not measured, and nonsignificant matched differences are not evidence of no effect. |
| REQ-1 | Context (indirect; weak) | Specified pull requests are larger and touch older files, and their authors have fewer prior commits (median 64 against 116; §6.1); the author reads specification presence as a marker of task complexity. Nothing is measured about unresolved assumptions. |

**Source hypothesis comparison.** REQ-2 predicts fewer propagated errors and
less rework where requirements are grounded and checked before
implementation; ALT-6b predicts too little benefit to justify the step. The
source observes no benefit that survives correction from the presence or the
scored quality of a specification artifact, with unmatched associations in
the adverse direction that matching removes. That is closer to what ALT-6b predicts than
to what REQ-2 predicts, but for a different and weaker intervention than
either card names, in an observational design whose author says it cannot
separate no effect from a small effect hidden by task selection. It therefore
does not decide between them.

## Source strength

- Source kind: study (peer-reviewed symposium paper, practice track).
- Design (studies): observational with controls for both the matched and
  the within-author estimates. Within-author fixed effects
  and propensity score matching on pull-request risk features; no
  manipulation.
- Selection: Major concern. Purposive sample of open-source repositories,
  enriched for specification practice; sample extended while no effect was
  evident (§4.1.1); quality scores on a non-random subsample.
- Confounding: Major concern for the matched and the within-author
  estimates alike. Confounding by indication (harder tasks get
  specifications) is the author's own explanation of the raw association;
  matching addresses measured complexity only, and task selection within a
  developer remains (§7.2).
- Measurement validity: Major concern. Treatment is issue or ticket reference
  presence; defects come from basic SZZ, for which the paper cites 46–71%
  misattribution; rework is inferred from titles and file overlap; AI tagging
  has 24.2% recall; quality scores agree only moderately with human ratings
  on 38 pull requests.
- Precision and reported uncertainty: Minor concern for the matched
  estimates, which the author treats as primary: they carry p-values only,
  with no interval or standard error (§5.1, §5.6.9). Minor concern for the
  within-author estimates: large sample and narrow intervals (for example
  [+0.005, +0.024] for defects, Table 4), but no correction across the five
  hypotheses, and analyses are post hoc (§7.4); the same limits apply to the
  matched estimates.
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: no funding or conflict statement was found in the front
  matter or the end matter of the proceedings PDF; read in the original on
  2026-12-17; not recorded elsewhere in this brief. The author is an
  independent researcher; the paper names no employer, client or sponsor, so
  no vendor or sponsor link is visible.
- Transparency of data, method or code: No concern. Dataset and replication
  package are deposited (not opened).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): observational with controls;
  three major concerns (selection, confounding, measurement) for the matched
  and for the within-author estimates alike.

## What the source does not establish

That specifications have no effect on defects or rework (no equivalence test
and no interval on the primary estimates); anything about spec-driven tools,
whose output no sampled repository commits; anything about independently
grounded acceptance tests; effects in commercial or private development;
effects in agentic workflows, which the author says are barely represented;
the cost of writing specifications.

## Limitations, conflicts and external validity

Author (§7): the distance between a specification artifact and spec-driven
development; artifacts against thinking; agentic workflows not observable;
SZZ noise possibly differential; confounding by indication; LLM-applied
quality rubric with limited validation; possibly contaminated control group;
AI detection by voluntary tagging; open-source only; purposive sample; no
correction across hypotheses; post hoc analyses with a sample size not fixed
in advance. No funding statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 4. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of REQ-1 and REQ-2 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.
  State on 2026-12-29, after every row of REQ-1 was labelled again (#236,
  step 5): REQ-1: `Not informative` (`no-exposure`) / `Weak`. The matrices hold
  the current labels.

## Repository integration audit

- Source ID and exact version: P-2026-21, published version (2026-10-05), read
  2026-12-15.
- Search on 2026-12-15: "ESEM.2026.84", "Brenn Hill", "19415187",
  "Specification Artifacts in Open-Source" across `report/`, `README.md`,
  `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md`. No use
  before this PR, at `7ef572e` and at the base `0c19007`; the #147 discovery
  records mention the candidate. Source P-2026-20 cites an earlier version of
  this study, an SSRN working paper under a different title (its reference
  [28]), not the proceedings paper.
- Trace and script: [batch 4 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-4-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 4 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `cf32e1c`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-4-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `407f536`): **Corrections required**, one
  material finding;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-4-review-2.md).
  Its findings are applied in this text and have not been reviewed again.
- Second `Corrections required` on this change: the maintainer decides what
  follows.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
