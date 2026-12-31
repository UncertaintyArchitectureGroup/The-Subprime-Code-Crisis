+++
source_ids = ["P-2025-16"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Pasquale et al.: three LLMs drafting a functional specification in an IT consulting company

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

- Version check on 2026-12-16: arXiv 2507.19113 lists v1 (25 July 2025) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-12, #147 C2 intake batch 2

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K11, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-review-2.md),
which followed the corrections from review 1. See the
[batch 2 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-implementation.md).

## Citation, version and access

Liliana Pasquale (University College Dublin), Azzurra Ragone and Emanuele
Piemontese (University of Bari) and Armin Amiri Darban (Polytechnic of Bari).
*Exploring the Use of LLMs for Requirements Specification in an IT Consulting
Company*. [arXiv:2507.19113v1](https://arxiv.org/abs/2507.19113v1), 25 July
2025, the only version listed on 2026-12-12. The arXiv comments field says the
paper was accepted for the Industrial Innovation Track of the 33rd IEEE
International Requirements Engineering Conference (RE 2025). The C2 Candidate
Register gives the published DOI 10.1109/RE63999.2025.00045; the publisher's
page was not opened, so the published version and its equivalence are not
confirmed. A footnote states that Piemontese "conducted a student internship at
Fincons group", the company studied.

**P-2025-16; primary empirical research; industrial case study with one project.**
Reviewed object: arXiv **v1**. Read on 2026-12-12: the abstract page and the v1 PDF (11
pages), downloaded with `curl` and converted with `pdftotext` in both modes; the whole
text was read. Figures 3–5 (story mappings) were read as images on 2026-12-31. The
online appendix (prompts, templates, interview transcript) was not opened.

## Research question, design and population

Stated objective (§IV): "to understand how much the LLMs can help the company,
and in particular the analysts, automate and speed up the requirement
specification process". No numbered research questions.

- **Setting (§III).** Fincons Group, an IT consultancy of about 2,000 staff;
  one project (AllRights, digital rights management) and one feature
  ("Availability"), chosen as of "intermediate complexity". Study run June to
  September 2024.
- **Workflow (§IV).** GPT-3.5-turbo, GPT-4o and Llama-3-70B, temperature 0.2,
  were given a summary of the elicitation documents (two presentations and
  meeting minutes) and the company templates, and produced user stories, an
  Epic document and one functional design specification (FDS) per story. Each
  model ran 30 times; a representative output was chosen by frequency. The
  text says both that the LLM made the summary and, under limitations, that
  the raw input "had to be summarized manually".
- **Comparison.** The 19 user stories the company's analysts wrote for the
  same feature.
- **Measures (§V).** Manual mapping of generated stories to analyst stories;
  syntactic defects found by the AQUSA tool; five semantic criteria scored 1 to
  3 by two authors, who then agreed scores (no agreement statistic; blinding
  not stated); a rejection rate (share of stories scored 1 on any criterion);
  and an interview and acceptance questionnaire with one analyst, the author of
  the original documents.

## Directly observed findings

- **Coverage (adverse in part).** Some analyst stories were covered by no model
  (the text names three). The authors attribute this to tacit analyst knowledge
  absent from the input documents: "if the initial documents do not provide
  clear and sufficient information, none of the models can generate the
  corresponding user stories".
- **Syntactic defects (Table I; favourable for two models).** Stories with at
  least one defect: analysts 7 of 19 (37%), GPT-3.5 7 of 13 (53.85%), GPT-4o 2
  of 20 (10%), Llama 1 of 14 (7.14%).
- **Semantic quality (Table II; mixed).** Rejection rate: analysts 15.79%,
  GPT-3.5 23.08%, GPT-4o 20%, Llama 28.57%. Language clarity: analysts 2.62,
  GPT-3.5 2.46, GPT-4o 2.4, Llama 2.36. Feature specificity: 2.38, 2.31, 2.4,
  2.21. GPT-4o scored at or above the analysts on the other three criteria:
  rationale clarity 2.95 against 2.92, problem orientation 2.9 against
  2.85, internal consistency 2.95 against 2.77. The authors: analysts' stories
  "obtained the smallest rejection rate", and "GPT4 performs better than the
  other models for all semantic criteria except for language clarity (LC)"
  (Table II shows GPT-3.5 higher on internal consistency, 3 against 2.95).
- **Documents.** GPT-3.5 output was redundant; GPT-4o more concise but
  sometimes fragmented one feature across stories; Llama shorter and less
  detailed. §V-A: "their outputs often require manual refinement to bridge gaps
  in completeness and usability".
- **Analyst's assessment (one person).** The generated stories "provide a list
  of feature without giving specificity on the concrete functionality to be
  implemented"; the Epic document resembled a high-level checklist; the FDS
  lacked technical depth for direct use. Acceptance scores 3 or 4 of 5. The
  analyst estimated that drafting time "could result in time savings of 10% to
  15%". No time was measured.
- **Cost (Table IV).** Total model cost for the experiment: €3.60 (GPT-3.5),
  €24.80 (GPT-4o), €11.80 (Llama).

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REQ-1 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-10.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Analyst stories without a counterpart | Figures 3, 4 and 5 show, for each model separately, 7 of the 19 analyst stories (37%) linked to no generated story (GPT-3.5, GPT-4o, Llama alike), and 12 linked. Three IDs are unmatched by all three (SDP-37352, -37999, -36781). The text nevertheless says "Almost all US generated by Llama ... have a direct one-to-one match" and that this "indicates Llama could provide good coverage" | pp. 6-7, Figures 3-5; §V-A |
| Defects by type | Table I by defect type (analysts / GPT-3.5 / GPT-4 / Llama): conjunctions 21.05 / 46.15 / 0 / 7.14%; non-uniform format 10.53 / 46.15 / 10 / 0%; repetition 10.53 / 0 / 0 / 0%. | p. 8, Table I |
| Criteria for the whole set of stories | "The US generated by the analysts and LLMs satisfied all the quality criteria expressed over the entire set of US" (set-level criteria, not scored) | p. 8, §V-B |
| Comparison of documents by the analyst | The interviewed analyst "found that a human-written FDS document was more contextually accurate and detailed" | p. 9, §V-C |

## Derived calculations

Recomputed by script. Table I shares match the counts (7/19 = 36.8%, 7/13,
2/20, 1/14). Table II's "Avg" column does not equal the mean of the five
criteria for the three models: GPT-3.5 prints 3 (mean of its row 2.69), GPT-4o
2.95 (2.72), Llama 2.86 (2.60); each printed value equals that row's internal
consistency score. The analysts' printed 2.71 is the row mean. On recomputed
means the analysts (2.71) are level with GPT-4o (2.72) and above the other two.
Rejection rates correspond to 3 of 19, 3 of 13, 4 of 20 and 4 of 14. The
analysts' criterion means fit 13 scored stories (for example 31/13 = 2.38)
better than 19, which the paper does not explain.

## Source-author interpretation

Abstract (verbatim): "LLMs can help automate and standardize the requirements
specification, reducing time and human effort. However, the quality of
LLM-generated FDS highly depends on inputs and often requires human revision."
The authors call GPT-4o the best model, note that the analyst's answers "could
be biased" towards the status quo, and advocate the LLM as a drafting tool with
analyst oversight.

## Repository interpretation

The one industrial comparison in this batch with real elicitation inputs and
professionally written requirements as the reference. It shows better form
(fewer syntactic defects for two of three models), no better meaning (more
stories rejected on a semantic criterion for every model, although the rates
differ by one or two stories: 3 of 19 against 3 of 13, 4 of 20 and 4 of 14;
GPT-4o's criterion means are level with or slightly above the analysts' on
four of five criteria) and
gaps wherever the needed knowledge was not written down. "Reducing time and
human effort" rests on one analyst's estimate of 10–15% for drafting, with the
same analyst saying the drafts need significant rework; no time was measured.
The printed averages that favour the models are a table error. The comparison
is of documents, not of what was later built from them.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REQ-1 | Context (bears on the precondition; weak) | In a real project, LLM drafts were well formed but omitted requirements that depended on unwritten analyst knowledge and were more often semantically rejected. Whether such drafts, once used, raise downstream semantic rework is not observed, so the row is `Context`, as for the batch 1 sources that show a precondition without propagation. |
| ALT-1 | Weakens (within scope; weak) | The drafts did not substitute for analyst work: every model had a somewhat higher semantic rejection rate than the analysts (a difference of one or two stories), some stories were never produced, and the analyst judged the documents unusable without rework. |
| H0-B | Context | The estimated saving (10–15% of drafting time) is small against the reported need for refinement; neither was measured. |

**Source hypothesis comparison.** ALT-1 predicts drafts of adequate quality
with less effort; REQ-1 predicts fluent drafts that leave intent and domain
assumptions unresolved. The source observes good form with missing and less
acceptable content, which fits REQ-1's precondition better than ALT-1 in this
setting. It does not observe what REQ-1 finally predicts, more semantic rework
after such drafts are used, because the drafts were not used for development.

## Source strength

- Source kind: study.
- Design (studies): descriptive, survey or case study. One project, one
  feature; generated documents compared with analyst documents.
- Selection: Major concern. One company, project and feature chosen with the
  company; one interviewed analyst.
- Confounding: Major concern. Models received a summary, not the analysts'
  full knowledge; a representative output was selected from 30 runs; no
  control of prompt effects.
- Measurement validity: Minor concern. A published framework and tool, but
  scores by two authors without stated blinding or agreement statistic, and a
  mis-computed average column.
- Precision and reported uncertainty: Major concern. 13 to 20 stories per
  producer; no intervals or tests.
- Conflict of interest: Major concern. One author interned at the company
  studied, and the study's data and comparator come from that company;
  public regional funding (TITANUX project, Apulia Region). The
  funding statement is in section VIII, Acknowledgment (read in the original
  on 2026-12-17, v1 PDF; the brief's Limitations records the funding without
  its location); a
  conflict-of-interest statement is not stated (none in the v1 PDF). The
  paper describes Fincons Group as an IT consultancy
  "specializing in digital transformation" (footnote 1; read in the original
  on 2026-12-17, v1 PDF; not recorded elsewhere in this brief) whose
  analysts write the
  specifications used as the comparator; it does not say that Fincons sells
  LLM-based specification tools or services. Product and judgment: Fincons
  offers clients a generative-AI engine and method for modernising legacy
  applications, with "Automatic generation of readable code, technical
  documentation and test cases" and "production of the functional and
  technical documentation of the current state", and invites readers to
  "Request a demo" (Fincons product page,
  [D-2026-14](../documentary/2026-fincons-genai-application-modernisation-page.md),
  https://www.finconsgroup.com/offering/proprietary-solutions/genai/the-power-of-genai-for-application-modernisation.kl,
  opened on 2026-12-20; the page shows no prices, and the author reads an
  offer with a demo request as selling). The study evaluates LLM
  generation of software specification documents (user stories, an Epic and
  functional design specifications) in the company's own project work, so
  the author judges this a service of the kind studied: both use generative
  AI to produce software documentation, although the page describes
  documentation of existing applications, not specifications of new
  features, and does not mention requirements. A company link and a service
  of that kind are both visible, which makes this a major concern whatever
  the direction of the results. The mark rises from `Minor concern`
  (2026-12-17) and the count of major concerns from three to four.
- Transparency of data, method or code: Minor concern. Prompts and templates
  are in an online appendix (not opened); "The data used in this study is not
  fully publicly available due to privacy and confidentiality reasons."
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; four major
  concerns (selection, confounding, precision, conflict of interest).

## What the source does not establish

Time or effort actually saved; quality of software built from generated
requirements; rework caused by generated requirements; results for other
projects, companies or later models; the effect of LLM use during elicitation.

## Limitations, conflicts and external validity

Authors (§VI): one project and domain; token limits that forced summarisation
"increased the risk of critical information loss"; dependence on 2024 models;
one analyst, whose view may be biased. Funding: TITANUX, Apulia Region.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 2. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of REQ-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.
  State on 2026-12-29, after every row of REQ-1 was labelled again (#236,
  step 5): REQ-1: `Not informative` (`mixed-results`) / `Weak`. The matrices hold
  the current labels.

## Repository integration audit

- Source ID and exact version: P-2025-16, arXiv v1 (2025-07-25), read 2026-12-12.
- Search on 2026-12-12: "2507.19113", "RE63999", "Pasquale", "Ragone", "Fincons", "Functional Design Specification" across `report/`, `README.md`,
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
