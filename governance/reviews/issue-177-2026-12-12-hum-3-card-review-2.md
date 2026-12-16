# Issue #177 — HUM-3 card: independent review 2 (delta only)

PR: [#178](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/178), head `bae63ea`, delta `85ff598..bae63ea`.

This record is the reviewer's hand-back, transcribed and condensed by the
author session; every finding is kept.

- Primary agent: Claude Fable 5.2 session (author of `85ff598` and `bae63ea`).
- Independent reviewer: Claude Opus 5.5 (`claude-opus-5-5`), clean sub-agent session, read-only, no access to the author's notes. A different model from the author, in the same Claude family.
- Review round: 2, delta only.
- Originals opened: none; source statements were checked against the briefs only.
- Checks on `bae63ea`: repository contract passed; evidence-state integrity passed; RI fresh; 230 unit tests OK.
- Verdict or assessment in the card: none assigned or implied.
- Outcome: **Corrections required**
- Review date: 2026-12-12

This is the second `Corrections required` outcome on this change. Under the
round limit the remaining findings go to the maintainer, who decides whether
to correct, accept with a recorded limit, or stop. No correction from this
round is applied in the commit that adds this record.

## Status of review-1 findings

B1, B2, B3, B6, B7, N1, N2, N5 and N6 are resolved. B4 is partly resolved
(F1), B5 partly resolved (F2), N3 mostly resolved (F5). The review-1 list has
no N4; the numbering skipped it and no finding was dropped.

## New findings

- **F1 (blocking).** Part 2's fifth outcome cannot occur: with waiting, human
  coverage and active checking time per receiver all unchanged under higher
  volume, time per unit of content must fall, so the falsifier is ruled out by
  arithmetic. The closing sentence also counts every rise in checking time as
  displaced work, which turns ALT-1's spare-capacity case into a result that
  does not weaken the part. Fix: state the fifth outcome as higher volume
  absorbed without longer waiting, lower human coverage or lower time per unit,
  with the added time found within the checking time available beforehand
  (fits ALT-1 and weakens the part); a rise beyond the available time is
  displaced work and does not.
- **F2 (blocking).** Prediction 1 says a per-change queue is "REV-1's reading".
  The REV-1 card does not say whether its service requirements follow count or
  content. Fix: describe a per-change service model without attributing it to
  REV-1, and say the prediction separates the two cards only once REV-1's
  owning task specifies that before testing.
- **F3 (blocking).** The CHANGELOG entry still says "a forced choice among
  waiting, shallower checking and automation" and that the predictions
  separate the card from REV-1; the corrected card has four responses and
  predictions that also address ALT-1 and HUM-1.
- **F4 (non-material).** The heading of the prediction list should also name
  ALT-1 and HUM-1.
- **F5 (non-material).** "Part 3 predicts a benefit only for representations
  that can be checked" reads as excluding the remedies that do not change a
  representation. Limit it to remedies that change what the receiver reads.
- **F6 (non-material).** P-2026-16: the brief says reduced review time
  "approaches or exceeds" an increase for solo maintainers.
- **F7 (non-material).** P-2026-05 measured unassisted quiz performance and
  P-2026-15 cued recall of one's own code; "understanding" is too broad.
- **F8 (non-material).** Say that a hand-off to automation counts as a
  response, and that whether the automation supplies the checking function is
  tested under part 3 and ALT-1.

Confirmed without a finding: exposure and outcome are separate; the
precondition is stated before the outcome; the HUM-2 link fits that card;
prediction 2 separates the card from ALT-1 and prediction 3 from HUM-1 at
equal delegation; every changed source statement matches its brief.

## For the maintainer

- The decision on F1–F3 under the round limit.
- Whether a new card may start `Open` without a matrix and the #163 method fields, and whether #177 or #149 owns HUM-3's matrices.

## Correction round 2 — 2026-12-12

Maintainer decision, 2026-12-12 (decision card, option "Виправити, третє
рев'ю"): correct and run a third review of the delta by a different model.
This section is the author's disposition, not a review.

| Finding | Disposition |
| --- | --- |
| F1 | Applied with the reviewer's wording: the fifth outcome is absorption within the checking time available beforehand (fits ALT-1 and weakens the part); a rise beyond it is displaced work. |
| F2 | Applied: prediction 1 describes a per-change service model without attributing it to REV-1. |
| F3 | Applied in both CHANGELOG bullets. |
| F4, F5, F6, F7, F8 | Applied with the reviewer's wording. |
