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
| REV-2 (specified combination) | Open | Open | Not assessed in the dry run; graded after the Codex review (see below): `Very low`, so `Open` |
| REV-2 (tested AI review aids) | Weakened / rejected within scope | **Open** | One material contrary row (Kaufman et al., `Moderate`) at certainty `Very low`. `Weakened` needs at least `Low` (E1) |
| TST-1 | Open | Open | No `Supports` row and no material contrary row |
| TST-2 | Open | **Provisional support** | One `Supports` row (Du et al., `Weak`). Under E1, `Supports` rows count at any strength |

No E8 wording issue was found in the C1 cards.

## Maintainer decision

On 2026-12-15 the maintainer was asked "Чи приймаємо похідні вердикти для REV-2 та TST-2 у пілоті C1?" and chose "Прийняти обидва похідні". The register applies the derived verdicts and records no override.

TST-2 needed a graded assessment, because a `Provisional support` verdict is assessed:
- Start `Very low`. Du et al. benchmark triage techniques against baselines on one firm's labelled alarms, with no controlled comparison against checking practice. This is the conservative reading; `Low` (observational with controls) was considered.
- Downgrades: indirectness (false alarms only; human effort and escaped failures unmeasured) and risk of bias (the authors' own technique). Both stay listed at the floor.

## Notes for the maintainer (not decided here)

1. REV-2 (specified combination) has a material contrary row (Crupi et al. `Weakens` / `Moderate`). The dry run left it `Not assessed`. After the Codex review it is graded: start `Moderate` (Kaufman et al.'s controlled experiment), lowered two levels for very serious indirectness, because every contrary row tests a component and not the combination. That gives `Very low` and a derived `Open`, unchanged. The maintainer may want to confirm the grading: at `Low`, the rows would derive `Weakened / rejected within scope`.
2. E3 caps vendor studies of the vendor's own customers at `Weak`. Chen and Stratton (P-2026-04) analyse Jellyfish customer data, but the authors are academic and the study is not run by the vendor. Rows keep their strengths here. Whether the cap applies is a question for the maintainer; it would change no C1 verdict.

## Independent review

- Reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), independent-reviewer role, clean subagent session, read-only.
- Change reviewed: `origin/main..0b77c9b`.
- Checks run by the reviewer: repository validator, unit tests (255, OK), Repository Gate and evidence-state check passed. RI verify failed.
- Outcome: **Corrections required**.
- The reviewer recomputed all nine derived verdicts and found them correct. It found the TST-2 grading consistent with the rules, found no stale verdict outside dated history, and found the dry-run table and both notes accurate.

| # | Severity | Finding | Correction |
| --- | --- | --- | --- |
| 1 | Material | Repository Intelligence was stale. | Rebuilt and verified in the same commit. |
| 2 | Non-material | The dated 2026-11-29 Review text said "The tested aids did not deliver as tested". | Reworded to "showed no measured benefit as studied", with a dated note pointing to the 2026-12-15 `Open` verdict. |
| 3 | Non-material | `governance/memory.md` does not mention the pilot. | Deferred: the handoff file has not been updated since 2026-11-30 and needs its own refresh. The PR says so. |
| 4 | Non-material | The reason for starting TST-2 at `Very low` could be clearer. | The register and this record now say it is a benchmark against baselines with no controlled comparison against checking practice. They also note that `Low` was considered. |

The corrections were applied after the review and were not reviewed again.

## Automated review on the PR (Codex, on `4ffbeb5`)

| # | Finding | Correction |
| --- | --- | --- |
| 1 | REV-2 (tested AI review aids) was defined after its results were known, yet its pre-registration said `post hoc: none`, and E5 requires the change to be named and `risk of bias` to be added. | The line now names the change under `post hoc`, and the assessment and summary add `risk of bias`, listed at the `Very low` floor. The same applies to COD-1 (activity versus delivery output), which was narrowed on 2026-12-12 after its results were known; its `post hoc` now names that, and it already carried `risk of bias`. |
| 2 | REV-2 (specified combination) carried `derived: yes` with certainty `Not assessed`, despite a material contrary row. | Graded at `Very low` (see note 1). It gains a pre-registration line, and its summary row is updated. The verdict stays `Open`. |

These corrections were not reviewed again.
