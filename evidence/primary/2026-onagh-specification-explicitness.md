+++
source_ids = ["P-2026-19"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Onagh and Nayebi: how explicit a specification must be before an LLM writes the code

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 2 passages that were wrong, imprecise
or out of date are corrected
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

- Version check on 2026-12-16: arXiv 2611.20195 lists v1 (15 November 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-12, #147 C2 intake batch 2

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K50, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-review-2.md),
which followed the corrections from review 1. See the
[batch 2 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-implementation.md).

## Citation, version and access

Elmira Onagh and Maleknaz Nayebi (York University). *How Specification
Explicitness Shapes Failure in LLM-Generated Code*.
[arXiv:2611.20195v1](https://arxiv.org/abs/2611.20195v1), 15 November 2026, the
only version listed on 2026-12-12. The arXiv comments field says "Accepted to
ICSE 2026" and the manuscript is marked "Authors' preprint of ICSE 2026
accepted paper"; the publisher's page was not opened, so the venue, its year
and the published version are not confirmed. The source itself gives
conflicting signals: the replication repository cited as reference [122] has
"ICSE2027" in its address, §XII says the data "will be archived on Zenodo upon
acceptance", and v1 is dated after ICSE 2026 took place.

**P-2026-19; primary empirical research; controlled between-subjects experiment.**
Reviewed object: arXiv **v1**. Read on 2026-12-12: the abstract page and the v1 PDF (15
pages), downloaded with `curl` and converted with `pdftotext` in both modes; the text to
the end of the conclusion was read. Figures 4 and 6 to 8 were read as images on
2026-12-31; the replication package was not opened.

## Research question, design and population

RQ1 (verbatim): "How does specification explicitness shape failure structure in
LLM-assisted development?" RQ2: which requirement elements predict
correctness. RQ3: regression after a requirement change. RQ4: how well
participants predict the correctness of the generated code.

- **Participants (§III-C).** 72 of 76 respondents from a convenience sample of
  300 people who had taken requirements engineering coursework in the last five
  years; unpaid. The paper calls them developers.
- **Design.** Stratified random assignment by self-reported Python skill and LLM
  familiarity to three conditions crossed with two tasks, 12 per cell. G1: no written
  specification. G2: a structured template (goal, inputs, outputs, acceptance criteria,
  constraints, assumptions). G3: a longer template with goal, inputs, outputs,
  functional requirements, constraints, invariants, negative requirements, edge cases
  and tie-breaking rules; as printed (Figure 4) it has no field for acceptance criteria
  and no separate field for assumptions (the "Inputs" field asks for them), although the
  text (§III-B) numbers its items as if added to those of G2.
- **Tasks.** Two Python functions, "solvable within one hour but contained
  latent requirement ambiguities that had to be specified to avoid failures".
  Participants used the free version of ChatGPT-4o and wrote at least five
  tests. Phase II added one requirement with global impact.
- **Outcome.** 33 hidden tests per task, written by the authors "based on
  stated functionality in description (Fig. 2) and plausible domain rules", each
  labelled with one failure class: constraint omission, invariant violation,
  tie-breaking, edge case or unsupported assumption. Participants predicted
  their hidden-test result on a five-point scale.

## Directly observed findings

- **Failures (RQ1; favourable for the fullest template).** Table I: mean failed
  hidden tests of 33: G1 21.54, G2 19.67, G3 11.38. ANOVA across groups
  F(2, 69) = 26.77, p < 0.001. Task-adjusted negative binomial model: G3
  against G1 "IRR = 0.48, 95% CI [0.24, 0.93], p = 0.029", with a
  Holm-adjusted p of 0.205; G2 against G1 IRR 0.95 [0.50, 1.82].
- **Full correctness (rare everywhere).** One submission of 72 passed all 33
  tests (in G3).
- **Failure classes.** Normalised failure shares fell most for invariant
  violations (92.71% in G1, 31.46% in G3) and unsupported assumptions (58.33%,
  23.61%); tie-breaking failures were 8.33% in G1 and zero in G2 and G3.
- **Elements (RQ2; associative).** Odds ratios for hidden-test success:
  functional requirements 2.80, invariants 2.62, negative requirements 2.62,
  tie-breaking rules 1.99, exception handling 1.48; constraints 1.36 (not
  significant); acceptance criteria 0.37. The authors read RQ2 "as associative
  rather than causal".
- **Regression after change (RQ3; adverse in occurrence).** Eight of 72
  submissions regressed: 2 of 24 in G1, 2 of 24 in G2, 4 of 24 in G3 (odds
  ratio 2.22 [0.39, 17.35]). Mean pass-to-fail transitions: 0.08, 0.38, 0.17.
- **Calibration (RQ4; direction reverses).** Table IV, predicted minus actual
  in percentage points: Phase I G1 +22.78, G2 +5.65, G3 −22.20; Phase II G1
  +22.73, G2 −17.43, G3 −18.22.
- **Process checks.** Prompt count and length did not explain the group
  differences. Within G2 and G3, participants who carried more of their
  specification into prompts failed fewer tests (14.06 against 19.46), not
  significantly (IRR 0.76 [0.32, 1.83]).
- **Not reported.** Time spent, including time to write the specifications.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REQ-1 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-09.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Calibration table, column "Act." | "Act." (mean categories on a five-point scale) Phase I: G1 2.13, G2 2.55, G3 3.71. Phase II: G1 2.33, G2 3.96, G3 4.13. No test is reported. | Table IV, p. 8 |
| Participants' own tests | Before submitting, participants "confirmed that their code passed their own tests". No result on those tests is reported, while hidden tests failed. | Section III-D, pp. 3-4 |
| Spread of the failures | G3 median about 11 failures, box about 3-16, whiskers 0 to 33 (33 = every test). G1 and G2 medians about 21 and 19, narrow ranges. Constraint-omission proportions overlap heavily (medians about 0.80, 0.67, 0.64) | Fig. 6a, 6c, p. 6 |
| Failure types and diversity | Edge-case failures 48.15 / 47.92 / 31.02; constraint omission in G3 51.36; invariant violation in G2 85.42. Diversity F(2,69)=10.46, p<0.001; G3 below G1 and G2 (p<0.001); G1 vs G2 p=0.978. | Table I and Section VII-A, p. 6 |
| Failures by element of the specification | Risk differences by element and failure class. Acceptance criteria: -0.32 (invariants), -0.32 (unsupported assumptions), -0.08 (edge cases). Invariants and negative requirements: 0.35. Exception handling: -0.06 (edge cases) | Fig. 7, p. 7 |
| Reuse of the specification in prompts | G3 prompts referenced 60.0% of specified elements, G2 45.0%. Higher reuse: failure diversity 3.51 vs 3.85; calibration gap 7.77 points lower, 95% CI [-14.65, -0.89], p=0.027; "did not explain" the regression pattern. | Section VIII-C, Fig. 8, p. 9 |
| Prompts and words written | 341 prompts in Phase I, 377 in Phase II; words per participant 598.6 to 937.1; debugging prompts 0.94 to 0.45, code-generation 1.51 to 2.01; "G3 participants used fewer debugging prompts than the other conditions" | Section VIII-B, pp. 8-9 |
| Predicted correctness, mixed model | Mixed model: G2 vs G1 Phase I -13.20 [-28.73, 2.34], p=0.154; G2 x Phase II -24.75 [-41.54, -7.96], p=0.015; G3 x Phase II 0.01 [-16.69, 16.72]; Phase II vs I (G1) 3.30. | Table IV, p. 8 |
| Who wrote the specifications and what the model was used for | The paper does not say that the specifications were drafted with AI: G2/G3 participants were "required to complete" a template; ChatGPT-4o is named "for reasoning, coding, debugging, and test generation". "participants were not allowed to introduce new behavior without first updating the specification". "Ask questions / clarify" is a listed LLM activity. | Sections III-B, III-D; Fig. 1; pp. 2-4 |
| Regressions after the change | Regression rate G1 0.58%, G2 2.38%, G3 0.70%. G2 vs G1 OR 1.00 [0.11, 8.99]. With covariates, OR 0.96 (G2) and 2.38 (G3) | Table III and Section VIII, p. 8 |
| Fields of the G3 template | The G3 template has Goal, Inputs, Outputs, Functional Reqs, Constraints, Invariants, Negative Reqs, Edge Cases, Tie-Breaking Rules. It has no Acceptance Criteria and no Assumptions field (assumptions appear only inside "Inputs"). The text numbers G3's items (v)-(viii), as if added to G2's (i)-(iv), so the source is not consistent. | Fig. 4 and Section III-B, pp. 3-4 |

## Derived calculations

Recomputed by script: (21.54 − 11.38) / 21.54 = 47.2%; (21.54 − 19.67) / 21.54
= 8.7%; failure-mode diversity (4.04 − 3.21) / 4.04 = 20.5%; invariant
violations (92.71 − 31.46) / 92.71 = 66.1%; unsupported assumptions (58.33 −
23.61) / 58.33 = 59.5%; (0.38 − 0.17) / 0.38 = 55.3%; (2.38 − 0.70) / 2.38 =
70.6%. All match the paper. Even in G3, 11.38 / 33 = 34% of hidden tests failed
on average. The absolute calibration gap of G3 in Phase I (22.20) is about the
same size as that of G1 (22.78), with the opposite sign. Approximate check of
the two RQ1 analyses, by the author and by reviewer 1 independently: the group
means with n = 24 and F(2, 69) = 26.77 give a within-group standard deviation
of about 5.1 failures, which for the ratio 11.38 / 21.54 = 0.53 implies an
interval of roughly [0.43, 0.65] under a normal approximation, against the
printed [0.24, 0.93] for the adjusted ratio of 0.48. The paper's model is a
negative binomial with task adjustment, so the two need not agree exactly, but
the gap is not explained.

## Source-author interpretation

Abstract (verbatim): "Lightweight structure barely helped, while explicit
behavioral obligations nearly halved failures, made regressions shallower, and
improved calibration." The authors conclude that specification explicitness "is
a control mechanism" and that obligations must be kept synchronised across
specification, prompts, tests and code.

## Repository interpretation

A randomised experiment showing a large difference between conditions on the
authors' hidden tests. Three limits bound its use. First, the tasks were built
with latent ambiguities, and the hidden tests encode the authors' "plausible
domain rules" under class labels (constraints, invariants, edge cases,
tie-breaking) that the G3 template asks participants to write down; the fifth
class, unsupported assumptions, has a field of its own only in the G2
template; the experiment therefore shows that prompting
people to think about those classes brings their solutions closer to the
authors' intended behaviour, in a setting where no stakeholder could be asked.
Naming a class was not enough by itself: the G2 template also names
constraints and assumptions, and G2 gained little on those classes
(constraint omission 76.49% to 71.06%, unsupported assumptions 58.33% to
49.54%). Second, the adjusted estimate is not significant after the paper's
own multiplicity correction, while the unadjusted group test is. The two
analyses do not sit easily together: group means of 21.54 and 11.38 with an
ANOVA of F(2, 69) = 26.77 imply a much narrower interval than the printed
[0.24, 0.93], and the paper does not explain the difference, so this brief
treats neither analysis as the more reliable one. Third, "improved
calibration" is not what Table IV shows for G3. These are different
participants, not one group over time: G1 over-estimated by about 23 points,
while G3 under-estimated by about 22 (Phase I) and 18 (Phase II). The authors'
own contrast for G3 against G1 in Phase I, −45.33 points [−60.87, −29.80], is
a shift in sign, not a gain in accuracy; only G2 in Phase I was close to
calibrated. The G1 result is the clearest finding for this
repository: people who prompted without writing obligations down believed
their generated code was much more correct than it was, in both phases. Cost
is unmeasured: the paper reports no time for writing the specifications.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REQ-1 | Supports (within scope; indirect; weak) | With requirements left implicit, generated code failed about two thirds of hidden behavioural checks and participants over-estimated its correctness by about 23 points: unresolved assumptions went into the implementation unnoticed. The comparison is between specification levels with the LLM always present, so it does not show that fast drafting increases the problem relative to work without an LLM, and semantic rework is not measured. Unlike the batch 1 sources entered as `Context`, this one observes the step from unresolved assumptions to wrong behaviour that the author does not notice. |
| REQ-2 | Supports (partial; indirect; weak) | Writing constraints, invariants, negative requirements and edge cases before generation roughly halved hidden-test failures (significance lost after correction). A person states the obligations before generation and the generated implementation itself is checked against hidden behavioural tests (in P-2026-18 the outcome is bug detection by the agent's own tests, and the contract is the agent's own), which is why this is entered as support where P-2026-18 is `Context`. The support is partial: the obligations were the participant's own, not independently grounded; effort was not measured, so "at acceptable total effort" is untested; regressions after a change were more frequent, though shallower. |
| ALT-6b | Cannot distinguish | The source compares two remedies with unchanged AI-assisted practice but reports no time or cost for either, so the fullest template's incremental value net of cost cannot be judged. Within scope, the lighter template's estimate was small and imprecise (8.7% fewer failures; IRR 0.95 [0.50, 1.82]); it neither shows nor excludes a meaningful benefit. |
| ALT-1 | Weakens (within scope; indirect; weak) | The model did not infer the missing obligations by itself: unstructured and lightly structured prompting left about 60–65% of hidden tests failing. |
| TST-1 | Context (indirect; weak) | Participants' own tests passed while hidden tests failed, with over-confidence in G1; tests and code came from the same understanding. No independent-check baseline. |

**Source hypothesis comparison.** ALT-1 predicts that a capable model fills
gaps in a loose specification adequately; REQ-1 predicts that gaps become
wrong behaviour that the author does not notice. The source observes many
failures and over-confidence without explicit obligations and far fewer
failures with them, which favours REQ-1's account of the mechanism over ALT-1
in this setting. It cannot say how often real requirements contain such gaps,
because the tasks were designed to contain them. On the remedy's incremental
value (ALT-6b), the lightweight template's estimate was small and imprecise,
and the fullest one's large but not significant after the paper's correction;
with no time or cost reported the source
cannot say whether either is worth its cost. Every row is an indirect fit by
the caveats given, so each derives weak strength under the rubric although
the design is randomised with one major concern.

## Source strength

- Source kind: study.
- Design (studies): randomised. Stratified random assignment to three
  conditions, blocked by task (§III-C).
- Selection: Minor concern. Convenience sample of people with requirements
  coursework, unpaid; 72 of 76 completed.
- Confounding: Minor concern. Randomised, but the treatment bundles the
  template with specification work, "including planning and reflection" (§X).
  Session timing was the same across groups, so time spent on the
  specification is not separated from coding time and is not reported.
- Measurement validity: Major concern. Hidden tests encode the authors'
  unstated intended rules for deliberately ambiguous tasks, labelled with
  classes of which the G3 template names four (the G2 template names two and
  G2 gained little); five-point predictions are mapped to range
  midpoints.
- Precision and reported uncertainty: Minor concern. Intervals are reported;
  24 per condition; the adjusted main contrast is not significant after
  correction and its interval is much wider than the group means and ANOVA
  suggest, unexplained; eight regression events.
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: no funding statement was found, and no acknowledgement or
  conflict statement either (read in the original on 2026-12-17, v1 PDF,
  front and end matter; not recorded elsewhere in this brief). Academic
  authors; no vendor or sponsor link is visible.
- Transparency of data, method or code: Minor concern. A replication package
  is cited but was not opened.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): randomised; one major concern
  (measurement validity).

## What the source does not establish

How often real requirements leave such gaps; effects with stakeholders
available to answer questions; time and cost of explicit specification; effects
on larger systems, professional teams, agents or IDE assistants; long-term
maintenance of specifications; any comparison with development without an LLM.

## Limitations, conflicts and external validity

Authors (§X): residual skill differences; treatment changes both artifact and
process; hidden tests do not measure maintainability, security or design;
predefined failure taxonomy; small tasks; controlled ChatGPT-4o use; only eight
regressions. Participants had prior requirements training, which may raise the
benefit of a template.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 2. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of REQ-1 and REQ-2 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.
  State on 2026-12-29, after every row of REQ-1 was labelled again (#236,
  step 5): REQ-1: `Not informative` (`no-exposure`) / `Weak`. The matrices hold
  the current labels.
- Note of 2026-12-16 (#147 follow-up): the register enters this source for REQ-2 as `Cannot distinguish`, because the obligations are self-written and not independently grounded, following the independent review of 2026-12-16; the REQ-2 row of this brief records the earlier partial-support reading.
- Note of 2026-12-29 (#236, step 5): the REQ-1 row of this brief records the
  earlier reading, `Supports`. The register no longer enters this source as
  support for REQ-1: this brief reports neither that a specification was drafted
  with AI nor how long the writing took, so the exposure that REQ-1 names is
  not measured. No finding of this brief changes.

## Repository integration audit

- Source ID and exact version: P-2026-19, arXiv v1 (2026-11-15), read 2026-12-12.
- Search on 2026-12-12: "2611.20195", "Onagh", "Nayebi", "Specification Explicitness", "constraint-complete" across `report/`, `README.md`,
  `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md`. No use
  before this PR; the #147 discovery records mention the candidate.
- Trace and script: [batch 2 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 2 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `2fb6145`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `df2b5e5`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-review-2.md).
  Its non-material observations were applied afterwards without a further
  review.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
