# Issue #208, AC-5, batch 4: source strength checklists for 11 documentary and 9 secondary briefs (implementation record)

- Date: 2026-12-20. Checklists drafted by two claude-opus-5-5 sessions in the source-reviewer role (one per directory); record and scope by claude-fable-5-2. Branch `issue-208-checklists-batch-4`, from `main` at `d6ff278`.
- This is the author's record. The sections up to "Open points" were written before independent review; the tables and open points 2, 3 and 6 were corrected after the first review, as the last section records. It does not state that anything is verified, merged or ready for merge.

## Scope

After batch 3, 24 briefs had no `## Source strength` section. This batch takes the 20 of them that are `Verified`: 11 files under `evidence/documentary/` and 9 under `evidence/secondary/`. The file `evidence/documentary/project-provenance.md` holds three records (D-2026-05, D-2026-06, D-2026-07); its one section marks each record.

Each brief gains one `## Source strength` section in the template's form and nothing else changes (checked by script against the base). Under `governance/status-model.md` ("Source strength checklist") this does not trigger Flow D; every source keeps its state and date. No matrix, strength or verdict changes in this PR.

Nineteen are treated as grey or vendor literature: the six study items are `Not applicable` and the five grey-literature items carry the marks. D-2022-01 was first treated the same way and was re-marked as a study on 2026-12-21 (last section).

Not covered by #208's rule, because they are not `Verified`: D-2025-05 (`terminology-provenance.md`, `Needs re-review`), S-2025-01 (`Needs re-review`), M-1984-01 (`Needs re-review`) and P-2024-02 (`Brief in progress`). After this batch they are the only briefs without a checklist.

## Marks

N = `No concern`, m = `Minor concern`, M = `Major concern`, n/a = `Not applicable`. Columns are the five grey-literature items. The tables are the drafters'.

### Documentary

| Source ID | Kind | Producer authority | Method stated | Objectivity and conflict of interest | Date and currency | Cites own sources | Major concerns | Original opened by the drafter |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-2019-01 | first-party engineering book | N | M | m | m | M | 2 | No (abseil.io refused by the proxy) |
| D-2022-01 | study (survey; controlled task), re-marked on 2026-12-21 with the study items, see the last section | n/a | n/a | n/a | n/a | n/a | 5 for each result (study items) | No (github.blog refused) |
| D-2024-01 | issuer 10-K | N | N | m | N | n/a | 0 | Not tried |
| D-2024-04 | CEO statement | N | M | M | m | M | 3 | No (blog.google refused) |
| D-2024-02 | issuer 10-K | N | N | m | N | n/a | 0 | Not tried |
| D-2024-03 | issuer annual report | N | N | m | N | n/a | 0 | Not tried |
| D-2025-09 | leadership statement | N | n/a | M | m | n/a | 1 | No (aboutamazon.com refused) |
| D-2025-10 | company announcement | N | n/a | m | m | n/a | 0 | No (aboutamazon.com refused) |
| D-2025-07 | earnings release | N | M | M | N | M | 3 | Yes (microsoft.com release page, 2026-12-20) |
| D-2025-08 | product announcement | N | n/a | M | m | n/a | 1 | No (openai.com refused) |
| D-2026-05, D-2026-06, D-2026-07 | first-party provenance records | N | n/a | m | m | n/a | 0 for each record | Partly: dou.ua refused by the proxy for D-2026-05 and D-2026-07 (host refused); the D-2026-06 original (api.github.com) was not tried by the drafter; the reviewer opened it on 2026-12-20 and it matches. |

### Secondary

| Source ID | Producer authority | Method stated | Objectivity and conflict of interest | Date and currency | Cites own sources | Major concerns | Original opened by the drafter |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-2023-01 | m | M | M | m | m | 2 | No (www.thoughtworks.com refused) |
| S-2025-06 | m | M | M | m | M | 3 | No (www.bain.com refused) |
| S-2025-02 | M | M | m | m | m | 2 | No (www.banandre.com refused) |
| S-2025-07 | m | M | M | m | m | 2 | No (aws.amazon.com refused) |
| S-2025-04 | m | M | m | m | m | 1 | No (www.softwareseni.com refused) |
| S-2025-05 | M | M | m | m | M | 3 | No (technodiaries.medium.com refused) |
| S-2026-01 | m | M | m | m | m | 1 | No (www.linkedin.com refused) |
| S-2026-02 | m | M | m | m | M | 2 | No (www.linkedin.com refused) |
| S-2025-03 | m | M | m | m | M | 2 | No (www.arturmarkus.com refused) |

## Open points

1. **Originals.** Only the D-2025-07 release page was opened. The three financial filings were not tried (the drafter needed no fact from them). Every other original's host was refused by the proxy on one try. Items that needed the original say so.
2. **Company links where no registered source that the brief relies on says what the company sells** (objectivity stays at `Minor concern`): D-2019-01 (Google), D-2025-10 (Amazon), S-2025-02 (Banandre), S-2026-01 and S-2026-02 (an employer association with IBM, mentioned only to deny endorsement), S-2025-03 (the author's consulting). After the first review, D-2024-04 (Google) and D-2025-09 (Amazon) are `Major concern` because each brief says the company is an AI supplier and the statement is about AI of that kind; the product is not named in either brief, which is noted for the maintainer. The registered D-2026-16 page names Google's products; it is not cited, because citing would add a use to that source, and whether to cite it is the maintainer's decision.
3. **Judgment calls on objectivity, for the maintainer.** S-2023-01 is `Major concern` because the brief says Thoughtworks sells "software-delivery and AI services"; `Minor concern` is the alternative. S-2025-04 is `Minor concern` after the first review: the brief says the article promotes the publisher's "development-team capacity" service, which the reviewer does not count as a service of the kind the article evaluates; if the maintainer rules that it is of that kind, the mark is `Major concern` and the count 2. D-2025-07 is `Major concern` as a vendor's report about its own "AI business" revenue. The three financial filings are `Minor concern` (the issuer's interest is visible); `No concern` is arguable.
4. **D-2022-01 source kind.** The post names a survey and a "controlled" task. It was first treated as grey literature because the brief records no design and the study itself is registered separately as P-2023-01. On 2026-12-21 it was re-marked with the study items (last section). Open for the maintainer: the class of the controlled task (quasi-experimental as the nearest class the brief supports, or randomised if the original says so) and whether its marks should be re-taken from the original once github.blog can be opened.
5. **"Method stated: Not applicable for the fact used"** is used for D-2025-08, D-2025-09, D-2025-10 and the provenance records, as the product-page briefs do. That keeps their counts low.
6. **Producer authority** is `Major concern` where the brief records the author's identity as unverified or absent (S-2025-02, S-2025-05) and `Minor concern` for a named author or organisation whose track record the brief does not state.
7. **S-2025-03, cites own sources `Major concern`:** the drafter took the misretold figures, an unsourced claim and anonymous cases together; some of these are accuracy problems, so `Minor concern` is arguable. **S-2023-01, cites own sources `Minor concern`:** its one number is cited to a linked post that is not reviewed here; `No concern` is arguable.
8. **Possible Flow D questions, not acted on.** S-2025-02: the brief does not record whether the article links the McKinsey report. S-2026-02: the brief does not record whether the post cites any sources. D-2025-07: the original reads "surpassed an annual revenue run rate of $13 billion, up 175% year-over-year"; the brief paraphrases and does not use the 175%.
9. **Section position.** The model briefs differ; the drafters placed the section after the findings or limitations section and before the repository-interpretation or integration-audit section.

## First independent review and corrections (2026-12-20)

Four claude-sonnet-5-5 sessions in the independent-reviewer role reviewed head `556848b` in a clean read-only worktree, each one part of the batch. Their reports are filed verbatim: [part A](issue-208-2026-12-20-strength-checklists-batch-4-review-part-a.md), [part B](issue-208-2026-12-20-strength-checklists-batch-4-review-part-b.md), [part C](issue-208-2026-12-20-strength-checklists-batch-4-review-part-c.md), [part D](issue-208-2026-12-20-strength-checklists-batch-4-review-part-d.md). Outcomes: A, B and C `Corrections required`; D `Confirmed` with three optional fixes. Part C states that it did not read two skill files from disk and that the strict outcome would then be `Review unavailable`; that is for the maintainer to weigh.

| Finding | Source | What changed |
| --- | --- | --- |
| A-1 (material) | D-2024-04 | Objectivity `Minor concern` to `Major concern`; count 2 to 3. Applied on the brief's own words ("Google is an AI user and supplier"), in the form part B gave for Amazon, and **not** with the reviewer's text, which cites D-2026-16: that citation would add a use to a `Verified` source and is left to the maintainer. |
| A-2 (material) | D-2019-01 | "edited by Google engineers" replaced with the editors' names from the brief (reviewer's text). |
| A-3 | D-2022-01 | No change; the source-kind question stays as open point 4. |
| A-5 | D-2024-01, D-2024-02, D-2024-03 | "(not applicable to an issuer's own filing)" replaced with where the writer looked (reviewer's texts). |
| A-6, B-4 | `governance/memory.md` | The line now says which originals were refused and which not tried. |
| B-1 (material) | D-2025-09 | Objectivity `Minor concern` to `Major concern`; count 0 to 1 (reviewer's text). |
| B-2 | D-2025-08 | "are promotion and" removed; locator added (reviewer's text). |
| B-3 | D-2025-07, D-2025-08 | "(not applicable to …)" replaced with where the writer looked (reviewer's texts). |
| B-4 | this record | The provenance row's last column corrected (reviewer's text). |
| C-1 (material) | S-2025-04 | Objectivity `Major concern` to `Minor concern`; count 2 to 1 (reviewer's text). |
| C-2 | S-2025-04 | "examples, 91% and 26%" reworded to "include" in both places (reviewer's text). |
| C-3 | five secondary briefs | No text change; product statements rest on the briefs until an original can be opened. |
| D-1, D-2, D-3 | S-2025-05, S-2026-01, S-2025-03, this record | Three optional wording fixes applied (reviewer's texts); open point 6 reworded. |

Each brief still differs from the base only by its one inserted section (checked by script).

## Bot review and the maintainer's decision (2026-12-21)

After the second review, the Codex review bot left two comments on PR #220 (head `408b002`). The author checked both against the rules and judged both to have substance, and put the choice to the maintainer on a decision card on 2026-12-20 ("Decide how to answer the two Codex objections on PR 220."). On 2026-12-21 the maintainer chose "Fix Copilot, accept the limit" (the author's report of the card; the reviewer cannot see it).

1. **D-2022-01 is a study.** The rubric says "Source kind follows design, not publisher". The section is rewritten with the study items, from the brief alone: two named results, (a) the survey, descriptive, and (b) the controlled task, quasi-experimental as the nearest class the brief supports. Selection, confounding, precision, conflict of interest and transparency are `Major concern` for each (five each); measurement validity is `Minor concern`. The bot's comment says that the original describes 95 developers randomly assigned to two groups and a confidence interval. That is not used: the brief does not record it and github.blog is refused by the proxy, so it is unverified here. If the original confirms it, the class of (b) and its selection, confounding and precision marks change.
2. **Originals not opened.** `governance/status-model.md` says the review checks each item against the brief "and, where the brief is silent, the original". For most of these 20 sources the original could not be opened from this environment. The maintainer's choice on the card accepts this as a recorded limit for this batch, as in the three merged batches. Every item that needed the original says "original not opened" with the date.

This change follows the confirmed head, so the second review's `Confirmed` no longer covers D-2022-01's section or this record; a further short check is recorded in the work record.

## Checks run on this head

Recorded in the work record and the PR after the final commit.
