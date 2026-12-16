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
(tool-centric agent use) and V2 (CLI-orchestrated pipelines) is retrospective and vendor-authored and does not say how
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
certainty; see the matrix below.) Next owner:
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
- Test type: straw in the wind. Du et al. support one narrow part, lower false
  alarm burden, with lost true detections and unmeasured human effort.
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
firm) is weak and covers false alarms only.

**Verdicts by function (Test)**

| Function | Verdict | Matrix label |
| --- | --- | --- |
| Establish behavioral evidence and independently challenge assumptions | Open | TST-1 |
| Discover edge and failure boundaries and assess regression risk | Provisional support at Very low certainty, for lower false-alarm burden only (2026-12-15) | TST-2 |
| Make expectations reproducible and failures diagnosable | Open | — (no Test hypothesis) |
| Teach the team intended behavior and feed failures back | Open | — (no Test hypothesis) |

**Detection metrics (Test).** TST-1 is `Open` and TST-2 has only `Provisional
support` at `Very low` certainty, so these are framed as "measure this to find
out".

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
| Independent oracles for critical behavior (TST-2) | Independent challenge of assumptions | Proposed (TST-2 has Provisional support at Very low certainty, for false-alarm burden only) | Escaped requirement violations down | Domain-owner time to state expected behavior | Protocol 2 | Baseline: escaped violations over two quarters; comparison: modules with independent oracles; two quarters; stop if no fall |
| Automated triage of static-analysis alarms (TST-2) | Lower alarm-review burden | Proposed (TST-2 has Provisional support at Very low certainty; Du et al. report lost true detections) | False-alarm share down with detection kept above the owner's floor | Tooling; the owner must set a recall floor | Protocol 2 | Baseline: current triage; comparison: triage with the tool on the same alarms; 8 weeks; stop if recall falls below the floor |
| Mutation testing on sampled modules | Discover failure boundaries | Proposed | Seeded-fault detection up | CI time | Protocol 2 | Baseline: one month; comparison: next quarter; stop if detection does not rise |
