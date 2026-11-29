+++
source_ids = ["P-2026-13"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-29"
independent_review = "Confirmed"
current_use = ["REFERENCES.md"]
+++

# Kaufman et al.: programmers judging LLM-generated assertions, with and without comments

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D17, routed "Accept for Flow A" in the
[#111 Candidate Register](../../governance/reviews/issue-111-2026-10-23-candidates.json)).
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

Zhanna Kaufman, Yuriy Brun, Adithya Murali and Madeline Endres. *Programmers Are
Poor and Overconfident Judges of LLM-Generated Assertions*.
[arXiv:2607.08885v1](https://arxiv.org/abs/2607.08885v1), 9 July 2026, the only
version listed. No comment, journal reference or venue; preprint. RQ2 was
pre-registered on OSF (repository not opened).

**P-2026-13; primary empirical research; controlled online experiment with a
think-aloud study.** Reviewed object: arXiv **v1**. Read on 2026-11-29 through
WebFetch (abstract page and v1 HTML, two passes; quotes confirmed by exact-string
prompts). Figures 4 and 6 are not extractable; one Figure 5 row is garbled and is
not used.

## Research question, design and population

RQ1: how the logical correctness of an LLM-generated postcondition affects
programmers' ability to judge it; RQ2 (pre-registered): how the presence and
quality of LLM-generated comments affect those judgments; RQ3 (exploratory):
which assertion features correlate with performance; RQ4: how programmers reason
(think-aloud). Task: judge whether a Python `assert` postcondition correctly
describes a function, assuming the implementation is correct, with a confidence
rating; ten stimuli per participant. Materials: 26 HumanEval functions, each with
one correct and one incorrect postcondition and five comment conditions (exact,
over-specified, under-specified, incorrect, no comment), 260 stimuli "balanced
within and across participants" (as extracted). §3.1.2: "Endres et al. used
GPT-3.5-turbo and GPT-4 to generate postcondition/comment pairs"; §9 says "We used
GPT-3.5-turbo to generate assertion comments" (a minor source-internal
difference). Participants (§5, verbatim): "We collected 106 survey submissions, of
which 86 met our inclusion criteria and were retained for analysis." Recruited at
three US public universities and through software-company contacts; 66.3%
professional developers. Think-aloud: ten participants, five stimuli each, exact
comments only. Mixed-effects models; no multiple-comparison correction.

## Directly observed findings

Every summary result of §6:

- **Correctness (RQ1, adverse).** §6.1 (verbatim): "Participants correctly
  identified 73.9% of correct postconditions as correct, but only 49.0% of
  incorrect postconditions"; "(p < 0.001, OR = 2.94)". Abstract (verbatim): "they
  perform poorly when shown incorrect assertions (49% accuracy)".
- **Confidence.** Not significantly related to postcondition correctness or to
  whether the participant was right (p > 0.1), between about 4.0 and 4.1 on a 0–5
  scale (as extracted); no formal calibration metric.
- **Time.** Correctly rejecting an incorrect postcondition took longer (about 123 s)
  than wrongly accepting one (about 97 s), interaction p = 0.002 (as extracted).
  §6.1 (verbatim): "This suggests that detecting specification errors requires
  effort, and incorrectly accepting plausible assertions often occurs quickly."
- **Comments (RQ2, null overall).** Abstract (verbatim): "Surprisingly,
  natural-language explanations of assertions provided no overall benefit."
  Comment presence did not significantly improve accuracy, even exact comments
  (p > 0.1 in §6.2; the introduction says p > 0.05); the pre-registered hypothesis
  was not supported.
- **Under-specified comments (adverse).** Abstract (verbatim): "low-quality
  explanations could impair specification assessment accuracy (p = 0.037, OR =
  0.58)" (under-specified versus exact). Confidence was higher with under-specified
  comments than with none (about 4.25 versus 3.99, p = 0.005, as extracted). §6.2
  (verbatim): "Thus, under-specified comments may have increased perceived
  understanding without improving actual comprehension."
- **Features (RQ3, exploratory, partly favourable).** Completeness ratings tracked
  mutation-based completeness (ρ = 0.18, p < 0.001) and correct postconditions were
  rated more complete; type checks and arithmetic equalities were judged more
  accurately (OR about 2.1). Experience, Python expertise and LLM use did not
  predict accuracy (as extracted).
- **Think-aloud (RQ4).** Responses relying on intuition (12 of 50) were wrong 7
  times (as extracted).
- Abstract (verbatim): "Our findings suggest that, contrary to common assumptions,
  AI assistance may not improve the reliability of code comprehension and review."

## Derived calculations

Recomputed by script: 106 − 86 = 20 excluded; 26 functions × 2 postconditions × 5
comment conditions = 260 stimuli. 100 − 49.0 = 51.0% of incorrect postconditions
were accepted as correct. Microdata (OSF) were not opened; no model was re-run.

## Source-author interpretation

Programmers are much better at recognizing correct than incorrect LLM-generated
specifications and are equally confident either way; generated explanations do not
reliably help and under-specified ones can hurt; tools should help verify that
artifacts capture intent.

## Repository interpretation

In a controlled, small-function task, people reviewing LLM-generated specifications
accepted about half of the incorrect ones, and generated natural-language comments
did not improve this; vague comments lowered accuracy while raising confidence.
This is direct evidence against one specific proposed review aid (generated
explanations) in this setting, and a reminder that a human approval of generated
artifacts does not establish that errors were detected. It is not production
review, multi-function code or current models.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REV-2 | Weakens (within scope) | One component of "appropriate AI assistance" in review, generated explanations, gave no overall accuracy benefit and under-specified explanations reduced accuracy (OR 0.58) while raising confidence. Controlled task; other assistance forms are untested. |
| ALT-6b | Supports (within scope) | For the specified aid (generated comments), no meaningful added benefit in judgment accuracy, with a harm for under-specified comments. |
| REV-1 | Context | Not a demand/capacity test; it shows that human checking of generated specifications misses about half of incorrect ones even without overload. |
| TST-1 | Context | Incorrect generated postconditions were frequently accepted; joint code/test generation and missed violations in delivered code were not studied. |
| HUM-1 | Context | Judgment accuracy, not learning or retention. |

**Source hypothesis comparison.** The remedy account predicts that explanations
improve detection of incorrect assertions; the alternative predicts no gain or a
false-confidence effect. The source observes no overall gain and a
false-confidence pattern for under-specified comments, which favours the
alternative for this aid. Strength if used: moderate within the task (86
participants, pre-registered RQ2), weak for production review.

## What the source does not establish

That all explanation formats fail; effects with current models, realistic code or
team review; review effort in practice; whether reviewers would catch these errors
through tests or execution.

## Limitations, conflicts and external validity

§9: US universities and company contacts only; GPT-3.5-turbo-era comments;
HumanEval single functions with single assertions; no multiple-comparison
correction. Funding: "This work is supported by the National Science Foundation
under grant no. CCF-2210243." Affiliations: University of Massachusetts Amherst
and University of Wisconsin–Madison. No conflict is evident.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No report, README,
  map, protocol or attribution use.

## Repository integration audit

- Source ID and exact version: P-2026-13, arXiv v1 (2026-07-09), read 2026-11-29.
- Search on 2026-11-29: ID, "2607.08885", "Kaufman", "Endres", "postcondition",
  title fragments across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  Only the #111 review records mention it.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Integration status: proposed **Verified**, Last verified
  2026-11-29, pending the independent review below; not yet confirmed.

## Independent review

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the
  verification-proposal head, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review record: to be added at
  `governance/reviews/issue-153-2026-11-29-batch-b-independent-review.md`.
- Review date: — (pending).
