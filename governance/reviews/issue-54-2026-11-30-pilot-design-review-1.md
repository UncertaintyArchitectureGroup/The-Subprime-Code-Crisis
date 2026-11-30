# Issue #54 pilot design (modules P and B) — independent methods review 1 (head a8d6ed1)

- Reviewer: claude-fable-5-2, separate clean session, no access to the author's notes. Author: claude-opus-5-5.
- Date: 2026-11-30. Flow: governance change procedure (#54 measurement handoff); no Flow A–E. No data were collected.
- Scope: `git diff origin/main a8d6ed1` (the *Pilot design for #54: modules P and B* subsection, CHANGELOG, work record, RI).
- Checks: design read against the COD-1, REV-1 and TST-1 cards, the C1 gap map routes and scenarios S1–S3; no verdict, matrix row, assessment line or source state changed.
- Outcome: **Corrections required**

## Material findings (applied in correction round 1, commit 13a5c53)

1. **M1 — Module P population selected on the outcome and on adoption timing.** "≥20 merged PRs per month in the 12 months before adoption" conditions on merges and has no defined window for never-adopters. Applied: ≥20 PRs *opened* in every month of one fixed calendar window (2023-07-01 to 2024-06-30), applied identically to both groups and excluded from estimation; dependency bot PRs excluded, agent PRs kept.
2. **M2 — Adoption window left outcomes incomplete at extraction.** Applied: adoption dates 2024-07-01 to 2025-06-30, so 12 post months, the 30-day merge horizon and the 90-day fix window are complete. Data sources (GH Archive plus Git/REST), extraction date and aggregate-only storage stated.
3. **M3 — Estimator.** A pooled two-way fixed-effects event study is biased under staggered adoption. Applied: cohort-wise comparison against not-yet-adopting and never-signal repositories, averaged by event month; repository-clustered errors.
4. **M4 — "Clean merge" undefined and unvalidated.** Applied: explicit revert rule and fix-reference rule written before extraction; 200 flagged + 200 unflagged hand labels split by period; fix proxy dropped if precision/recall differ by more than 10 points between periods; unmerged PRs stay in the denominator; 30-day merge horizon.
5. **M5 — Primary contrast had no direction or weakening rule, and the pre-trend test was over-read.** Applied: COD-1 predicts a fall; ≥10% fall with interval excluding zero supports at proxy level; an interval excluding a 10% fall weakens; otherwise reported with interval, not "no effect". Pre-trend: a null joint test does not show no trend; a significant lead cannot separate ALT-5 from earlier unobserved use; passing would not confirm REV-1. Named threats, results by signal type, a pre-adoption simulation of the detectable change, and the statement that P is not the direct COD-1 test of the gap map.
6. **M6 — Module B claimed more than it tests.** Condition I is a second session of the same model, which the TST-1 card does not accept as independently grounded. Applied: module retitled "narrower than TST-1"; question restated as the shared-session effect; EvalPlus extended tests named as the independent check.
7. **M7 — Module B outcome construction.** Applied: no code execution in either session (iteration to own tests would force a 100% miss); failing set = J solutions failing the extended tests, both test sets run on the same J solution; only tests passing the reference count, false alarms reported; shared-assumption check; secondary run on known-wrong solutions; paired interval plus exact McNemar; contamination and rerun caveats; reading rule: B supports TST-1 only if the interval is above 0 and the point estimate ≥10 pp, and J and I missing alike does not weaken TST-1.

## Non-material notes

- The CHANGELOG entry should say the extended tests are not shown to the agent and that B is narrower than TST-1 (applied).
- Work record `independent_review` to be set only after a review of the corrected head.
