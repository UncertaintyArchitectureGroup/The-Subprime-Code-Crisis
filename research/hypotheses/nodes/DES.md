### Design — DES-1 and DES-2

**Boundary and comparison:** requirements become a choice of structure, interfaces and failure boundaries. Compare equivalent intended capability and risk under actual design practice, controlling for inherited architecture and concurrent change. Assess initial delivery and later comparable change, maintenance and recovery work over a declared horizon.

| Intended function/outcome | Actual baseline | AI change or possible substitute and owner | Proposed observable and cost |
| --- | --- | --- | --- |
| Explore alternatives, choose tradeoffs and define boundaries/invariants | U: alternatives considered and decision quality unknown | Rapid implementation can bypass or enrich design exploration; technical owner can evaluate prototypes and explicit alternatives | Reversed consequential decisions, invariant violations and future change effort; prototyping/design hours |
| Reconcile interfaces, security, reliability and operability constraints | U: prior architectural assurance and coordination unknown | Automated analysis/contracts can replace some manual inspection; component/security/operations owners maintain accepted boundaries | Cross-component failures and change propagation per comparable feature; checking and coordination cost |
| Build a shared system model and distribute knowledgeable ownership | U: diagrams and named owners do not establish capability | AI-generated explanations may help; design/maintainer owners test understanding through unfamiliar change/diagnosis tasks | Correct explanations, diagnosis/change success and dependence on one person/tool; learning and handoff effort |
| Preserve future changeability and useful feedback to Requirements/Operation | U: actual maintenance trajectory and feedback unknown | Generated dependencies may simplify or expand obligations; technical owner maintains rationale and removal/refactoring decisions | Comparable later change/maintenance hours, dependency-related incidents and avoided work; ongoing support cost |

<!-- include: DES-1/statement.md -->

<!-- include: DES-2/statement.md -->

**Critical outcomes and decision:** the accountable technical owner, with security/operations owners, accepts architectural investment and speed tradeoffs while preserving justified safety, operability and changeability floors. Lifecycle benefit is less effort or risk for useful service, with delayed costs observed rather than presumed.

**Starting verdict, 2026-10-22:** DES-1 **Open**; DES-2 **Open**. [Agarwal structural/activity proxies](#e-agarwal) can motivate the question but do not themselves establish the specified future-cost/ownership mechanism or remedy. Next owner: [#91](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/91); DEBT-1 keeps persistence separate.

**Assessment after #147 (C2), 2026-12-16:** DES-1 and DES-2 remain **Open**. Only
sources that were `Verified` on this date are used; each linked brief owns the
figures below, and the
[implementation record](../../governance/reviews/issue-147-2026-12-16-c2-matrices-implementation.md)
lists every source considered. A brief's `Context` bearing is entered in a matrix
as `Cannot distinguish`, as in the C1 matrices.

*DES-1.* No `Verified` source measures structural exposure (coupling or
dependencies) apart from later change effort and follows both, with assessment
and ownership recorded. The eleven rows fall into four groups, and results
point both ways.

- Later change effort, measured once. Borg et al. randomised the second phase of
  a hand-off experiment (151 valid submissions, one 2 KLoC Java application): other
  developers evolved code written with or without AI assistants with a median
  time difference of −37 minutes (95% interval −90 to +38, p = 0.56) and no
  significant difference in a code-quality score or coverage. The authors read
  this as evidence against large effects; the interval includes a moderate
  advantage and a moderate disadvantage, the study had power for large effects
  only, and the system is too small for architectural effects by the authors'
  own account. Coupling, assessment and ownership were not measured.
- Structure after adoption. Agarwal et al. estimate higher cognitive complexity
  per repository-month after agent adoption (+34.85% and +42.87% in two matched
  panels; in one, the complexity coefficient is already raised two months
  before adoption) and He et al. a persistent complexity rise after Cursor adoption, of
  which about 9% remains as a direct effect after codebase-size controls, with a
  model-based (GMM) estimate that higher complexity and warnings lower later
  lines added. In the same models higher lines added had no significant effect
  on warnings or complexity, and with codebase size controlled adoption had no
  significant direct effect on warnings (He et al., §4.2); the rise is largely
  tied to codebase growth. GitClear's descriptive series for 2020 to 2024, from
  a vendor of code analytics and with no measure of AI exposure, has the share
  of moved lines falling (24.65% in 2021 to 9.47% in 2024, derived from the report's appendix counts;
  its main table prints 24.8% and 9.5%) and commits that
  contain a cloned block rising (0.70% in 2020 to 6.66% in 2024). These point
  in the card's direction on proxies only in part: static complexity is
  not coupling, later lines added are not change effort, and the card itself
  says static complexity alone measures neither human load nor money-valued
  debt. Agarwal et al. and He et al. share one author family, and Agarwal et al.
  also draw on the AIDev dataset, so that row is not independent of the three
  AIDev rows below. Larsen and Moghaddam find, in 151 Java
  repositories, output growing (+12.8% lines) with no significant change in
  architectural smell counts over six months (+1.1%, interval −8.1% to +11.2%),
  which is against a large early structural effect and is not evidence of none.
- Later change to agent-written code. Rahman et al. find merged agent-attributed
  lines not modified sooner than human lines in the same repositories; their
  second paper finds that the verdict depends on measurement choices, with
  Devin hunks and lines modified sooner under some specifications and nothing
  detectable within repositories; Sawada et al. find fewer later commits to agent-created
  files (descriptive; the three draw on the AIDev dataset and are one family).
  Xia and Miller find agentic lines terminated by commits classified as bug
  fixes at a higher rate within repositories (Cox 1.51, 1.06 to 2.16) and no
  significant difference in overall termination (1.11, 0.85 to 1.45); the
  estimate rests on an intent classifier, and Rahman et al.'s approximation on
  other data gives 0.68 or 1.37 depending on the classifier, neither
  significant. Line survival and commit counts are not effort.
- Boundaries. In an exploratory within-project comparison, Ghimire and Damian
  report an odds ratio of 2.6 (0.7 to 10.2, on 14 confirmed breaks) for
  agent-assisted commits adding imports that break stated dependency rules; the
  authors call it an early signal, not evidence of a difference or of its
  absence. Eun et al.'s baseline has an agent editing outside the expected
  scope in one repository, with no human comparator.

No row is `Supports` or `Weakens`: the nearest favourable and unfavourable
results are on proxies, and DES-1 stays untested for the mechanism it names (coupling
outrunning assessment, then later effort at architectural scale). He et al.
was rated `Moderate` by both blind raters (a quasi-experimental design with
indirect fit, read from a brief without a strength checklist); the independent
reviewer derived `Weak`, because the brief states selection and confounding
limits and the rubric counts an unstated item as a major concern, and the row
carries `Weak`. A `Cannot distinguish` row does not enter the derivation.

*DES-2.* One source specifies and compares an intervention. In Eun et al.'s
pilot (40 maintenance tasks, one repository), explicit edit boundaries for a
coding agent were followed by an increase in strictly acceptable patches from 9
to 18 of 40, and the authors say the study cannot separate boundary roles from
better localisation; later burden and the
cost of preparing the boundaries were not measured, the assessment was prepared
within the study, and 22 of 40 patches still failed. Ghimire and Damian find
written architectural rules untrue of the code when written in about one rule
in five (33 of 184 confirmed) and compare no outcome with and without rules. Xia and Miller do not
study the remedy. DES-2 is a hypothesis without a test at its horizon.

**Method fields, #147 (C2), 2026-12-16.** These restate the card in the fields of
the [evaluation method](../../governance/hypothesis-evaluation.md#mechanism-test-type-and-system-links).

*DES-1.*

- Context: systems with inherited architecture where local implementation
  becomes faster and architectural assessment and ownership do not change at the
  same pace. Not expected in small or short-lived code, or where boundaries are
  enforced automatically.
- Mechanism: faster local change adds coupling and dependencies faster than they
  are assessed, so later comparable changes cost more.
- Outcome: later change or maintenance effort for comparable work over a
  declared horizon.
- Test type: straw in the wind. The one experiment on the endpoint (Borg et
  al.) found no large later-effort penalty for one feature on one small system;
  it had power for large effects only and does not reach architectural scale.
  Repository proxies point in both directions. Routing: primary data, or a new study that measures
  coupling, later effort and ownership in the same systems.
- System links: upstream, Requirements and Intent decide what is built;
  downstream, structure sets the size and risk of later Code work (inferred);
  effects on Review load and on the retained obligations that DEBT-1 tracks are
  inferred and not drawn in the system model.

*DES-2.*

- Context: teams that can state boundaries, keep designs simple, name
  knowledgeable owners and run architectural checks on AI-assisted work.
- Mechanism: stated and checked boundaries keep changes local, so later burden
  grows more slowly.
- Outcome: later change, maintenance or recovery burden at an agreed horizon,
  with the total cost of the intervention.
- Test type: none available. The one comparison of a boundary intervention
  measures immediate patch acceptance, not later burden. Routing: primary data,
  the intervention against equivalent capability without it, with its cost.
- System links: checked boundaries keep later Code work smaller (inferred);
  effects on rework and review load are inferred and not drawn in the system
  model.

<!-- include: DES-1/matrix-main.md -->

<!-- include: DES-2/matrix-main.md -->

*Measures DES-1 and DES-2 lack.* DES-1 needs output and coupling measured apart
from later change effort in the same systems, with a record of whether
assessment and ownership changed; its eleven rows cannot distinguish. DES-2
needs later burden and total cost under a specified intervention; its three
rows are one pilot of immediate acceptance, one check of written rules, and one
source (Xia and Miller) that does not study the remedy.

**Verdicts by function (Design)**

| Function | Verdict | Matrix label |
| --- | --- | --- |
| Explore alternatives, choose tradeoffs and define boundaries/invariants | Open | DES-2 |
| Reconcile interfaces, security, reliability and operability constraints | Open | — (no Design hypothesis) |
| Build a shared system model and distribute knowledgeable ownership | Open | — (ownership in DES-1 and DES-2 is unmeasured) |
| Preserve future changeability and useful feedback to Requirements/Operation | Open | DES-1 |

**Detection metrics (Design).** Both hypotheses are `Open`, so these are framed as
"measure this to find out".

| Metric | Exact definition and unit | Data source | Problem signal (direction) | Leading or lagging | Minimum window | Gaming risk |
| --- | --- | --- | --- | --- | --- | --- |
| Later change effort | Median elapsed or logged hours for a change of a fixed class (for example, adding a field end to end) in the same module, per quarter | Tracker, Git/PR | Rises | Lagging | Three quarters | Changing the class definition |
| Change spread | Median number of modules or packages touched per change of a fixed class | Git/PR | Rises | Leading | 8 weeks | Splitting one change into several PRs |
| Boundary violations | Imports or calls that break a stated dependency rule ÷ merged changes | CI (dependency check) | Rises | Leading | 8 weeks | Weakening the rules |
| New dependencies | External dependencies added per quarter with no named owner | Git (manifest files), tracker | Rises | Leading | One quarter | Vendoring code to hide a dependency |
| Unfamiliar-change success | Share of changes by someone new to the module that merge without a rewrite requested | Git/PR | Falls | Lagging | Two quarters | Routing work only to familiar people |

**Intervention candidates (Design)**

| Intervention | Function supplied | Evidence grade | Target metric and direction | Cost and preconditions | Protocol layer | Experiment (baseline, comparison, duration, stop rule) |
| --- | --- | --- | --- | --- | --- | --- |
| Dependency rules checked in CI (DES-2) | Define boundaries and invariants | Proposed (DES-2 is Open; about one written rule in five was untrue of the code in one study) | Boundary violations down; change spread not rising | Rules must be derived from the code and kept current; CI time | Protocol 2 | Baseline: violations over 8 weeks with the check in report-only mode; comparison: the next quarter with the check blocking; stop if rules are weakened to pass |
| Explicit edit boundaries for agent tasks (DES-2) | Keep changes local | Proposed (DES-2 is Open; one pilot, immediate acceptance only) | Change spread down; later change effort not rising | Someone prepares and maintains the boundaries; that cost is unmeasured | Protocol 2 | Baseline: one quarter of agent tasks; comparison: tasks with stated boundaries; one quarter, recording preparation time; stop if acceptance does not improve |
| Named owner and a fixed-class change test per module | Knowledgeable ownership; preserve changeability | Proposed | Later change effort and unfamiliar-change success | Owner time; a defined change class | Protocol 2 | Baseline: two quarters; comparison: next two quarters; stop if effort rises in owned modules as elsewhere |
