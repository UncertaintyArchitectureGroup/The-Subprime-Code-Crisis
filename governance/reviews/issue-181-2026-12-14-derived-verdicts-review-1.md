# Issue #181 — phase 2 derived verdicts PR, independent review 1

- Date: 2026-12-14
- Change reviewed: branch `issue-181-derived-verdicts`, head `b52be80`, base `3d298f1`
- Author: Claude Opus 5.5 (`claude-opus-5-5`), thread session for #181
- Independent reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), separate clean subagent session, no access to the author's notes
- Flow: approved governance change procedure (#181, phase 2 evidence method)
- Materials checked: the diff, `AGENTS.md`, `governance/hypothesis-evaluation.md`, `governance/templates.md`, `governance/evidence-discovery.md`, `tools/repository_validator/derived_verdict.py`, `tools/repository_validator/evidence_matrix.py`, `tests/repository_validator/test_derived_verdict.py`, CHANGELOG and the work record; throwaway experiments with crafted matrices
- Checks run by the reviewer: unit tests (244, OK), repository validator — passed
- Outcome: **Corrections required**

Scope: no file under `report/` changed, no existing matrix carries `derived: yes`, no E6/E7 rule and no verdict change; the change stays within the maintainer's approval.

## Findings and corrections

| # | Severity | Finding | Correction (applied in `46c8bec`) |
| --- | --- | --- | --- |
| 1 | Material | E2 and the base triangulated-flag rule contradicted each other below `Moderate` certainty: two `Moderate` families with different designs, E4 done and certainty `Low` derived `Provisional support`, yet both `triangulated: no` and `triangulated: yes` were rejected. | The E2 condition also requires certainty at least `Moderate`, in code and text; test for the `Low` case. |
| 2 | Non-material | E8 matched the hypothesis ID as a substring (`COD-10` flagged for `COD-1`). | Boundary-aware ID match; test. |
| 3 | Non-material | The strong-verb check flagged "can't show" and "never shows" and missed past forms. | Past forms added; "never" and "n't" handled; E8 states the forms; tests. |
| 4 | Non-material | ` · ` inside a record value breaks parsing. | E1 states that a value must not contain ` · `. |
| 5 | Non-material | The pre-registration date was only shape-checked. | Real date validation; test. |
| 6 | Non-material | A single `Weak` row at `Moderate` certainty derives `Supported within scope`. | E1 says certainty, its start, downgrades and caps hold this down, and review checks them. |

## Repeat review (delta)

- Date: 2026-12-14
- Change reviewed: `b52be80..9a88aa8`, base `3d298f1`
- Independent reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), new clean subagent session, no access to the author's notes
- Checks run by the reviewer: unit tests (247, OK), repository validator — passed
- Outcome: **Confirmed**

All six findings are correctly fixed. Three non-material notes were applied afterwards without re-review: "cannot" and a curly "n’t" are treated as negations and E8 names the remaining limit ("fails to show" is left to review); `governance/templates.md` and `AGENTS.md` name the `Moderate` certainty floor for triangulation. A hyphenated compound such as "COD-1-based" is not read as a mention of `COD-1`; accepted as a minor limit.
