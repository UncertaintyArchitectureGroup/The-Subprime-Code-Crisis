+++
source_ids = ["P-2026-17"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Broccia et al.: requirements inspection by novices with and without ChatGPT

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

- Version check on 2026-12-16: arXiv 2608.21298 lists v1 (21 August 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-12, #147 C2 intake batch 1

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K46, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. Independent review: review 1 returned
`Corrections required`, and review 2 of the corrected head returned
`Confirmed` (records linked under *Independent review*). See the
[batch 1 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-1-implementation.md).

## Citation, version and access

Giovanna Broccia, Julian Frattini, Chetan Arora, Maurice H. ter Beek,
Alessandro Fantechi, Andreas Vogelsang and Alessio Ferrari. *Human-AI
Collaboration in Requirements Engineering: Evidence of the Negative Effect of
LLMs on Requirements Inspection*.
[arXiv:2608.21298v1](https://arxiv.org/abs/2608.21298v1), 21 August 2026, the
only version listed on 2026-12-12. The manuscript uses the LIPIcs template with
an unfilled DOI ("10.4230/LIPIcs..."); no venue is named, so peer review is not
established. Licence on the manuscript: CC-BY 4.0. Affiliations: CNR–ISTI
(Pisa), Chalmers University of Technology, Monash University, University of
Florence, University of Duisburg-Essen and Trinity College Dublin.

**P-2026-17; primary empirical research; controlled crossover experiment with
students.** Reviewed object: arXiv **v1**. Read on 2026-12-12: the abstract
page and the v1 PDF (21 pages), downloaded with `curl` and converted with
`pdftotext -layout`; the whole text was read. Figures 3–5 were read only
through the text that describes them; the replication package
(doi:10.5281/zenodo.18360108, reference [17]) was not opened.

## Research question, design and population

RQs (§3.1, verbatim): "What is the impact of LLM support on the time required
to perform RI?"; the accuracy of requirements smell identification (RQ2); and
the accuracy of classifying identified smells as nocuous (RQ3). RI is
requirements inspection.

- **Participants (§3.2).** 34 BSc students in Computer Engineering at the
  University of Florence, "opportunistically recruited based on availability",
  with a bonus toward the course exam. Two groups of 17, allocated by optimal
  matching (Mahalanobis distance) on self-reported proficiency in RI and in
  using LLMs. The text does not say that the two matched groups were assigned
  to the two sequences at random.
- **Design (§3.4).** Two periods one week apart (May 2025). Period 1: group 1
  without ChatGPT, group 2 with ChatGPT; period 2: reversed. ChatGPT models
  "from the GPT-4o and GPT-4.1 families", depending on subscription tier and
  quota.
- **Objects (§3.3).** A different document in each period for everyone:
  Arkanoid in the first session (40 requirements, 21 smells), Snake in the
  second (39 requirements, 19 smells). Document is therefore tied to period.
  Nine smell types; each requirement holds at most one smell. Ground truth by
  consensus of authors; no inter-rater statistic (§6).
- **Procedure.** "The inspection tasks were performed without time
  constraints"; participants could finish outside the classroom and recorded
  start and end times themselves. Two participants did so in period 1.
- **Outcomes and analysis.** Duration in minutes; detection accuracy as
  macro-averaged F1; classification accuracy (nocuous or innocuous) as F1 on
  correctly detected smells. One Bayesian regression per outcome (brms/Stan),
  with a participant-level intercept, period, sequence and covariates, and
  N(0, 1) priors. The models also include the mediator LLM-usage and, for RQ2
  and RQ3, duration, so the reported effects are direct effects from the
  model, not differences of raw means; the manuscript does not print the full
  model terms.

## Directly observed findings

Every summary result of §4. The paper gives these results in prose and
figures; it prints no posterior intervals as numbers.

- **Duration (RQ1, no credible difference).** §4.1: mean durations with and without
  ChatGPT are close and the 95% credibility intervals overlap. Period 2 was
  about 5 minutes shorter, "not significant".
- **Detection accuracy (RQ2, adverse).** §4.2 (verbatim): "Observations from
  the control group (i.e., participants not using ChatGPT) achieved about 8%
  higher F1 -scores on average. The total uncertainty around these averages,
  represented by the 95%-credibility intervals, still overlaps."
- **Period, sequence and carryover.** F1 was more than 10% higher in period 2
  in both sequences. Group 1 (no ChatGPT first) improved by about 12% between
  periods; group 2 (ChatGPT first) "improved by only ∼ 7%". The answer box
  states the same contrast as "6% instead of 12% improvement" and as a learning
  effect reduced "by half". The authors call this "a clear indication of a
  carryover effect".
- **Classification (RQ3, no difference).** §4.3 (verbatim): "using ChatGPT has
  virtually no effect on accuracy when classifying correctly detected smells as
  nocuous". Improvement between periods of about 5% (group 1) and about 3%
  (group 2).
- **Duration and accuracy.** Longer durations go with lower detection and
  classification F1. The authors treat this as non-causal, confounded by skill
  or motivation, which were not measured (§6).
- **Other covariates.** No other covariate shows an effect; the authors draw no
  conclusion from the self-reported proficiency variables (§6).

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 and REQ-1 are labelled again, a second session
compared this brief with the original for results that it did not record (rule *What a
brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-09.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Duration of the inspection | Without ChatGPT about 63 minutes (95% interval about 36-112); with it about 65 (about 38-116) | Fig. 3a, p. 12 |
| Detection of smells | F1 about 0.30 (about 0.13-0.52) without, about 0.22 (about 0.10-0.42) with. | Fig. 3b, p. 12 |
| Classification of severity | F1 about 0.57 (0.40-0.72) without, about 0.555 (0.40-0.71) with. | Fig. 5a, p. 14 |
| Detection by group and period | Group 1: period 1 about 0.22, period 2 about 0.345. Group 2: about 0.20 and about 0.26. All four intervals are wide and overlap. | Fig. 4a, p. 13 |
| What Figures 4a and 5b plot | The Group 1, period 1 point in Fig. 4a (about 0.22) equals the "gpt" point in Fig. 3b, although Group 1 worked without ChatGPT in period 1. The "Period 1" point in Fig. 5b (about 0.555) equals the "gpt" point in Fig. 5a. Both figures therefore appear to be model predictions with LLM support held at "gpt", not the observed group-by-period cells. This is a repository inference from matching values; the paper says only that effects hold "all others constant at representative levels" | Figs. 3b, 4a, 5a, 5b; p. 12 |
| Use of ChatGPT, self-reported | `gpt.use`: "Self-reported number of requirements for which the LLM was used during the inspection task (when available)", scale {0, 1-10, 11-20, 21-35, 36-40}. No distribution is reported. | Table 2, p. 8 |
| Training before the sessions | The training lesson before the sessions covered "basic principles of prompt engineering" | Section 3.5.1, p. 9 |
| Proficiency in the duration model | The duration model has the term "beta llm x prof.llm", an interaction of LLM support with self-rated LLM proficiency. | Section 3.6.3, p. 11 |
| Preferences and unreported results | Post-test questionnaires gathered "qualitative comments ... participants' preferences between the two variants"; no result is reported. "Due to the page limitation, this section reports only meaningful results" | pp. 8, 12 |
| Ambiguity among the smells | "ambiguities" is one of nine smell types. The score is macro-averaged over types, and no per-type result is given. | Table 1, p. 6; p. 9 |

## Derived calculations

None beyond reading the text. Two points on the paper's own numbers: the
improvement of the ChatGPT-first group is "∼ 7%" in §4.2 and "6%" in the answer
box; and "by half" compares 6% or 7% with 12%. The paper writes differences in
F1 as percentages; on a 0–1 scale these read as points of F1 (Figure 3b axis
runs from 0.1 to 0.5), and this brief keeps the paper's wording.

## Source-author interpretation

Abstract (verbatim): "LLM support negatively affects smell detection accuracy
but has no significant effect on smell classification or task duration." The
authors suggest over-reliance and automation bias as a possible explanation
("One plausible explanation"), say that early reliance "may hinder the
development of inspection skills", and advise against using an LLM as the
primary aid during initial defect detection by novices. They call for
replication with professional inspectors and industrial requirements.

## Repository interpretation

A small controlled experiment with students: giving novice inspectors free
access to ChatGPT did not shorten requirements inspection and was associated
with lower smell-detection accuracy, with overlapping intervals. The abstract's
"negatively affects" is stronger than the §4.2 statement that the intervals
overlap; the repository uses the §4.2 wording. The smaller between-period gain
of the ChatGPT-first group is a sequence-by-period contrast in which period is
tied to the document inspected, so "learning" cannot be separated from a
difference between the two documents interacting with the groups. More
basically, in a two-period, two-sequence crossover the difference between the
two groups' between-period gains is the same contrast as the treatment effect
(group 1 gain minus group 2 gain equals twice the ChatGPT effect), and
carryover is aliased with the difference between the groups. On raw means a
negative ChatGPT effect would make group 1 gain less, the opposite of what the
paper reports beside a negative effect, so the "reduced learning" figures
depend on model terms that the manuscript does not show. They were not checked
against the replication package. The study
measures detection of seeded smell types in short game specifications; it does
not measure what happens to undetected ambiguity in later implementation or
tests.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REQ-1 | Context (bears on one precondition; weak) | The first REQ function is discovering ambiguity. With LLM support novices detected seeded smells less accurately (about 8% F1, intervals overlap), with no credible time difference. Propagation into implementation, tests or semantic rework is not measured, and the LLM here assists inspection, not drafting. |
| ALT-1 | Weakens (within scope; weak) | Free ChatGPT access did not improve the defect-detection function for novice inspectors, and no credible time difference was found (overlapping intervals; not an equivalence test). |
| HUM-1 | Cannot distinguish | The paper reports that the group that first inspected with ChatGPT improved less in the later session without it (about 6–7% against 12%). In a two-by-two crossover this contrast is the treatment contrast, confounded with differential carryover (itself aliased with sequence); period is tied to document, and no interval or model term is printed; the replication package was not opened. |

**Source hypothesis comparison.** A substitution or assistance account (ALT-1)
predicts equal or better detection, or less time, with the LLM. A displaced-
checking account predicts lower detection with no time saving. The source
observes no credible time difference and lower detection whose intervals overlap, which
leans against the assistance account for novices in this task without
excluding a null effect. Neither account's downstream prediction (semantic
errors or rework) is observed.

## Source strength

- Source kind: study.
- Design (studies): quasi-experimental. Crossover with matched groups;
  within-participant comparison; random assignment to sequence not stated
  (§3.2).
- Selection: Minor concern. Opportunistic sample of 34 students from one
  course, with an exam bonus (§3.2).
- Confounding: Major concern. Each participant serves as own control, but the
  authors report carryover (§4.2), which biases a crossover estimate; period is
  tied to document; allocation to sequence is not stated to be random (§3.2);
  skill and motivation were not measured (§6).
- Measurement validity: Minor concern. Ground truth by author consensus without
  an agreement statistic; self-recorded times; seeded smell types, at most one
  per requirement (§6).
- Precision and reported uncertainty: Major concern. n = 34; intervals for the main
  effect overlap and are shown only in figures (see *Further results of the original*);
  no interval is printed for the carryover contrast (§4).
- Conflict of interest: Minor concern. Funding and competing interests are not
  stated: no funding or competing-interest statement appears in the
  manuscript (front matter and end matter of the v1 PDF); the authors
  are at universities and a public research institute, and no vendor or
  sponsor link is visible.
- Transparency of data, method or code: Minor concern. A replication package
  is cited (doi:10.5281/zenodo.18360108) but was not opened in this review, and
  the manuscript omits the full model terms.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; two major
  concerns (confounding, precision).

## What the source does not establish

Effects for experienced or professional inspectors; effects on industrial
requirements; any effect of LLM-drafted requirements; propagation of missed
ambiguity into code, tests or rework; durable skill loss (one follow-up session
one week later); effects of a constrained or staged use of the LLM.

## Limitations, conflicts and external validity

§6: students, simplified requirements, a predefined set of smell types, small
sample, subjective modelling choices, self-reported proficiency scales, no
inter-rater statistic for the ground truth, and tasks that could be finished
outside class. Self-reported English proficiency averaged 3.5 on a 1–5 scale
(§5.1). Model version varied by participant subscription. No funding statement
was found in the text.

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
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had a row there since 2026-12-17, under
  #177). State on 2026-12-28, after every row was labelled again and the remedy
  part was divided (#236): remedy, AI tools for the receiving role: `Weakens` /
  `Weak`. The matrices hold the current labels. The register is a non-resetting
  `Current use` path, so no state or date changes.

## Repository integration audit

- Source ID and exact version: P-2026-17, arXiv v1 (2026-08-21), read
  2026-12-12.
- Search on 2026-12-12: "2608.21298", "Broccia", "Frattini", "requirements
  inspection", "requirements smell" across `report/`, `README.md`,
  `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md`. No use
  before this PR; the #147 discovery records under `governance/reviews/`
  mention the candidate.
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
