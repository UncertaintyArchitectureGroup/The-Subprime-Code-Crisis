# Issue #146 — narrowed C1 hypotheses: correction round 2

PR: [#176](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/176).
Applies the findings of [independent review 2](issue-146-2026-12-12-narrowed-hypotheses-review-2.md)
under the maintainer decision of 2026-12-12 ("Виправити, третє рев'ю").

- Author of this round: Claude Fable 5.2 (`claude-fable-5-2`), the session that
  took the work over on 2026-12-12 at the maintainer's request. This session
  did not write reviews 1 or 2; those were separate clean sessions.
- Originals opened in this round: none. Marks and numbers come from the
  reviewed briefs.
- This is a correction record, not an independent review. The third review is
  run by a different model on the corrected head.

## Disposition of findings A–F

| Finding | Disposition |
| --- | --- |
| A | Applied. The narrowed COD-1 limits quote the common six-outcome sample (commits +103.0%, PRs +112.4%, releases +35.0%, SE 6.1; brief line 242). Row 2 of the review-1 record carries a dated correction. |
| B | Applied. The primary-data paragraph names REV-2 (specified combination), lists two directly measured parts, states that REV-2 (tested AI review aids) is measured by neighbouring outcomes only, and restores the antecedent. |
| C | Applied in *Verdicts by function (Review)* and in the summary row. |
| D | Applied. Marks for study items 2–7, or the grey-literature items, are recorded beside the rows of both new matrices, and strength is derived by the rubric. Results below. |
| E | Applied. `start: Moderate`, lowered to the `Very low` floor; random assignment in Kaufman et al. was not confirmed from the original. |
| F | Applied. CHANGELOG corrected. `Model-diversity check unavailable` is recorded for C1 in this change: no human or non-Claude reviewer has checked a sample of the verdicts, and the maintainer decides before merge whether they merge without it. The verdict–certainty tension was raised to the maintainer on 2026-12-12 (review-2 disposition) and no longer applies, because the triangulated verdict is not assigned. |

## What the strength derivation changed

| Matrix | Row | Before | Derived | Reason |
| --- | --- | --- | --- | --- |
| COD-1 (activity versus delivery output) | P-2026-01 | Moderate | Moderate | Quasi-experimental, one major concern (selection), direct fit |
| COD-1 (activity versus delivery output) | P-2026-04 | Moderate | **Weak** | Three major concerns: selection, precision of the PR-against-issue contrast, no raw-data access |
| COD-1 (activity versus delivery output) | P-2025-11, P-2026-12, P-2025-10 | Weak | Weak | Indirect fit; grey literature or survey design |
| REV-2 (tested AI review aids) | P-2026-08 | Moderate | Moderate | Comparison, one major concern (transparency not stated in the brief), direct fit for detection overlap |
| REV-2 (tested AI review aids) | P-2026-13 | Weak | **Moderate** | No major concern and reported uncertainty, with indirect fit: the rubric's second route to `Moderate` |
| REV-2 (tested AI review aids) | P-2024-03, P-2026-12 | Weak | Weak | Two major concerns; aid not isolated |

**Verdict consequence.** Under the maintainer decision, a `Weak` Chen–Stratton
row keeps COD-1 (activity versus delivery output) at `Provisional support`
(certainty `Very low`, flag `no`, two supporting families). The triangulated
verdict proposed in rounds 1 and 2 is withdrawn from the card, the system
model, the verdicts-by-function table, the summary of findings and the
CHANGELOG. After this round the register again holds no triangulated verdict.

## Points for the third reviewer

1. The marks are judgments from the briefs. A different mark for P-2026-04
   confounding or P-2026-01 transparency would not change either derived value;
   a `Major` for P-2026-01 transparency would make it `Weak`.
2. Three `Transparency` marks rest on "not stated in the brief", which the
   rubric counts as a major concern. Opening the originals could lower them.
3. REV-2 (tested AI review aids) keeps `Weakened / rejected within scope` on
   two `Moderate` rows, one of them indirect. Whether that verdict is adequate
   at certainty `Very low` is for the reviewer and the maintainer.
4. Matrices that existed before this PR keep their row strength; the rubric
   reassesses them when their cluster next assesses the hypothesis.

Checks on the corrected head are recorded in the PR body.

## Correction round 3 — 2026-12-12

Applies [independent review 3](issue-146-2026-12-12-narrowed-hypotheses-review-3.md)
under the maintainer decision of 2026-12-12 (decision card, option "Виправити й
прийняти з обмеженням": correct, and accept the REV-2 verdict with a recorded
limit; a short review of this delta follows).

| Item | Disposition |
| --- | --- |
| Finding 1 | Applied. P-2026-08 fit is `Indirect` and its strength `Weak` in the marks table and the matrix; P-2024-03 fit is `Indirect`; the summary and gap-map outcome cells name the needed outcome and its neighbours; the sentence under the marks table states both changes. This amends the P-2026-08 row of the table above: derived value `Weak`, not `Moderate`. |
| Finding 2 | Recorded. REV-2 (tested AI review aids): `Weakened / rejected within scope` at certainty `Very low`, on one `Moderate` (indirect) and two `Weak` rows, was raised to the maintainer on 2026-12-12 under `hypothesis-evaluation.md` (Direction and certainty). The maintainer kept the verdict with a recorded limit, stated in the card. Verdict and certainty were not edited. |
| Observation 1 | Applied. P-2026-04 precision is `m`; the missing test of the difference is in the fit cell. Derived `Weak` on two major concerns. |
| Observation 2 | Applied. One transparency rule for every row: public inputs with code or labels unstated are `m`; proprietary data without access is `M`. P-2026-08 becomes `m`; P-2024-03 stays `M`; P-2026-01 stays `m`. No derived value changes because of this. |
| Observations 3, 4, 6 | Applied: NBER labelled observational with controls and the start attributed to Chen–Stratton; levels per reason stated for REV-2; Kaufman's design class named. |
| Observation 5 | Not applied. Marks carry short reasons without page locators; the briefs receive `Source strength` sections with locators when next reviewed. |
| Observation 7 | Follow-up for #146: re-derive the P-2026-13 row of REV-2 (specified combination) and the P-2026-04 row of COD-1 (correct accepted useful change) when the cluster next assesses those matrices. |

A maintainer acceptance is not `Confirmed`. The outcome of the review of this
delta is recorded separately.
