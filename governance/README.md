# Governance playbooks

[`AGENTS.md`](../AGENTS.md) is the canonical operating specification and has precedence over every file in this directory. Read `AGENTS.md` in full before any repository work. These playbooks are mandatory procedural extensions when the selected flow requires them; they cannot override `AGENTS.md`. Resolve conflicts in favor of `AGENTS.md` and escalate unresolved ambiguity.

The repository also maintains four cross-cutting content references:

- [`DOCTRINE.md`](../DOCTRINE.md) defines research philosophy, evidence and interpretation principles, protocol principles, claim boundaries, and artifact principles.
- [`SCOPE.md`](../SCOPE.md) expands the repository's in-scope, out-of-scope, and adjacent-topic boundaries.
- [`ARTIFACT_MODEL.md`](../ARTIFACT_MODEL.md) expands the reader-facing map of repository artifacts and relationships.
- [`GLOSSARY.md`](../GLOSSARY.md) defines canonical repository vocabulary.

These documents do not create a workflow, source status, verification outcome, contributor obligation, or exception to `AGENTS.md`. Doctrine remains the canonical content authority for artifact and interpretation principles; Scope and Artifact Model are dedicated supporting references. When terminology is ambiguous, use the Glossary unless an original source explicitly uses the term differently.

After selecting a flow under `AGENTS.md`, read only its required playbooks plus the repository materials required by the start-of-work gate. For every substantive repository change, also use the [content synchronization](content-synchronization.md) playbook to assess affected surfaces and make an explicit changelog decision. Every governed pull request must also follow the [PR process and synchronization](pr-process-and-synchronization.md) playbook.

## Agent harness

Agent roles (`.claude/agents/`), skills (`.claude/skills/`), the hypothesis pipeline (`research/workflow.yaml`), models per role (`research/models.yaml`) and the Claude Code entry point (`CLAUDE.md`) apply `AGENTS.md` *Agent roles and harness* ([#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)). Like these playbooks, they cannot create or override a workflow, source state, gate or obligation. [`.claude/README.md`](../.claude/README.md) describes roles, skills, the pipeline and the orchestration with diagrams. `tests/test_agent_harness.py` keeps roles, models, skills and the pipeline in step.

## Executable repository contract

[`repository-contract.toml`](repository-contract.toml) is a machine-readable projection of selected structural invariants already defined by `AGENTS.md` and the governance playbooks. It cannot create or override policy, source states, gates, contributor obligations, review outcomes, or exceptions.

The Python 3.11+ standard-library validator under [`tools/repository_validator/`](../tools/repository_validator/) checks:

- required files and required active Markdown headings;
- exact Evidence review and Integration audit enums across supported Markdown list markers, with exactly one active canonical heading for each status dimension;
- every configured Source Registry section and its table schema, including the zero-row dataset section, while allowing ordinary explanatory prose around the table;
- Source ID uniqueness, ASCII format, class placement, and `DS-YYYY-NN` dataset IDs;
- `Last verified` ASCII-date invariants;
- local evidence-brief links for sources marked `Reviewed brief`, including the configured evidence class, exclusion of class-index `README.md` files, non-empty active content, and the exact Source ID; and
- every [evidence matrix](hypothesis-evaluation.md#evidence-matrix) present in a hypothesis card: registered Source IDs, no repeated Source ID, allowed values, one matrix per hypothesis or verdict part, and the two-family rule for `Plausible — triangulated`; and no paragraph, list item or table row in a card that names `Plausible — triangulated` (em dash, en dash or hyphen) for a hypothesis ID without such a matrix for that ID. A card is a section whose heading names a hypothesis ID in the register's forms (`H0`, `H1`–`H5`, `H0-A`, `COD-1`, `ALT-6a`, which belongs to the `ALT-6` card); evidence entries such as `E-NBER` are not cards; matrix labels use the same forms. Limits, pinned by a test: a negated mention in a card also fails; text under a heading without a hypothesis ID, including a sub-heading inside a card, is not checked; other wordings are not detected; a colon ends a sentence, so an ID-first clause after a colon is attributed to every ID in the paragraph (fails closed); an ID named only for contrast in the verdict sentence takes the mention; the validator does not compare with the base, so whether a verdict was assigned or changed without a matrix is checked in review.

Fenced code, multiline HTML comments, and indented code are treated as inactive Markdown and cannot satisfy required headings, status enums, Source Registry tables, or evidence-brief identity checks.

Run it from the repository root:

```bash
python3 -m tools.repository_validator
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

The [`Main health`](../.github/workflows/main-health.yml) workflow runs these checks on pull requests, pushes to `main`, and manual dispatch. In this baseline phase it is diagnostic and non-blocking: it is not a required status check and does not establish governance completion, independent review, or source verification.

On a pull request, Main health executes the validator version proposed by that pull request. It is therefore a validator self-test, not tamper-resistant enforcement. On `main`, it checks the merged canonical version. On push to `main`, it also runs the post-merge tree check for [same-PR final verification](status-model.md#same-pr-final-verification). The trusted [`Repository Gate`](../.github/workflows/repository-gate.yml) uses the base-branch implementation and synchronization matrix to enforce the governed PR record, changed-path classification, changelog decision, required synchronization surfaces, protected deletion rules, and `independent_review = "Confirmed"` in the work record of any PR that introduces a `Verified` transition.

| Flow | Required playbooks |
| --- | --- |
| A — Add source | [status model](status-model.md), [evidence review](evidence-review.md), [integration audit](integration-audit.md), [independent review](independent-review.md), [templates](templates.md), [PR process](pr-process-and-synchronization.md) |
| B — Legacy source | [status model](status-model.md), [evidence review](evidence-review.md) when needed, [integration audit](integration-audit.md), [independent review](independent-review.md), [templates](templates.md), [PR process](pr-process-and-synchronization.md) |
| C — Changed source | [status model](status-model.md), [evidence review](evidence-review.md), [integration audit](integration-audit.md), [independent review](independent-review.md), [templates](templates.md), [PR process](pr-process-and-synchronization.md) |
| D — Changed repository use | [status model](status-model.md), [integration audit](integration-audit.md), [independent review](independent-review.md), [templates](templates.md), [PR process](pr-process-and-synchronization.md) |
| E — Evidence discovery | [evidence discovery](evidence-discovery.md), [independent review](independent-review.md), [templates](templates.md), [PR process](pr-process-and-synchronization.md) |

## Task intake and navigation

- [Live master plan #143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143)
  (successor to [#84](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/84), now historical):
  current sequence and dependencies; after each completed issue, reread/revise it,
  show one next issue/scope and obtain approval before starting that issue.
- [Issue workflow](issue-workflow.md): durable intent, input-impact report,
  maintainer review, linked PR and issue completion/closure under AGENTS.
- [Backlog audit](issue-backlog-audit.md): dated open-PR and unresolved-work snapshot.
- [Repository map](repository-map.md): UA/Subprime/personal owners and migration dependencies.
- [Repository Intelligence](repository-intelligence.md): verified local navigation subset.
- [Dated handoff](memory.md): active owners and evidence pointers; revalidate live state.
- [2026-10-20 evidence and tone audit](reviews/issue-53-2026-10-20-evidence-audit.md):
  issue #53's dated findings, source-placement decisions and remediation plan;
  not a replacement for canonical source states.

- [2026-10-23 bounded evidence search](reviews/issue-111-2026-10-23-search.md):
  issue #111 search record and provisional routes; the correction record carries the current independent-review outcome.

## Navigation

- [Hypothesis evaluation](hypothesis-evaluation.md): full SDLC-node function/outcome
  assessment, Review ownership, symmetric tests, [comparison of explanations](hypothesis-evaluation.md#compare-explanations)
  and scoped evidence verdicts within the existing flows;
  [node record](templates.md#sdlc-node-assessment) and
  [source comparison record](templates.md#source-hypothesis-comparison).
- [Evidence review](evidence-review.md): registration, source acquisition and assessment, evidence brief, and completion.
- [Integration audit](integration-audit.md): repository-wide use search, trace, numeric and argument checks, corrections, synchronization, and verification completion.
- [Evidence discovery](evidence-discovery.md): complete Flow E methodology and Independent Search Review.
- [Independent review](independent-review.md): reviewer independence, allowed outcomes, correction loop, escalation, and verification gate.
- [Content synchronization](content-synchronization.md): affected-surface assessment, explicit non-applicability, and changelog decision for substantive changes.
- [PR process and synchronization](pr-process-and-synchronization.md): human-readable PR record, machine-readable work record, path classification, changelog decision, protected deletions, and trusted Repository Gate.
- [Status model](status-model.md): allowed states, transitions, resets, `Last verified`, same-PR final verification and per-cluster Flow D.
- [Templates](templates.md): mandatory records used by the applicable procedures.
- [Executable repository contract](repository-contract.toml): machine-readable structural invariants consumed by the repository validator.

- [Issue #100 source and integration audit](reviews/issue-100-2026-10-24-integration.md) — approved documentary addition; live acceptance remains in its issue/PR.
