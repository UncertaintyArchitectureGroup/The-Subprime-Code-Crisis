+++
source_ids = ["P-2026-19"]
evidence_review = "Reviewed brief"
integration_audit = "In progress"
last_verified = "—"
independent_review = "Corrections required"
current_use = ["REFERENCES.md"]
+++

# Onagh and Nayebi: how explicit a specification must be before an LLM writes the code

## Current state — 2026-12-12, #147 C2 intake batch 2

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K50, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Corrections required"` is a pre-review placeholder and
records no reviewer finding. See the
[batch 2 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-implementation.md).

## Citation, version and access

Elmira Onagh and Maleknaz Nayebi (York University). *How Specification
Explicitness Shapes Failure in LLM-Generated Code*.
[arXiv:2611.20195v1](https://arxiv.org/abs/2611.20195v1), 15 November 2026, the
only version listed on 2026-12-12. The arXiv comments field says "Accepted to
ICSE 2026" and the manuscript is marked "Authors' preprint of ICSE 2026
accepted paper"; the publisher's page was not opened, so the venue, its year
and the published version are not confirmed.

**P-2026-19; primary empirical research; controlled between-subjects
experiment.** Reviewed object: arXiv **v1**. Read on 2026-12-12: the abstract
page and the v1 PDF (15 pages), downloaded with `curl` and converted with
`pdftotext` in both modes; the text to the end of the conclusion was read.
Figures 6 to 8 were read only through the text; the replication package was
not opened.

## Research question, design and population

RQ1 (verbatim): "How does specification explicitness shape failure structure in
LLM-assisted development?" RQ2: which requirement elements predict
correctness. RQ3: regression after a requirement change. RQ4: how well
participants predict the correctness of the generated code.

- **Participants (§III-C).** 72 of 76 respondents from a convenience sample of
  300 people who had taken requirements engineering coursework in the last five
  years; unpaid. The paper calls them developers.
- **Design.** Stratified random assignment by self-reported Python skill and
  LLM familiarity to three conditions crossed with two tasks, 12 per cell. G1:
  no written specification. G2: a structured template (goal, inputs, outputs,
  acceptance criteria, constraints, assumptions). G3: a longer template that
  also asks for functional requirements, invariants, negative requirements,
  edge cases and tie-breaking rules.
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

## Derived calculations

Recomputed by script: (21.54 − 11.38) / 21.54 = 47.2%; (21.54 − 19.67) / 21.54
= 8.7%; failure-mode diversity (4.04 − 3.21) / 4.04 = 20.5%; invariant
violations (92.71 − 31.46) / 92.71 = 66.1%; unsupported assumptions (58.33 −
23.61) / 58.33 = 59.5%; (0.38 − 0.17) / 0.38 = 55.3%; (2.38 − 0.70) / 2.38 =
70.6%. All match the paper. Even in G3, 11.38 / 33 = 34% of hidden tests failed
on average. The absolute calibration gap of G3 in Phase I (22.20) is about the
same size as that of G1 (22.78), with the opposite sign.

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
domain rules" under the same class labels that the G3 template asks
participants to write down; the experiment therefore shows that prompting
people to think about those classes brings their solutions closer to the
authors' intended behaviour, in a setting where no stakeholder could be asked.
Second, the adjusted estimate is not significant after the paper's own
multiplicity correction, while the unadjusted group test is. Third,
"improved calibration" is not what Table IV shows for G3: over-estimation by
about 23 points became under-estimation by about 22; only G2 in Phase I was
close to calibrated. The G1 result is the clearest finding for this
repository: people who prompted without writing obligations down believed
their generated code was much more correct than it was, in both phases. Cost
is unmeasured: the paper reports no time for writing the specifications.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REQ-1 | Supports (within scope) | With requirements left implicit, generated code failed about two thirds of hidden behavioural checks and participants over-estimated its correctness by about 23 points: unresolved assumptions went into the implementation unnoticed. The comparison is between specification levels with the LLM always present, so it does not show that fast drafting increases the problem relative to work without an LLM, and semantic rework is not measured. |
| REQ-2 | Supports (partial) | Writing constraints, invariants, negative requirements and edge cases before generation roughly halved hidden-test failures (significance lost after correction). The examples were the participant's own, not independently grounded; effort was not measured, so "at acceptable total effort" is untested; regressions after a change were more frequent, though shallower. |
| ALT-1 | Weakens (within scope) | The model did not infer the missing obligations by itself: unstructured and lightly structured prompting left about 60–65% of hidden tests failing. |
| TST-1 | Context | Participants' own tests passed while hidden tests failed, with over-confidence in G1; tests and code came from the same understanding. No independent-check baseline. |

**Source hypothesis comparison.** ALT-1 predicts that a capable model fills
gaps in a loose specification adequately; REQ-1 predicts that gaps become
wrong behaviour that the author does not notice. The source observes many
failures and over-confidence without explicit obligations and far fewer
failures with them, which favours REQ-1's account of the mechanism over ALT-1
in this setting. It cannot say how often real requirements contain such gaps,
because the tasks were designed to contain them.

## Source strength

- Source kind: study.
- Design (studies): randomised. Stratified random assignment to three
  conditions, blocked by task (§III-C).
- Selection: Minor concern. Convenience sample of people with requirements
  coursework, unpaid; 72 of 76 completed.
- Confounding: Minor concern. Randomised, but the treatment bundles the
  template with extra planning time, which the authors acknowledge (§X), and
  time is not reported.
- Measurement validity: Major concern. Hidden tests encode the authors'
  unstated intended rules for deliberately ambiguous tasks, labelled with the
  classes the G3 template names; five-point predictions are mapped to range
  midpoints.
- Precision and reported uncertainty: Minor concern. Intervals are reported;
  24 per condition; the adjusted main contrast is not significant after
  correction; eight regression events.
- Conflict of interest: No concern. Academic authors; no funding statement
  found.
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

## Repository integration audit

- Source ID and exact version: P-2026-19, arXiv v1 (2026-11-15), read 2026-12-12.
- Search on 2026-12-12: "2611.20195", "Onagh", "Nayebi", "Specification Explicitness", "constraint-complete" across `report/`, `README.md`,
  `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md`. No use
  before this PR; the #147 discovery records mention the candidate.
- Trace and script: [batch 2 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-implementation.md).
- Protocol outcome: **No protocol change**.
- Integration status: **In progress**; `Last verified` —. Not proposed as
  `Verified` in this PR.

## Independent review

- Primary agent: #147 batch 2 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review record: to be written at
  `governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-review-1.md`.
- Outcome: none yet. The front-matter value is a placeholder.
