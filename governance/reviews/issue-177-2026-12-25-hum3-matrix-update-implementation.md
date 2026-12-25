# Issue #177 (HUM-3): matrix update after the search and intake — implementation record

Date: 2026-12-25. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-6, second half). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-hum3-matrix-update`, from `main` at `5253ad9`.
Primary flow: hypothesis assessment under `governance/hypothesis-evaluation.md`
(*Evidence matrix*, *Derived verdicts* E1 to E8), in the pipeline order of
`research/workflow.yaml` (rate, assess, review). No source changes state. Model:
the [record of 2026-12-17](issue-177-2026-12-17-hum3-matrices-implementation.md).

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`, in the
hypothesis-steward role). It is not an independent review.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-6; #143.
- Role: the calling session (`claude-fable-5-2`) as `hypothesis-steward`. The
  raters ran on claude-sonnet-5-6 and claude-opus-5-6; the reviewer runs on a
  model that wrote neither the rows nor this change.
- Maintainer approval: the maintainer approved #177 with this plan; merged the
  final verification (PR #226) on 2026-12-25 after the matrix update had been
  named as the next step; and decided the E3 question on 2026-12-25 ("Cap both
  at Weak", decision card in the project thread).
- Files in scope: `research/hypotheses/HUM-3/` (card, three matrices,
  `state.toml`); `research/hypotheses/register.md`; the generated
  `report/appendices/mechanism-hypotheses.md`; `governance/hypothesis-evaluation.md`
  (one sentence, *Caps*); eleven briefs and their registry rows (`Current use`;
  two briefs also one sentence on the cap decision); `CHANGELOG.md`;
  `governance/memory.md`; this record; the rating record; the review records;
  the work record; RI output.
- Evidence review required: no new source. Integration audit: the register is
  a non-resetting `Current use` path (`governance/status-model.md`), so no
  state, date or `verification_id` changes.
- Substantive-change discussion: one rule sentence changes, with the
  maintainer's prior decision (see *Caps*).

## What changed

1. **Rows.** 29 rows from 15 `Verified` sources, every one `Cannot
   distinguish`: 9 in the premise matrix, 14 in the mechanism matrix, 6 in the
   remedy matrix. The matrices now have 13, 22 and 12 rows.
2. **Verdicts.** None changes. The premise stays `Provisional support` at
   `Very low` certainty from the one `Supports` row (P-2026-12); the mechanism
   and the remedy stay `Open`. The assessment lines and the premise's
   pre-registration line are unchanged.
3. **Card.** A dated section *Matrix update after the search and intake (#177
   AC-6), 2026-12-25*; one sentence in the status paragraph; two sentences of
   the 2026-12-17 assessment that said a source was not yet a row; the *Next*
   paragraph. The statement, predictions, falsifiers, rivals and method fields
   are unchanged.
4. **Register skeleton.** The row counts of the HUM-3 gap map (1 / 0 / 12,
   0 / 0 / 22, 0 / 0 / 12) and three dated half-sentences. The summary of
   findings is unchanged.
5. **Rule text.** *Caps (#181, E3)* names P-2026-33 and P-2026-42 as decided
   cases (maintainer decision of 2026-12-25). The two briefs' *Facts for the E3
   cap* paragraphs gain one sentence recording the decision.
6. **Uses.** The eleven sources of the HUM-3 intake gain
   `report/appendices/mechanism-hypotheses.md` in `current_use`, in the registry
   row and in the brief's list of repository locations. The four earlier
   sources already list it.
7. **Records.** The [rating record](issue-177-2026-12-25-hum3-matrix-update-strength-rating.md),
   this record, the work record, `CHANGELOG.md`, a dated line in
   `governance/memory.md`, `state.toml`, regenerated register and RI.

## How rows were chosen

- **Sources considered.** The eleven sources that the #177 search found and
  that are `Verified` since 2026-12-25 (P-2026-31 to P-2026-39, P-2026-41,
  P-2026-42), and the four registered sources that the record of 2026-12-17
  named as fitting and left for this update because a new row needs a blind
  double rating: P-2025-03 (premise) and P-2023-03, P-2026-10 and P-2026-11
  (mechanism).
- **Rule for the eleven.** Each brief has a section on HUM-3 with a direction
  per part, written at intake and confirmed by the intake reviews. A row is
  entered for every part where that direction is `Cannot distinguish`, and
  none where it is `Not applicable`. No brief has `Supports` or `Weakens` for
  a part of HUM-3. A brief that gives directions per response or per remedy
  within a part gets one row for the part.
- **Not entered.** P-2026-40 (it is `In progress`; a later journal version is
  unread). P-2026-32, P-2026-34, P-2026-35, P-2026-36 and P-2026-38 for the
  remedy, and P-2026-36, P-2026-37 and P-2026-39 for the premise: the brief
  says `Not applicable` for the part or for every remedy.
- **Still to do, unchanged from 2026-12-17.** P-2025-01 (a possible time
  breakdown in the original) and P-2026-14, §5.3 and Figure 8 (an exploratory
  regression the brief does not record): both need a reading of the original
  and are not entered.

## Directions

All 29 rows are `Cannot distinguish`. The card's dated section gives the
reason per group of rows. Two judgment calls:

- **P-2025-03 and P-2026-31 for the premise.** Both have a count of reviews
  per receiving person. The record of 2026-12-17 entered P-2026-12 as
  `Supports` because it reports both components of volume per receiver at one
  handoff. Neither of these two does: P-2025-03 counts reviews, not content,
  and its estimate for reviews per core contributor has an interval that
  includes zero; in P-2026-31 the exposure is a tool given to the receiver,
  not measured AI use upstream, and human pull requests became smaller. They
  are entered as `Cannot distinguish`. A reviewer may read P-2025-03
  differently; a second `Supports` row at `Weak` from a second family would
  not change the verdict level by itself, but it would change the count of
  supporting families.
- **Favourable or unfavourable remedy results.** P-2026-33 and P-2026-39
  report results favourable to a remedy, P-2026-41 and P-2026-42 mainly results
  that are not. None compares a remedy with the unchanged AI-assisted workflow on
  intake time with later understanding or detection; the non-favourable
  results are non-significant differences except the rises in reviewers' page
  time (6.7%) and in time in review (5.5%, p = .029) in Maddila et al.'s first
  trial, where the comparator is review without AI patches; and the favourable RADAR result is predicted by selection as well. None is entered as `Supports` or `Weakens`.

## Independence families

Existing labels are kept: `xu-oss-did` (P-2025-03), `kazemitabaar-novice-rct`
(P-2023-03), `gardella-pairing-study` (P-2026-10) and `aidev-agent-prs`
(P-2026-32 and P-2026-35, which analyse the public AIDev dataset that the
DES-1 rows with this label use). Nine labels are new:
`copilot-review-maintainer-panel` (P-2026-31), `meta-internal-telemetry`
(P-2026-33 and P-2026-42, one firm's internal telemetry),
`fang-chat-log-repositories` (P-2026-34), `khojah-label-eye-tracking`
(P-2026-36), `collante-chatgpt-pr-comparison` (P-2026-37),
`martin-lopez-comprehension-crossover` (P-2026-38), `ivie-explanation-experiment`
(P-2026-39), `tufano-automated-review-experiment` (P-2026-41) and
`singh-hint-writing-study` (P-2026-11). P-2026-38 and P-2026-41 share authors
and a grant and are separate experiments with different tasks and samples;
neither brief states whether any participant took part in both; they keep
separate labels. No new row is `Supports` or `Weakens`, so no family
count changes.

## Strength (E6) and caps (E3)

Every new row was rated twice, blind
([record](issue-177-2026-12-25-hum3-matrix-update-strength-rating.md)): 29 of 29
pairs agree. 26 rows are `Weak`; three are `Moderate` (P-2026-38 for the
premise and for the mechanism, P-2026-10 for the mechanism). There is no
disagreement to resolve. The record states its limits; the main one is that
the raters read whole briefs, which carry the intake's direction judgments.

**Caps.** When the two Meta studies were registered, their briefs left open
whether the E3 cap covers a firm studying its own internal tool on its own
employees. On 2026-12-25 the maintainer chose "Cap both at Weak" on a decision
card that set out the rule, the two earlier extensions and the facts of the
two studies. The rule text now names both as decided cases. Their six rows
are `Weak` by derivation too, so the cap changes no value here.

## Pre-registration (E5)

The criteria are those of the
[retrospective record of 2026-12-17](issue-177-2026-12-17-hum3-preregistration.md),
unchanged. The eleven sources of the HUM-3 intake were found by the search of
2026-12-21, after that record; the four earlier sources were known. The
premise matrix keeps its line (`record: retrospective`), because its one
`Supports` row was known when the record was written. The mechanism and
remedy matrices are `Open` with certainty `Not assessed` and need no line.

## Checks

`python3 tools/hypothesis_register.py build`; `python3 -m tools.repository_validator`;
`python3 -m tools.evidence_state_check`; Repository Intelligence build and
verify; the unit tests. Every number in the card's new section was checked by
script to occur in the brief of the source it is attributed to.

## Corrections after independent review 1

[Review 1](issue-177-2026-12-25-hum3-matrix-update-review-1.md) (2026-12-25,
`claude-sonnet-5-6`, head `96ecb4a`) returned `Corrections required`. It agreed
with the direction and strength of all 29 rows, the counts and the three
verdicts, and found nine material defects in prose: six in the card's new
section and the register sentence (M1 to M6), one in eleven briefs (M7) and
two in this record (M8, M9). All nine are applied with the reviewer's
replacement text, in every place named. The rating record gains the note the
reviewer asked for under M4 and is otherwise unchanged.

Of the seven non-material points, three are applied as written (1, the three
dated sentences; 3, the family sentence; 5, one label for the AIDev dataset:
`aidev-dataset` becomes the existing `aidev-agent-prs`, so nine labels are
new, not ten). Two are applied with the author's wording: point 2 (the Fang bullet now says there is no
comparison group and that the pull-request rise is not reliable in the
time-series models, both from the brief) and point 4 (the brief says "on the
model's log scale", so the card says that and not "on the model's scale").
Point 6 (dated sentences in the briefs' first sections, and the Maddila
brief's sentence that precedes the recorded decision) is not applied: those
sentences are dated or are followed by the decision. Point 7 is the work
record's value, set when the outcome is recorded.

No row, direction, strength, count of rows or verdict changed.

**Left open by review 1.** The reviewer checked each row against the brief,
not against the original, and says that `governance/integration-audit.md` asks
the cluster's independent review for both. The check against the originals is
left to the final review of #177 (AC-8).

## Corrections after independent review 2

[Review 2](issue-177-2026-12-25-hum3-matrix-update-review-2.md) (2026-12-25,
`claude-sonnet-5-6`, head `3bc94ec`, a check of the corrections after review 1)
returned `Corrections required`. It found review 1's nine material findings
applied and one material defect left (F1): the sentence of this record that
review 1 had supplied under M8 counted one significant unfavourable result in
Maddila et al.'s first trial where the brief has two. F1 and the four
non-material points (N1 and N2 in this record, N3 and N4 in the card) are
applied with the reviewer's replacement text. No row, direction, strength,
count of rows or verdict changed.

This was the second `Corrections required` on this change, so under the round
limit of `governance/independent-review.md` the next step was the
maintainer's. On 2026-12-25 the maintainer chose "Fix, then one short check"
on a decision card in the project thread.

## Independent review against the originals (review 4)

After the PR was opened, an automated review comment on the PR pointed out
that reviews 1 to 3 had opened no original, while
`governance/independent-review.md` has the reviewer open the originals itself
and `governance/integration-audit.md` (*Hypothesis register rows*) has the
cluster's independent review check each row against the brief and the
original. The check that had been left to AC-8 was therefore done before
merge, on head `aadf050`, in three parts by `claude-sonnet-5-6` (2026-12-25):

- [part A](issue-177-2026-12-25-hum3-matrix-update-review-4-part-a.md):
  P-2026-31, P-2026-32, P-2026-33, P-2026-34 and P-2025-03;
- [part B](issue-177-2026-12-25-hum3-matrix-update-review-4-part-b.md):
  P-2026-35, P-2026-36, P-2026-37, P-2026-38 and P-2023-03;
- [part C](issue-177-2026-12-25-hum3-matrix-update-review-4-part-c.md):
  P-2026-39, P-2026-41, P-2026-42, P-2026-10 and P-2026-11.

Each part opened all five of its originals and returned `Confirmed` with no
material finding. The parts list twelve non-material points (five in part A,
three in part B, four in part C). None is applied here: after `Confirmed`
only a record-only commit may follow, and this commit changes only records.
They are carried to the next change of the card (AC-8); part B's N3 concerns
the brief of P-2023-03, which is `Verified`, and part A's N3 raises a possible
further row, which is the maintainer's choice. The reviewer model is the same
as in reviews 1 to 3 and blind rater A; values that appear only in figures
were checked only in part.

## Open items for the maintainer (none blocks this PR)

1. P-2026-40: a copy of the later journal version, or an allowed host.
2. The two readings of originals named above (P-2025-01; P-2026-14, §5.3).
3. No rater or reviewer is outside the Claude family.
4. The check of the new rows against the originals was done in review 4
   (above). Its twelve non-material points are open for AC-8.
