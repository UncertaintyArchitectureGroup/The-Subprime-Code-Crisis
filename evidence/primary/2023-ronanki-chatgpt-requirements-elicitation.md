+++
source_ids = ["P-2023-04"]
evidence_review = "Reviewed brief"
integration_audit = "In progress"
last_verified = "—"
independent_review = "Corrections required"
current_use = ["REFERENCES.md"]
+++

# Ronanki et al.: expert ratings of ChatGPT and expert answers to requirements questions

## Current state — 2026-12-12, #147 C2 intake batch 1

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K13, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Corrections required"` is a pre-review placeholder and
records no reviewer finding. See the
[batch 1 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-1-implementation.md).

## Citation, version and access

Krishna Ronanki, Christian Berger and Jennifer Horkoff (Department of Computer
Science and Engineering, University of Gothenburg). *Investigating ChatGPT's
Potential to Assist in Requirements Elicitation Processes*.
[arXiv:2307.07381v1](https://arxiv.org/abs/2307.07381v1), 14 July 2023, the
only version listed on 2026-12-12. Preprint. The C2 Candidate Register notes a
later publication record; it was not located or opened in this review, so no
published version is claimed.

**P-2023-04; primary empirical research; small expert-rating comparison.**
Reviewed object: arXiv **v1**. Read on 2026-12-12: the abstract page and the v1
PDF (8 pages), downloaded with `curl` and converted with `pdftotext -layout`;
the whole text was read. The score table (Figure 3) and the comparison charts
(Figures 4 and 5) are images; only values repeated in the text are recorded.
The supplementary material (doi:10.5281/zenodo.8124936) was not opened.

## Research question, design and population

RQ1 (verbatim): "On which requirements quality attributes did
ChatGPT-generated requirements score the highest?" RQ2: the shortcomings of
ChatGPT in generating requirements. RQ3: how its attribute scores compare with
requirements formulated by human RE experts.

- **Task (§III-B).** Six open questions asking for requirements for
  "Trustworthy AI" systems in general (accuracy and robustness, unbiased data,
  transparency, privacy and security, human oversight, anything else). The
  requirements were "intended to be very general and not for a particular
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

- **Comparison (RQ3, favourable to ChatGPT).** §IV-C: ChatGPT's average exceeds
  the expert average in most cells; the expert average is higher "in 4 out of
  42 instances" (unambiguity for accuracy and robustness; feasibility for
  transparency and explainability, for human oversight and for other
  requirements).
- **Highest and lowest attributes (RQ1, RQ2).** Understandability is ChatGPT's
  highest-scoring attribute overall, followed by correctness, consistency and
  abstraction; unambiguity and feasibility are the lowest. Examples in the
  text: correctness 8.4 and unambiguity 4.6 for accuracy and robustness;
  feasibility 5.4 for transparency; unambiguity 5.4 for human oversight;
  feasibility 4.2 for the open question.
- **Authors' adverse conclusion (§IV-B, verbatim).** "the requirements are not
  clear and feasible enough to implement in real-world projects yet".
- **Coverage.** For the open question, neither ChatGPT nor four of the five
  experts raised accountability, regulations or safety.
- **Hallucination.** The authors report "no evidence of the ChatGPT's output in
  our study being affected by the hallucination effect" and still warn that use
  without human oversight could let a factually incorrect requirement pass as
  correct (§V).

## Derived calculations

42 − 4 = 38 cells in which ChatGPT's average is at least as high as the expert
average, as the text implies; the cell values themselves are in Figure 3 and
were not read. No other calculation.

## Source-author interpretation

Abstract (verbatim): "ChatGPT-generated requirements are highly Abstract,
Atomic, Consistent, Correct, and Understandable." The authors call the findings
a "preliminary proof of concept", propose LLMs for turning interview
transcripts into specifications, and say that requirements "should come from or
be approved by the customer", a role that "cannot (and perhaps should not) be
replaced by AI".

## Repository interpretation

Five experts rated six ChatGPT answers above the average of thirty answers that
five other experts gave orally in interviews, on general questions with no
system, customer or domain to be wrong about. The comparison is between
polished generated text and transcribed spoken answers, which may favour the
generated text on understandability and consistency for reasons unrelated to
requirements skill. "Correct" here is a rater's judgment of general statements
about trustworthy AI, not agreement with a stakeholder's need. The two
attributes on which ChatGPT scored lowest, unambiguity and feasibility, are the
ones closest to whether a requirement can be implemented and checked.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| ALT-1 | Supports (very weak; text quality only) | Blind expert ratings favoured ChatGPT's answers in 38 of 42 averaged cells. Six generated answers, one early-2023 model, no test, no specific system. |
| REQ-1 | Context | ChatGPT's lowest scores were on unambiguity and feasibility, and the authors judge the output not yet clear and feasible enough to implement. Whether such ambiguity propagates into later work is not measured. |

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
  published attribute definitions, but subjective 0–10 scores averaged across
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
- Integration status: **In progress**; `Last verified` —. Not proposed as
  `Verified` in this PR.

## Independent review

- Primary agent: #147 batch 1 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review record: to be written at
  `governance/reviews/issue-147-2026-12-12-c2-intake-batch-1-review-1.md`.
- Outcome: none yet. The front-matter value is a placeholder.
