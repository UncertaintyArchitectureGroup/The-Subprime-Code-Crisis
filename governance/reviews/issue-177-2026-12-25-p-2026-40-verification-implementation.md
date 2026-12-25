# Issue #177 (HUM-3): final verification of P-2026-40 — implementation record

Date: 2026-12-25. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-6). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-p-2026-40-verified`, from `main` at `3d6f4df`.
Primary flow: Flow C, final steps (evidence review to `Reviewed brief`,
integration audit to `Verified`) by the separate final verification PR path of
`governance/status-model.md`. Model: the
[final verification of 2026-12-25](issue-177-2026-12-25-hum3-final-verification-implementation.md)
for the other eleven sources of the HUM-3 intake.

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`). It is not
an independent review.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-6; #143.
- Role: the calling session (`claude-fable-5-2`). The brief's findings were
  written by `claude-opus-5-6`; the reviewer runs on a model that wrote neither
  the brief nor this change.
- Maintainer approval: the maintainer approved #177 with its plan, supplied the
  journal version on 2026-12-25 so that this source could be verified, and
  merged the Flow C change (PR #229) on 2026-12-25 after it had named this
  step as the next one.
- Files in scope: the brief of P-2026-40 (front matter, state sections, the
  integration status line, the *Independent review* section); its row in
  `evidence/SOURCES.md` (state cells only); the HUM-3 card
  (`research/hypotheses/HUM-3/card.md`, two status statements), its `state.toml`
  (`next_action`) and the built register
  (`report/appendices/mechanism-hypotheses.md`); `CHANGELOG.md`;
  `governance/memory.md`; this record; the review record; the work record; RI
  output.
- Evidence review required: the complete re-review was done in the Flow C
  change; its independent reviews 1 and 2 opened both versions. Integration
  audit: yes; see the trace below.
- Substantive-change discussion: not triggered; no rule changes.

## What changed

- P-2026-40 moves from `Needs re-review` / `Needs re-verification` / `—` to
  the proposed `Reviewed brief` / `Verified` / 2026-12-25, with
  `verification_id = "issue-177-2026-12-25-p-2026-40-verification-review"`.
- The brief gains a *Final verification proposal* section; its Flow C state
  section is retitled and marked as history where it names the reset states.
  No finding, number, hypothesis judgment or strength mark changes. After
  review 1 of this change, one sentence on the authors' interpretation and one
  on a limit are reworded with the reviewer's text (N1, N2).
- After review 1 of this change, two status statements about P-2026-40 in the
  HUM-3 card are updated, with `next_action` in its `state.toml` and the
  register built from the card. No verdict, row or strength changes there.
- The registry row's two state cells and date change; its citation and summary
  do not.
- No matrix row is added. Whether P-2026-40 becomes a row of the HUM-3 remedy
  matrix is a later step with its own blind rating.

## Why the states can move

- **Evidence review.** The brief was rewritten from the journal version in the
  Flow C change. Independent review 1 of that change (`claude-sonnet-5-6`, both
  versions opened) found the numbers, tables, bibliographic facts, hypothesis
  judgments and strength marks to match the originals, and eight findings in
  sentences, all applied. Review 2 found those corrections applied and true,
  and one inaccurate reason in a record note, which was replaced. Under the
  round limit the maintainer chose to open that PR without a further check, so
  the text changed after review 2 (in the brief, one replaced note, three
  wording points and the added sentences that report review 2) has not been independently checked. The confirming review of this
  change covers that text.
- **Version check (2026-12-25).** The arXiv abstract page lists v1 only and no
  journal reference (seen by independent review 1 of the Flow C change). The
  journal version read is the maintainer's print of the publisher's page of
  the same date. `dl.acm.org` and `doi.org` are refused by the session proxy
  and were not requested, so a later correction notice on the publisher's
  page, if any, would not have been seen.
- **Known limits of the copy**, unchanged: Figures 2, 3, A1 and A2 are not
  rendered; the reference list, author information and publication history
  are not expanded; no funding, conflict or peer-review statement is in the
  copy. No finding rests on a part that is not legible.

## Independent review 1 of this change and the corrections

Review 1 (2026-12-25, `claude-sonnet-5-6`, clean session, head `52ac346`, both
originals opened): **Corrections required**;
[record](issue-177-2026-12-25-p-2026-40-verification-review-1.md). It found
the brief's findings, numbers, tables, bibliographic facts, hypothesis
judgments and strength marks to hold against the originals, and the text
changed after Flow C review 2 applied exactly. Its three findings are applied
with the reviewer's text:

1. The HUM-3 card (two statements), `state.toml` (`next_action`) and the built
   register no longer say that P-2026-40 is not `Verified` or stays
   `In progress`. With this, the work record's `report` line under
   non-applicable surfaces is removed and its flow line, the changelog entry,
   the handoff line, the files in scope, the audit trace row and open item 2
   are updated as the review states.
2. The two sentences of the brief on what those files say are replaced, and
   `state.toml` is named there.
3. The count of the text left unchecked after Flow C review 2 is corrected.

Of its optional points, N1 and N2 are applied with the reviewer's text after a
check against the journal text (§5.2.3: "This could be because"; §5.3: the
single-comment task names the held-out test data, the whole-file task says
snippets were selected "in the same way"). N3 is not applied: the condition it
would drop holds until a review is `Confirmed`.

## Integration audit trace (2026-12-25, final tree)

Search for `P-2026-40` and `Grandel` over the tracked text files:

| Location | Kind | Result |
| --- | --- | --- |
| `evidence/SOURCES.md` | registry row | journal version, numbers agree with the brief; state cells changed here |
| `evidence/primary/README.md` | index line | agrees with the brief |
| `REFERENCES.md` | bibliography entry | agrees with the brief |
| `research/hypotheses/HUM-3/card.md` and the generated register | "P-2026-40 is not a row: it is not `Verified`" | updated in this change: the card's reason is now dated, and its *Next* paragraph and `state.toml` no longer say that P-2026-40 stays `In progress` (those two statements were already out of date after PR #229) |
| `CHANGELOG.md`, `governance/memory.md` | dated history | new entries added |
| Records under `governance/`, Candidate Register files | merged records | unchanged |

No report chapter, README, map, protocol or matrix uses the source. Protocol
outcome: no protocol change.

## Checks

`python3 -m tools.repository_validator`; `python3 -m tools.evidence_state_check`;
RI `build` and `verify`; the Repository Gate against `origin/main`; the unit
tests; `python3 tools/claim_check.py` on the brief against the journal text.
Results are in the PR.

## Open items for the maintainer (none blocks this PR)

1. The publisher's PDF would settle what the HTML print does not show.
2. The decision on a remedy-matrix row for P-2026-40.
3. No reviewer is outside the Claude family.
