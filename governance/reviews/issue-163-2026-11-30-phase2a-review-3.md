# Issue #163 Phase 2a — independent review 3 (head b5d31ca, delta 37f609c..b5d31ca)

- Reviewer: claude-fable-5-2, separate clean session, no access to the author's notes. Author: claude-opus-5-5.
- Date: 2026-11-30. Scope: maintainer-approved third round limited to the correction delta (one commit, five files).
- Checks (fresh clone of b5d31ca): 215 unit tests OK; validator, evidence-state check and RI verify passed.
- N1–N4: resolved. Derivation cases (industry survey report without comparison; vendor quasi-experiment; RCT with indirect fit; essay without method; vendor before/after telemetry) each give one value; first match wins and rule 3 catches the rest.
- Outcome: **Confirmed**

## Non-material observation (Phase 2b)

The text does not say whether an uncontrolled before/after comparison in vendor telemetry "reports a research design". The two readings differ only between `Moderate` and `Weak`. Suggested Phase 2b wording: "A comparison reported without a stated design (for example, before/after vendor telemetry) stays grey literature."
