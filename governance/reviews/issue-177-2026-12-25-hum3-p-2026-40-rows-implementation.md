# Issue #177 (HUM-3): two matrix rows for P-2026-40 — implementation record

Date: 2026-12-25. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-6). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-p-2026-40-row`, from `main` at `933166e`. Primary flow:
hypothesis assessment under `governance/hypothesis-evaluation.md` (*Evidence
matrix*, *Derived verdicts* E1 to E8), in the pipeline order of
`research/workflow.yaml` (rate, assess, review). No source changes state.
Model: the [matrix update record of 2026-12-25](issue-177-2026-12-25-hum3-matrix-update-implementation.md).

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`, in the
hypothesis-steward role). It is not an independent review.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-6; #143.
- Role: the calling session (`claude-fable-5-2`) as `hypothesis-steward`. The
  raters ran on claude-sonnet-5-6 and claude-opus-5-6; the reviewer runs on a
  model that wrote neither the rows nor this change.
- Maintainer approval: the maintainer approved #177 with its plan and merged
  the final verification of P-2026-40 (PR #230) on 2026-12-25 after it had
  named the decision on a row as the next step. The maintainer did not decide
  separately that the source becomes a row; the author applied the row rule of
  the matrix update that the maintainer merged in PR #227 (see *How the rows
  were chosen*).
- Files in scope: `research/hypotheses/HUM-3/` (card, the mechanism and remedy
  matrices, `state.toml`); `research/hypotheses/register.md`; the generated
  `report/appendices/mechanism-hypotheses.md`; the brief of P-2026-40 and its
  registry row (`Current use`); `CHANGELOG.md`; `governance/memory.md`; this
  record; the rating record; the review record; the work record; RI output.
- Evidence review required: no new source and no finding changes. Integration
  audit: the register is a non-resetting `Current use` path
  (`governance/status-model.md`), so no state, date or `verification_id`
  changes.
- Substantive-change discussion: not triggered; no rule changes.

## What changed

1. **Rows.** Two rows from P-2026-40, both `Cannot distinguish` and `Weak`:
   one in the mechanism matrix and one in the remedy matrix, with the new
   independence family `grandel-comcat-experiment`. The matrices now have 13,
   23 and 13 rows.
2. **Verdicts.** None changes. The premise stays `Provisional support` at
   `Very low` certainty; the mechanism and the remedy stay `Open`.
3. **Card.** A dated paragraph *Rows for P-2026-40 (#177 AC-6), 2026-12-25*;
   one sentence in the status paragraph; the sentence that said P-2026-40 is
   not a row gains a half-sentence; the *Next* paragraph and `next_action` in
   `state.toml` no longer name the decision on a row.
4. **Register skeleton.** The row counts of the HUM-3 gap map (mechanism
   0 / 0 / 23, remedy 0 / 0 / 13) and one dated half-sentence.
5. **Uses.** P-2026-40 gains `report/appendices/mechanism-hypotheses.md` in
   `current_use`, in the registry row and in the brief's list of repository
   locations; one bracketed sentence in the brief's dated proposal section
   points to that list.
6. **Records.** The [rating record](issue-177-2026-12-25-hum3-p-2026-40-rows-strength-rating.md),
   this record, the work record, `CHANGELOG.md`, a dated line in
   `governance/memory.md`, regenerated register and RI.

## How the rows were chosen

The matrix update of 2026-12-25 entered, for each of the eleven sources of the
#177 search that were `Verified`, a row for every part where the brief's
direction is `Cannot distinguish`, and none where it is `Not applicable`. It
left P-2026-40 out only because the source was not `Verified`. The source is
`Verified` since PR #230, so the same rule is applied: its brief says
`Cannot distinguish (indirect)` for the mechanism and, within the remedy, for
remedy 3 (an AI-written summary or explanation) and for ALT-6b, and
`Not applicable` for the premise. Hence one row for the mechanism, one for the
remedy and none for the premise. The brief has no `Supports` or `Weakens`.

## Directions

Both rows are `Cannot distinguish`.

- **Mechanism.** The amount of code per participant was fixed, and none of
  the four responses is measured against volume; the time tests compare kinds
  of comments. No later understanding or detection is measured.
- **Remedy.** The result is favourable to AI-written comments on immediate
  correct answers (84.7% against 71.4%, p < 0.001). It is not entered as
  `Weakens` of the card's prediction about prose that cannot be checked
  against the artifact, nor as `Supports` of a remedy: the comparators are
  other comments, there is no unchanged AI-assisted workflow, intake time
  shows no detected difference with no values printed, and nothing later is
  measured. The brief also notes that short inline comments can be compared
  with the code line by line, so it is unclear on which side of the card's
  line they fall. The matrix update of 2026-12-25 treated P-2026-39, which is
  favourable in the same way, as `Cannot distinguish` for the same reasons.

## Independence family

`grandel-comcat-experiment` is new. The brief names one shared author with a
source already in a HUM-3 matrix: a Yu Huang of Vanderbilt University is also
an author of P-2026-34 (premise and mechanism matrices, family
`fang-chat-log-repositories`). The data are different, no shared data with a
registered source is stated, and neither brief records a funding statement, so
the two keep separate families. Neither new row is `Supports` or `Weakens`, so
no family count changes.

## Strength (E6) and caps (E3)

Both rows were rated twice, blind
([record](issue-177-2026-12-25-hum3-p-2026-40-rows-strength-rating.md)): both
raters give `Weak` to both pairs, by rule 3. Neither finds that an E3 cap
applies. The record states its limits; the main ones are that the raters read
the whole brief, which carries its direction judgments, and that rater B runs
on the model that wrote the brief's checklist marks.

## Pre-registration (E5)

The criteria are those of the
[retrospective record of 2026-12-17](issue-177-2026-12-17-hum3-preregistration.md),
unchanged. The mechanism and remedy matrices are `Open` with certainty
`Not assessed` and need no line.

## Checks

`python3 tools/hypothesis_register.py build`; `python3 -m tools.repository_validator`;
`python3 -m tools.evidence_state_check`; Repository Intelligence build and
verify; the Repository Gate against `origin/main`; the unit tests. Every
number in the card's new paragraph was checked to occur in the brief.
Results are in the PR.

## Corrections after independent review 1

[Review 1](issue-177-2026-12-25-hum3-p-2026-40-rows-review-1.md) (2026-12-25,
`claude-sonnet-5-6`, head `18ec6d9`, journal text opened) returned
`Corrections required`. It agreed with the direction, strength and family of
both rows, with leaving out a premise row, with the counts and with the three
verdicts, and found one material defect (M1): the *Independence family*
paragraph of this record said that no author is shared, while the brief names
one shared author with P-2026-34. The paragraph is replaced with the
reviewer's text; both briefs were checked for the facts it states. The three
non-material points are applied with the reviewer's text: N1 (a present tense
in the card's sentence about the earlier update), N2 (the rating record's
*Agreement* paragraph named Cohen's d for the time results, which have
p-values only; only that author's sentence changes, the raters' tables and
statements do not) and N3 (the card's remedy bullet now states the time
result). No row, direction, strength, count of rows or verdict changed.

The reviewer notes that `claude-sonnet-5-6` was also blind rater A, and that
the earlier `next_action` named only a remedy-matrix row while this change
also adds a mechanism row under the stated rule.

## Open items for the maintainer (none blocks this PR)

1. The publisher's PDF of P-2026-40 would settle what the HTML print does not
   show.
2. The two readings of originals named on 2026-12-17 (P-2025-01; P-2026-14,
   §5.3) and the non-material points left by the reviews of PR #227 and
   PR #228.
3. No rater or reviewer is outside the Claude family.
