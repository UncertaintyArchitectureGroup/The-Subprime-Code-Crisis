# Issue #163 Phase 2b — independent review 2 (head 5d6baf1)

- Reviewer: claude-fable-5-2, separate clean session, no access to the author's notes. Author: claude-opus-5-5.
- Date: 2026-11-30. Flow: governance change procedure (#163 M5, M7, M11, M12 application); no Flow A–E. Repeat review limited to the delta from 62d3640.
- Checks: review-1 record and full `git diff 62d3640 HEAD` read; 229 unit tests OK (14 new test methods since the base); repository validator, evidence-state check and RI verify passed; new wording compared with the Code and Review cards; Linux Foundation, He et al., Chen–Stratton and Faros briefs opened for the delta's statements (PDFs and method originals not opened); validator probed with four synthetic lines; changed register table rows listed by script: one intervention row, three system-model rows, two summary rows; no matrix row, label, verdict or source state changed.
- Outcome: **Confirmed**

## Findings from review 1

1. Resolved: M5 stated as applied additively in playbook, CHANGELOG and work record; retiring the label awaits a maintainer decision.
2. Resolved: combination rule added (one level per reason, two if very serious, levels add up); COD-1 and REV-1 (review-process component) `Very low` from `Moderate`, one level per reason, in rationale, assessment lines and summary rows.
3. Resolved: COD-1 risk of bias rests on selection (ALT-5); the resolved-issues drift lowers nothing, consistent with the card.
4. Resolved: system-model rows say "with adoption … (association, not volume-linked)" and mark the volume link inferred.
5. Resolved: larger PRs attributed to the descriptive Faros and He et al. series; automation sentence descriptive of He et al.; comparison groups and solo-maintainer wording match the briefs.
6. Resolved: the validator bounds levels lowered between the number of reasons and twice that, with tests.

Also checked: `triangulated: yes` on `Provisional support` rejected by rule and validator; examples and live lines obey the rules; template headings match the register; work record placeholder expected.

## New material findings

None.

## Non-material notes (follow-ups, not applied in this PR)

- The combination rule has no floor case: a later cluster starting at `Low` with two serious reasons cannot name both. Suggested before the next cluster is graded: state that certainty cannot go below `Very low` and further reasons are still listed; cap the validator's lower bound at the levels available, with a test.
- Review-1 record line 20 said the three unapplied validator gaps were "as documented"; the playbook does not name them. (The record-only commit rewords that line as a follow-up to name them in the playbook limits.)
- System-model row "Code → Review queue": "PR size inferred" versus "descriptive observation"; "PR size: descriptive, not covered by a verdict" would be more exact.
- "Every other verdict carries `no`" reads loosely for `Open`; "every other assessed verdict" would be exact.
- COD-1 system links: "and changes reaching Test (TST-1) is inferred" is clumsy.
- Method origins: no method source cited; the GRADE rule matches the reviewer's knowledge, not a checked original.
