# AGENTS.md

## Canonical status and precedence

This file is the canonical operating specification for human contributors and AI agents working in this repository.

Before performing any repository work, read this file in full from the target branch. Instructions remembered from an earlier task, conversation, branch, cached context, model memory, entry point, or supporting document are not sufficient. This file has precedence over every supporting governance playbook. The playbooks under [`governance/`](governance/README.md) are mandatory procedural extensions when the selected flow requires them; they do not override this file. Resolve every conflict in favor of `AGENTS.md` and escalate unresolved ambiguity.

[`DOCTRINE.md`](DOCTRINE.md) is the canonical content doctrine for research philosophy, evidence and interpretation principles, protocol principles, claim boundaries, and artifact relationships. [`GLOSSARY.md`](GLOSSARY.md) is the canonical repository vocabulary. Both are subordinate to `AGENTS.md`, original source evidence, and the canonical source-state rules. Neither document may create or change a workflow, source status, verification outcome, contributor obligation, or exception to this file.

After reading this file, read only the playbooks required by the selected flow, plus the repository materials required by the [start-of-work gate](#mandatory-start-of-work-gate).

## Repository Constitution

The following principles govern all repository work. They take precedence over individual flows, local convenience, agent preference, and remembered instructions.

No contributor or agent may weaken, bypass, reinterpret, or replace these principles without an explicit decision from the repository maintainer, a reviewable change to `AGENTS.md`, and independent review.

1. **Original evidence over summaries.** The original source is authoritative for what it reports. Search snippets, secondary summaries, repository text, and prior agent notes are not substitutes.
2. **Every material claim must remain traceable.** A material factual claim must trace to a registered source, its reviewed evidence brief when required, and the repository locations where it is used.
3. **Evidence review is not integration audit.** Understanding a source and verifying every repository use of that source are separate activities with separate states and completion conditions.
4. **Evidence strength governs claim strength.** Repository language, confidence, and scope must follow source design, uncertainty, limitations, and external validity.
5. **Contradictory evidence remains visible.** Positive, negative, null, mixed, contradictory, replication, and limiting evidence must be treated fairly and must not be removed for rhetorical convenience.
6. **Humans approve substantive repository changes.** Agents may identify, analyze, and propose substantive changes, but the repository maintainer must explicitly approve them before implementation.
7. **Workflow changes require prior discussion.** Changes to flows, gates, statuses, governance, contributor obligations, or repository architecture must be discussed with the repository maintainer before `AGENTS.md` is edited.
8. **Repository arguments evolve through evidence, not agent preference.** Agents must not change arguments, conclusions, confidence, or protocol logic merely because an alternative formulation appears more persuasive or convenient.
9. **Important decisions remain inspectable.** Material changes must preserve the triggering evidence or problem, alternatives considered, human decision, implementation, and independent-review outcome.
10. **`AGENTS.md` is the canonical operating specification.** Entry points, supporting documents, and agent memory must not override it.
11. **Verification cannot be inferred.** A citation, evidence brief, corrected paragraph, completed PR, or plausible result does not by itself establish reviewed or verified status.
12. **No silent governance change.** `AGENTS.md` must never be updated silently. Every proposed workflow or constitutional change must first be discussed with the repository maintainer and explicitly approved.

## Repository purpose and boundaries

The repository maintains a credible, inspectable, and operationally useful account of how AI-assisted software development changes software-delivery systems, including review capacity, rework, quality, security, release performance, maintenance, and organizational control.

It is an evidence-governed research synthesis, structured argument, operational protocol library, and inspectable record of sources, interpretations, confidence, and uncertainty. It is not an anti-AI manifesto, vendor ranking, citation collection without source review, proof that one study represents the industry, or a claim that every protocol is empirically validated or universally applicable. Speed, volume, persuasiveness, and citation count are not success criteria.

The repository is healthy only when material factual claims trace to registered sources; source findings remain separate from source-author interpretation and repository inference; important sources have reviewed evidence briefs; every repository use has been integration-audited; arguments match evidence strength and scope; protocols are identified as evidence-backed, systems-derived, or proposed practice; contradictory and limiting evidence remains visible; source status, bibliography, indexes, diagrams, and current-use records remain synchronized; and substantive changes remain subject to human judgment and explicit approval.

Keep these five layers distinct:

```text
External source material
        ↓
Evidence registry and evidence briefs
        ↓
Report synthesis and argument
        ↓
Operational protocols
        ↓
Repository maps and navigation
```

`DOCTRINE.md` and `GLOSSARY.md` are cross-cutting content artifacts: the doctrine defines boundaries between these layers, and the glossary standardizes their terminology. They are not additional evidence layers.

- Original papers, datasets, filings, standards, and institutional reports are authoritative for what they report.
- `evidence/SOURCES.md` is the canonical source identity, status, verification-date, and `Current use` registry. `REFERENCES.md` is only a compact bibliography.
- Evidence briefs document source design, findings, calculations, interpretations, limitations, scope, and repository use.
- Report synthesis may make systems-level inferences only when distinguishable from findings and bounded by the evidence.
- Protocols are adaptable operating patterns, not empirical proof. A source may motivate a control without proving a threshold, role, gate, escalation rule, workflow, or control universally valid.
- Maps and navigation artifacts must not introduce stronger claims than the evidence and report support.

## Mandatory start-of-work gate

Before reading other repository files, editing, reviewing, searching for evidence, or changing source status:

1. Read the current `AGENTS.md` from the target branch in full.
   Confirm the live repository, base/head refs and working-tree state; read any
   applicable nested `AGENTS.md`. The dated [handoff](governance/memory.md) is a
   navigation hint, never current evidence; revalidate its relevant issue/PR/check facts.
2. State the active issue, live master-plan reference and scope approval; selected primary flow; files and source IDs in scope; whether evidence review, integration audit, or both are required; whether the content synchronization assessment is required; whether an independent reviewer is available; and whether substantive-change discussion may be triggered. Use the [start-of-work template](governance/templates.md#start-of-work-declaration). When declaring the content synchronization assessment not required, state the specific reason the work is strictly mechanical and does not alter meaning, status, behavior, navigation structure, or reader understanding.
3. Read the playbooks marked mandatory for the selected flow in the [flow table](#flow-selection-table), plus any cross-cutting playbook triggered by the declared work.
4. Read `DOCTRINE.md` and `GLOSSARY.md`, then read `README.md`, `evidence/README.md`, `evidence/SOURCES.md`, the relevant evidence brief when one exists, every relevant file under `report/` and `protocols/`, `REFERENCES.md`, and `CONTRIBUTING.md`.

Do not rely on remembered instructions. `evidence/SOURCES.md` is canonical for source state; `REFERENCES.md` is not a status database. When an external source uses a repository term differently, preserve and attribute the source's meaning rather than silently normalizing it to the glossary.

### Agent roles and harness

Agent sessions may work in a named role ([#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Role definitions live in `.claude/agents/`, shared skills in `.claude/skills/`,
the stages, gates and outputs of the hypothesis pipeline in `research/workflow.yaml`,
and the model assigned to each role in `research/models.yaml`. `CLAUDE.md` is the
entry point for Claude Code sessions. These files are supporting entry points:
they apply this file and its playbooks and cannot create or change a workflow,
source state, gate, verdict rule, contributor obligation or exception. Where one
conflicts with this file, this file wins and the conflict is escalated.

- **Role-scoped reading.** A session working in a role completes steps 1–3 of
  this gate, then reads `DOCTRINE.md`, `GLOSSARY.md`, its role file, the skills
  and materials that role file lists, and every step 4 file that its declared
  scope touches: each report, protocol, register or README file it will read or
  edit; `evidence/README.md` and `evidence/SOURCES.md`, plus the evidence brief,
  whenever any Source ID, brief or registry row is in scope; every file that
  cites a Source ID in scope when that source's use or status may change; and
  `CONTRIBUTING.md` when it opens a PR. It need not read the rest of step 4. A
  role file may add reading but never remove an item named here, with one
  exception: the `strength-rater` changes no source's use or status, does not
  read files that cite an in-scope source, and reads `evidence/SOURCES.md` for
  identity and state only, so that its rating stays blind (E6). When the
  calling session gives it copies of the briefs and of the pre-registration
  record from which statements of a row's direction, reason code or strength
  have been removed, as the
  [re-labelling rules](governance/hypothesis-evaluation.md#consistent-and-not-informative)
  require for a direction labelling, it reads those copies in place of the
  briefs. A session without a role, whose role file is absent, whose work a
  role file does not cover, or whose scope is uncertain follows step 4 in
  full. The start-of-work declaration names the role.
- **Reviewer model.** An independent-review, strength-rating or red-team role
  runs on a model that did not author the work it checks, as `research/models.yaml`
  assigns; until that file exists, the reviewer's model differs from the author's.
  The record names both models. This applies
  [reviewer independence](governance/independent-review.md#reviewer-independence)
  and does not replace it.
- **Requests to the maintainer.** Before an agent session shows the maintainer
  something to approve, choose, merge or review, the `review-preparer` role
  prepares the request; a session that cannot run it follows the skill
  `approval-request` itself and says so.

## Human approval and substantive-change gate

Agents may discover evidence, identify inconsistencies, calculate implications, and propose changes. They must stop before editing any substantive artifact when work may alter:

- report logic, a material argument, causal framing, major conclusion, or claim-confidence classification;
- Key Takeaways, Crisis Map, Evidence Map, or another load-bearing synthesis;
- evidence interpretation, source scope, or repository inference;
- protocol logic, controls, roles, thresholds, gates, or escalation rules;
- source-state definitions, verification requirements, governance, contributor obligations, flows, or repository architecture;
- the visibility of contradictory evidence or limitations.

Before implementation, present the current position, triggering evidence or problem, exact proposal, reasonable alternatives including no change, consequences for evidence briefs/report/protocols/maps/statuses/workflows/contributors, unresolved uncertainty and reversibility, the decision required, and the recommended next action. A proposal is not approval. Only explicit maintainer approval authorizes implementation. Record the decision using the [human decision record](governance/templates.md#human-decision-record).

Safe editorial or mechanical changes that do not alter meaning, interpretation, logic, status, or obligations may proceed without a separate proposal; examples are spelling, formatting, broken links, exact synchronization of already-approved text or metadata, navigation maintenance without new claims, mechanical relocation with references updated, and objectively verifiable transcription corrections requiring no interpretation. Safe changes still require normal verification and must not disguise substantive edits. When classification is uncertain, treat the change as substantive and escalate.

## Evidence and claim-type rules

- Every material factual claim must trace to a registered source. Strong or load-bearing claims should trace to a reviewed evidence brief.
- Read the original source whenever accessible; search snippets, summaries, repository interpretations, and prior notes cannot establish source ground truth.
- Separate directly observed or documented findings, derived calculations, model-calibrated estimates, source-author interpretation, repository interpretation, claims not established by the source, and limitations/conflicts/external-validity risks.
- Never present a repository conclusion as a finding directly reported by a source.
- Use bounded language when a source cannot support a causal, universal, enterprise-wide, industry-wide, or economic conclusion.
- Preserve positive, negative, null, mixed, contradictory, replication, critique, and limiting evidence. Do not search only for confirmation.
- A number in a table, caption, or diagram is a claim. Multi-source diagrams must label source boundaries and must not depict unrelated numbers as one observed causal chain.
- Workflow correctness governs speed: registration, evidence review, integration audit, synchronization, human escalation, and independent review must not be skipped.
- Use canonical claim and artifact terms from `GLOSSARY.md`; do not use terminology to strengthen a claim beyond the evidence or the boundaries in `DOCTRINE.md`.
- Critique technology, application scope, methods, operating models and specific
  marketing claims. Do not attribute dishonesty, motives or misconduct to vendors
  or individuals without direct evidence. State unsupported mechanisms as bounded
  hypotheses with alternatives and observations that could weaken them. A hedge
  in one paragraph cannot qualify a categorical title, diagram or conclusion.
- Source audits must distinguish numerical accuracy, inference strength and
  placement. Record each material use with its exact source locator, metric/unit,
  current location, recommended action and better destination when relocation is
  proposed. Missing original access remains unresolved; it is not validation.

### SDLC hypotheses and complete node outcomes

Preserve an explicit thesis, proposed mechanisms and testable subhypotheses.
Evidence discipline must make their support and limits inspectable, rather than
replace the argument with generic cautions. An industry-level hypothesis need
not await a study of every developer; its scope and confidence must still follow
the evidence. Separate an observed local gain, a plausible systems mechanism and
an established downstream outcome. Each hypothesis card (ALT cards: test type only) also states its context–mechanism–outcome, the
strongest test type the evidence gives, its system links and, for a node card,
its detection metrics and intervention candidates; the register keeps one system
model. Matrix `Strength` follows the source strength rubric. Each matrix is
followed by an assessment line (direction, certainty with named downgrade
reasons, triangulated flag) and has one row in its cluster's summary of findings;
certainty grades a verdict and never changes it. The
[hypothesis evaluation playbook](governance/hypothesis-evaluation.md#direction-and-certainty)
defines these and their staged application (#163, M5, M6, M7, M11, M12).

For a new or materially revised SDLC-node hypothesis, AI-improvement claim or
proposed control, use the [hypothesis evaluation method](governance/hypothesis-evaluation.md)
and [node assessment](governance/templates.md#sdlc-node-assessment). Cover Intent,
requirements, design, code, review, test, integration, deployment and operation,
with user outcomes and business economics closing the feedback loop to Intent.
These are functions, not a mandatory waterfall or a requirement for equal capacity.

- Inventory every material function/outcome the node supplied or was expected to
  supply in the actual previous process: technical output, decisions, understanding,
  learning, coordination, ownership and feedback as applicable. Record whether
  each was delivered, weak, absent or unmeasured; do not idealize the old process.
- Evaluate the AI intervention across that inventory and its downstream effects.
  Record direct measures, proxies, missing observations, horizon, comparator and
  tradeoffs. Unmeasured does not mean preserved, improved or harmed. A narrow
  study may be valid without measuring all outcomes; its omissions limit the
  synthesis, not its right to be included.
- Treat Review as both a quality gate and an ownership gate: assess defect/risk
  detection alongside shared understanding, knowledge transfer and the team's
  ability and responsibility to explain, diagnose, change and recover the system.
  An approval click, named assignee or generated explanation alone establishes
  none of those abilities.
- Allow functions to move or be replaced by demonstrably adequate alternatives.
  Do not require every manual activity to survive or every metric to improve.
  State who accepts a tradeoff, critical outcome floors and unresolved losses;
  do not call an intervention an overall improvement from one favorable metric.
- State what would weaken both the adverse-mechanism hypothesis and its proposed
  remedy. Specify exposure, intervention, comparator and meaningful effect before
  evaluating results; successful unchanged practice can weaken a claimed need to
  rebalance. Do not redefine failed interventions retrospectively to protect them.
- Assess useful outcomes for users, sustainable team capability and full lifecycle
  economics. Code volume, release counts or local savings alone do not establish
  user benefit, competitive advantage or ROI; state the proposed link and measure
  it where possible.

Evaluate support at the level of the scoped hypothesis. Independent, relevant
evidence families with different sources of bias (a macro/micro pair is one
example) can triangulate it when their outcomes and mechanisms fit; two citations
alone cannot. From 2026-12-14 a new or changed matrix uses
[derived verdicts](governance/hypothesis-evaluation.md#derived-verdicts) (#181,
E1–E8): the verdict follows from the rows, triangulation needs two families of
at least `Moderate` strength with different designs, a recorded disconfirmation
search and certainty at least `Moderate`, and the hypothesis is pre-registered.
Row strength is rated blind by two raters (E6), and a brief's quotes and numbers
are checked by code against the original's text when it is available (E7). Record study quality, dependence, uncertainty,
counterevidence, alternatives and the reason for the verdict. A single rigorous
study can establish its bounded finding. Hypothesis verdicts remain separate
from claim classes, source states and independent-review outcomes; they never
promote a source to `Verified`. Existing Flow A–E routing and approval gates apply.

### Competing explanations and diagnostic evidence

For a new or materially revised SDLC hypothesis, improvement claim, proposed
control or relevant source assessment/search, compare the thesis with the strongest
applicable [competing explanations](report/appendices/mechanism-hypotheses.md#competing-explanations).
Use the [comparison method](governance/hypothesis-evaluation.md#compare-explanations)
and [record shape](governance/templates.md#source-hypothesis-comparison) inside the
existing register, brief or owning review record. Screen each source in the
selected scope for relevance; assess applicable rivals and explain material
non-applicability rather than forcing a judgment for every family.

- Specify the scoped proposition, population, exposure/intervention, comparator,
  horizon, predicted observations and observations that could weaken each account.
  State which explanations compete for the same result and which can coexist or
  concern different links. Keep local acceleration, capacity mismatch, persistence,
  downstream harm, net value and incremental remedy value distinct.
- Compare the source's observed direction, magnitude, scope and uncertainty with
  the relevant predictions. Explain what it supports, weakens, contradicts within
  scope or cannot distinguish, separating missing measurement, imprecision and
  irrelevance. Compatibility with several explanations can still favor one when
  the observed pattern is more specifically predicted there; justify that judgment
  without inventing probabilities or likelihood ratios. A shared compatible result
  alone does not establish relative support.
- Preserve design, selection, confounding and evidence-family dependence limits.
  Nonsignificance alone is not equivalence. Distinguish an absent trigger from an
  observed trigger with an absent endpoint; specify a meaningful margin and horizon
  before testing rather than redefining them to protect a favored account.
- Retain complete node outcomes, including Review quality and competent ownership.
  Judge net value and a specified remedy's incremental value separately; a benefit
  does not erase an adverse endpoint or conceal a critical-outcome loss.
- Use source review and integration audit to check the comparison against original
  results and every material use. In Flow E, seek evidence favorable to the strongest
  rivals and against proposed remedies, record the discriminating question and
  bounded search scope, and keep candidate judgments provisional. Independent review
  challenges omitted rivals and unsupported discrimination as well as source use.

These evidence-to-hypothesis relationships are not new source states, claim classes,
hypothesis verdicts or review outcomes. Method adoption alone neither reassesses
existing evidence nor promotes or resets its status. Record the owner of any
pending application; actual source or material use changes retain their existing
Flow A–D triggers. This comparison extends existing procedures without creating
another registry, source Flow, approval layer or requirement for a favorable result.

## Canonical source state model

Every source has separate `Evidence review` and `Integration audit` states. Allowed statuses, transitions, reset behavior, and `Last verified` rules are defined once in the mandatory [`status-model.md`](governance/status-model.md).

In summary, full processing requires `Evidence review = Reviewed brief` and `Integration audit = Verified`. `Last verified` contains a date only when integration is `Verified`; otherwise it is `—`. `Verified` is prohibited unless every correction is merged, every completion gate passes, and independent review is `Confirmed`. The final `Verified` transition and its date may be made inside the content PR when the reviewed head tree becomes the merge tree; the [same-PR final verification rule](governance/status-model.md#same-pr-final-verification) defines this, its post-merge check and its limits. A brief, citation, corrected paragraph, completed or merged PR, or plausible result cannot establish verification by inference.

Every reviewed evidence brief must begin with canonical TOML front matter declaring its Source IDs, evidence-review state, integration-audit state, `Last verified`, independent-review outcome, and machine-readable `Current use` paths, plus the `verification_id` of its latest verification event when `Verified`. The registry and brief state must remain synchronized. `Verified` front matter requires `Evidence review = Reviewed brief`, `independent_review = Confirmed`, and a valid verification date; every non-`Verified` brief must use `Last verified = —`. Machine-readable `Current use` paths must exist in the repository and must be enclosed in backticks in `evidence/SOURCES.md`.

A changed source identity requires `Needs re-review`, `Needs re-verification`, and `Last verified = —`. A changed verified integration surface—including an added or removed machine-readable `Current use` path or a changed reviewed-brief link—requires `Integration audit = Needs re-verification` and `Last verified = —` before the changed state may be accepted, unless the same change completes a new verification under the same-PR rule. **Verification events (#163, M1).** A verification event is a new `Verified` state, a changed `Last verified` date, or a changed integration surface on a source that stays `Verified`. The date records when the verification happened; it is not a version number, so two verifications may carry the same date. A `Verified` date may not move to an earlier date. What identifies a verification is the brief's `verification_id` front matter field: every verification event sets a `verification_id` that differs from the one at the base, preferably the file stem of the review record that confirms it (for example `issue-163-2026-11-30-review-1`). A non-`Verified` brief carries no `verification_id`. Existing `Verified` briefs without one stay valid until their next verification event. Every verification event also needs a work record with `independent_review = "Confirmed"` and falls under the post-merge tree check. **Non-resetting paths (#163, M2).** Paths listed in `registry.non_resetting_current_use` of `governance/repository-contract.toml`, today only the hypothesis register `report/appendices/mechanism-hypotheses.md`, are still recorded in `Current use` but are not part of the integration surface: adding or removing one does not reset a `Verified` source. The owning research cluster's independent review checks the evidence-matrix rows and verdict text that use the source there.

## Flow selection table

Select exactly one primary flow before editing. Cross-cutting governance work follows the [governance change procedure](#governance-change-procedure), not an invented source flow.

| Flow | Trigger | Evidence review? | Integration audit? | Independent review? | Human discussion potentially required? | Mandatory playbooks | Completion status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **A — Add source** | Evidence object is not registered | Yes | Yes, repository-wide | Yes | Yes | [status](governance/status-model.md), [evidence review](governance/evidence-review.md), [integration audit](governance/integration-audit.md), [independent review](governance/independent-review.md), [templates](governance/templates.md) | `Reviewed brief` + `Verified`, only after corrections are merged and review is `Confirmed` |
| **B — Legacy source** | Registered/cited source lacks a current reviewed brief or completed audit | If no current reviewed brief | Yes, every use | Yes | Yes | [status](governance/status-model.md), [evidence review](governance/evidence-review.md) when required, [integration audit](governance/integration-audit.md), [independent review](governance/independent-review.md), [templates](governance/templates.md) | `Reviewed brief` + `Verified`, only after corrections are merged and confirmed |
| **C — Changed source** | Source changes, is corrected, retracted, superseded, or becomes peer reviewed | Re-review | Re-verification, complete audit | Yes | Yes | [status](governance/status-model.md), [evidence review](governance/evidence-review.md), [integration audit](governance/integration-audit.md), [independent review](governance/independent-review.md), [templates](governance/templates.md) | Restore `Reviewed brief` + `Verified` only after the new version is fully processed and confirmed |
| **D — Changed repository use** | Source unchanged, but a relying claim, summary, calculation, diagram, map, or protocol changes materially | No, unless brief is inadequate | Re-verification of affected source | Yes | Yes | [status](governance/status-model.md), [integration audit](governance/integration-audit.md), [independent review](governance/independent-review.md), [templates](governance/templates.md) | Restore `Verified` only after changed repository state is checked, merged, and confirmed; a cluster or edition issue may reset once at its start and verify once at its end |
| **E — Discover evidence** | Defined claim, gap, uncertainty, contradiction, replication, landscape, or freshness search | No; accepted items route onward | No; accepted items route onward | Yes, Independent Search Review | Yes, if disagreement/unavailable or later substance | [discovery](governance/evidence-discovery.md), [independent review](governance/independent-review.md), [templates](governance/templates.md) | Complete only when the full discovery checklist passes and Independent Search Review is `Confirmed` |

### Short flow rules

- **Flow A:** Register and classify before review. Initialize the states exactly as required by the status model; then complete evidence review, repository-wide audit, synchronization, and independent review.
- **Flow B:** Confirm/correct identity, class, canonical link, publication status, and proposed `Current use`; never create a duplicate entry. Review the evidence if needed, audit every use, correct all implications, synchronize, and obtain confirmation.
- **Flow C:** Immediately reset both dimensions and `Last verified`, preserve version history, then rerun complete evidence review and integration audit. Do not restore final states early.
- **Flow D:** Keep `Reviewed brief` unless inadequate; reset integration and `Last verified`, audit the affected source against changed repository state, and restore `Verified` only after merge and confirmation. A research cluster or edition issue may reset a source once at its start and verify it once at its end, instead of once per chapter; see the [status model](governance/status-model.md#flow-d--changed-repository-content).
- **Flow E:** Discovery is not acceptance. It must not directly change report claims, protocols, source statuses, confidence classifications, or maps. Every accepted new object routes to Flow A; every changed, corrected, peer-reviewed, retracted, or superseding registered object routes to Flow C. Notes, abstracts, summaries, and Candidate Register entries cannot substitute for registration, review, a brief, audit, or verification.

## Issue intake and task lifecycle

Use an issue for every substantive source/research input, publication, repository
management or tooling task. Reuse contributor input issues and preserve their
original message. A strictly mechanical fix may use a stated PR exception.

Before implementation, record original intent/trigger, owning paths and Source IDs,
scope/exclusions/dependencies, observable acceptance and required decisions.
Give acceptance checks stable IDs. At handoff, review and closure, map each ID to
the check, result and exact inspected source/run; keep partial, stale, unavailable
or pending checks open. Update issue checkboxes to match actual whole criteria.
Link implementation commits with `Refs #N` and refresh evidence after source changes.
Append dated scope changes; never rewrite the initial goal to fit the result.
The [issue-workflow playbook](governance/issue-workflow.md) implements this rule.

### One issue, then a plan and approval checkpoint

The live [master plan (#143)](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143)
owns the current sequence, dependencies and next proposed issue. It succeeded
[#84](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/84), which remains the historical record, on 2026-11-28. Dated audits and
memory link to it; do not maintain a competing live plan. A successor plan needs
an explicit maintainer decision and a link from the previous owner.

1. Select one issue with explicit maintainer approval of its scope and acceptance.
   Work it through implementation, corrections, independent review, required checks,
   merge to `main` and verification of the accepted default-branch state.
2. Finish that issue's acceptance and completion records. One issue may require
   multiple PRs, including final source verification; do not start another issue
   merely because its first PR merged.
3. Reread the live master plan after completion. Record what the result changed
   about the thesis, process, dependencies or order; update the plan if needed,
   preserving dated decisions and original intent. Record a reasoned no-change
   result when the sequence still fits.
4. Show the maintainer the current plan, completed result, next proposed issue,
   concrete scope/acceptance, dependencies and material open decisions.
5. Wait for explicit approval of that next issue before beginning its substantive
   work. A queued issue, earlier roadmap approval, silence or green CI is not this
   approval. Planning and presenting the next task are part of the current handoff.

Do not ask again for routine implementation, correction, review, verification or
merge already authorized within the active issue. A materially different treatment
still uses the substantive-change gate. If blocked, record the blocker and proposed
replan, then obtain the maintainer's decision before switching issues. Read-only
planning and independent review may run in parallel inside the active scope;
parallel implementation of separate issues requires an explicit exception.

The issue records intent; PRs and commits implement it. When asked to create an
issue, clarify a materially unclear outcome, reason, boundary or acceptance with
focused maintainer questions before treating it as agreed or starting dependent
implementation. Preserve the original request, mark open questions and provisional
assumptions, and continue independent preparation where useful. Do not repeat
questions about decisions or routine work already authorized. Check execution
against the issue before editing, during PR review and before closure; correct
divergence or record the maintainer's dated intent change and remaining acceptance.

For research/source input, first inspect the original version and all relevant
existing evidence and uses, then submit a methods/limitations/contradictions,
affected-claim/map/protocol and proposed-treatment report for maintainer review
before substantive integration. Existing explicit approval of the exact treatment
may be cited; silence is not approval. Then use the applicable Flow A–E.

Link implementation PRs and independently review under the existing gates. Add
completion comments to both PR and issue with merged state, acceptance evidence,
original intent versus outcome, decisions/deviations and surviving work. Close as
completed only after the accepted result is merged, checked and all applicable
reviews/decisions are satisfied. An explicit reject/defer/supersede/duplicate
decision must preserve a reason and surviving links; it is not implementation
completion. Avoid automatic closing keywords while any acceptance remains.

Issue status does not set Evidence review, Integration audit or Last verified.
The registry and source flows remain canonical. Cross-repository work follows
[the owner map](governance/repository-map.md) and each sibling's own instructions.

### Within-issue checkpoints and end-of-session reporting

The **selected issue** remains the execution boundary until its whole acceptance
is completed on actual `main`. Keep a single, inspectable **within-issue task
plan**: the full list of completed, in-progress, blocked and queued subtasks,
their dependency/priority order and observable completion conditions. The issue
is the owner of this execution list; [master plan #143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143)
is the sole owner of the **cross-issue** order. Neither PR comments nor memory
replace these owners. These status words are reporting descriptions, not new
source states, issue lifecycle states, or approval gates.

After **each meaningful subtask** and before **each deliberate session end,
pause or chat/context handoff**:

1. **Return to the live owning issue.** Compare its original intent, complete
   acceptance checklist and linked PRs with actual changes, independent-review
   outcomes, relevant CI and the default-branch state. Append a dated progress
   checkpoint or update the issue's dated status section: what is done, partial,
   blocked or not verified, with exact evidence links. Tick an AC only when its
   full pass condition holds; retain original intent and prior decisions.
2. **Refresh the entire within-issue plan.** Keep every subtask visible with
   status, priority, dependencies and the intended order. Identify exactly one
   **next actionable step within the same issue**, including its expected result.
   Remove stale instructions from the active next-step position, not from
   historical records. Do not jump to a different issue because one PR or
   partial task is finished.
3. **Correct the plan proportionately.** Record a reason for routine sequencing
   changes that stay inside the approved scope. **Ask the maintainer before**
   a material change to scope, outcome, acceptance, dependencies or priority
   commitments, or before switching the active issue. Do not ask again about
   routine corrections, reviews, checks or merges already authorized.
4. **End each work session with a user-facing status report:** active issue
   link; what was completed and actual PR/review/CI/`main` status; AC progress,
   blockers and unverified work; the single next subtask; the **full
   status-and-priority-ordered subtask list within that issue**; and what
   remains before the issue can close. Separately show the **current overall
   issue sequence and priorities from #143**, without inventing a competing
   master plan. Once the issue is truly complete, use the existing
   next-issue approval checkpoint instead of inventing another task inside it.

Keep each checkpoint to about 300 words or fewer. Put detail in a dated
`governance/reviews/` artifact and link it. The live master plan stays within two
screens; move dated history and detail to linked records without deleting them.

Unexpected chat loss may prevent a closing checkpoint. At resumption, reconstruct
it from live issue/PR/default-branch evidence and report the last verified point
and remaining steps before continuing. Never claim a review, test, merge or
acceptance not actually observed. A reporting checkpoint does not certify
completion or change the existing gates.

## Repository Intelligence navigation

After mandatory instruction/source bootstrap, a verified
[local RI projection](governance/repository-intelligence.md) may help locate
owners, glossary terms, source IDs and instruction scopes. Read the complete
relevant inventories and owning sources. Missing, stale, ambiguous or untranslated
lookup requires direct repository search. A lexical match is a candidate, not
evidence or an authority decision; registry statuses are reproduced verbatim.
Live PR/review/check state is fetched separately. The adapter's capabilities are
bounded; it does not implement UA's full graph or trusted candidate comparison.
After represented inputs change, rebuild and verify RI. For RI/flow changes run
its behavioral tests and inspect the advisory validation routes against the real
CI workflow. Inventory and task context suggest reading/checks; they do not execute
them or certify acceptance. Known owners should be read directly.

At meaningful handoff update [governance/memory.md](governance/memory.md) with the
date/ref, owning issues/PR, decisions, evidence and next actions; keep its five
sections within 120 lines. Detailed analysis stays in the owning issue/PR's dated
`governance/reviews/` artifact. Do not duplicate history in agent instructions or
store secrets/private correspondence. Rebuild RI after handoff changes.

## Required playbooks by flow

Playbooks are normative procedural extensions of this file when listed as mandatory in the flow table or by a cross-cutting requirement:

- [`governance/evidence-review.md`](governance/evidence-review.md) — registration, acquisition, source assessment, brief, and evidence-review completion.
- [`governance/integration-audit.md`](governance/integration-audit.md) — repository-wide trace, numeric/argument checks, correction handling, and synchronization.
- [`governance/evidence-discovery.md`](governance/evidence-discovery.md) — complete Flow E search, screening, Candidate Register, routing, and Independent Search Review method.
- [`governance/independent-review.md`](governance/independent-review.md) — reviewer independence, materials, outcomes, correction loop, escalation, and relationship to verification.
- [`governance/content-synchronization.md`](governance/content-synchronization.md) — mandatory affected-surface assessment and changelog decision for substantive repository changes.
- [`governance/pr-process-and-synchronization.md`](governance/pr-process-and-synchronization.md) — mandatory PR record, changed-path classification, synchronization declaration, changelog decision, and Repository Gate procedure for every governed pull request.
- [`governance/status-model.md`](governance/status-model.md) — the only definitions of allowed source states and transition rules.
- [`governance/templates.md`](governance/templates.md) — mandatory record shapes when the applicable procedure requires them.
- [`governance/hypothesis-evaluation.md`](governance/hypothesis-evaluation.md) — complete node outcomes, symmetric hypothesis testing and claim-level evidence assessment when SDLC hypotheses, improvement claims or controls are introduced or materially revised; used within the existing flows.

## Synchronization requirements

After approved corrections, synchronize the evidence brief, actual `Current use` in `evidence/SOURCES.md`, the relevant evidence-directory index, `REFERENCES.md`, README claims/tables/diagrams and other maps, report usage, protocol implications, links, superseded-version history, and removed claims. These artifacts must reflect actual repository state and must not silently drift or strengthen claims.

When a substantive change alters the content model, artifact relationships, claim boundaries, or canonical terminology, synchronize `DOCTRINE.md` and `GLOSSARY.md` as applicable. Do not update either document merely to restate a one-off wording choice.

Every substantive repository change must complete the [Content synchronization assessment](governance/content-synchronization.md). Inspect all reasonably affected surfaces, update only applicable artifacts, record non-applicable surfaces with reasons, and record exactly one changelog decision: `Updated` or `Not required — <specific reason>`. Do not update artifacts merely for symmetry.

## Completion and verification gates

Every completed Flow A–E and every substantive repository change requires review by a second agent or reviewer who did not produce the work, using [`independent-review.md`](governance/independent-review.md). Allowed outcomes are `Confirmed`, `Corrections required`, `Unresolved disagreement`, and `Review unavailable`.

- `Corrections required` returns work to the applicable flow and requires repeated independent review after correction. After two `Corrections required` outcomes on the same change, the maintainer decides how to proceed; review scope, order and the per-cluster model-diversity check are set in [`independent-review.md`](governance/independent-review.md#review-scope-and-order).
- `Unresolved disagreement` and `Review unavailable` require human escalation; neither equals `Confirmed`.
- `Integration audit = Verified` is forbidden unless the independent-review outcome is `Confirmed`.
- When unresolved integration problems remain, use `Integration audit = Corrections required` and `Last verified = —`.
- A merged PR alone does not establish review, integration verification, or Flow completion.

**Edition criterion.** Every load-bearing claim in a released edition maps to a hypothesis verdict of at least `Provisional support`, or is explicitly labelled open. The verdict of an [occurrence part](governance/hypothesis-evaluation.md#occurrence-parts) is not a hypothesis verdict for this criterion: it passes a claim only when the claim is itself the occurrence proposition, with its measure and settings. The [edition release check](governance/content-synchronization.md#edition-release-check) defines the mapping and its record.

A source may be marked `Verified` only after every item in the [integration-audit completion checklist](governance/integration-audit.md#completion-checklist) and [independent-review gate](governance/independent-review.md#relationship-to-verification) passes, all corrections are merged, the brief and registry match, and no unresolved correction or human decision remains. Final verification status must reflect the completed, independently confirmed default-branch state. Under the [same-PR rule](governance/status-model.md#same-pr-final-verification), the confirmed head whose tree becomes the merge tree is that state. A failed post-merge tree check, or a merge that the check cannot compare, means the transition does not stand; a passing check establishes nothing more.

## PR and implementation rules

- Implement approved substantive work in a reviewable PR and preserve its trigger, alternatives, human decision, implementation, and independent-review outcome.
- Every governed pull request must use the human-readable `.github/pull_request_template.md` and add exactly one new machine-readable `governance/work-records/*.toml` record.
- The work record must declare the applicable flow or approved procedure, human-decision reference, independent-review outcome, changelog decision, and all synchronization surfaces required by the trusted changed-path classifier. The PR body remains the human-readable review surface; the work record is only the machine-readable declaration.
- The trusted `Repository Gate` checks changed-path classification, required synchronization surfaces, the changelog decision, the work-record shape, protected deletions or renames, and, for a PR that introduces a `Verified` transition (a [verification event](#canonical-source-state-model)), that its work record says `independent_review = "Confirmed"`. After the bootstrap workflow is merged to the default branch, branch rules must require the status check named `Repository Gate`.
- A passing Repository Gate does not establish maintainer approval, evidence review, integration verification, independent confirmation, completion, or readiness for merge.
- For substantial source work, prefer separate PRs for registration/brief, integration/corrections, separately approved README or protocol changes, and independent-review corrections.
- Set `Integration audit = Verified` either in the content PR under the [same-PR final verification rule](governance/status-model.md#same-pr-final-verification), or in a separate final verification PR after the default branch reflects the completed and independently confirmed state. Use the separate PR when the merge will not be a merge commit of the reviewed head.
- The post-merge tree check applies to every merge commit that introduces a `Verified` transition, including a separate final verification PR, so that PR must also be up to date with `main`. When the check fails, or a same-PR `Verified` transition arrives in a one-parent commit, the next PR must revert each affected source to `Needs re-verification` and `Last verified = —`.
- Use the [PR completion summary](governance/templates.md#pr-completion-summary). A PR must disclose unresolved decisions and independent review status; it must not be described as complete or ready for merge when review is not `Confirmed`.
- **Record-only merges (#181).** A PR whose changes are limited to new review
  records under `governance/reviews/`, its work record, `CHANGELOG.md` and
  `governance/memory.md` entries that record those reviews or that handoff state,
  and regenerated Repository Intelligence, and which changes no claim, source
  state, verdict, matrix row or rule, may be merged by GitHub auto-merge once
  `Repository Gate` and `Main health` pass and its work record says
  `independent_review = "Confirmed"`. A PR that changes any other path, including
  any file under `report/`, `protocols/` or `evidence/`, any other
  `governance/*.md` file, or any tool, is not record-only. Such a merge does not
  verify, review or confirm anything beyond the records added. Other PRs are
  unaffected.
- Follow `CONTRIBUTING.md` for contributor mechanics. It cannot override this file.

## Escalation and conflict handling

Escalate before finalizing if reviewers disagree; a source is ambiguous, inaccessible, superseded, or inconsistent; claims cannot be confidently traced; evidence suggests a substantive change; a correction would materially weaken, reverse, or remove a major conclusion; a new flow or material instruction appears necessary; independent review has unresolved doubt or is unavailable; or a request/supporting playbook conflicts with this file.

Present the decision, competing interpretations, supporting evidence, and practical consequences. Do not guess, average conclusions, silently select an interpretation, or implement a substantive change before explicit approval. Preserve the stricter current interpretation when ambiguity cannot be resolved without a maintainer decision.

## Governance change procedure

User corrections, execution failures, recurring inconsistencies, missing checks, new artifacts, and repeated clarifications are signals—not permission to edit governance automatically. Classify each signal as exactly one of: execution error; missing step; new recurring pattern; workflow ambiguity; recurring repository inconsistency; new repository artifact or boundary; or one-off preference/scope decision.

Before proposing governance change:

1. Identify the existing flow or gate, compare the failure with its trigger/procedure/completion conditions, and determine whether non-compliance caused the problem.
2. Correct execution errors through the existing flow. Do not add rules merely because one execution was poor.
3. Extend a flow only when its trigger and completion condition remain the same but a necessary step/check is missing; add a flow only for a distinct recurring trigger, procedure, state transition, and completion condition; clarify/restructure only for genuine ambiguity or inconsistency; do not change workflow for one-off preferences.
   When a signal does not justify a workflow change but remains unresolved, record the local scope decision explicitly. Do not silently generalize it into a repository-wide rule.
4. Search for equivalent instructions to avoid duplication or contradiction. Cross-cutting constitutional, approval, escalation, and independent-review controls remain outside source-specific flows.
5. Present a proposal under the [human approval gate](#human-approval-and-substantive-change-gate), including the signal classification, existing boundary, adequacy analysis, whether the proposal extends/adds/removes/clarifies, migration/synchronization work, and alternatives.
6. Obtain explicit maintainer approval before editing `AGENTS.md`. Approval must clearly distinguish the accepted direction from rejected alternatives.
7. After approval, update `AGENTS.md` in a reviewable PR, update supporting entry points only after the canonical rule exists, avoid unrelated cleanup, and independently review implementation against the approved proposal and Constitution.
8. Do not treat the new workflow as canonical until merged. If implementation exposes a materially different decision, stop and return to the maintainer.

No supporting playbook may independently change governance behavior. Any playbook change that would alter an obligation, gate, status, transition, completion condition, or contributor duty requires prior discussion, explicit maintainer approval, corresponding canonical `AGENTS.md` treatment where necessary, a reviewable PR, and independent review.
