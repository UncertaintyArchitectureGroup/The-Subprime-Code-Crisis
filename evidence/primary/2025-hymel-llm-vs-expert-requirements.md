+++
source_ids = ["P-2025-15"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Hymel and Johnson: GPT-4 and freelance experts drafting initial requirements

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2501.19297 lists v2 (4 February 2025) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-12, #147 C2 intake batch 1

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K47, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. Independent review: review 1 returned
`Corrections required`, and review 2 of the corrected head returned
`Confirmed` (records linked under *Independent review*). See the
[batch 1 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-1-implementation.md).

## Citation, version and access

Cory Hymel and Hiroe Johnson (Crowdbotics, Berkeley, CA). *Analysis of LLMs vs
Human Experts in Requirements Engineering*.
[arXiv:2501.19297v2](https://arxiv.org/abs/2501.19297v2), submitted 31 January
2025 (v1), last revised 4 February 2025 (v2, current on 2026-12-12). Preprint;
the abstract page names no venue.

**P-2025-15; primary empirical research; paired rating comparison by a
company research group.** Reviewed object: arXiv **v2**. Read on 2026-12-12:
the abstract page and the v2 PDF (8 pages; the file served at the unversioned
URL is byte-identical to the v2 file), converted with `pdftotext -layout`; the
whole text was read, including the appendix tables. Figures 1–4 were read only
through captions and text. v1 was not read.

## Research question, design and population

Questions (§III): perceived alignment of LLM-generated against human-expert
requirements (Q1); whether participants can tell the two apart (Q2); and
whether familiarity with AI tools changes either (Q3).

- **Participants (§IV-C, Table I).** People with a software idea, first sought
  through LinkedIn without pay, then, "Due to a lack of participation",
  recruited and paid through Upwork. Limitations give n = 50. 78% reported
  daily use of AI tools.
- **Documents (§IV).** Each participant submitted an idea as text. "Document
  01" was produced by GPT-4 (called "ChatGPT-4.0") from a single-shot prompt
  asking for at least 40 user stories (Appendix prompt). "Document 02" was
  produced by an Upwork freelancer, a different one per submission where
  possible, in a one-hour session, with a minimum of 20 features and 5 epics
  and no access to the participant. The AI document was always labelled 01 and
  the human document 02; no randomisation of label or order is described.
  Participants were not told which was which.
- **Measures (§IV-D).** Alignment with the participant's own idea, 1–10 per
  document; who created each document (Human or AI); completeness in three
  categories; AI-tool use and self-rated expertise. Because of "an unknown bug
  in the survey" some participants could answer both AI and Human; their data
  were removed from the affected analyses.

## Directly observed findings

The main results of §V and the appendix:

- **Alignment (favourable to the LLM).** §V-A reports a significant difference
  "(t(48) = 3.179, p = 0.002)" with "a mean difference of 1.122" in favour of
  the AI document. Table A-1: AI document mean 8.450 (variance 1.838); human
  document mean 7.347 (variance 5.231). The authors note that the AI document
  "received more consistently high scores, while the human document had a wider
  range".
- **Completeness and attribution.** Completeness ratings were related to source
  attribution for both documents (t(84) = 5.24 and t(84) = 6.30, both
  p < 0.001); of those who rated the AI document "Fully Complete", 57.1%
  identified it as AI-made (Table A-3).
- **Perceived source and score.** Documents that participants believed to be
  human-made scored higher (mean 8.52) than those they believed AI-made (7.38),
  whatever the true source.
- **Source identification (near chance, skewed to "AI").** "60.5% of
  Participants correctly identified Document 01 as AI-generated, while only
  41.9% accurately recognized Document 02 as human-generated" (Table A-2;
  t(41) = 2.44, p = 0.019).
- **Completeness (no significant difference).** §V-C (verbatim): "We did not find any
  significant statistical difference"; t(94) = 0.155, p = 0.877. The "+10.2%"
  in the abstract is the AI document's higher share in the "fairly complete"
  category; the human document had a 14.3% higher share of "Not Complete".
- **AI familiarity.** Daily users rated the AI document 8.64 and the human
  document 7.31 (p = 0.002, Table A-5); other usage groups gave no reliable
  signal. Only the "intermediate" expertise group differed in identification
  (63.2% against 31.6%, p = 0.046, Table A-6).
- **Cost and speed.** Table A-7 prices the LLM document at $0.05988 from
  average token counts; §VI gives "AI = $0.06, Human = $100". The abstract's
  "720× the speed" has no derivation in the body.
- **Length.** AI documents were on average five user stories longer (§VI); the
  feature averages are 38.16 (GPT-4, in pre-tests) and 33.07 (experts).

## Derived calculations

Recomputed by script: 272 × $0.00003 + 862 × $0.00006 = **$0.05988**;
0.05988 / 100 = **0.06%**. 8.450 − 7.347 = **1.103**, not the stated 1.122; the
degrees of freedom (48) imply 49 pairs while n = 50 is stated, so the two
figures may rest on different subsets. Table A-1's standard deviations (1.344,
2.266) are not the square roots of its variances (1.838 → 1.356; 5.231 →
2.287). Table A-4 prints 43.6% where §V-C says 43.9%. One hour against 720×
implies 5 seconds per LLM document; the paper does not state this.

## Source-author interpretation

Abstract (verbatim): "LLMs will play an increasingly important role in
requirements engineering". The authors see LLMs as "first draft agents" whose
drafts human experts "validate and refine", note the "financial incentive" to
replace much expert work, say that LLM output here shows "a certain lack of
creativity and intuition that is important during the RE process", and say the
study "is a small sample of the work that
goes into the full process of RE".

## Repository interpretation

A sponsor-run comparison of a first draft of epics and features: idea owners
rated a GPT-4 list as somewhat better aligned with their idea than a list a
freelancer wrote in one hour without talking to them. The human baseline is
therefore not ordinary elicitation, which the authors say takes weeks of
exchange. The fixed "01"/"02" labels, the different minimum sizes asked of the
LLM (40) and the freelancers (20) and the raters' own perception as the only
quality measure limit what the difference means. The cost and speed figures
describe generation only; the time a person needs to read, check and correct a
longer generated list was not measured.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| ALT-1 | Supports (weak; drafting only) | Idea owners rated the LLM draft as more aligned (+1.1 on a 10-point scale) than a one-hour freelance draft, with no significant difference in perceived completeness (p = 0.877; not an equivalence test). Perceived alignment is not correctness, and the baseline is constrained. |
| REQ-1 | Context | Establishes the exposure side only: a draft at about 0.06% of the cost of an expert hour. No mistaken assumption, downstream error or rework is measured. |
| H0-A | Context | One priced example of uneven cost change at the drafting step (generation cost only; checking cost not measured). |

**Source hypothesis comparison.** An adequate-substitution account (ALT-1)
predicts that requesters find LLM drafts at least as good as expert drafts; a
propagation account (REQ-1) predicts that fast drafts carry unresolved
assumptions that later cost rework. The source observes the first prediction
for perceived alignment and is silent on the second, so it cannot separate
them.

## Source strength

- Source kind: study (company research group; preprint).
- Design (studies): descriptive, survey or case study. Paired ratings of two
  documents per participant; no randomisation of label or order described.
- Selection: Major concern. Self-selected, mostly paid crowd participants; 78%
  daily AI-tool users (§IV-C, Table I).
- Confounding: Major concern. Fixed document labels; different size
  instructions for LLM and experts; a different freelancer per submission;
  no stakeholder dialogue for either (§IV, Appendix).
- Measurement validity: Major concern. Outcomes are the requester's perception
  on single items; t-tests on a three-category rating; a survey bug removed
  some responses (§IV-D, §IV-E).
- Precision and reported uncertainty: Minor concern. n = 50 with test
  statistics; no intervals; small internal inconsistencies (see derived
  calculations).
- Conflict of interest: Major concern. Both authors are at Crowdbotics, and the
  acknowledgement reads "We would like to thank Crowdbotics for sponsoring this
  research." The basis for the mark is that the employer sponsors a study whose
  conclusion favours adopting LLMs in software requirements work; the paper
  does not describe the company's products.
- Transparency of data, method or code: Major concern. Prompt and job post are
  printed, but no data and none of the rated documents are released.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; five major
  concerns.

## What the source does not establish

Correctness, feasibility or testability of the requirements; any downstream
effect on implementation, tests or rework; quality against real elicitation
with stakeholder dialogue; the time needed to review either document; effects
with later models.

## Limitations, conflicts and external validity

§IV-F (authors): single-instance comparison, subjective evaluations,
self-reported expertise, small sample, and the assumption that a single-shot
prompt "would equate to roughly 1 hour of human work". Sponsor and employer:
Crowdbotics. The C2 Candidate Register describes the company's products; that
description is not in the paper and is not adopted here.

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

- Source ID and exact version: P-2025-15, arXiv v2 (2025-02-04), read
  2026-12-12.
- Search on 2026-12-12: "2501.19297", "Hymel", "Crowdbotics", "720" with
  "speed", title fragments across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
  `GLOSSARY.md` and `DOCTRINE.md`. No use before this PR; the #147 discovery
  records mention the candidate.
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
