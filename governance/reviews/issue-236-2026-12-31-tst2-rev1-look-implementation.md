# Issue #236 (step 6): what the briefs left out for TST-2 and REV-1 — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-31. Branch: `issue-236-tst2-rev1`, on top of `issue-236-hum3-req1-brief-gaps`. Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6; live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143). This is the author's record and not an independent review.

Primary flow: Flow D. The look at the originals that the rule *What a brief leaves out* of `governance/hypothesis-evaluation.md` asks for before a matrix is labelled, made for the 23 sources that are to have a row in TST-2 or REV-1 and whose original could be opened, and what it found, written into their briefs.

## Approval

- *The look and the order.* The maintainer accepted the [proposal, draft 3](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8258256361) on 2026-12-31 (15:37 UTC, "Ок роби всі", "OK, do all"; [decision record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8258430642)): the rule, and TST-2 and REV-1 as the next two cards.
- *The conditions of the two cards.* Accepted on 2026-12-31, 20:08 UTC ([decision record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264320803)). They define the outcomes, neighbours and exposures that the sessions looked for.
- *One verification at the end.* Decided on 2026-12-31, 20:00 UTC ([decision record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)): the sources whose briefs #236 changes are verified once, at the end of #236.
- *Four readings.* The look also found four places where a brief reads its source wrongly in our own words (P-2026-33, P-2026-09, P-2025-12, P-2025-10). They are repository readings of evidence. They are not changed here; their old and new wording goes to the maintainer first. *Added 2027-01-01:* the maintainer approved all four ([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8282642703)), and they are written in this change ([implementation record of TST-2](issue-236-2027-01-01-tst2-labelling-implementation.md)).

## What was done

Eight sessions of `claude-sonnet-5-6` compared each brief with its original, page by page, figures and appendices included. Each was a new session that had labelled no row, and each worked from copies without the labels. The [task texts and copies](issue-236-2026-12-31-tst2-rev1-look-tasks.md), the [removed passages](issue-236-2026-12-31-tst2-rev1-look-passages.toml) and the reports are filed: `issue-236-2026-12-31-tst2-rev1-look-report-01.md` to `-08.md`.

- **Added.** 122 results that the briefs did not record are now in a table of each brief: *Further results of the original (2026-12-31, #236)*, or *Further results of the original, second look (2026-12-31, #236)* where the first look of this day had already added a table. The words are those of the report, with the changes named under *Differences from the reports*. The table says what the original reports and not what it means for a hypothesis.
- **Corrected.** 13 passages of 9 briefs that were wrong, imprecise or out of date are changed in place. A script replaces a passage only where the old words stand exactly once.
- **Calculated from released data.** The brief of P-2026-14 gains two sections: the ratings after the extension task, and what the category "override" of its Table 2 counts. By the rule they give no row a direction.
- **Reset.** Six sources that were still `Verified` go to `Needs re-verification`, with `Last verified` at —, in the front matter and in `evidence/SOURCES.md`: P-2025-10, P-2025-12, P-2026-01, P-2026-09, P-2026-14 and P-2026-18. The others were reset on the same day by the [first look](issue-236-2026-12-31-look-implementation.md). The identity and the version of every source are unchanged, and evidence review stays `Reviewed brief`.

| Source | Report | Results added | Passages corrected | Parts for which it was looked through |
| --- | --- | --- | --- | --- |
| P-2026-12 | 1 | 8 | 2 | REV-1 review process; REV-1 mechanism; TST-2 |
| P-2026-04 | 2 | 6 | — | REV-1 review process; REV-1 mechanism |
| P-2025-11 | 2 | 4 | — | REV-1 review process; REV-1 mechanism |
| P-2026-16 | 3 | 4 | — | REV-1 review process; REV-1 mechanism |
| P-2025-03 | 3 | 6 | — | REV-1 review process; REV-1 mechanism |
| P-2024-03 | 3 | 5 | — | REV-1 review process |
| P-2026-32 | 4 | 3 | — | REV-1 review process |
| P-2026-33 | 4 | 9 | 1 | REV-1 review process; REV-1 mechanism; TST-2 |
| P-2026-34 | 4 | 7 | — | REV-1 review process; REV-1 mechanism |
| P-2026-35 | 5 | none | — | REV-1 review process |
| P-2026-37 | 5 | 3 | — | REV-1 review process |
| P-2026-42 | 5 | 2 | — | REV-1 review process |
| P-2026-07 | 6 | 4 | 2 | TST-2 |
| P-2026-09 | 6 | 9 | 1 | REV-1 mechanism; TST-2 |
| P-2026-18 | 6 | 4 | 1 | TST-2 |
| P-2026-13 | 6 | 5 | — | REV-1 mechanism; TST-2 |
| P-2025-02 | 7 | 1 | — | REV-1 mechanism |
| P-2026-01 | 7 | 9 | — | REV-1 mechanism |
| P-2025-12 | 7 | 8 | 1 | REV-1 mechanism |
| P-2025-10 | 7 | 12 | 2 | REV-1 mechanism |
| P-2026-05 | 8 | 4 | — | REV-1 mechanism |
| P-2026-15 | 8 | 4 | 1 | REV-1 mechanism |
| P-2026-14 | 8 | 5 | 2 | REV-1 mechanism |

D-2025-11 is also to have a row in REV-1. Its page could not be opened: the network of this session refuses the host. By the rule it is labelled from its brief, and the labelling record will say so.

## What the author checked, and what not

- A script looked for every number of the added tables in the text layer of the originals, and for every quotation. What it did not find are values read off a figure, calculations, the page of P-2025-11 (its text and charts were read separately), and line breaks inside a quotation.
- The author opened the original for each of the 13 corrections, for the four readings, for chart 1 of P-2025-11, Figure 4 of P-2026-32 and Figure 13 of P-2026-05, read the published code of P-2026-12 behind the rows that cite it, and calculated the numbers of P-2026-14 again with separate scripts.
- The author did not open the original for every one of the 122 results. The independent review of the labelling opens the originals of the rows that are labelled, and the end audit covers each source.

## Differences from the reports

1. **P-2025-03, event study.** Report 3 gives the p-values of the months before Copilot as .154 to .789. Appendix Table 10 of the paper also has .987, so the brief says .154 to .987.
2. **P-2026-32, Figure 4.** Report 4 calls it a box plot and reads a longest value. It is a violin plot with an inner box, and the brief says how far the violin reaches.
3. **P-2025-03, stars.** Report 3 found significance stars missing in two tables. The author's script of the first look had dropped them; they were restored in the branch of the first look (`3b2bb41`).
4. **Findings without a row.** Findings that concern the brief's own words are carried out as corrections in place, or are among the four readings. One, on the order of the quarters in P-2025-11, is reading 1 of the [ten earlier readings](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8263303135).
5. **Small changes of wording** in some added rows: words of the report that spoke of the report itself, a formula set in words, two sentences made clearer. None changes a number.
6. **P-2026-14.** Session 8 ran `git log` and `git ls-files` in the read-only clone of the authors' data, with hooks switched off, although its task said to read the clone as text only. No file of the clone was run or changed. The free answers of the participants are not quoted here, because the data have no license; the report says that they point both ways.
7. **Three small points of review 2 of pull request #258** on the brief of P-2026-14 (N1 to N3) are carried out here.
8. **P-2026-12.** The sessions could not explain why the revert coefficient of Table IV (about −6 to −7 percentage points) is larger than the share of reverts in Figure 8 (about 1.5% to 3.6%). The source does not explain it. The brief gives both numbers.

## What follows in #236

The rows of TST-2 are labelled next by two models from copies, and those of REV-1 once the readings are answered. P-2026-14 joins the sources of HUM-3 and COD-1 whose rows are labelled again, because its brief has changed again.
