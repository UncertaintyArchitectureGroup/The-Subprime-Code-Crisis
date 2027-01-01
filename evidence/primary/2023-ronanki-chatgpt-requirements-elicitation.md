+++
source_ids = ["P-2023-04"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Ronanki et al.: expert ratings of ChatGPT and expert answers to requirements questions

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

- Version check on 2026-12-16: arXiv 2307.07381 lists v1 (14 July 2023) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-12, #147 C2 intake batch 1

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K13, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. Independent review: review 1 returned
`Corrections required`, and review 2 of the corrected head returned
`Confirmed` (records linked under *Independent review*). See the
[batch 1 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-1-implementation.md).

## Citation, version and access

Krishna Ronanki, Christian Berger and Jennifer Horkoff (Department of Computer
Science and Engineering, University of Gothenburg). *Investigating ChatGPT's
Potential to Assist in Requirements Elicitation Processes*.
[arXiv:2307.07381v1](https://arxiv.org/abs/2307.07381v1), 14 July 2023, the
only version listed on 2026-12-12. The arXiv comments field says "Accepted at
SEAA 2023. 8 pages, 5 figures"; the publisher's page was not opened, so the
published version and its equivalence are not confirmed.

**P-2023-04; primary empirical research; small expert-rating comparison.** Reviewed
object: arXiv **v1**. Read on 2026-12-12: the abstract page and the v1 PDF (8 pages),
downloaded with `curl` and converted with `pdftotext -layout`; the whole text was read.
The score table (Figure 3) is an image; its rows for questions 1 to 5 were rendered and
read in correction round 1 and those for question 6 on 2026-12-31, and values taken from
it are marked. Figure 5 was read as an image on 2026-12-31, Figure 4 was not. The
supplementary material (doi:10.5281/zenodo.8124936) was not opened.

## Research question, design and population

RQ1 (verbatim): "On which requirements quality attributes did
ChatGPT-generated requirements score the highest?" RQ2: the shortcomings of
ChatGPT in generating requirements. RQ3: how its attribute scores compare with
requirements formulated by human RE experts.

- **Task (§III-B).** Six open questions asking for requirements for
  "Trustworthy AI" systems in general (accuracy and robustness, unbiased data,
  transparency, privacy and security, human oversight, anything else). Per
  §III-A the requirements were "intended to be very general and not for a particular
  system".
- **Producers.** ChatGPT ("Feb 9 Version", described as based on GPT-3.5), with
  a context prompt and one answer per question, recorded unmodified; and five
  expert respondents interviewed with the same questions (30 responses).
- **Raters (§III-D).** A different five RE experts scored all 36 responses, in
  random order and without being told that six came from ChatGPT, from 0 to 10
  on seven attributes: abstraction, atomicity, consistency, correctness,
  unambiguity, understandability and feasibility.
- **Analysis.** Averages per question and attribute (6 × 7 = 42 cells) for the
  expert responses and for ChatGPT, with the standard deviation of the expert
  scores. No statistical test.

## Directly observed findings

- **Comparison (RQ3, favourable to ChatGPT).** §IV-C: ChatGPT's average exceeds the
  expert average in most cells; the expert average is higher "in 4 out of 42 instances".
  The text names unambiguity for accuracy and robustness and feasibility for
  transparency and explainability, for human oversight and for other requirements.
  Figure 3 disagrees with the text on the fourth expert-higher cell: for human oversight
  (Q5) feasibility it prints expert 5.68 against ChatGPT 5.80, and for unbiased data
  (Q2) feasibility it prints expert 6.28 against ChatGPT 6.20. The panels of Figure 5
  carry the data of other questions than their labels say, which explains the difference
  (see *Further results of the original*). The count of four expert-higher cells holds
  either way.
- **Highest and lowest attributes (RQ1, RQ2).** Understandability is ChatGPT's
  highest-scoring attribute overall, followed by correctness, consistency and
  abstraction; unambiguity and feasibility are the lowest. Examples in the
  text: correctness 8.4 and unambiguity 4.6 for accuracy and robustness;
  feasibility 5.4 for transparency; feasibility 4.2 for the open question. The
  text also gives unambiguity 5.4 as the lowest score for human oversight;
  Figure 3 prints 6.40 for that cell and 5.80 for feasibility, the lowest in
  that block. The authors add that ChatGPT's averages for unambiguity and
  feasibility "are still higher than human-formulated requirements in the
  majority of instances" (§V).
- **Authors' adverse conclusion (§IV-B, verbatim).** "the requirements are not
  clear and feasible enough to implement in real-world projects yet".
- **Coverage.** For the open question, neither ChatGPT nor four of the five
  experts raised accountability, regulations or safety.
- **Hallucination.** The authors report "no evidence of the ChatGPT's output in
  our study being affected by the hallucination effect" and still warn that use
  without human oversight could let a factually incorrect requirement pass as
  correct (§V).

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REQ-1 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-10.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Panels of Figure 5 | Figure 5's panels do not carry the data their labels name. Against Figure 3, the panel labelled "Unbiased & Fair Data" plots Q5 (first cell 5.24 / 7.00), "Transparency & Explainability" plots Q6 (5.56 / 7.40), "Human Oversight" plots Q3 (4.96 / 7.00) and "Other TAI Requirements" plots Q2 (5.88 / 6.60). Q1 and Q4 are correct. §IV-C names its four expert-higher cells by these panel labels. By Figure 3 the four are: Q1 unambiguity 5.64 v 4.60, Q2 feasibility 6.28 v 6.20, Q3 feasibility 6.00 v 5.40, Q6 feasibility 5.20 v 4.20 (expert v ChatGPT) | pp. 4-6, Figures 3 and 5; §IV-C |
| Question 6, all attributes | Q6 block in Figure 3 (expert / ChatGPT): abstraction 5.56/7.40, atomicity 5.08/5.40, consistency 6.12/6.40, correctness 6.24/6.40, unambiguity 4.80/6.60, understandability 6.20/7.40, feasibility 5.20/4.20. | p. 4, Figure 3 |
| Spread of the ratings | Spread: the only dispersion reported is HR-STDEV, 1.34 to 2.96 across the 42 cells, drawn as whiskers on the expert bars. No spread for ChatGPT, no test. Example: Q1 unambiguity gap 1.04 against an expert SD of 2.14. | pp. 4 and 6, Figures 3 and 5 |
| Time and effort | No time is measured. §V asserts: "This process can reduce time and effort compared to preparing requirements manually", and that LLM outputs "may have improved quality compared to manually crafted outputs, as observed here" | p. 7, §V |
| Unambiguity and feasibility, cell by cell | Unambiguity: ChatGPT higher in 5 of 6 cells. Feasibility: ChatGPT higher in 3 of 6 only (Q1 6.80 v 6.64, Q4 6.60 v 6.36, Q5 5.80 v 5.68) and lower in 3 (Q2, Q3, Q6). The three gains are 0.12 to 0.24; two of the losses are 0.60 and 1.00. | p. 4, Figure 3 |

## Derived calculations

42 − 4 = 38 cells in which ChatGPT's average is higher than the expert average. All 42
cells were read from Figure 3 (38 ChatGPT higher, 4 expert higher, no ties). No other
calculation.

## Source-author interpretation

Abstract (verbatim): "ChatGPT-generated requirements are highly Abstract,
Atomic, Consistent, Correct, and Understandable." The authors call the findings
a "preliminary proof of concept", propose LLMs for turning interview
transcripts into specifications, and say that requirements "should come from or
be approved by the customer", a role that "cannot (and perhaps should not) be
replaced by AI".

## Repository interpretation

Five experts rated six ChatGPT answers above the average of thirty answers that five
other experts gave orally in interviews, on general questions with no system, customer
or domain to be wrong about. The comparison is between polished generated text and
transcribed spoken answers, which may favour the generated text on understandability and
consistency for reasons unrelated to requirements skill. "Correct" here is a rater's
judgment of general statements about trustworthy AI, not agreement with a stakeholder's
need. The two attributes on which ChatGPT scored lowest, unambiguity and feasibility,
are the ones closest to whether a requirement can be implemented and checked, although
its average was above the experts' on five of six questions for unambiguity and on three
of six for feasibility.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| ALT-1 | Supports (very weak; text quality only) | Blind expert ratings favoured ChatGPT's answers in 38 of 42 averaged cells. Six generated answers, one early-2023 model, no test, no specific system. |
| REQ-1 | Context | ChatGPT's lowest scores were on unambiguity and feasibility (above the expert average on five of six questions for unambiguity and on three of six for feasibility), and the authors judge the output not yet clear and feasible enough to implement. Whether such ambiguity propagates into later work is not measured. |

**Source hypothesis comparison.** ALT-1 predicts generated requirements rated
at least as good as expert ones; REQ-1 predicts that fluent drafts leave
ambiguity unresolved. The source observes both a higher overall rating and
ambiguity as the weakest attribute, so it is compatible with both and separates
neither; nothing downstream is observed.

## Source strength

- Source kind: study.
- Design (studies): descriptive, survey or case study. Expert ratings of 36
  responses.
- Selection: Major concern. Five respondents and five raters chosen by the
  authors for experience; six ChatGPT answers from one session (§III).
- Confounding: Major concern. Written generated answers against transcribed
  interview answers; one generation per question; no specific system (§III-B,
  §III-C).
- Measurement validity: Minor concern. Blind, randomised presentation and
  attribute definitions given to the raters, but subjective 0–10 scores averaged across
  raters (§V-B).
- Precision and reported uncertainty: Major concern. No test or interval;
  values mostly in figures.
- Conflict of interest: No concern. Public funding: "This work was supported by
  the Vinnova project ASPECT [2021-04347]."
- Transparency of data, method or code: Minor concern. ChatGPT responses are in
  a Zenodo record (not opened); expert responses are withheld for consent
  reasons.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; three major
  concerns.

## What the source does not establish

Quality of generated requirements for a specific system or customer; downstream
effects on design, code, tests or rework; elicitation in dialogue with
stakeholders; results for later models.

## Limitations, conflicts and external validity

§V-B (authors): generalisability beyond the trustworthy-AI domain; no
definitions given to respondents; averaging hides variation between raters;
one-shot answers from a chat tool designed for continued interaction. Funding:
Vinnova (Swedish innovation agency).

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 1. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of REQ-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.
  State on 2026-12-29, after every row of REQ-1 was labelled again (#236,
  step 5): REQ-1: `Not informative` (`no-exposure`) / `Weak`. The matrices hold
  the current labels.

## Repository integration audit

- Source ID and exact version: P-2023-04, arXiv v1 (2023-07-14), read
  2026-12-12.
- Search on 2026-12-12: "2307.07381", "Ronanki", "Horkoff", "Requirements
  Elicitation", "Trustworthy AI" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
  `GLOSSARY.md` and `DOCTRINE.md`. No use before this PR; the #147 discovery
  records mention the candidate.
- Trace: [batch 1 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-1-implementation.md).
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
