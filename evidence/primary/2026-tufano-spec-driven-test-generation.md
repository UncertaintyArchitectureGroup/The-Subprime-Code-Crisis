+++
source_ids = ["P-2026-18"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Tufano et al.: test generation by an agent that first writes a contract for the code

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a session compared this brief with the original for TST-2. What it found is
added under *Further results of the original*, and one passage that was wrong, imprecise
or out of date is corrected
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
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

- Version check on 2026-12-16: arXiv 2608.17177 lists v2 (21 August 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-12, #147 C2 intake batch 2

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K18, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-12-c2-intake-batch-2-review-2.md),
which followed the corrections from review 1. See the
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
  one and two runs are not significant; at three runs the difference is +7.2
  points, which the paper calls marginal (p = 0.0574); at four runs it is +8.7
  points (p = 0.0352). At five runs 45 bugs were detected by both agents, 12
  only by the spec-driven agent and 3 only by the baseline.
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

### Further results of the original (2026-12-31, #236)

Before the rows of this source for TST-2 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-06.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| What the baseline agent may write | "both the baseline and spec-driven agents are permitted to freely create and iterate on temporary auxiliary files during their run, such as markdown specifications (.spec.mds), task lists, and scratchpads" | p. 5, §4.3.1 |
| Bugs that are always or never detected | Bugs at 0% or 100% detection across runs: baseline 59 of 90 (65.6%), spec-driven 52 of 90 (57.8%), "by shifting several previously undetected (0%) bugs into the intermediate region" | p. 6, §5.1.2 |
| Detection at each number of runs | detect@2 45.3% [36.2, 54.6] against 51.3% [42.2, 60.3], p = 0.4545; detect@3 49.4% against 56.6%; detect@4 51.8% [41.8, 61.8] against 60.5% [50.7, 70.0]; detect@1 intervals [28.4, 45.3] and [32.9, 49.3]. | p. 7, Table 2 |
| Test suites that do not pass on the fixed code | pass@k is the rate at which "the entire generated test suite compiles and passes on the fixed code". Baseline against spec-driven: 94.4/94.2% (k = 1), 98.0/97.8, 98.4/98.3, 98.7/98.7, 98.9/98.9. No test is printed. A suite that does not pass on fixed code includes compile failures as well as failing tests. | p. 5, §4.4.1; p. 6, Table 1 |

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

A vendor-run, well-specified paired comparison on real bugs. The executed outcome (fail
on the buggy code, pass on the fixed code) is objective; it shows a moderate gain in
detection that reaches significance only at four and five runs (p = 0.0352 at both;
marginal at three, p = 0.0574), at 38% more tokens. The conditions differ by a whole
extra phase, so the content of the contract is not separated from additional planning or
computation as such; the authors leave a comparison with other "structured cognitive
scaffolding techniques" to future work (§7). "Matching expert human engineering rigor"
rests on a judge model from the same family, not on the executed outcome, and the
developer-written suites were not run through the detection protocol. The contract is
inferred by the agent from the fixed code and whatever repository text it finds
(requirements, docstrings, comments, existing tests elsewhere in the repository, call
sites; §2 and §3.1); no person reviewed it, because the human-review step was bypassed,
so the intended behaviour is not independently supplied, and the fixed code is taken as
correct. The study therefore shows that an explicit intermediate contract helps an agent
test existing code, not that such a contract is an independent oracle. False alarms on
correct code other than the fixed version were not measured.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REQ-2 | Context (indirect; weak) | An explicit contract before generation raised detection of real bugs, which is the direction the remedy predicts, but the contract is inferred by the same agent from the fixed code and the repository text around it, with no human review, so it is not grounded independently; no rework or total human effort is measured. The row is `Context`, not support, because the remedy's actor (a person or independent record stating intent before generation) is absent; compare P-2026-19, where a person writes the specification. |
| ALT-6b | Cannot distinguish | The source compares a remedy with unchanged agent practice and reports part of its cost: +9.8 points of detection at five runs for 1.38× tokens, and 16.2% more tokens per uniquely detected bug (Table 4). Whether that gain justifies the cost depends on the value of a detected bug and on human effort to read contracts and triage tests, neither of which is measured. |
| TST-2 | Supports (weak; detection only) | Suitable automation improved detection of historical bugs (+9.8 points at five runs) for 1.38× tokens. The card speaks of assurance per total effort: tokens per uniquely detected bug rose 16.2% (Table 4), human effort is not measured, and the baseline is another agent, not existing checking practice. Oracle independence is absent by design and false-alarm burden is not measured, both of which the card requires. |
| TST-1 | Context | Contract and tests share one model's reading of the code; in 141 runs the contract itself missed the violated behaviour. The source has no comparison with independently grounded checks. |

**Source hypothesis comparison.** If shared assumptions made self-written
contracts useless (a strong reading of TST-1), the spec-driven agent would
detect no more bugs than the baseline; if explicit contracts help regardless of
who writes them, detection rises. The source observes a rise at larger budgets,
which weighs against the strong reading and for the usefulness of making
obligations explicit, while leaving open how much an independently grounded
contract would add, since none was tested. On the remedy's incremental value
(ALT-6b), the source reports a detection gain together with a higher token
cost per detected bug and no human-effort figure, so it does not say whether
the extra step is worth its cost.

## Source strength

- Source kind: study (industrial research group; workshop paper).
- Design (studies): the source reports several results whose design,
  confounding or uncertainty reporting differ. (a) Bug detection and
  structural coverage, (c) LLM-judged test quality and (d) token cost:
  quasi-experimental. Paired comparison of two configurations on the same 90
  bugs with the same model and harness; no random assignment is involved
  because every bug receives both. (b) The association between contract
  coverage and bug detection within the spec-driven agent's runs (151 of 275
  against 34 of 175): descriptive, an association across runs with no
  comparison condition.
- Selection: Minor concern. Bugs filtered to single-file fixes with
  reproducible failures from one company's repository (§4.1).
- Confounding: (a), (c) and (d) Minor concern. Same model, tools and bugs;
  the conditions differ by the specification phase. That phase adds planning
  steps and 38% more tokens, so the effect of the contract's content is not
  separated from extra planning or computation; no other scaffolding
  technique was compared (§7). (b) Major concern. Whether runs with and
  without a covering contract differ in other ways, such as the difficulty
  of the bug, which could raise both contract coverage and detection, is not
  stated in §5.3.1 or §6 (threats to validity) of the v2 PDF (read in the
  original on 2026-12-20).
- Measurement validity: Minor concern. Detection is executed and objective;
  quality and contract coverage are judged by a model of the same family (§6).
- Precision and reported uncertainty: (a) Minor concern. Bootstrap intervals
  per agent and paired tests are reported (McNemar for detection, Wilcoxon
  for coverage), with no interval for the difference; the detection
  difference is significant only at four and five runs, and five budgets are
  tested without correction. Table 3 prints per-agent intervals for coverage,
  for example branch coverage 46.4% [39.6%, 53.3%] and 48.9% [41.4%, 56.4%]
  (read in the original on 2026-12-20, v2 PDF, §5.1.3, Table 3; the brief
  records the coverage p-values, not these intervals). (b) Minor concern.
  Contract coverage is given with intervals (78.9% [70.0%, 86.7%] at five
  runs), and its association with detection with Fisher's exact test (p =
  3.62 × 10^−14) and a phi coefficient of 0.35, without an interval for the
  association (read in the original on 2026-12-20, v2 PDF, §5.3.1; the
  brief records the 78.9% but not its interval, the Fisher test or the phi
  coefficient). (c) Major concern. The judged shares
  (77.8% against the baseline, 56.7% against the developer-written suites)
  carry no interval or test; the paper reports the judge's "high
  self-agreement (≥90%)" across its five runs (read in the original on
  2026-12-20, v2 PDF, §5.2; not recorded elsewhere in this brief), which is
  the judge's consistency, not the uncertainty of the shares. (d) Major
  concern. The token totals (Table 4) carry no measure of uncertainty.
- Conflict of interest: Major concern. All authors are employed by Google,
  the data are Google's internal bugs, and both agents run on a Google model
  (Gemini 3 Flash, judged by Gemini 3.1 Pro). Funding and conflicts of
  interest are not stated: the v2 PDF has no funding, acknowledgement or
  conflict-of-interest statement, its conclusions being followed directly by
  the references (read in the original on 2026-12-20; the brief records "No
  funding statement"). Product and judgment: Google sells access to Gemini
  models through an API and, in paid Google Cloud plans, Google Antigravity,
  "our agentic development platform built for software engineers"; in the
  same Engineering tab, a list headed "Gemini helps your team:" names "Write
  and fix tests before release" (Google Cloud
  page,
  [D-2026-16](../documentary/2026-google-cloud-gemini-for-business-page.md),
  https://cloud.google.com/gemini, opened on 2026-12-20; the page names
  Gemini 4 models, not Gemini 3 Flash). The study evaluates an LLM agent that
  writes tests, so the author judges these tools of the kind studied; with
  the authors' employer as their seller, this is a major concern for every
  result, whatever its direction. The mark is unchanged.
- Transparency of data, method or code: Major concern. Internal bugs, code and
  prompts; nothing is released, and a data- or code-availability statement
  is not stated (none in the v2 PDF; read in the original on 2026-12-20).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): (a) bug detection and
  coverage: quasi-experimental; two major concerns (conflict of interest,
  transparency). (b) contract coverage and detection: descriptive; three
  major concerns (confounding, conflict of interest, transparency). (c)
  LLM-judged quality: quasi-experimental; three major concerns (precision,
  conflict of interest, transparency). (d) token cost: quasi-experimental;
  three major concerns (precision, conflict of interest, transparency).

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
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of REQ-2 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.
- Note of 2026-12-16 (#147 follow-up): the register enters P-2026-19 for REQ-2 as `Cannot distinguish`, as it does this source; the comparison with P-2026-19 in this brief predates that entry.

**TST-2 on 2026-12-31,** after every row of its matrix was labelled again (#236, step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-tst2-labelling.md)):
`Not informative` (`no-exposure`) / `Weak`. The row is new; until this date the matrix
had none for this source, although this brief has a judgment for TST-2. The matrix holds
the current label, and what this brief says elsewhere of TST-2 is history. The register
is a non-resetting `Current use` path.

## Repository integration audit

- Source ID and exact version: P-2026-18, arXiv v2 (2026-08-21), read 2026-12-12.
- Search on 2026-12-12: "2608.17177", "3842652", "Spec-Driven Test Generation", "Contract Coverage", "detect@" across `report/`, `README.md`,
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
