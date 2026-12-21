# Issue #177, HUM-3 intake batch 1 (premise) — Flow A implementation record

Date: 2026-12-21. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-6). Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-177-hum3-intake-batch-1`, from `origin/main` `80db487`. Input: the
[HUM-3 Candidate Register](issue-177-2026-12-21-hum3-candidates.json) and its
[discovery report](issue-177-2026-12-21-hum3-discovery-report.md). Model: the
[C2 batch 14 implementation record](issue-147-2026-12-16-c2-intake-batch-14-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-6; #143.
- Roles: `source-reviewer` (four sessions on `claude-opus-5-5`, one per source)
  wrote the briefs from the originals; the calling session (`claude-fable-5-2`,
  working as `hypothesis-steward` for #177) registered the sources, wrote the
  shared files and this record, repeated the quotes-and-numbers check and
  checked the registry wording against the briefs. The independent review is
  by a model that authored neither part.
- Maintainer approval: on 2026-12-21 the maintainer merged PR #221 and, asked
  which of the 44 accepted works to read first, answered in the project thread
  that the calling session should choose the order itself ("Сам відсорту кращу
  послідовність"; the second word is cut short in the original message). The
  same day the maintainer accepted AC-4 with a recorded limit.
- Selected primary flow: **Flow A — Add source**, for four objects.
- Files in scope: four new briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record; RI output.
- Source IDs in scope: P-2026-31, P-2026-32, P-2026-33, P-2026-34.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model in clean sessions.
- Substantive-change discussion potentially required: not in this change; the
  later matrix update (AC-6, second half) may need it.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
strength ratings for matrix rows, protocols, maps and `governance/memory.md`.
No matrix row is written.

## Order of the intake

The calling session chose the order. The 44 accepted works are taken in
batches by part of the card, the most diagnostic works first and works for and
against the card in each batch: batch 1, premise (H01, H02, H43, H55); batch 2,
mechanism (H03, H17, H08, H16); batch 3, remedy (H54, F12, F07, H49); the rest
later, if the maintainer wants them. Batch 1 was chosen because the premise is
the only part of HUM-3 with a non-`Open` verdict and H55 carries the main known
limit of the search (discovery report, section 11, M-1).

## Duplicate and version check against the registry

Each source-reviewer session searched `evidence/SOURCES.md` for the title
words, authors and identifiers of its work; none is registered, in this or
another version. P-2026-31 shares three authors with the registered P-2025-03
(different data). P-2026-32 uses the AIDev dataset, as do other candidates of
the register (H03, H06, H07, H45, H51, F13), none of them registered yet.
P-2026-34 shares four authors with candidate H19.

## Per-source record

| Candidate | Source ID | Version read | PDF sha256 | Brief |
| --- | --- | --- | --- | --- |
| H01 | P-2026-31 | arXiv 2611.22793 v1, 17 November 2026, 24 pages | `868ce9cb2e7c1aac1add05514b4a82281bfb239057a15727114c579797dad10d` | `evidence/primary/2026-ai-reviewer-maintenance-burden.md` |
| H02 (= F01) | P-2026-32 | ESEM 2026, LIPIcs vol. 394, article 67, published 5 October 2026, 13 pages | `342b776c023a75dd9a17cf1b0494e6e264c4358340fa48a6e58cdd5cb545ab0f` | `evidence/primary/2026-working-with-ai-agents-code-test-review.md` |
| H43 | P-2026-33 | arXiv 2605.30208 v2, 12 June 2026, 11 pages | `d7f6d4efe25fbf53d2ce6da2f3d34947f2c4ce85ae2cd0013f4c25d9c7468153` | `evidence/primary/2026-meta-radar-low-risk-code-review.md` |
| H55 | P-2026-34 | arXiv 2607.05677 v1, 6 July 2026, 12 pages | `fc6aaa86c4db34e8076e8ae07ca2ffa3dbfde5d7bbd33ff891d404a556829943` | `evidence/primary/2026-fang-conversation-to-contribution.md` |

All four were fetched with `curl` from arxiv.org or drops.dagstuhl.de on
2026-12-21. Not opened: the ICIS proceedings page that the screening record
names for P-2026-31; the Zenodo replication package of P-2026-32 (the proxy
refused zenodo.org; not worked around); v1 of P-2026-33; the replication
package of P-2026-34 (the paper gives no location).

## Quotes and numbers check (E7)

`python3 tools/claim_check.py <brief> --source <pdftotext copy>`, final runs by
the source-reviewer sessions and repeated by the calling session with the same
result.

| Source | Text copy SHA-256 | Quotes found / not found | Numbers found / not found |
| --- | --- | --- | --- |
| P-2026-31 | `a9f118a529eaec8d90a30c4f963097ab81193497510f6de4b1ccfb090d34e536` | 50 / 0 | 224 / 20 |
| P-2026-32 | `b9b37a155df0a529e74d837b90994be70904423b9fab51bdb8611ccf16323926` | 49 / 0 | 234 / 10 |
| P-2026-33 | `9f335d21690360384bff90435dd2e6bafb64adef34b3e4bc11f6e3f58844e244` | 72 / 0 | 128 / 7 |
| P-2026-34 | `ebcd0de2da83aeeedca16ebdd1240b5eec0ce72c16249c037b5b506ec39db743` | 65 / 0 | 221 / 14 |

Numbers not found, as checked by hand by the brief authors (the calling session
did not repeat the hand-check of figure readings; the independent reviewer is
asked to sample them):

- P-2026-31: all 20 are readings off Figures 5 and 6, marked approximate.
- P-2026-32: all 10 are readings off Figure 1, marked approximate.
- P-2026-33: four readings off Figure 1 (151, 121, 85%, 68%); 300 is a
  rendering resolution; 62% is derived (331,720 / 535,290); $1.25 comes from a
  press report and is labelled so.
- P-2026-34: twelve readings off Figure 3, marked approximate; −13.2% is the
  paper's "decreased by 13.2%" with a sign; 181 is an issue number.

## What the full reads changed against the screening records

Each brief lists the differences in its own section. The ones that change a
direction recorded in the Candidate Register:

- **P-2026-31 (H01).** The register says "may support part 1". The brief gives
  `Cannot distinguish`: the exposure is an AI tool on the reviewing side, not
  AI use by contributors, and content per reviewer is not computed. The panel
  is maintainer-month, the counted outcome is pull requests reviewed, and the
  comment measure is per pull request.
- **P-2026-32 (H02).** The disconfirmation arm said the source weakens the
  premise; the brief gives `Cannot distinguish`. The difference-in-differences
  estimate for pull-request size (+10.5 lines, adjusted p 0.053) was missing
  from the primary arm's record. The "same shift in control repositories" is a
  non-significant comparison, not a printed control trend.
- **P-2026-33 (H43).** The register expected `Supports` for part 1; the brief
  gives `Cannot distinguish`, because the volume figures are per author, as
  the card already treats P-2025-11.
- **P-2026-34 (H55).** The register said "weakens part 1"; the brief gives
  `Cannot distinguish` with results in both directions, as the last check of
  the search found (review 4, M-1). The 13.2% fall in source-code churn is a
  trend within the period after adoption, not a fall against the period
  before.

No brief finds content per receiver measured against checking time.

## Decisions and judgment calls

1. **States.** All four briefs are `Reviewed brief` with integration audit
   `In progress`, as in the #147 intake. The front-matter value
   `independent_review = "Corrections required"` is a schema placeholder until
   the review of this batch reports; each brief says so. The P-2026-33 session
   wrote `Brief in progress`; the calling session set `Reviewed brief` and
   changed that brief's state sentence to match the other three.
2. **P-2026-33, conflict of interest `Major concern`.** The mark rests on one
   press report that Meta sells a coding agent; Meta's own page was not opened,
   the product appeared after v2 and it is not a review tool. Under the other
   reading the mark is `Minor concern`. The reviewer is asked to judge; the E3
   cap question (a firm reporting on its own engineers and internal tool) is
   left to the maintainer, with the facts in the brief.
3. **P-2026-31, conflict of interest `Minor concern`** although GitHub sells
   the tool studied: no vendor link is visible in affiliations, data or
   support.
4. **P-2026-32, conflict of interest `Minor concern`**: the funding project
   has company partners; whether any sells tools of the kind studied was not
   checked.
5. **ALT-5 `Supports` (indirect)** in P-2026-32 and P-2026-34 and ALT-3
   `Supports (indirect; weak)` in P-2026-34 are the brief authors' judgments;
   `Cannot distinguish` is the more cautious alternative.
6. **Readings off figures** are the brief authors' and marked approximate.
7. **Registry and index wording** was taken from the brief authors' proposed
   sentences; the calling session checked by script that each number in those
   sentences occurs in the brief, not that every sentence is supported.

## Integration audit (started)

Repository search on 2026-12-21 for the four identifiers and titles: the only
hits outside this change are the #177 search records under
`governance/reviews/`, which are discovery records and not uses. Uses after
this change: the registry row, the primary index entry and `REFERENCES.md`.
No report, README, protocol, card or matrix text uses these sources.

## Checks

- `python3 -m tools.repository_validator`: Repository contract passed.
- `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
- Repository Intelligence, the Repository Gate and the unit tests: results are
  in the pull request (the gate needs the work record, added after review).
