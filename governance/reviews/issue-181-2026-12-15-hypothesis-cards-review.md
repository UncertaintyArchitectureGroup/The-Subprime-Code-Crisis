# Issue #181 item 3: hypothesis cards, independent review record

Scope: branch `issue-181-hypothesis-cards`. The register `report/appendices/mechanism-hypotheses.md` is generated from `research/hypotheses/` by `tools/hypothesis_register.py`. Author: claude-opus-5-5. Reviewer: `independent-reviewer` role in a clean session on claude-sonnet-5-5.

## Review 1: Corrections required

Confirmed by the reviewer: the built register differs from main's only by the generated-file comment; 38 folders; owning issues (#89–#99) and clusters (#146–#149) correct; no workflow field inferred; tests, validator, RI and gate pass; include edge cases (malformed, `../`, duplicate, unused, no final newline, missing `state.toml`, wrong types) fail as intended.

1. Material. The plan's per-folder pre-registration was neither added nor explained. Corrected: `research/hypotheses/README.md` and the CHANGELOG state that under E5 the records stay under `governance/reviews/` (or `retrospective`) and that each matrix file carries the `Pre-registration` line; moving them needs a separate decision.
2. `state.toml` metadata was not cross-checked. Corrected: `kind` is checked against the folder and every ID must appear in the built register; the README says `title`, `cluster` and `owning_issue` are kept by hand.
3. Include lines inside fenced code blocks were expanded. Corrected: they stay text; test added.
4. CRLF is normalised silently. Documented.
5. The decision-digest role now points to `status`; "byte-for-byte … apart from" reworded.

Corrections applied.

## Review 2: Confirmed

All five fixes verified; the built register still differs from main's only by the generated-file comment; 283 tests, validator, register check, RI and gate pass. Minor notes: the work record said "5 minor" (corrected to 4); the fence toggle does not match fence type or length, which no real file exercises.
