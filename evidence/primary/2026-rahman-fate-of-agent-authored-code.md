+++
source_ids = ["P-2026-24"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Rahman, Begoug and Shihab: how long lines from merged agent pull requests stay unmodified, against human lines in the same repositories

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2601.16809 lists v3 (14 November 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 7

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K41, routed "Accept for Flow A" in the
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
Montréal). *Will It Survive? Deciphering the Fate of AI Agent-Authored Code in
Open Source*. [arXiv:2601.16809v3](https://arxiv.org/abs/2601.16809v3), 14
November 2026 (v1: 23 January 2026; v2: 12 November 2026). The arXiv comment
field says: "This paper has been submitted to a conference and is currently
under review". The PDF uses an ACM template with placeholder venue text. Not
peer reviewed as far as the text shows.

Version note: the C2 Candidate Register screened "arXiv v2, 13 November 2026
(v1 26 January 2026)" at abstract depth. The abstract page read on 2026-12-15
lists v3 as current and gives the dates above. This brief reviews **v3**; v1
and v2 were not read, so what changed between versions is not known.

Dependence note: [P-2026-25](2026-rahman-survival-measurement-choices.md) is
by the same three authors, on the same cohort, and re-measures the survival
and intent results reported here. The two are one evidence family and must
not be counted as independent observations. Where the two disagree, the later
paper states that it uses a more accurate line tracker and wider intervals;
see that brief.

**P-2026-24; primary empirical research; observational comparison of merged
code within repositories.** Reviewed object: arXiv **v3**. Read on 2026-12-15:
the abstract page and the v3 PDF (12 pages), downloaded with `curl` and
converted with `pdftotext` in both modes. Read in full: sections 1 to 9, the
Data Availability and Acknowledgement paragraphs, Tables 1 to 5 and the
captions and printed numbers of Figures 1 and 2. The reference list was not
read. The replication package was not opened.

## Research question, design and population

Question (§1): "Is agent-attributed code modified sooner than human code?"
(RQ1), with RQ2 on the intent of later modifications and RQ3 on predicting
modification at merge time.

- **Data (§2.1).** The AIDev dataset of pull requests (PRs) opened by five
  coding agents on GitHub up to 1 August 2025, and 6,618 human PRs created
  between January and June 2025. A filtering funnel (Table 1) keeps
  repositories with both agent and human PRs that meet published criteria for
  engineered projects. "The mined cohort contains 2,802 merged PRs in 215
  repositories: 1,470 agent-attributed PRs (492 from Copilot, 491 from Codex,
  412 from Devin, 44 from Cursor and 31 from Claude Code) and 1,332 human PRs."
  The main analysis uses 2,794 PRs and 648,959 added lines outside vendored
  and generated paths.
- **Exposure.** Attribution of a PR to an agent by PR-level signals in AIDev
  (branch prefix, bot account, co-author line). An audit of 325 agent PRs by
  the first author, 100 of them also by a second rater, checks it.
- **Groups (§2.1.4).** "Supervised assistants" (Copilot, Codex, Cursor, Claude
  Code) and Devin, each against human PRs. "We acknowledge that the tiers
  describe how the agents are offered, not how each PR was supervised."
- **Outcome (§2.2).** Time from merge until a later commit on the default
  branch "changes or deletes" an added line; unmodified lines are censored on
  31 December 2025, so every line is followed for at least five months. "A
  modification event is neutral. It does not imply a defect".
- **Model (§3.2).** Cox regression stratified by repository, adjusted for the
  PR's added lines and changed files, standard errors clustered by PR. The
  primary design weights each line by the inverse of the number of lines in
  its PR, so that every PR counts once.
- **Intent (§4.2).** Keyword rules on commit messages, not checked against
  manual labels.
- **Not measured.** Effort or cost of any later change, defects, coupling or
  dependencies, review effort, and who made the later changes.

## Directly observed findings

- **Primary result: agent-attributed lines are modified later (favourable to
  agent code).** Locator: §3.3 and Table 3. Quote: "agent-attributed lines are
  modified later than human lines in the same repository (HR = 0.83 [0.75,
  0.93], 𝑝 = 0.001)". By the end of the window 28.0% of agent-attributed and
  34.5% of human lines are modified (PR-weighted), "a difference of −6.5
  percentage points (pp) [−10.7, −1.7]".
- **The difference comes from the supervised assistants, not Devin.** Locator:
  §3.3. Quote: "This difference comes from the supervised assistants (HR =
  0.76 [0.65, 0.87], 𝑝 < 0.001), whereas Devin does not differ from human code
  (HR = 0.95 [0.82, 1.11], 𝑝 = 0.53)." Per agent (Table 4): Copilot 0.75 [0.59,
  0.94], Codex 0.69 [0.57, 0.84], Cursor 1.81 [0.91, 3.60], Claude Code 1.66
  [0.81, 3.41], Devin 0.96 [0.82, 1.11].
- **Without PR weighting no difference is significant in the Table 3 designs
  (null).** Locator: §3.3
  and Table 3. Quote: "However, without weighting, no difference is
  significant." Unweighted line estimates: all agents 0.91 [0.69, 1.20],
  supervised 0.80 [0.60, 1.07], Devin 1.06 [0.65, 1.71].
- **No difference in the first two weeks.** Locator: §3.3. Quote: "the agent
  HR is 1.01 [0.83, 1.23] in the first 14 days, 0.85 [0.72, 1.01] from day 14
  to day 90 and 0.65 [0.53, 0.80] afterwards." Within 14 days "8.3% of
  supervised-assistant lines, 12.0% of Devin lines and 9.6% of human lines are
  modified (PR-weighted)." The proportional hazards assumption is rejected (p
  < 0.001).
- **Mean time unmodified does not differ (null).** Locator: §3.3. Quote:
  "within 90 days agent-attributed lines stay unmodified only 0.8 days longer
  on average than human lines [−2.3, 3.8], and 2.2 days longer within 150 days
  [−3.4, 7.9], neither of which is significant."
- **Calendar time is not separated from the agent (limits the result).**
  Locator: §3.3. Quote: "when we stratify by repository and merge month, the
  supervised-assistant HR is 0.96 [0.74, 1.24]. Only 128 of the 657 strata
  contain both agent and human PRs, so this estimate is imprecise."
  Supervised-assistant PRs were merged later (median 18 June 2025, against 9
  April for human and Devin PRs).
- **Among PRs merged from mid-May 2025, both tiers are modified later
  (favourable to agent code; smaller cohort).** Locator: §3.3, Calendar time.
  Quote: "When we keep only the PRs merged on or after May 16, 2025, the
  release of Codex [48], instead of the full cohort, the HR is 0.70 [0.57,
  0.84] for agent-attributed code, 0.73 [0.58, 0.92] for the supervised
  assistants and 0.61 [0.44, 0.84] for Devin, although only 133 Devin PRs
  remain." The authors conclude that "the difference between the tiers in the
  full cohort may partly reflect when their PRs were merged."
- **File history explains about a quarter of the difference; task type does
  not explain it.**
  Locator: §3.3. Quote: "Adjusting for the history of each line’s file moves
  the agent HR to 0.88 [0.79, 0.98] and the supervised-assistant HR to 0.81
  [0.70, 0.93]. About a quarter of the difference is explained by the files
  that the PRs change, but the difference remains." Within repository and task
  type: "Without weighting, the supervised-assistant difference is now
  significant (0.77 [0.61, 0.96])." The authors conclude: "The difference
  therefore does not come from the tasks that the supervised assistants are
  given." §6.2: 35.6% of supervised-assistant lines
  are in test files, against 24.1% of human lines, and test lines are modified
  later.
- **Hunks: one adverse estimate for Devin.** Locator: §3.3. Quote: "Without
  weighting, Devin hunks are modified sooner (HR = 1.24 [1.00, 1.53], 𝑝 =
  0.049)." With weighting the Devin hunk estimate is 1.11 [0.98, 1.26]; at the
  file level no group differs. The paper's summary statements (RQ1 Summary, §6.1, §9)
  say agent-attributed code is not modified sooner "in any design we
  examined"; this unweighted hunk estimate is in the other direction, and
  the paper does not reconcile it with that statement. The 12.0% against 9.6%
  of lines modified within two weeks for Devin is a descriptive share without
  a test; in the split follow-up "Devin does not differ from human code in
  any period", and §6.5 says the share "may reflect when its PRs were
  merged".
- **Attribution audit.** Locator: §2.1.5. Quote: "Of the 325 audited PRs, 218
  (67.1% [61.8, 72.0]) are labeled agent, 71 (21.8%) mixed, 20 (6.2%) human
  and 16 (4.9%) unclear, so the agent made substantive changes in 88.9% of
  them." Within the cohort the share is 87.3% [82.3, 91.1] (82.8% for the
  supervised assistants). The 136 audited PRs labelled agent give 0.89 [0.64,
  1.23].
- **Intent of later changes is similar under keyword rules.** Locator: §4.3
  and Table 5. Quote: "The distributions differ statistically (𝜒 2 = 39.1, 𝑑 𝑓
  = 4, 𝑝 < 0.001), but the effect size is negligible (Cramér’s V = 0.080)."
  Corrective commits: 35.6% for agent-attributed against 32.5% for human code
  (standardised residual +1.59).
- **The intent result depends on the matching rule.** Locator: §4.3. Quote:
  "substring matching changes the result. It doubles the effect size (V =
  0.155), and the preventive share becomes 29.7% for agent-attributed and
  18.8% for human code".
- **File history predicts modification better than code content.** Locator:
  §5.3. Quote: "the logistic regression baseline on the size of the file and
  its changes in the previous three months performs clearly better (AUC-ROC
  0.78, AUC-PR 0.93)", against about 0.70 for models on code tokens; timing is
  predicted "only weakly" (Macro F1 about 0.31 against 0.25 for a random
  guess).

## Derived calculations

Recomputed by script. 492 + 491 + 412 + 44 + 31 = 1,470 agent PRs and 1,470 +
1,332 = 2,802. Table 4's PR counts (489, 491, 44, 31, 412, 1,327) sum to
2,794, the main-analysis count, so the eight PRs that add only vendored or
generated lines are three Copilot and five human PRs. Audit labels: 218 + 71 +
20 + 16 = 325; (218 + 71) / 325 = 88.9%. Lines at risk on day 0 in Figure 1:
382,042 + 179,124 + 87,793 = 648,959. Intent observations: 2,347 + 3,765 =
6,112. 28.0 − 34.5 = −6.5 points.

Devin's unweighted line rate (23.6%) is far below its PR-weighted rate
(38.0%). The note to Table 2 gives the reason: "because its large PRs are
modified less often than its small ones, and its largest PR adds 41.6% of its
lines."

Two Devin estimates differ in the second decimal: 0.95 [0.82, 1.11] in Table
3 and the text, 0.96 [0.82, 1.11] in Table 4. §3.2 describes one model with
an indicator per tier and another with an indicator per agent; the two tables
may come from these two models, which the paper does not say at the tables.

## Source-author interpretation

Abstract (verbatim): "Our findings suggest that agent code is not disposable,
but whether it survives longer than human code depends on the agent, on when
the code was merged and on how the comparison is computed." §6.1: "Survival
also does not imply quality, since stable code may lie in rarely changed
parts of the system. However, RQ2 shows that agent-attributed code is
modified for much the same reasons as human code, so we see no sign that its
defects surface later within our observation window." (RQ2 rests on keyword
rules; P-2026-25 reports that its keyword rules agree with manual labels at
kappa 0.38.) §6.2 offers an untested explanation for the tier
difference: "We did not measure ownership, so this explanation remains a
hypothesis."

## Repository interpretation

In 215 open-source repositories, lines added by merged agent-attributed PRs
were not changed sooner than lines added by merged human PRs in the same
repositories. Whether they were changed later depends on the weighting, the
agent and the period. The result is significant when every PR counts once and
for Copilot and Codex. It is not significant when every line counts once
(except within repository and task type, 0.77 [0.61, 0.96] for the supervised
assistants), not for Devin over the whole period, and not in the first two
weeks. Among PRs merged from 16 May 2025 both tiers, Devin included, are
modified later; but when repository and merge month are held fixed together
the supervised-assistant estimate is 0.96 [0.74, 1.24]. Calendar time and
agent are therefore not separated.

The outcome is the first change to a line. It is not the effort of a later
change, and the authors call it neutral. A line can stay unchanged because it
works, because it sits in a rarely changed place, or because nobody has yet
looked. The paper does not measure coupling, dependencies or the cost of
changing the surrounding code, so it does not observe the exposure or the
endpoint that DES-1 names. It bears on a neighbouring, narrower claim that the
authors call the "disposable code hypothesis", which they derive themselves
from an industry report.

The comparison is among merged PRs only, so it describes code that passed
each project's review. Tasks may differ between agent and human PRs within a
repository; task type from PR titles is adjusted for, difficulty is not. The
same authors' later paper (P-2026-25) re-measures this cohort and reports
that this paper's line tracker counts some moved or renamed lines as modified
and that intervals clustered by PR are narrower than intervals clustered by
repository; the estimates here should be read with that paper.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| DES-1 | Cannot distinguish (indirect; weak) | The card predicts that faster implementation raises later change or maintenance effort through coupling that assessment and ownership do not keep up with. The source observes that merged agent-attributed lines are not modified sooner than human lines in the same repositories, and for Copilot and Codex later when PRs are weighted equally. That is against a simple reading in which agent code needs earlier rework, but neither coupling nor later effort is measured, and the card says "Static complexity alone measures neither human load nor money-valued debt"; time to first change of a line is a weaker proxy still. The register's "May weaken DES-1" is not adopted as a direction. |
| ALT-1 | Cannot distinguish (indirect; weak) | Adequate existing capability would predict that reviewed, merged agent code holds up like human code. The survival result is in that direction for one proxy, among merged PRs only. It does not show the work done to get there (review, rejected PRs) or any later effort, so it does not show adequacy. |
| ALT-3 | Context | The verdict changes with how units are counted (per line or per PR) and, for intent, with the keyword matching rule. This is evidence that counting practice moves conclusions in this literature, not a test of the card's activity-to-output claim. |
| ALT-5 | Context | Agent tiers were merged in different months. Among PRs merged from 16 May 2025 both tiers are modified later than human code (Devin 0.61 [0.44, 0.84], 133 PRs), so the tier difference may partly reflect timing, as the authors say; within repository and merge month the supervised-assistant estimate is not confirmed (0.96 [0.74, 1.24]). Only merged PRs enter, and which projects adopt which agent is not random. |
| DEBT-1 | Context | The card states: "Changed lines, short-term rework and throwaway code are not debt stock". The source measures changed lines, so by the card's own wording it does not measure the obligation the card is about. |

**Source hypothesis comparison.** DES-1 predicts more later change or
maintenance effort where implementation outruns architectural assessment;
ALT-1 predicts that existing review and ownership are enough. Both are
compatible with merged agent lines being changed no sooner than human lines:
under DES-1 the cost could appear as effort in other files or as changes that
are harder to make, which this design does not see; under ALT-1 nothing
further is expected. The source rules out one adverse pattern (early rework of
merged agent lines, in this cohort and window) without deciding between the
two.

## Source strength

- Source kind: study (preprint under review; not peer reviewed as far as the
  text shows).
- Design (studies): observational with controls. Survival comparison of
  agent-attributed and human lines within repositories, adjusted for PR size,
  with sensitivity analyses.
- Selection: Minor concern. The funnel from 116,211 repositories to 215 is
  reported step by step (Table 1); only merged PRs are followed, as the
  authors state; 359 merged PRs could not be located and two repositories
  could not be mined.
- Confounding: Major concern. Observational; task difficulty is uncontrolled;
  supervised-assistant PRs were merged about ten weeks later than human PRs,
  and the estimate stratified by repository and merge month is 0.96 [0.74,
  1.24]; adjusting for file history explains about a quarter of the
  difference; the tiers describe products, not how each PR was supervised.
- Measurement validity: Major concern. The line tracker counts some
  unchanged code as modified (P-2026-25: 93.3% of its "modified" claims
  correct, §4.5; 26,963 lines it records as modified are retained under
  identity tracking, in a sample of 1,000 of them 88.6% renamed, moved or
  copied, §5.2; the two papers describe the tracker's handling of renamed
  files differently, this one saying it "follows the lines of a renamed
  file"); attribution is by PR-level
  signals (the agent made substantive changes in 87.3% of audited cohort PRs,
  and human PRs may contain undisclosed AI-assisted code); the authors "did
  not verify" that the tracker's treatment of moved blocks affects both
  groups alike; the intent classifier was not validated against manual
  labels. That the outcome is a proxy for later effort is a matter of fit to
  the hypothesis, recorded in the cards above.
- Precision and reported uncertainty: Minor concern. Intervals are reported for the survival results (the intent comparison
  gives a chi-square statistic and Cramér's V without an interval); standard errors are clustered by PR, not by repository; Cursor
  and Claude Code have fewer than 50 PRs each; many sensitivity analyses
  without correction, which the authors acknowledge.
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: the paper has no funding or conflict statement (its
  Acknowledgement section concerns AI-assisted manuscript revision only).
  University authors; no vendor or sponsor link is visible.
- Transparency of data, method or code: Minor concern. The source data are a
  public dataset and the paper says data, audit and scripts are available at
  an anonymised link; the link was not opened in this review.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): observational with controls;
  two major concerns.

## What the source does not establish

That agent code costs less, or no more, to maintain than human code; anything
about coupling, dependencies or architecture; that code which stays unchanged
is sound; anything about agent code that was not merged; effects in
closed-source projects or for agents released after August 2025; that the
longer survival of Copilot and Codex lines is caused by the agent as distinct
from when and where their PRs were merged.

## Limitations, conflicts and external validity

Authors (§7): the cohort contains merged PRs only, "so our results describe
the code that passed review, not all the code that agents write." "Our many sensitivity analyses increase the chance of a spurious significant
result." "Our findings may not generalize beyond our 215 repositories, for
example to small or closed-source projects, or to agents released after
August 2025." On intent: "we did not validate our classifier against manual
labels. Therefore, RQ2 compares coarse intent profiles, and its corrective
shares should not be read as defect rates." The Acknowledgement says AI tools
(Claude and Grammarly) assisted manuscript revision. No funding statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 7. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of DES-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2026-24, arXiv v3 (2026-11-14), read
  2026-12-15.
- Search on 2026-12-15: "2601.16809", "Will It Survive", "Rahman", "Begoug"
  across `report/`, `README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` at the base
  `022a710`. No use before this PR; the #147 discovery records mention the
  candidate.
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
