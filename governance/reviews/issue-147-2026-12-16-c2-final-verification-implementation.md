# Issue #147 (C2) final verification of the intake sources — implementation record

Date: 2026-12-16. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-147-c2-final-verification`, from `main` at `9d5e4d1`.
Primary flow: Flow A, final step (integration audit to `Verified`), by the
separate final verification PR path
([status model](../status-model.md#same-pr-final-verification)), for the 26
sources that the C2 intake (batches 1 to 14, PRs #178 to #201) merged at
`Reviewed brief` / `In progress`: P-2023-04, P-2024-04, P-2024-05, P-2024-06,
P-2024-07, P-2025-15, P-2025-16, P-2025-17, P-2025-18, P-2025-19, P-2025-20,
P-2025-21, P-2026-17, P-2026-18, P-2026-19, P-2026-20, P-2026-21, P-2026-22,
P-2026-23, P-2026-24, P-2026-25, P-2026-26, P-2026-27, P-2026-28, P-2026-29,
P-2026-30.

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`). It is not
an independent review. The independent review of the head that carries the
proposed states is to be recorded at `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`; that file
stem is the `verification_id` written into the 26 briefs.

## Why a separate PR, and why before the matrices

Each intake PR left its sources at `In progress` and said that final
verification follows at the end of the intake. The C2 evidence matrices come
next, and a matrix may cite only a source that has completed its flow
(`AGENTS.md`, agent roles; hypothesis-steward rule). So the 26 sources are
verified here, in one PR, before any matrix row is written.

## What the audit covered

1. **Version check, 2026-12-16.** For the 22 arXiv sources the abstract page was
   fetched and its current version compared with the version each brief
   records as read. All 22 match (table below). P-2026-21: the DOI resolves to
   the publisher's page with the same title and publication date. P-2025-21:
   the file at the author's address has the same SHA-256 prefix as the copy
   read. P-2024-06 and P-2024-07: SSRN refuses automated requests, so the
   abstract pages could not be reopened; the versions read are the PDFs the
   maintainer supplied on 2026-12-16, identified by file hash. This is a
   stated limit, not a confirmation that no newer SSRN version exists.
2. **Every repository use.** A script searched every tracked text file outside
   `governance/` and `CHANGELOG.md` for each Source ID, the first author's
   surname as a whole word, the first four words of the title and the arXiv
   identifier. Result for all 26: the uses are the registry row, the
   `REFERENCES.md` entry, the primary index entry and the source's own brief.
   No file under `report/`, `README.md`, `protocols/`, `research/`,
   `GLOSSARY.md`, `DOCTRINE.md` or `TERMINOLOGY_AND_ATTRIBUTION.md` names any
   of the 26. Surname hits elsewhere belong to other people or sources
   ("Agarwal" in the report and register is P-2026-02; "Li", "Kim", "Ye",
   "Hoffmann", "Tufano", "Krishna" and "Sawada" in other briefs are reference
   lists or dependence notes).
3. **Mentions in other briefs.** Dependence and overlap notes name these
   sources in other briefs of the same intake (for example P-2024-05 in the
   briefs of P-2024-06, P-2024-07 and P-2025-21; P-2026-24 and P-2026-25 in
   each other and in P-2026-26 and P-2026-27). They state shared authors, data
   or design and carry no finding of the named source, with one exception: the
   brief of P-2026-24 quotes three figures from P-2026-25 in its
   measurement-validity item (93.3%, 26,963 lines, 88.6% of a sample of
   1,000). They were checked against the text of P-2026-25: §4.5 "93.3%",
   §5.2 "26,963", and 56.3% + 20.5% + 11.8% = 88.6%. These mentions are not
   added to `Current use`, as in #146 and #153.
4. **Claim-to-source trace.** With no report, README, protocol or register
   use, the material uses of each source are its registry row and bibliography
   entry. Their traces are in the 14 intake implementation records, each
   confirmed with its batch (limits below). The registry rows, bibliography
   entries and index entries are byte-identical to the merged intake state
   except for the two state cells of each registry row.
5. **Protocol outcome.** `No protocol change` for every source.

## Quotes and numbers check (E7)

`tools/claim_check.py` was added to the repository after batches 1 to 9 were
reviewed. It was run for those 19 briefs on 2026-12-16 against the plain-text
copies of the originals used at intake
(`python3 tools/claim_check.py <brief> --source <text>`). Batches 10 to 14
carry their own run in their implementation records.

| Source | Quotes found / not found | Numbers found / not found | Disposition of what was not found |
| --- | --- | --- | --- |
| P-2023-04 | 11 / 0 | 19 / 5 | 5.68, 5.80 (twice), 6.28 and 6.40 are cells of Figure 3, an image; read on a 220 dpi render of page 4: Q5 feasibility 5,68 and 5,80, Q2 feasibility 6,28 and 6,20, Q5 unambiguity 6,40. Correct. |
| P-2024-04 | 11 / 1 | 43 / 0 | The quote runs across a page break with a figure between its parts; both parts are in the text ("…almost always performs worse than the" and "document generated by CodeLlama."). Verbatim. |
| P-2025-15 | 13 / 0 | 49 / 1 | "p < 0.001" restates the printed p = 1.18E-06 and p = 1.30E-08. Correct. |
| P-2025-16, P-2025-17, P-2025-18, P-2026-17, P-2026-18, P-2026-19, P-2026-21, P-2026-22, P-2026-29 | all found | all found | None. |
| P-2026-20 | 39 / 1 | 53 / 1 | Quote: the text has "end-toend" (a line-break hyphen lost in extraction); verbatim. "02" is part of the Source ID P-2026-02. |
| P-2026-23 | 21 / 0 | 89 / 3 | 1,664.53 and 3,339.94 are in Table A1, split by the extraction. 55% is computed: 3,339.94 × 32 = 106,878 and 58,353 / 106,878 = 54.6%. Correct. |
| P-2026-24 | 30 / 3 | 166 / 4 | Three quotes: line-break hyphens lost ("supervisedassistant", "agentattributed"); verbatim. 0.38, 93.3%, 26,963 and 88.6% are figures of P-2026-25, checked against that paper (item 3 above). |
| P-2026-25 | 51 / 1 | 230 / 0 | Line-break hyphen lost ("humansupervised"); verbatim. |
| P-2026-26 | 31 / 1 | 121 / 1 | Quote: "crossproject" in the extraction; verbatim. 21.3% is computed: 46,320 / 217,437. Correct. |
| P-2026-27 | 14 / 3 | 32 / 0 | Three quotes: "humangenerated", "AIgenerated" in the extraction; verbatim. |
| P-2026-28 | 29 / 1 | 77 / 0 | "shortterm" in the extraction; verbatim. |

Each quote reported as not found was located in the original text by its
first words and compared character by character after removing line-break
hyphens. No brief text needed a change.

## Version check, 2026-12-16

| Source | Version the brief records as read | Current on 2026-12-16 |
| --- | --- | --- |
| P-2023-04 | arXiv 2307.07381v1 | v1 (14 July 2023) |
| P-2024-04 | arXiv 2404.17842v1 | v1 (27 April 2024); journal reference RE 2024 |
| P-2024-05 | arXiv 2409.08379v4 | v4 (24 May 2026) |
| P-2024-06 | SSRN 4877505, PDF of 23 March 2026 | not checked (SSRN blocks automated requests) |
| P-2024-07 | SSRN 5007084, version of 18 April 2025 | not checked (SSRN blocks automated requests) |
| P-2025-15 | arXiv 2501.19297v2 | v2 (4 February 2025) |
| P-2025-16 | arXiv 2507.19113v1 | v1 (25 July 2025) |
| P-2025-17 | arXiv 2510.02504v1 | v1 (2 October 2025) |
| P-2025-18 | arXiv 2509.10652v3 | v3 (1 May 2026) |
| P-2025-19 | arXiv 2507.00788v3 | v3 (26 February 2026) |
| P-2025-20 | arXiv 2511.06545v3 | v3 (8 September 2026) |
| P-2025-21 | author's site PDF, SHA-256 prefix `bf8b55b422181867` | same hash |
| P-2026-17 | arXiv 2608.21298v1 | v1 (21 August 2026) |
| P-2026-18 | arXiv 2608.17177v2 | v2 (21 August 2026) |
| P-2026-19 | arXiv 2611.20195v1 | v1 (15 November 2026) |
| P-2026-20 | arXiv 2608.25202v5 | v5 (16 November 2026) |
| P-2026-21 | DOI 10.4230/LIPIcs.ESEM.2026.84 | published 5 October 2026; no later version listed |
| P-2026-22 | arXiv 2606.24060v1 | v1 (23 June 2026) |
| P-2026-23 | arXiv 2605.10291v1 | v1 (11 May 2026) |
| P-2026-24 | arXiv 2601.16809v3 | v3 (14 November 2026) |
| P-2026-25 | arXiv 2611.21784v2 | v2 (19 November 2026) |
| P-2026-26 | arXiv 2607.09902v1 | v1 (10 July 2026) |
| P-2026-27 | arXiv 2605.06464v2 | v2 (9 May 2026) |
| P-2026-28 | arXiv 2606.13298v1 | v1 (11 June 2026); journal reference SEAA 2026 |
| P-2026-29 | arXiv 2611.01265v1 | v1 (31 October 2026) |
| P-2026-30 | arXiv 2611.29916v1 | v1 (23 November 2026) |

## Review state the sources arrive with

- 22 sources: the intake review of the merged text was `Confirmed`.
- **P-2026-20 and P-2026-21:** the intake reviews returned `Corrections
  required` (three times and twice). The maintainer accepted both briefs with
  a recorded limit on 2026-12-15: the last corrections were not reviewed. A
  maintainer acceptance is not `Confirmed` and permits no `Verified`
  transition (`governance/independent-review.md`, round limit). These two
  briefs therefore need a full review against their originals in this PR, and
  the independent reviewer is asked for it. If that review does not confirm
  them, they are taken out of this PR's `Verified` set and stay `In progress`.
- **P-2024-06 and P-2024-07:** review 3 of batch 14 was `Confirmed` and listed
  five non-material observations (N21 to N25) that were left for this PR.

## Corrections made in this PR (batch 14, review 3, N21 to N24)

Each was checked against the original before the change.

| Finding | Change | Checked in the original |
| --- | --- | --- |
| N21 | P-2024-06 ALT-5 row: "A significant estimate remains in each check that re-estimates the Copilot term (Panel C replaces it with other measures)" | Note to Table A16: "we replace the Post-dummy with three alternative measures of VC cycles" |
| N22 | P-2024-06, Table A15 finding: 62.5% printed; the smaller samples of the three attention-interaction columns and the missing release date of Table A15 stated | Table A15 N: 15,977, 12,299, 18,295, 14,139, 15,977, 18,295; Table 3 N: 18,295 and 14,139; the note to Table A15 names no release date |
| N23 | P-2024-07 ALT-5 row: all three winsorisation columns of Table C6 | Table C6: 0.058, 0.044, 0.022; −0.112, −0.089, −0.070; 0.022 / 0.054 = 41%, 0.070 / 0.100 = 70% |
| N24 | P-2024-06 ALT-5 row and confounding item: the developer-count estimate "also falls", with the funding ratios beside it; the column count is no longer attributed to the paper. One change to the reviewer's text: the funding range "53% to 73%" is tied to "the four Table 4 columns without terms for other software startups", because the reviewer computed it from those four columns only | Table 4: −3.084, −2.802, −2.526, −2.637; Table 2: −4.793 and −3.843; ratios 64.3, 72.9, 52.7 and 68.6 percent. Table 4 attention interaction −0.434 (0.124) |
| N25 | Not applied. It asks for a note in the "Review 2" section of the batch 14 implementation record, which is merged history; the correction is recorded here instead: that section quotes the round-2 reviewer's range "62% to 78%", and the brief has used 62% to 79% over six columns since correction round 2 | — |

No direction label, registry row or number in `evidence/SOURCES.md` changes.

## Changes in this PR

- `evidence/SOURCES.md`: the 26 rows move from `In progress` / — to
  `Verified` / 2026-12-16. Nothing else in the rows changes.
- 26 briefs: front matter `integration_audit = "Verified"`,
  `last_verified = "2026-12-16"`, `verification_id = "issue-147-2026-12-16-c2-final-verification-review"`,
  `independent_review = "Confirmed"` (already so in 24; set in P-2026-20 and
  P-2026-21, as the same-PR rule requires on the head under review). A first
  section "Final verification proposal — 2026-12-16, #147 (C2)" is added; the
  integration-status bullet and the independent-review list are updated. The
  dated intake section of each brief is kept as history.
- The two batch 14 briefs: N21 to N24 above.
- This record; the work record
  `governance/work-records/2026-12-16-issue-147-c2-final-verification.toml`;
  `CHANGELOG.md`; a dated line in `governance/memory.md`; regenerated
  Repository Intelligence.
- No report, README, `REFERENCES.md`, index, protocol or register text changes.

## Expected gate behaviour on the head under review

The work record says `independent_review = "Corrections required"` until the
review is recorded, so the Repository Gate is expected to fail on the head
under review by design (status model, automated consistency checks). After
the review, one record-only commit adds the review record, sets the work
record value and regenerates Repository Intelligence; every check is then
rerun. The PR must merge as a merge commit while up to date with `main`.

## Open items for the maintainer (none blocks this PR)

1. **E3 cap for P-2024-07.** Two of its five authors are listed with Microsoft
   Corporation and GitHub Inc., and the study had GitHub's support and data.
   The E3 cap text names one source so far. Whether the cap applies decides the
   highest strength a matrix row may give this source. Needed before the C2
   matrices use it.
2. **Unstated conflicts of interest.** Under a strict reading of the rubric
   an unstated item counts as a major concern. Several intake briefs rate a
   paper without a conflict statement as `No concern`, with reasons, and flag
   the question. The strength raters (E6) will meet this in the matrices.
3. **Coding-node results in C2 sources.** P-2024-05, P-2024-07, P-2025-19
   and P-2025-21 also report results that bear on C1 cards. The C1 matrices are not changed
   here or in the C2 matrices PR; routing them is a later C1 decision.
4. **Model-diversity check.** Every author and reviewer of this intake is a
   Claude-family model. No human or non-Claude review covers it.
