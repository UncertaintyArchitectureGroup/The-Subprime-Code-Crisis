# Issue #54 pilot design (modules P and B) — independent methods review 2 (head 6e7c33a)

- Reviewer: claude-fable-5-2, separate clean session, read-only, no access to the author's notes. Author: claude-opus-5-5.
- Date: 2026-11-30. Flow: governance change procedure (#54 measurement handoff); no Flow A–E. No data were collected.
- Scope: `git diff a8d6ed1 HEAD -- report/appendices/mechanism-hypotheses.md CHANGELOG.md` (correction commit 13a5c53), the full current subsection *Pilot design for #54: modules P and B*, and review record 1.
- Checks: design read against the COD-1, REV-1 and TST-1 cards, the C1 summary of findings and gap map, *What counts as a test*, scenarios S1–S3 and `governance/hypothesis-evaluation.md`; `git diff origin/main HEAD --numstat` shows no verdict, matrix row, assessment line or source state changed; 230 tests OK; repository validator and evidence-state check passed.
- Outcome: **Corrections required**

## Round-1 findings

1. M1 (population): partly resolved; the fixed baseline window collided with the estimation window (N1).
2. M2 (adoption window and completeness): resolved.
3. M3 (estimator): resolved.
4. M4 (clean merge): resolved.
5. M5 (direction, weakening rule, pre-trend reading): resolved as raised; the new rules lacked a trigger condition (N2).
6. M6 (module B over-claim): resolved.
7. M7 (module B outcome construction): resolved.

## Material findings (applied in correction round 2)

1. **N1 — Baseline window overlapped the pre-adoption leads.** For the 2024-07 cohort the 12 leads were exactly the baseline window said to be excluded from estimation. Applied (reviewer's first option): baseline moved to 2022-07-01 to 2023-06-30, so every cohort has 12 leads outside it.
2. **N2 — No trigger condition.** A fall in the ratio with flat PRs opened would have been read as support, and a null without an activity gain as weakening, against the COD-1 card and *What counts as a test*. Applied: a "Trigger condition" bullet; support and weakening apply only if PRs opened rise relative to comparators with an interval excluding zero, otherwise non-activation. Reading-the-results and CHANGELOG updated.

## Non-material notes (applied)

- First signals before 2024-07-01 excluded; after 2025-06-30 used as not yet adopted before their signal.
- Descriptive-only floor also for fewer than 100 never-signal repositories.
- Validation periods defined for never-signal repositories; proxy compared between adopters and comparators; reverts-only ratio reported as a fixed sensitivity analysis.
- Zero-PR repository-months: kept for PRs opened, no ratio.
- "A stronger straw in the wind" replaced with "at best it is a straw in the wind".
- Module B power: "at most about 35%, and lower when discordant pairs run both ways".
- Shared-assumption check recorded for every failing-set solution and both conditions.
- Empty valid-test sets count as misses and are reported.
- Single-pass generation is stated not to be agentic practice.

The round limit (2) is reached. The corrections above have not been reviewed again; whether to merge as is or run a third round is the maintainer's decision.
