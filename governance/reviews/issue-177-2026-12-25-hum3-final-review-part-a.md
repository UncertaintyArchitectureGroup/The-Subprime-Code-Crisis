# Issue #177 (HUM-3): final review, part A

| Item | Value |
| --- | --- |
| Reviewer | `claude-sonnet-5-6`, independent-reviewer role |
| Authors | `claude-fable-5-2` (HUM-3 card, matrices, records); earlier parts by `claude-opus-5-6` sessions; briefs mostly `claude-opus-5-6` |
| Date | 2026-12-25 |
| Reviewed head | `9c68019` (`9c6801965a93168190436a299c3c3c7eee4f2729`) |
| Outcome | **`Corrections required`**: two material findings in the card. No verdict, matrix row, strength or count is wrong |

**Independence limit:** `claude-sonnet-5-6` was also a blind strength rater and the reviewer of earlier changes of this issue. This review is therefore not independent of those at the model level.

## Start-of-work declaration

- **Issue and plan:** #177, AC-8; live plan #143. The maintainer's request for this review comes from the task text.
- **Role:** independent-reviewer, with role-scoped reading.
- **Scope:** the card as a whole and the derivation. No source state, brief or use is changed.
- **Required work:** neither an evidence review nor an integration audit. Content synchronization assessment is not required, because nothing is edited.
- **Independent reviewer available:** yes, with the limit above.
- **Substantive-change discussion:** not triggered by this review.

## What was read

- **Bootstrap, in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, the review skill, `independent-review.md`, `status-model.md`, `integration-audit.md`.
- **Method:** `hypothesis-evaluation.md`, lines 219 to 712 (*Evidence matrix*, the rubric and E1 to E8).
- **HUM-3, in full:** `card.md`, the three matrices, `state.toml`, the pre-registration record, the three rating records and the three implementation records.
- **In part:** the HUM-3 parts of `register.md`; selected lines of seven briefs and of earlier review records; `memory.md` and `CHANGELOG.md` by search.
- **GitHub (read only):** the #177 body and recent comments, the three per-node comments, the #143 body, check runs on `9c68019`.
- **Originals:** none opened, as part A requires none. `claim_check.py` was not run.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | context is fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `hypothesis_register.py status` | premise `Provisional support`; mechanism and remedy `Open` |
| `/tmp/rvA_scratch/e6.py` (matrix rows against the rating tables) | see below |

- The worktree stayed clean.
- CI on `9c68019`: `Repository contract` and `Post-merge verification tree` succeeded.

## Checks by topic

**Card structure (check 1).**
- Each part has a prediction and what would weaken it. Parts 1 and 2 state their rivals. Part 3 is thinner (N3).
- The four distinguishing predictions are recorded.
- Exposure is defined apart from the outcome. A queue or shallower checking is excluded as its own confirmation.
- "At every node" is stated as an extrapolation.
- Retrospective readings are labelled.
- The novelty boundary is respected.

**Derivation (check 2).**
- **Premise:** one `Supports` row (P-2026-12, `Weak`) and no material contrary row. E2 and E4 are not met or not needed, so the result is `Provisional support`. `Moderate` lowered by two levels gives `Very low`. `triangulated: no`. The pre-registration line with `post hoc` and `risk of bias` is present.
- **Mechanism and remedy:** no `Supports` row and no `Weakens` row, so `Open` and `Not assessed`.
- **E3:** the caps on P-2025-11, P-2026-04, P-2026-33 and P-2026-42 rows are `Weak`.
- **E6:** all 49 rows have both ratings, and no rated pair lacks a row. 48 rows equal the agreed value. The one difference, P-2026-14 mechanism (`Moderate` against `Weak`), stands at `Weak`, as resolved by the fourth and fifth reviews of 2026-12-17.

**Families (check 3).**
- Each source has one label across all matrices.
- P-2026-32 and P-2026-35 share `aidev-agent-prs` with P-2026-24, P-2026-25 and P-2026-27. The two Meta studies share one label.
- The premise has one supporting family.

**Consistency (check 4).**
- Rows number 13, 23 and 13. The dated counts add up: premise 4 + 9; mechanism 8 + 14 + 1; remedy 6 + 6 + 1.
- The groupings inside the 2026-12-25 sections add up to their totals.
- The sentences saying a source was not a row are dated or followed by the update.
- E8 wording is respected. No `Cannot distinguish` row is presented as support.

**Register (check 5).**
- Gap map counts 1/0/12, 0/0/23 and 0/0/13 are correct.
- The summary of findings matches the matrices.
- Untestable parts are routed with the needed observation named.

## Material findings

### M1. The handoff table shows only one direction of the registered observations

**Location:** `research/hypotheses/HUM-3/card.md`, table *Handoffs to assess*, column *Registered observations* (lines 135 and 138). The built register repeats it.

**Problem.** The table is current, not dated, and was not updated after the matrix update.
- The self-check cell lists three adverse results. It omits the null, imprecise and mixed ones (P-2023-03, P-2026-10, P-2026-11, P-2026-38).
- The code-to-review cell lists size rises. It omits the results without a rise (P-2026-31, P-2026-32, P-2026-35). Smaller changes are the card's own weakening condition for part 1.
- The card's prose does report these results, so no row or verdict is affected. A reader of the table alone gets a one-sided picture (`AGENTS.md`, principle 5). A review of 2026-12-17 treated the same asymmetry in the prose as material.

**Fix 1, self-check cell.** Present text:

> P-2026-14: lower comprehension of one's own code with an editing agent than with a restricted chatbot. HUM-1 predicts these results without a volume mechanism, so they cannot separate the two cards

Replacement:

> P-2026-14: lower comprehension of one's own code with an editing agent than with a restricted chatbot, with no detected difference on questions about changing the code; P-2026-38: fewer correct answers about one's own program with AI over all participants, with none detected for professionals and researchers alone; P-2023-03, P-2026-10 and P-2026-11: no clear difference on a later or post-test measure, or an imprecise one. HUM-1 predicts the losses without a volume mechanism, so they cannot separate the two cards

**Fix 2, code-to-review cell.** Present end of the cell:

> with solo maintainers reporting reduced review time approaching or exceeding an increase

Replacement:

> with solo maintainers reporting reduced review time approaching or exceeding an increase. Other results show no rise in size, on measures that are not content per receiver: P-2026-31, smaller human pull requests (additions −14.1%) after maintainers adopt an AI reviewer, which is not upstream AI use; P-2026-32, no difference detected in the median size of developers' own pull requests within developers after agent adoption (adjusted p 0.805); P-2026-35, a flat monthly median size of agent pull requests (ρ = +0.02), with no comparison

**Apply in:** `card.md`, then run `hypothesis_register.py build` (updates `report/appendices/mechanism-hypotheses.md`) and rebuild Repository Intelligence.

### M2. The *Next* paragraph and `state.toml` name a step that is already done

**Problem.** #143 was updated on 2026-12-25, after the merge of `9c68019`. Both current texts still say that the update remains. The author's #177 checkpoint of 19:29 notes this and leaves it open. A further #143 update is owed after closure, but that is not what these sentences say.

**Fix 1, `card.md`, last paragraph.** Present text:

> and the per-node lines in the
> cluster issues (#147, #148, #149; 2026-12-25); the final review and the #143 update remain.

Replacement:

> the per-node lines in the
> cluster issues (#147, #148, #149) and the #143 update (all by 2026-12-25); the final review and the maintainer's acceptance (AC-8) remain.

Also change "the matrix update of 2026-12-25 and the per-node lines" to "the matrix update of 2026-12-25, the per-node lines".

**Fix 2, `state.toml`.** Present: `next_action = "Final review of #177 (AC-8) and the #143 update"`. Replacement: `next_action = "Final review of #177 and the maintainer's acceptance (AC-8)"`.

If the change lands after the final review is `Confirmed`, name only the maintainer's acceptance in both places.

**Apply in:** `card.md`, `state.toml`, the built register and Repository Intelligence.

## Non-material points

- **N1. `imprecision` is not named for the premise.** Both raters of record marked precision as a major concern for the supporting series. The playbook says further reasons are still listed at the `Very low` floor. Whether the concern is serious enough to name is a judgement; certainty would not change. If applied, change the assessment line in `matrix-premise.md` and the *Downgrades* cell of the summary row together.
- **N2. The mechanism and remedy matrices have no `Pre-registration` line.** The pre-registration record says each assessed HUM-3 matrix carries one (E5). Other `Open` derived matrices in the register also lack it, and the validator accepts this. A repository-wide rule reading is needed, not a HUM-3 fix.
- **N3. Part 3 names only ALT-6b as a rival.** The pre-registration also lists ALT-1 and tool or model improvement over time. Suggested sentence after the part 3 prediction paragraphs: "Other explanations: the unchanged workflow is already adequate (ALT-1), or tool or model improvement over time, not the remedy, explains a gain."
- **N4. The E6 resolution for P-2026-14 is not in the rating record.** That merged record still says "Not resolved". The resolution is in the card and in the review reports. This is a limit; the record cannot be edited.
- **N5. P-2025-03 is used in the mechanism text as a neighbour of displaced work but is not a mechanism row.** It was carried as the maintainer's choice from review 4. No verdict depends on it.

## Acceptance checks

| AC | Status on `main` |
| --- | --- |
| AC-1 | Met. Three parts, each starting `Open`; see N3 |
| AC-2 | Met. The predictions were merged on 2026-12-16, before the matrices |
| AC-3 | Met. Matrices, assessment lines and summary rows are present; one C2 source (P-2026-17) is disclosed |
| AC-4 | Met only with the recorded limit. The Independent Search Review is not `Confirmed`; the maintainer accepted this, which is not a confirmation |
| AC-5 | Met. The mechanism route names generation time against active comprehension time with a delayed check |
| AC-6 | Met. All twelve intake sources are `Verified` in the registry and the matrices were updated. Checking the rows against originals is outside part A |
| AC-7 | Met. The #147, #148 and #149 comments each say what the receiver takes in, how it is measured and whether the asymmetry is observed |
| AC-8 | Open |

**What AC-8 still needs, apart from the maintainer's acceptance:**

1. All parts of this final review `Confirmed` after corrections, and the corrections merged with the gate and `main` checks green.
2. **The model-diversity record.** `independent-review.md` requires a check outside the Claude family for a verdict of at least `Provisional support`, or a record saying `Model-diversity check unavailable` and a maintainer decision made before merge. HUM-3 records disclose that no such check was made. I found no HUM-3 record with the maintainer's decision; I searched the reviews, work records, `memory.md`, #177 comments and PR #207. The premise verdict is already merged, so ask the maintainer to decide now and record it.
3. **Named owners for surviving work:** the original readings of P-2025-01 and of P-2026-14 §5.3 (the earlier record says the second could bear on the mechanism verdict); the open points of earlier reviews (A-N3, A-N5, B-N3, C-N4); the publisher's PDF of P-2026-40.
4. The completion comments, the #177 checkboxes, the #143 update after closure, and the next-issue approval checkpoint.

## Limits

- No original was opened, so nothing here confirms any source figure. The replacement texts in M1 rest on the card's already reviewed statements and the briefs.
- `evidence/SOURCES.md` and most briefs were not read in full.
- I did not check again the #146-style sample of other uses, because part A covers the card and derivation only.
- All authors, raters and reviewers are Claude-family models. This is not the model-diversity check.

## Outcome

`Corrections required`

Scratch script: `/tmp/rvA_scratch/e6.py`. Reviewed worktree: `/tmp/rv177f1`.
