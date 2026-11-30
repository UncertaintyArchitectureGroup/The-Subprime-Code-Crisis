# Issue #163 Phase 1 — first independent review (head 5c3e880)

- Reviewer: claude-fable-5-2, separate clean session, no access to the author's notes. Author: claude-opus-5-5 (separate session).
- Date: 2026-11-30. Flow: governance change procedure (#163 M1, M2); no Flow A–E.
- Checks: unit tests 197 OK; repository validator and evidence-state check passed; trusted Repository Gate passed; Repository Intelligence verify failed in a clean worktree.
- Outcome: **Corrections required**

## Findings

1. Material: the committed Repository Intelligence context listed 14 local `.pytest_cache` files; Main health would fail after merge.
2. Material: M1 was implemented without an identifier. #163 approved a reviewed-commit SHA or review-record ID that must change; without it a Verified source could gain a use with its old date in any PR with a Confirmed work record, and the registry carried no per-source mark of re-verification.
3. Material: `governance/integration-audit.md` said register uses are checked "not by this source audit", going beyond M2 and contradicting the completion checklist.
4. Material (small): `AGENTS.md` said the date may not move backwards; the code enforced this only when the surface changed.
5. Non-material: missing tests (tree check same-date event, contract loader, gate-level same-day event).
6. Non-material: contract edge cases (`[]` rejected, entries not stripped); `merge_tree_check` reads the merged contract.
7. Non-material: the issue named templates; none changed and the work record gave no reason.

All findings were applied in correction round 1 (commit 21c8a90). Human decision required: none after correction (finding 2 was resolved by implementing the approved review-record-ID option).
