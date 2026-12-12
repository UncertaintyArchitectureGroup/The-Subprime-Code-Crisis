+++
source_ids = ["P-2026-18"]
evidence_review = "Reviewed brief"
integration_audit = "In progress"
last_verified = "—"
independent_review = "Corrections required"
current_use = ["REFERENCES.md"]
+++

# Tufano et al.: test generation by an agent that first writes a contract for the code

## Current state — 2026-12-12, #147 C2 intake batch 2

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K18, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Corrections required"` is a pre-review placeholder and
records no reviewer finding. See the
[batch 2 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-implementation.md).

## Citation, version and access

Michele Tufano, James McClure, José Cambronero, Runxiang Cheng, Sherry Y. Shi,
Renyao Wei, Dorothy Chen, Franjo Ivančić, Livio Dalloro and Pat Rondon (all
Google). *Grounding AI Agents in Contracts: An Empirical Evaluation of
Spec-Driven Test Generation*.
[arXiv:2608.17177v2](https://arxiv.org/abs/2608.17177v2), submitted 17 August
2026 (v1), revised 21 August 2026 (v2, current on 2026-12-12). The manuscript
carries the reference format of the SpecOps '26 workshop (October 2026) and DOI
10.1145/3842652.3843195; the publisher's page was not opened, so the published
version and its equivalence are not confirmed.

**P-2026-18; primary empirical research; paired comparison of two agent
configurations on historical bugs, by the model's vendor.** Reviewed object:
arXiv **v2**. Read on 2026-12-12: the abstract page and the v2 PDF (11 pages),
downloaded with `curl` and converted with `pdftotext` in both modes; sections
1 to 6 were read in full and the related-work section in part. Figures 2 and 3
were read only through the text. v1 was not read.

## Research question, design and population

RQ1 (verbatim): "To what extent does grounding an agent with a semi-formal
specification improve structural coverage and the rate of detecting real-world,
historical bugs?" RQ2: test quality as judged by an LLM. RQ3: whether the
generated specifications capture the violated contract. RQ4: token cost.

- **Data (§4.1).** 90 historical bug fixes from Google's internal issue
  tracker: human-filed, verified, reproducible, each fix touching one
  production file and its test file; C++, Java, Python and Go.
- **Conditions (§4.2).** Two agents on the same model (Gemini 3 Flash) and
  harness. The baseline writes a test suite directly. The spec-driven agent
  first writes, from the code, a natural-language contract (pre-conditions,
  post-conditions, test suggestions) and then writes tests from it. The
  optional human review of the contract was bypassed.
- **Procedure (§4.3).** Existing tests are removed; the agent sees the fixed
  code and is blind to the bug and the fix; a bug counts as detected if the
  generated suite passes on the fixed code and at least one test fails on the
  buggy code. Five runs per bug per agent; runs in which the agent modified
  source files are discarded.
- **Analysis.** Bootstrap intervals at bug level; McNemar's test for
  detection; Wilcoxon test for coverage. Test quality and contract coverage
  are judged by a larger model of the same family (Gemini 3.1 Pro), five times
  with majority vote.

## Directly observed findings

- **Bug detection (favourable at larger budgets).** Table 2: with one run,
  41.1% against 36.9% (p = 0.3075); with five runs, "63.2% [53.3%, 73.3%]"
  against "53.4% [43.3%, 63.3%]", +9.8 points, p = 0.0352. The differences at
  one and two runs are not significant. At five runs 45 bugs were detected by
  both agents, 12 only by the spec-driven agent and 3 only by the baseline.
- **Pass rate (no difference).** Both agents' suites passed on the fixed code
  at about 94% with one run and 98.9% with five.
- **Coverage (mixed).** Line coverage 74.4% against 74.8% (p = 0.3659); branch
  coverage 48.9% against 46.4%, +2.5 points (p = 0.0034).
- **Contract and detection.** The judged contract covered the violated
  behaviour in 61.1% of single runs and 78.9% of bugs within five runs. When it
  did, the bug was detected in 151 of 275 runs (54.9%); when it did not, in 34
  of 175 (19.4%).
- **Failures.** 141 runs failed with a contract that missed the behaviour
  (omitted methods, missing error handling and others); 110 runs had the
  contract but no detecting test.
- **Judged quality (LLM judge).** Spec-driven suites were rated overall
  superior to the baseline's in 77.8% of cases and to the original
  developer-written suites in 56.7%. The judge also noted that human tests were
  more exhaustive on complex algorithmic scenarios and that the agent sometimes
  bypassed encapsulation.
- **Cost (adverse).** Table 4: 336.7M tokens against 243.9M (1.38×); tokens
  per uniquely detected bug 5.9M against 5.1M (+16.2%).

## Derived calculations

Recomputed by script: 151 / 275 = 54.9%; 34 / 175 = 19.4%; 275 + 175 = 450 =
5 × 90; (151 + 34) / 450 = 41.1%, the single-run detection rate; 175 − 34 =
141; 275 − 151 = 124 = 110 + 14 compilation or framework failures; 45 + 12 =
57 and 45 + 3 = 48, matching Table 4 (57 / 90 = 63.3%, 48 / 90 = 53.3%); exact
McNemar test on 12 against 3 discordant bugs gives p = 0.0352; 336.7 / 243.9 =
1.38. The text gives 336.6M where Table 4 gives 336.7M.

## Source-author interpretation

Abstract (verbatim): "the spec-driven agent can deliver a 9.8 percentage points
(p = 0.0352) improvement in bug detection rate". The authors conclude that
writing a semi-formal specification first is "the key to unlocking agentic test
generation capable of matching expert human engineering rigor".

## Repository interpretation

A vendor-run, well-specified paired comparison on real bugs. The executed
outcome (fail on the buggy code, pass on the fixed code) is objective; it shows
a moderate gain in detection that reaches significance only when five
independent runs are pooled, at 38% more tokens. "Matching expert human
engineering rigor" rests on a judge model from the same family, not on the
executed outcome, and the developer-written suites were not run through the
detection protocol. The contract is written by the same model from the same
code that it then tests; no person or independent record supplies the intended
behaviour, and the fixed code is taken as correct. The study therefore shows
that an explicit intermediate contract helps an agent test existing code, not
that such a contract is an independent oracle. False alarms on correct code
other than the fixed version were not measured.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REQ-2 | Context (indirect; weak) | An explicit contract before generation raised detection of real bugs, which is the direction the remedy predicts, but the contract is derived by the same agent from the code, not grounded independently, and no rework or total human effort is measured. |
| TST-2 | Supports (weak) | Suitable automation improved detection of historical bugs (+9.8 points at five runs) for 1.38× tokens. Oracle independence is absent by design and false-alarm burden is not measured, both of which the card requires. |
| TST-1 | Context | Contract and tests share one model's reading of the code; in 141 runs the contract itself missed the violated behaviour. The source has no comparison with independently grounded checks. |

**Source hypothesis comparison.** If shared assumptions made self-written
contracts useless (a strong reading of TST-1), the spec-driven agent would
detect no more bugs than the baseline; if explicit contracts help regardless of
who writes them, detection rises. The source observes a rise at larger budgets,
which weighs against the strong reading and for the usefulness of making
obligations explicit, while leaving open how much an independently grounded
contract would add, since none was tested.

## Source strength

- Source kind: study (industrial research group; workshop paper).
- Design (studies): quasi-experimental. Paired comparison of two
  configurations on the same 90 bugs with the same model and harness; no random
  assignment is involved because every bug receives both.
- Selection: Minor concern. Bugs filtered to single-file fixes with
  reproducible failures from one company's repository (§4.1).
- Confounding: No concern. Same model, tools and bugs; the conditions differ
  only in the specification phase. The spec-driven agent uses more tokens,
  which is reported.
- Measurement validity: Minor concern. Detection is executed and objective;
  quality and contract coverage are judged by a model of the same family (§6).
- Precision and reported uncertainty: Minor concern. Intervals and tests are
  reported; the main difference is significant only at four and five runs, and
  five budgets are tested without correction.
- Conflict of interest: Major concern. All authors are employed by the vendor
  of the model and agent evaluated.
- Transparency of data, method or code: Major concern. Internal bugs, code and
  prompts; nothing is released.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; two major
  concerns.

## What the source does not establish

The value of human-written or independently grounded specifications; effects on
finding new bugs; false-alarm rates; human effort to review contracts or tests;
results outside one company's code or with other models; any effect on
requirements work as such.

## Limitations, conflicts and external validity

Authors (§6): LLM-judge noise and self-preference; possible training-data
contamination (equal for both agents); one model family; one company's
monorepo; single-file fixes; historical rather than new bugs. No funding
statement; all authors at Google.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 2. No report, README,
  map, protocol, hypothesis-register or attribution use.

## Repository integration audit

- Source ID and exact version: P-2026-18, arXiv v2 (2026-08-21), read 2026-12-12.
- Search on 2026-12-12: "2608.17177", "3842652", "Spec-Driven Test Generation", "Contract Coverage", "detect@" across `report/`, `README.md`,
  `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md`. No use
  before this PR; the #147 discovery records mention the candidate.
- Trace and script: [batch 2 implementation record](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-implementation.md).
- Protocol outcome: **No protocol change**.
- Integration status: **In progress**; `Last verified` —. Not proposed as
  `Verified` in this PR.

## Independent review

- Primary agent: #147 batch 2 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review record: to be written at
  `governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-review-1.md`.
- Outcome: none yet. The front-matter value is a placeholder.
