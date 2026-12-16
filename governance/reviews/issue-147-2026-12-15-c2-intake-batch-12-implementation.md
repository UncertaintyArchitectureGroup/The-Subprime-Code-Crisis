# Issue #147, C2 intake batch 12 — Flow A implementation record

Date: 2026-12-15. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-12`, stacked on the batch 11 branch (head
`54d39ae`, no PR yet: its second review returned `Corrections required` and
the maintainer's decision under the round limit is pending), which is
stacked on batch 10 (draft PR #193) and batches 9 to 1 (draft PRs #192,
#191, #189, #188, #187, #186, #185, #180 and #179, base `origin/main`
`96e3b5b`).
Input: the [C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 11 implementation record](issue-147-2026-12-15-c2-intake-batch-11-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #147 (C2); #143.
- Role: evidence-scout work for Flow A (no role file changes); the
  independent review is by a different model, as `research/models.yaml`
  requires.
- Maintainer approval: maintainer's instruction of 2026-12-12 in the project
  thread (Flow A intake of the 26 accepted C2 candidates in reviewed
  batches).
- Selected primary flow: **Flow A — Add source**, for two objects.
- Files in scope: two new briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-15-issue-147-c2-intake-batch-12.toml`; RI
  output.
- Source IDs in scope: P-2025-20, P-2024-05.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model (Claude Opus 5.5) in a
  clean session.
- Substantive-change discussion potentially required: No finding touched a
  report claim, verdict, protocol, map or attribution text.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
protocols, maps and `governance/memory.md`. No matrix row is written; the
derived-verdict rules of #181 therefore do not apply to this change.

## Duplicate and version check against the registry

No registered source has either arXiv identifier or title; a search of
`evidence/SOURCES.md` and `REFERENCES.md` for "2511.06545", "2409.08379",
"Digital Entrepreneurship", "Bhatia", "Yeverechyahu" and "Oestreicher"
found no registered source.

Versions. K22: arXiv lists v1 (9 November 2025), v2 and v3 (8 September
2026); the register says the versions differ materially and that Flow A
must use v3. K49: arXiv lists v1 (12 September 2024), v2 (13 May 2025), v3
(10 June 2025) and v4 (24 May 2026).

## Access method and its limits

- The abstract pages and PDFs were fetched from `arxiv.org` with `curl`,
  each into a directory of its own, and converted with `pdftotext` in layout
  mode and in reading order.
- K22 v3: 56 pages, sha256 prefix `2c282ea4a4cdc8df`. Read in full:
  sections 1 to 5, Tables 1 and 3 to 8, Appendix Tables A2 and A4, Appendix
  B. Captions and notes only: Table 2, Figure 1, the other appendix figures
  and tables. Appendix Table A5 and the first guideline of the prompt in
  Appendix Table A1 were read after independent review 1; the rest of the
  prompt was not read. Not read: v1 and v2.
- K49 v4: 53 pages, sha256 prefix `266511c03b4007b0`. Read in full:
  sections 1 and 3 to 6, Tables 2 to 7, Appendix Tables A1 to A10 and B1 to
  B18, Appendices C and D. Section 2 for the research questions; figures for
  captions and notes only. Not read: v1 to v3; the copy the title page links
  to outside arXiv.
- Figures were not rendered in the first version. After independent review
  1, K49 Figures 4, 5 and B1 (pages 16, 18 and 46 of the PDF) were rendered
  and read; values taken from them are approximate. K22 Figure 1 was not
  rendered; the brief relies on the paper's description of it.

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K22 | P-2025-20, `evidence/primary/2025-cao-ai-coding-digital-entrepreneurship.md` | arXiv v3, 8 September 2026 | Abstract page; PDF text (56 pages) | `2c282ea4a4cdc8df` | Reviewed brief / In progress / — |
| K49 | P-2024-05, `evidence/primary/2024-yeverechyahu-copilot-open-source-innovation.md` | arXiv v4, 24 May 2026 | Abstract page; PDF text (53 pages) | `266511c03b4007b0` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- **K22, affiliation.** The register gives London Business School for the
  second author; v3 gives Copenhagen Business School.
- **K22, direction.** The register's "May support INT-1" is not adopted.
  The source measures market entry and website survival, not justification,
  selection practice, effort or value, and its financing result points the
  other way; the direction is `Cannot distinguish (indirect; weak)`.
- **K22, units.** The paper writes the survival coefficients as percentages
  ("3.5%", "5.8%"); on a 0/1 outcome they are percentage points, and the
  brief says so. With venture controls the partial-exposure coefficient
  carries no significance mark.
- **K22, prior trend.** Added: for the software-experienced share the 2021
  coefficient (0.044) is of the same order as the post-period ones.
- **K22, dependence.** Confirmed and recorded in both briefs' terms: same
  platform as P-2026-23 (K23).
- **K49, headline.** Confirmed: 28% to 40% more commits across three
  estimators for Python against R. Added: the within-Python design gives
  20% to 27%.
- **K49, composition.** The register says incremental contributions "rise
  significantly more". Added: the test is on counts, between categories of
  different size; in logarithms the ordering holds for Python against R and
  the coefficients are close for Rust against Haskell; no test of the
  logarithmic difference is reported.
- **K49, classification.** Added: the function rule and the message
  classifier (agreement 79.5%, kappa 0.72); 44.7% of the additional commits
  fall in message categories the paper does not report.
- **K49, funding and conflicts.** Filled from the title page: Horizon 2020
  and a university centre; no conflict statement.

## Decisions and judgment calls

1. **Classification and IDs.** Both are primary empirical research. The ID
   year follows first public submission: K22 on 9 November 2025, P-2025-20;
   K49 on 12 September 2024, P-2024-05. Each is the next free number in its
   year.
2. **Reviewed objects.** K22 v3 and K49 v4, the latest arXiv versions on
   2026-12-15, stated on every surface.
3. **Independence.** K22 shares a platform with P-2026-23; recorded in the
   brief, the registry row and the index. K49 shares the comparison and the
   2021 Copilot event with P-2025-03; whether the samples overlap was not
   checked.
4. **Design class.** `quasi-experimental` for both.
5. **Directions.** K22: INT-1 and ALT-3 `Cannot distinguish (indirect;
   weak)`; ALT-4, ALT-5 and HUM-1 `Context`. K49: INT-1 and ALT-3 `Cannot
   distinguish (indirect; weak)`; ALT-5, DEBT-1 and HUM-1 `Context`. Neither
   source measures the INT-1 endpoint (justification of admitted work and
   value per effort), so results in either direction on a proxy get the
   indirect label. No matrix row is written.
6. **Major concerns.** K22: four (selection, confounding, measurement,
   transparency). K49: four, per independent review 1 (selection,
   confounding, measurement, transparency). The first version marked K49
   measurement `Minor concern` and flagged the call for the reviewer; the
   reviewer's reason is that the function rule has no reported check and the
   classifier's agreement is not reported for the two categories used.
7. **Conflict of interest.** `No concern` for both (university authors),
   with the open question for the maintainer on unstated conflict
   statements repeated in each brief. K22 acknowledges a data vendor's
   programme as part funder of the data collection.
8. **K49, counts against proportions.** The brief states, as the
   repository's reading, that a larger rise in counts for a category about
   five times as frequent does not by itself show a change in composition,
   and that the paper's proportional evidence is its logarithmic models. The
   ratios on pooled sample means in "Derived calculations" are the
   repository's and are labelled so. The brief does not say the authors'
   conclusion is wrong; it says for which language pair the proportional
   shift is shown.
9. **K49, C1 relevance.** The total-volume result concerns the coding node.
   No C1 card or matrix is touched (the C1 matrices are being re-derived
   elsewhere); routing is left to final verification.
10. **Repository observations that are not in the papers**, each a
    statement about what the text does or does not contain: K22, that the
    financing models condition on an outcome that exposure changes, which
    the authors justify by the rarity of financing among non-survivors
    (footnotes 3 and 11) without discussing the selection; K49, that no source is cited for the
    footnote on why R was unsupported, that the matched sample's flow and
    balance are not reported, and that removal of automated commits is not
    stated.

## Repository-wide search and claim-to-source trace

Search on 2026-12-15 with `git grep -i` at the base `54d39ae` over `report/`,
`README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` for
"2511.06545", "Digital Entrepreneurship", "Founder Expertise", "Bhatia",
"2409.08379", "Yeverechyahu", "Oestreicher" and "Open-Source Innovation":
no hit for a registered use. The brief of P-2026-23 mentions K22 by its
candidate number in its dependence note.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B12-1 | Two new bibliography entries | `REFERENCES.md` | The briefs | Direct | Added in this commit |
| T147B12-2 | Two registry rows with "Can support" summaries | `evidence/SOURCES.md` | The briefs | Direct | Added in this commit |
| T147B12-3 | Two index entries | `evidence/primary/README.md` | The briefs | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses the sources. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
K22: exp(0.205)-1 = 22.8%; 0.035/0.424 = 8.3%; 0.058/0.424 = 13.7%;
0.031/0.424 = 7.3%; 0.051/0.424 = 12.0%; 0.051/0.343 = 14.9%;
14,042/33,155 = 42.4%; 33,155/41,487 = 79.9%;
11,743+21,403 = 33,146; 4,961+9,053 = 14,014
K49: 0.800+6.016 = 6.816; 1.879+3.704 = 5.583; 1.472+2.299 = 3.771;
6.816-3.771 = 3.045; 3.045/6.816 = 44.7%;
6.816/17.235 = 39.5%; 5.496/17.235 = 31.9%; 4.894/17.235 = 28.4%;
4.638/17.097 = 27.1%; 4.328/17.097 = 25.3%; 3.431/17.097 = 20.1%;
exp(0.186)-1 = 20.4%; exp(0.397)-1 = 48.7%; exp(0.191)-1 = 21.0%;
exp(0.259)-1 = 29.6%; exp(0.094)-1 = 9.9%; exp(0.099)-1 = 10.4%;
exp(0.093)-1 = 9.7%; exp(0.114)-1 = 12.1%;
2,000-348 = 1,652; 29,050/2,374 = 12.2; 24,739/13 = 1,903;
13.40/15.91 = 84.2%; 6.016/6.816 = 88.3%; 6.56/8.90 = 73.7%;
3.704/5.583 = 66.3%; 6.41/9.63 = 66.6%; 2.299/3.771 = 61.0%;
3.93/6.06 = 64.9%; 2.330/4.085 = 57.0%;
0.276+0.902 = 1.178; 1.915+7.942 = 9.857; 0.254+2.342 = 2.596;
0.676+3.092 = 3.768
```

The paper prints 39.55% where the script gives 39.5% (6.816 / 17.235 =
0.39548); the brief quotes the paper's figure.

Every quotation in the briefs was checked by script against the extracted
texts; the strings not found are repository phrases (register wording, the
placeholder value and the register's earlier title for K22). One K22
quotation that crossed a page break was shortened.

## Correction round 1 — 2026-12-15

[Independent review 1](issue-147-2026-12-15-c2-intake-batch-12-review-1.md)
(Claude Opus 5.5, head `ff4a64c`) returned **Corrections required**: four
material and twelve non-material findings; every quotation and recomputed
number matched. Each finding was checked against the original before the
text was changed; K49 Figures 4, 5 and B1 were rendered and read for M3.

| Finding | Action |
| --- | --- |
| M1 (K22: the 2021 survival coefficient has the same sign and about half the size of the effect; the reference year includes a treated quarter) | Accepted. Table 5 Model 3, Table 7 and Table 3 checked. Paragraph replaced with the reviewer's text; registry row extended. |
| M2 (K22: "confined to" and "null for the rest"; triple interactions and Appendix Table A5 column 6 omitted) | Accepted; the heading read a nonsignificant estimate as a null, against the repository's own rule. Bullet replaced with the reviewer's text after checking Tables 8 and A5; registry row and index line reworded. |
| M3 (K49: pre-launch estimates rise towards the launch in Figure 4) | Accepted. Figure 4 rendered: the description matches. For Figure 5 the brief says what the rendered panels show (pre-launch estimates below zero for two outcomes, most intervals including zero) instead of the reviewer's "some upward drift", which the author could not confirm as a steady rise; Figure B1 as the reviewer describes. The reviewer's linear extrapolation is not adopted in the brief because it rests on values read off a plot. The list of what was read is corrected. |
| M4 (K49: measurement validity is `Major concern`; four major concerns) | Accepted. Item replaced with the reviewer's text; count, registry row and decision 6 changed. |
| N1 (K22 locator) | Corrected to §1. |
| N2 (K22: entry does not grow beyond partial exposure) | Added in the paper's words; Figure 1 was not rendered by the author, and the sentence says "is not shown to grow". |
| N3 (K22: the authors justify the restriction to survivors) | Sentence corrected. |
| N4 (K22: prompt assumes 2024 to 2025 tools) | Added to the measurement item with the quotation; the list of what was read is corrected. |
| N5 (K22: moderation estimates offset pre-period gaps) | Added to the interpretation, labelled as the repository's reading, with the coefficients from Tables 6 and 8. |
| N6 (K49: the proportional shift is clear for one classification only) | Brief, index, bibliography and changelog reworded; intervals recomputed (0.334 to 0.460 against 0.145 to 0.227; 0.208 to 0.310 against 0.148 to 0.234). |
| N7 (K49: five times for one pair, three for the other) | Corrected. |
| N8 (K49: dependence on P-2025-03) | Note replaced with the reviewer's text. |
| N9 (K49: end of period and ChatGPT) | Corrected. |
| N10 (K49 registry row) | Test scope stated; percentages as printed. |
| N11 (K49: balanced-panel estimates for low-activity packages) | Added from Table 6. |
| N12 (stale note in the P-2026-23 brief) | Updated; that brief is on the batch 6 branch below this one and is unmerged. |

```text
Round 1 recomputation:
0.397 +/- 1.96*0.032 = 0.334..0.460; 0.186 +/- 1.96*0.021 = 0.145..0.227;
0.259 +/- 1.96*0.026 = 0.208..0.310; 0.191 +/- 1.96*0.022 = 0.148..0.234;
0.022 +/- 1.96*0.019 = -0.015..0.059; 0.038 +/- 1.96*0.017 = 0.005..0.071;
0.017/0.033 = 0.52; 0.017/0.034 = 0.50; 13.40/2.51 = 5.3; 6.56/2.34 = 2.8
```

## Review 2 and correction round 2 — 2026-12-15

[Independent review 2](issue-147-2026-12-15-c2-intake-batch-12-review-2.md)
(Claude Opus 5.5, head `40c68e9`) found all sixteen round-1 findings
resolved and returned **Corrections required** for one new material
finding, with seven non-material observations. The material finding is in
text adopted from review 1: the K22 prior-trend paragraph flagged the 2021
coefficient for survival (the adverse result) and presented the
opposite-sign 2021 coefficient for financing (the favourable result) as a
contrast, although a rising yearly series is the pattern a continuing trend
would produce. This is the second `Corrections required` on this change, so
under the round limit the next step is the maintainer's decision; the
author did not start a third review.

The corrections below were applied so that the text does not stay wrong
while the decision is pending. They have **not** been independently
reviewed.

| Finding | Action |
| --- | --- |
| 1, material (K22 prior trends treated unevenly between survival and financing) | Accepted. Coefficients rechecked in Tables 3, 4, 5 and 7; paragraph, confounding item and registry row replaced with the reviewer's text. |
| Observation 1 (K49 Figure 5: one interval excludes zero) | Added. The author's own render shows the interval ending at about zero; the brief says it reaches zero at most and gives the reviewer's measurement as the reviewer's. |
| Observation 2 (registry phrase) | Corrected. |
| Observation 3 (K22: what the moderation terms compare) | Sentence replaced with the reviewer's text. |
| Observation 4 (K22 Figure 1 from a render; optional) | Not applied: the author did not render Figure 1, and the current sentence is correct per the review. |
| Observation 5 (K49 synthetic plots by type; optional) | Added that they were read for captions only. |
| Observation 6 (stale lines in this record) | Corrected above. |
| Observation 7 (K49 precision item) | Corrected. |

## What remains

- The maintainer's decision on this batch under the round limit; the
  outcome recorded in the briefs, the work record and here.
- The batch 11 decision by the maintainer, on which this branch is stacked.
- The remaining Intent candidates (K61; K48 and K62 need PDFs from the
  maintainer because the host refuses automated access); matrices and
  verdicts under the derived-verdict method; one final-verification PR for
  the whole C2 intake.

## Maintainer's decision and review 3 — 2026-12-15

The maintainer decided on 2026-12-15, on a decision card in the project
thread, that a third review of the corrected text should be done.
[Independent review 3](issue-147-2026-12-15-c2-intake-batch-12-review-3.md)
(Claude Opus 5.5, head `b25cb86`) returned **Confirmed**: review 2's
material finding and its observations resolved, every quotation in both
briefs verbatim, no new material finding, and six non-material observations
on which the outcome does not depend. The front matter of both briefs and
the work record now carry `Confirmed`. The model-diversity check is not
provided by this review.

Handling of the observations, each checked against the original; the
changes have not been reviewed again:

| Observation | Action |
| --- | --- |
| 1 (K22: "about half" is loose for the share) | Applied in the confounding item with the reviewer's sentence (0.044 against 0.081 and 0.059). |
| 2 (K22: entry prior trend from Figure 1; optional) | Not applied: the author did not render Figure 1. Left for final verification. |
| 3 (K49: Figure 5, the other two panels) | Not applied: it rests on values measured from a figure by the reviewers; the current sentence is correct per reviews 2 and 3. Left for final verification. |
| 4 (K22: "advantage") | Applied. |
| 5 (K22: 14,042 against 14,041) | Not accepted. The review says 14,042 does not occur in the paper; it is the number of observations in the descriptive table for surviving ventures (Table 2, Panel B), and the brief's ratio uses it. The regressions use 14,041, which the brief gives two lines later. |
| 6 (K22: "no differential change") | Applied, with the coefficients from Appendix Table A4. |

## Quotes and numbers check (E7) — 2026-12-16

The author ran `tools/claim_check.py` on both final briefs before the pull
request was marked ready for review. The reviews of this batch did not run
it. In both runs the sections checked were: Research question, design and
population; Directly observed findings; Source-author interpretation; Source
strength; Limitations, conflicts and external validity. The plain-text copies
are the `pdftotext` extractions that review 3 read.

```text
evidence/primary/2025-cao-ai-coding-digital-entrepreneurship.md (P-2025-20)
Original text SHA-256 7007350e2078f1915fb508386ec812074bfd56aac5b38dc5e909ca15860b0e16
Quotes: 15 found, 0 not found, 0 not checked
Numbers: 92 found, 1 not found, 0 not checked

evidence/primary/2024-yeverechyahu-copilot-open-source-innovation.md (P-2024-05)
Original text SHA-256 34f59a939086f6c6555d9ebc2855081af10917ecc42b0564c281356dfdad552e
Quotes: 21 found, 0 not found, 0 not checked
Numbers: 184 found, 6 not found, 0 not checked
```

Each miss was checked by hand against the original:

- P-2025-20, −0.015: a repository computation, the lower end of the 95%
  interval 0.022 ± 1.96 × 0.019 from the estimate and standard error the
  paper prints; the brief marks it "about".
- P-2024-05, 1,652: a repository computation, 2,000 − 348, from the pool of
  2,000 packages and the 348 excluded Python packages the paper reports.
- P-2024-05, −3.5: read off the rendered Figure 4; the brief says the values
  are read off the figure and approximate.
- P-2024-05, 95% (twice): the interval level in the legend of Figure 5
  ("95% CI"), which is an image and not in the text extraction; confirmed on
  the rendered figure.
- P-2024-05, 79.5%: printed as "79.50%" in the paper's agreement table.
- P-2024-05, 400: a repository computation, 200 Python plus 200 R commit
  comments.

This is the author's run, not an independent review, and it does not change
the outcome of review 3.
