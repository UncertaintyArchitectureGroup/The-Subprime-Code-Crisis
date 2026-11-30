# Issue #163 Phase 2b — independent review 1 (head 62d3640)

- Reviewer: claude-fable-5-2, separate clean session, no access to the author's notes. Author: claude-opus-5-5.
- Date: 2026-11-30. Flow: governance change procedure (#163 M5, M7, M11, M12 application); no Flow A–E.
- Checks: full diff read; 226 unit tests OK; repository validator, evidence-state check and RI verify passed; issue #163 and the maintainer decision comment read; new register text compared line by line with the existing Code, Review and Test cards; the Chen–Stratton, He et al. and Linux Foundation briefs opened (source PDFs and method originals not opened); validator probed with nine synthetic cases; all new anchors resolve; seven matrices, all C1, no matrix row, label, verdict or source state changed.
- Outcome: **Corrections required**

## Material findings (all applied in correction round 1, f5cb891)

1. M5 implemented additively (six verdicts kept as the label; `Plausible — triangulated` both verdict and flag) without a maintainer decision, and the CHANGELOG said "completes Phase 2". Applied: the playbook, CHANGELOG and work record state that M5 is applied additively and that retiring the label awaits a maintainer decision; "completes Phase 2" removed.
2. No rule for combining downgrade reasons; both live gradings took one level for two reasons. Applied: each named reason lowers one level (two if very serious) and levels add up; the rationale states levels per reason. COD-1 and REV-1 (review-process component) regraded `Very low` (start `Moderate`, two reasons each), with assessment lines and summary rows updated.
3. COD-1's risk-of-bias reason cited the resolved-issues pre-period drift, which the card says biases against the claim. Applied: the downgrade rests on selection (ALT-5); the drift is noted as lowering nothing.
4. The system model framed REV-1's association as the effect of upstream speed-up. Applied: both rows say "with adoption … (association, not volume-linked)" and mark the volume link inferred.
5. Three statements stronger or looser than the card (larger PRs under COD-1; automation reducing human coverage as a rule; "non-adopters" and the solo-maintainer wording). Applied as the reviewer proposed.
6. The validator accepted three levels for one reason. Applied: levels lowered must lie between the number of reasons and twice that, with tests.

## Non-material notes (applied unless stated)

- Test-helper filter does not weaken coverage. Added tests for `Mixed` and `Against`, a split-part summary row, and an `Open` verdict with a non-`Open` line.
- Validator gaps: `Provisional support` with `triangulated: yes` is now forbidden by rule and validator. Not applied (left to review; follow-up to name them in the playbook limits): a summary table placed inside a card, free text in `Test type`, and `Supports` without a `Supports` row.
- Missing blank lines before "Verdicts by function" fixed; the systems-derived intervention wording aligned with the model; template heading levels changed to `###`; the COD-1 direct comparison uses the card's wording ("would test the claim directly"); the COD-1 mechanism is marked hypothesised.
- Method origins: no method source cited; GRADE content matches the reviewer's knowledge but no original was opened.
- The work record's `independent_review` is updated after the repeat review.
