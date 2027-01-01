# Issue #236 (step 6): what the briefs of 38 sources left out — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-31. Branch: `issue-236-hum3-req1-brief-gaps`, on top of `issue-236-released-data-and-brief-gaps` (pull request #258). Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6; live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143). This is the author's record and not an independent review.

Primary flow: Flow D. The one-time look at the originals that the rule *What a brief leaves out* of `governance/hypothesis-evaluation.md` asks for, made for the sources that have a row in HUM-3 or REQ-1, and what it found, written into their briefs.

## Approval

- *The look.* The maintainer accepted part 2 of the [proposal, draft 3](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8258256361) on 2026-12-31 (15:37 UTC, "Ок роби всі", "OK, do all"; [decision record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8258430642)): a one-time look for the 39 sources of HUM-3 and REQ-1. P-2026-14 had its look in pull request #258; this record is for the other 38.
- *One verification at the end.* The maintainer decided on 2026-12-31 (20:00 UTC) that the sources whose briefs #236 changes are verified once, at the end of #236 ([decision record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
- *Ten readings.* The look also found ten places where a brief reads its source wrongly in our own words. Their old and new wording is in [a proposal](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8263303135). They are repository readings of evidence, so they are changed only when the maintainer has approved them. *Added 2027-01-01:* the maintainer approved all ten ([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8282642703)), and they are written into the briefs in this change ([implementation record of TST-2](issue-236-2027-01-01-tst2-labelling-implementation.md)).

## What was done

Eleven sessions of `claude-sonnet-5-6` compared each brief with its original, page by page, figures and appendices included. Each was a new session that had labelled no row, and each worked from copies without the labels. The [task texts](issue-236-2026-12-31-look-tasks.md), the two lists of removed passages ([first](issue-236-2026-12-31-look-passages.toml), [second](issue-236-2026-12-31-look-passages-2.toml)) and the reports are filed: `issue-236-2026-12-31-look-report-01.md` to `-11.md`.

- **Added.** 303 results that the briefs did not record are now in a table of each brief, *Further results of the original (2026-12-31, #236)*. The words are those of the report; a script set the table, gave each row a short name and carried out the small corrections of the author's checks. The table says what the original reports and not what it means for a hypothesis.
- **Corrected.** 63 passages of 25 briefs that were wrong, imprecise or out of date are changed in place. Many of them only said that a figure had not been read. The script replaces a passage only where the old words stand exactly once.
- **Reset.** The 38 sources go to `Needs re-verification`, with `Last verified` at —, in the front matter of each brief and in `evidence/SOURCES.md`. Each brief has a dated first section that says so. The identity and the version of every source are unchanged, and evidence review stays `Reviewed brief`.

| Source | Report | Results added | Passages corrected | Rows of the source in HUM-3 and REQ-1 |
| --- | --- | --- | --- | --- |
| P-2023-03 | 7 | 11 | 2 | HUM-3 mechanism |
| P-2023-04 | 10 | 5 | 3 | REQ-1 main |
| P-2024-03 | 8 | 15 | — | HUM-3 remedy-tools |
| P-2024-04 | 10 | 12 | 3 | REQ-1 main |
| P-2025-02 | 8 | 4 | — | HUM-3 mechanism |
| P-2025-03 | 8 | 11 | 2 | HUM-3 occurrence; HUM-3 premise |
| P-2025-11 | 2 | 6 | — | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise |
| P-2025-15 | 10 | 6 | 3 | REQ-1 main |
| P-2025-16 | 10 | 4 | 1 | REQ-1 main |
| P-2025-17 | 10 | 7 | 3 | REQ-1 main |
| P-2025-18 | 10 | 7 | 1 | REQ-1 main |
| P-2026-04 | 2 | 12 | 1 | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise |
| P-2026-05 | 7 | 12 | 2 | HUM-3 mechanism |
| P-2026-07 | 8 | 6 | 2 | HUM-3 remedy-tools |
| P-2026-08 | 8 | 6 | 3 | HUM-3 remedy-tools |
| P-2026-10 | 7 | 6 | — | HUM-3 mechanism |
| P-2026-11 | 7 | 11 | 5 | HUM-3 mechanism |
| P-2026-12 | 1 | 10 | 2 | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise; HUM-3 remedy-tools |
| P-2026-13 | 6 | 2 | — | HUM-3 remedy-prose |
| P-2026-15 | 7 | 7 | — | HUM-3 mechanism |
| P-2026-16 | 11 | 20 | 11 | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise |
| P-2026-17 | 9 | 10 | 1 | HUM-3 remedy-tools; REQ-1 main |
| P-2026-19 | 9 | 11 | 2 | REQ-1 main |
| P-2026-20 | 9 | 9 | — | REQ-1 main |
| P-2026-21 | 9 | 11 | — | REQ-1 main |
| P-2026-22 | 9 | 4 | 1 | REQ-1 main |
| P-2026-31 | 3 | 9 | 4 | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise; HUM-3 remedy-tools |
| P-2026-32 | 3 | 6 | — | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise |
| P-2026-33 | 3 | 5 | 2 | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise; HUM-3 remedy-tools |
| P-2026-34 | 4 | 8 | 3 | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise |
| P-2026-35 | 4 | 4 | 1 | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise |
| P-2026-36 | 5 | 5 | 1 | HUM-3 mechanism |
| P-2026-37 | 5 | 2 | — | HUM-3 mechanism; HUM-3 remedy-tools |
| P-2026-38 | 4 | 10 | — | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise |
| P-2026-39 | 6 | 7 | — | HUM-3 mechanism; HUM-3 remedy-prose |
| P-2026-40 | 6 | 6 | 1 | HUM-3 mechanism; HUM-3 remedy-prose |
| P-2026-41 | 5 | 10 | — | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise; HUM-3 remedy-tools |
| P-2026-42 | 5 | 6 | 3 | HUM-3 mechanism; HUM-3 occurrence; HUM-3 premise; HUM-3 remedy-tools |

## What the author checked, and what not

- A script looked for every number of the added tables in the text layer of the originals. The numbers that it did not find are values read off a figure, calculations that the report marks as its own, and numbers that stand in an image or are printed with a comma for the point.
- The author opened the pages and figures behind the ten readings and behind the findings for P-2026-16 (Figures 1 to 5, 7, 8 and 20, pages 2, 36 and 37), and measured the bars of Figure 3 of P-2024-04.
- The author did not open the original for every one of the 303 results. The independent review of this change opens the originals of the rows that are labelled again, and the end audit covers each source.

## Differences from the plan and from the reports

1. **P-2026-16 came later.** Its original could not be downloaded when the first ten reports were made; the maintainer then allowed the host. Its look was made on the same day, from copies made at the head of pull request #258. The original is in the private folder of the project and not in this repository.
2. **Three findings on P-2026-16 are not in its table** (rows 21 to 23 of report 11). They concern the brief's own words and are carried out as corrections in place. The numbers that row 21 names stand in other rows of the table. The direction for solo maintainers, which row 22 names, is also part of reading 10.
3. **Rows of other matrices.** Nineteen of the 38 sources also have rows in matrices that are not labelled again yet. Those rows are labelled with their own cards, after a look for the outcome of each card.

## What follows in #236

The rows of HUM-3 and REQ-1, and of COD-1, whose briefs now record something new on the outcome, a neighbour or the exposure are labelled again by two models from copies. This waits for the maintainer's answer on the ten readings, because a labeller reads the same passages. *Added 2027-01-01:* the answer is in, and that labelling follows in a later pull request.
