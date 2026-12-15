# Issue #146 — narrowed C1 hypotheses: independent review 2

PR: [#176](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/176), delta `80b9349..1c6ecaf`.

- Primary agent: Claude Code session (Opus 5.5), author of `80b9349` and `1c6ecaf`.
- Independent reviewer: Claude Fable 5.2 (`claude-fable-5-2`), clean sub-agent session, read-only, no access to the author's notes.
- Scope: the round-1 corrections only. Originals not opened; numbers were checked against the briefs only.
- Checks on `1c6ecaf`: repository contract passed; 230 unit tests OK; working tree clean.
- Review round: 2.
- Outcome: **Corrections required**.
- Review date: 2026-12-12.

This is the second `Corrections required` outcome on this change. Under
`AGENTS.md` (completion and verification gates) the maintainer decides how to
proceed. No correction from this round is applied in the commit that adds this
record.

## Round-1 findings

| # | Status |
| --- | --- |
| 1 | Applied and correct: Moderate, minus 1 risk of bias, minus 1 imprecision, gives Very low. |
| 2 | Incomplete (finding A). |
| 3 | Applied: Faros `Cannot distinguish`; 2 families; gap map 2 / 0 / 3 matches the matrix. |
| 4 | Applied; leftover wording (finding C). |
| 5 | Applied and correct. |
| 6 | Arithmetic correct (High minus 3 gives Very low); the start is unverified (finding E). |
| 7 | Incomplete, with a new problem (finding B). |
| 8 | Partly applied (finding D). |

Every number in the changed text matches its brief (NBER 153.2, 19.8, 97.2,
85.5; Chen–Stratton 36.0 and 35.7, 13.7 with interval −3.2 to +30.6, pooled 16.4
and 6.3, commit drift +0.19 a month, PRs opened flat; Faros 98% and 21%; He et
al. 19% to 84%, fewer reverts; Crupi 10.1%, 23.0%, 115 of 269; Kaufman 86
participants, 49.0%, 94.3 s against 105.3–114.5 s; Cihan 352 to 500 min, 73.8%,
6 h 06 to 3 h 07). Summary-of-findings rows match both assessment lines, and
the REV-2 gap-map row (0 / 3 / 1) matches its matrix.

## Findings

**A. NBER common-sample figures are in the brief (blocking).** Location: the
narrowed COD-1 "Limits" bullet; review-1 record row 2.
`evidence/primary/2026-writing-code-vs-shipping-code.md` line 242 reads
"common-six-outcome sample … (OA8/PDF129: sync releases 35.0%, SE6.1), but PRs
112.4% exceed commits 103.0%". The record's "not found in the NBER brief" is
false. The card names "activity and release samples differ" as a limit but
omits the one result that addresses it. Fix: after "NBER's activity and release
samples differ" add "; on the common six-outcome sample the gap persists
(commits +103.0%, PRs +112.4%, releases +35.0%, SE 6.1)". Correct row 2 of the
review-1 record.

**B. Primary-data paragraph.** (1) "REV-2 … have no available test" is now
ambiguous. (2) It says REV-2 (tested AI review aids) has its outcome "measured
directly", which contradicts the two-level indirectness downgrade and "There
is no detection measure". (3) "Its open question" has lost its antecedent.
Fix: write "REV-2 (specified combination)"; list only REV-1's review-process
component and COD-1 (activity versus delivery output) as directly measured; say
REV-2 (tested AI review aids) is measured by neighbouring outcomes only; replace
"Its" with "The open question for REV-1's review-process component".

**C. Stale "alone".** The card now says "as studied", because Cihan's tool ran
beside human reviewers. In *Verdicts by function (Review)*, "for the tested AI
review aids alone" should read "as studied". In the summary row's `What would
change it`, delete "alone".

**D. Strength derivation incomplete (round-1 finding 8).** The rubric derives
strength from per-item concern marks recorded in the brief, and a missing item
counts as a `Major concern`. No brief has a `Source strength` section, and the
notes give no marks. P-2026-04 names two concerns ("pre-period drift, firm
selection") yet is `Moderate`, which allows at most one major concern. Fix:
record the marks for the changed rows (in the brief or beside the row) and show
at most one major concern for each `Moderate` row, or derive `Weak`. If
P-2026-04 becomes `Weak`, re-examine the triangulation adequacy.

**E. REV-2 start `High` is unverified.** `High` requires a randomised
comparison. The Kaufman brief records only "balanced within and across
participants", and the card admits random assignment is not confirmed. Fix:
confirm randomisation from the original and cite the locator, or set
`start: Moderate` with "lowered to the `Very low` floor". Certainty is
unchanged either way.

**F. Records.** CHANGELOG "all are applied" is inaccurate until A–E are fixed.
The model-diversity check is still unrecorded. `Plausible — triangulated` at
certainty `Very low`, with Chen–Stratton's difference untested, is a
verdict–certainty tension. The playbook says to raise it for the cluster or
maintainer, not to edit either; record that it was raised.

## Disposition

Raised to the maintainer on 2026-12-12 (decision card in the maintainer's Claude
project). Maintainer decision, 2026-12-12 ("Виправити, третє рев'ю"): apply
findings A–F and derive the strength of the changed rows from the rubric; if
P-2026-04 derives `Weak` for this part, COD-1 (activity versus delivery output)
keeps `Provisional support` instead of the triangulated verdict; a third review
is then run by a different model (not Claude Fable 5.2, which wrote reviews 1
and 2). None of the corrections is applied in the commit that adds this record.
