# Issue #208, AC-5, batch 4: source strength checklists for 11 documentary and 9 secondary briefs (implementation record)

- Date: 2026-12-20. Checklists drafted by two claude-opus-5-5 sessions in the source-reviewer role (one per directory); record and scope by claude-fable-5-2. Branch `issue-208-checklists-batch-4`, from `main` at `d6ff278`.
- This is the author's record, written before independent review. It does not state that anything is reviewed, verified, merged or ready for merge.

## Scope

After batch 3, 24 briefs had no `## Source strength` section. This batch takes the 20 of them that are `Verified`: 11 files under `evidence/documentary/` and 9 under `evidence/secondary/`. The file `evidence/documentary/project-provenance.md` holds three records (D-2026-05, D-2026-06, D-2026-07); its one section marks each record.

Each brief gains one `## Source strength` section in the template's form and nothing else changes (checked by script against the base). Under `governance/status-model.md` ("Source strength checklist") this does not trigger Flow D; every source keeps its state and date. No matrix, strength or verdict changes in this PR.

All 20 are treated as grey or vendor literature: the six study items are `Not applicable` and the five grey-literature items carry the marks.

Not covered by #208's rule, because they are not `Verified`: D-2025-05 (`terminology-provenance.md`, `Needs re-review`), S-2025-01 (`Needs re-review`), M-1984-01 (`Needs re-review`) and P-2024-02 (`Brief in progress`). After this batch they are the only briefs without a checklist.

## Marks

N = `No concern`, m = `Minor concern`, M = `Major concern`, n/a = `Not applicable`. Columns are the five grey-literature items. The tables are the drafters'.

### Documentary

| Source ID | Kind | Producer authority | Method stated | Objectivity and conflict of interest | Date and currency | Cites own sources | Major concerns | Original opened by the drafter |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-2019-01 | first-party engineering book | N | M | m | m | M | 2 | No (abseil.io refused by the proxy) |
| D-2022-01 | vendor post, no stated method | m | M | M | m | M | 3 | No (github.blog refused) |
| D-2024-01 | issuer 10-K | N | N | m | N | n/a | 0 | Not tried |
| D-2024-04 | CEO statement | N | M | m | m | M | 2 | No (blog.google refused) |
| D-2024-02 | issuer 10-K | N | N | m | N | n/a | 0 | Not tried |
| D-2024-03 | issuer annual report | N | N | m | N | n/a | 0 | Not tried |
| D-2025-09 | leadership statement | N | n/a | m | m | n/a | 0 | No (aboutamazon.com refused) |
| D-2025-10 | company announcement | N | n/a | m | m | n/a | 0 | No (aboutamazon.com refused) |
| D-2025-07 | earnings release | N | M | M | N | M | 3 | Yes (microsoft.com release page, 2026-12-20) |
| D-2025-08 | product announcement | N | n/a | M | m | n/a | 1 | No (openai.com refused) |
| D-2026-05, D-2026-06, D-2026-07 | first-party provenance records | N | n/a | m | m | n/a | 0 for each record | No (dou.ua refused; the D-2026-07 page not tried) |

### Secondary

| Source ID | Producer authority | Method stated | Objectivity and conflict of interest | Date and currency | Cites own sources | Major concerns | Original opened by the drafter |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-2023-01 | m | M | M | m | m | 2 | No (www.thoughtworks.com refused) |
| S-2025-06 | m | M | M | m | M | 3 | No (www.bain.com refused) |
| S-2025-02 | M | M | m | m | m | 2 | No (www.banandre.com refused) |
| S-2025-07 | m | M | M | m | m | 2 | No (aws.amazon.com refused) |
| S-2025-04 | m | M | M | m | m | 2 | No (www.softwareseni.com refused) |
| S-2025-05 | M | M | m | m | M | 3 | No (technodiaries.medium.com refused) |
| S-2026-01 | m | M | m | m | m | 1 | No (www.linkedin.com refused) |
| S-2026-02 | m | M | m | m | M | 2 | No (www.linkedin.com refused) |
| S-2025-03 | m | M | m | m | M | 2 | No (www.arturmarkus.com refused) |

## Open points

1. **Originals.** Only the D-2025-07 release page was opened. The three financial filings were not tried (the drafter needed no fact from them). Every other original's host was refused by the proxy on one try. Items that needed the original say so.
2. **Company links where no registered source that the brief relies on says what the company sells** (objectivity stays at `Minor concern`): D-2019-01 and D-2024-04 (Google), D-2025-09 and D-2025-10 (Amazon), S-2025-02 (Banandre), S-2026-01 and S-2026-02 (an employer association with IBM, mentioned only to deny endorsement), S-2025-03 (the author's consulting). The registered D-2026-16 page could settle the Google question; it is not cited, because citing would add a use to that source.
3. **Judgment calls on objectivity, for the maintainer.** S-2023-01 is `Major concern` because the brief says Thoughtworks sells "software-delivery and AI services"; `Minor concern` is the alternative. S-2025-04 is `Major concern` because the brief says the article promotes the publisher's "development-team capacity" service. D-2025-07 is `Major concern` as a vendor's report about its own "AI business" revenue. The three financial filings are `Minor concern` (the issuer's interest is visible); `No concern` is arguable.
4. **D-2022-01 source kind.** The post names a survey and a "controlled" task; it is treated as grey literature because the brief records no design and the study itself is registered separately as P-2023-01. With study items instead, selection, confounding and precision would each be `Major concern` as not stated.
5. **"Method stated: Not applicable for the fact used"** is used for D-2025-08, D-2025-09, D-2025-10 and the provenance records, as the product-page briefs do. That keeps their counts low.
6. **Producer authority** is `Major concern` where no author can be identified (S-2025-02, S-2025-05) and `Minor concern` for a named author or organisation whose track record the brief does not state.
7. **S-2025-03, cites own sources `Major concern`:** the drafter took the misretold figures, an unsourced claim and anonymous cases together; some of these are accuracy problems, so `Minor concern` is arguable. **S-2023-01, cites own sources `Minor concern`:** its one number is cited to a linked post that is not reviewed here; `No concern` is arguable.
8. **Possible Flow D questions, not acted on.** S-2025-02: the brief does not record whether the article links the McKinsey report. S-2026-02: the brief does not record whether the post cites any sources. D-2025-07: the original reads "surpassed an annual revenue run rate of $13 billion, up 175% year-over-year"; the brief paraphrases and does not use the 175%.
9. **Section position.** The model briefs differ; the drafters placed the section after the findings or limitations section and before the repository-interpretation or integration-audit section.

## Checks run on this head

Recorded in the work record and the PR after the final commit.
