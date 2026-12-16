# Issue #177 — HUM-3 card: independent review 3 (delta only)

PR: [#178](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/178), head `2747daf`, delta `aa92550..2747daf`.

This record is the reviewer's hand-back, transcribed and condensed by the
author session.

- Primary agent: Claude Fable 5.2 session (author of `2747daf`).
- Independent reviewer: Claude Opus 5.5 (`claude-opus-5-5`), clean sub-agent session, read-only, no access to the author's notes. Reviews 1, 2 and 3 of this card were each a separate clean session of the same model, Claude Opus 5.5; "a different model" in the correction record means different from the author.
- Review round: 3, delta only, after the maintainer's decision of 2026-12-12 to correct and run a third review.
- Originals opened: none; source statements were checked against the briefs only.
- Checks on `2747daf`: repository contract passed; evidence-state integrity passed; RI fresh; 230 unit tests OK.
- Verdict or assessment in the card: none assigned or implied; all three parts stay `Open`.
- Outcome: **Confirmed**
- Review date: 2026-12-12

## Status of review-2 findings

F1 to F8 are resolved. The fifth outcome can now occur and be observed, it is
measured from the checking time recorded before the outcomes, and the closing
sentences agree with it: a rise beyond the available time is displaced work,
a rise within it is spare capacity (ALT-1) and weakens the part. Prediction 1
no longer attributes a per-change reading to REV-1. The CHANGELOG matches the
card. The changed source statements match the briefs for P-2026-05, P-2026-15
and P-2026-16. It is no longer true that every possible observation supports
part 2.

## Non-material observations (not applied to the card)

- N1: two corrected lines in the register exceed the file's usual width.
- N2: a work-record comment carried literal backslashes (corrected in the record-only commit, which touches the work record anyway).
- N3: the CHANGELOG's "four predictions that separate it from REV-1" is slightly stronger than the card, where prediction 1 separates the two only once REV-1's service requirements are specified.
- N4: recorded above (the three reviews were by the same reviewer model).

## For the maintainer

- Whether a new card may start `Open` without a matrix and the #163 method fields until #177 AC-3.
- Whether #177 or #149 owns HUM-3's matrices.
