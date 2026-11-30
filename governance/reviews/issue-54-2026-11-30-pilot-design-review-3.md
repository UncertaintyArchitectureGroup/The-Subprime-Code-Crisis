# Issue #54 pilot design (modules P and B) — independent methods review 3 (head 1d89ab1)

- Reviewer: claude-fable-5-2, separate clean session, read-only, no access to the author's notes. Author: claude-opus-5-5.
- Date: 2026-11-30. Flow: governance change procedure (#54 measurement handoff); no Flow A–E. No data were collected. Round 3 is beyond the recorded round limit; it was run while the maintainer's decision on a third round was pending, as in #163 Phase 2a.
- Scope: `git diff 6e7c33a HEAD -- report/appendices/mechanism-hypotheses.md CHANGELOG.md` (commit 1d89ab1), the full pilot subsection, review records 1 and 2.
- Checks: design read against the COD-1, REV-1, TST-1 cards, the C1 summary of findings and gap map, *What counts as a test*. All hunks fall inside the pilot subsection; no verdict, matrix row, assessment line or source state changed. 230 tests OK; repository validator passed.
- Outcome: **Corrections required**

## Round-2 findings

1. N1 (baseline window): resolved; every cohort has 12 leads outside the baseline.
2. N2 (trigger condition): resolved as raised; the REV-1 pre-trend test is not broken.
3. Round-2 non-material notes: applied as recorded.

## Material finding (applied in correction round 3)

1. **P1 — Differential survival can meet the trigger.** After N1 the activity floor applies only 13–24 months before adoption; adopters are active at adoption by construction while comparators may decline and enter as zeros, so PRs opened would tend to "rise relative to comparators" without any adoption effect, turning non-activation into a reading. Applied (both proposed corrections): an "Activity at cohort time" rule applied identically to both groups (not archived; at least one PR opened in each quarter of the cohort's 12 lead months); the trigger is not met, and the result is unreadable, if the PRs-opened pre-trend test is significant; differential survival named as a threat.

## Non-material notes (applied)

- Trigger outcome worded "trigger not shown (non-activation or uninformative)".
- Trigger scale and size fixed: log PRs opened, point estimate at least 10% of the pre-adoption level.
- Pre-trend test stated to be reported regardless of the trigger; *Reading the results* says so.
- Shared-assumption check: the test fails on the reference solution and passes on the J solution.
- Zero-PR repository-months reported by group and period.
- "Repositories younger than the baseline window" added to *What it cannot show*.
- Reference event month −1 and the pre-adoption ratio (mean of months −12 to −1) stated.

## Non-material notes (not applied)

- Validation drop rule fires on a between-period difference, not adopters-minus-comparators; the reviewer judged the always-reported reverts-only ratio adequate.
- Long unwrapped lines (cosmetic).

The round-3 corrections have not been reviewed. Merging is the maintainer's decision; a methods review by a human or a non-Claude model is required before collection in any case.
