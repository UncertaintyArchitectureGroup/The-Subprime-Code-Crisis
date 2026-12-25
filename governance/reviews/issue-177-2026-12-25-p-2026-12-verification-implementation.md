# Issue #177 (HUM-3): final verification of P-2026-12 — implementation record

Date: 2026-12-25. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-8). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-p-2026-12-verified`, from `main` at `65a91f8`.
Primary flow: Flow C, final steps (evidence review to `Reviewed brief`,
integration audit to `Verified`) by the separate final verification PR path of
`governance/status-model.md`. Model: the
[final verification of P-2026-40](issue-177-2026-12-25-p-2026-40-verification-implementation.md).

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`). It is not
an independent review.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-8; #143.
- Role: the calling session (`claude-fable-5-2`). The brief's findings were
  written by `claude-opus-5-6`; the reviewer runs on a model that wrote neither
  the brief nor this change.
- Maintainer approval: the maintainer approved #177 with its plan, chose
  "Re-read inside issue 177" on 2026-12-25, and merged the Flow C change
  (PR #233) on 2026-12-25 after it had named this step as the next one.
- Files in scope: the brief of P-2026-12 (front matter, state sections, the
  integration status line, the *Independent review* section, two sentences
  named by Flow C review 2); its row in `evidence/SOURCES.md` (state cells
  only); one phrase of its `REFERENCES.md` entry; the HUM-3 card (two status
  statements), its `state.toml` (`next_action`) and the built register;
  `CHANGELOG.md`; `governance/memory.md`; this record; the review record; the
  work record; RI output.
- Evidence review required: the complete re-review was done in the Flow C
  change; its independent reviews 1 and 2 opened v4, and review 1 also v3.
  Integration audit: yes; see the trace below.
- Substantive-change discussion: not triggered; no rule changes.

## What changed

- P-2026-12 moves from `Needs re-review` / `Needs re-verification` / `—` to
  the proposed `Reviewed brief` / `Verified` / 2026-12-25, with
  `verification_id = "issue-177-2026-12-25-p-2026-12-verification-review"`.
- The brief gains a *Final verification proposal* section; its Flow C state
  section is retitled and marked as history where it names the reset states;
  the integration status line now reports the proposed state, and the
  *Independent review* section reports Flow C reviews 1 and 2.
- The four non-material points of Flow C review 2 are applied with the
  reviewer's text: N1 ("revert rates" in `REFERENCES.md`), N2 ("no increase
  in the revert share is detected" in the brief), N3 (the brief's review
  note; one sentence is added to it for review 2, which N3's text could not
  yet name), N4 ("+0.410 in the baseline model, against +0.354").
- Two status statements in the HUM-3 card are updated: the premise paragraph
  no longer says the source is `Needs re-verification`, and *Next* says the
  source was re-read and verified again; `next_action` in `state.toml`
  follows. No verdict, row, direction or strength changes anywhere.
- The registry row's two state cells and date change; its citation and
  summary do not.

## Why the states can move

- **Evidence review.** The brief was rewritten from arXiv v4 in the Flow C
  change (PR #233). Its independent review 1 (`claude-sonnet-5-6`, v4 read
  whole, v3 compared) confirmed the numbers, quotes, locators, version facts
  and the basis of all ten matrix rows, and found two material errors in the
  brief, both applied; review 2 returned `Confirmed` for head `7fbe9db`.
- **Version check (2026-12-25).** The arXiv listing gives v4 (1 December
  2026) as the latest version and no journal reference. Flow C review 1
  fetched the listing; Flow C review 2 fetched only the v4 PDF. The first
  final verification review fetched the listing again.
- **Limits**, unchanged: v1, v2 and the authors' code repository were not
  opened; figure values in the brief are read by eye; no reviewer is outside
  the Claude family.

## Independent review 1 of this change and the corrections

Review 1 (2026-12-25, `claude-sonnet-5-6`, clean session, head `002181e`,
the arXiv listing and v4 opened): **Corrections required**;
[record](issue-177-2026-12-25-p-2026-12-verification-review-1.md). It found
no error in the source facts, the proposed state or any matrix row,
direction, strength or verdict, and checked the four changed sentences and
a sample of eighteen items against v4. Its findings:

1. M1: this record said both Flow C reviews saw the version check; only
   Flow C review 1 fetched the listing. Replaced with the reviewer's text.
2. C1 (the record name) is met differently. The reviewer proposed to move
   the `verification_id` to a record named `…-verification-review-2`. As in
   the final verification of P-2026-40, the first review is filed instead as
   `…-verification-review-1.md` and the `verification_id` keeps naming
   `…-verification-review.md`, the record of the confirming review. The
   brief's proposal section now also names review 1 of this change and its
   outcome.
3. N1 (wording of one bullet above) and N2 (the P-2026-20 brief names this
   source in its dependence note; added to the trace and to the brief's list
   of uses) are applied with the reviewer's text. N3 is applied: the work
   record's changelog reason no longer ends "pending independent review".

## Integration audit trace (2026-12-25, final tree)

Search for `P-2026-12`, `He et al.` and `2607.01904` over the tracked text
files:

| Location | Kind | Result |
| --- | --- | --- |
| `evidence/SOURCES.md` | registry row | cites v4, agrees with the brief; state cells changed here |
| `evidence/primary/README.md` | index line | agrees with the brief |
| `REFERENCES.md` | bibliography entry | cites v4; one phrase tightened here (N1) |
| HUM-3 matrices (premise, mechanism, remedy) | three rows | basis the same in v4 (Flow C review 1); unchanged |
| COD-1 (two rows), COD-2, REV-1 (two rows), REV-2 (two rows) matrices | seven rows | basis the same in v4 (Flow C review 1); unchanged |
| `research/hypotheses/HUM-3/card.md` and the generated register | prose | true of v4 (Flow C reviews); two status statements updated here |
| `research/hypotheses/nodes/COD.md`, `REV.md`, `register.md` | prose | true of v4 (Flow C review 1); unchanged |
| `evidence/primary/2026-agarwal-spec-driven-development-practice.md` | dependence note (two mentions) | shared authorship, true of v4; unchanged |
| `CHANGELOG.md`, `governance/memory.md` | dated history | new entries added |
| Records under `governance/` | merged records | unchanged |

No README, map, protocol or report chapter names the source. Protocol
outcome: no protocol change.

## Checks

`python3 -m tools.repository_validator`; `python3 -m tools.evidence_state_check`;
register build and check; RI `build` and `verify`; the Repository Gate against
`origin/main`; the unit tests. Results are in the PR.

## Open items for the maintainer (none blocks this PR)

1. The model-diversity check for HUM-3 is unavailable and needs the
   maintainer's decision before #177 closes.
2. Acceptance of #177 (AC-8).
