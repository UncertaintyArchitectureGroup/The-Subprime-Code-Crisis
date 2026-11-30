# Issue #163 Phase 2a — independent review 1 (head 4fffc52)

- Reviewer: claude-fable-5-2, separate clean session, no access to the author's notes. Author: claude-opus-5-5.
- Date: 2026-11-30. Flow: governance change procedure (#163 M4, M6, M7, M9, M11, M12 format); no Flow A–E.
- Checks: 215 unit tests OK; repository validator, evidence-state check and RI verify passed; all new anchors resolve.
- Outcome: **Corrections required**

## Material findings (all applied in correction round 1, 37f609c)

1. "Garousi et al. (2019)" cited without Flow A, although #163 says cited method sources go through Flow A.
2. No pending-application clause for the CMO, test type, system link and node output sections.
3. Strength derivation not exhaustive; unclear which value enters the matrix on disagreement.
4. Maintainer "accept with a recorded limit" read as a bypass of Verified-requires-Confirmed.
5. Model-diversity fallback only informed the maintainer instead of asking for a decision.
6. Protocol grades linked to `DOCTRINE.md`, but they are defined in `AGENTS.md`.
7. The per-cluster Summary of Findings table was neither implemented nor disclosed as deferred.

Non-material: undisclosed additions (delta-only repeat review, straw-in-the-wind, M11 fields from #165); `AGENTS.md` silent on M11/M12; no verdict-to-grade mapping; unclear card scope. All addressed.
