+++
source_ids = ["P-2026-13"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-30"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Kaufman et al.: programmers judging LLM-generated assertions, with and without comments

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`kaufman-assertion-study`); REV-2 `Weakens` / `Weak` (`kaufman-assertion-study`); TST-1 `Cannot distinguish` / `Weak` (`kaufman-assertion-study`); TST-2 `Cannot distinguish` / `Weak` (`kaufman-assertion-study`);
the assessment sentences that name it are traced in the
[C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md) (section "Flow D integration audit (cluster
end, same PR)"). `report/appendices/mechanism-hypotheses.md` is added to
`Current use` here and in the [Source Registry](../SOURCES.md). Source, version
and findings are unchanged; evidence review stays **Reviewed brief**.

Integration audit is proposed as **Verified / 2026-11-30** in the separate
final verification PR for #146 (verification-proposal commit of 2026-11-30). PR
#159 merged the #146 use with this source at `Needs re-verification` / —,
because its previous `Last verified` (2026-11-29, #153) left no strictly later
date on that day. The cluster-end audit of the #146 use, in the C1
implementation record, was part of the head that the #146 review 3
([record](../../governance/reviews/issue-146-2026-11-29-c1-review-3.md))
confirmed; that review did not verify this source. The final audit against
`main` at `84d32ed` (after PRs #160 and #161) is in the
[final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md):
every use, this brief, the registry row and `Current use` are unchanged since
#159, and no sentence that names this source changed on `main` after #159.
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv abstract page gives v1 (9 July 2026) as the current version; no later version.

As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, this head already carries the proposed state, the proposed date and
`independent_review = "Confirmed"` in the front matter. **No independent review
of this final verification has taken place yet**: these values are a proposal
for the review to be recorded at
`governance/reviews/issue-146-2026-11-30-final-verification-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-11-30;
any other outcome or date changes the state or date in a new commit and the
review is repeated. The #153 sections and bullets below (*Current state*, the
dated #153 search and the *Integration status* history under *Repository
integration audit*, and *Independent review*) are history: the #153
reviews confirmed this source and its earlier use with `Verified /
2026-11-29`, which #146 reset; this section supersedes them as the current
state.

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
  0.58)" (under-specified versus **exact** comments, the reference category).
  Against **no comment**, accuracy was 54.3% (under-specified) versus 62.7% (no
  comment), described as "Anecdotally" lower, with **no test reported**. Confidence
  was higher with under-specified comments than with **no comment** (about 4.25
  versus 3.99, p = 0.005, as extracted). §6.2
  (verbatim): "Thus, under-specified comments may have increased perceived
  understanding without improving actual comprehension."
- **Response time by comment condition (cost).** Comment condition affected
  response time (p = 0.022; estimated marginal means, as extracted): no comment
  94.3 s, exact 114.5 s, under-specified 111.8 s, over-specified 109.6 s,
  incorrect 105.3 s. §6 (verbatim): "Participants took the longest time to respond
  when looking at exact comments." Every comment condition took longer than no
  comment, without an overall accuracy gain.
- **Features (RQ3, exploratory, partly favourable).** Completeness ratings tracked
  mutation-based completeness (ρ = 0.18, p < 0.001) and correct postconditions were
  rated more complete; type checks and arithmetic equalities were judged more
  accurately (OR about 2.1). Less favourable: implications (OR 0.69, p = 0.05) and
  element-property assertions (OR 0.66, p = 0.07) "were associated with decreased
  performance" (as extracted). Experience, Python expertise and LLM use did not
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
did not improve this, and every comment condition lengthened responses (94.3 s
with no comment to 114.5 s with exact comments). Under-specified comments were
less accurate than exact ones (OR 0.58) and raised confidence relative to no
comment (4.25 versus 3.99); against no comment their accuracy was lower (54.3%
versus 62.7%) but untested.
This is direct evidence against one specific proposed review aid (generated
explanations) in this setting, and a reminder that a human approval of generated
artifacts does not establish that errors were detected. It is not production
review, multi-function code or current models.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REV-2 | Weakens (within scope) | One component of "appropriate AI assistance" in review, generated explanations, gave no overall accuracy benefit; under-specified explanations were less accurate than exact ones (OR 0.58) and raised confidence relative to no comment (4.25 versus 3.99, p = 0.005); against no comment, accuracy 54.3% versus 62.7%, no test reported. Controlled task; other assistance forms are untested. |
| ALT-6b | Supports (within scope) | For the specified aid (generated comments), no meaningful added benefit in judgment accuracy, at a time cost (response time p = 0.022; 94.3 s with no comment versus 105.3–114.5 s with comments). Under-specified comments were less accurate than exact ones (OR 0.58) and raised confidence relative to no comment; their accuracy against no comment (54.3% versus 62.7%) was not tested. |
| REV-1 | Context | Not a demand/capacity test; it shows that human checking of generated specifications misses about half of incorrect ones even without overload. |
| TST-1 | Context | Incorrect generated postconditions were frequently accepted; joint code/test generation and missed violations in delivered code were not studied. |
| HUM-1 | Context | Judgment accuracy, not learning or retention. |

**Source hypothesis comparison.** The remedy account predicts that explanations
improve detection of incorrect assertions; the alternative predicts no gain or a
false-confidence effect. The source observes no overall gain and a
false-confidence pattern for under-specified comments, which favours the
alternative for this aid. Strength if used: moderate within the task (86
participants, pre-registered RQ2), weak for production review.

## Source strength

- Source kind: study (preprint; no venue).
- Design (studies): quasi-experimental. Controlled online experiment with
  correctness and comment conditions varied within participants; stimuli
  "balanced within and across participants" (as extracted). Random allocation
  of stimuli is not stated (read in the original on 2026-12-17, v1 HTML §3.1;
  not recorded elsewhere in this brief).
- Selection: Minor concern. 86 of 106 submissions retained under inclusion
  criteria (§5); recruited at three US public universities and through
  software-company contacts; 66.3% professional developers. Recruited through
  email lists and Slack channels at three public universities and snowball
  sampling seeded by software-company contacts (§5); US universities and
  company contacts only (§9).
- Confounding: No concern. Correct and incorrect postconditions and the five
  comment conditions come from the same 26 HumanEval functions and are balanced
  within and across participants, so the comparisons are within the same task
  set (§3.1, §3.1.1).
- Measurement validity: Minor concern. Judging a single `assert` postcondition
  of a small HumanEval function is a direct measure of judgment accuracy in
  this task, but not of production review; GPT-3.5-turbo-era comments;
  HumanEval single functions with single assertions (§9); confidence on a 0–5
  scale with no formal calibration metric.
- Precision and reported uncertainty: Minor concern. The relied-on results
  carry a p-value and odds ratio ("(p < 0.001, OR = 2.94)", §6.1; "(p = 0.037,
  OR = 0.58)", abstract) but no interval in the brief; mixed-effects models; no
  multiple-comparison correction (§4.1).
- Conflict of interest: No concern. Public funding: "This work is supported by
  the National Science Foundation under grant no. CCF-2210243." University
  affiliations only (Acknowledgements).
- Transparency of data, method or code: No concern. RQ2 pre-registered on OSF;
  the source states that "Our stimuli, pre-registration, data, analysis
  scripts, and results are available at a repository on the Open Science
  Framework" (read in the original on 2026-12-17, v1 HTML, section "Data
  Availability"; not recorded elsewhere in this brief). The OSF repository was
  not opened.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; no major
  concerns.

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

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`kaufman-assertion-study`); REV-2 `Weakens` / `Weak` (`kaufman-assertion-study`); TST-1 `Cannot distinguish` / `Weak` (`kaufman-assertion-study`); TST-2 `Cannot distinguish` / `Weak` (`kaufman-assertion-study`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had a row there since 2026-12-17, under
  #177). State on 2026-12-26, after the re-labelling under #236: remedy
  `Weakens` / `Weak`. The matrices hold the current labels. The register is a
  non-resetting `Current use` path, so no state or date changes.

## Repository integration audit

- Source ID and exact version: P-2026-13, arXiv v1 (2026-07-09), read 2026-11-29.
- Search on 2026-11-29: ID, "2607.08885", "Kaufman", "Endres", "postcondition",
  title fragments across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  Only the #111 review records mention it.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status: proposed **Verified**, Last verified 2026-11-30, pending
  the #146 final verification review named in the first section; not yet
  confirmed. History: #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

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
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
