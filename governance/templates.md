# Governance record templates

These templates are mandatory record shapes when required by [`AGENTS.md`](../AGENTS.md) or an applicable playbook. `AGENTS.md` is canonical and has precedence; templates do not create or override policy.

## Start-of-work declaration

```markdown
## Start-of-work declaration

- Active issue and live master plan:
- Role (`.claude/agents/`), or None for full step 4 reading:
- Maintainer approval of this issue's scope/acceptance (reference/date):
- Selected primary flow:
- Files in scope:
- Source IDs in scope:
- Evidence review required: Yes | No
- Integration audit required: Yes | No
- Content synchronization assessment required: Yes | No — <specific reason>
- Independent reviewer available: Yes | No
- Substantive-change discussion potentially required: Yes | No
- Mandatory playbooks read:
```

When content synchronization is declared `No`, state why the work is strictly mechanical and does not alter meaning, status, behavior, navigation structure, or reader understanding. Do not use `No` merely because the final edit is small or metadata-shaped.

## Claim-to-source trace

| Repository claim | Location | Exact source result | Relationship | Action |
| --- | --- | --- | --- | --- |
| Claim or paraphrase | File and section | Finding or record | Direct, derived, synthesis, scenario, or unsupported | Keep, qualify, correct, relocate, or remove |

Record the trace location in the evidence brief.

## SDLC node assessment

Use this to assess one part of the delivery process. Put the record in the existing
hypothesis register or the task's issue/review record, following
[the evaluation method](hypothesis-evaluation.md). Do not create a second register.

```markdown
## Node and hypothesis assessment

- Part of delivery (node), stable hypothesis IDs; where it starts and ends:
- Actual previous workflow, people/setting, risks and period measured:
- What the process should do; what it actually did (demonstrated/weak/absent/unmeasured):
- AI-related change; functions removed, added or moved, and who now supplies them:

| Function or result | Evidence from the previous process | Change or replacement | Measure or indirect indicator, unit, comparison and period | Effect, uncertainty and missing evidence |
| --- | --- | --- | --- | --- |
| Product/team/system function | Actual delivery or unknown | Named mechanism/owner | Observable and source/test | Gain/loss/tradeoff/unknown |

- Predicted harm, independently measured cause/condition, other explanations and what would weaken the prediction:
- Proposed remedy, exact change, comparison and what would weaken the remedy claim (including too little benefit for its cost or an unacceptable critical loss):
- Critical outcomes, justified acceptable margins, accepted tradeoffs and who decides:
- Effects on users, team capability and benefits versus all lifecycle costs:
- Source IDs/versions; independent bodies of evidence; contrary evidence and search:
- Relevant ALT IDs and link to the source comparison; important exclusions and why:
- Verdict and reasons, remaining gaps, date and next evidence issue:
- Context–mechanism–outcome: context (where it should and should not operate); mechanism; outcome and unit:
- Strongest test type the registered evidence gives (hoop / smoking gun / doubly decisive / straw in the wind / none available), and routing when none is available:
- System links: upstream and downstream nodes affected; what happens to the constraint if only this node changes; link to the system model:

### Verdicts by function

| Function | Verdict | Matrix label |
| --- | --- | --- |
| Function from the inventory above | Canonical verdict | Hypothesis ID (part) |

### Detection metrics

| Metric | Exact definition and unit | Data source | Problem signal (direction) | Leading or lagging | Minimum window | Gaming risk |
| --- | --- | --- | --- | --- | --- | --- |
| Name | Numerator, denominator, unit | Git/PR, CI, incidents, tracker, survey | Up / down / threshold | Leading or lagging | For example, 8 weeks | How it can be gamed |

### Intervention candidates

| Intervention | Function supplied | Evidence grade | Target metric and direction | Cost and preconditions | Protocol layer | Experiment (baseline, comparison, duration, stop rule) |
| --- | --- | --- | --- | --- | --- | --- |
| Name | Function | Evidence-backed / systems-derived / proposed | Metric, expected direction | Cost; what must be true first | Protocol 1–4 | Small trial |
```

Review includes both quality and competent shared ownership. An unmeasured outcome
is neither preserved nor harmed by default. A study can support a bounded outcome
without measuring the whole inventory. Verdicts do not change source status.
Metrics and interventions are never stronger than the verdict they rest on
([node output](hypothesis-evaluation.md#node-output-for-the-playbook)).

## Source strength checklist

Record once in the source brief, following the
[source strength rubric](hypothesis-evaluation.md#source-strength-rubric). Mark
each item `No concern`, `Minor concern`, `Major concern` or `Not applicable`,
with a short reason and the source location. Where the source does not state
something, write "not stated" and mark the item as the rubric's *Concerns*
paragraph says.

```markdown
## Source strength

- Source kind: study / grey or vendor literature
- Design (studies): randomised / quasi-experimental / observational with controls / descriptive, survey or case study (a class per named result where designs differ)
- Selection:
- Confounding:
- Measurement validity: (a mark per named result where the results are measured differently)
- Precision and reported uncertainty: (a mark per named result where the source reports uncertainty differently)
- Conflict of interest:
- Transparency of data, method or code:
- Grey literature only: producer authority; method stated; objectivity; date and currency; cites own sources:
- Design class and number of major concerns (a count per named result where marks differ; strength itself is derived per hypothesis, with fit, beside each matrix row):
```

Fit for each hypothesis is judged next to its matrix row, not here.

## System model

One per register, under a heading that names no hypothesis ID, following
[system links](hypothesis-evaluation.md#mechanism-test-type-and-system-links).

```markdown
### System model

- Clusters covered and date:
- Diagram: nodes, flows, queues and loops (Mermaid flowchart)

| Link (from → to) | What flows or waits | Sign | What accumulates | Delay | Effect when the upstream node speeds up | Brief and location | Supporting hypothesis ID and verdict, or inferred |
| --- | --- | --- | --- | --- | --- | --- | --- |

- Current constraint and the evidence for it:
- How the constraint moves when one node changes:
- Reinforcing and balancing loops:
- Links that are inferred only, and what observation would test them:
- Gaps: node or link, what is unknown, the observation that would settle it, the hypothesis or rival it bears on, a registered source that may hold it:
```

## Source hypothesis comparison

Use this to show what a study can tell us about different explanations, following
[Compare explanations](hypothesis-evaluation.md#compare-explanations). Keep it in
the existing source brief, hypothesis register or task's review record. Link to
that comparison rather than copying it into a second registry. Check every source
in the selected scope: complete the comparisons that apply and explain why any
important comparison does not. During a search (Flow E), these judgments remain
provisional.

```markdown
## Source hypothesis comparison

- Source ID or search-candidate ID, exact version, original source location and access limits:
- Claim and delivery-part IDs; people/setting, condition or change tested,
  comparison, results measured, unit of analysis and period:
- Relevant ALT IDs; important comparisons that do not apply, and why:
- Which explanations compete for the same result, can coexist or answer different questions:

| Explanation/ID and prediction for this setting | Observed direction, size, uncertainty and exact location | Does this support or weaken the explanation, or fail to tell accounts apart? Why? | Limits and missing evidence that could tell them apart |
| --- | --- | --- | --- |
| Prediction and weakening observation | Exact result and metric/unit | Supports/weakens/contradicts within scope/cannot distinguish, with reason | Missing measurement, imprecision, scope or design limit |

- Study design, selection/other possible causes, limits on generalization and shared data/analyses:
- All relevant outcomes measured or missing, including Review quality and competent ownership:
- If relevant: overall benefits after all costs (ALT-6a), separately from the remedy's added value (ALT-6b):
- Acceptable margins and periods chosen before testing versus after seeing results; critical losses:
- Links to the hypothesis and source-use record; conclusion within the evidence's scope and date:
- Next comparison or search needed, the unanswered question and responsible issue:
```

These descriptions explain the evidence; they do not set source status or a
hypothesis verdict. Keep benefits and harms visible when both occur. A result
that fits several explanations may favor one for a stated reason; a statistically
nonsignificant difference alone does not establish equivalence. The method above
sets out the full interpretation rules.

## Hypothesis evidence matrix

Every hypothesis card in the existing register carries one, following the
[matrix format](hypothesis-evaluation.md#evidence-matrix). Existing cards
receive theirs through their owning cluster issue. Do not create a second
register.

```markdown
**Evidence matrix — <hypothesis ID> — verdict: <current verdict>**

| Source | Direction | Strength | Independence family |
| --- | --- | --- | --- |
| <Source ID> | Supports / Weakens / Contradicts / Cannot distinguish | Strong / Moderate / Weak | <lowercase-hyphenated-label> |

**Assessment —** direction: <Supports / Mixed / Against> · certainty: <High / Moderate / Low / Very low> · start: <level from the best design> · downgrades: <none, or risk of bias, inconsistency, indirectness, imprecision, publication bias> · triangulated: <yes / no>
```

A matrix under [derived verdicts](hypothesis-evaluation.md#derived-verdicts)
ends its assessment line with ` · derived: yes` and is followed by its record
lines, each in its own paragraph:

```markdown
**Pre-registration —** record: governance/reviews/<file>.md · date: <YYYY-MM-DD> · post hoc: none
**Disconfirmation —** record: governance/reviews/<file>.md · queries: <N> · contrary found: <M>
**Triangulation —** designs: <family> = <design>; <family> = <design>
**Verdict override —** derived: <derived verdict> · reason: <reason> · decision: <reference>
```

Disconfirmation is needed above `Provisional support`, triangulation for
`triangulated: yes` (with certainty at least `Moderate`), and an override only with a maintainer decision.

For an `Open` verdict the assessment line is exactly
`**Assessment —** direction: Open · certainty: Not assessed`, except a derived
`Open` from contrary rows at `Very low` certainty, which keeps its graded line
and repeats it in its summary row
([derived verdicts](hypothesis-evaluation.md#derived-verdicts)). The
[direction and certainty rules](hypothesis-evaluation.md#direction-and-certainty)
define start, downgrades and the triangulated flag.

The label's hypothesis ID must appear in the card heading. The verdict must be
one of the six canonical verdicts and match the card's prose verdict. Write one
row per source. For a split verdict, write one matrix per part and name the part
after the ID: `**Evidence matrix — <hypothesis ID> (<part>) — verdict: <verdict for that part>**`.
The matrix does not change source status or a verdict.

## Re-labelled evidence matrix

For a matrix that its owning cluster has re-labelled, and for every occurrence
part ([rules](hypothesis-evaluation.md#consistent-and-not-informative), #236).
It is always `derived: yes` and always carries a `Pre-registration` line and a
coherence line.

```markdown
**Evidence matrix — <hypothesis ID> (<part>) — verdict: <derived verdict>**

| Source | Direction | Reason | Strength | Independence family |
| --- | --- | --- | --- | --- |
| <Source ID> | Supports / Weakens / Contradicts | — | Strong / Moderate / Weak | <label> |
| <Source ID> | Consistent | neighbour, <rival ID>, <rival ID> | Strong / Moderate / Weak | <label> |
| <Source ID> | Not informative | no-measure / no-exposure / other-part / mixed-results / null-imprecise / outside-population | Strong / Moderate / Weak | <label> |

**Assessment —** direction: Open · certainty: Not assessed · derived: yes

**Pre-registration —** record: <governance/reviews/ path, or retrospective> · date: <YYYY-MM-DD> · post hoc: <none, or what changed>

**Coherence —** supports: <rows>/<families> · consistent: <rows>/<families> · against: <rows>/<families> · null: <rows> · not informative: <rows> · blocked by: <reason> ×<rows>; <reason> ×<rows>
```

A `Not informative` row gives one code. When more than one fits, the first in
the order shown applies, with one exception for an occurrence matrix (rule 5 of
*Occurrence parts*)
([rules](hypothesis-evaluation.md#consistent-and-not-informative)).

An [occurrence part](hypothesis-evaluation.md#occurrence-parts) names its part
`occurrence: <measure>; <settings>`. In its `Reason` column a `Consistent` row
names only `neighbour`, `definition-change`, `sample-change`,
`denominator-undefined` or `selective-reporting`. The text after its coherence
line begins "This does not say that AI use caused the change.", and its summary
row goes in a separate table:

```markdown
### Occurrence, not cause — <cluster> (<nodes>)

| Hypothesis | Outcome | Verdict | Direction | Certainty | Downgrades | Triangulated | Supporting families | Test type | What would change it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <ID> (occurrence: <measure>; <settings>) | The measure, its settings and periods | Canonical verdict | Supports / Mixed / Against / Open | Moderate / Low / Very low / Not assessed | none / reasons / — | no / — | Number | — | The observation that would change it |
```

## Pre-registration

For a hypothesis assessed under [derived verdicts](hypothesis-evaluation.md#derived-verdicts)
(E5). Commit it under `governance/reviews/` before the evidence is assessed; the
matrix's `**Pre-registration —**` line links it.

```markdown
# Pre-registration — <hypothesis ID> (<part>) — <YYYY-MM-DD>

- Written before assessing: <sources or search, or "retrospective: results already seen">
- Population and setting:
- Exposure or intervention (defined independently of the outcome):
- Comparator:
- Outcome, unit and horizon; direct measure or neighbouring proxy:
- Prediction: direction and meaningful size:
- Falsifier: the result that weakens it (absent trigger, adaptation, disconfirmation):
- Competing explanations and what each predicts:
- Expected strongest test type:
- Registered sources already known (IDs):

<!-- For an occurrence part (hypothesis-evaluation.md, Occurrence parts, rules 2 to 5) the size under "Prediction: direction and meaningful size" is required, and also: -->
- Occurrence proposition, in the measured quantity:
- Settings and comparison period:
- AI-use indicator in those settings (how the source shows AI was in use):
- Sibling measures of the same symptom at this handoff, all listed:
- Measurement rivals considered (definition-change, sample-change, denominator-undefined, selective-reporting), and anything this record asks beyond rule 5 before one is removed:

## Post hoc changes
- <YYYY-MM-DD>: <what changed, why, after which results>
```

An occurrence record names the size of the change before any row is labelled;
a record without one adds it under *Post hoc changes*, dated and with its
reason ([Occurrence parts](hypothesis-evaluation.md#occurrence-parts), rules 4
and 5). A size, a threshold or a level that a record names after a result it
applies to was known is read as the rule
[*A size, threshold or level named late*](hypothesis-evaluation.md#consistent-and-not-informative)
says. An occurrence part whose record answers `Written before assessing:` with
`retrospective` writes `record: retrospective` on its `Pre-registration` line
(rule 4); the validator checks this.

## Summary of findings

One table per cluster in the register, under a heading that names no hypothesis
ID, with one row per evidence matrix, following the
[matrix format](hypothesis-evaluation.md#evidence-matrix). The validator checks
that each row repeats its matrix.

```markdown
### Summary of findings — <cluster> (<nodes>)

| Hypothesis | Outcome | Verdict | Direction | Certainty | Downgrades | Triangulated | Supporting families | Test type | What would change it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <ID> or <ID> (<part>) | Outcome and unit | Canonical verdict | Supports / Mixed / Against / Open | High / Moderate / Low / Very low / Not assessed | none / reasons / — | yes / no / — | Number of distinct families among Supports rows | Hoop / smoking gun / doubly decisive / straw in the wind / none available | The observation that would change the verdict |
```

## Post-merge plan checkpoint

```markdown
## Completed issue and current plan

- Issue and accepted scope; exact merged refs and current-main checks:
- Acceptance/review evidence and surviving gaps:
- Live master plan reread (URL and as-of date):
- What the result changes about thesis/process/dependencies/order:
- Plan changes with reason, or reasoned no-change decision:
- Current ordered plan:
- One proposed next issue and concrete scope/acceptance:
- Dependencies and material decisions still open:
- Next-issue approval: Awaiting maintainer | Approved — reference/date
```

Present this checkpoint to the maintainer after completing the current issue.
Do not begin the next issue while approval is awaiting. Existing authorization
continues to cover routine completion steps within the current issue.

## Integration audit record

```markdown
## Repository integration audit

- Source ID and exact version:
- Audit owner:
- Audit scope and search terms:
- Repository locations inspected:
- Claim-to-source trace location:
- Numeric checks and reproduced calculations:
- Argument-fit findings:
- Applicable source hypothesis comparison checked against original and material uses:
- Report implications:
- README/map/diagram implications:
- Protocol outcome: No protocol change | Protocol clarification | Protocol change proposed
- Corrections required and locations:
- Approved corrections completed:
- Synchronization completed:
- Integration status:
- Last verified:
- Verification ID:
- Completion-checklist result:
```

## Independent review record

```markdown
## Independent review

- Primary agent or reviewer:
- Independent reviewer:
- Reviewer model ID and session:
- Access to the author's notes or session: None | <describe>
- Flow reviewed:
- Materials independently checked:
- Originals opened by the reviewer (exact version and location; unopened originals):
- Numbers recomputed (script or method; where not possible, why):
- Applicable rival selection, predictions/results and diagnostic conclusions checked:
- Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location:
- Review round (1, 2, or maintainer decision after two):
- verification_id confirmed by this review, when it confirms a Verified state:
- Model-diversity check for the cluster, when applicable: who, sample, result | Model-diversity check unavailable
- Outcome: Confirmed | Corrections required | Unresolved disagreement | Review unavailable
- Discrepancies found:
- Corrections completed:
- Human decision required:
- Review date:
```

## Search Strategy comparison fields

Include these in the existing [Flow E Search Strategy](evidence-discovery.md#1-search-strategy)
alongside its other required fields; this is not a separate search or approval.

```markdown
- Exact question and relevant hypothesis/node/ALT IDs; important exclusions:
- Different predictions and the evidence that could tell them apart:
- Queries seeking support for the strongest alternatives and evidence against proposed remedies:
- Search scope and stopping point, coverage gaps and responsible issue:
```

## Candidate Register

Maintain this table for every claim-critical, systematic, or multi-source Flow E task. Candidates must remain traceable when excluded, held, rejected, or deduplicated.

| Field | Required record |
| --- | --- |
| Candidate ID | Temporary search identifier |
| Citation | Title, authors or entity, year |
| Canonical URL | Best current authoritative link |
| Canonical version | Version and publication state |
| Search provenance | Database, site, query, and search date |
| Relevance | Direct, adjacent, contextual, or not relevant |
| Relationship | May support, weaken, contradict, replicate, or contextualize |
| Hypothesis comparison | Applicable hypothesis/node/rival IDs and discriminating question; material non-applicability reason |
| Diagnostic assessment | Provisional predicted-versus-observed relationship, direction/magnitude/uncertainty, missing measurement and design/scope limits |
| Inclusion result | Included, excluded, or held |
| Decision reason | Specific screening rationale |
| Research entity | Authors, affiliations, and responsible organization |
| Funding | Disclosed, absent, or unknown |
| Conflicts | Disclosed, inferred risk, none declared, or unknown |
| Scope | Population, task, tool, setting, period, and outcome |
| External validity | Main generalization boundaries |
| Replication | Independent, partial, failed, mixed, same-entity, or unavailable |
| Proposed routing | Flow A, Flow C, context only, hold, or reject |

## Human decision record

```markdown
## Human decision

- Current repository position or rule:
- Triggering evidence, inconsistency, failure, or recurring need:
- Classification, if a workflow signal:
- Exact proposed change:
- Alternatives considered, including preserving current state:
- Expected consequences for briefs, report, protocols, maps, statuses, workflows, and contributors:
- Migration or synchronization required:
- Unresolved uncertainty and reversibility:
- Decision required:
- Recommended next action:
- Maintainer decision and date:
- Accepted direction and rejected alternatives:
- Independent-review outcome:
```

## Content synchronization assessment

```markdown
## Content synchronization assessment

- Canonical change or approved decision:
- Surfaces assessed:
- Artifacts updated:
- Artifacts considered but not applicable, with reasons:
- Changelog: Updated | Not required — <specific reason>
- Validation performed:
- Unresolved drift or maintainer decision:
- Assessment record status: Completed | Incomplete — <specific reason>
```

Do not list a surface as synchronized merely because it was opened. Record the actual effect, update, or reason it is not applicable. `Assessment record status: Completed` does not establish independent-review completion, verification, or merge readiness.

## PR completion summary

```markdown
## Scope

- Primary flow or approved governance procedure:
- Files and source IDs:
- Out-of-scope artifacts:

## Changes and moved sections

- Changes implemented:
- Sections moved and destinations:
- Rules that could not be safely deduplicated:

## Status and synchronization

- Evidence review status, if applicable:
- Integration audit status, if applicable:
- Last verified, if applicable:
- Content synchronization record: Completed | Incomplete — <specific reason>
- Synchronized artifacts:
- Changelog: Updated | Not required — <specific reason>
- Overall governance completion: Achieved | Not achieved — <specific reason>

## Human decision

- Approval record:
- Maintainer decisions still required:
- Post-merge master-plan checkpoint: Pending | Completed — issue/plan reference
- Proposed next issue and approval state (not inferred from this PR):

## Independent review

- Reviewer:
- Outcome: Confirmed | Corrections required | Unresolved disagreement | Review unavailable
- Corrections or unresolved items:

## Validation

- Commands and results:
- Completion/ready-for-merge claim permitted: Yes | No
```
