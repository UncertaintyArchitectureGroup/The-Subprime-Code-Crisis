# Issue #208, AC-5, batch 2: source strength checklists for 12 briefs cited by the C1 and C2 matrices (implementation record)

- Date: 2026-12-17. Checklists drafted by claude-opus-5-5 in the source-reviewer role; record and scope by claude-fable-5-2. The branch is based on the head of PR #213 (`6c7cc2e`), so it merges cleanly after it.

## Scope and why these 12

AC-7 of #208 asks for a new blind rating of the C1 matrices from briefs with checklists. Twelve sources cited by C1 or C2 matrices had no checklist; under the rubric a brief without one counts as `Major concern` for every item, so they come first: P-2026-01, P-2025-10, P-2025-12, P-2026-02, P-2023-01, P-2025-01, P-2026-03, P-2025-14, P-2025-13, P-2026-09, D-2025-11, P-2025-04.

Each brief gains one `## Source strength` section in the template's form and nothing else changes (checked by script against the base). Under `governance/status-model.md` ("Source strength checklist") this does not trigger Flow D; every source keeps its state and date. No matrix, strength or verdict changes in this PR.

## Marks

M = `Major concern`, m = `Minor concern`, N = `No concern`. The table is the drafter's.

| Source ID | Design class | Selection | Confounding | Measurement | Precision | Conflict of interest | Transparency | Major concerns | Original opened by the drafter |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-2026-01 | (a) GitHub estimates: quasi-experimental; (b) agent-authored async estimates: quasi-experimental; (c) marketplace: descriptive | M | (a) m; (b) M; (c) M | m | (a) N (autocomplete release estimate m); (b) m; (c) M | M | m | (a) 2; (b) 3; (c) 4 | No (www.nber.org refused by the proxy) |
| P-2025-10 | descriptive (survey) | M | M | M | m | m | M | 4 | No (services.google.com refused) |
| P-2025-12 | (a) difference-in-differences: quasi-experimental; (b) GMM: observational with controls | m | (a) m; (b) m | m | (a) N; (b) N | m | N | (a) 0; (b) 0 | arXiv v3 |
| P-2026-02 | quasi-experimental | m | m | m | N and m by result | m | N | 0 | arXiv v2 |
| P-2023-01 | randomised | m | N | m | m | M | M | 2 | arXiv v1 |
| P-2025-01 | randomised | m | N | m | m | m | N | 0 | arXiv v2 |
| P-2026-03 | randomised | M | m | M | m | m | N | 2 | No (metr.org refused) |
| P-2025-14 | descriptive (case study) | M | M | m | m | N | m | 2 | arXiv v2 |
| P-2025-13 | randomised | m | m | m | m | m | m | 0 | arXiv v2 |
| P-2026-09 | descriptive | M | M | M | M | m | m | 4 | arXiv v1 |
| D-2025-11 | grey or vendor literature, no stated method | grey items | | | | objectivity M | | 3 | No (github.blog refused by the proxy; the post was not needed for the drafter's marks, which rest on the brief) |
| P-2025-04 | grey or vendor literature, stated method with a comparison | grey items | | | | objectivity m | | 0 | not needed |

## Open points

1. **Four originals could not be opened** from this environment (www.nber.org for P-2026-01, services.google.com for P-2025-10, metr.org for P-2026-03, github.blog for D-2025-11; the metr.org author report and FAQ that P-2025-01 cites were also not reopened, while the P-2025-01 paper itself was read). Items that needed the original say "not stated in the brief; original not opened on 2026-12-17". Where nothing about the item is recorded they carry the rubric's mark for an unstated item (`Major concern`). Where the brief records part of the item (P-2026-01 transparency and (b) precision, and P-2025-10 precision) the mark is `Minor concern`. Reading the original can move any of these marks up or down.
2. **P-2026-01 differs from the marks of 2026-12-12** in `research/hypotheses/nodes/COD.md` (there: observational with controls, conflict of interest minor). Here its GitHub estimates are quasi-experimental with two major concerns (selection, conflict of interest: Microsoft supplied the tool-use data and authors disclose Microsoft roles; the sale of the tool rests on the P-2024-07 and D-2025-11 briefs). This can change the derived COD-1 rows and the COD-1 `Provisional support` verdict; that is decided by the blind rating of AC-7, not here.
3. **Company links where no registered source says what the company sells** (marks stay at the rule's value for what is stated, `Minor concern`): P-2025-10 and P-2025-12 (Google), P-2025-13 (three authors list All Hands AI; the paper does not say what the company does, and that it develops the agent studied is this repository's earlier statement, not the paper's), P-2026-09 (both authors are executives of the company that developed the platform studied). A registered company page could raise each to `Major concern`. For the maintainer: whether "developed the tool studied" should count without a statement that it is sold.
4. **P-2025-04 (GitClear)** is treated as grey literature. After the first review its objectivity item is `Minor concern` (the drafter had `Major concern`): GitClear sells code analytics and a pull-request review tool, not AI coding assistants, which is what the report evaluates. Whether code analytics count as "tools of the kind" is for the maintainer; if they do, the item returns to `Major concern` and the count to 1.
5. **Possible Flow D corrections, not made here.** P-2025-12: Table 2 of the original prints `***` on two estimates that the paper's text and the brief call not significant; the brief does not record this inconsistency, nor that the "±" values are standard errors. P-2023-01: the brief does not record the paper's willingness-to-pay question.
6. Class judgments flagged by the drafter: P-2025-14 descriptive (unadjusted comparisons); P-2026-01 (a) and (b) quasi-experimental.

## First independent review and corrections (2026-12-20)

The first review (claude-sonnet-5-5, head `49ec380`) was filed in two parts, [part A](issue-208-2026-12-17-strength-checklists-batch-2-review-part-a.md) and [part B](issue-208-2026-12-17-strength-checklists-batch-2-review-part-b.md); both returned `Corrections required`. The corrections were made by claude-fable-5-2 on 2026-12-20 with the reviewers' texts; each fact in them was checked again against the brief or the original (arXiv 2507.08149v2, 2302.06590v1, 2507.09089v2 and the GitClear PDF with the brief's pinned hash).

| Finding | Brief | Correction |
| --- | --- | --- |
| A1 (material) | P-2026-01 | Precision (b): the sentence now says that Table 6 prints standard errors beside the pooled async row and that the brief does not say this row is the interrupted-time-series estimate. Mark unchanged. |
| A2 | P-2025-01 | Conflict of interest `No concern` → `Minor concern` (no funding statement for the study). Count unchanged (0). Table above updated. |
| A3 | this record | Open point 1 reworded. |
| A4 | P-2023-01 | Selection: locator for the five incomplete setups (Study Design) and the "35 per arm" reading recorded. |
| A5 | P-2026-01 | Conflict of interest: the judgment cites the P-2024-07 brief for the Microsoft/GitHub vendor link. |
| B1 (material) | P-2025-04 | Objectivity `Major concern` → `Minor concern` under the rule as written; count 1 → 0; the "of the kind" question stays open for the maintainer. One marker was added to the reviewer's text: "(read in the original on 2026-12-17, PDF, A3, p. 27; not recorded elsewhere in this brief)". Table and open point 4 updated. |
| B2 (material) | P-2026-09 | Transparency: "records are not available" replaced by "the paper does not say whether the underlying engineering records can be inspected". |
| B4 | P-2025-13 | Locator §5.3 → §3.3; the All Hands AI sentence; marks per result. Open point 3 reworded to match. |
| B6 | P-2026-03 | Conflict of interest item says the original was not reopened on 2026-12-17. |
| B7 | D-2025-11 | Product basis (P-2024-07 brief) and the unopened post recorded; track-record wording. |

Not changed (reviewers asked for no change): A6, B3, B5, B8 (covered by B1), B9. For the maintainer, from the reviews: whether "developed the tool studied" counts without a statement of sale (P-2026-09, P-2025-13); whether code analytics are "of the kind" (P-2025-04); and how strictly the rubric's "Other items" bullet applies when a source states some but not all of data, method and code (it would move P-2025-14 to 3, P-2025-13 to 1 and P-2026-09 to 5, and bears on P-2023-01's transparency mark).

## Second independent review and the maintainer's decision (2026-12-20)

The [second review](issue-208-2026-12-20-strength-checklists-batch-2-second-review.md) (claude-sonnet-5-5, head `94bc975`) confirmed every first-review fix and returned `Corrections required` for three wordings: the marker added to the P-2025-04 objectivity item (material: "not recorded elsewhere in this brief" was false for the substance), and the count of unopened originals in open point 1, the D-2025-11 table cell, the CHANGELOG entry and the memory line (three → four). Under the round limit the question went to the maintainer on a decision card; on 2026-12-20 the maintainer chose "Fix, then one short check". The three wordings were replaced with the reviewer's texts; no mark, count or design class changed. The optional line reflow (finding 4) was not made.
