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
| P-2025-01 | randomised | m | N | m | m | N | N | 0 | arXiv v2 |
| P-2026-03 | randomised | M | m | M | m | m | N | 2 | No (metr.org refused) |
| P-2025-14 | descriptive (case study) | M | M | m | m | N | m | 2 | arXiv v2 |
| P-2025-13 | randomised | m | m | m | m | m | m | 0 | arXiv v2 |
| P-2026-09 | descriptive | M | M | M | M | m | m | 4 | arXiv v1 |
| D-2025-11 | grey or vendor literature, no stated method | grey items | | | | objectivity M | | 3 | not needed |
| P-2025-04 | grey or vendor literature, stated method with a comparison | grey items | | | | objectivity M | | 1 | not needed |

## Open points

1. **Three originals could not be opened** from this environment (www.nber.org for P-2026-01, services.google.com for P-2025-10, metr.org for P-2026-03). Items that needed the original say "not stated in the brief; original not opened on 2026-12-17" and carry the rubric's mark for an unstated item. They can only fall when the original is read.
2. **P-2026-01 differs from the marks of 2026-12-12** in `research/hypotheses/nodes/COD.md` (there: observational with controls, conflict of interest minor). Here its GitHub estimates are quasi-experimental with two major concerns (selection, conflict of interest: Microsoft supplied the tool-use data and authors disclose Microsoft roles; the sale of the tool rests on the P-2024-07 and D-2025-11 briefs). This can change the derived COD-1 rows and the COD-1 `Provisional support` verdict; that is decided by the blind rating of AC-7, not here.
3. **Company links where no registered source says what the company sells** (marks stay at the rule's value for what is stated, `Minor concern`): P-2025-10 and P-2025-12 (Google), P-2025-13 (three authors at All Hands AI, which develops the agent studied), P-2026-09 (both authors are executives of the company that developed the platform studied). A registered company page could raise each to `Major concern`. For the maintainer: whether "developed the tool studied" should count without a statement that it is sold.
4. **P-2025-04 (GitClear)** is treated as grey literature with the objectivity item at `Major concern`, although GitClear sells code analytics and not AI coding tools; the reading of "tools of the kind" is for the maintainer.
5. **Possible Flow D corrections, not made here.** P-2025-12: Table 2 of the original prints `***` on two estimates that the paper's text and the brief call not significant; the brief does not record this inconsistency, nor that the "±" values are standard errors. P-2023-01: the brief does not record the paper's willingness-to-pay question.
6. Class judgments flagged by the drafter: P-2025-14 descriptive (unadjusted comparisons); P-2026-01 (a) and (b) quasi-experimental.
