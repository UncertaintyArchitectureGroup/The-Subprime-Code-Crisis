# Issue #177 (HUM-3): corrections after the final review, and the reset of P-2026-12 — implementation record

Date: 2026-12-25. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-8). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-closing`, from `main` at `9c68019`. Primary flow: corrections
after an independent review of a hypothesis card (wording; no assessment), with
the first step of Flow C for one source (state reset only).

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`). It is not
an independent review.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-8; #143.
- Role: the calling session (`claude-fable-5-2`) as `hypothesis-steward`; the
  reviewers run on a model that did not write this change.
- Maintainer approval: the maintainer approved #177 with its plan, merged its
  last change (PR #231) on 2026-12-25 and on the same day chose "Full final
  review first" on a decision card about how to close the issue. Where the
  re-review of P-2026-12 is done (inside #177 or in its own issue) was put to
  the maintainer on a second decision card on 2026-12-25; this change does
  not depend on the answer.
- Files in scope: `research/hypotheses/HUM-3/card.md`,
  `research/hypotheses/HUM-3/state.toml`, the generated
  `report/appendices/mechanism-hypotheses.md`; the brief of P-2026-12 (front
  matter and a dated note) and the state cells of its registry row;
  `CHANGELOG.md`, `governance/memory.md`, this record, the review records,
  the work record, RI output. Outside the repository: the per-node comments
  in #147 and #148.
- Evidence review: not done here. P-2026-12 is reset and awaits its Flow C
  re-review. Integration audit: not done here for the same reason.
- Substantive-change discussion: not triggered; no rule changes.

## The final review

The maintainer asked for a full final review before closing. It ran on `main`
at `9c68019` in four parts, each by `claude-sonnet-5-6` in a clean session:

- [part A](issue-177-2026-12-25-hum3-final-review-part-a.md): the card as a
  whole, the derivation of the verdicts (E1 to E8), the rating of record of
  all 49 rows, families, counts, the register skeleton and the acceptance
  checks; no original needed;
- [part B](issue-177-2026-12-25-hum3-final-review-part-b.md): the rows of
  2026-12-17 from P-2026-12, P-2025-11, P-2026-04 and P-2026-16;
- [part C](issue-177-2026-12-25-hum3-final-review-part-c.md): the mechanism
  rows of 2026-12-17 from P-2025-02, P-2026-05, P-2026-14 and P-2026-15;
- [part D](issue-177-2026-12-25-hum3-final-review-part-d.md): the remedy rows
  of 2026-12-17 from P-2026-13, P-2024-03, P-2026-08, P-2026-17 and P-2026-07,
  and the per-node comments of AC-7.

Each part returned `Corrections required`. No part found a wrong row
direction, row strength, count or verdict. Ten originals were opened (one in
part B, four in part C, five in part D). Three originals of part B were not
opened, because the session proxy refuses their hosts: P-2025-11, P-2026-04
and P-2026-16; their rows were reviewed against the briefs only.

## What changed, by finding

Every fix uses the reviewer's replacement text, except where a difference is
stated.

1. **Part A, M1** (handoff table one-sided): the self-check cell and the
   code-to-review cell of *Handoffs to assess* now also list the results that
   are null, mixed or without a rise. Both replacement texts were checked
   against the card's reviewed prose, which carries each figure.
2. **Part A, M2** (*Next* paragraph and `state.toml` named a finished step):
   applied with different text. The reviewer's replacement names "the final
   review and the maintainer's acceptance"; since part B found a superseded
   source, the paragraph and `next_action` now name what actually remains:
   the Flow C re-review of P-2026-12 and the maintainer's acceptance. The final
   review is no longer named as remaining, as part A allowed for a change that
   lands after confirmation.
3. **Part B, finding 1** (P-2026-12 has an arXiv v4 of 1 December 2026; the
   repository described v3 as current): the registry row and the brief's front
   matter are reset to `Needs re-review` / `Needs re-verification` / —; the
   brief gains a dated section at its top; the card's premise paragraph says
   that its figures are from v3 and that v4 awaits re-review. The author
   confirmed on the arXiv abstract page that v4 exists and is dated 1 December
   2026. The reviewer's one-sentence note for the brief is kept and extended
   with the state sentence and the origin of the finding. The Flow C re-review
   itself is not part of this change.
4. **Part B, finding 2** (the premise paragraph omitted the firm's goal of
   doubling merged pull requests per engineer): applied. The brief records the
   goal and its date.
5. **Part C, finding 1** (P-2026-05 measured a quiz on the newly used library,
   not understanding of one's own work): applied.
6. **Part D, M1** (the requirements handoff's intake cell said unmeasured,
   while P-2026-17 records inspection time): applied.
7. **Part D, M5** (the card asserted that Broccia et al.'s documents were not
   produced by AI): applied.
8. **Part D, M6** (a non-significant result worded as no benefit): applied in
   the HUM-3 card. The same phrase in `research/hypotheses/nodes/REV.md` is
   another card's text and is left to that card's next change.
9. **Part D, M2 and M3** (the per-node comment in #147) and **M4** (the one in
   #148): both comments were edited on GitHub with the reviewer's text, each
   with a dated edit note.

No row, direction, strength, count or verdict changes. The matrices are
untouched.

## Not applied, with reasons

- Part A: N1 (naming `imprecision` among the premise's downgrades), N2 (a
  repository-wide reading of the pre-registration line for `Open` matrices)
  and N3 (two further rivals in part 3) are judgment or rule questions for the
  maintainer; N4 and N5 are limits of merged records or earlier maintainer
  choices.
- Part B: non-material points 1 and 7 belong to the Flow C re-review of
  P-2026-12; 2 to 6 and 8 do not change a row and are carried with it.
- Part C: N1 offers an optional card wording and would otherwise change a
  brief; N2 and N3 would change briefs under their own flow. N4 reports what
  §5.3 and Figure 8 of P-2026-14 contain (four exploratory regressions among
  agent users, all four intervals including zero by the reviewer's reading of
  the figure); the card's sentence that this reading is still to do is left,
  because the brief has not been updated.
- Part D: N1 and N4 are wording improvements outside the findings; N2 and N3
  concern briefs.

## Check of the corrections, and the round limit

The [check of the corrections](issue-177-2026-12-25-hum3-final-review-check-1.md)
(2026-12-25, `claude-sonnet-5-6`, head `3f62c87`) found every correction above
applied and true, both issue comments corrected, the reset consistent and no
row, direction, strength, count or verdict changed. It returned
`Corrections required` for one material finding (M1): the registry row of
P-2026-12 was reset without naming arXiv v4. This was the second
`Corrections required` on this change, so under the round limit the next step
was the maintainer's; on 2026-12-25 the maintainer chose "Fix and open the PR"
on a decision card. Applied after that choice, with the reviewer's text and
**not independently checked**:

- M1: the registry citation cell now names v4 as not yet reviewed;
- N2: the last sentence of the brief's dated note;
- N3: three sentences of this record;
- N4: the card's *Next* paragraph also names the maintainer's decision on the
  unavailable model-diversity check.

Not applied: N1 (a version note in the Code and Review cards), because the
maintainer decided on 2026-12-25 that the Flow C re-review of P-2026-12 is
done inside #177 as the next step, and its integration audit covers every
use in those cards; until then the reset is stated in the registry, the brief
and the HUM-3 card. N5 and N6 are optional wording points. N7 (the count of
`Verified` sources in #143 and the two issue comments) is handled after
merge.

The recorded outcome of this change is therefore `Corrections required`.

## Open for the maintainer

1. **P-2026-12, Flow C.** The source also has rows in COD-1 (`Weakens`),
   COD-2, REV-1 (`Supports` / `Moderate` in the review-process component) and
   REV-2. Its re-review therefore bears on C1 as well as on HUM-3.
2. **Model diversity.** Part A notes that `governance/independent-review.md`
   asks for a check outside the Claude family for a verdict of at least
   `Provisional support`, or a record that it is unavailable with a maintainer
   decision. No such check exists for HUM-3, and the author found no recorded
   decision either. All raters and reviewers of #177 are Claude-family models.
3. Readings of the originals of P-2025-01 and, formally, P-2026-14 §5.3; the
   three originals that could not be opened in part B; non-material points of
   the reviews of PR #227, PR #228, PR #230 and of this final review; the
   publisher's PDF of P-2026-40.

## Checks

`python3 tools/hypothesis_register.py build`; `python3 -m tools.repository_validator`;
`python3 -m tools.evidence_state_check`; Repository Intelligence build and
verify; the Repository Gate against `origin/main`; the unit tests. Results are
stated in the PR opened for this branch.
