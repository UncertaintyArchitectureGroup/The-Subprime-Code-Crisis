# Issue #177 (HUM-3): closing wording of the card — implementation record

Date: 2026-12-25. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-7 follow-up and AC-8). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-hum3-closing`, from `main` at `a3e9d49`.
Primary flow: hypothesis card wording under `governance/hypothesis-evaluation.md`.
No matrix row, strength, independence family, count, verdict or source state
changes.

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`, in the
hypothesis-steward role). It is not an independent review.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-8; #143.
- Role: the calling session (`claude-fable-5-2`) as `hypothesis-steward`. The
  reviewer runs on a model that did not write this change.
- Maintainer approval: the maintainer approved #177 with this plan and merged
  the matrix update (PR #227) on 2026-12-25; its record carried the
  non-material points of review 4 to this step.
- Files in scope: `research/hypotheses/HUM-3/card.md` and `state.toml`; the
  generated `report/appendices/mechanism-hypotheses.md`; `CHANGELOG.md`;
  `governance/memory.md`; this record; the review record; the work record; RI
  output.
- Evidence review required: no new source. Integration audit: no source use
  is added or removed; the register is a non-resetting `Current use` path.
- Substantive-change discussion: not triggered; no rule changes.

## What changed

Review 4 of the matrix update (parts
[A](issue-177-2026-12-25-hum3-matrix-update-review-4-part-a.md),
[B](issue-177-2026-12-25-hum3-matrix-update-review-4-part-b.md) and
[C](issue-177-2026-12-25-hum3-matrix-update-review-4-part-c.md)) listed twelve
non-material points. Nine are applied to the card with the reviewers'
replacement text (A-N3 was reworded after independent review 1, see below),
each checked against the source's brief before it was applied:

| Point | Source | Change in the card |
| --- | --- | --- |
| A-N1 | P-2026-33 | The lower revert and incident rates are those of the diffs RADAR reviewed |
| A-N2 | P-2026-34 | The commit figures are means; the negative commit trend in the time-series models is not significant in the main cohort and is in the validation cohort |
| A-N3 | P-2025-03 | The mechanism text names the fall in core contributors' commits beside their reviews (no change detected; point estimate +6.5%) as a neighbour of displaced work; no row is added |
| A-N4 | P-2026-31 | The merge-time hazard ratios compare pull requests the AI reviewer reviewed with those it did not |
| B-N1 | P-2026-35 | Inline comments per review fall from 1.01 to 0.79 across experience deciles |
| B-N2 | P-2026-37 | Names the three shorter times and the phase where no difference was detected |
| C-N1 | P-2026-36, P-2026-39, P-2026-41 | "do not vary the amount of code under study" replaces "hold the volume fixed" |
| C-N2 | P-2026-42 | Adds the second trial's page time and time in review, where no difference was detected |
| C-N3 | P-2026-11 | Adds that 55 students were analysed after matching |

Three are not applied:

- A-N5 (P-2025-03: a control for the contributor's own pull-request count in
  Tables 11 and 12). The brief does not record that control for those tables,
  so the sentence could not be checked against the brief; the record of
  2026-12-17 already lists it as open.
- B-N3 (P-2023-03: an exclusion rule for the post-tests, to be added to the
  brief). The brief is `Verified` and the source is unchanged; adding a finding
  to it is a correction under Flow D, not card wording.
- C-N4 gives observations without replacement text.

Two further changes follow from AC-7 (per-node lines posted in #147, #148 and
#149 on 2026-12-25):

- In the card's table *Handoffs to assess*, the cell of the requirements
  handoff said the C2 candidates were not yet taken in. It now says that no
  measure of volume per receiver has been identified there, names P-2026-17 as
  a registered experiment with an AI tool for the receiver at that handoff
  (already a `Cannot distinguish` row of the remedy matrix), and says the other
  C2 sources have not been screened systematically for such a measure
  (P-2026-24 and P-2026-25 were considered for the premise on 2026-12-17 and
  have none).
- The card's *Next* paragraph and `state.toml` name the final review and the
  #143 update as the remaining steps, and say that P-2026-40 stays
  `In progress`.

The generated appendix is rebuilt.

## Corrections after independent review 1

[Review 1](issue-177-2026-12-25-hum3-closing-wording-review-1.md) (2026-12-25,
`claude-opus-5-6`, head `4176bef`) returned `Corrections required`. It
confirmed the nine applied sentences against the briefs and, for all but the
sentence about three experiments, against the originals; that sentence it
checked against the briefs only. It found two material defects, both in text
the author had written and not in review 4's text: M1, the statement that the
other C2 sources had not been screened contradicted the record of 2026-12-17,
which had considered P-2026-24 and P-2026-25 for the premise; M2, the reason
for not applying B-N3 named Flow C where the status model has Flow D. Both are
applied with the reviewer's replacement text (M1 in the card, this record and
the changelog; M2 in this record), and so are its three non-material points
(N1 and N2 in the card, N3 in the work record). With N1, the A-N3 sentence no
longer has review 4's exact wording: it says that no change is detected in
core contributors' formal reviews. The paragraphs above describe the change
as corrected. No row, strength or verdict changed.

## Corrections after independent review 2

[Review 2](issue-177-2026-12-25-hum3-closing-wording-review-2.md) (2026-12-25,
`claude-opus-5-6`, head `ac1c3e3`, a check of the corrections after review 1)
returned `Corrections required`. It found review 1's five points applied
exactly and the replaced statements true, and one material defect left (M1):
the bullet of this record about the card's *Next* paragraph had not been
updated with review 1's N2. M1 and the two non-material points (N1 in this
record, N2 in the work record) are applied with the reviewer's replacement
text. No card text, row, strength or verdict changed.

This was the second `Corrections required` on this change, so under the round
limit of `governance/independent-review.md` the maintainer decided how to
proceed: on a decision card posted in the project thread, the maintainer chose
"Fix, then one short check" on 2026-12-25. Independent review 3 is that check.

## Checks

`python3 tools/hypothesis_register.py build`; `python3 -m tools.repository_validator`;
`python3 -m tools.evidence_state_check`; RI `build` and `verify`; the
Repository Gate against `origin/main`; the unit tests. Results are in the PR.

## Open items for the maintainer (none blocks this PR)

1. P-2026-40: a copy of the later journal version, or closing AC-6 with that
   limit (asked on 2026-12-25).
2. Readings of the originals of P-2025-01 and P-2026-14, §5.3.
3. A-N5 and B-N3 above; A-N3's possible further row for P-2025-03.
4. No rater or reviewer is outside the Claude family.
