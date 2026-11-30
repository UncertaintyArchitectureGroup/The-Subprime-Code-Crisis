# Issue #163 Phase 1 — repeat independent review (head 21c8a90)

- Reviewer: claude-fable-5-2, separate clean session, no access to the author's notes. Author: claude-opus-5-5 (separate session).
- Date: 2026-11-30. Flow: governance change procedure (#163 M1, M2); no Flow A–E.
- Materials: `AGENTS.md`, `governance/independent-review.md`, `governance/status-model.md` in full; #163 body and maintainer decision comment 7276541437; full diff `origin/main..21c8a90` and the correction delta.
- Checks (clean worktree of 21c8a90; trusted base 53a088a): unit tests 215 OK; repository validator passed; evidence-state check passed; Repository Intelligence verify fresh; trusted Repository Gate passed; trusted transition gate passed; candidate transition gate and Repository Gate with the candidate policy passed.
- Probes: same-date surface change rejected without `verification_id` and with the base's ID, accepted with a new one, and counted as a transition by the Repository Gate and tree check; earlier date rejected; register-only change neither resets nor counts as an event; a source registered directly as Verified needs an ID; a shared brief (D-2026-05/06/07) handled; moved brief link reads the base ID from the old path; non-Verified brief with an ID fails; contract loader edge cases fail closed; a real `--no-ff` merge with a same-date event is listed and passes the tree check.
- Earlier findings 1–6: resolved. Finding 7: partly resolved (reason given; see N2).
- Outcome: **Confirmed**

## Non-material observations (not conditions of this outcome)

- N1: #163 Phase 1 step 1 said "registry and brief front matter"; the identifier is in the brief only. Equivalent in effect, since Verified requires a reviewed brief; disclosed in the PR body.
- N2: `governance/templates.md` integration audit record has `- Last verified:` but no `- Verification ID:` line; add in Phase 2.
- N3: reuse is checked only against the base: after a reset an old ID may be reused; an unparseable base brief passes the reuse check; an ID-only edit with no registry change needs no Confirmed work record. Text and code agree ("differs from the one at the base"); a sentence on this limit can be added in Phase 2.
- N4: cosmetic: a docstring missing "the" in `evidence_state.py`; `import posixpath` placement in `evidence_transition_gate.py`.
