+++
source_ids = ["P-2026-22"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Salgado Neto et al.: four ways of eliciting requirements, with and without AI synthesis

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and one passage that was wrong, imprecise
or out of date is corrected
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

- Version check on 2026-12-16: arXiv 2606.24060 lists v1 (23 June 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 5

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K53, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-5-review-2.md),
which followed the corrections from review 1. See the
[batch 5 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-5-implementation.md).

Each finding below carries a locator and a verbatim quote, as the method
change approved in [#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)
(E7) will require.

## Citation, version and access

Manoel Salgado Neto and Allan Araujo (CESAR School, Recife, Brazil) and Ronnie
de Souza Santos (University of Calgary, Canada). *Collaborative and
AI-Supported Requirements Elicitation: An Empirical Study*.
[arXiv:2606.24060v1](https://arxiv.org/abs/2606.24060v1), 23 June 2026, the
only version listed on 2026-12-15. The abstract page gives no venue. A
published version was not searched for.

**P-2026-22; primary empirical research; exploratory comparison of four single
artifacts.** Reviewed object: arXiv **v1**. Read on 2026-12-15: the abstract page and
the v1 PDF (8 pages), downloaded with `curl` and converted with `pdftotext` in both
modes; the whole text up to the reference list was read. Figure 1 (study overview) and
Figure 2 (a screenshot of the Writer applet) were read as images on 2026-12-31.

## Research question, design and population

Research question (§I): "How does an AI-supported collaborative platform
influence software requirements elicitation and the production of requirements
artifacts compared with alternative elicitation approaches?"

- **What the authors call the design.** The abstract and §I say "a mixed-method
  controlled experiment"; §III says "We conducted a quasi-experiment"; §III-B
  says "a between-subjects experimental design". The text does not mention
  random assignment.
- **Task (§III-A).** One fictitious scenario, a room-reservation process run
  by email and spreadsheets. Each condition had to produce a requirements
  document structured after ISO/IEC/IEEE 29148.
- **Conditions (§III-B).** A: three professionals working together without AI
  (activities inspired by JAD and the Nominal Group Technique). B: three other
  professionals on the Strateegia platform, with the final document generated
  by its Writer applet (GPT-4.1 and GPT-4.1 Mini) "without further manual
  modification" (§III-A). C: "The main author used a Large Language Model to
  generate a requirements artifact directly from the problem scenario without
  collaborative activities. A second author followed the process closely and
  conflicts were solved through discussion and consensus meetings." The model
  is not named, and the paper does not say what the authors decided or changed
  in that process. D: the transcript of group A's
  discussion given to a large language model, also not named.
- **Participants (§III-C).** "six technology professionals distributed across
  two collaborative elicitation groups and two independent requirements
  engineering specialists responsible for artifact evaluation", recruited
  "through convenience and snowball sampling". Each group had a product owner,
  a quality-assurance professional and a developer.
- **Unit of comparison (§III-D).** "Each experimental condition produced a
  single consolidated requirements artifact". Four documents in total.
- **Measures (§III-D, §III-E).** The two specialists rated each document on
  completeness, clarity, consistency, absence of ambiguity, level of detail,
  traceability and overall quality; the paper reports the mean of the two
  ratings. The rating scale is not stated, and the paper does not say whether
  the raters knew which document came from which condition. The six group
  participants answered five questions about the process; that scale is not
  stated either. Qualitative material was open-ended answers and researcher
  observations.
- **Analysis (§III-E).** "the quantitative analysis was restricted to
  descriptive statistics and should be interpreted as providing descriptive
  indicators rather than statistically generalizable findings".

## Directly observed findings

- **Document ratings (Table II; favourable to the three AI conditions).**
  Locator: §IV-A, Table II. Means for A, B, C and D: completeness 3.5, 4.5,
  4.0, 5.0; clarity 2.0, 4.0, 3.5, 4.0; consistency 3.0, 4.0, 3.5, 4.0; absence
  of ambiguity 2.5, 3.5, 3.5, 3.5; level of detail 2.5, 3.0, 3.0, 3.5;
  traceability 2.0, 3.5, 2.5, 3.5; overall quality 2.5, 4.0, 3.5, 4.0. Quote:
  "Condition A, corresponding to the collaborative process without AI support,
  received the lowest ratings across all evaluated quality dimensions."
- **Author-run model document against the group without AI (favourable to
  the model document).**
  Locator: §IV-A. Quote: "The generated artifact received an overall quality
  score of 3.5 and obtained ratings above those of Condition A in all
  evaluated dimensions." Table II agrees on all seven criteria.
- **Author-run model document against the two conditions that combined
  discussion and AI (mixed).** Locator: §IV-A. Quote: "However, the scores remained below those
  obtained by the approaches that incorporated collaborative interaction."
  Table II shows C below D on six criteria and equal on one, and below B on
  five criteria and equal on two (absence of ambiguity 3.5 and level of detail
  3.0 against B; absence of ambiguity against D).
- **Transcript plus model rated highest or joint highest.** Locator: §IV-A.
  Quote: "This artifact achieved the highest score for completeness (5.0) and
  detail (3.5), while also obtaining the highest or joint-highest scores for
  clarity, consistency, traceability, and overall quality." Its input was the
  discussion of group A, whose own document received the lowest ratings.
- **Process perceptions (Table III; three participants per group).** Locator:
  §IV-B, Table III. Means for A and B: clear and easy to understand 3.3 and
  5.0; easy to follow and execute 4.3 and 5.0; supported collaboration 4.7 and
  5.0; required high mental effort 3.0 and 3.3; tool adequate 5.0 and 4.7.
  Quote: "the results do not suggest a meaningful reduction in the mental
  effort associated with requirements elicitation."
- **Nothing after the document.** No condition's document was used to build or
  test anything; time spent per condition is not reported; the paper reports
  no count of missing, wrong or invented requirements.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REQ-1 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-09.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Open answers and observations | Open-ended answers and researcher observations were to be analysed, but the results section reports no finding drawn from them; only Tables II-III and the authors' readings. | Sections III-D, III-E, IV, pp. 5-8 |
| Clarification in condition B | The platform journey for B had stages for "constraints, clarification activities"; the Writer screen shows a selected question "What assumptions exist ..." | Section III-A and Fig. 2, pp. 4-5 |
| What discussion added, in the authors' reading | D may "reflect a broader set of requirements, concerns, and perspectives" than direct prompting; discussion added information "not fully captured by the problem description alone"; group A found requirements but struggled to write them up. | Sections IV-A and V, pp. 6-8 |
| What the scenario contains | The paper does not call the scenario complete. It asks for a document "based exclusively on the information provided", and also says stakeholders contributed information "not fully captured by the problem description alone" | Section III-A, p. 3; Section V, p. 8 |

## Derived calculations

Recomputed by script from Table II. Differences B minus A: completeness +1.0,
clarity +2.0, consistency +1.0, absence of ambiguity +1.0, level of detail
+0.5, traceability +1.5, overall +1.5. Differences D minus B: +0.5 on
completeness and level of detail, 0 on the other five. Mean of the six
specific criteria: A 2.58, B 3.75, C 3.33, D 3.92. Every printed mean in Table
II is a multiple of 0.5, as two whole-number ratings would give; the
means in Table III (3.3, 4.3, 4.7, 5.0, 3.0) are consistent with thirds
rounded to one decimal, as three ratings would give. With two raters and
one document per condition, a difference of 0.5 is one rater moving one point
(if the scale has whole-number steps, which the paper does not state).

## Source-author interpretation

Abstract (verbatim): "approaches combining stakeholder collaboration and
AI-supported synthesis produced the highest-rated requirements artifacts and
were perceived as clearer and easier to execute than traditional collaborative
elicitation." §V: "Neither the human-only condition nor the AI-only condition
produced the highest-rated artifact." §IV-C: "the primary contribution of AI
in requirements elicitation is supporting the synthesis and documentation of
stakeholder discussions rather than replacing stakeholder participation."

## Repository interpretation

A very small exploratory comparison: four documents about one invented scenario, each
rated by the same two people. It shows that these two raters scored the three
model-written documents above the one document written by people, and scored the two
documents in which a model wrote up a human discussion (B and D) at or above the one the
authors produced with a model from the scenario text alone (C). The one discussion that
people wrote up themselves (A) was rated below C on all seven criteria, so the pattern
is consistent with model synthesis of a discussion, rather than discussion as such,
making the difference. It cannot separate the approach from the particular group, from
the platform's structure, or from how a model formats a document, which the authors list
among their threats ("differences among conditions may reflect not only the elicitation
approach but also the mechanisms used to produce the final requirements artifacts"). The
scenario is fictitious, so there is no real stakeholder whose unstated intent a document
could miss, although the paper says that the discussions added information "not fully
captured by the problem description alone" (§V); the ratings are of document quality
criteria, not of whether the requirements are right. The labels "controlled experiment"
and "between-subjects" describe the intent of the design, not what one document per
condition can support.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| ALT-1 | Supports (very weak; documentation step only) | The basis is D against A: the same group discussion written up by a model (run by the authors, with an unnamed model and unreported prompts) was rated above the participants' own document on all seven criteria (overall 4.0 against 2.5). The platform document (B, a different group) was also rated above A on all seven. The document made from the scenario alone (C, overall 3.5) is weaker evidence of substitution, because the main author produced it with a second author resolving conflicts by consensus, so it is not the unaided output of a model. One document per condition, one fictitious scenario, no stated blinding or scale, no test, and nothing observed after the document. The row concerns writing up requirements, not eliciting them or their correctness. The register's "May support ALT-1 for elicitation artifacts" is adopted with that scope. |
| REQ-1 | Context | The study rates documents and stops there. It observes neither unresolved intent or domain assumptions in a draft nor any later rework. Its one relevant pattern is that the two documents in which a model wrote up a human discussion (B and D) were rated at or above the document built from the scenario text alone (C; by 0 to 1.0 points per criterion), while the discussion written up by people (A) was rated below C on all seven criteria. That neither supports nor weakens the card. |
| REQ-2 | Context | No independently grounded examples, acceptance oracles or traceability checks were applied; "traceability" here is a rated property of the document. |

**Source hypothesis comparison.** ALT-1 predicts that a model can supply the
drafting function at adequate quality; REQ-1 predicts fluent drafts that carry
unresolved intent into later work. The source observes higher ratings for
model-written documents, which is what ALT-1 predicts for the drafting step
and is also what REQ-1 expects of fluent drafts. The observation that would
separate them, what happens when such a document is built from, is absent. On
a scenario with no real stakeholder the two cards cannot be told apart beyond
the drafting step. The `Supports` direction for ALT-1 is therefore limited to the
documentation step and says nothing about which card holds downstream.

## Source strength

- Source kind: study (preprint; no venue stated).
- Design (studies): descriptive, survey or case study. The authors call it a
  controlled experiment and a quasi-experiment; there is one group and one
  document per condition, conditions C and D have no participants, and no
  assignment procedure is described.
- Selection: Major concern. Convenience and snowball sampling; six
  participants; one fictitious scenario; two raters.
- Confounding: Major concern. Group, platform structure and AI synthesis vary
  together between A and B; C and D were run by the authors; D reuses group
  A's discussion; prompts are not reported.
- Measurement validity: Major concern. Rating scale not stated; blinding of
  the two raters not stated; no agreement statistic; the instrument is not
  published; model-written documents may be recognisable by form.
- Precision and reported uncertainty: Major concern. Means of two ratings per
  document and of three participants per group; no interval or test; no
  measure of uncertainty is reported.
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: the paper has no funding, acknowledgement or conflict statement
  (Limitations, conflicts and external validity). Authors at CESAR School
  and the University of Calgary. The study evaluates the Strateegia platform
  and its GPT-powered Writer applet (condition B). The paper gives as its
  reason for the choice "the availability of the Writer applet", cites a
  2022 description of the platform by other authors (reference [12]), and
  does not state who operates the platform or the authors' relationship to
  it (§III-A; read in the original on 2026-12-20, v1 PDF; the reason, the
  reference and the operator are not recorded elsewhere in this brief, and
  the missing relationship statement was recorded in this item before).
  Product and judgment: Strateegia is offered as "the
  collaborative artificial intelligence platform" that can "transform
  information into structured syntheses to support decisions" and "create
  content with AI", with plans and pricing (Strateegia home page,
  [D-2026-13](../documentary/2026-strateegia-platform-page.md),
  https://strateegia.digital/en, opened on 2026-12-20; the page shows no
  price as text). That is a product of the kind the study evaluates, indeed
  the product evaluated, but the page names no operator, so neither the
  paper nor a registered source shows a link between the platform's vendor
  and the authors, their institutions or any support for the study. Without
  a visible vendor or sponsor link the item is not marked major: the mark is
  the rule's default for a missing statement, `Minor concern`; it was `Major
  concern` under the earlier reading that counted the unstated relationship
  as major. If a registered source shows such a link, the mark becomes
  `Major concern` and the count of major concerns six.
- Transparency of data, method or code: Major concern. No data, documents,
  prompts or questionnaire are published or offered, and a data-availability
  statement is not stated (none in the v1 PDF; read in the original on
  2026-12-20); the models in C and D are not named.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; five major
  concerns (selection, confounding, measurement validity, precision,
  transparency).

## What the source does not establish

That AI support improves requirements elicitation in general; that the rated
documents contain correct or complete requirements; anything about software
built from them or about rework; time or effort per condition; results for
real stakeholders, other scenarios, other groups or other raters; which of
group, platform and model produced the rating differences.

## Limitations, conflicts and external validity

Authors (§III-F): "the experiment involved a small number of participants and
was conducted within a limited time window"; a single scenario; group
dynamics; differences that may reflect the mechanism that produced the final
document; dependence on prompts and model behaviour; the platform "primarily
supports textual interactions". No funding statement, no conflict statement, no data-availability
statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 5. No report, README,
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

- Source ID and exact version: P-2026-22, arXiv v1 (2026-06-23), read
  2026-12-15.
- Search on 2026-12-15: "2606.24060", "Salgado", "Strateegia", "Collaborative
  and AI-Supported Requirements Elicitation" across `report/`, `README.md`,
  `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` at the base
  `14b889e`. No use before this PR; the #147 discovery records mention the
  candidate.
- Trace and script: [batch 5 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-5-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 5 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `1684379`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-5-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `db23523`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-5-review-2.md).
  Its non-material observations were applied afterwards without a further
  review.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
