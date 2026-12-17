# Issue #177 (HUM-3 matrices): third independent review (delta), part B

Reviewer model ID: claude-sonnet-5-5. Author model: claude-fable-5-2. These differ. I am a different session from the earlier reviewers, and every model involved is Claude-family, so this is not a model-diversity check.
Date: 2026-12-17.
Reviewed head: 1d106bf (base main 95895fb), read-only worktree /tmp/rvh3c.
Scope: the delta from ab8ba54 to 1d106bf, part B only. That covers the Self-check bullet, the three-studies bullet (P-2023-03, P-2026-10, P-2026-11), the 'Against a simple reading' bullet and the REV-1 sentence, the opening sentence of *Mechanism and consequences*, the implementation record's entries for these sources and for P-2026-14 Figure 8, and the new register use of P-2026-11. The source IDs are P-2023-03, P-2026-10, P-2026-11, P-2026-14, P-2026-15 and P-2025-02.

## Outcome: Confirmed

I found no material finding. Every figure the delta added to my part matches its brief. The second-round material finding (F1) is resolved. I found three non-material wording points, listed below.

## What I read

Read in full, from disk, first line to last:
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md` and `.claude/skills/validator-pitfalls/SKILL.md`.
- `AGENTS.md` (511 lines) and `governance/independent-review.md`.
- `research/hypotheses/HUM-3/card.md` (348 lines) and the three `matrix-*.md` files.
- The second-round part B report (176 lines).
- The whole diff ab8ba54..1d106bf, which I read as a diff of the card, matrix, CHANGELOG, registry, briefs, work record, pre-registration and implementation record.
- The briefs of all six Source IDs, first line to last: P-2023-03, P-2026-10, P-2026-11, P-2026-14, P-2026-15 and P-2025-02.

`governance/hypothesis-evaluation.md` was read in part: lines 255–644 only. That covers the sections the task names, *Evidence matrix*, *Direction and certainty*, *Source strength rubric* and *Derived verdicts*, plus the verdict vocabulary that precedes them. Lines 1–254 and 645–746 were not read, and none of them is a named section.

Also read:
- The REV-1 mechanism matrix file, in full.
- The REV-2 row for P-2025-02, by grep.
- `repository-contract.toml`, only the `non_resetting_current_use` line.
- The work record lines 12–40.

I did not read the part A or C reports, the other parts' rows, `DOCTRINE.md`, `GLOSSARY.md` or `evidence/README.md`. Those are outside this delta, so the mandatory-reading list in the task, which I followed, does not require them.

## Originals

- `/tmp/rvfvsrc/texts/text-paths.txt` lists no plain-text copy for any of my six sources. `tools/claim_check.py` was therefore **not checked** (E7), and I claim no pass. Every figure was checked against the brief only.
- One exception. I made two WebFetch reads of arXiv 2607.26375v1, the abstract page and the HTML. These are helper-model readings of stored copies, not byte-level, so they stay unresolved leads. The HTML read gave:
  - Section 5.3, Takeaway 3: "Users with JS code of fewer lines, comments, and volume had higher comprehension (Figure 8)."
  - Figure 8 models agent-user comprehension only.
  - The text says n = 27 and calls all §5 analyses exploratory.
  - No coefficients are printed in the text.
  - This matches the lead recorded by the second-round reviewer. It neither resolves nor refutes it.

## Commands run in /tmp/rvh3c

- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the register matches `research/hypotheses/`.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests OK.
- RI `verify`: fresh.
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 95895fb --head HEAD`: passed.
- Arithmetic by script: 59.1 − 49.8 = 9.3 points; 1.58 / 0.99 = 1.60; 5.70 − 4.75 = 0.95; 97 − 62 = 35 missing post-tests.

## Check 1: added or changed text against the briefs

**P-2023-03 (Kazemitabaar).** Each figure matches brief §5, "Directly observed findings".
- The one-week point estimates favour Codex on all three tests: authoring 59.1% against 49.8%, modification 47.5% against 34.8%, multiple choice 44.1% against 34.6%.
- The immediate results are mixed: authoring 61.3% against 62.9%, multiple choice 49.3% against 42.0%.
- Errors per authoring task at one week were higher with Codex: 1.58 against 0.99, p = .042.
- "Not significantly different" is the brief's framing, with the authors' own caution that this is not an absence of effect.

**P-2026-10 (Gardella).**
- p_adj = .054 for the relative retest change and p_adj = .529 for the absolute retest difference match the brief. So do the human-pair comparator and the same-tasks retest.
- "Mostly because the first-session score was higher with it" matches the brief's derived calculation, −4.79 − 14.09 = −18.88.
- "22" matches the brief.

**P-2026-11 (Singh).**
- p = .18, the group means 4.75 (on-demand AI) against 5.70 (no AI), and 35 of 97 post-tests missing all match the brief.
- The three conditions (no AI, on-demand, deferred) are described correctly.

**P-2026-14 (Balepur).**
- "Three of four question types" matches Table 7. The change questions are 0.741 against 0.750 (p = .916), and the total extension effect is 0.038 (p = .712).
- The 0.615 (n = 6) against 0.777 (n = 7) comparison matches the brief.
- "About 1.5 times as many lines" matches 124.89 / 83.08 = 1.50. This sentence is not in the delta.

**P-2026-15 (Bergh).**
- "Group × time p = .391, not an equivalence test" matches the brief, which says the same.

**P-2025-02 (METR).**
- "Five issues in one repository, scored by hand, faster to score than to complete" matches Appendix C.2.
- The REV-1 sentence is accurate. The REV-1 mechanism matrix row is P-2025-02 `Weakens` / `Weak` / `metr-horizon`. The REV-2 row is `Cannot distinguish`. HUM-3 carries `Cannot distinguish` / `Weak`.

**Absences asserted.** The opening sentence of *Mechanism and consequences* was changed to "No registered brief records a measure of comprehension rate or active checking time against volume per receiver". It claims an absence only for briefs, not for originals, so the brief supports it. This is what the second-round F5 proposed.

## Check 2: second-round findings of part B

| Second-round finding | Status |
| --- | --- |
| F1 (material): the P-2023-03 sentence misstated the immediate results | **Resolved.** The bullet now carries the reviewer's text. Every figure was re-checked against the three briefs, as above. |
| F2: P-2026-11 missing, and the reason for not entering P-2023-03 and P-2026-10 was untrue | **Resolved**, by option (b). The card says "Three registered studies" and names all three. The implementation record's reason is now the true one: they fit the same neighbouring measure as the three rows that are entered. It lists P-2026-11 and states the matrix-versus-prose asymmetry openly. |
| F3: P-2026-14 omitted its null results | **Resolved**, with a calibration point (N1 below). |
| F4: P-2026-15 omitted the decay null | **Resolved.** The wording is calibrated. |
| F5: unverified Figure 8 lead | **Partly resolved.** The card hedge and the new implementation-record entry were applied, and the entry correctly says "unverified reading". The original has still not been read, and the card does not tell the reader the lead exists (N2 below). The author's route of a later read of the original and a decision through E6 is acceptable. |
| F6: opposite directions in REV-1 and HUM-3 | **Resolved.** The card sentence is verified against the REV-1 matrix. |
| F7: the `bergh-novice-rct` family label | **Resolved** as proposed. The label is left unchanged, and the implementation record notes it. |

The author's stated differences from the proposed fix are acceptable. The changes were small wording changes ("None of the three", "the on-demand AI group's mean was lowest"), and each is consistent with the briefs.

## Check 3: rows, strengths, verdicts, assessment and pre-registration lines

- The diff changes no matrix row, strength, direction or verdict. The only matrix-file change is the `post hoc` text on the premise pre-registration line, which belongs to part A.
- The validator accepts the assessment and pre-registration lines.
- The mechanism matrix is still `Open` with eight `Cannot distinguish` / `Weak` rows. The rows are still rated from the E6 record, since the delta does not touch them.

## Check 4: the P-2026-11 register use

- The three surfaces agree. The brief front matter `current_use`, the registry row `Current use` cell and the brief's location list all list `report/appendices/mechanism-hypotheses.md`.
- The brief's location list describes the use accurately: named in the text, mechanism and self-check, as one of three studies, and not a matrix row.
- `governance/repository-contract.toml` lists the register under `non_resetting_current_use`. The state stays `Verified`, the date stays 2026-11-29, and there is no `verification_id` field. The state check and the gate both pass.
- The CHANGELOG line and the work-record surfaces match this change. The work record drops its two statements "no registry row changes" and "no brief changes", and `source-registry` and `evidence` stay in `assessed_surfaces`.

## Findings (all non-material)

**N1 (non-material). A nonsignificant result is stated as "no difference" for P-2026-14.**
- Location: `research/hypotheses/HUM-3/card.md`, Self-check bullet (line ~215).
- Text: "with no difference on questions about changing the code and no total difference in a later extension task".
- Problem: the brief gives the change-question means as 0.741 against 0.750 (d 0.03, p = .916). The total extension effect is 0.038 with SE 0.103, p = .712. A flat "no difference" is stronger than a nonsignificant result supports, especially for the imprecise total effect. The adjacent P-2026-15 clause is worded carefully.
- Fix: replace with "with no detected difference on questions about changing the code (0.741 against 0.750) and no detected total difference in a later extension task (0.038, p = .712; everyone used the chatbot there)". Rebuild the register.

**N2 (non-material). The Figure 8 lead is disclosed in the implementation record but not on the card.**
- The card says only "No registered brief records a measure of…". Its Self-check bullet and its Method fields do not mention that an exploratory, unverified comprehension-against-code-volume analysis may exist in the original.
- Fix: add to the card's Self-check bullet, after "(0.615, n = 6; 0.777, n = 7)", the text "; the original may also report an exploratory regression of comprehension on final-code size among agent users (§5.3, Figure 8), which the brief does not record and which has not been read". This can wait until the brief's next change.

**N3 (non-material). Two small wording points in the three-studies bullet.**
- "22 novices" for Gardella: the brief says "novice or intermediate Python". Fix: "22 novice or intermediate participants".
- "no clear later difference" for the group as a whole: the brief does not record when the P-2026-11 post-test was taken or that it was delayed. Fix: "no clear later difference or an imprecise one" becomes "no clear difference on a later or post-test measure, or an imprecise one".
- The counter-detail that Codex users skipped fewer tasks (14% against 33%, p < .001) is not mentioned, while the adverse error detail is. This is not material, because the bullet's point is the null result.

## Sample and full check

No part B use is load-bearing, because the mechanism is `Open`. I checked every added sentence in the Self-check bullet, the three-studies bullet and the 'Against a simple reading' bullet. I also checked the opening sentence of *Mechanism and consequences*, the implementation-record entries, and the P-2026-11 register use. That is every use in my part.

**Outcome: Confirmed.** No material finding; the mandatory reading was completed as specified above. I rely on the briefs only. No original was opened byte-level, so every figure checked against a brief is checked against the brief alone.

Files used (all under /tmp/rvh3c):
- research/hypotheses/HUM-3/card.md
- research/hypotheses/HUM-3/matrix-mechanism.md
- research/hypotheses/REV-1/matrix-demand-capacity-mechanism.md
- evidence/primary/2023-kazemitabaar-novice-code-generators.md
- evidence/primary/2026-gardella-pair-programming-retention.md
- evidence/primary/2026-singh-deferred-ai-hints.md
- evidence/primary/2026-balepur-agent-comprehension.md
- evidence/primary/2026-bergh-chatgpt-retention-ownership.md
- evidence/primary/2025-metr-task-horizon.md
- evidence/SOURCES.md
- governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md
- governance/reviews/issue-177-2026-12-17-hum3-matrices-second-review-part-b.md
- governance/work-records/2026-12-17-issue-177-hum3-matrices.toml
