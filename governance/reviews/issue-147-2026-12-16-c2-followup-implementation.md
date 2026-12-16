# Issue #147 (C2): follow-up to the matrices, author's record

- Date: 2026-12-16. Author: claude-fable-5-2, as hypothesis-steward. Base: `main` `22f3148` (PR #203 merged).
- Scope: the non-material findings that the second independent review of the C2 matrices and the review of the chapter-sentence edit left open (listed in `issue-147-2026-12-16-c2-matrices-implementation.md`). No matrix row, direction, strength, assessment line or verdict changes, and no source changes state.

## What changed

Intent (`research/hypotheses/nodes/INT.md`):

- Part A, N1. Cao and Bhatia's survival estimates are given as 3.5 and 5.8 points for partial and full exposure, with the venture-control estimates (3.1, not significant, and 5.1) and the 2021, 2023 and 2024 yearly coefficients (−1.7, −3.3, −3.4 points). The author checked each figure against the brief (−0.031 with no significance star and −0.051 with controls; −0.017 for 2021 against −0.033 and −0.034, Table 5, Model 3).
- N3. "slightly on SourceForge" and "new non-incumbent cohorts" in the Demirer, Musolff and Yang sentence, as the brief has them.
- N4. The INT-2 system link reaches Design through Requirements, as the system model draws it.
- N6. Ulloa et al.: "accountability for AI-assisted work", not "decision accountability".

Requirements (`research/hypotheses/nodes/REQ.md`):

- Part B, 2. The REQ-2 test type stays `Straw in the wind`, as pre-registered, with the clause that it is a straw for a weaker, self-written form only.
- 3. Ronanki et al. is named beside Salgado Neto et al. as very weak support for ALT-1.
- 4. One sentence says that the REQ-1 falsifier concerns specifications drafted with AI assistance, which Onagh and Nayebi's contrast neither meets nor tests: the participants wrote the specifications themselves, in templates the authors supplied.
- 5. Pasquale et al.'s printed rates are given, with the story counts they correspond to.

Design (`research/hypotheses/nodes/DES.md`):

- Part C, 1. Ghimire and Damian "report" an odds ratio in an exploratory comparison and call it an early signal.
- 2. DES-1 is untested for the mechanism it names, not "on its own endpoint".
- 4. The GitClear shares are marked as derived from appendix counts, with the main table's 24.8% and 9.5%.
- 5. One of Agarwal et al.'s two panels has a raised complexity coefficient two months before adoption.

Report (`report/01_the_illusion.md`, Requirements, *Evidence boundary*): "REQ-2 remains **Open**" is restored, the clause "and this chapter does not restate them" is deleted, and "in practice" is added after "incidence of that failure" (chapter-sentence review, findings 2 and 3). The sentence names no source and states nothing about REQ-1's evidence.

Briefs, a dated note under *Repository locations using the source* only: P-2024-07 (E3 decided), P-2026-23 (solo share of the Top 10), P-2026-19 and P-2026-18 (REQ-2 entry). Front matter, states, dates and `Current use` are unchanged.

## Recorded here, with no text change

- Part A, N5. P-2026-12 was considered for INT-1 and not entered: its outcome is authored and merged pull requests, not admitted initiatives.
- Part C, 6a. P-2025-03 (Xu et al.) was screened for DES-1 and not entered: its outcome is follow-up commits on pull requests, review-stage rework that the C1 matrices carry.
- Part C, 3. The strengths of P-2025-12, P-2026-02 and P-2025-04 in DES-1 are derived from prose, because these briefs predate the strength checklist and carry no DES-1 line; each gets the checklist and the line at its next Flow C or D.
- Part B, 6. "One or two stories" in the P-2025-16 brief is left to that brief's next change.
- Part B, 7. The model-diversity check for the cluster is still not provided.

## Checks

At the head before the review records: `python3 -m tools.repository_validator` passed; `python3 -m tools.evidence_state_check` passed; `python3 tools/hypothesis_register.py check` matched; Repository Intelligence fresh; Repository Gate passed against `22f3148`; 298 tests passed.

## Independent review, 2026-12-16

Three part reviews by `claude-sonnet-5-5` in clean read-only worktrees, filed verbatim, each `Confirmed` with non-material findings only:
[part A](issue-147-2026-12-16-c2-followup-review-part-a.md) and
[part C](issue-147-2026-12-16-c2-followup-review-part-c.md) at head `98a9fc2`;
[part B](issue-147-2026-12-16-c2-followup-review-part-b.md) at head `58795d6`.

- A first part-B session at `98a9fc2` returned an outcome without reading the mandatory files in full and said so. Its outcome is not used and its report is not filed. Two of its points were checked by the author and applied in `58795d6` before the second session: the specifications in Onagh and Nayebi's study were written by the participants in templates the authors supplied (the node text had said the templates were written by the participants), and this record now says that a clause was deleted from the chapter sentence. `58795d6` changes only `research/hypotheses/nodes/REQ.md`, this record and the two generated files, so parts A and C, which cover other files, were not repeated.
- Limits the reviewers state: the original of P-2026-01 could not be opened (part A checked the Demirer sentence against the brief only); part A did not read lines 1 to 254 of `governance/hypothesis-evaluation.md`, and part C did not read its strength-rubric section (no strength is changed here). None of the reviews is the model-diversity check.
- After the reviewed heads this record gains this section and the Checks paragraph, the three reports are added and the work-record outcome is set; no other file changes.

Non-material findings left open, for each file's next change: say that Cao and Bhatia's 2021 coefficient is not significant (A, N1); a dated note in the P-2025-17 brief for the accountability wording (A, N2); "in the two template conditions" in the falsifier sentence, the three Requirements changes named in the changelog, and the review record named in the P-2026-19 note (B, 1 to 3); name the IDE-first panel in the Agarwal clause and "in scanned commit sets" for the GitClear clone figure (C, 1 and 4). C, 2: the reason P-2025-03 is not entered in DES-1 is better stated as no later change effort by others and no structure measure.
