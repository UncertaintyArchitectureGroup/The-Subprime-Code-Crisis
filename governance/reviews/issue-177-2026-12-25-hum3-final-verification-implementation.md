# Issue #177 (HUM-3) final verification of the intake sources — implementation record

Date: 2026-12-25. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-6). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-hum3-verified`, from `main` at `98fd8dc`.
Primary flow: Flow A, final step (integration audit to `Verified`), by the
separate final verification PR path
([status model](../status-model.md#same-pr-final-verification)), for eleven of
the twelve sources that the HUM-3 intake (batches 1 to 3, PRs #222, #223 and
#225) merged at `Reviewed brief` / `In progress`: P-2026-31, P-2026-32,
P-2026-33, P-2026-34, P-2026-35, P-2026-36, P-2026-37, P-2026-38, P-2026-39,
P-2026-41 and P-2026-42. Model: the
[C2 final verification record](issue-147-2026-12-16-c2-final-verification-implementation.md).

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`). It is not
an independent review. The independent review of the head that carries the
proposed states is to be recorded at
`governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`;
that file stem is the `verification_id` written into the eleven briefs.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-6; #143.
- Role: the calling session (`claude-fable-5-2`), working as
  `hypothesis-steward` for #177. The independent review is by a model that
  wrote neither the briefs (`claude-opus-5-5` for batch 1, `claude-opus-5-6`
  for batches 2 and 3) nor this change.
- Maintainer approval: on 2026-12-21 the maintainer left the order of the
  intake to the calling session; each intake PR said that `Verified` follows in
  a later step; on 2026-12-25 the maintainer merged batch 3 (PR #225, "злив")
  after the calling session had named this step as the next one.
- Selected primary flow: **Flow A — Add source**, final step.
- Files in scope: eleven briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md` (one index sentence);
  `CHANGELOG.md`; `governance/memory.md`; this record; the review records; the
  work record; RI output.
- Source IDs in scope: the eleven listed above.
- Evidence review required: done at intake. Integration audit required: Yes,
  completed here.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model in clean sessions.
- Substantive-change discussion potentially required: not in this change.

## Why a separate PR, why before the matrices, and why eleven

Each intake PR left its sources at `In progress`. The HUM-3 matrix update (AC-6,
second half) comes next, and a matrix may cite only a source that has completed
its flow (`AGENTS.md`, agent roles; hypothesis-steward rule). So the sources are
verified here, in one PR, before any matrix row is written.

**P-2026-40 is left out and stays `In progress`.** A later journal version of
that work is listed in the ASE 2025 Journal-First track under another title
(*ComCat: Expertise-Guided Context Generation to Enhance Code Comprehension*),
and an extract of the listing gives an overall gain of 13.3% where the arXiv v1
that was read gives 12%. The listing host (conf.researchr.org) is refused by
the proxy; arXiv lists only v1; a web search on 2026-12-25 found no other copy.
Its journal and DOI are not known here. The source is verified after that
version is read, which needs a copy from the maintainer or an allowed host.

## What the audit covered

1. **Version check, 2026-12-25** (table below). For the nine arXiv sources the
   abstract page was fetched and its version list compared with the version
   each brief records as read; all nine match. P-2026-32 and P-2026-38: the
   file at the recorded address was fetched again and has the same SHA-256 as
   the copy read.
2. **Every repository use.** A script searched every tracked text file outside
   `governance/` and `CHANGELOG.md` for each Source ID, the authors' surnames or
   the tool name as whole words, the arXiv identifier or DOI, and a title
   fragment. Result for all eleven: the uses are the registry row, the
   `REFERENCES.md` entry, the primary index entry and the source's own brief.
   No file under `report/`, `README.md`, `protocols/` or `research/` names any
   of the eleven. Surname hits elsewhere belong to other sources ("Medappa" and
   "Tunc" in the brief of an earlier paper by the same first author; "Tufano"
   in the briefs of P-2026-08 and of another Tufano paper, in the Requirements
   node and in the generated register, all about other works).
3. **Mentions in other briefs.** Dependence and overlap notes name these
   sources in other briefs of the same intake: P-2026-32 in the P-2026-35 brief
   and P-2026-35 (as candidate H03) in the P-2026-32 brief (same public
   dataset); P-2026-33 in the P-2026-42 brief (same firm, and the model for its
   conflict-of-interest and E3 passages); P-2026-38 in the P-2026-41 brief
   (shared authors and grant); P-2026-34 in the P-2026-40 brief. They state
   shared data, authors or treatment and carry no finding of the named source.
   These mentions are not added to `Current use`, as in #146, #153 and #147.
4. **Claim-to-source trace.** With no report, README, protocol or register use,
   the material uses of each source are its registry row, index entry and
   bibliography entry. Their text was checked against the briefs and originals
   in the three intake reviews, each ending `Confirmed`. Apart from the state
   cells and the two sentences in *Corrections made in this PR*, the registry
   rows, index entries and bibliography entries are byte-identical to the
   merged intake state.
5. **Protocol outcome.** `No protocol change` for every source.

## Version check, 2026-12-25

| Source | Version the brief records as read | Current on 2026-12-25 |
| --- | --- | --- |
| P-2026-31 | arXiv 2611.22793v1 | v1, the only version |
| P-2026-32 | DOI 10.4230/LIPIcs.ESEM.2026.67, PDF sha256 `342b776c023a75dd9a17cf1b0494e6e264c4358340fa48a6e58cdd5cb545ab0f` | same hash |
| P-2026-33 | arXiv 2605.30208v2 | v2 (v1 and v2 listed) |
| P-2026-34 | arXiv 2607.05677v1 | v1, the only version |
| P-2026-35 | arXiv 2606.22721v1 | v1, the only version |
| P-2026-36 | arXiv 2606.26505v2 | v2 (v1 and v2 listed) |
| P-2026-37 | arXiv 2508.11034v2 | v2 (v1 and v2 listed) |
| P-2026-38 | accepted author's version, PDF sha256 `2e228e9af3b2c04e78b1aea325c3e7efb24bd28424bb0cee8d7198f58207c85f` | same hash; the publisher's version was not opened (ieeexplore.ieee.org refused) |
| P-2026-39 | arXiv 2403.02491v1 | v1, the only version; the publisher's version was not opened (dl.acm.org refused) |
| P-2026-41 | arXiv 2411.11401v3 | v3 (v1 to v3 listed) |
| P-2026-42 | arXiv 2507.13499v1 | v1, the only version |

The two unopened publisher's versions are stated limits, not confirmations
that they equal the copies read.

## Quotes and numbers check (E7)

Every one of the eleven briefs carries its own `tools/claim_check.py` run in
its intake record, repeated by the reviewers of that intake. The four edits
below add no quote and no number that is not already in the brief.

## Review state the sources arrive with

All eleven: the last intake review of the merged text was `Confirmed` (review 3
of each batch), after two rounds of corrections in each batch. Every author
and reviewer was a Claude-family model.

## Corrections made in this PR

Review 3 of batch 1 was `Confirmed`; four of its non-material observations,
each with replacement text, were left for this step. All four are applied as
written:

| Observation | Change | Where |
| --- | --- | --- |
| N2 | "both within the period after adoption and measured across all 1,240 repositories, not only the 608." | registry row P-2026-34 |
| N3 | "a falling modelled trend in the source-code churn of AI-related commits within the post-adoption period (total churn rising)" | P-2026-34 brief |
| N4 | "Counts of pull requests reviewed (a throughput count, not arrivals) and of comments per pull request per maintainer therefore rise," | P-2026-31 brief |
| N7 | "neither change reliable in the main-cohort time-series models;" | primary index, P-2026-34 entry |

Not applied: the two optional observations of batch 3, review 1, part B (an
omitted authors' statement in P-2026-41; further small inconsistencies inside
P-2026-42). They came without replacement text and were called "not
findings"; they stay open.

No direction label, strength mark or number of a finding changes.

## Corrections after independent review 1

Review 1 (2026-12-25, `claude-sonnet-5-6`, head `b6c99ef`, three parts) returned
`Corrections required` in every part:
[part A](issue-177-2026-12-25-hum3-final-verification-review-1-part-a.md),
[part B](issue-177-2026-12-25-hum3-final-verification-review-1-part-b.md),
[part C](issue-177-2026-12-25-hum3-final-verification-review-1-part-c.md).
Each part reported, for its own sources, no defect in versions, numbers, quotes,
repository uses or the registry, index and bibliography text. Every material
finding is a sentence in a brief, outside the dated section that the new first
section supersedes, that was untrue at the reviewed head. The proposed state or
this change had made those of A M1, B M1 and C M1 untrue; the bibliography
sentences (A M2) had been out of date since the intake PR added the entries. All
findings and observations with replacement text are applied as written:

| Finding | Applied in |
| --- | --- |
| A M1: "wording observations ... are not applied" is no longer true where N3 and N4 are applied | briefs of P-2026-31 and P-2026-34 |
| A M2: bibliography entry "to be added"; "the only planned use" | briefs of P-2026-32, P-2026-33 (two places) and P-2026-34 |
| A N1 (optional): the same sentence where review 3 left nothing unapplied | briefs of P-2026-32 and P-2026-33 |
| B M1: "No `Verified` state is proposed." becomes "was proposed at intake."; final verification bullet added | briefs of P-2026-35 and P-2026-36 |
| B O1 (optional): final verification bullet | briefs of P-2026-37 and P-2026-38 |
| C M1: "No `Verified` state is proposed." becomes "was proposed at that head." (two places per brief); final verification bullet added | briefs of P-2026-39, P-2026-41 and P-2026-42 |
| C N1: "added in this PR" becomes "added in the batch 3 intake PR (#225)" | the same three briefs |
| C N2: the sentence that opens *Corrections made in this PR* | this record |

Two additions go beyond the reviewers' text, each the same fix applied where
the same defect stood. The final verification bullet is also added to the four
batch 1 briefs, so that all eleven carry it. The C N1 fix is applied to the
four batch 2 briefs with their own PR ("added in the batch 2 intake PR
(#223)"; in the P-2026-38 brief the old words were "in this change"). Part B O2
(the audit is recorded as a list of uses, not as a claim-to-source table) came
without replacement text and is not applied.

No finding, number, quote, direction, strength mark, state or date changed.

## Corrections after independent review 2

[Review 2](issue-177-2026-12-25-hum3-final-verification-review-2.md)
(2026-12-25, `claude-sonnet-5-6`, head `319bca5`, a check of the corrections
after review 1) returned `Corrections required`. It found every review 1
finding applied and the changed brief sentences and state fields in order. Its
two material findings are sentences of this record, in the section above; both
are corrected with the reviewer's text:

- F1: the sentence on the cause of the material findings of review 1.
- F2: "Three additions" becomes "Two additions".

Its optional observation O1 is applied as written in the four batch 1 briefs
("Proposed independent reviewer:" becomes "Independent reviewer:").

This was the second `Corrections required` on this change, so under the round
limit of `governance/independent-review.md` the next step was the maintainer's.
On 2026-12-25 the maintainer chose "Fix, then one short check" on a decision
card in the project thread: apply the reviewer's text, then one more short
review.

## Changes in this PR

- `evidence/SOURCES.md`: the eleven rows move from `In progress` / — to
  `Verified` / 2026-12-25; N2 in the P-2026-34 row. Nothing else in the rows
  changes. The P-2026-40 row is unchanged.
- Eleven briefs: front matter `integration_audit = "Verified"`,
  `last_verified = "2026-12-25"`,
  `verification_id = "issue-177-2026-12-25-hum3-final-verification-review"`
  (`independent_review = "Confirmed"` was already set at intake). A first
  section "Final verification proposal — 2026-12-25, #177 (HUM-3)" is added and
  the integration-status bullet is updated. The dated intake section of each
  brief is kept as history.
- N3 and N4 in two briefs; N7 in the primary index.
- This record; the work record
  `governance/work-records/2026-12-25-issue-177-hum3-final-verification.toml`;
  `CHANGELOG.md`; a dated line in `governance/memory.md`; regenerated
  Repository Intelligence.
- No report, README, `REFERENCES.md`, protocol or register text changes.

## Expected gate behaviour on the head under review

The work record says `independent_review = "Corrections required"` until the
review is recorded, so the Repository Gate is expected to fail on the head
under review by design (status model, automated consistency checks). After
the review, one record-only commit adds the review record, sets the work
record value and regenerates Repository Intelligence; every check is then
rerun. The PR must merge as a merge commit while up to date with `main`.

## Open items for the maintainer (none blocks this PR)

1. **P-2026-40.** A copy of the later journal version, or an allowed host that
   serves it, is needed before this source can be verified.
2. **E3 cap for P-2026-33 and P-2026-42.** Both are studies by Meta staff of
   Meta's own engineers and internal tools. The E3 cap text names decided
   cases only. Whether the cap applies decides the highest strength a matrix
   row may give these sources. Needed before the HUM-3 matrices use them.
3. **Model-diversity check.** Every author and reviewer of this intake is a
   Claude-family model. No human or non-Claude review covers it.
