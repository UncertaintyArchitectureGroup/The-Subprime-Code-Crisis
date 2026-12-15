# Issue #181 — harness files PR, independent review 1

- Date: 2026-12-14
- Change reviewed: branch `issue-181-harness-files`, head `901daea`, base branch `issue-181-harness-rules`
- Author: Claude Opus 5.5 (`claude-opus-5-5`)
- Independent reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), clean subagent session, no access to the author's notes
- Checks run by the reviewer: unit tests (234, OK), validator, evidence-state check, RI verify, Repository Gate — passed; upstream `thinking-pre-mortem` fetched at the pinned commit to confirm adaptation and license
- Outcome: **Corrections required**

| # | Severity | Finding | Correction |
| --- | --- | --- | --- |
| 1 | Material | The `preregister` stage and skill made pre-registration a required record with a gate and `post hoc` marking (E5, phase 2). | Stage and skill reworded as a working aid that restates `hypothesis-evaluation.md`; no gate; E5 named as not yet canonical. |
| 2 | Material | The `red-team` stage had a required record and gate that `AGENTS.md` does not create. | Stage advisory, no gate, optional record. |
| 3 | Material | A verbatim quote per finding was required (E7, phase 3). | Locator as the playbooks require; quote recommended, required only once E7 merges. |
| 4 | Material | Numeric search minimums (12 months, two contrary queries, two more queries, two copies) not in `evidence-discovery.md`. | Marked suggested practice; the playbook and frozen strategy govern. |
| 5 | Material | Read-first lists missed items required by role-scoped reading (DOCTRINE, GLOSSARY, registry and briefs, citing files, CONTRIBUTING); decision-digest had none. | One reading-minimum paragraph in every role file; scout and falsifier state that their work changes no source use. |
| 6 | Non-material | Numeric ranges in competing-hypotheses and red-team read as thresholds. | Reworded as guidance. |
| 7 | Non-material | models.yaml note implied the falsifier must differ from the scout. | "Default only; no rule requires it." |
| 8 | Non-material | License fence on the same line as text in SOURCES.md. | Newline added. |
| 9 | Non-material | Test did not pin the checking roles or the reading minimum. | Tests added for both. |

The author also softened the steward's "do not stack PRs" line to guidance, since it read as a new obligation.

## Repeat review (delta)

- Date: 2026-12-14
- Change reviewed: `901daea..b693127`
- Independent reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), new clean subagent session, no access to the author's notes
- Checks: unit tests (236, OK), validator, evidence-state check, RI verify, Repository Gate — passed
- Outcome: **Confirmed**

Findings 1–9 fixed; no new gate, threshold or required artifact found. Two non-material observations were applied afterwards as wording only, not reviewed again: N1, pre-mortem "top 3-5" became "the few causes that bind to this card (guidance)"; N2, the scout and falsifier refer to "any pre-registration notes" instead of a pre-registration record.

## Addition: harness overview page (2026-12-15)

- Maintainer request (2026-12-15): describe how the agents work, with Markdown diagrams covering the agents, skills per agent (including suitable open-source skills), the workflow and the orchestration.
- Change reviewed: `50468ba..a3a8ce7`, which adds `.claude/README.md`, links to it, a CHANGELOG bullet and a test.
- Independent reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), new clean subagent session.
- Outcome: **Corrections required**. There were 6 material findings:
  - derived verdicts from #184 were presented as current;
  - the record-only merge rule was misstated;
  - a license rule was invented;
  - the adoption steps were presented as the existing procedure;
  - the "Never" column did not match the role files;
  - a `par` block was missing its `and`.
  
  There were also 6 non-material findings. All are fixed in `31ed050`.
- Repeat review (new clean session, `a3a8ce7..31ed050`): **Confirmed**. One optional note: the red-team cell holds an output requirement, not a prohibition. It is accepted as is.

## Alignment with derived verdicts after #184 merged (2026-12-15)

- Change reviewed: `d8c8f7b^1..d8c8f7b`, the non-merge edits to `research/workflow.yaml`, `.claude/` and CHANGELOG. They make the harness point to E1–E5 and E8 as canonical.
- Independent reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), clean subagent session.
- Outcome: **Corrections required**.
- Material finding: the pre-registration skill required a `governance/reviews/` file for every changed matrix. The canonical rule covers assessed derived matrices only and allows `retrospective`.
- Non-material findings:
  - the record lines were stated as always required;
  - the workflow output omitted `retrospective`;
  - the E4 threshold applies only above `Provisional support`;
  - the skill's record shape differed from the template.
- All findings are fixed in the next commit and were not reviewed again.
- Codex reviewed `744db65` on the PR and raised two findings:
  - the steward's hard rule named Flow A only, but a legacy source completes Flow B;
  - the preregister stage required pre-registration for unassessed `Open` matrices.
  Both are fixed in the next commit (the applicable flow A, B or C; assessed derived matrices only) and were not reviewed again.
