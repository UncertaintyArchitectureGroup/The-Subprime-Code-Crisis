# Issue #181 phase 3: independent review record

Scope: branch `issue-181-phase3`, rules E6 (blind double rating, `strength-rater`, `tools/rating_compare.py`) and E7 (`tools/claim_check.py`). Author: claude-opus-5-5. Reviewer: `independent-reviewer` role in clean sessions on claude-sonnet-5-5.

## Review 1: Corrections required

1. Material. `claim_check` matched a number as the start of a longer number (63 against 63.5). Fixed: the match rejects a following digit or a separator followed by a digit; test added.
2. Material. The `strength-rater` role file's reading minimum required reading files that cite the source (including the card), which broke its blindness, and gave no source for a retrospective pre-registration. Fixed in part in review 2's input, completed after review 2 (below).
3. The rating record name now follows `issue-<n>-<date>-strength-rating.md`.
4. Stale "E1 to E5 and E8" text updated.
5. A mistyped `--source` path is now reported as "source file not found", with exit 2; test added.
6. E6 scope defined: rows added, or whose source, fit, direction or strength changes; rationale wording alone does not trigger it.

## Review 2: Corrections required

Fixes 1 and 3–6 verified. One material finding: the role file excused itself from a reading item, but `AGENTS.md` says a role file may never remove one. Fixed after review 2: `AGENTS.md` *Agent roles and harness* now states the exception for the `strength-rater` (no files that cite an in-scope source; `evidence/SOURCES.md` for identity and state only), and the role file cites it. Not reviewed again.

## E7 trial

`python3 tools/claim_check.py evidence/primary/2026-kaufman-llm-assertion-judgment.md --source <plain text of arXiv 2607.08885v1, kept outside the repository>`: SHA-256 `8ca3f4a1e3b5a990e6105b3be3cd07d1d3ad949cd4adfb7f096cbf238b26d18a`; quotes 15 found of 15; numbers 44 found of 47 (after the Codex corrections below widened the default sections to include limitations). The three not found (123, 97, 2.1) are stated as approximate in the brief; the original gives 123.0 s and 97.1 s.

## Codex review on PR #197 (three findings, all applied, not reviewed again)

1. P1: both raters had to avoid the author's model (`AGENTS.md`, *Reviewer model*), but the pairing named opus, the author's model. Now sonnet and fable, `checks_author: true`, and opus replaces whichever one authored the rows.
2. P2: the default sections missed briefs with other headings (for example METR's "Research question, design and observed findings") and passed an empty check. The default now reads every section that reports the source and lists them; a brief with none is `not checked`.
3. P2: single-digit numbers were dropped. They are now checked; only list markers at line start are skipped.

## Review 3 (clean session, claude-sonnet-5-5): Corrections required

The AGENTS.md reading exception and the model change were confirmed. One material finding: the default section selection let words like "design" or "question" pull in repository-written sections (use, checkpoints, traces, "Derived findings") and dropped a source section marked "(history)". Fixed: headings that name repository work are skipped first, then headings that name findings, results, estimates, design or method are read, then other history and access headings are skipped; a test covers the real heading variants. The evidence-review text now says the selection goes by heading and must be checked against the listed sections. The role file says plainly that the exception overrides the reading clause. Not reviewed again.

## Status

Three rounds returned `Corrections required`; every finding is corrected. Under `governance/independent-review.md` the maintainer decided: on 2026-12-15 they chose to accept the PR as corrected, without a fourth review.
