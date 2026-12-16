# Issue #147 (C2 matrices): second independent review, part B (Requirements)

- Reviewer model ID: `claude-sonnet-5-5` (Sonnet 5.5). Author: `claude-fable-5-2`. The models differ, so I may review. The first-round part B reviewer was the same model family and ID, in a different session. I did not see the author's notes. I did read the author's records and the first-round reports, as the brief directed.
- Date: 2026-12-16. Reviewed head: `8a4bacc` (base `7bceea9`), read-only worktree `/tmp/rvmx2`.
- Part B hypotheses: REQ-1, REQ-2. Sources: P-2023-04, P-2024-04, P-2025-15, P-2025-16, P-2025-17, P-2025-18, P-2026-17, P-2026-18, P-2026-19, P-2026-20, P-2026-21, P-2026-22.

## Outcome: Confirmed

I found no material finding. Seven non-material findings follow. I completed the mandatory reading, with the exceptions listed under "What I read".

## What I read

**In full**
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`.
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `evidence/SOURCES.md`, paged to the last line (164).
- `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md`, lines 219–746. This covers *Judge evidence by fit and independence*, *Hypothesis verdict vocabulary*, *Direction and certainty*, *Evidence matrix*, *Source strength rubric*, *Derived verdicts*, *Mechanism, test type and system links*, *Node output for the playbook*, and the closing section.
- All twelve briefs of my part, first line to last: P-2023-04, P-2024-04, P-2025-15, P-2025-16, P-2025-17, P-2025-18, P-2026-17, P-2026-18, P-2026-19, P-2026-20, P-2026-21, P-2026-22.
- `research/hypotheses/REQ-1` and `REQ-2` (statement, matrix, state), and `nodes/REQ.md`.
- The pre-registration, the strength-rating record (both rater tables and the resolution section), and the author's "First independent review" section of the implementation record.
- The first-round part B report and the part C "notes for other parts".
- The diffs `7bceea9..8a4bacc` and `d834ff8..8a4bacc` for my files, `CHANGELOG.md`, `register.md`, `report/01_the_illusion.md`, and `governance/memory.md` line 29.

**Not read in full**
- `hypothesis-evaluation.md` lines 1–218 (*Compare explanations*, *Inventory the whole node* and others). The brief did not list them.
- The built appendix `report/appendices/mechanism-hypotheses.md`. I checked it only by `hypothesis_register.py check` and by grep of the REQ passages and the C2 summary and gap-map rows.
- The work record and the RI content. They are outside part B.
- The other parts' briefs and matrices.

## Commands and originals

**Repository checks (worktree `/tmp/rvmx2`)**
- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the appendix matches `research/hypotheses/`.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: fresh.
- Repository Gate: not run.

**E7: `python3 tools/claim_check.py <brief> --source <text>`**

SHA-256 values are for the full text file.

| Source | Quotes found / not found | Numbers found / not found | SHA-256 of text |
|---|---|---|---|
| P-2023-04 | 11 / 0 | 19 / 5 | cc1d7ac1c3ce1002e60e44cbd109ad1e56c1b86f74d45b2075034e3eb7d9489a |
| P-2024-04 | 11 / 1 | 43 / 0 | e19ad8465eaac143422c822f7114fe621d76e9fc8850d74068578f0a96fe53fe |
| P-2025-15 | 13 / 0 | 49 / 1 | b4214bea3297b72ef78402e70e7ea5946a05c45e58d82ef24d55c0a623e9570a |
| P-2025-16 | 11 / 0 | 66 / 0 | 40394505ca09b9df6ddbf47c3831d7a031a43dea32c68b53a9aa84ef2d05096e |
| P-2025-17 | 39 / 0 | 51 / 0 | ce0a4c48087c343e3ff6dd121a96249c795601207af8abd56a72ee40152f7e86 |
| P-2025-18 | 39 / 0 | 18 / 0 | 0a0b1d5e1cf2c7740baf3db4d8165ae56ff889d747aa216a2752cc0e45cd7b3a |
| P-2026-17 | 11 / 0 | 33 / 0 | 17902b374c34d465362b40fca56429a473149eb755e6e156ac2394a1e8c899a8 |
| P-2026-18 | 3 / 0 | 46 / 0 | 5a3c45a2175505da7e9d75d3291c810e772528cabbe500da7f2cedc92550bb12 |
| P-2026-19 | 8 / 0 | 59 / 0 | cfaa493ab235bf0e733514dad821a2ad701a99d1b433f2e74e619dfbbc18f480 |
| P-2026-20 | 39 / 1 | 53 / 1 | b68625abc7a0ecef351eca3aa2b98797fd5c3d21d9e4aeca912047c57641c91c |
| P-2026-21 | 22 / 0 | 75 / 0 | 2e744f2260bf415d45834b0c8557a8193ee64d2b0e1a3dd4384311dd5e5c1030 |
| P-2026-22 | 20 / 0 | 46 / 0 | 3c1d4deeb69d1f4a6e9b480ac463736d8ae2cca39872dca1fb0d016009f3047d |

Originals: the plain-text copies listed in `/tmp/rvfvsrc/texts/text-paths.txt` (`/tmp/src/<id>/flow.txt`). I did not open the four PDFs in `/tmp/rvfvsrc/`.

**By-hand resolution of the not-found items**
- P-2024-04 quote ("the first draft of the human SRS is the best document overall, the CodeLlama SRS often comes close…") is present in the original. Figure text is interleaved in the extraction, which defeats the tool. I checked the extraction directly.
- P-2026-20 quote ("Checks such as scheduled agent reviews or end-to-end tests in continuous integration can show…") is present, with "end-toend" hyphenation. The number "02" is the tail of "P-2026-02" in the brief.
- P-2025-15: the original prints p = 1.18E-06 and 1.30E-08, so "p < 0.001" is a correct rounding.
- P-2023-04: the five numbers are Figure 3 cell values. I rendered page 4 of the PDF. The Q5 feasibility row (5.68 / 5.80) is legible at my resolution. I did not separately re-read the other four cells. None of these five numbers enters the matrix, the node text or the report.

**Numbers recomputed by script**
- P-2026-19 numbers used by the node text. All match the original text:
  - 21.54, 19.67, 11.38;
  - IRR 0.48 [0.24, 0.93] with Holm p = 0.205;
  - IRR 0.95 [0.50, 1.82];
  - F(2, 69) = 26.77;
  - regressions 4/24 against 2/24, OR 2.22 [0.39, 17.35];
  - calibration +22.78 and +22.73.
- Cross-check of the "unexplained gap" between the two RQ1 analyses:
  - from F = 26.77 and n = 24, within-group SD = 5.12;
  - normal-approximation interval for the ratio 0.528 is [0.43, 0.65], against the printed [0.24, 0.93] for the adjusted IRR of 0.48;
  - reductions of 47.2% and 8.7% match.
- Pasquale: 3/19 = 15.79%, 3/13 = 23.08%, 4/20 = 20%, 4/14 = 28.57%. These match the printed rates.
- Tufano: 336.7 / 243.9 = 1.38; the difference 63.2 − 53.4 = 9.8 points.
- Hill: 24,298 / 88,052 = 27.6%; (11,348 + 7,252 + 5,112) / 24,298 = 97.6%, which the paper rounds to 97.5%.

**E6 record**
- I parsed both rater tables (40 pairs each) and the REQ matrices.
- All 18 REQ pairs are present in both tables. The matrices carry `Weak` for every row.
- The only disagreement is P-2026-19 against REQ-1 (A `Moderate`, B `Weak`). The matrix carries `Weak`. The record's "Resolution of the disagreement" section records the first reviewer's choice.

## First-round findings of part B: status

| First-round finding | Status |
|---|---|
| F1 (material): P-2026-19 `Supports` on REQ-2 | Resolved. The row is `Cannot distinguish`, REQ-2 is `Open`, the assessment line is `direction: Open · certainty: Not assessed · derived: yes`, and the pre-registration line is dropped. The summary row is `Open … Not assessed | — | — | 0`. The gap-map row is 0 / 0 / 7. The function row is `Open`. The intervention-candidate grades say "Proposed (REQ-2 is Open; …)". The report sentence and CHANGELOG follow. The brief is the one remaining loose end (finding 1 below). |
| F2: record the E6 resolution | Resolved. The rating record and the node sentence ("resolved it as `Weak`") carry it. |
| F3: hedged wording for the REQ-1 link | Resolved. The node text, system-model row, CHANGELOG, function row and method-field test type use "consistent with" and name the hidden-test and over-estimation observations. |
| F4: Pasquale counts | Resolved in the node text. See finding 5 for a residual point. |
| F5: ALT-1 sentence | Resolved. It now reads "all four". See finding 3 for a residual point. |
| F6: "measures" | Resolved. |
| F7: significance wording | Resolved. |
| F8: pre-registration silent on hidden-test failures for REQ-1 | Recorded in the rating record. The pre-registration is not edited. This is right. |

## Substantive checks

**1. Rows and directions**

REQ-1 (11 rows, 1 `Supports`, 10 `Cannot distinguish`):
- P-2026-19 `Supports` is sound.
  - The card's context includes requirements "left implicit in prompts". G1 (no written specification, LLM codes) realises that exposure.
  - Hidden tests written by the authors identify the mistaken assumptions independently of the participants.
  - The outcome (semantic errors in the implementation of an assigned task, plus over-estimated correctness) is the first half of the propagation mechanism.
  - The node text discloses the limits: the LLM is always present, there is no stakeholder, no rework and no delivery setting, and the tasks were designed with ambiguities.
- The part C reviewer asked the REQ reviewer to check the asymmetry between P-2026-19 as `Supports` and the DES-1 neighbour rows entered as `Cannot distinguish`. I find no asymmetry that needs a change.
  - For REQ-1 the pre-registration's direct outcome is "semantic errors … in the implementation and generated tests per assigned change". Its neighbour list is silent on hidden-test failures.
  - The DES-1 rows (later-commit bug-fix classification and dependency-rule violations) are listed neighbours there.
  - For REQ-2 the same source is now `Cannot distinguish`, for the reason in item (a) below.
- The ten `Cannot distinguish` rows follow each brief's `Context` bearing, and I find each defensible.
  - Pasquale: the drafts were never used downstream, and the rejection difference is zero or one story.
  - Broccia: the LLM assists inspection, not drafting, and the intervals overlap.
  - Li: both sides are reported and no propagation is measured.
  - Hill: specification presence is a marker of task complexity.
  - The six rating-only or practice-only sources observe nothing after the draft.
- Omitted sources: none.
  - Only these twelve briefs name REQ-1 or REQ-2.
  - A keyword search for requirements, acceptance criteria and specification across all other `Verified` briefs found only P-2026-13, where "specifications" means LLM-generated assertions (REV and TST), and P-2026-25, where it means analysis specifications.

REQ-2 (7 rows, all `Cannot distinguish`):
- (a) Duty (a), P-2026-19 as `Cannot distinguish`, is sound.
  - The pre-registered exposure is "examples or oracles grounded independently of the implementer's and the model's own reading". The comparator is actual baseline checking, "not an intentionally unchecked implementation".
  - Onagh's obligations are the participant's own, no stakeholder could be asked, effort is unreported, and the comparator G1 is exactly the unchecked baseline.
  - The same test gives `Cannot distinguish` for Hill (ticket reference) and Tufano (the agent's own contract), so the three are now treated alike.
  - The verdict stays `Open` under E1.
  - Even a `Weakens` for Hill would not change it, because Hill is `Weak` and E1 counts contrary rows only at `Moderate` or above.
- Hill and Tufano are rightly not `Weakens` or `Supports`.
- The other four rows are in the matrix. The briefs give `Context` for them.
- No omission.

Independence families: all REQ rows carry distinct labels, which is sound.
- There is one `Supports` family.
- `cmu-vasilescu-group` for P-2026-20 is only a label here.
- P-2026-20 cites an earlier version of Hill only as a reference.
- Ulloa shares one author with P-2025-12, but P-2025-12 is not in the REQ matrices.

**2. Strength.** I re-derived every row from the rubric and E3.
- Fifteen rows are descriptive or survey designs without a comparison, so rule 3 gives `Weak`.
- Hill is observational with three or more major concerns: `Weak`.
- Broccia and Tufano are quasi-experimental with two major concerns each, so neither rule 1 nor rule 2 applies: `Weak`.
- P-2026-19 is randomised with one major concern (measurement validity). It cannot be `Strong`. For REQ-1 `Moderate` would need direct fit, but the exposure is specification level with the LLM always present, there is no actual-practice comparator, and the outcome is a lab task. The fit is indirect, so `Weak`.
  - This agrees with the first reviewer's resolution. I did not adopt rater B's count of the unstated conflict-of-interest item as a second major concern. The brief marks it `No concern`, and the choice does not depend on it.
- The E3 questions on P-2026-18 and P-2025-17 do not change any value, because both are `Weak` by derivation.
- The matrix carries the agreed or resolved values for all 18 pairs (E6).
- The change of the P-2026-19 / REQ-2 direction needs no new rating. The row was new in this change, and both raters rated the pair without being given a direction.

**3. Assessment lines and verdicts (E1, E2, E5)**
- REQ-1: start `High` (randomised), downgrades `indirectness` (two levels) and `imprecision` (one level), certainty `Very low`.
  - Three levels from two reasons lies within the validator's bounds.
  - `triangulated: no` is correct: one family and no E4 line needed at `Provisional support`.
  - The pre-registration line is `retrospective`, post hoc none, which matches the record for these hypotheses.
  - One `Supports` row and no material contrary row derive `Provisional support`.
- REQ-2: no `Supports` row and no material contrary row derive `Open`, with the "Not assessed" form. No pre-registration line is required.

**4. Node text.** I checked every figure and claim against the briefs and the originals. All are accurate.
- The sentences the corrections added: the F(2, 69) and p < 0.001 claim, the "unadjusted significant, adjusted not after correction" wording, the 4 of 24 against 2 of 24 regressions, and the new REQ-2 bullets.
- The roll-ups "ten further rows" and "all seven rows" are correct.
- Wording is calibrated for `Very low` and `Open`: "consistent with", "bears on", "nearest evidence".
  - The E8 verbs appear only negated ("does not establish").
  - The validator passes.
- Verdicts by function, detection metrics (all required fields present, framed as "measure this to find out") and intervention candidates (all `Proposed`) are consistent with the verdicts. No intervention is graded above its evidence.

**5. Register.** The C2 summary and gap-map rows for REQ-1 and REQ-2 match the matrices: 1 / 0 / 10 and 0 / 0 / 7, supporting families 1 and 0, and the verdict, certainty and downgrade cells. `hypothesis_register.py check` passes.

**(b) E6 on P-2026-19 / REQ-1.** The record and the matrix both carry `Weak`.

**(c) Report sentence, `report/01_the_illusion.md` line 217 (Evidence boundary).**
- The changed clause reads: "REQ-1 carries **Provisional support** at `Very low` certainty … for one narrow part observed in one controlled task, and REQ-2 remains **Open**; both remain untested in delivery settings."
- It is accurate and calibrated. It matches the card and the rows. It makes no stronger claim than `Very low` allows. It keeps the denial of incidence and of a measured benefit of independent acceptance checks. The anchor link is unchanged.
- No other file I searched (README, protocols, other report chapters, appendix cards outside the REQ block) repeats a REQ-2 verdict.

## Findings (all non-material)

**1. Non-material. The `Verified` P-2026-19 brief and the P-2026-18 brief still describe the superseded reading, with no dated note.**
- Location: `evidence/primary/2026-onagh-specification-explicitness.md`, line 176, the REQ-2 row in "Hypothesis cards this source bears on": "Supports (partial; indirect; weak)… which is why this is entered as support where P-2026-18 is `Context`". Also the same brief's "Repository locations using the source" (lines 243–247).
- Related: `evidence/primary/2026-tufano-spec-driven-test-generation.md`, line 154, "compare P-2026-19, where a person writes the specification".
- Problem: the register now enters REQ-2 as `Cannot distinguish` for P-2026-19, and says why in the node text. A reader who starts from the brief finds the opposite.
- The author left this for the next Flow C. The part C corrections handled the same kind of gap (8c) with a dated note in the briefs' *Repository locations*, and the register is a non-resetting `Current use` path.
- Fix: add one dated bullet to the P-2026-19 brief's *Repository locations*: "2026-12-16 (#147 C2 matrices): the register enters this source for REQ-2 as `Cannot distinguish` (obligations are self-written, not independently grounded), following the independent review of 2026-12-16; the REQ-2 row above records the brief's earlier partial-support reading." Add a similar half-sentence to the P-2026-18 brief's *Repository locations*. No state or `Current use` change.

**2. Non-material. The REQ-2 test type is `Straw in the wind` although no row bears on the remedy.**
- Location: `nodes/REQ.md` line 130 (the REQ-2 method field), the REQ-2 rows of the C2 summary of findings (`register.md` line 932) and the C2 gap map (`register.md` line 947), and the sentence at `register.md` lines 952–953.
- Problem: the playbook asks for "the strongest test the registered evidence can give". After the F1 correction every REQ-2 row is `Cannot distinguish`. The node text itself says "the independently grounded practice itself has no test". INT-2 and DES-2 are `None available` for the parallel reason.
- Fix: either set the REQ-2 test type to `None available` in all three places and in the sentence at `register.md` 952–953 (so INT-2, REQ-2 and DES-2 have no available test), or keep `Straw in the wind` and add to the node line "for a weaker self-written form only; none for the remedy as specified". The pre-registration expected a straw from a controlled task, so the author may prefer the second form.

**3. Non-material. The ALT-1 sentence still ranks Salgado Neto alone as "very weak".**
- Location: `nodes/REQ.md` lines 57–59: "all four give some weak support to ALT-1 … (Salgado Neto et al. very weakly, for the documentation step only)".
- Problem: the P-2023-04 brief also enters ALT-1 as "Supports (very weak; text quality only)".
- Fix: "(Ronanki et al. and Salgado Neto et al. very weakly, for text quality and the documentation step only)".

**4. Non-material. The register's "what would change it" and the card's falsifier could be misread against the Onagh contrast.**
- Location: `register.md` line 931 (REQ-1 summary row, last cell): "lower rework with assisted specifications would weaken it"; `REQ-1/statement.md`.
- Problem: Onagh's G3 against G1 is itself "fewer failures with clearer specifications". A reader could take that as the falsifier met.
- The correct reading is that the falsifier concerns AI-assisted drafting, while Onagh's templates are participant-written. The node text does not say so.
- Fix: add one sentence to the REQ-1 paragraph of `nodes/REQ.md`: "The card's falsifier concerns clearer specifications drafted with AI assistance; Onagh and Nayebi's templates were written by the participants, so their contrast neither meets nor tests it."

**5. Non-material. The Pasquale story counts are derived, not printed.**
- Location: `nodes/REQ.md` lines 50–51: "(3 of 19 stories against 3 of 13, 4 of 20 and 4 of 14)".
- Problem: the paper prints rejection rates (15.79%, 23.08%, 20%, 28.57%) and the story counts of Table I. The brief derives the "x of y" counts from them. They agree by arithmetic, but they are not printed as counts.
- Fix: "(rates of 15.79% against 23.08%, 20% and 28.57%, which correspond to 3 of 19 stories against 3 of 13, 4 of 20 and 4 of 14)".

**6. Non-material, residual. The Pasquale brief still says the rejection rates "differ by one or two stories".**
- Location: `evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md` lines 146–147, and the ALT-1 row (line 161).
- Problem: the raw counts differ by zero or one story. "One or two" holds only after rescaling to 19 stories. The node text no longer uses the phrase.
- Fix: align it in the brief's next change.

**7. Non-material, record only. Model diversity.**
- The author, the two raters and all reviewers are Claude-family models, as the rating record already states. The once-per-cluster check by a human or a non-Claude model (`governance/independent-review.md`) is not provided.
- The maintainer decides before merge whether the verdicts merge without it. This does not hold back `Confirmed` for my part.

## Checks that passed (no finding)

- The REQ-1 and REQ-2 verdicts follow the rows under E1. Neither needs an override.
- The system-model row Requirements → Code is hedged and names REQ-1, `Provisional support`.
- The C2 summary and gap-map counts and test types for REQ-1 match, apart from finding 2.
- The detection-metric and intervention tables carry every required field.
- The work-record and RI surfaces were outside my part. RI verify reports "fresh".

**Outcome: Confirmed**

This applies to part B only, for the reasons above. It does not verify or confirm any source, and it does not stand in for the model-diversity check.

Files relevant to this review (absolute paths):
- `/tmp/rvmx2/research/hypotheses/REQ-1/matrix-main.md`
- `/tmp/rvmx2/research/hypotheses/REQ-2/matrix-main.md`
- `/tmp/rvmx2/research/hypotheses/nodes/REQ.md`
- `/tmp/rvmx2/research/hypotheses/register.md`
- `/tmp/rvmx2/report/01_the_illusion.md`
- `/tmp/rvmx2/CHANGELOG.md`
- `/tmp/rvmx2/governance/reviews/issue-147-2026-12-16-strength-rating.md`
- `/tmp/rvmx2/governance/reviews/issue-147-2026-12-16-c2-preregistration.md`
- `/tmp/rvmx2/evidence/primary/2026-onagh-specification-explicitness.md`
- `/tmp/rvmx2/evidence/primary/2026-tufano-spec-driven-test-generation.md`
- `/tmp/rvmx2/evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md`
