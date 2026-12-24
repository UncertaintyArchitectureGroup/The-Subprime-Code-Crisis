# Issue #177, HUM-3 intake batch 2 (mechanism) — Flow A implementation record

Date: 2026-12-21. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-6). Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-177-hum3-intake-batch-2`, from `origin/main` `c0d361b`. Input: the
[HUM-3 Candidate Register](issue-177-2026-12-21-hum3-candidates.json) and its
[discovery report](issue-177-2026-12-21-hum3-discovery-report.md). Model: the
[batch 1 implementation record](issue-177-2026-12-21-hum3-intake-batch-1-implementation.md).

This is the author's record. It was first written before independent review; the sections on corrections were added after each review. It does not
state that anything is verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-6; #143.
- Roles: `source-reviewer` (four sessions on the role's model, opus, one per source; each brief names `claude-opus-5-6` as its primary agent, and the P-2026-38 session also reported that ID in its final message) wrote the briefs from the originals; the calling session
  (`claude-fable-5-2`, working as `hypothesis-steward` for #177) registered
  the sources, wrote the shared files and this record, repeated the
  quotes-and-numbers check and checked by script that each number in the
  registry sentences occurs in the brief. The independent review is by a model
  that authored neither part.
- Maintainer approval: on 2026-12-21 the maintainer left the order of intake
  to the calling session (batch 1 record) and the same day merged batch 1
  (PR #222, "Змержив"). The maintainer also approved, on an environment card,
  opening the host `sscalabrino.github.io`, which serves the author's copy of
  P-2026-38.
- Selected primary flow: **Flow A — Add source**, for four objects.
- Files in scope: four new briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; `governance/memory.md`; this record; the review records; the
  work record; RI output.
- Source IDs in scope: P-2026-35, P-2026-36, P-2026-37, P-2026-38.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model in clean sessions.
- Substantive-change discussion potentially required: not in this change.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
strength ratings for matrix rows, protocols and maps. No matrix row is written.

## Order of the intake

Batch 2 is the mechanism batch announced in the batch 1 record: H03, H17, H08
and H16. Two of them were screened as likely to support part 2 (H03, H16) and
two as likely to weaken it (H17, H08).

## Duplicate and version check against the registry

Each source-reviewer session searched `evidence/SOURCES.md` for the title
words, authors and identifiers of its work; none is registered, in this or
another version. P-2026-35 uses the AIDev dataset, as do the registered
P-2026-02, P-2026-24, P-2026-25, P-2026-27 and P-2026-32; overlap of
repositories or reviewers with those sources was not checked.

## Per-source record

| Candidate | Source ID | Version read | PDF sha256 | Brief |
| --- | --- | --- | --- | --- |
| H03 | P-2026-35 | arXiv 2606.22721 v1, 21 June 2026, 5 pages | `2c6176f628a7ec047f320a4600d49dcc56eafd452318346fca93c4c17ef13471` | `evidence/primary/2026-yu-habituation-at-the-gate.md` |
| H17 | P-2026-36 | arXiv 2606.26505 v2, 30 August 2026, 13 pages | `120a66874e511f7949726b0c9e933944614e2566bb87a9352b23330b3a540ace` | `evidence/primary/2026-khojah-same-scrutiny-more-time.md` |
| H08 | P-2026-37 | arXiv 2508.11034 v2, 13 November 2025, 29 pages | `530fa8cda9e2b07ed0e7c8f0d57fa1c3035123d959c123adc8721a4844b2a556` | `evidence/primary/2025-collante-llms-code-review-process.md` |
| H16 | P-2026-38 | accepted author's version of the IEEE TSE article (DOI 10.1109/TSE.2026.3679627), from the author's site, 14 pages | `2e228e9af3b2c04e78b1aea325c3e7efb24bd28424bb0cee8d7198f58207c85f` | `evidence/primary/2026-martin-lopez-more-code-less-understanding.md` |

All four were fetched with `curl` on 2026-12-21 (arxiv.org; for P-2026-38
`https://sscalabrino.github.io/files/2026/TSE2026MoreCodeLess.pdf`). The
calling session recomputed the four PDF hashes from the files the sessions
left. Not opened (refused by the proxy, one try each, not worked around): the
publisher's version of P-2026-38 (ieeexplore.ieee.org) and its replication
package; the replication packages or scripts of P-2026-35
(anonymous.4open.science), P-2026-36 (zenodo.org) and P-2026-37 (a GitHub
repository outside this session's scope); the ASE proceedings version and the
Chalmers record of P-2026-36. For P-2026-37 the session also opened v1 (sha256
`994d2d7f8ca85c9467095deb3001589ccaa3351cb18a5ab01fd3dcc20af2b5a9`) to compare
the abstract and the phase results.

## Quotes and numbers check (E7)

`python3 tools/claim_check.py <brief> --source <pdftotext copy>`, runs before review 1 by the source-reviewer sessions, repeated by the calling session with the same result; the counts after the corrections are given under *Corrections after independent review 1*.

| Source | Text copy (mode) SHA-256 | Quotes found / not found | Numbers found / not found |
| --- | --- | --- | --- |
| P-2026-35 | (`-raw`) `2c4e8490f55c525c989fdadd8dfb7f8e4a6d2c449a5539c4a56690106e4cde75` | 36 / 0 | 192 / 24 |
| P-2026-36 | (default) `1d1d1fd0c4a0441447716143f00146b8631ce1d34a1df687f2eb500045a32f89` | 39 / 0 | 124 / 23 |
| P-2026-37 | (`-layout`) `20e9e6ed7c6375978912b4442e147fe1f92e6663d680781beb0fc33543146b91` | 41 / 0 | 141 / 0 |
| P-2026-38 | (default) `5bbba024f17c1ac41d2b5e520839d093c343cbdeb4c43712ed57e419df06b4e4` | 48 / 0 | 255 / 7 |

Numbers not found, as checked by hand by the brief authors (the calling
session did not repeat the hand-check of figure readings; the independent
reviewer is asked to sample them):

- P-2026-35: 21 readings off Figure 2 (monthly approval rates and review
  volumes), marked approximate; 2,094 is derived (2,494 − 400); 181 is an issue
  number; one token (12) was not traced by the session.
- P-2026-36: 22 readings off Figures 5 and 6, marked approximate; 181 is an
  issue number.
- P-2026-38: four approximate readings off Figures 1 and 3 (7.5 years, 94%,
  86%, 97%); 68% and 23.3% are derived; 181 is an issue number.

## What the full reads changed against the screening records

- **P-2026-35 (H03).** Screened as likely support for part 2 and as contrary
  to ALT-2. The brief marks parts 1 and 2 and ALT-1, ALT-2, ALT-3 and ALT-5
  `Cannot distinguish` (indirect): the changes are related to reviewer
  experience, not to volume per receiver, and no quality outcome is measured.
  It adds results the record left out (28% of reviewers became less approving;
  only Copilot's interval excludes zero) and seven inconsistencies inside the
  paper.
- **P-2026-36 (H17).** Screened by both arms as weakening "checks less
  deeply". The brief marks part 2 `Cannot distinguish`: volume per reviewer
  was fixed by design and "no change" in thoroughness is an interval that
  includes zero. The record's "20 participants shifted criteria" is wrong (12
  shifted, 20 did not). The paper's "up to 60%" more gaze time does not match
  its own Figure 5 (about 39%).
- **P-2026-37 (H08).** Screened as possibly contrary to "waits longer". The
  brief marks every applicable part and rival `Cannot distinguish` (indirect).
  The record's "review time −33%" is the v1 figure; v2 says 66.7%. The
  comparison pull requests also mention GPT, and use by authors and reviewers
  is pooled.
- **P-2026-38 (H16).** The record's main numbers hold, including the
  professionals-and-researchers subgroup without a detected difference. The
  brief adds results on both sides that the record left out (almost no loss
  for BSc students; closed questions without a detected difference; a larger
  loss in session 1 and on one test-writing task) and marks prediction 3 `Cannot distinguish`, because the clause that
  separates HUM-3 from HUM-1 is not tested.

No brief marks any part of HUM-3 or any rival `Supports` or `Weakens`.

## Decisions and judgment calls

1. **States.** As in batch 1: `Reviewed brief`, integration audit `In
   progress`, and `independent_review = "Corrections required"`, which was a schema placeholder before review 1. Review 1 returned `Corrections required`, so the value now records an outcome; each brief's state paragraph and *Independent review* section say so.
2. **P-2026-38, conflict of interest: `Major concern` before review 1, now `No concern`.** One of nine authors is
   listed with Schneider Electric. The earlier mark rested on a company blog page about
   a copilot that generates PLC code, which the session read only as extracts
   from a web-fetch tool; a direct request was refused by the proxy. Batch 1's
   lesson was that such a mark should rest on what the paper shows or on a
   page that was opened. Under the other reading the mark was `No concern` and every count of major concerns was lower by one. Review 1 was asked to judge.
   Review 1, part B, did not accept the mark: the page is neither opened nor
   registered. The brief now marks `No concern`.
3. **P-2026-36, design class quasi-experimental** (counterbalanced orders;
   random assignment is not stated) and **measurement validity `Major
   concern`**; **conflict of interest `No concern`** (funding stated, no
   vendor link visible).
4. **P-2026-37, conflict of interest `No concern`** on the same rule;
   precision `Major concern` for the phase medians ("significant at 0.05"
   only).
5. **P-2026-35, conflict of interest `Minor concern`** (nothing stated; four
   authors are independent researchers); early-against-late comparison classed
   as descriptive.
6. **Directions.** Parts and predictions marked `Not applicable` rather than
   `Cannot distinguish` (and the reverse) are the brief authors' judgments,
   listed in each session's report and repeated in the review prompts.
7. **Readings off figures** are the brief authors' and marked approximate.
8. **Registry and index wording.** The registry and bibliography sentences are
   the brief authors' proposals; the index sentences were written by the
   calling session from the same proposals. The calling session checked by
   script that each number in the registry sentences occurs in the brief, not
   that every sentence is supported.
9. **Not changed:** the merged P-2026-32 brief and the discovery report still
   call P-2026-35 "candidate H03" and still give the screening readings; they
   are merged records.

## Corrections after independent review 1

Review 1 ran in two clean sessions at head `fe6133f`; both sessions reported
the model `claude-sonnet-5-6`.
[Part A](issue-177-2026-12-21-hum3-intake-batch-2-review-1-part-a.md)
(P-2026-35, P-2026-36) and
[part B](issue-177-2026-12-21-hum3-intake-batch-2-review-1-part-b.md)
(P-2026-37, P-2026-38) both returned `Corrections required`. Both reproduced
the quote and number checks and the PDF hashes and confirmed every direction
for HUM-3 and its rivals. No direction changed. One strength mark changed
(P-2026-38, conflict of interest, `Major concern` to `No concern`), which
lowers every count of major concerns for that source by one.

Applied with the reviewer's text:

- Part A: findings 1 (P-2026-35, ALT-5 cell and the heading of the finding),
  2 (figure reading in the part 1 row), 4 and 5 (P-2026-36: context of the
  "glance" quote; the saccade gaps with their qualification, in the heading,
  the bullet and the part 2 row), 6 (the screening record quoted whole), 7
  (count of inconsistencies in this record), and observations 9 (text mode of
  the P-2026-36 copy, in the brief and in this record), 10, 11, 12, 13 and 14.
  The calling session checked the three quotations that these texts add
  against the text copies of the originals.
- Part B: M1 (P-2026-38 conflict of interest and the five counts; decision 2
  above), M3 (the lines-of-code coefficient, in the finding, the *Repository
  interpretation* paragraph and the prediction row), M4 (this record and item 1
  of the brief's screening differences), N1, N2, N3, N4 and N5. The calling
  session checked the two quotations that N1 adds against the text copy.

Applied with a difference:

- Part A, finding 3, and part B, M2, both replace the same changelog
  sentence, with different texts. Part B's text is used, because it names all
  four sources; it also says what part A asked for (P-2026-36 is about
  human-written code with a label; P-2026-35 is described as reviewer
  behaviour, not review depth).
- Part B, N1, second point: the authors' argument about ceiling effects is
  placed in brackets after the ceiling limit inside the same sentence, not
  after it, because the limit is the first item of a list in one sentence.
- Part A, observation 8, and part B, N6 (who wrote the briefs): all four
  briefs name `claude-opus-5-6` as primary agent. The briefs are kept and the
  start-of-work declaration of this record is corrected; it had said that
  three sessions reported no model ID, which was true of their final messages
  only.

Checks after the corrections (calling session, 2026-12-21): validator and
evidence-state check passed; `tools/claim_check.py` against the same text
copies gives P-2026-35 quotes 36 found, 0 not found, numbers 192 and 24; P-2026-36 quotes 41 and 0, numbers 125 and 23; P-2026-37 quotes 41 and 0, numbers 141 and 0;
P-2026-38 quotes 50 and 0, numbers 252 and 7.

## Corrections after independent review 2

Reports: [part A](issue-177-2026-12-21-hum3-intake-batch-2-review-2-part-a.md)
and [part B](issue-177-2026-12-21-hum3-intake-batch-2-review-2-part-b.md), both
by `claude-sonnet-5-6` at head `76812b6`, both `Corrections required`. Both
found every finding of review 1 applied and no error in a corrected number, mark, count
or direction. No direction for HUM-3 or a rival changed. With the restored URL, `tools/claim_check.py` at head `ba3efd1` gives P-2026-38 quotes 50 and 0, numbers 254 and 7; the counts for the other three sources are unchanged.

- **Material (M1 of both parts): the briefs denied that a review had taken
  place.** After review 1 the calling session did not update the state
  paragraph and the *Independent review* section of the four briefs, nor
  decision 1 of this record. Corrected with each part's texts: part A's in the
  P-2026-35 and P-2026-36 briefs, part B's in the P-2026-37 and P-2026-38
  briefs.
- **Applied with a difference.**
  - Part A, fix (c): the link to the review 2 report is added, as the reviewer
    asked, and one sentence is added: "The corrections of both rounds are
    applied in this text."
  - Part B, fix (c): "Applied in this text." is added to the review 2 line, as
    the reviewer provided for.
  - Decision 1 of this record: the two parts gave different texts for the same
    sentence. Part B's replacement is used because it replaces the stale
    wording; part A's text only adds a sentence after it. For the sentence
    about the E7 runs (part A O5, part B O4) part B's text is used because it
    names the section that holds the later counts.
- **Non-material observations, all applied as written:** part A O1 (ALT-5 cell
  label), O2 (which statement shows lighter review), O3 (saccade wording in
  the screening comparison), O4 (index entry, "on average"); part B O1
  (conditional premise of the residual-spread estimate), O2 (locator of the
  company blog page restored; the page was not requested again), O3 (heading
  of decision 2).

This was the second `Corrections required` for both parts. Under the round
limit of `governance/independent-review.md` the next step is the maintainer's
decision; it is recorded below when taken.

**Maintainer's decision (2026-12-22, project thread, decision card "Decide how
to close the review of the four mechanism studies"):** "Fix, then one short
check". The corrections above are in commit `197b186`; one short third check by
a model that did not write the work follows.

## Independent review 3 and state after it

Review 3 (`claude-sonnet-5-6`, head `ba3efd1`) returned `Confirmed`: [report](issue-177-2026-12-21-hum3-intake-batch-2-review-3.md).
It found every material finding of review 2 resolved and no new material
defect, and gave five non-material observations (N1 to N5) and the texts for
recording its outcome. All five and those texts are applied as written. After
review 3 only state and record text changed: the front matter of the four
briefs (`independent_review = "Confirmed"`), their state paragraphs and
*Independent review* sections, this record, the work record, the memory line,
the changelog and the regenerated index.

Limits that remain: `Confirmed` here sets no `Verified` state; no reviewer
outside the Claude family took part; reviews 2 and 3 checked corrections, not
the whole text again; the publisher's version of P-2026-38, the replication
packages and the company blog page were not opened by anyone.

## Integration audit (started)

Repository search on 2026-12-21 for the four identifiers and titles: the only
hits outside this change are the #177 search records under
`governance/reviews/` and the mention of candidate H03 in the P-2026-32 brief,
which are not uses of the new sources. Uses after this change: the registry
row, the primary index entry and `REFERENCES.md`. No report, README, protocol,
card or matrix text uses these sources.

## Checks

- `python3 -m tools.repository_validator`: Repository contract passed.
- `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
- Repository Intelligence, the Repository Gate and the unit tests: results are
  in the pull request (the gate needs the work record, added after review).
