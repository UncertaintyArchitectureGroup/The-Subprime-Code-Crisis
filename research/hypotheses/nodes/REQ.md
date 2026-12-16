### Requirements — REQ-1 and REQ-2

**Boundary and comparison:** intent becomes shared domain meaning, constraints and acceptance expectations. Compare assigned changes of similar domain/risk under actual requirements practice and a specified drafting/oracle intervention. Follow from clarification through acceptance and a defined post-release semantic-error window.

| Intended function/outcome | Actual baseline | AI change or possible substitute and owner | Proposed observable and cost |
| --- | --- | --- | --- |
| Discover ambiguity, edge cases and conflicting domain assumptions | U: historical defect discovery and unresolved ambiguity unknown | Fast drafting can reveal or hide gaps; domain expert and analyst challenge cases against external records/user practice | Independently identified ambiguity and semantic corrections per assigned change; domain-validation hours |
| Negotiate scope, constraints and meaningful acceptance examples | U: specification volume does not establish correctness | AI produces candidate examples; product/domain owner supplies acceptance authority and a grounded oracle | Requirement violations per comparable task and completeness on held-out cases; negotiation and oracle-building effort |
| Build shared meaning and retain ownership of consequential decisions | U: participants' understanding and rights need observation | Generated text can replace transcription; maintainers/domain owner still demonstrate aligned interpretations | Agreement on unseen examples, later explanation and decision reversals; learning/handoff time |
| Preserve intent-to-design/code/test traceability and feed corrections back | U: actual trace usefulness and feedback unknown | Tool-assisted trace can replace manual linking; requirements owner maintains meaning across revisions | Time to locate/revise a mistaken assumption; downstream rework per requirement/change; upkeep and stale-link burden |

<!-- include: REQ-1/statement.md -->

<!-- include: REQ-2/statement.md -->

**Critical outcomes and decision:** the product/domain owner and engineering owner agree correctness and consequential constraint floors. Less drafting can be beneficial if shared meaning and accountable acceptance survive. Count validation cost against avoided user errors, delayed delivery and later support/rework.

**Starting verdict, 2026-10-22:** REQ-1 **Open**; REQ-2 **Open**. The logical possibility of a shared mistaken assumption does not establish its frequency or an AI-caused increase. No direct full comparison is assessed here. Next owner: [#90](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/90), coordinated with #94 for the oracle link.

**Assessment after #147 (C2), 2026-12-16:** REQ-1 moves from `Open` to
**Provisional support** at `Very low` certainty, for one narrow part. REQ-2
remains **Open**. The verdicts are derived from the matrices below under the
#181 rules: one `Supports` row at any strength yields `Provisional support`.
Only sources that were `Verified` on this date are used; each linked brief owns
the figures below, and the
[implementation record](../../governance/reviews/issue-147-2026-12-16-c2-matrices-implementation.md)
lists every source considered. A brief's `Context` bearing is entered in a matrix
as `Cannot distinguish`, as in the C1 matrices.

*REQ-1.* One source bears on the step from unresolved assumptions to unnoticed
failure. In Onagh and Nayebi's randomised experiment (72 participants, two
tasks built with latent ambiguities), participants who gave the LLM no written
specification failed 21.54 of 33 hidden tests that encode the authors' intended
rules, on average, and over-estimated the correctness of their code by about 23
percentage points; with the fullest template the mean was 11.38. The unadjusted
group test is significant (F(2, 69) = 26.77, p < 0.001); the adjusted contrast
(IRR 0.48, 95% CI 0.24 to 0.93) is not after the paper's own correction
(Holm-adjusted p = 0.205), and the gap between the two analyses is unexplained.
This is consistent with unresolved assumptions passing unnoticed into code. The
support is for that one link only. The comparison is between specification
levels with the LLM always present, so it does not say that fast drafting
raises the problem against work without an LLM; no stakeholder could be asked;
semantic rework and delivery settings were not measured; and the tasks were
designed to contain ambiguities, so the study cannot say how often real
requirements do. The card's falsifier concerns clearer specifications drafted
with AI assistance; in Onagh and Nayebi's study the participants wrote the
specifications themselves, in templates the authors supplied, so that contrast
neither meets nor tests it.

Ten further rows cannot distinguish. Three bear on a precondition: Pasquale et
al. (one consulting project) find that two of three models' drafts had fewer
syntactic defects than the analysts', with stories that depended on unwritten
analyst knowledge missing and somewhat higher semantic rejection rates than the
analysts' (rates of 15.79% against 23.08%, 20% and 28.57%, which correspond to
3 of 19 stories against 3 of 13, 4 of 20 and 4 of 14), and the
drafts were not used for development; Broccia et al. find that novices with
ChatGPT detected seeded requirement smells about 8% less accurately in F1, with
overlapping intervals, where the LLM assists inspection, not drafting; Li et al.
report both more explicit assumptions and tools that lose project context.
Krishna et al., Hymel and Johnson, Ronanki et al. and Salgado Neto et al. rate
documents and observe nothing after the draft; all four give some weak support
to ALT-1 for drafting quality or form (Ronanki et al. and Salgado Neto et al. very
weakly, for text quality and for the documentation step only). Ulloa et al. report the exposure (drafting and
refining documents is the most reported use, 73%). Agarwal, Singhal et al.
report that drafting a spec with an agent clarified intent for some
participants. Hill reads the presence of a specification as a marker of task
complexity. None measures unresolved assumptions together with later semantic
rework.

*REQ-2.* No `Verified` source tests the card's remedy: examples or oracles
grounded independently of the implementer's and the model's own reading,
compared with actual checking. All seven rows cannot distinguish, and three
come near it with a different treatment.

- A weaker, self-written form. In Onagh and Nayebi's experiment, writing
  constraints, invariants, negative requirements and edge cases before
  generation went with about half the hidden-test failures (21.54 to 11.38 of
  33; the unadjusted group test is significant, the adjusted contrast is not
  after the paper's correction), while a lighter template changed little
  (19.67; IRR 0.95, 0.50 to 1.82). The obligations were the participant's own,
  not independently grounded; time was not reported; the comparator is no
  written specification, not actual baseline checking; with the fullest
  template about a third of hidden tests still failed; and regressions after a
  requirement change occurred in 4 of 24 submissions against 2 of 24 (odds
  ratio 2.22, 0.39 to 17.35). The brief entered this as partial support; the
  independent review of 2026-12-16 found that reading inconsistent with the
  two rows below, and the row is entered as `Cannot distinguish`.
- A ticket reference. Hill's observational study of open-source pull requests
  finds no detected reduction in defects (matched estimate −0.6 points,
  p = 0.133) and a higher within-author rework rate for pull requests with a
  specification (+1.2 points, p = 0.001; matched +0.5 points, p = 0.146), with
  confounding by indication named by the author; the treatment is a reference
  to an issue or ticket in 97.5% of cases, so the result is not entered as
  `Weakens`.
- The agent's own contract. Tufano et al. (Google; vendor study) find that an
  agent that first writes a contract detected more real bugs with five runs
  (63.2% against 53.4%, p = 0.0352) at 1.38 times the tokens; the contract is
  the agent's own reading of the code.

Agarwal, Singhal et al. report that most participants described specs as
making agent work more reliable and could not separate that from model
improvement, and that nearly all verified code through agent-written tests.
Ulloa et al. report validation as practice and as a barrier. Krishna et al. and
Salgado Neto et al. apply no independent check. ALT-6b is undecided for this
remedy: no source measures its human cost.

**Method fields, #147 (C2), 2026-12-16.** These restate the card in the fields of
the [evaluation method](../../governance/hypothesis-evaluation.md#mechanism-test-type-and-system-links).

*REQ-1.*

- Context: requirements or specifications drafted quickly with AI assistance,
  or left implicit in prompts, where intent or domain assumptions stay
  unresolved. Not expected where a stakeholder can be asked and assumptions are
  written down and checked before implementation.
- Mechanism: unresolved assumptions pass into generated code and tests, and the
  author over-estimates correctness, so the error is found late.
- Outcome: semantic errors and semantic rework per assigned change.
- Test type: straw in the wind. In one controlled task, code written without a
  written specification failed more hidden tests while its authors
  over-estimated its correctness; no source measures rework in delivery or
  compares with work without an LLM.
- System links: upstream, Intent supplies the goal (INT-1); downstream,
  unresolved assumptions reach Code and Test, where jointly generated tests may
  share them (TST-1) (inferred).

*REQ-2.*

- Context: teams that can state independently grounded examples, acceptance
  oracles and trace links before or beside generation.
- Mechanism: obligations stated and checked independently of the implementer's
  and the model's reading catch mistaken assumptions before acceptance.
- Outcome: semantic errors or rework per change, with total effort.
- Test type: straw in the wind. The nearest evidence is one controlled task
  with self-written obligations, no effort measure and no comparison with
  actual checking. That is a straw for a weaker, self-written form only; the
  independently grounded practice itself has no test.
  Every row is `Cannot distinguish`.
- System links: fewer propagated assumptions lower rework returned from Test and
  Review to Code; the added specification work sits in Requirements (inferred).

<!-- include: REQ-1/matrix-main.md -->

<!-- include: REQ-2/matrix-main.md -->

*Measures REQ-1 and REQ-2 lack.* For REQ-1, certainty starts at `High` (the one
`Supports` row is a randomised experiment) and is lowered to `Very low`:
indirectness, two levels (a designed task with the LLM always present, hidden
tests that encode the authors' intended rules, no delivery setting, no rework or
effort measure), and imprecision, one level (24 participants per condition; the
adjusted contrast is not significant after correction, and its interval is much
wider than the group means suggest, unexplained). The pre-registration is
retrospective. The strength of the P-2026-19 row for REQ-1 was rated `Moderate`
by one blind rater and `Weak` by the other; the independent review of
2026-12-16 resolved it as `Weak`, because the fit is indirect, and the derived
verdict is the same under either value. REQ-1 needs independently identified
mistaken assumptions followed to semantic rework, against requirements practice
without the assistance. REQ-2 needs the independent-check practice compared with
actual checking, with total effort; its seven rows cannot distinguish.

**Verdicts by function (Requirements)**

| Function | Verdict | Matrix label |
| --- | --- | --- |
| Discover ambiguity, edge cases and conflicting domain assumptions | Provisional support at Very low certainty, for one link in one controlled task: without a written specification, generated code failed more hidden tests and its authors over-estimated its correctness (2026-12-16) | REQ-1 |
| Negotiate scope, constraints and meaningful acceptance examples | Open | REQ-2 |
| Build shared meaning and retain ownership of consequential decisions | Open | — (no Requirements hypothesis) |
| Preserve intent-to-design/code/test traceability and feed corrections back | Open | — (traceability in REQ-2 is untested) |

**Detection metrics (Requirements).** REQ-1 has only `Provisional support` at
`Very low` certainty and REQ-2 is `Open`, so these are framed as "measure this
to find out".

| Metric | Exact definition and unit | Data source | Problem signal (direction) | Leading or lagging | Minimum window | Gaming risk |
| --- | --- | --- | --- | --- | --- | --- |
| Semantic rework share | Merged changes later reworked for a misunderstood requirement ÷ merged changes | Tracker, Git/PR (rework label) | Rises | Lagging | Two quarters | Labelling semantic rework as new scope |
| Clarification before implementation | Share of assigned changes with a recorded clarification question answered before the first commit | Tracker | Falls while drafting volume rises | Leading | 8 weeks | Pro forma questions |
| Explicit obligations share | Share of assigned changes whose specification states constraints, negative requirements and edge cases | Tracker, specification files | Falls | Leading | 8 weeks | Template filled without content |
| Independent acceptance examples | Share of changes with at least one acceptance example written by someone other than the implementer and not generated in the implementing session | Tracker, Git/PR | Falls | Leading | 8 weeks | Missing provenance labels |
| Escaped requirement violations | Production defects classified as requirement violations ÷ merged changes | Incidents, tracker | Rises | Lagging | Two quarters | Reclassifying defects |

**Intervention candidates (Requirements)**

| Intervention | Function supplied | Evidence grade | Target metric and direction | Cost and preconditions | Protocol layer | Experiment (baseline, comparison, duration, stop rule) |
| --- | --- | --- | --- | --- | --- | --- |
| Write constraints, invariants, negative requirements and edge cases before generation (REQ-2) | Discover ambiguity and edge cases | Proposed (REQ-2 is Open; one controlled task with self-written obligations, effort unmeasured) | Semantic rework share down | Time to write the obligations, which the supporting study did not report; a domain owner who can answer questions | Protocol 2 | Baseline: semantic rework over two quarters; comparison: changes with written obligations; two quarters, recording time spent; stop if rework does not fall or total time rises without a fall |
| Acceptance examples from the domain owner, written apart from the implementing session (REQ-2) | Meaningful acceptance examples | Proposed (REQ-2 is Open; independent grounding is untested) | Escaped requirement violations down | Domain-owner time | Protocol 2 | Baseline: escaped violations over two quarters; comparison: changes with independent examples; two quarters; stop if no fall |
| Ask for a correctness prediction before acceptance and compare it with independent checks | Retain ownership of consequential decisions | Proposed | Gap between predicted and checked correctness down | Independent checks must exist | Protocol 2 | Baseline: one month of predictions; comparison: next quarter; stop if the gap does not narrow |
