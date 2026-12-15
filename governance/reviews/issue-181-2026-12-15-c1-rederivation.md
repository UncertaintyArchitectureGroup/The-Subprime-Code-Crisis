# Issue #181 — C1 re-derivation pilot under derived verdicts

- Date: 2026-12-15
- Scope: the nine C1 evidence matrices in `report/appendices/mechanism-hypotheses.md` (Code, Review, Test), as on `main` after #176 merged (b99d459).
- Method: *Derived verdicts* in `governance/hypothesis-evaluation.md` (#184). Each assessment line gains `derived: yes`. Each assessed matrix gains a pre-registration line, `record: retrospective`, because every C1 result was seen before these criteria existed. No matrix row, strength or family changes. No disconfirmation or triangulation line is needed, because no verdict here is above `Provisional support`.
- Author: Claude Opus 5.5 (`claude-opus-5-5`), thread session for #181.

## Dry run: computed against current verdicts

The validator computed each verdict from the unchanged rows and assessment lines.

| Matrix | Verdict before | Derived verdict | Why |
| --- | --- | --- | --- |
| COD-1 (correct accepted useful change) | Provisional support | Provisional support | `Supports` rows; the only contrary row is `Weak` (not material); certainty `Very low` |
| COD-1 (activity versus delivery output) | Provisional support | Provisional support | `Supports` rows only; certainty `Very low` |
| COD-2 | Open | Open | No `Supports` row and no material contrary row |
| REV-1 (review-process component) | Provisional support | Provisional support | `Supports` rows only; certainty `Very low` |
| REV-1 (demand/capacity mechanism and quality/ownership consequences) | Open | Open | The only contrary row is `Weak` |
| REV-2 (specified combination) | Open | Open | Not assessed. See note 1 |
| REV-2 (tested AI review aids) | Weakened / rejected within scope | **Open** | One material contrary row (Kaufman et al., `Moderate`) at certainty `Very low`. `Weakened` needs at least `Low` (E1) |
| TST-1 | Open | Open | No `Supports` row and no material contrary row |
| TST-2 | Open | **Provisional support** | One `Supports` row (Du et al., `Weak`). Under E1, `Supports` rows count at any strength |

No E8 wording issue was found in the C1 cards.

## Maintainer decision

On 2026-12-15 the maintainer was asked "Чи приймаємо похідні вердикти для REV-2 та TST-2 у пілоті C1?" and chose "Прийняти обидва похідні". The register applies the derived verdicts and records no override.

TST-2 needed a graded assessment, because a `Provisional support` verdict is assessed:
- Start `Very low`. Du et al. evaluate triage techniques on one firm's labelled alarms, without a comparison of checking practice.
- Downgrades: indirectness (false alarms only; human effort and escaped failures unmeasured) and risk of bias (the authors' own technique). Both stay listed at the floor.

## Notes for the maintainer (not decided here)

1. REV-2 (specified combination) has a material contrary row (Crupi et al. `Weakens` / `Moderate`) but is `Not assessed`. E1 derives `Open` for a matrix with contrary rows only at `Very low` certainty. If this matrix were graded at `Low` or above, it would derive `Weakened / rejected within scope`. Grading it is a separate decision.
2. E3 caps vendor studies of the vendor's own customers at `Weak`. Chen and Stratton (P-2026-04) analyse Jellyfish customer data, but the authors are academic and the study is not run by the vendor. Rows keep their strengths here. Whether the cap applies is a question for the maintainer; it would change no C1 verdict.
