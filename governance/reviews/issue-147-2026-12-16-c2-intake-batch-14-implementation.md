# Issue #147, C2 intake batch 14 — Flow A implementation record

Date: 2026-12-16. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-14`, from `origin/main` `17701c6` (batches 1
to 13 are merged). Input: the
[C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 13 implementation record](issue-147-2026-12-15-c2-intake-batch-13-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #147 (C2); #143.
- Roles: `source-reviewer` (two sessions on `claude-opus-5-5`, one per source)
  wrote the briefs from the originals; the calling session
  (`claude-fable-5-2`, working as `hypothesis-steward` for #147) registered the
  sources, wrote the shared files and this record, and checked the registry
  wording against the briefs and the originals. The independent review is by a
  model that authored neither part.
- Maintainer approval: the maintainer's instruction of 2026-12-12 in the
  project thread (Flow A intake of the 26 accepted C2 candidates in reviewed
  batches). The maintainer supplied both PDFs on 2026-12-16 for this purpose.
- Selected primary flow: **Flow A — Add source**, for two objects.
- Files in scope: two new briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-16-issue-147-c2-intake-batch-14.toml`; RI
  output.
- Source IDs in scope: P-2024-06 and P-2024-07.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model in a clean session.
- Substantive-change discussion potentially required: No finding touched a
  report claim, verdict, protocol, map or attribution text. One question is
  left for the maintainer (decision 4 below).

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
protocols, maps and `governance/memory.md`. No matrix row is written.

## Duplicate and version check against the registry

Searched `evidence/SOURCES.md`, `REFERENCES.md` and `evidence/` on 2026-12-16
for "4877505", "Heller", "Asam", "5007084", "Hoffmann", "Boysel" and "Nature
of Work". Neither object is registered. One existing brief names "Hoffmann et
al." (`evidence/primary/2026-chen-stratton-firm-production.md`, appendix
table row A9), as one of several studies plotted in a figure of P-2026-04,
marked "Not used". That row describes another source's figure and attributes
no number to this paper; whether the plotted study is this paper or another
version was not checked.

IDs follow the year of first posting, as for P-2024-05: both papers were first
posted on SSRN in 2024 according to the Candidate Register. The posting dates
themselves were not checked here, because SSRN refuses automated access.

## Access method and its limits

- SSRN returns "Content Blocked" to automated requests, so the maintainer
  downloaded both PDFs and attached them in the project thread on 2026-12-16.
  The files were unpacked outside the repository and are not committed.
- P-2024-06: `ssrn-4877505.pdf`, 74 pages, sha256
  `ead389ddafa78f0e305f701f3a0e33416cbf8f9b754b1c023142ad22e8f54c8b`, PDF
  creation date 23 March 2026. The text states no date or version.
- P-2024-07: `ssrn-5007084.pdf`, 75 pages, sha256
  `d303f0132f13bb24cd2acbf34675cf7793de1bd991dc0e834bd31be70b290f35`, PDF
  creation date 23 April 2025; the title page says "This version: April 18,
  2025".
- The SSRN abstract pages were not opened. Whether SSRN serves the same file to
  other readers, and what other versions exist, is therefore not verified.
- Text was extracted with `pdftotext`; figures were rendered with `pdftoppm`
  and read as images.

## Per-source record

| Candidate | Source ID | Version read | Brief | What the Flow E screening had read |
| --- | --- | --- | --- | --- |
| K48 | P-2024-06 | Undated working paper, PDF of 23 March 2026, titled "… Startup Funding and Employment Dynamics", authors Asam and Heller | `evidence/primary/2024-asam-heller-genai-startup-funding.md` | The abstract of a 2024 version titled "… Startup Funding Dynamics", authors Heller and Asam |
| K62 | P-2024-07 | Harvard Business School Working Paper 25-021, version of 18 April 2025 | `evidence/primary/2024-hoffmann-generative-ai-nature-of-work.md` | An MIT IDE research brief, not the working paper |

In both cases the object reviewed is not the text that was screened. Each
brief describes only the version read.

## Quotes and numbers check (E7)

`python3 tools/claim_check.py <brief> --source <pdftotext copy>`, final runs by
the source-reviewer sessions and repeated by the calling session. Sections
checked in both: Research question, design and population; Directly observed
findings; Source-author interpretation; Source strength; Limitations,
conflicts and external validity.

| Source | Text copy SHA-256 | Quotes found / not found | Numbers found / not found |
| --- | --- | --- | --- |
| P-2024-06 | `bae2cdaee1bb500a9f26411c4f742057d95da8c687f64c2458ff8aa762e110df` | 40 / 0 | 270 / 39 |
| P-2024-07 | `a5b2dd87335b7c5d064da4ce3b31718e60343f8fc693877927e84e3ea260db3c` | 40 / 0 | 301 / 43 |

Numbers not found, as checked by hand by the brief authors:

- P-2024-06: all 39 are values read off rendered figures (Figures A2, A3, A4,
  A5 and 6), each marked approximate in the brief.
- P-2024-07: 37 are values read off rendered figures (Figures 3, 4, 5, A3 and
  C4), each marked approximate; "above 400" summarises the printed 435.7 and
  557.5; −33.3% is a computed value labelled as such; and "04" is part of the
  Source ID P-2026-04, not a number from the paper.

The calling session did not repeat the hand-check of each figure value; the
independent reviewer is asked to sample them.

## Decisions and judgment calls

1. **Directions for the C2 cards.** Both briefs give INT-1 `Cannot
   distinguish` (indirect) and ALT-3 `Cannot distinguish` (indirect). The
   Flow E screening expected K48 to favour ALT-3 or ALT-4 through a value
   proxy and K62 to discriminate INT-1 from ALT-3. After the full read
   neither does: time to first funding is an investor's timing and moves with
   investor attention to AI, and shares of public event counts and counts of
   repositories newly touched are not admitted initiatives, selection quality
   or realised value.
2. **ALT-5 for P-2024-06 is `Supports` (for part of the headline magnitude;
   weak).** The paper's own checks cut the headline estimate to about half
   and leave it significant. `Cannot distinguish` is the more cautious
   alternative; the reviewer is asked to challenge this.
3. **Repository readings marked as such.** In the P-2024-06 brief, two
   readings are the repository's and not the authors': that a growing flow of
   new startups in the treated fields would make treated firms younger at
   funding among startups funded in the same month, and that the falling
   cohort coefficients in Figure A5 are also what a sample ending in 2023Q3
   would produce. In the P-2024-07 brief, the comparison of the plotted
   discontinuities (Figures 3 and C4) with the printed estimates is the
   repository's reading of the rendered figures.
4. **E3 cap for P-2024-07: left to the maintainer.** The rubric caps at `Weak`
   "a study that a vendor runs on its own customers' or users' data" for any
   hypothesis the result could promote. Here two of five authors are listed
   with Microsoft Corporation and GitHub Inc., GitHub gave "financial and administrative
   support", the treatment is GitHub's own free-access programme, and the
   eligibility and usage data are "proprietary to GitHub". Three authors are
   at Harvard Business School, and the paper does not say who ran the
   analysis. The rule as written names one decided case (P-2026-04) and
   creates no general class, so the brief records the facts and does not
   decide. No matrix row is written here, so nothing depends on the answer in
   this PR.
5. **Conflict of interest.** P-2024-06 states none and has public funding;
   the brief marks the item `No concern` with the note used earlier in this
   intake (the strict reading of the rubric counts an unstated item as
   `Major concern`). The open question for the cluster's final verification
   stands. P-2024-07 is marked `Major concern`.
6. **Precision for P-2024-07 is `Major concern`.** Clustering by developer is
   not stated although the unit is a developer-week, and the printed
   first-stage F values differ widely between the per-developer and the weekly
   data. This is the brief author's judgment; the reviewer is asked to
   challenge it.
7. **Inconsistencies inside the papers** are recorded in each brief's
   limitations and are not resolved: group shares against table sample sizes,
   a mislabelled table reference and two definitions of "hot market" in
   P-2024-06; developer and observation counts that differ between text and
   tables, an F value that does not match its coefficient and standard error,
   and one coefficient that does not match its relative effect in P-2024-07.
8. **Pre-review placeholder.** Both briefs and the work record carry
   `independent_review = "Corrections required"` until the review outcome is
   recorded, as in earlier batches; the validator accepts no "pending" value.

## Repository-wide search and claim-to-source trace

Search on 2026-12-16 at base `17701c6` across `report/`, `README.md`,
`protocols/`, `REFERENCES.md`, `evidence/`, `research/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md`:

- P-2024-06 ("4877505", "Heller", "Asam", "Startup Funding", "Firm-level
  Productivity"): no use outside this batch's files and the #147 discovery
  records.
- P-2024-07 ("5007084", "Hoffmann", "Boysel", "Nature of Work"): no use
  outside this batch's files, the #147 discovery records and the descriptive
  mention in the P-2026-04 brief noted above.

| Location | Claim | Source locator | Check |
| --- | --- | --- | --- |
| `evidence/SOURCES.md`, P-2024-06 row | −4.793 (0.669) and −3.843 (0.690) months; −0.579 (0.133) developers; −2.169 (0.836) without rounds after March 2023; −3.084 (0.800) with the attention control; −2.020 (0.665) for other software against non-software; 21,834 startups | Tables 2, 3, 4, A8 and A16; §3.2 | Each value read in the brief's findings and found in the text copy by the claim check |
| `evidence/SOURCES.md`, P-2024-07 row | 0.061 (0.023) on 0.100; 0.054 (0.002), 12.4%; −0.100 (0.002), 24.9%; coding 0.022 to 0.058 across the tables | Tables 1, 2, C3, C6 and C8 | Each value read in the brief's findings and found in the text copy by the claim check |
| `REFERENCES.md`, `evidence/primary/README.md`, `CHANGELOG.md` | Qualitative summaries of the same findings and limits | As above | Wording compared with the briefs; no number added |

Protocol outcome for both sources: **No protocol change**.

## Correction round 1 — 2026-12-16

[Review 1](issue-147-2026-12-16-c2-intake-batch-14-review-1.md) (reviewer
`claude-sonnet-5-5`, reviewed commit `d0fc486`) returned **Corrections
required**: two material findings (M1, M2) and non-material findings N1 to
N13. It found no defect in states, registry, hashes or arithmetic. The
calling session checked each finding and each proposed text against the
originals before applying it.

| Finding | Action | Check against the original |
| --- | --- | --- |
| M1 (P-2024-06: robustness checks reported one-sidedly for ALT-5) | Applied. Two findings added: the developer-count estimate with the attention terms (Table A15) and the checks that keep the funding estimate (Table A8, Panel A, columns I and II; Table A19; Table A16, Panel C). The ALT-5 row, the first repository-interpretation paragraph and the confounding item now state both sides; the label stays `Supports (for part of the headline magnitude; weak)` and the row says the support is weak and mixed | Every value read in the tables of the text copy. Beyond the reviewer's list, the new finding also reports the attention interaction that is significant at the 10% level in one column of Table A15 (−0.041, 0.024) and the March 2023 term at the 10% level in one column (−0.386, 0.219), which sit beside the paper's statement that it does "not observe attention-driven effects" |
| M2 (ALT-5 labelled differently in the two briefs) | Applied. P-2024-07 ALT-5 is now `Supports (for part of the headline magnitude; weak)`, with the difference-in-discontinuities and optimal-bandwidth estimates; both rows use the same treatment. Review 2 (M3) found the row one-sided; correction round 2 added the checks that leave the estimates near the main ones | 0.032 and −0.033 (Table C8, Panel A), 0.023 and −0.051 (Table C3), as already in the brief's findings |
| N1 | Applied in the P-2024-06 brief and `CHANGELOG.md` ("where possible") | — |
| N2 | Applied: Tables 2 to 5 are on printed pages 26 to 29 | Footer of each page read by per-page extraction |
| N3 | Applied. The plural "comparison groups'" used in round 1 was wrong (Figure A2 has one comparison series) and was corrected to the singular in round 2 (N16) | Brief text on Figure A2 |
| N4 | Applied | Appendix A.1: "Second, Figure A2 plots the raw data on key funding outcomes" |
| N5 | Applied: the cohort fixed-effects estimate is labelled a different specification and is no longer counted among the checks for ALT-5 | Table A11 and Appendix B.1, as already quoted |
| N6 | Applied in both dependence notes | Acknowledgement of P-2024-06 |
| N7 | Applied | Figure 5 of P-2024-07, rendered and read by the calling session |
| N8 | Applied in Derived calculations, in the calling session's wording | Recomputed: 1 − 0.434 = 0.566; 1 − 0.885 = 0.115 |
| N9 | Applied: the winsorisation finding now gives all three columns of Table C6; the registry row says "0.022 to 0.058 in the tables" | Table C6: 0.058, 0.044, 0.022; −0.112, −0.089, −0.070 |
| N10 | Applied in the brief, the registry row, the index, `REFERENCES.md`, `CHANGELOG.md` and decision 4 above: the two authors are "listed with" Microsoft Corporation and GitHub Inc. The reviewer's proposed text names "Shuyi Xu"; the title page says Kevin Xu, so that name was not used | Title page |
| N11, N12 | Applied | Figure C4 values as read by both the brief author and the reviewer; §5.2: "up to 10% and 27% in absolute terms" |
| N13 | Applied in part: COD-1, REV-1 and the other node cards are named as not applied, and the list says that cards not named were not assessed | — |

After the corrections the claim check gives, for P-2024-06, 43 quotes found,
0 not found, 340 numbers found and 39 not found (the same figure values as
before); for P-2024-07, 41 quotes found, 0 not found, 317 numbers found and
45 not found (the earlier 43 and two more figure values added by N11 and
N12, "11.5%" and "0.062").

The reviewer also left two points for the maintainer: whether M2 is
material (it was applied either way), and the use of `Corrections required`
as a pre-review placeholder, which the reviewer accepts here and calls a gap
in the rules.

## Review 2 — 2026-12-16

[Review 2](issue-147-2026-12-16-c2-intake-batch-14-review-2.md) (reviewer
`claude-sonnet-5-5`, fresh session, reviewed commit `08a527a`) returned
**Corrections required** a second time: two material findings (M3, M4) and
seven non-material ones (N14 to N20). Of the round-1 findings it found 11
resolved, two resolved with a defect introduced by the correction (M1, N3)
and two partly resolved (M2, N10). It confirmed the claim-check counts and
found no defect in states, registry or hashes.

Under the round limit (`governance/independent-review.md`, #163 M9) the
author does not start a third round alone. No correction from review 2 is
applied in this commit; the findings and the positions below go to the
maintainer.

Author's position on the remaining findings:

- M3 and M4 are accepted. Both concern the ALT-5 rows that correction round 1
  rewrote: the P-2024-07 row lists only the checks that shrink the estimate,
  and the P-2024-06 row says the developer-count estimate "changes little"
  when it falls to about 62% to 78% of its baseline. The reviewer's
  replacement texts use numbers already in the briefs' findings.
- N14 to N20 are accepted, including two errors the author introduced in
  round 1: the plural "comparison groups'" (Figure A2 has one comparison
  series) and the lower end of the Table A19 range (0.331, not 0.440).
- Neither finding changes a registry state, a number in `evidence/SOURCES.md`
  or the direction for a C2 card (INT-1 and ALT-3 stay `Cannot distinguish`).

## Correction round 2 (2026-12-16, after the maintainer's decision)

The maintainer chose "correct, third review" on the round-limit decision
(project thread, 2026-12-16). Each finding of review 2 was checked against
the originals (`pdftotext -layout` text of both PDFs) before the change.

| Finding | Action | Checked in the original |
| --- | --- | --- |
| M3 | Applied with the reviewer's text: the P-2024-07 ALT-5 row now also lists the checks that leave the estimates near the main ones, and ends "The support is weak and mixed, as for P-2024-06." | Table C2: 0.054, 0.052, 0.054 and −0.100, −0.107, −0.110. Table C3: 0.043 and 0.023; −0.100 and −0.051. Table C7: 0.038, 0.042, −0.099, −0.083. Table C6 at 1%: −0.112. Table C8 Panel A: 0.032 and −0.033 |
| M4 | Applied in four places, with one change to the reviewer's text: the range is "about 62% to 79%", not "62% to 78%". The reviewer's range covers four of the six Table A15 columns; the two columns with terms for both software groups (−0.458 and −0.500) match Table 3 column V (−0.630) and give 73% and 79%. The finding now names all three Table 3 baselines and the six ratios | Table A15: −0.442, −0.442, −0.400, −0.355, −0.458, −0.500. Table 3: −0.579 (0.133), −0.568 (0.139), −0.630 (0.142). Ratios 76.3, 77.8, 69.1, 62.5, 72.7 and 79.4 percent |
| N14 | Applied: "0.331 (0.084) to 0.712 (0.110)"; "(positive means sooner funding)" added after "Cox models" | Table A19: 0.440 (0.082), 0.331 (0.084), 0.712 (0.110), 0.682 (0.108) |
| N15 | Applied: "listed with Microsoft Corporation and GitHub Inc. on the title page" | Title page |
| N16 | Applied: singular "comparison group's"; the N3 row above is corrected | Figure A2, Panel A (two series) |
| N17 | Applied: locator "(Appendix B.3, Table A16, Panel C)"; "A significant estimate remains in each check"; heading "Other checks the paper reports in support of its reading" | The "limited effects" sentence is in Appendix B.3; Table A8 Panel A −5.754 is larger than the headline |
| N18 | Applied in both briefs with the reviewer's wording | Acknowledgement footnote of P-2024-06: "Manuel Hoffmann", "Frank Nagle" |
| N19 | Applied: "one of its comparability checks" | Appendix A.1: "To warrant comparability … several additional tests" |
| N20 | "about 0.115 or lower" applied. For the second point the text is "the baseline of 0.434 printed in Table 2", not the reviewer's "the comparison group's baseline mean": the note to Table 2 as read does not say what the Baseline row is, so the brief does not assert it | Table 2: Baseline 0.434; 1 − 0.885 = 0.115 |

No registry state, no number in `evidence/SOURCES.md` and no direction label
changed. Checks on the corrected text: validator, evidence-state check,
Repository Intelligence verify and gate (base `17701c6`) pass. Claim check:
P-2024-06 43 quotes found, 0 not found; 344 numbers found, 47 not found (the
39 figure reads recorded before, plus eight computed ratios in the Table A15 finding: 62% and 79% in its
heading and 76%, 78%, 69%, 62%, 73%, 79% in its text). P-2024-07 41 quotes, 0 not found;
317 numbers found, 45 not found, unchanged. The third independent review is to be filed as
`governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-review-3.md`.

## Review 3 (2026-12-16)

The third independent review (claude-sonnet-5-5, fresh clean session, on
`14a9d92`) is filed verbatim as
`governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-review-3.md`.
Outcome: **Confirmed**. It found M3, M4 and N14 to N20 resolved, judged both
departures from the round-2 reviewer's text correct on the originals, and
listed five non-material observations (N21 to N25) on which the outcome does
not depend.

After the review the author changed only status text: `independent_review` is
`Confirmed` in both briefs' front matter and in the work record, and the
"Current state" and "Independent review" passages of both briefs name the
outcome. No finding text, number, direction or registry row changed after the
reviewed commit.

N21 to N25 are accepted by the author but **not applied here**, so that the
confirmed text stays the text that merges. They are carried to the final
verification PR of the C2 intake, which is reviewed in full:

- N21: the P-2024-06 ALT-5 row should say a significant estimate remains "in
  each check that re-estimates the Copilot term (Panel C replaces it with
  other measures)".
- N22: the Table A15 finding should print 62.5%, the smaller samples of the
  three attention-interaction columns, and that Table A15 does not state its
  release date.
- N23: the P-2024-07 ALT-5 row should give all three winsorisation columns of
  Table C6, not only the 1% column.
- N24: the P-2024-06 ALT-5 row should say the developer-count estimate falls
  by a proportion similar to the funding estimate, and should not attribute
  the column count to the paper.
- N25: the "Review 2" section above quotes the reviewer's superseded range
  "62% to 78%"; correction round 2 uses 62% to 79% over six columns.

## What remains

- N21 to N25 above, in the final verification PR.
- The maintainer's decision on the E3 cap for P-2024-07 before any matrix row
  uses it.
- Final verification of all C2 intake sources in a separate PR; both sources
  stay `Reviewed brief` / `In progress` until then.
