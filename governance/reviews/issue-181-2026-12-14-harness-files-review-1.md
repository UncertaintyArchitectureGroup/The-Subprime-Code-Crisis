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
