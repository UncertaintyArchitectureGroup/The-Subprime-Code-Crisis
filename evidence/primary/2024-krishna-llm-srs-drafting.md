+++
source_ids = ["P-2024-04"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Krishna et al.: GPT-4 and CodeLlama drafting and checking a requirements specification

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 3 passages that were wrong, imprecise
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

- Version check on 2026-12-16: arXiv 2404.17842 lists v1 (27 April 2024) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-12, #147 C2 intake batch 1

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K12, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. Independent review: review 1 returned
`Corrections required`, and review 2 of the corrected head returned
`Confirmed` (records linked under *Independent review*). See the
[batch 1 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-1-implementation.md).

## Citation, version and access

Madhava Krishna, Bhagesh Gaur, Arsh Verma and Pankaj Jalote (IIIT Delhi;
Wadhwani AI). *Using LLMs in Software Requirements Specifications: An
Empirical Evaluation*. [arXiv:2404.17842v1](https://arxiv.org/abs/2404.17842v1),
27 April 2024, the only version listed on 2026-12-12. The arXiv comments field
says "Accepted to RE@Next! at the IEEE International Requirements Engineering
Conference 2024", and the abstract page lists a related DOI,
10.1109/RE59067.2024.00056; the publisher's page was not opened, so the
published version and its equivalence are not confirmed.

**P-2024-04; primary empirical research; small rated comparison of documents plus a
timing exercise.** Reviewed object: arXiv **v1**. Read on 2026-12-12: the abstract page
and the v1 PDF (9 pages), downloaded with `curl` and converted with `pdftotext -layout`;
the whole text was read. The rating results are shown only in Figures 2–4, whose values
the text conversion does not carry; they were read as images on 2026-12-31. The authors'
GitHub repository of prompts was not opened.

## Research question, design and population

RQ1 (verbatim): "How do LLMs, with focus on GPT-4 and CodeLlama, perform
relative to an entry-level software engineer in SRS creation?" RQ2: how the two
models perform in validating requirements and suggesting improvements. RQ3: the
reduction in effort from using LLMs to generate an SRS (software requirements
specification).

- **Generation (§III).** One task, a university student-club management
  portal. Three documents: a human benchmark SRS, one from ChatGPT (GPT-4, 25
  September 2023 version) and one from CodeLlama-34b, each LLM with one
  comprehensive prompt and context and at most two further prompts for minor
  fixes. The benchmark is described in §III-B as "created and reviewed by
  software engineering experts", in RQ1 and the abstract as the work of an
  entry-level software engineer, and in §VII as close to an advanced computer
  science student's document.
- **Rating.** Four reviewers from academia and industry with at least three
  years' experience rated the anonymised, uniformly formatted documents on a
  5-point scale: four per-requirement criteria (unambiguous, understandable,
  correct, verifiable) and four document-wide criteria (internally consistent,
  non-redundant, complete, concise). Averages are reported; no agreement
  statistic or test is given.
- **Validation and correction (§III-F).** Each LLM rated every requirement of
  the human SRS on the four per-requirement criteria and then rewrote those
  without perfect scores, using the January 2024 version of ChatGPT and the
  same CodeLlama-34b setup. Deviation is the LLM rating minus the mean human
  rating.
- **Effort (§VI).** For four use cases, SRS generation with ChatGPT (GPT-4) and
  CodeLlama-13b was timed over prompt and context tuning; "three students"
  wrote the human SRS documents and "reported the effort required".

The paper has no threats-to-validity or limitations section and no funding
statement.

## Directly observed findings

- **Size (Table III).** Human SRS 7 pages, CodeLlama 6, GPT-4 3. Functional
  requirements 10 / 8 / 9; use cases 10 / 7 / 4; glossary entries 14 / 6 / 3
  (human / CodeLlama / GPT-4).
- **Document-wide ratings (Figure 2, as described).** CodeLlama scored highest
  on completeness and internal consistency; ChatGPT highest on conciseness and
  non-redundancy, equal to the human SRS on completeness and behind it on
  internal consistency.
- **Per-requirement ratings (§IV-A, Figure 3; mixed).** Verbatim: "the first draft of
  the human SRS is the best document overall, the CodeLlama SRS often comes close and
  occasionally outperforms it in some categories. The document generated by ChatGPT
  almost always performs worse than the document generated by CodeLlama." In Figure 3
  the second sentence does not hold as written: GPT-4 is above CodeLlama in 8 of 20
  cells (see *Further results of the original*). By section: functional requirements
  close on all criteria, the human SRS ahead on unambiguity and understandability and
  behind on correctness; LLMs strong on performance requirements; the human SRS ahead of
  both on design constraints; both LLMs "much worse than the human benchmark" on
  external interfaces; on security requirements, "On average, the LLMs performed better
  than the human benchmark." Both LLMs mixed up which requirements belong in which
  section.
- **Validation (§V-A; mixed by model).** ChatGPT's ratings stayed within ±1 of
  the human mean "for the vast majority of cases" and its comments often matched
  the human graders'. CodeLlama gave 4 or 5 to every requirement on unambiguity,
  deviated strongly on correctness and verifiability, gave generic
  justifications and omitted three requirements.
- **Correction (§V-B).** ChatGPT rewrote ten of the eleven requirements it
  flagged. CodeLlama gave imperfect scores to all requirements and rewrote four;
  one rewrite changed a response-time requirement from an average of 300 ms or
  less to a maximum of 500 ms (Table V; the authors say it "drastically
  changes" the requirement).
- **Effort (Tables VI and VII; favourable).** Overall LLM time per SRS 28 to
  38.67 minutes with ChatGPT (mean 32.75) and 16.67 to 30.33 minutes with
  CodeLlama-13b, against an "Approx. time for Human SRS" of 240 to 1,440
  minutes; stated speed-ups 7.7× to 43.2× (ChatGPT, average 24.6×) and 14.4× to
  47.5× (CodeLlama-13b, average 29.5×). §VI: "The time saving is almost 7-47x".
- **Authors' caution on effort (§VI, verbatim).** "SRS development, in general,
  consumes only a small portion of the overall software development effort."
  They add that savings in the requirements activity will have only a small
  impact on overall project effort and cost.
- **First attempts.** §VII: good results on the first attempt are "often hard";
  CodeLlama-34b was more prone to hallucination; ChatGPT's compact answers were
  often incomplete.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REQ-1 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-10.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Ratings of whole documents | Figure 2 values (Human / CodeLlama / GPT-4): complete 2.75 / 3.25 / 2.75; concise 4.25 / 3.75 / 4.50; internally consistent 4.75 / 5.00 / 4.50; non-redundant 4.50 / 3.50 / 4.75. Completeness of all three documents sits around 3, which Table I defines as meeting the standard "but the document misses some details" | p. 4, Figure 2; Table I |
| Ratings of single requirements | Figure 3, cell by cell (20 cells). GPT-4 against Human: higher in 8, level in 1, lower in 11. CodeLlama against Human: higher in 6, lower in 14. Performance requirements hold the largest gaps: unambiguity 2.5 (human) v 4.0 and 4.1; verifiability 3.4 v 4.6 and 4.5. Design constraints: GPT-4 below the human on all four (3.2 v 3.8, 4.5 v 4.8, 3.9 v 4.6, 4.25 v 4.4) | p. 5, Figure 3 |
| Models as graders | Figure 4, mean deviation from human graders. GPT-4 is +1.5 on unambiguity of the performance requirements (the section the graders marked most ambiguous), +0.9 correctness there, -0.9 verifiability for security. CodeLlama is +2.0 on performance unambiguity and between -1.9 and -3.2 on verifiability. | p. 6, Figure 4 |
| Scores in Table IV | In Table IV, four of the five examples carry the identical GPT-4 score vector "3, 4, 5, 3" (the fifth "4, 5, 5, 4"), while human unambiguity on those four ranges from 1.75 to 4. | p. 7, Table IV |
| Details added by GPT-4 rewrites | GPT-4 rewrites add specifics absent from the old requirement and checked by no one: "up to 10,000 concurrent users"; "latest two versions" of five named browsers incl. Edge and Brave; "data encryption, regular audits". The authors say both models' corrections "improve the overall quality of the requirements, making them more comprehensive and reducing ambiguities" | pp. 6-7, §V-B, Table IV |
| A CodeLlama rewrite that changes the meaning | A second CodeLlama rewrite changes intent: old 6.2 says users "would be redirected to Google API's interface"; new says they access the application "without being required to go through the Google API's interface". Humans had scored the old one 4.75 on all four criteria; the CodeLlama score cell reads "Not Found" | p. 7, Table V |
| Content faults in the drafts | Content faults in the drafts: ChatGPT and the human SRS had generic requirements like "the database should contain K concurrent users"; CodeLlama "recycled requirements from other sections" and "often contained irrelevant requirements"; in external interfaces ChatGPT included the database schema and CodeLlama mislabelled design constraints. | p. 5, §IV-A |
| Functional requirements | On functional requirements the authors write without a test: "as the high scores for all documents suggest, the difference was not significant" | p. 5, §IV-A |
| What the human hours cover | The human hours are those to create the document "once the requirements were specified" | p. 6, §VI |
| Error bars | Figures 2 and 3 draw an error bar on every bar (e.g. completeness: human about 2.0-3.5, CodeLlama 2.5-4.0, GPT-4 2.0-3.75). What the bars are (SD, interval, range) is not stated. | pp. 4-5, Figures 2 and 3 |
| GPT-4 beside CodeLlama | §IV-A says ChatGPT's document "almost always performs worse" than CodeLlama's. Figure 3 does not show this: GPT-4 is higher than CodeLlama in 8 of 20 cells and lower in 12, several of the 12 by 0.1 or less; it is lower on all of design constraints and external interfaces. | p. 5, Figure 3 |
| External interfaces | External interfaces: the large gap is unambiguity (4.7 human v 3.9 and 3.75). On the other three criteria the LLMs are 0.1 to 0.4 below. | p. 5, Figure 3 |

## Derived calculations

Recomputed by script from Tables VI and VII: 840 / 38.67 = 21.7; 1,440 / 33.33 =
43.2; 240 / 31 = 7.7; 720 / 28 = 25.7; mean of the four ratios = 24.6 (the
ratio of the mean times, 810 / 32.75, is 24.7). CodeLlama-13b: 28.3, 47.5,
14.4, 27.7; mean 29.5. All match the tables. The human times are round figures
of 4, 12, 14 and 24 hours.

## Source-author interpretation

Abstract (verbatim): "LLMs can match the output quality of an entry-level
software engineer to generate an SRS, delivering complete and consistent
drafts." The authors conclude that LLMs "can be gainfully used by software
engineers" to save time in generating, validating and rectifying requirements.

## Repository interpretation

One document per producer for one system, rated by four people, with results visible
only as bar charts: this is an illustration, not an estimate. The abstract's "can match"
is more favourable than §IV-A, which ranks the human first draft best overall and says
that GPT-4 "almost always performs worse" than CodeLlama; in Figure 3 GPT-4 is below
CodeLlama in 12 of 20 cells and above it in 8 (read off the figure; 12 of the 20
differences are about 0.1 point or less). The speed-up compares minutes of prompt tuning
with self-reported, rounded hours of student writing; the LLM time covers tuning until
the document held the required information in the right format, and does not separately
measure checking the draft against stakeholders' needs; the timing used a smaller
CodeLlama model than the one rated. The validation result (GPT-4's ratings near the
human mean) concerns form criteria such as ambiguity and verifiability, judged without
an external record of what the users need.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| ALT-1 | Supports (weak; drafting form only) | Blind-rated LLM drafts came close to a human first draft on several form criteria and were produced in tens of minutes. One system, three documents, no test, and the human draft was still rated best overall. |
| REQ-1 | Context | Shows the exposure (drafts 7–47× faster than self-reported human writing) and that both LLMs produced generic or misplaced requirements. No mistaken domain assumption, downstream error or rework is measured. |
| REQ-2 | Context | LLM rating of a human-written SRS on form criteria is not the independently grounded oracle the card specifies; GPT-4 agreed with human raters on form, CodeLlama did not. |

**Source hypothesis comparison.** ALT-1 predicts LLM drafts of adequate quality
at lower effort; REQ-1 predicts that quickly drafted requirements carry
unresolved assumptions into later work. The source observes near-comparable
rated form and much lower drafting time, which fits ALT-1 for drafting, and
observes nothing after the draft, so it cannot weigh against REQ-1.

## Source strength

- Source kind: study.
- Design (studies): descriptive, survey or case study. Three documents for one
  system rated by four reviewers; timing of four use cases.
- Selection: Major concern. One task chosen by the authors; one human
  benchmark whose author's level is described inconsistently (§III-B, RQ1,
  §VII).
- Confounding: Major concern. A single document per condition, so producer,
  prompt and chance are not separable; human times self-reported by three
  students (§VI).
- Measurement validity: Minor concern. Blind, uniformly formatted documents and
  literature-based criteria, but averaged Likert ratings with no agreement
  statistic and form criteria only (§III-E).
- Precision and reported uncertainty: Major concern. No test; Figures 2 and 3 draw error
  bars without saying what they show; rating values only in figures.
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: the paper has no funding statement, and the v1 PDF has no
  acknowledgement or conflict-of-interest statement in its front or end
  matter (read in the original on 2026-12-17, v1 PDF; not recorded elsewhere
  in this brief). Academic authors at IIIT Delhi, one also at Wadhwani AI,
  which the paper does not describe; no vendor of LLM or requirements tools
  is visible among the affiliations.
- Transparency of data, method or code: Minor concern. Prompts and chats are
  said to be in a public GitHub repository (not opened); ratings are not
  tabulated.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; three major
  concerns.

## What the source does not establish

Whether LLM-drafted requirements are correct for real stakeholders; downstream
effects on design, code, tests or rework; review time for an LLM draft; results
for other systems, later models or professional analysts.

## Limitations, conflicts and external validity

Not discussed by the authors beyond future work (§VIII: untuned, text-only
models of 2023–2024). Limits identified in this review are listed under
repository interpretation and source strength.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 1. No report, README,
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

- Source ID and exact version: P-2024-04, arXiv v1 (2024-04-27), read
  2026-12-12.
- Search on 2026-12-12: "2404.17842", "Krishna", "Jalote", "CodeLlama",
  "Software Requirements Specification" across `report/`, `README.md`,
  `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md`. No use
  before this PR; the #147 discovery records mention the candidate.
- Trace and script: [batch 1 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-1-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 1 implementer (Claude Fable 5.2, this session).
- Independent reviewer: a different model (Claude Opus 5.5) in clean sessions
  without the author's notes, opening the originals.
- Review 1, 2026-12-12, head `3383a40`: `Corrections required`
  ([record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-1-review-1.md)).
- Review 2, 2026-12-12, head `18e4045`: `Confirmed`
  ([record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-1-review-2.md)).
  Its non-material wording observations were applied afterwards without a
  further review.
- The review confirms the brief and registration; it does not verify the
  source, whose integration audit stays `In progress`.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
