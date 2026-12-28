# Issue #242, Phase A: the `system-analyst` role — implementation record

Date: 2026-12-28. Author: Claude (`claude-opus-5-6`). Written on the branch of PR #247 (`c9d018f`, then `b605f0b`). After PR #245 and PR #247 merged, `main` `148c3af` was merged in; the base is `main`.

## Human decision

- **Current position:** the whole-system analysis (phase S of #143) had no role and no step. `governance/hypothesis-evaluation.md` said "Each cluster updates the model; the C4 whole-thesis verdict is written against it."
- **Classification:** missing step.
- **Approved on 2026-12-27:** the scope of #242 ([record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/242#issuecomment-8118111439)).
- **Approved on 2026-12-28, 16:28 UTC:** the design with its additions and both exact rule texts, and that the architecture description goes into the document the repository already has ([record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/242#issuecomment-8157043119), with the limit that the answer was one word to a request that asked for this approval).
- **Order:** after PR #245 and PR #247. The maintainer's agreement of 2026-12-28, 15:15 UTC, is the recorded exception that lets this run while #236 is open.
- **Alternatives weighed in the request:** only a first and a final pass; no change.

## What changed

| Path | Change |
| --- | --- |
| `.claude/agents/system-analyst.md` | New role |
| `.claude/skills/control-loop/SKILL.md` | New skill, adapted from two upstream skills |
| `.claude/skills/constraint-first/SKILL.md`, `systems-thinking/SKILL.md` | Additions from two upstream projects, three files |
| `.claude/skills/SOURCES.md` | Paths, commits and licence texts |
| `.claude/agents/hypothesis-steward.md`, `red-team.md` | Border of the system model; the whole model as a target |
| `research/workflow.yaml`, `research/models.yaml` | Step `system-synthesis` under `whole_system`; model `opus` |
| `governance/hypothesis-evaluation.md`, `governance/templates.md` | The two approved texts, word for word |
| `.claude/README.md`, `CLAUDE.md` | The architecture description of both new roles; entry point |
| `tests/test_agent_harness.py`, `tests/test_system_model.py` | Every role has a place in the workflow; the validator accepts the wider link table and still finds a wrong verdict in it |

## Choices made here, not decided by the maintainer

- The list of what may be stale has the form of one line under the model, `- May be stale since the last pass:`. The approved rule says "lists under the model" and gives no form. The line is named in the role files, not in the template.
- A pass has its own PR and an approved scope. This applies the existing issue rules and adds none.
- Skill `constraint-first` lets four answers stand: a stable constraint, demand or intake as the limit, no stable constraint, cannot tell. It leaves out the upstream default that a constraint is usually a policy.
- Skill `control-loop` has a seventh check that the draft in #242 did not have: name the rival before calling a pattern a failed loop. Its sixth check now separates feedforward from a limit on work in progress, which is feedback; the draft called both feedforward (review 1, finding 6).
- Every pass, a partial one too, checks every item on the list of what may be stale. The approved role draft said only that the analyst clears the list; the approved rule says that the next pass does.
- Two outdated statements in `.claude/README.md` are corrected: the pre-registration record was said to wait for E5, and E7 was called pending. Both rules are in `governance/hypothesis-evaluation.md`.
- A re-read request covers anything a conclusion needs and the brief leaves out or in doubt, not only a quantity, and the conclusion stays `inferred` or open until the request is answered. This answers a finding of Codex on PR #248 ([thread](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/248#discussion_r5077873030)): the approved draft named only a quantity. That the analyst does not open originals itself stays as approved. The reading of `AGENTS.md` behind it: "Read the original source whenever accessible" governs establishing what a source reports, which Flows A to D do with their own review; the reading minimum of a role names the evidence brief; and strong claims trace to a reviewed brief. The analyst establishes no source fact.
- `AGENTS.md` is not edited. The role adds no gate, source state, verdict rule or contributor obligation there; the change of who updates the model is in the playbook, where the old sentence was.

## Upstream files

Each adopted file was read in full at the pinned commit; nothing was run. `humanlayer/skills` `design-control-loop/SKILL.md` and its `references/control-loop-taxonomy.md` (its other reference files were not read and nothing is taken from them); `K-Dense-AI/scientific-agents` `control-systems-engineer/SKILL.md`; `tjboudreaux/cc-thinking-skills` `thinking-theory-of-constraints/SKILL.md` and `thinking-systems/SKILL.md`; `BayramAnnakov/systems-thinking-skills` `constraint-finder/SKILL.md`. All four licence files are MIT.

## Limits

- No pass has been run. Whether the role finds anything the cards do not is the question of Phase B (AC-5, AC-7).
- The register's system model is not touched. Its link table keeps the earlier four columns until the first pass, although the template already has eight.
- No system-model row, verdict, certainty, strength, matrix row or source state changes.
- No control-theory source is registered, and *The Goal* (M-1984-01) is `Needs re-review`. The report cannot cite either theory from these skills.
- The diagrams in `.claude/README.md` were rendered with Mermaid 11 and looked at; the tests do not check them.
- PR #245 and PR #247 changed several of the same files. In the merge of `main`, `.claude/README.md` had one conflict (section 5: the paragraph of PR #245 on labelling copies and two sentences of this change; both are kept), and Repository Intelligence was rebuilt. The two approved texts are unchanged by it.
