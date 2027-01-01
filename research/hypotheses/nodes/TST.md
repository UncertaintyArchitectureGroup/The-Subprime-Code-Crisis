### Test — TST-1 and TST-2

**Boundary and comparison:** candidate behavior receives reproducible evidence against defined expectations and failure boundaries. Compare equivalent tasks with jointly generated code/tests against the stated baseline using independently grounded requirements/checks. Follow through acceptance, regression and a stated field-defect window; keep test creation, execution and triage effort separate.

| Intended function/outcome | Actual baseline | AI change or possible substitute and owner | Proposed observable and cost |
| --- | --- | --- | --- |
| Establish behavioral evidence and independently challenge assumptions | U: baseline oracle correctness and error coverage unknown | Generation scales cases; domain/test owner provides independently grounded expected behavior | Missed semantic violations per independently characterized case/task; oracle provenance and validation cost |
| Discover edge/failure boundaries and assess regression risk | U: historic detection and risk coverage unknown | Property, adversarial, mutation or model-based checks can substitute for repetitive manual cases; test/security owners validate relevance | Detection on defined held-out failures, escaped severity, false alarms and regression success; tooling/triage effort |
| Make expectations reproducible and failures diagnosable | U: reproducibility and executable-spec usefulness unknown | Generated fixtures and diagnoses can help; test/component owners preserve environments, cases and meaning | Repeatability, flaky/invalid results and diagnosis time per failure; maintenance cost |
| Teach the team intended behavior and feed failures back to requirements/design/code | U: shared expectations and learning unknown | Interactive test exploration can replace some manual reading; domain/maintainer team receives the learning | Independent explanation of a failed case, corrected assumptions and later transfer; learning/handoff time |

<!-- include: TST-1/statement.md -->

<!-- include: TST-2/statement.md -->

**Critical outcomes and decision:** test/domain and accountable release owners agree semantic, reliability and security floors. They accept coverage/cost tradeoffs with explicit residual uncertainty. The intended downstream gains are fewer consequential failures, easier safe change and lower lifecycle burden, not more test artifacts.

**Starting verdict, 2026-10-22:** TST-1 **Open**; TST-2 **Open**. The register specifies a discriminating test; it has not measured shared-error prevalence, causal deterioration or remedy efficacy. Next owner: [#94](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/94), coordinated with #90.

**Assessment after #146 (C1), 2026-11-29:** TST-1 and TST-2 remain **Open**. Only
sources that were `Verified` on this date are used; each linked brief owns the
figures below, and the
[implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md)
lists every source considered.

*TST-1.* No `Verified` source observes joint generation of code and tests or
compares missed requirement violations against independently grounded checks.
Kaufman et al. find that programmers accepted about half of incorrect
LLM-generated postconditions in a controlled single-function task: a human check
of generated specifications can miss errors, but shared-assumption exposure in
delivered code was not studied. He et al.'s "quality assurance as a major
bottleneck" for Cursor adopters is the authors' interpretation; testing was not
measured. Armesto and Kolb's higher validation-stage issue load in V1
(tool-centric agent use) and V2 (CLI-orchestrated pipelines; equal to the baseline in
one of the three programs) is retrospective and vendor-authored and does not say how
tests were produced. The logical possibility of a shared error still does not
establish its prevalence or an AI-caused increase.

*TST-2.* Du et al. support one narrow part. At Tencent, LLM-plus-static-analysis
triage eliminated 94–98% of false alarms with the better hybrid technique
(LLM4PFA, the authors' own) at low machine cost, but recall on true bugs was
0.75–0.88, below the firm's 90% threshold, and human effort was not measured.
Lower false-alarm burden with lost true detections meets the card's weakening
condition in part (worse relevant detection), so the study does not show better
assurance per total effort. Provisional support was considered and not assigned:
one company's data, the authors' own technique, unmeasured human effort, and a
detection loss whose acceptability the source leaves to the owner. Kaufman et al.
bear on oracle independence only indirectly, through humans checking generated
oracles. Armesto and Kolb's acceptance-criteria validation coincides with lower
issue load in cumulative, non-ablated platform versions. ALT-1 (automated triage
supplies part of the alarm-review function) is partly consistent; ALT-6b is
undecided because the cost of missed true bugs is not valued. (Superseded on
2026-12-15: the #181 re-derivation assigns `Provisional support` at `Very low`
certainty; since 2026-12-31 TST-2 is `Open` again, see the section of that date
below.) Next owner:
[#94](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/94)
under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146).

**Method fields, #163 Phase 2b, 2026-11-30.** These restate the card in the
fields of the [evaluation method](../../governance/hypothesis-evaluation.md#mechanism-test-type-and-system-links).
They change no verdict and no matrix row.

*TST-1.*

- Context: code and tests generated together from shared assumptions. Not
  expected where strong existing oracles, diverse checks or clear
  specifications exist.
- Mechanism: tests generated from the same assumptions as the code share its
  errors, so requirement violations pass.
- Outcome: missed requirement violations per task against independently
  grounded checks.
- Test type: none available. No `Verified` source observes joint generation or
  compares missed violations with independent checks. Routing: primary data, a
  new published study or controlled task that compares jointly generated tests with
  independently grounded ones.
- System links: upstream, Code supplies the code and tests (COD-1) and Review
  may not catch shared errors (REV-1); downstream, missed violations reach
  Integration and Operation (inferred).

*TST-2.*

- Context: teams that can add independent oracles, diverse or adversarial
  checks, or automated triage.
- Mechanism: independent and diverse checks raise relevant detection per total
  effort.
- Outcome: detection on defined failures, false alarms, escaped severity and
  total checking effort.
- Test type: straw in the wind. No source measures detection, false alarms and human
  effort together against actual checking. Until 2026-12-31 this field said that Du et
  al. (P-2026-07) support one narrow part, lower false-alarm burden.
- System links: better detection returns failures to Code and Requirements
  earlier; automated triage may move alarm review away from people (ALT-1)
  (inferred).

<!-- include: TST-1/matrix-main.md -->

<!-- include: TST-2/matrix-main.md -->

*Measures TST-1 and TST-2 lack (maintainer decision of 2026-12-12; TST-2
re-derived 2026-12-15).* No narrower part of TST-1 is supported by registered
evidence, so it stays `Open`. Under the #181 derived verdicts, TST-2's one
`Supports` row yields `Provisional support` (maintainer decision of 2026-12-15 on
the C1 pilot). Certainty starts at `Very low` (Du et al. evaluate triage
techniques on one firm's labelled alarms, without a comparison of checking
practice: a benchmark of techniques against baselines, with no controlled comparison against checking practice) and names indirectness (false alarms only; human effort and escaped
failures unmeasured) and risk of bias (the authors' own technique). The
support covers lower false-alarm burden only, with lost true detections, and
says nothing yet about assurance per total effort. The pre-registration is
retrospective. TST-1
needs missed requirement violations for jointly generated code and tests
against independently grounded checks; its three rows cannot distinguish.
TST-2 needs relevant detection, false alarms and human effort measured
together against actual checking; its one `Supports` row (alarm triage at one
firm) is weak and covers false alarms only. (Since 2026-12-31 no row of TST-2 is
`Supports` and TST-2 is `Open`; see the next section.)

**TST-2 labelled again under the current rules, 2026-12-31 (#236, step 6):** TST-2
moves from `Provisional support` at `Very low` certainty to **Open**. The maintainer
approved the
[pre-registration record](../../governance/reviews/issue-236-2026-12-31-tst2-preregistration.md)
that day, before any row was labelled under it. Two labellers on two models, neither
of which wrote the earlier rows, then labelled every row from copies of the briefs
without the earlier labels, and gave each row the same direction and the same reason
([labelling record](../../governance/reviews/issue-236-2026-12-31-tst2-labelling.md)).
Three raters on three models gave `Weak` to each of the four rows that are new or no
longer read `Supports` ([rating
record](../../governance/reviews/issue-236-2026-12-31-tst2-strength-rating.md)).

*What this means.* The earlier verdict rested on one source, P-2026-07, and covered
false alarms only. False alarms are a neighbouring measure, and under the present rules
a favourable result on a neighbour is not `Supports`, whatever detection it keeps. The
record also says what detection is held to: where a source states the level that it
requires, that level decides. The firm in P-2026-07 expects 90% of the real defects to
be kept, and 26 of the 28 variants that the authors tested keep fewer. No source with a
row here measures relevant detection, false alarms and human effort together against
actual checking. `Open` does not say that independent checks or automated triage do not
help.

TST-2 is `Open`. Of its six sources one, P-2026-33, reports results consistent with it,
on a neighbouring measure and also predicted by ALT-5. None is against it, one is null
and four are not informative.

- P-2026-07 (was `Supports`) has results in both directions. The two hybrid techniques,
  with four models each, removed 84–98% of the false alarms and kept 65–88% of the real
  defects, below the 90% that the firm expects. Chain-of-thought prompting kept 94% with
  one of the four models and 90% with another; with these two it removed 25% and 24% of
  the false alarms. The other 18 variants are below 90% (Tables 2 and 3, §5.1.1). What
  the source reports in favour of the hybrid techniques: of the alarms that they keep
  63–93% are real defects, against 24% of all alarms in the dataset (repository
  calculation, 105 of 433); for the two chain-of-thought variants it is 29% and 28%. So
  where people examine only the alarms that are kept, each finds more, and some real
  defects are shown to no one. The record counts fewer false alarms with detection below
  the required level against TST-2, also where each alarm examined finds more. Human
  time is an interview estimate, and no result has a test.
- P-2026-33 (new row) reports results consistent with TST-2, blocked by `neighbour` and
  ALT-5: changes that a tool reviewed at Meta were reverted at one third and caused
  incidents at one fiftieth of the rate of the other changes (Table 4). Three of the four
  kinds of change that the tool takes pass rules and a risk score. Automated code changes
  that were approved as a class skip the score, and so in effect do changes by bots in
  one organisation (Table 1, §2.7.4). Selection for low risk alone predicts lower rates.
  Neither detection nor human effort is measured. Fewer failures found later can also
  mean a weaker later check.
- P-2026-12 (new row) is null. While the share of pull requests with automated review
  rose from about 19% to about 84% at one company, the share of pull requests that are
  reverts went from about 3.2% on average in January to April 2025 to about 1.7% in April
  2026 (read off Figure 8). The source gives no test for it, says both that the share
  declined slightly and that it stayed stable, and warns that "revert shares are diluted
  as PR volume grows" (p. 9). Its estimate for the months after the mandate is +0.003,
  printed without a mark of significance (Table I).
- P-2026-09 has results in both directions. Against 8.03 validation issues per 100 tasks
  with the traditional process, the platform version that ran validation in a pipeline
  had 8.17, and the two versions after it 4.19 and 2.09 (Table 3), without a test. In one
  of the three programs the first of these equals the baseline (8.00). These versions
  split the work into more tasks (5,850 against 3,200); the number of issues went from
  257 to 478, 245 and 122 (Tables 6 to 8). The versions differ in more than their checks.
  Fewer issues found in validation can also mean a weaker validation.
- P-2026-18 (new row) compares two agents that both write tests. The one that first
  writes a contract, from the fixed code and the texts around it (requirements,
  docstrings, comments, tests), detected 63.2% of the bugs against 53.4% at five runs
  (p = .0352) and used 16.2% more tokens for each detected bug (Tables 2 and 4). At one
  to three runs no difference was detected. The contract is a further step of the same
  tool, which the record counts as neither an independent oracle nor another kind of
  check, and detection is not compared with actual checking.
- P-2026-13 compares people who judged a generated check with and without a comment that
  explains it. No difference in accuracy was detected (p > 0.1), and the mean time was
  longer with every kind of comment (§6.2). A comment is not one of the three elements of
  the exposure.

*Rows set aside because the exposure does not differ, whose result goes against the
prediction.* P-2026-13: judging took longer with a comment. P-2026-18, in one of its two
results: more tokens for each detected bug. They do not count against TST-2, as the
higher detection in P-2026-18 does not count for it.

**Verdicts by function (Test)**

| Function | Verdict | Matrix label |
| --- | --- | --- |
| Establish behavioral evidence and independently challenge assumptions | Open | TST-1 |
| Discover edge and failure boundaries and assess regression risk | Open (since 2026-12-31) | TST-2 |
| Make expectations reproducible and failures diagnosable | Open | — (no Test hypothesis) |
| Teach the team intended behavior and feed failures back | Open | — (no Test hypothesis) |

**Detection metrics (Test).** TST-1 and TST-2 are `Open`, so these are framed as
"measure this to find out".

| Metric | Exact definition and unit | Data source | Problem signal (direction) | Leading or lagging | Minimum window | Gaming risk |
| --- | --- | --- | --- | --- | --- | --- |
| Escaped requirement violations | Production defects classified as requirement violations ÷ merged changes | Incidents, tracker | Rises | Lagging | Two quarters | Reclassifying defects |
| Test provenance share | Share of merged PRs whose tests were generated in the same session as the code | Git/PR (labels or commit trailers) | Rises without independent checks | Leading | 8 weeks | Missing labels |
| Mutation or seeded-fault detection | Share of seeded faults the suite detects, on a fixed sample of modules | CI | Falls | Leading | Monthly | Tuning the suite to the seeded faults |
| False-alarm share | Failing checks closed as not a defect ÷ failing checks | CI, tracker | Rises | Leading | 8 weeks | Closing real failures as noise |
| Flaky-test rate | Tests with inconsistent results on unchanged code ÷ tests run | CI | Rises | Leading | 4 weeks | Quarantining tests without fixing them |

**Intervention candidates (Test)**

| Intervention | Function supplied | Evidence grade | Target metric and direction | Cost and preconditions | Protocol layer | Experiment (baseline, comparison, duration, stop rule) |
| --- | --- | --- | --- | --- | --- | --- |
| Independent oracles for critical behavior (TST-2) | Independent challenge of assumptions | Proposed (TST-2 is Open; no source with a row in it has an independent oracle) | Escaped requirement violations down | Domain-owner time to state expected behavior | Protocol 2 | Baseline: escaped violations over two quarters; comparison: modules with independent oracles; two quarters; stop if no fall |
| Automated triage of static-analysis alarms (TST-2) | Lower alarm-review burden | Proposed (TST-2 is Open; in Du et al. 26 of 28 variants keep fewer real defects than the firm expects) | False-alarm share down with detection kept above the owner's floor | Tooling; the owner must set a recall floor | Protocol 2 | Baseline: current triage; comparison: triage with the tool on the same alarms; 8 weeks; stop if recall falls below the floor |
| Mutation testing on sampled modules | Discover failure boundaries | Proposed | Seeded-fault detection up | CI time | Protocol 2 | Baseline: one month; comparison: next quarter; stop if detection does not rise |
