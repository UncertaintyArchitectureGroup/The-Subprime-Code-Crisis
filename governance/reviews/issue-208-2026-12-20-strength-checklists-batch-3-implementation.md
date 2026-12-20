# Issue #208, AC-5, batch 3: source strength checklists for 8 survey and report briefs (implementation record)

- Date: 2026-12-20. Checklists drafted by claude-opus-5-5 in the source-reviewer role; record and scope by claude-fable-5-2. Branch `issue-208-checklists-batch-3`, from `main` at `125754c`.
- This is the author's record, written before independent review. It does not state that anything is reviewed, verified, merged or ready for merge.

## Scope and why these 8

After batch 2, 32 briefs had no `## Source strength` section. This batch takes the `Verified` briefs under `evidence/primary/` among them: P-2023-02, P-2024-01, P-2025-07, P-2025-09, P-2025-05, P-2025-08, P-2025-06, P-2026-06. They are surveys and reports by consultancies and vendors.

Each brief gains one `## Source strength` section in the template's form and nothing else changes (checked by script against the base). Under `governance/status-model.md` ("Source strength checklist") this does not trigger Flow D; every source keeps its state and date. No matrix, strength or verdict changes in this PR.

Left out of this batch on purpose:

- **P-2024-02 (DORA 2024)** is `Brief in progress` / `Not started`, not `Verified`, so the status-model paragraph does not cover it. The drafter wrote a checklist for it; it is not kept. It also would have cited D-2026-16 from a file that source's `Current use` does not list.
- **M-1984-01 (*The Goal*)** is `Needs re-review`, for the same reason.
- The 22 briefs under `evidence/documentary/` and `evidence/secondary/` follow in later batches.

## Marks

M = `Major concern`, m = `Minor concern`, N = `No concern`, n/a = `Not applicable`. The table is the drafter's.

| Source ID | Design class | Selection | Confounding | Measurement | Precision | Conflict of interest | Transparency | Major concerns | Original opened by the drafter |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-2023-02 | quasi-experimental | M | M | m | M | m | M | 4 | No (mckinsey.com refused by the proxy) |
| P-2024-01 | descriptive (survey) | M | n/a | m | M | m | m | 2 | No (survey.stackoverflow.co refused) |
| P-2025-07 | descriptive (survey) | M | n/a | M | M | m | M | 4 | No (cloudzero.com refused) |
| P-2025-09 | descriptive (survey) | M | n/a | m | M | m | m | 2 | No (deloitte.com refused) |
| P-2025-05 | grey or vendor literature, stated method with a comparison | grey items, all m | | | | objectivity m | | 0 | No (gitclear.com and public.amplenote.com refused) |
| P-2025-08 | (a1) the 88% share, (a2) the 39% and about 6% shares, (b) relative-weights analysis: all descriptive | M | (a1) n/a; (a2) M; (b) M | m | M | m | m | (a1) 2; (a2) 3; (b) 3 | No (mckinsey.com refused) |
| P-2025-06 | descriptive (survey and market model) | M | M | m | M | m | M | 4 | No (menlovc.com refused) |
| P-2026-06 | (a) hiring and organisation observations: descriptive; (b) Figure 4 coding-agent adoption estimates: quasi-experimental; (c) Figure 4 code-quality comparison: observational with controls | M | (a) M; (b) m; (c) m | m | (a) M; (b) m; (c) m | M | M | (a) 5; (b) 3; (c) 3 | HTML page yes (anthropic.com, 2026-12-20); linked PDF not opened (assets.claude.com refused) |

## Open points

1. **Seven originals could not be opened** from this environment (each URL tried once, refused by the proxy). Items that needed the original say so and carry the rubric's mark for an unstated item.
2. **Company links where no registered source says what the company sells** (conflict of interest stays at `Minor concern`, the rule's value for what is stated): P-2025-09 (Deloitte), P-2024-01 (Stack Overflow). For McKinsey, no registered source other than P-2023-02's own brief says what the company sells (the brief says 'implementation advice'); the P-2025-08 brief records no product or service. A registered company page could raise each to `Major concern`.
3. **"Of the kind" questions for the maintainer**, all marked `Minor concern`: CloudZero sells cloud-cost tooling and its report reads the results as a need for cost visibility (P-2025-07); Menlo is an investor with a portfolio interest in AI companies (P-2025-06); McKinsey sells implementation advice (P-2023-02's brief; the brief does not say of what) and the article recommends training, coaching and baselining; GitClear sells code-measurement products (per the P-2025-04 brief; P-2025-05, the same question as P-2025-04).
4. **`Not applicable` for confounding** is used where a result is only a share or an estimate at one time, with no comparison or effect (P-2024-01, P-2025-07, P-2025-09, P-2025-08 (a1)). If `Major concern` is wanted instead, each count rises by one.
5. **Transparency for surveys with a published method but no statement on data** is `Minor concern` (P-2024-01, P-2025-09, P-2025-08). A stricter reading of the rubric's "Other items" bullet would make each `Major concern`. This is the open question already recorded with batch 2.
6. **P-2023-02 design class.** The drafter classed it quasi-experimental (assisted against unassisted tasks; how work was assigned is not stated). "Descriptive" is the alternative.
7. **P-2026-06 (b)** has confounding at `Minor concern`; the source itself says adopters of fully autonomous agents were already on a steeper path, and the drafter could not see the Figure 4 pre-trend. `Major concern` is arguable.
8. **Possible Flow D corrections, not made here.** P-2026-06: the brief says only "Adoption is observational"; the original (HTML, read 2026-12-20) also reports a staggered-adoption design with person and calendar-month fixed effects (192 adopting engineers against 74 non-adopters, 95% intervals clustered on person, Figure 4 note) and a within-person comparison of agent-written and person-written code quality. The brief's access record says "Linked PDF and raw data were not separately inspected"; the drafter found a PDF link and no raw-data link, and no section named "limitations".

## First independent review and corrections (2026-12-20)

The first review (claude-sonnet-5-5, head `af6cb88`) was filed in two parts, [part A](issue-208-2026-12-20-strength-checklists-batch-3-review-part-a.md) and [part B](issue-208-2026-12-20-strength-checklists-batch-3-review-part-b.md); both returned `Corrections required`. They agree with every design class and with every mark except two. The corrections were made by claude-fable-5-2 with the reviewers' texts; each added sentence was checked again against its brief.

| Finding | Brief | Correction |
| --- | --- | --- |
| A-F1 (material), A-F3 | P-2023-02 | Conflict of interest: the last two sentences reworded; the brief does not say what the implementation advice implements. Mark unchanged. |
| A-F2 (material) | P-2025-07 | Conflict of interest: the sentence on what the tooling offers replaced; the brief does not record it. Mark unchanged. |
| A-F4, B-F6 | this record | Open points 2 and 3 reworded; table rows and open point 4 updated. |
| B-F1 (material) | P-2025-08 | Conflict of interest: the claim that no registered source states what McKinsey sells is removed. Mark unchanged. |
| B-F2 (material) | P-2025-08 | Results split into (a1), (a2) and (b); confounding for the 39% and about 6% shares `Not applicable` → `Major concern`; count for (a2) is 3. |
| B-F3 (material) | P-2025-06 | Confounding `Not applicable` → `Major concern` (a comparison of two years' estimates); count 3 → 4. |
| B-F4 | P-2025-06 | Conflict of interest quotes the brief's words. |
| B-F5 | P-2026-06 | Precision (a): "in the text"; the Figure 1 image was not inspected. |
| B-F7 | P-2025-05 | "not reviewed here" → "not recorded in the brief". |

Not changed: A-F5 (the reviewer asks for no change). For the maintainer, from the reviews: when `Not applicable` fits the confounding item (the rubric allows the value and does not say when; a strict reading gives `Major concern` and one more major concern for P-2024-01, P-2025-07 and P-2025-09); the P-2023-02 design class; the width of the Figure 4 intervals of P-2026-06, which neither the drafter nor the reviewer could see; and whether the P-2026-06 brief's silence on Figure 4 is an incompleteness under Flow D.

## Checks run on this head

Recorded in the work record and the PR after the final commit.
