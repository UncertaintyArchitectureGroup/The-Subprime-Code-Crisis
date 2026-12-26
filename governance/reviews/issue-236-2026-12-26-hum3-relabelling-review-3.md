# Issue #236 (AC-5): re-labelling of the HUM-3 matrices - independent review 3 (delta after review 2)

- **Reviewer:** `claude-sonnet-5-6`, a clean session without the author's notes. I am a Claude-family model. My model also ran, in sessions I cannot see, labellers A and C, rater A and independent reviews 1 and 2 of this change.
- **Author:** `claude-fable-5-2`.
- **Date:** 2026-12-26.
- **Reviewed delta:** `2599311..6e9e7ae`. **Head:** `6e9e7ae`. **Base:** `2720f2b`.
- **Worktree:** `/tmp/rv236p3`, unchanged (`git status` clean). Scratch files are in `/tmp/rv3-scratch.W3SF`.
- **Outcome: Confirmed.** I found no material defect in the delta. There are four non-material points.

## Start-of-work declaration
- Issue #236 (AC-5), master plan #143, role `independent-reviewer`. I did not check the issue or its approval on GitHub.
- Flow: the #236 method pilot on HUM-3, delta review after review 2's `Confirmed`.
- In scope: the delta, and the sources whose facts it adds or restates (P-2026-07, -08, -42; P-2024-03 and P-2026-31 for N4).
- No source state changes, so no integration audit is proposed. No substantive change made.

## What I read
- **Bootstrap, in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `CONTRIBUTING.md`, the role file, both skills, `independent-review.md`, and the three named sections of `hypothesis-evaluation.md`.
- **Change:** review 2 and review 1 in full, and the delta (without the RI JSON; the appendix diff only mirrors the card).
- **Context:** the record from the top through the premise table and the second remedy round, parts of the rating record, the HUM-3 pre-registration sections, parts of the card, the premise and remedy matrices, and targeted passages of the briefs.
- No original was opened. `claim_check.py`: **not checked**, because I had no original text.

## Commands and results
| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | fresh |
| `hypothesis_register.py check` | appendix matches |
| `hypothesis_register.py status` | HUM-3: all three parts `Open` |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 352 tests, OK |
| `repository_gate.py ... --base 2720f2b --head HEAD` | passed |
| `test_relabelled_matrix` with `evidence_matrix.py` from `2599311` (scratch copy) | 45 tests, 1 failure: the new test |
| `n.py` (searches the files for review 2's quoted replacements) | every replacement present; old wordings absent |
| `cases.py` (calls `_blocks_own_row`) | table under check 5 |

## Check 1: N1 to N11
| Point | Place | Result | Note |
| --- | --- | --- | --- |
| N1 | card line 185, appendix | Applied as written | Says "consistent with" and names neighbour, ALT-3 and ALT-5 in the same sentence. |
| N2 | CHANGELOG second bullet; memory Decisions | Applied as written | Matches review 1's resolutions. |
| N3 | record finding 3; CHANGELOG | Applied as written | The closing remark about open question 1 was adapted (non-material point 1). |
| N4 | record finding 4 | Applied as written | Count changed to "six" in the record and CHANGELOG. There are six bullets, and I found no stale "five". |
| N5 | card line 640, appendix | Applied as written | |
| N6 | card lines 598-612, appendix | Applied as written | All three texts match (non-material point 2). |
| N7 | record limit 2 | Applied as written | Review 2 allowed limit 2 or finding 5. Finding 5 was also corrected (check 2). |
| N8 | validator and test | Applied | Fix and one test, plus a `bool(hypothesis_id)` guard and an updated docstring. |
| N9 | record line 12 | Applied as written | |
| N10 | memory | Applied as written | |
| N11 | record finding 6 | Applied as written | See non-material point 3. |

**The one adapted text.**
- Review 2: "This matters for open question 1: splitting by remedy would not settle those three."
- Author (record line 71): "A split would settle two of the five split rows at most; the other three wait for the rule clarifications of finding 4."
- The difference is small and does not affect a label, count or verdict (non-material point 1).

## Check 2: sentences review 2 did not supply
| Sentence | Basis | Result |
| --- | --- | --- |
| Opening: review 2 "confirmed the change at `2599311` with eleven non-material points", and where they were applied | review 2 header and N1-N11; `git diff --name-status` | Correct. "Review 2 has not seen those amendments" matches its limits. |
| Resolutions: tie-break applied correctly; the rule text decides none of the five; it decides P-2026-13 as `Weakens` | review 2, "The 13 remedy rows" table and the line under it | Faithful |
| "Six gaps" (finding 4) and CHANGELOG "six points open" | six bullets | Correct |
| Finding 5: "Independent review 1 pointed to the difference and graded it not material; the author then ran the second round." | review 1, "The record's open question 1", last bullet ("One refinement (not material)"); record limit 2 | Correct, and more accurate than the old "the independent review did" |
| Open question 1, added sentence | record split table and finding 4 | Literally true as an upper bound (non-material point 1) |
| Open question 3, on review 2 | review 2, P-2026-13 row | Faithful |
| Limit 3: "the independent reviews of this change ran on that model" | headers of reviews 1 and 2 | Correct |
| "What changed": the suffixed-ID rule, "Tests added" | code and test | Correct |
| Work record `primary_flow`: "from the independent reviews of this change" | review 1 point 5; review 2 N8 | Correct |

No sentence credits a review with a check it does not report.

## Check 3: added facts
| Fact | Basis | Result |
| --- | --- | --- |
| P-2026-07: the authors' own hybrid, 94–98% with recall 0.75 to 0.88; the other hybrid 84–96%, 0.65 to 0.86 | `evidence/primary/2026-du-llm-static-false-positives.md` lines 105-108 and 154; TST-2 row line 161 | Correct |
| P-2026-42: collapsed patches, no difference detected | `2025-maddila-ai-assisted-fixes-review-comments.md` lines 157-161 (Table 4, Experiment 2) | Correct; refers to the time measures and does not claim equivalence |
| P-2026-08: about 43% of sampled additional comments meaningful | `2026-crupi-manual-vs-automated-review.md` lines 113 and 133 (115 of 269, 42.8%) | Correct |
| The same is not a named neighbour | pre-registration, HUM-3 remedy, "Neighbours" | Correct |
| 73.8% resolved (P-2024-03) | brief line 102 | Correct |
| 10% agreement (P-2026-08) | brief line 105 | Correct |
| P-2026-31 subgroup split | brief lines 204-205 (1.042 and 0.785) | Correct |
| P-2026-13 `Moderate` with a recorded interval | rating record line 148 | Correct |
| P-2026-39, -40, -08 could be `Moderate` with direct fit | rating record lines 34 and 110 | Correct in substance (non-material point 3) |
| Review 1 graded the difference not material and accepted the first-round labels | review 1, exposure section and "Rows checked" | Correct |

## Check 4: wording
- The He et al. sentence says "consistent with" and names its blockers in the same sentence.
- No added card sentence uses "pattern", "convergent", "converge", "triangulated" or "independent support", or an E8 verb.
- No added card sentence states one labeller's reading as fact. N5 now says which three rows rest on one labeller.

## Check 5: code
| Matrix label | Rejected | Accepted |
| --- | --- | --- |
| `COD-1` | COD-1, COD-1a, COD-1b | COD-2, COD-2a |
| `COD-1 (COD-1a)` | COD-1, COD-1a | COD-1b, COD-2, COD-2a |
| `COD-1a` | COD-1, COD-1a | COD-1b, COD-2, COD-2a |
| `COD-1 (mechanism)` | COD-1, COD-1a, COD-1b | COD-2, COD-2a |
| `COD-1a (mechanism)` | COD-1, COD-1a | COD-1b, COD-2, COD-2a |

- This is what the rule needs: a matrix's own hypothesis is rejected, a sibling of a suffixed matrix remains a rival, and a descriptive part changes nothing.
- A sibling is still subject to the existing requirement that it has a card in the register.
- The new test fails on the old code, at blocker `COD-1` in a `COD-1a` matrix, and passes on the new code.

## Check 6: nothing else changed
- No diff in the three matrix files, `state.toml`, `register.md`, `hypothesis-evaluation.md`, `AGENTS.md`, `evidence/`, the rating records or the pre-registration records.
- The appendix diff changes no matrix, coherence, assessment or pre-registration line.
- Review 1 is byte-identical at `3bdf0b2` and `HEAD` (SHA-256 `0ef71433…8ede`).
- Review 2 is byte-identical at `a1aa82e` and `HEAD` (SHA-256 `80f9193c…89bd`).

## Material findings
None.

## Non-material points
**1. The split question reads as if a split would settle two rows.** `governance/reviews/issue-236-2026-12-26-hum3-relabelling.md`, line 71, and the related sentence at line 58.
- P-2026-39 and P-2026-40 also wait on finding 4: which representations can be checked against the artifact.
- D's label for P-2026-40 also rests on the population condition (split table, second remedy round).
- "At most" keeps the sentence true, but "the other three wait" suggests these two do not.
- Replace line 71's added sentence with: "A split alone need not settle any of the five: P-2026-39 and P-2026-40 also turn on which representations can be checked against the artifact (and P-2026-40 on the population), and the other three on the mixed and imprecise-result rules (finding 4)."
- Line 58's sentence is review 2's own text and may stay.

**2. "The two" is now unclear.** `research/hypotheses/HUM-3/card.md`, lines 611-612.
- After the N6 insertion, "the other labeller read the two as results in different directions" can be read as the two hybrids. It means the removal and the recall.
- Replace with "the other labeller read the removal and the recall as results in different directions".
- Optionally write "the authors' own hybrid LLM-filtering technique", since the bullet no longer says what was tested.
- Rebuild the appendix and RI afterwards.

**3. N11 drops one of rater B's conditions.** Record line 67.
- For P-2026-08, rater B added that its paired comparison would also have to count as "any comparison", although the brief classes it as descriptive (rating record line 110).
- Append "(for P-2026-08 only if its paired comparison counts as a comparison)".

**4. The CHANGELOG validator bullet does not mention the N8 rule** (directly suffixed matrix and its base ID). The record does. It may be added: "nor by the base ID of a matrix labelled with a suffixed ID".

## Limits
- This review covers the delta `2599311..6e9e7ae` only. The rest of the change rests on review 2.
- I share a model with two labellers, one rater and reviews 1 and 2. This is not a model-diversity check.
- Source facts rest on targeted passages of the briefs. No original was opened.
- I did not check GitHub, the PR body or the maintainer's quoted approvals.

## Outcome
**Confirmed**

This applies to head `6e9e7ae`. A later edit, including any of the points above, is not covered by it.
