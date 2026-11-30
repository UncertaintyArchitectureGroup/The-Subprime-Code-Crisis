# Issue #163 Phase 2a — independent review 2 (head 37f609c)

- Reviewer: claude-fable-5-2, separate clean session, no access to the author's notes. Author: claude-opus-5-5.
- Date: 2026-11-30. Checks: 215 unit tests OK; validator, evidence-state check and RI verify passed; anchors resolve.
- Earlier findings 1, 2 and 4–10 resolved; finding 3 partly resolved.
- Outcome: **Corrections required**

## Findings

- N1 (material): no rule said which item list governs a source that fits both study and grey kinds, so an industry survey report could derive both `Moderate` and `Weak`, and a vendor quasi-experiment both `Strong` and `Moderate`. Exact fix: source kind follows design, not publisher; the grey clause of rule 2 requires a stated method that includes a comparison.
- N2–N4 (non-material): "any other source" wording; name the verdicts in the node-output mapping; `AGENTS.md` card scope for ALT cards.

This was the second `Corrections required` on the change. The maintainer decided on 2026-11-30 to apply the exact fix and run a third review on the delta (recorded on #163).
