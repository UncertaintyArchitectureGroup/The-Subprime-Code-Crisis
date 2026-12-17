# Issue #208, AC-6: the C2 strength checklists checked against the rule for unstated items (implementation record)

- Date: 2026-12-17. Checklist changes drafted by claude-opus-5-5 in the source-reviewer role; record and scope decisions by claude-fable-5-2. Base: `main` at `46e6dde`.

## Scope

The 26 briefs registered in the C2 intake carry checklists written on 2026-12-16, before the rules for unstated items of 2026-12-17 (`governance/hypothesis-evaluation.md`, *Source strength rubric*, *Concerns*). Each checklist was read against the rubric as it now stands. Only text inside `## Source strength` sections changes. No finding, quote, number, locator, interpretation, front matter or state changes; under `governance/status-model.md` ("Source strength checklist") this does not trigger Flow D, and every source keeps its state and date.

## Result

- **20 briefs changed in this PR**: P-2024-04, P-2024-05, P-2024-06, P-2024-07, P-2025-16, P-2025-17, P-2025-19, P-2025-20, P-2025-21, P-2026-17, P-2026-19, P-2026-20, P-2026-21, P-2026-23, P-2026-24, P-2026-25, P-2026-26, P-2026-27, P-2026-28, P-2026-30.
- **1 brief needed no change**: P-2023-04.
- **5 briefs are held back** for a later PR: P-2025-15 (Hymel), P-2025-18 (Li), P-2026-18 (Tufano), P-2026-22 (Salgado-Neto), P-2026-29 (Eun). Their conflict-of-interest mark depends on whether a company sells tools or a service of the kind the study evaluates, and neither the paper nor a registered source says so. Under the maintainer's decision of 2026-12-17 ("Register before re-rating") the company pages are registered first; until then these five checklists stay as they are, with their `Major concern` marks.

Changes of mark in the 20:

- Conflict of interest `No concern` → `Minor concern`, because the source has no funding or conflict statement: P-2024-04, P-2026-17, P-2026-19, P-2026-21, P-2026-23, P-2026-24, P-2026-25, P-2026-26, P-2026-28.
- Per-result marks under the *Several results* rule: P-2026-23 (entry and distinctiveness quasi-experimental; one-shot and rank-tier descriptive; four major concerns each), P-2026-30 (commit comparison observational with controls, two major concerns; path-claim descriptive, none; rule-status descriptive, one), P-2026-21 (per-result statements; three major concerns each, class unchanged).
- No change of mark, wording aligned ("not stated" with where the drafter looked; product and judgment recorded; sentences about the old "strict reading" or about earlier briefs removed): the other ten (P-2024-05, P-2024-06, P-2024-07, P-2025-16, P-2025-17, P-2025-19, P-2025-20, P-2025-21, P-2026-20 and P-2026-27); P-2026-30 changes only through the split by result.
- No count of major concerns changes in the 20 except through the per-result split of P-2026-30. No source's single design class changes except through the splits of P-2026-23 and P-2026-30.

Facts taken from an original that the brief did not record are marked in the item as read in the original on 2026-12-17, with the location.

## Open points

1. **Rows that may now derive a different strength.** P-2026-23 and P-2026-30 have per-result classes. C2 matrix rows that rest on their descriptive results are due for the cluster's check of that row (E6); no matrix is changed here.
2. **A funding statement with an unknown sponsor product** (P-2026-20, Google; P-2025-16, Fincons). The drafter kept `Minor concern` and wrote in the item that the product question is open. If a registered page later shows a product of the kind studied, the mark becomes `Major concern`; they join the company-pages PR. The same holds for P-2026-26 (Xia): its data come from a dashboard hosted by a company (insights.logicstar.ai, reference [49]), and what that company sells is not stated in the paper or a registered source. P-2026-26 is not held back, because this PR does not lower its mark: it moves from `No concern` to `Minor concern`, the rule's mark for an unstated item, and the item says that a registered page could raise it to `Major concern` (two to three major concerns).
3. **Precision kept at `Major concern` although uncertainty is reported** (P-2024-07, P-2025-19, P-2026-17, the commit comparison of P-2026-30). The rule says width "decides between `No concern` and a concern" and does not say which concern; the marks are unchanged from 2026-12-16.
4. **Uneven "not stated" wording** in transparency items: added where the item was already edited; similar wording in P-2026-23 and P-2025-17 is left.
5. **P-2026-14** is not one of the 26 (its checklist is from batch 1). The drafter confirmed in arXiv:2607.26375 that Table 7 prints a "±" beside each mean and the caption does not say what it means; the brief is not changed here.
6. Originals not opened: P-2024-06 and P-2024-07 (SSRN refuses automated access; the briefs record the funding facts). No replication package was opened.

## First independent review (2026-12-17, head 64a1d30, claude-sonnet-5-5, two parts)

- **Part A** (10 briefs): `Confirmed`. Report: `issue-208-2026-12-17-c2-checklists-alignment-review-part-a.md`. Non-material findings 1 (the count "eight" in this record, now "ten"), 2 (the reasoning sentences of P-2025-16 and P-2026-20) and 4 ("M365 Copilot"; "the Erasmus Trustfonds") are applied with the reviewer's texts. Finding 3 (a per-result split for P-2025-19, marked optional and for the maintainer) is not applied. The originals of P-2024-06 and P-2024-07 were not opened by the reviewer either (SSRN refused).
- **Part B** (10 briefs): `Corrections required`. Report: `issue-208-2026-12-17-c2-checklists-alignment-review-part-b.md`. Two material findings, both applied with the reviewer's texts after the author checked the facts in the originals (arXiv 2607.09902v1, reference [49]; arXiv 2605.10291v1, the note under Figure 4 and Appendix B2): the P-2026-26 item said that no vendor or sponsor link is visible, while the data source is a company-hosted dashboard; the P-2026-23 item said the one-shot result has no interval, which is true of the coefficient only. Non-material finding 3 (the "read in the original" marker for P-2026-21 and P-2026-23) and the suggested sentence of finding 4 for P-2026-24 (checked in arXiv 2601.16809v3) are applied. Finding 5 (naming Claude as a writing aid in the two Rahman items and citing D-2026-08) is not applied: it would give D-2026-08 a new use in two briefs, which belongs with the company-pages PR.
- These corrections are not yet reviewed.
