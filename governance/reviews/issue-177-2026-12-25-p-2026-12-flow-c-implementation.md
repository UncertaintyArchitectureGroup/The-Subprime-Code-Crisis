# Issue #177 (HUM-3): Flow C re-read of P-2026-12 from arXiv v4 — implementation record

Date: 2026-12-25. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-8). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-p-2026-12-flow-c`, from `main` at `380e701`. Primary flow:
Flow C for a changed version of a registered source (same Source ID, states
reset, version history kept, full re-review).

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`, the calling
session; the brief was rewritten by a `source-reviewer` session on
`claude-opus-5-6`). It is not an independent review.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-8; #143.
- Role: `source-reviewer` (`claude-opus-5-6`) for the brief; the calling
  session (`claude-fable-5-2`) as `hypothesis-steward` for the shared files
  and records. The reviewer runs on a model that wrote neither.
- Maintainer approval: the maintainer approved #177 with its plan and on
  2026-12-25 chose "Re-read inside issue 177" on a decision card about where
  the updated study is re-read.
- Files in scope: `evidence/primary/2026-he-enterprise-2x-mandate.md`; the
  row of P-2026-12 in `evidence/SOURCES.md`; its line in
  `evidence/primary/README.md`; its entry in `REFERENCES.md`;
  `research/hypotheses/HUM-3/card.md` and `state.toml`; the generated
  `report/appendices/mechanism-hypotheses.md`; `CHANGELOG.md`,
  `governance/memory.md`, this record, the review record, the work record,
  RI output.
- Evidence review: the brief was rewritten from the original (arXiv v4, whole
  PDF text; v3 whole, for the comparison). State stays `Needs re-review`.
- Integration audit: every use of the source was compared with v4 (table in
  the brief, *Repository locations using the source*). State stays
  `Needs re-verification`, `Last verified` —.
- Substantive-change discussion: not triggered; no rule changes.

## What was read

Both versions were fetched from arxiv.org on 2026-12-25 (HTTP 200) and read
whole: v4 (listed 1 December 2026; PDF SHA-256 prefix `3a72cd9584da0db1`)
and v3 (listed 10 November 2026; prefix `93ce175ade29f909`). v1 (2 July 2026)
and v2 (27 October 2026) were not opened. The authors' code repository was
not opened.

`tools/claim_check.py` on the rewritten brief: against the v4 text, 63 quotes
found and 15 not found, 397 numbers found and 8 not found; the 15 are 12
distinct quotes labelled v3 and found in the v3 text, and the 8 numbers are
v3 values in the differences table, found in v3. No quote is missing from
both texts.

## What changed between v3 and v4

Unchanged: title, authors, abstract, window, sample, Tables I to VI, the
1.46× main estimate, all of the review section (§IV-C), the quality proxies.

Changed, in the authors' explanation of the throughput gain:

- The gain over time no longer grows to 1.99× at nine months; with month
  fixed effects it "levels off after the first month of use".
- The model-release analysis is replaced by a comparison of AI users with
  non-users (joint p = 0.12).
- The shift to automated review is no longer counted as part of the adoption
  effect; it "reached all developers at once".
- A company-level range for the effect of AI, from about 1.5× to 2.09×, is
  new; the authors say their data cannot place the effect within it.
- "A near-doubling is attainable" is gone.

The brief lists all differences in *Differences between v3 and v4*.

## What changed in the repository

- The brief is rewritten with v4 as the version of record. Its two earlier
  state sections are kept as dated history.
- Registry row: citation now names v4, with v1, v2 and v3 as history, and
  corrected dates (v3 is listed 10 November 2026 and v1 2 July 2026; the row
  said 11 November and 3 July); the summary is rewritten from v4.
- `evidence/primary/README.md` line and `REFERENCES.md` entry: v4, v3 as
  history.
- HUM-3 card, three sentences: the version sentence now says the figures
  are the same in v3 and v4 and adds the authors' v4 caution; the sentence
  on pull-request size now names the baseline model (+0.317 log points,
  p < 0.001) and the result with calendar-month fixed effects (+0.11,
  p < 0.10 per pull request; +0.06 per developer), which was in both
  versions and was missing; *Next* names the final verification.
  `state.toml` `next_action` follows.
- No matrix row, direction, strength, count or verdict changes. For each of
  the ten rows in five hypotheses (HUM-3 premise, mechanism, remedy; COD-1
  two rows; COD-2; REV-1 two rows; REV-2 two rows) the finding the row rests
  on is the same in v4. No re-rating was run for that reason.
- States stay reset (`Needs re-review` / `Needs re-verification` / —). The
  evidence-state gate does not accept `Reviewed brief` or `Verified` in the
  change that replaces the cited version; a separate final verification
  change proposes them.

## Independent review 1 and the corrections

[Review 1](issue-177-2026-12-25-p-2026-12-flow-c-review-1.md)
(`claude-sonnet-5-6`, head `e629c32`) returned `Corrections required`. It
opened v4 and v3, confirmed that the basis of each of the ten rows is the
same in both versions, that the premise row can stay `Supports` / `Weak`,
that no re-rating is required, and found two material errors in the brief:

1. The strength checklist said month effects cover all developer-level
   results; they do not cover the baseline model of Table I. Replaced with
   the reviewer's text (two sub-bullets). The base brief carried the same
   error. No mark changes: both sub-bullets are `Minor concern`.
2. The alternative adoption definition (Suppl. D-B) is a union of logs and
   label, not the label in place of the logs. Replaced with the reviewer's
   text.

Non-material points 1 to 7 are applied with the reviewer's wording: the
numerator of the load (estimation sample); "per developer" in the HUM-3 card
sentence; the authors' headline conclusion; revert PRs per developer (1.4×
against 1.8×); the baseline of 2.09× in the registry row; "in their main
analysis" in the changelog; the `REFERENCES.md` wording on quality proxies.
Each added fact was checked against the v4 text before it was applied.
Point 8 (the state name during re-review) is noted by the reviewer only and
is not applied: the validator requires `Needs re-review` in a change that
alters the cited version.

[Review 2](issue-177-2026-12-25-p-2026-12-flow-c-review-2.md)
(`claude-sonnet-5-6`, head `7fbe9db`) returned `Confirmed`, with four
non-material points (N1 to N4: "revert rates" in `REFERENCES.md`; "the
revert share" in the brief; the brief's out-of-date review note; the
comparison value for +0.410). They are not applied here, because after
`Confirmed` only records may change; the final verification change carries
them. The brief's front-matter `independent_review` value is set there too.
Both reviews are by a Claude-family model; neither provides the
model-diversity check.

## Not applied, with reasons

- Two optional clarifications the source-reviewer offered (the wording on
  how the reviewer pool was counted; a clause on the balancing loop in the
  register) are not applied: both are true of v3 and v4 alike and are not
  part of the version change.
- The cards of COD-1, COD-2, REV-1 and REV-2 were compared with v4 but not
  re-assessed; no sentence in them needed a change.

## Open for the reviewer and the maintainer

- The premise row stays `Supports` / `Weak` although v4 weakens the
  attribution of the firm's volume growth to AI. The row rests on load per
  reviewer and pull-request size, which are unchanged; `Cannot distinguish`
  is arguable and is put to the reviewer.
- Readings by eye of v4 Figures 7 and 10 in the brief are the
  source-reviewer's, not the paper's.
- Five small discrepancies inside the paper are reported in the brief and
  not resolved.
- The model-diversity check for HUM-3 is still unavailable and awaits the
  maintainer's decision.

## Checks

Recorded in the pull request after the last commit: repository validator,
evidence-state check, register build and check, RI build and verify,
repository gate against `origin/main`, unit tests.
