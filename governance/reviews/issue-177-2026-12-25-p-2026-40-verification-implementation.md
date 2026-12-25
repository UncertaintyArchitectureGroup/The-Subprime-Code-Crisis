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
  `evidence/SOURCES.md` (state cells only); `CHANGELOG.md`;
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
  No finding, number, hypothesis judgment or strength mark changes.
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
  the text changed after review 2 (one note and three wording points in the
  brief) has not been independently checked. The confirming review of this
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

## Integration audit trace (2026-12-25, final tree)

Search for `P-2026-40` and `Grandel` over the tracked text files:

| Location | Kind | Result |
| --- | --- | --- |
| `evidence/SOURCES.md` | registry row | journal version, numbers agree with the brief; state cells changed here |
| `evidence/primary/README.md` | index line | agrees with the brief |
| `REFERENCES.md` | bibliography entry | agrees with the brief |
| `research/hypotheses/HUM-3/card.md` and the generated register | "P-2026-40 is not a row: it is not `Verified`" | the first half stays true; the reason, and the card's *Next* paragraph and `state.toml`, which say that P-2026-40 stays `In progress`, become outdated with this change and are corrected when the row decision is made (the card is not in this PR's scope) |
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
2. The HUM-3 card sentence on why P-2026-40 is not a row, and the decision on
   a remedy-matrix row.
3. No reviewer is outside the Claude family.
