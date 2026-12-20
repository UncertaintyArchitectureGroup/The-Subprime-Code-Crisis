+++
source_ids = ["P-2026-29"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Eun et al.: a pilot of explicit edit boundaries for a coding agent on 40 maintenance tasks

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2611.01265 lists v1 (31 October 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 9

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K64, routed "Accept for Flow A" in the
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

Heeyong Eun, Seungyeon Chung, Hyejee Park, Youngeun Lee, Sukhyun Hong and
Hyewon Jung (all KPMG Korea, Seoul). *Toward Bounding Coding-Agent Autonomy
in Software Maintenance: A Pilot Study of Boundary Contracts*.
[arXiv:2611.01265v1](https://arxiv.org/abs/2611.01265v1), the only version
listed on 2026-12-15. The abstract page gives the submission date as 31
October 2026, and the PDF carries the same date; the C2 Candidate Register
recorded "arXiv v1, 3 November 2026". The arXiv comment field says:
"Accepted at the 2nd Joint Workshop on AI for Software Engineering (JAWS 2),
co-located with ASE 2026, Munich, Germany". The workshop version was not
searched for or read.

No registered source shares its authors, data or method.

**P-2026-29; primary empirical research; pilot comparison of one coding agent
with and without an added input, on tasks built by the authors.** Reviewed
object: arXiv **v1**. Read on 2026-12-15: the abstract page and the v1 PDF (8
pages), downloaded with `curl` and converted with `pdftotext` in both modes.
Read in full: sections 1 to 7, Tables 1 and 2, the caption of Figure 1 and
the reference list. No data, task set or code is published with the paper.

## Research question, design and population

Pilot questions (§4.1): whether explicit artifact-role information changes
the maintenance scope a coding agent selects (PQ1), and whether there is
initial evidence that the effect extends beyond file localization to the
patch outcome (PQ2).

- **Intervention (§3).** A "Boundary Contract": a machine-readable file,
  produced by a separate proposal agent before the coding agent starts, that
  marks artifacts as editable, inspect-only, required or protected. It is
  built from a maintenance knowledge base prepared for the repository
  (inventory, maintenance units, change-type schemas, rules). The paper says
  the contract contains no expected code and is not derived from the
  evaluation records.
- **Setting (§4.2).** One repository of "a real enterprise information
  system containing more than 2,900 Java and XML artifacts". The system and
  its owner are not named.
- **Tasks.** Eight task groups of five, built by the authors: "producing 40
  repository-level maintenance tasks in total. The tasks span 34 distinct
  expected maintenance units". How the tasks were chosen or written within
  the groups is not stated.
- **Conditions (§4.3).** The same Codex-based agent with the request alone,
  and with the request plus the contract. "Each task is executed once under
  each condition, producing 80 generated patches." The model version is not
  given. The order of runs and any randomisation are not described.
- **Measures (§4.4).** Edit-selection precision, recall and F1 against gold
  edit targets; coverage of required behaviour items; blocking defects;
  required test evidence; and "strictly acceptable" patches (all required
  behaviour and test evidence, no blocking defect or regression-risk
  finding).
- **Assessment.** "An LLM-assisted review produces an initial coding draft,
  which is manually checked and corrected before aggregation." Whether the
  checker knew which condition produced a patch is not stated. The patches
  were not run against the repository's test suite.
- **Not measured.** Human effort of any kind, later change or maintenance
  cost, the cost of preparing the knowledge base and contracts, and the
  correctness of the contracts themselves.

## Directly observed findings

- **Edit scope is closer to the expected one with the contract (favourable).**
  Locator: §5.1 and Table 1. Quote: "macro F1 increases from 0.440 in the
  baseline condition to 0.682 in the boundary-informed condition, while micro
  F1 increases from 0.438 to 0.726." And: "omitted expected edits decrease
  from 62 to 34, and extra edits decrease from 56 to 22."
- **Patch outcomes are better with the contract, and most patches still fail
  the strict criterion (favourable, with a limit).** Locator: §5.1 and Table
  1. Quote: "Required-behavior coverage increases from 0.429 to 0.673,
  blocking defects decrease from 52 to 26, and required test evidence
  satisfied increases from 11 of 40 to 26 of 40 tasks." Strictly acceptable
  patches: "from 9 of 40 to 18 of 40." No test, interval or count of tasks
  that changed outcome in each direction is reported.
- **Differences remain where both runs touched a common file
  (exploratory).** Locator: §5.2 and Table 2. On the 21 tasks "in which both
  conditions modify at least one identical file", macro selection F1 is
  0.652 against 0.786, extra edits 29 against 9, behaviour coverage 0.673
  against 0.750, blocking defects 19 against 11, and strictly acceptable
  patches 7 of 21 against 11 of 21. The authors add: "A stronger study would
  need to control localization directly".
- **The contract can also mislead (adverse or limiting).** Locator: §5.3.
  Quote: "failures occur when the supplied boundary is insufficient or too
  narrow, or when the agent reaches the relevant scope but still fails to
  synthesize the required implementation logic." And: "an incomplete or
  incorrect boundary may instead constrain the agent in the wrong
  direction." The number of such failures is not given.
- **The contract is advice, not enforcement.** Locator: §6.4. Quote: "the
  contract is primarily communicated through the agent’s task context."
  Edits to protected artifacts are listed among the measures in §4.4 and are
  not reported in either table.

## Derived calculations

Recomputed by script. Strictly acceptable: 9 / 40 = 22.5% and 18 / 40 =
45.0%, so 22 of 40 patches made with the contract did not meet the strict
criterion. Required test evidence: 27.5% and 65.0%. Outside the shared-file
subset (19 tasks), strictly acceptable patches are 9 − 7 = 2 and 18 − 11 =
7.

The paper reports no test. As a rough guide only, a two-sided Fisher exact
test on 9 of 40 against 18 of 40 gives p = 0.058, and on 7 of 21 against 11
of 21 gives p = 0.35. These treat the two conditions as independent samples,
which they are not (the same 40 tasks); a paired test needs the number of
tasks that changed in each direction, which the paper does not give. Each
task was run once, so run-to-run variation of the agent is also unknown.

Table 2 lists "Acceptable patches" (7 and 13 of 21) beside "Strict
acceptable patches" (7 and 11 of 21). §4.4 defines only the strict
criterion; what "acceptable" means in Table 2 is not stated.

## Source-author interpretation

Abstract (verbatim): "This pilot does not establish the general
effectiveness of Boundary Contracts." §5.3: "The pilot therefore supports a
deliberately limited conclusion." §7: the pilot "provides an initial signal
that explicit operational artifact roles are worth investigating." The
authors list five open questions (§6): how boundaries should be generated,
how much boundary error an agent tolerates, whether an agent may revise its
boundary, whether boundaries should be advisory or enforced, and whether the
need generalises.

## Repository interpretation

A coding agent given, for each task, a prepared statement of which files it
may edit, must edit and must leave alone produced patches that matched the
expected edit scope more closely and passed the study's strict review twice
as often (18 against 9 of 40) as the same agent without it. More than half of
the patches made with the contract still failed that review.

This is a small pilot by the people who built the method, on one unnamed
repository, with tasks they constructed, and gold records and patch coding
prepared within the study by people the paper does not name, one run per
task and no statistical test. The difference may partly be the extra
information about where to look, which the authors say they cannot separate.
The patches were assessed against predefined evaluation records, not by
running the repository's test suite (§7), so "acceptable" is a judgment of a
patch against a checklist.

For this repository the paper's use is narrow. It specifies one concrete
form of what the authors call an operational boundary for agents, and
reports that, in one setting and with one run per task, supplying it changed
what the agent edited. It does not measure what the
design hypotheses are about: later burden on people. It also leaves out the
cost side that DES-2 asks for: someone has to prepare and maintain the
knowledge base from which contracts are generated, and the paper does not
report that effort.

The baseline is informative in its own right as a description: without the
contract the agent omitted 62 expected edits and made 56 edits outside the
expected scope across 40 tasks. That is one agent configuration in one
repository, with no human comparison.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| DES-2 | Cannot distinguish (indirect; weak) | The card says suitable boundaries and architectural checks reduce later burden without erasing useful gains, and asks to "Specify the actual intervention and compare equivalent capabilities". The intervention is specified and compared on the same tasks, and immediate patch review improves (9 to 18 of 40). Later burden is not measured, the total cost of the remedy is not reported, the assessment was prepared within the study and is untested, and 22 of 40 patches still fail. The register's "May support DES-2" is not adopted as a direction. |
| DES-1 | Context | The baseline shows an agent editing outside the expected scope (56 extra edits) and missing expected edits (62) in one repository. Coupling, assessment, ownership and later effort are not measured, and there is no human comparator. |
| ALT-1 | Context | The card concerns whether existing capability handles extra accepted work. Here no person reviews or accepts the patches within the study, so the capability the card names is not observed. |
| ALT-5 | Context | One repository, one agent configuration, tasks built by the authors; the authors say results may depend on repository structure and agent capability. |

**Source hypothesis comparison.** DES-2 predicts that explicit boundaries
lower later burden at acceptable cost; its rival for this source is that the
agent's default behaviour, or ordinary retrieval of relevant files, is
enough. The pilot shows a difference in immediate patch review in favour of
the boundary input and cannot separate boundary roles from better
localization, as the authors state. Neither later burden nor cost is
measured, so the source does not decide between them; it describes a
candidate remedy and a first signal.

## Source strength

- Source kind: study (workshop paper according to the arXiv comment; the
  reviewed object is the preprint).
- Design (studies): quasi-experimental comparison. The researchers apply both
  conditions to the same 40 tasks; there is no randomisation, no repetition
  and no statistical analysis. It is a pilot, and the authors call it one.
- Selection: Major concern. One repository, not named; the tasks were
  constructed by the authors and how they were chosen is not stated.
- Confounding: Minor concern. Task, repository, agent and procedure are held
  constant; the contract brings both role information and candidate
  locations, which the authors acknowledge they do not separate.
- Measurement validity: Major concern. Gold records and patch coding were
  prepared within the study, and the paper does not say by whom; coding is
  LLM-assisted with one manual check; "the pilot does not include
  independent double coding or an inter-rater agreement analysis"; blinding
  is not stated; patches were not assessed by running the test suite. The
  knowledge base from which contracts are generated and the gold records
  that define the expected edit targets were both prepared within the study;
  the paper states they were prepared separately (§3.2) but not by whom, so
  part of the edit-selection gain may reflect repository conventions encoded
  in both.
- Precision and reported uncertainty: Major concern. No interval or test;
  one run per task and condition; no measure of uncertainty is reported.
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: the paper has no funding or conflict statement (Limitations,
  conflicts and external validity). All six authors list KPMG Korea, a
  professional services firm, and evaluate a method of their own, so a
  company link is visible in the author affiliations. Whether the firm
  offers Boundary Contracts, or coding-agent services, to clients is not
  stated in the paper. Product and judgment: KPMG in Korea offers clients
  consulting that includes "Enterprise Application 설계 및 구축" (gloss, the
  author's: *enterprise application design and building*), applying "AI 등
  신기술" (*new technologies such as AI*), and an AI adoption and building
  service; the page does not mention coding agents, AI coding tools,
  software maintenance or a method like Boundary Contracts, and does not say
  whether AI is used as a tool in building the applications (KPMG in Korea
  consulting services page,
  [D-2026-12](../documentary/2026-kpmg-korea-consulting-services-page.md),
  https://kpmg.com/kr/ko/services/consulting.html, in Korean, opened on
  2026-12-20; the author's reading of the page). The study evaluates a method
  that bounds what a coding agent may edit in software maintenance; the
  author judges that the registered page shows no tool or service of that
  kind, so the item is not marked major. The mark is the rule's default for a
  missing statement, `Minor concern`; it was `Major concern` under the
  earlier reading that counted the unstated item as major. A registered
  source showing that the firm offers such a tool or service would make it
  `Major concern` and the count of major concerns five.
- Transparency of data, method or code: Major concern. The repository, tasks,
  contracts, gold records and patches are not available, and a
  data-availability statement is not stated (none in the v1 PDF).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; four
  major concerns (selection, measurement validity, precision,
  transparency).

## What the source does not establish

That boundary contracts work in general, which the authors say themselves;
that the patches are correct when run; that the gain comes from role
information and not from better localization; that later maintenance burden
falls; what the remedy costs; anything about human developers or reviewers;
anything about enforcement of boundaries, which was not used.

## Limitations, conflicts and external validity

Authors (§7): "The pilot uses one enterprise repository, 40 maintenance
tasks across eight recurring task groups, and a single Codex-based
coding-agent configuration." "patch outcomes are assessed using predefined
patch-based evaluation records rather than full execution of the
repository’s test suite. The study consequently does not establish runtime
correctness of the generated patches." "Each task was also executed only
once per condition, so the pilot does not estimate run-to-run variability in
coding-agent behavior." "Nor does the shared-file analysis completely remove
localization as a possible explanation for the observed improvements." No
funding or conflict statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 9. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of DES-1 and DES-2 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2026-29, arXiv v1 (submitted 2026-10-31),
  read 2026-12-15.
- Search on 2026-12-15: "2611.01265", "Boundary Contract", "Heeyong" across
  `report/`, `README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` at the
  base `8bec611`: no hit. The #147 discovery records mention the candidate.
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
