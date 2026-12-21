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
Registered sources using AIDev: P-2026-02, P-2026-24, P-2026-25 and P-2026-27
(see the P-2026-32 brief).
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

The counts above and the list of numbers not found below are from before the
review 1 corrections; the counts after them are in
*Corrections after independent review 1*. The P-2026-34 text copy is the
default `pdftotext` mode (review 2, part A, O9).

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
   the review of this batch reports; each brief said so before review 1. The P-2026-33 session
   wrote `Brief in progress`; the calling session set `Reviewed brief` and
   changed that brief's state sentence to match the other three.
2. **P-2026-33, conflict of interest.** As first written the mark was `Major
   concern`, resting on one press report that Meta sells a coding agent; Meta's
   own page was not opened, the product appeared after v2 and it is not a
   review tool. Review 1 (part B, F2) judged `Minor concern` the correct
   reading and the mark is now `Minor concern`; the reviewer named keeping
   `Major concern` with a note as an alternative the maintainer may choose.
   The E3 cap question (a firm reporting on its own engineers and internal
   tool) is left to the maintainer, with the facts in the brief.
3. **P-2026-31, conflict of interest `Minor concern`** although GitHub sells
   the tool studied: no vendor link is visible in affiliations, data or
   support.
4. **P-2026-32, conflict of interest `Minor concern`**: the funding project
   has company partners; whether any sells tools of the kind studied was not
   checked.
5. **ALT-5 and ALT-3 directions.** As first written, ALT-5 was `Supports`
   (indirect) in P-2026-32 and P-2026-34 and ALT-3 was `Supports (indirect;
   weak)` in P-2026-34, by the brief authors' judgment. Review 1 (part A, M1;
   part B, F1) found these stronger than the originals support. All three are
   now `Cannot distinguish` (indirect).
6. **Readings off figures** are the brief authors' and marked approximate.
7. **Registry and index wording** was taken from the brief authors' proposed
   sentences; the calling session checked by script that each number in those
   sentences occurs in the brief, not that every sentence is supported.

## Corrections after independent review 1

Review 1 ran in two clean sessions on Claude Sonnet 5.5 at head `0a29fb6`:
[part A](issue-177-2026-12-21-hum3-intake-batch-1-review-1-part-a.md)
(P-2026-31, P-2026-34) and
[part B](issue-177-2026-12-21-hum3-intake-batch-1-review-1-part-b.md)
(P-2026-32, P-2026-33). Both returned `Corrections required`. Both reproduced
the quote and number checks and the PDF hashes; no quote, number or locator
was found unsupported except as listed. The calling session applied the
findings as follows.

Applied with the reviewer's text:

- Part A: M1 (P-2026-34, ALT-3 and ALT-5 to `Cannot distinguish (indirect)`,
  in the table, the comparison paragraph and item 10 of the screening
  differences; decision 5 above), M3 (P-2026-34 selection `Major concern` and
  the counts of major concerns), M4 (three derived intervals in P-2026-31;
  the calling session recomputed them from the printed coefficients and
  standard errors), M5 (conclusion locator, pages 10 and 11), N1 (registry
  row), N2 (bibliography heading), N3 ("Tunc" in the brief title, registry,
  index, bibliography and changelog), N4 (Table II mark for contributor
  concentration in the validation cohort; the calling session rendered page 9
  and confirmed the mark), N5.
- Part B: F1 (P-2026-32, ALT-5 to `Cannot distinguish`, table row and
  comparison paragraph), F2 (P-2026-33 conflict of interest to `Minor
  concern` with the reviewer's paragraph, and the counts of major concerns),
  N1, N3, N4, N5 (registry, index and bibliography), N6, N7, N8.

Applied with a difference:

- Part A, M2 (P-2026-34, part 1 cell and *Repository interpretation*). The
  reviewer's text says that "the adoption-month peak of Figure 3 lies in the
  period before". The paper says the adoption month is "excluded from pre/post
  comparisons" (method section, RQ1-1) and that the commit comparison was made "excluding
  the adoption month" (§IV-B1). Both passages therefore say that the adoption
  month, where Figure 3 peaks, is excluded from the comparison. The rest of
  the reviewer's text is used as given.
- Part B, F1, table row. The reviewer's replacement opens by restating both
  results, so the row's former first sentence, which said the same, was
  replaced as well and is not repeated.
- Part B, N5. The same wording was also brought into the brief's *Facts for
  the E3 cap* paragraph ("31 authors whose only printed affiliation is Meta").

Not changed:

- Part B, N2 (P-2026-32 conflict of interest). The reviewer allows either
  mark; `Minor concern` is kept. The Tampere University page it rests on was
  opened by the brief's author and not by the reviewer.
- Part A, N7 (P-2026-34 transparency). The brief already says the package
  "could not be inspected".
- Part A, N6. The placeholder is replaced by the outcome of the repeat
  review.

Added by the calling session without a reviewer's request: the P-2026-34
registry row now says that the fall in source-code churn of AI-related
commits is "within the period after adoption", as the brief does; each
brief's state paragraph and *Independent review* section now record review 1.

Checks after the corrections (calling session, 2026-12-21): validator and
evidence-state check passed; `tools/claim_check.py` against the same text
copies gives P-2026-31 quotes 50 found, 0 not found, numbers 225 found, 20 not
found; P-2026-32 quotes 49 and 0, numbers 234 and 10; P-2026-33 quotes 71 and
0, numbers 127 and 6 (the press report's quoted product name and price left
the brief with the old conflict paragraph); P-2026-34 quotes 65 and 0, numbers
222 and 14. The numbers not found are the same figure readings and derived
values as before.

## Corrections after independent review 2

Review 2 ran in two new clean sessions on Claude Sonnet 5.5 at head `101505d`.
[Part A](issue-177-2026-12-21-hum3-intake-batch-1-review-2-part-a.md)
(P-2026-31, P-2026-34): `Confirmed`, with nine non-material observations.
[Part B](issue-177-2026-12-21-hum3-intake-batch-1-review-2-part-b.md)
(P-2026-32, P-2026-33): `Corrections required`, with one material finding and
four non-material ones. This was the second `Corrections required` for part B,
so the next step was put to the maintainer.

Applied with the reviewer's text:

- Part B, M1 (P-2026-33): the press report's address is back in the conflict
  paragraph, and the *Facts for the E3 cap* paragraph no longer says that Meta
  sells a coding agent; it says what the press report states and that whether
  the product is sold is not established.
- Part B, O1 (P-2026-32, ALT-5 row, "Further limits of the control
  comparison") and O2 (note under the quotes-and-numbers table of this record).
- Part A, O1 (P-2026-34 ALT-1 row, bug/fix counts with mean and median), O2
  (comparison paragraph, churn within the post-adoption period), O3 (registry
  row, both churn trends), O4 (P-2026-31 *Repository interpretation*,
  throughput counts), O5 (ALT-3 row, what the authors' "reallocation" sentence
  is about), O6 (selection mark without the cross-reference to P-2026-31), O7
  (state wording, applied to all four briefs), O8 (this record, decision 1 and
  the table note), O9 (text-copy mode named).

Part B, O3 and O4 ask for no change. These edits follow part A's `Confirmed`
outcome and are not record-only, so review 2 does not cover them. Under the
round limit the maintainer chose "Fix, then one short check" (decision card,
2026-12-21); review 3 is that check.

Checks after these corrections (calling session): validator and evidence-state
check passed; `tools/claim_check.py` gives P-2026-31 quotes 50 found, 0 not
found, numbers 225 and 20; P-2026-32 quotes 49 and 0, numbers 234 and 10;
P-2026-33 quotes 71 and 0, numbers 127 and 6; P-2026-34 quotes 65 and 0,
numbers 221 and 14.

## Independent review 3 and what followed

[Review 3](issue-177-2026-12-21-hum3-intake-batch-1-review-3.md), a short
check in a new clean session at head `b707a3e`, returned `Confirmed` for the
corrections made after review 2. The session reported its model as
`claude-sonnet-5-6`; the calling session asked for the role's default model
(sonnet) and did not choose the version.

After it, only state and record text changed: the front matter of the four
briefs now reads `independent_review = "Confirmed"`; each brief's *Independent
review* section lists reviews 2 and 3 (N5); the P-2026-33 brief says the press
report was "not opened by any independent reviewer" (N5); this record states
the maintainer's round-limit choice (N1) and the scope of the table note (N6).
These edits were not reviewed again.

Not applied, so that the brief, registry and index text stays the text review 3
confirmed: N2 (registry row P-2026-34: the churn trends are measured across
all 1,240 repositories, not only the 608), N3 (P-2026-34: "a falling modelled
trend" instead of "falling month by month"), N4 (P-2026-31: only pull requests
reviewed is a throughput count) and N7 (index entry wording). They are
non-material wording points and are open for the step that proposes `Verified`
for these sources.

No review of this batch provides the model-diversity check outside the Claude
family.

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
