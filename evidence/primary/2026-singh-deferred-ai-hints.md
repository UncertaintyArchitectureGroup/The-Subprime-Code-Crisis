+++
source_ids = ["P-2026-11"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Singh et al.: deferred AI assistance in a hint-writing exercise

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 5 passages that were wrong, imprecise
or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). The
source and the version read are unchanged, and evidence review stays **Reviewed brief**.
Integration audit is **Needs re-verification** and `Last verified` is —, reset on this
date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D39, routed "Accept for Flow A" in the
[#111 Candidate Register continuation](../../governance/reviews/issue-111-2026-10-23-candidates-continuation.json)).
Evidence review is **Reviewed brief**; integration audit is proposed as
**Verified / 2026-11-29** in this verification-proposal commit (implementation
record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new
commit and the review is repeated. The work record keeps a non-`Confirmed` value
until the record-only commit (F-4). See the
[Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).

## Citation, version and access

Anjali Singh, Christopher Brooks, Warren Li, Juho Kim and Xu Wang. *Hint-Writing
with Deferred AI Assistance: Fostering Critical Engagement in Data Science
Education*. [arXiv:2604.19931v1](https://arxiv.org/abs/2604.19931v1), 21 April
2026, the only version listed. No comment, journal reference or venue; preprint.

**P-2026-11; primary empirical research; randomized classroom experiment.** Reviewed
object: arXiv **v1**. Read on 2026-11-29 through WebFetch (abstract page and v1 HTML,
two passes; quotes confirmed by exact-string prompts; Figures 5 and 6 were read as
images on 2026-12-31).

## Research question, design and population

The paper's RQ1 is learning outcomes, RQ2 hint quality and RQ3 student
perceptions. Setting: an online graduate-level Python data-manipulation course at
the University of Michigan, September 2023 offering, four weeks. 101 enrolled; 97
took part in Week 1 and were randomized: Baseline (no AI) 30, AI-assistance
(on-demand GPT-4 hint button) 39, Deferred AI-assistance (write a hint first, then
see a GPT-4 hint, then revise) 28. Task: write hints for buggy code, worth 5% of
the grade for completion. Post-test: completed by 62 (20 / 27 / 15) because "a
printing mistake in the syllabus caused some to infer that it was optional"
(partial quote); "we adopted a conservative approach and used propensity score
matching" (partial quote), giving 20 / 20 / 15 = 55. Pre-test (ten introductory
items) and post-test (six items, maximum 10) are not isomorphic. Hint quality:
two-level rubric, κ = 0.78.

## Directly observed findings

Every summary result of §4:

- **Learning (null).** Matched post-test means (Table 2): Baseline 5.70 (SD 1.81),
  AI-assistance 4.75 (1.65), Deferred 5.67 (1.84); "the difference in post-test scores
  of students between conditions was not statistically significant (p = 0.18)" (partial
  quote). §1 (verbatim): "Across conditions, we found no significant differences in the
  learning outcomes." Matched pre-test p = 0.82; pre-test differences among the 62
  students who took the post-test marginal (p = 0.09), AI-assistance lowest.
- **Hint quality (favourable to deferral).** Mixed model versus Baseline: "students
  in the Deferred AI-assistance condition (β̂=1.096, SE=0.37, p=0.003)" (partial
  quote); AI-assistance β = 0.75, SE 0.34, p = 0.03; Tukey: Deferred versus Baseline
  p = 0.01, AI-assistance versus Baseline p = 0.08. Abstract (verbatim, partial):
  "deferring AI assistance leads to the highest-quality hints". **Deferred versus
  on-demand overall quality is not reported**; for the Level 1 score only Deferred
  versus Baseline is significant (p = 0.03): "There was no significant difference
  between the other two pairs of conditions."
- **Qualitative (as extracted).** Hints identifying no mistakes: about 45%
  Baseline, 25% AI-assistance, 12.5% Deferred. In the on-demand condition about
  17% of hints showed negative GPT influence and about 20% of students never viewed
  the GPT hint; in the Deferred condition about 52% improved their hint and about
  39% made revisions that partly hurt quality.
- **Time (adverse cost).** Week 1 median time: Deferred 27.68 min versus 11.13
  (Baseline) and 11.60 (AI-assistance), p = 0.02; Week 2 not significant (p = 0.35).
- **Perceptions.** Generally positive. In Figure 6 the Deferred condition is rated lower
  on engaging again and on practising data manipulation, not lower than AI-assistance on
  debugging, and higher than AI-assistance on thinking critically about ChatGPT's
  answers (see *Further results of the original*).

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-07.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| When the post-test was taken and what it covered | The post-test was taken "at the end of the course", after the hint tasks of weeks 1-2 in a four-week course, and assessed knowledge of data manipulation, "particularly debugging skills". | pp4-5 |
| What was checked | Each assignment showed one incorrect solution taken from earlier learners, next to a correct one. | pp4-5 |
| Length of the hints | GPT-hints averaged 685 characters (SD 125) in Week 1 and 619 (SD 168) in Week 2; final student hints 450 / 372 / 305 and 370 / 298 / 246 characters by condition (order as in the table). | p6; Table 1, p7 |
| Time per condition | Week 2 median minutes 10.12 / 10.30 / 12.73 (order of Table 1). The p = 0.02 of Week 1 is a three-group test. Time for writing the first hint and for reviewing the GPT-hint "could not" be measured separately. | Table 1, p7; p10 |
| Mistakes that the AI hint did not name | Students in both AI arms "struggled to identify mistakes that were not identified in the GPT-hint"; most of them missed one trivial mistake (rounding to 5 decimals). | p9 |
| Students who disregarded the AI hint | About 17% of AI-assistance students "appeared to disregard the GPT-hint despite viewing it", missing mistakes that it explained. | p8 |
| Hints without a visible influence of the AI hint | About 34% of AI-assistance hints showed no negative influence; 32% of Deferred hints showed no major quality difference after revision. | p8 |
| Distribution of the ratings of hints | Figure estimates of the share rated 1..7: Baseline .46, .05, .085, .12, .12, .12, .035; AI .25, .08, .145, .105, .185, .185, .05; Deferred .125, .07, .16, .25, .18, .14, .07. Share rated 6-7: AI ~.235, Deferred ~.21. | Fig 5, p7 |
| Survey answers | Agree or strongly agree, figure estimates, Baseline / AI / Deferred: would engage again ~93 / 81 / 69%; helpful for debugging ~93 / 81 / 83%; for data manipulation ~78 / 79 / 59%. "Think critically about ChatGPT responses": AI ~78%, Deferred ~90%. | Fig 6, p9 |
| Pre-test difference | p = 0.09 is the difference in pre-test scores of the 62 students who took the post-test ("these students"), not of all 97. | p7 |
| Survey answers for the Deferred condition | On debugging the Deferred bar is not below the AI-assistance bar, and on thinking critically about ChatGPT responses it is above it; it is lower on engaging again and data manipulation. | Fig 6, p9 |

## Derived calculations

Recomputed by script: 30 + 39 + 28 = 97; 20 + 27 + 15 = 62; 97 − 62 = 35 missing
post-tests; 20 + 20 + 15 = 55 matched. No effect sizes are reported and none can be
computed from the text beyond the Table 2 means and SDs.

## Source-author interpretation

Offering AI assistance after an independent attempt yields better hints and error
identification and is a scalable way to reduce over-reliance; no learning-outcome
difference was found.

## Repository interpretation

A named intervention (deferral) improved the quality of a student work product
against no AI, at more than twice the Week 1 time. It did not show a learning
advantage: the post-test difference is non-significant after heavy, non-random
attrition and matching, with non-isomorphic tests. Its advantage over on-demand AI
was not tested for overall quality. Better immediate artifacts are not durable
capability.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| HUM-1 | Context (null, imprecise) | No significant post-test difference across conditions (p = 0.18), with the on-demand AI group's mean lowest; 35 of 97 post-tests missing; non-isomorphic tests; not equivalence. |
| HUM-1 (remedy) | Mixed | The specified substitute (deferral) improved hint quality versus no AI (p = 0.003) but showed no learning advantage, no tested advantage over on-demand AI and more time on task. |
| ALT-6b | Context (partly consistent) | The remedy's added value over unchanged assisted practice is not shown, and it costs more time; the comparison needed for ALT-6b (deferred versus on-demand) is reported only for one sub-score. |
| ALT-5 | Context | One course, one institution, 2023 models, attrition and post-hoc matching. |

**Source hypothesis comparison.** The remedy account predicts better learning with
deferral than with on-demand AI; ALT-6b predicts no meaningful added benefit
relative to cost. The source shows better artifacts but no learning difference and
more time, which does not discriminate on learning and leans toward insufficient
demonstrated added value. Strength if used: weak.

## Source strength

- Source kind: study (arXiv v1 preprint; no venue).
- Design (studies): randomised. 97 students randomized to Baseline (no AI),
  AI-assistance and Deferred AI-assistance in one four-week online graduate
  course.
- Selection: Major concern. 35 of 97 post-tests are missing because "a printing mistake
  in the syllabus caused some to infer that it was optional"; the remaining 62 (20 / 27
  / 15) were reduced by propensity score matching to 55 (20 / 20 / 15) (§4). The
  pre-test differences among these 62 were marginal (p = 0.09). This attrition affects
  the learning outcome; the hint-quality model uses the final hints of students in both
  weeks with student as a random effect, so it does not depend on the post-test (read in
  the original on 2026-12-17, §4, hint quality; not recorded elsewhere in this brief).
  One course at one institution.
- Confounding: Minor concern. Assignment was randomized. Deferred students
  spent more time (Week 1 median 27.68 min against 11.13 and 11.60, p = 0.02),
  which may confound quality (§5); GPT hint quality varied (§5).
- Measurement validity: Minor concern. Hint quality uses a two-level rubric with κ =
  0.78. Pre-test (ten introductory items) and post-test (six items, maximum 10) are not
  isomorphic (§3, §4).
- Precision and reported uncertainty: Hint-quality result: reported SE
  (Deferred β̂ = 1.096, SE 0.37, p = 0.003), `Minor concern` (wide). Learning
  null (Table 2) and time and Level 1 results: p-values only, `Minor concern`.
  No effect sizes are reported.
- Conflict of interest: Minor concern. No acknowledgements, funding or ethics
  statement appears in the HTML text, so funding and conflicts are not stated.
  Affiliations: University of Texas at Austin, University of Michigan, Learning
  Data Insights and KAIST; no link to a company that sells tools of the kind
  studied is visible in this brief (the Learning Data Insights site lists no
  product or service; read by the second reviewer through a helper model,
  stored copy of 2026-10-22).
- Transparency of data, method or code: Minor concern. A footnote links an OSF
  record with the hints dataset, rubric details, task instructions and GPT-4
  prompts (not opened); whether test scores or analysis code are shared is not
  stated (read in the original on 2026-12-17, §4, "Sample Statistics",
  footnote 2; not recorded elsewhere in this brief).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): randomised; one major concern
  (selection).

## What the source does not establish

Learning gains or equivalence; superiority of deferral over on-demand AI in overall
hint quality; effects outside a graduate data-science course; effects with current
models.

## Limitations, conflicts and external validity

§5: GPT hint quality varied; 35 missing post-tests; Deferred students spent more
time, which may confound quality; one course at one institution; 2023-era LLMs.
Affiliations: University of Texas at Austin, University of Michigan, Learning Data
Insights and KAIST. No acknowledgements, funding or ethics statement appears in the
HTML text (an honor code is mentioned in §3.1). No conflict is evident.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No report, README,
  map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-17): named
  in the text of the HUM-3 card (mechanism, self-check) as one of three studies
  with no clear later difference; not a matrix row on that date. Since the
  matrix update of 2026-12-25 it has a row in the HUM-3 mechanism matrix,
  `Cannot distinguish` when added. State on 2026-12-26, after the re-labelling
  under #236: mechanism `Not informative` (`no-exposure`) / `Weak`. The matrices
  hold the current labels. The register is a non-resetting `Current use` path,
  so no state or date changes.

## Repository integration audit

- Source ID and exact version: P-2026-11, arXiv v1 (2026-04-21), read 2026-11-29.
- Search on 2026-11-29: ID, "2604.19931", "Hint-Writing", "deferred AI", author
  names across `report/`, `README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`. "Deferred" occurs
  only in unrelated senses; only the #111 review records mention the study.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Integration status: proposed **Verified**, Last verified
  2026-11-29, pending the independent review below; not yet confirmed.

## Independent review

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the corrected head
  (correction round 1) under repeat review, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review records: the first independent review (Claude Fable 5.2, 2026-11-29,
  head `37153f9`) is recorded in two parts, [part 2](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md`, the six
  sources P-2026-11 to P-2026-16, which include this one); the other seven sources
  are in [part 1](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md`). Its outcome was `Corrections
  required`; the corrections are applied in correction round 1 of the
  [implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
  The repeat review of the corrected head is to be recorded at
  `governance/reviews/issue-153-2026-11-29-batch-b-rereview.md` (not yet written).
- Review date: — (repeat review pending; the first review on 2026-11-29 did not
  confirm head `37153f9`).
