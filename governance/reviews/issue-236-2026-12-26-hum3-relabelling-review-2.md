# Issue #236 (AC-5): re-labelling of the HUM-3 matrices - independent review 2

- **Reviewer:** `claude-sonnet-5-6`, a clean session without the author's notes. I am a Claude-family model. My model also ran, in sessions I cannot see, labellers A and C, rater A and independent review 1.
- **Author:** `claude-fable-5-2`.
- **Labellers and raters:** labellers A and C and rater A are `claude-sonnet-5-6`. Labellers B and D and rater B are `claude-opus-5-6`.
- **Date:** 2026-12-26. **Head:** `2599311`. **Base:** `2720f2b`.
- **Worktree:** `/tmp/rv236p2`, unchanged (`git status` clean). Scratch files are in `/tmp/rv2-scratch`.
- **Outcome: Confirmed.** I found no material discrepancy. The non-material points are below. All three parts stay `Open`.

## Start-of-work declaration
- Issue #236 (AC-5), master plan #143, role `independent-reviewer`. I did not check the issue or its approval on GitHub.
- Flow: the #236 method pilot on HUM-3, repeat review after `Corrections required`.
- In scope: the 49 matrix rows and the repository text that relies on them.
- No source state changes, so no integration audit is proposed. I checked content synchronization. I made no substantive change.

## What I read
- **Governance:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `CONTRIBUTING.md`, the role file and two skills, `independent-review.md`, `status-model.md`, and the named sections of `hypothesis-evaluation.md`.
- **Change:** review 1, the `3d19164..2599311` diff and the changed files, both records, the work record, the HUM-3 card, matrices and `state.toml`, the register's HUM-3 text, and the four pre-registration sections.
- **Briefs read in full:** P-2024-03, P-2026-07, -08, -13, -17.
- **Briefs read in large part:** P-2026-39, -40, -42 (findings, judgments or checklist).
- **Briefs checked by targeted sections or searches:** P-2026-12, -31 to -38, -41.
- No original was opened. `claim_check.py`: **not checked**, because I had no original text.

## Commands and results
| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | fresh |
| `hypothesis_register.py check` | appendix matches |
| `hypothesis_register.py status` | HUM-3: all three parts `Open` |
| `unittest discover -s tests` | 351 tests, OK |
| `repository_gate.py --base 2720f2b --head HEAD` | passed |
| `rating_compare.py` on tables extracted from the records | premise 11/13, kappa 0.698; mechanism 23/23, undefined; remedy 8/13, 0.375; first round 13/13, 1.000; strength 9/9 |
| `/tmp/rv2-scratch/c.py` | see below |
| Review 1 file, `3bdf0b2` against `HEAD` | byte-identical |

The script reproduced:
- 42 of 49.
- Coherence lines: premise 0/0, 5/5, 1/1, null 0, not informative 7, each blocker ×5; mechanism 0, 0, 0, null 0, 23; remedy 0/0, 1/1, 8/8, null 1, 3, `ALT-6b` ×1 and neighbour ×1.
- Gap-map counts 0/1/5/7, 0/0/0/23 and 0/8/1/4.
- Five of the eight `Weakens` rows on one labeller; seven first-round `no-exposure` rows now `Weakens` (two for both, five for one).
- Strengths and families unchanged from base in all three matrices.
- Matrix labels match the labellers' tables, the tie-break and review 1's resolutions.

By hand from the record's statements, the favouring rows are 21 of 21 and the others 21 of 28.

"Six of the eight" (record: reviewed code not said to be AI-produced) and "two of the eight" (card) agree with the briefs.

## Review 1's findings and points
| Item | Status | Note |
| --- | --- | --- |
| 1. P-2026-13 card tension | Applied as written | Card sentence, remedy bullet and record question 3. |
| 2. Brief statements | Applied, adapted | Card, record limit 5, work record and memory. I checked the new lists against the briefs; they hold. |
| 3. Mechanism undercount | Applied as written | |
| 4. Looser remedy reading | Superseded by round 2 | The B-row correction is kept in the first-round section. |
| 5. Consistent counts | Applied, adapted to round 2 | Card test types, CHANGELOG and register preamble. |
| 6. Stale labels in card | Applied | Line 142 adapted; line 185 as written (see N1). |
| 7. P-2026-35 `Consistent` | Applied, except its last bullet in part | Matrix, coherence, register, card and record are done (see N2). |
| NM1 E6 record | Applied | Separate file with a rate. |
| NM2 P-2026-32 facts | Applied | |
| NM3 P-2026-33 selection | Applied | |
| NM4 Rule 8 | Applied, adapted | The diff from main leaves rule 8 unchanged; the question is put as number 6. |
| NM5 Sibling sub-hypotheses | Applied beyond the note | Code and test (see N8). |
| NM6 Other code | No action needed | |
| NM7 Work record | Applied | |

## The second remedy round as an instrument
- The task text is faithful to the record's fields. It points to the exposure field and says "nothing more", and the labellers read prediction, falsifier and neighbours from the record itself. The rivals are paraphrased without a change of meaning.
- It adds two instructions: choose the closest label where the rule is silent, and state population membership in the `Why` cell. I found no sign that either narrowed the test. It was written after the first round's results were seen, which the record discloses.
- The record's account of the first round's defect is accurate: it added population and comparator to the exposure. It omits one fact (N7).

## The 13 remedy rows
| Row | Matrix | Follows from brief and rule? | Rule decides or leaves open |
| --- | --- | --- | --- |
| P-2026-13 | Weakens | Yes | Decides `Weakens`. Longer response time on a named neighbour is against the prediction. `Consistent` would need a measure of verification moving onto the summary, and the study records none. The pre-registration's two predictions remain a fair question for the maintainer. |
| P-2026-12 | NI no-exposure | Yes (agreed) | No comparison of the remedy. |
| P-2024-03 | Weakens | Yes, under tie-break | **Open.** The rule does not say whether a one-project reversal makes a pooled result `mixed-results`, or whether an uncompared rate has a direction. |
| P-2026-08 | Weakens | Yes (agreed) | Involves a judgement: an agreement rate with no threshold is read as against. |
| P-2026-17 | Weakens | Yes, under tie-break | **Open.** The rule does not say whether a point estimate with overlapping group intervals, which the authors call a negative effect, is "no difference detected". |
| P-2026-07 | Weakens | Yes, under tie-break | **Open.** The falsifier's "loss in detection" favours `Weakens`. The `mixed-results` definition can also cover volume down with recall down. |
| P-2026-31 | NI mixed-results | Yes (agreed) | |
| P-2026-33 | Consistent (neighbour, ALT-6b) | Yes (agreed) | |
| P-2026-37 | NI no-exposure | Yes (agreed) | |
| P-2026-39 | Weakens | Yes, under tie-break | **Open.** The rule and record give no test for whether anchored labels are checkable against the code, or which of the two predictions governs. |
| P-2026-41 | NI null-imprecise | Yes (agreed) | |
| P-2026-42 | Weakens | Yes (agreed) | |
| P-2026-40 | Weakens | Yes, under tie-break | **Open** between `Weakens` and `Not informative`. D's specific code, `no-exposure`, does not fit its definition, since D says the remedy was measured. There is no code for a favourable result outside the population. |

For each split row the tie-break was applied correctly. None is decided by the rule text, so each rightly stands and goes to the maintainer.

The premise change (P-2026-35) is applied in the matrix, coherence line, card and register.

## Strength derivations checked
| Row | Basis in the brief's checklist | Derivation |
| --- | --- | --- |
| P-2026-13 | Quasi-experimental, no major concern, neighbour, p-values and odds ratios with no interval | Not "Strong but indirect", so `Weak` |
| P-2026-39 | Quasi-experimental, one major (measurement validity), neighbour, no interval | `Weak` |
| P-2026-08 | Descriptive paired comparison, one major (precision), neighbour | `Weak` |
| P-2026-42 | Randomised, two majors (selection, transparency); E3 cap | `Weak` |
| P-2026-40 | Randomised against human comments, one major (selection), neighbour, p and d only | `Weak` |

P-2024-03, P-2026-17 and P-2026-07 also follow: neighbour fit, and two, two and three major concerns. With only `Weak` contrary rows and no `Supports` row, E1 gives `Open`. "direction: Open · certainty: Not assessed · derived: yes" is right for the premise and the remedy.

## Code
- `_blocks_own_row`, its call and the new test do what they describe for every current matrix.
- The override message in `derived_verdict.py` describes the code.
- Against main, `hypothesis-evaluation.md` differs only in descriptive lines. Rule 8 is identical.
- The validator is stricter than rule 8, which record question 6 states.

## Material findings
None.

## Non-material points
**N1. Wording rule, `research/hypotheses/HUM-3/card.md` line 185.**
- Present: "(it was `Cannot distinguish` from 2026-12-26 and is `Consistent` since the re-labelling, below)".
- This is a literal breach: a sentence about a `Consistent` row lacks "consistent with" and the blockers. Review 1 supplied this text. I grade it non-material because no reader could take it as support, and the blockers are given in the premise bullet.
- Replace with: "(it was `Cannot distinguish` from 2026-12-26; since the re-labelling, below, it is consistent with the premise but on a neighbour and also predicted by ALT-3 and ALT-5)".

**N2. CHANGELOG (second #236 bullet) and `governance/memory.md` (first Decisions entry).** Neither says the premise disagreements were resolved in review. Add: "Independent review 1 resolved the two premise disagreements (P-2026-32 `Weakens`, P-2026-35 `Consistent`) and confirmed the four mechanism reason codes."

**N3. Record finding 3 (line 58) and CHANGELOG line 8.**
- "cannot be labelled reproducibly" is stronger than one run with 8 of 13 can show. Write "was not labelled reproducibly (8 of 13)".
- Add to finding 3: "Only two of the five splits (P-2026-39, P-2026-40) come from the two predictions; the other three come from the mixed and imprecise-result rules (finding 4)." This matters for open question 1: splitting by remedy would not settle those three.

**N4. Record finding 4 omits a gap that labeller D named.** Add: "*Uncompared rates.* The rule does not say whether a rate with no comparator or threshold has a direction (73.8% resolved in P-2024-03; 10% agreement in P-2026-08). Subgroup splits count as mixed in the agreed row P-2026-31, while P-2024-03 stands as `Weakens` by the tie-break."

**N5. Card line 639.**
- "Six report a result against the remedy tested" is stated flatly, but three of the six rest on one labeller.
- Replace with: "Six are read as reporting a result against the remedy tested, on a neighbouring measure (three of them, P-2024-03, P-2026-17 and P-2026-07, by one labeller only)".

**N6. Card remedy bullets omit limiting or favourable detail.**
- Line 609: write "the authors' own hybrid technique removed 94–98% of false alarms with recall of 0.75 to 0.88 (the other hybrid removed 84–96%, recall 0.65 to 0.86)".
- After the P-2026-42 figures (about line 600) add: "With the patches collapsed for reviewers, no difference was detected."
- After the P-2026-08 figures (about line 598) add: "About 43% of sampled additional comments were meaningful, which is not a named neighbour."

**N7. Record, limit 2 (line 32) or finding 5.** Add: "Review 1 graded the difference in exposure not material and accepted the first-round labels as following from the briefs."

**N8. `tools/repository_validator/evidence_matrix.py`, `_blocks_own_row` (line 519).**
- A matrix labelled `ALT-6 (ALT-6a)` rejects `ALT-6` as a blocker. A matrix labelled directly `ALT-6a` accepts it (`_blocks_own_row("ALT-6", "ALT-6a", None)` returns `False`).
- No current matrix is affected.
- Fix: when `hypothesis_id` has a suffix, also reject `item == _base_id(hypothesis_id)`, and add one test.

**N9. Record line 12, "Final labels".** Add the blockers after the consistent counts: "(neighbour, ALT-3, ALT-5)" for the premise and "(neighbour, ALT-6b)" for the remedy.

**N10. `governance/memory.md`.** "a task text must quote pre-registration fields, not paraphrase them" reads as an approved obligation. Write "this pilot suggests quoting pre-registration fields rather than paraphrasing them (not a rule)".

**N11. Record finding 6 (line 66).** "Strength was stable" leaves out the sensitivity that rater B recorded. Add: "rater B noted that P-2026-13 would be `Moderate` with a recorded interval, and P-2026-39, -40 and -08 could be with direct fit."

## Record fairness
- The findings are borne out by the tables, subject to N3, N4 and N11.
- The seven open questions are left to the maintainer and not decided. The exposure question is correctly noted as already supported by the rule text, so what is left is a policy choice.
- The stated limits (not blind, second round after results, partial model independence, post hoc neighbours, rival wording) are honest.
- The work record's fields agree with the diff. Its review placeholder is not a finding.

## Limits of this review
- I share a model with two labellers, one rater and review 1. This is not a model-diversity check.
- Figures rest on the briefs, and several large briefs were read only in part.
- P-2026-13's `Weak` depends on the brief recording no interval. If the original prints one, the value would be `Moderate`, and whether the remedy stays `Open` would then depend on the graded certainty.
- I did not check the maintainer's quoted approvals, the GitHub PR or the "92 other rows" figure again.
- `Confirmed` applies to head `2599311`. If any of N1 to N11 is applied, that is a later change that this review has not seen.

## Outcome
**Confirmed**
