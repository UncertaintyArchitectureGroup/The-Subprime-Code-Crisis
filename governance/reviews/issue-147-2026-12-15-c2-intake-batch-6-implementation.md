# Issue #147, C2 intake batch 6 — Flow A implementation record

Date: 2026-12-15. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-6`, stacked on batch 5 (draft PR #187, head
`5df87e7`), which is stacked on batches 4, 3, 2 and 1 (draft PRs #186, #185,
#180 and #179, base `origin/main` `3d298f1`).
Input: the [C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 5 implementation record](issue-147-2026-12-15-c2-intake-batch-5-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #147 (C2); #143.
- Maintainer approval: maintainer's instruction of 2026-12-12 in the project
  thread (Flow A intake of the 26 accepted C2 candidates in reviewed
  batches); the decision of 2026-12-14 recorded in
  [#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)
  lets intake continue while new matrices and verdicts wait for its phase 2.
- Selected primary flow: **Flow A — Add source**, for two objects.
- Files in scope: two new briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-15-issue-147-c2-intake-batch-6.toml`; RI
  output.
- Source IDs in scope: P-2026-23, P-2025-18.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model (Claude Opus 5.5) in a
  clean session.
- Substantive-change discussion potentially required: No finding touched a
  report claim, verdict, protocol, map or attribution text.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
protocols, maps and `governance/memory.md`.

## Duplicate and version check against the registry

No registered source has either arXiv identifier or title; a surname search
of `evidence/SOURCES.md` found no author overlap. K23 has one version. K24
has three (12 September 2025, 6 February 2026, 1 May 2026); the register
screened v2 and the reviewed object is v3, the latest. The versions were not
compared. Published versions were not searched for.

## Access method and its limits

- Both abstract pages and PDFs were fetched from `arxiv.org` with `curl` into
  directories of their own and converted with `pdftotext` in layout mode and
  in reading order.
- K23: 40 pages, sha256 prefix `2ee28eb917213e7e`. K24 v3: 25 pages, sha256
  prefix `833ad21daf0644f8`.
- K23, read in full: sections 1 to 7, Appendices B and C; Appendix A in part.
  K24, read in full: abstract, sections 1 and 3 to 6, closing statement. Not
  read: K24 section 2; both reference lists; K24's supplementary materials
  (not in the PDF).

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K23 | P-2026-23, `evidence/primary/2026-kim-generative-ai-solo-entrepreneurship.md` | arXiv v1, 2026-05-11 | Abstract page; PDF text (40 pages) | `2ee28eb917213e7e` | Reviewed brief / In progress / — |
| K24 | P-2025-18, `evidence/primary/2025-li-vibe-coding-product-teams.md` | arXiv v3, 2026-05-01 | Abstract page; PDF text (25 pages) | `833ad21daf0644f8` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- K23. Added: exposure is a date and AI use is not observed; both groups are
  exposed; one pre-release year differs significantly (Table A3); the daily
  Top 10 has a limited number of places, about seven of ten of which are in
  the analysed sample; the one-shot rate was about 95% before
  the release; three figures for the change in the team share of all launches
  disagree (text −2.0 points, Table A6 −15.1, Table A1 implies −4.6), and
  Tables A6 and A7 differ in their Top 10 counts. The register's "May support
  INT-1 (more low-commitment admissions); top outcomes still led by teams" is
  not adopted as a direction. The register notes that K23 partially
  replicates K22's entry finding on the same platform; the brief records the
  dependence.
- K24. The reviewed version is v3, not v2. Added: recruitment through AI-tool
  communities with hands-on use required, 22 selected from 50; no counts per
  theme; the speed-against-reflection tension is the authors' synthesis and
  is attributed in the findings to "Some participants" and "Others" without
  counts, with one quotation each; production use is reported as rare.

## Decisions and judgment calls

1. **Classification and IDs.** Both are primary empirical research.
   P-2026-23 (first submitted 2026) and P-2025-18 (first submitted 2025): the
   next free number in each year.
2. **Design classes.** K23 quasi-experimental (difference-in-differences and
   event study around a date); K24 descriptive.
3. **States.** `Reviewed brief` / `In progress` / —, as in earlier batches.
4. **Locator and quote per finding**, anticipating E7 of #181.
5. **Directions.** K23: INT-1 and ALT-3 `Cannot distinguish (indirect;
   weak)`, because more low-commitment entry is predicted by both and the
   discriminating observation (value or learning per effort) is absent; ALT-5,
   ALT-1 and (after review 1) ALT-4 `Context`. K24: INT-1, ALT-3, INT-2, HUM-1 and REQ-1 all
   `Context`, because nothing is compared and no outcome is measured. No
   matrix row is written.
6. **Conflict of interest.** K23 `No concern`: the rubric item asks whether
   the producer sells something the result promotes, and university authors
   are assessable on that from their affiliation without a statement. K24
   `Major concern`: two authors have company affiliations and nothing in the
   paper says what those companies sell or whether there is a conflict, so
   the item is unstated. This follows the reading applied in batch 5; the
   question remains open for the final-verification PR and the maintainer.
7. **K23 table inconsistencies** are reported as the brief's observations and
   are not used to discount the Top 10 result, which is internally consistent
   between the text and Table A6.

## Repository-wide search and claim-to-source trace

Search on 2026-12-15 with `git grep -i` at the base `5df87e7` over `report/`,
`README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` for
"2509.10652", "2605.10291", "Vibe Coding in Product Teams", "Solo
Entrepreneurship" and "Product Hunt": no hit.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B6-1 | Two new bibliography entries | `REFERENCES.md` | The briefs | Direct | Added in this commit |
| T147B6-2 | Two registry rows with "Can support" summaries | `evidence/SOURCES.md` | The briefs | Direct | Added in this commit |
| T147B6-3 | Two index entries | `evidence/primary/README.md` | The briefs | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses either source. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
K23: 41,169/29,326 = 1.404; exp(0.621)-1 = 0.861; exp(0.264)-1 = 0.302;
     1,664.53*32 = 53,265; 3,339.94*32 = 106,878; sum 160,143;
     345.75/1,664.53 = 20.8%; 541.50/3,339.94 = 16.2%;
     Table A6 "All": 22,405 + 58,353 = 80,758; 0.191 - 0.342 = -0.151;
     Table A7 counts: 6,461 pre, 6,703 post (Table A6 Top 10: 6,616, 6,919);
     6,616/(32 months) = about 6.8 per day; 97 - 95.1 = 1.9 points against b = 0.009
K24: roles 9+4+2+3+4 = 22; experience 10+7+5 = 22; size 9+4+2+4+3 = 22;
     regions 12+8+2 = 22; 22/50 = 44%; 617/22 = 28;
     Figure 1 participant lists: 13, 7, 7 and 1
```

Every quotation in the two briefs was checked by script against the extracted
texts; the only strings not found are repository phrases (register routing and
relationship wording, the placeholder value, one sentence of the hypothesis
register).

## Correction round 1 — 2026-12-15

The first independent review (Claude Opus 5.5, head `86673e5`,
[record](issue-147-2026-12-15-c2-intake-batch-6-review-1.md)) returned
`Corrections required` with four material findings and fifteen non-material
ones. Each was checked against the original text before it was applied.

| Finding | Correction |
| --- | --- |
| M1 (material) K23: Selection rested on "All launches on the platform", which the paper does not say | Now Major concern: sample construction unstated and the ranked subsample unexplained; four major concerns. |
| M2 (material) K23: "never updated" | "not updated on the platform within 12 months" in the brief, the registry row and the changelog. |
| M3 (material) K24: "single participants" | The paper's own quantifiers ("Some participants", "Others", "A recurrent finding") with no count and one quotation each, in the brief, the registry row and this record. |
| M4 (material) K24: favourable intent-articulation findings omitted | Stage 1 finding added with Figure 1 counts; REQ-1, INT-1 and INT-2 rows and the interpretation updated. |
| N1 Top 10 places | Ten places a day, about seven in the analysed sample (974 days per window); the "All" tier's pre-release base (209 above Top 50) recorded; references entry reworded. |
| N2 Tables A6 and A7 | Team counts agree; the gap is in solo launches. |
| N3 confounding wording | Common shocks are absorbed in the entry model; differential shocks and the before-and-after outcomes are named. |
| N4 further inconsistencies | 2019 estimate, log of one plus, median against mean, "majority" against 0.497 added. |
| N5 "215 additional such entries" | Quoted and compared with Table A1. |
| N6 index wording | "about half of the daily Top 10, a share that rose slightly". |
| N7 vote mobilisation | ALT-4 Context row added. |
| N8 dependence on K22 | Recorded in the brief and above. |
| N9 register quotation | Corrected to K23's own relationship text. |
| N10 conflict-of-interest ratings | Unchanged; the first author's unexplained affiliation is noted for K24. |
| N11 recruitment channels | Quoted in full. |
| N12 omissions on junior roles and stigma | §5.2 sentence, "widespread" and the P20 quote added. |
| N13 P3 quote | Quoted in full under a handoff finding. |
| N14 K24 transparency | Now Major concern (supplement could not be located); five major concerns. |
| N15 section 2 | No change; the reviewer read it and found no study findings. |

## Review 2 — 2026-12-15

The repeat review (Claude Opus 5.5, head `d9c5ca1`,
[record](issue-147-2026-12-15-c2-intake-batch-6-review-2.md)) found all
nineteen corrections adequate and returned `Confirmed` with seven
non-material observations. They are applied in the record commit without a
further review:

| Observation | Change |
| --- | --- |
| N-a "fixed number of daily places" left in two places; ALT-4 missing from decision 5 | Both reworded; decision 5 updated. |
| N-b rank-tier outcome and common shocks | The confounding item now separates the one-shot outcome from the team-share outcome. |
| N-c K24 registry row quantifier | "participants describe … (five named in Figure 1)". |
| N-d Figure 1 item shortened | Full item wording restored in the REQ-1 row. |
| N-e stigma quantifier | "Some participants reported feeling judged" quoted; HUM-1 row updated. |
| N-f §5.2 sentence cut short | Qualifying clause added; "this review" reworded. |
| N-g K23 registry row | The Figure 4 coefficient is named beside the text's figures. |

## Open items

- The maintainer's merge decision; the rubric question on unstated items.
- The remaining Intent and Design candidates; matrices and verdicts after
  phase 2 of #181; one final-verification PR for the whole C2 intake.
