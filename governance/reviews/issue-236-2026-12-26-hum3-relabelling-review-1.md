# Issue #236 (AC-5): re-labelling of the HUM-3 matrices - independent review 1

- **Reviewer:** `claude-sonnet-5-6`, a clean session without the author's notes. I am a Claude-family model, and **my model was labeller A** (in separate sessions I cannot see).
- **Author:** `claude-fable-5-2`. **Labellers:** A `claude-sonnet-5-6`, B `claude-opus-5-6`.
- **Date:** 2026-12-26. **Head:** `3d19164`. **Base:** `2720f2b`. **Worktree:** `/tmp/rv236p1`, left unchanged (`git status --short` empty).
- **Outcome: Corrections required.** No verdict changes; all three parts stay `Open`.

## Start-of-work declaration
- Issue #236 (AC-5), master plan #143, role `independent-reviewer`.
- Flow under review: the #236 method pilot on HUM-3. Both evidence relationships and repository text are in scope.
- Content synchronization is assessed below. No substantive change was made. The issue and its approval were not checked on GitHub.

## What I read
- **Governance:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `CONTRIBUTING.md`, the role file and skills, `independent-review.md`, `status-model.md`, and the named sections of `hypothesis-evaluation.md`.
- **Change:** the diff (excluding the RI JSON and the generated appendix), the #236 record, the work record, the HUM-3 card, matrices and `state.toml`, and the pre-registration sections.
- **Briefs:** read to different depths, shown per row below. No original was opened.

## Commands and results
| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| RI `verify` | fresh |
| `hypothesis_register.py check` | appendix matches |
| `hypothesis_register.py status` | HUM-3: all three parts `Open` |
| `unittest discover` | 350 tests, OK |
| `repository_gate.py --base 2720f2b` | passed (work record still holds the review placeholder) |

My script over the record and matrices (`/tmp/rv236p1-scratch/c.py`) reproduced:
- agreement 47/49: 11/13, 23/23, 13/13;
- the premise kappa of 0.698 (by hand);
- the label and reason counts;
- the coherence lines: 4/4, 1/1, null 0, NI 8; 0/0, NI 23; 1/1, 1/1, NI 11;
- the gap-map counts 0/1/4/8, 0/0/0/23 and 0/1/1/11;
- the "other 92 rows" figure (90 `P-` rows and 2 `D-` rows).

The favouring/other splits (8 and 5, 11 and 12, 4 and 9) add up to the record's 23/23 and 24/26.

## Rows checked
Depth: **F** = findings and interpretation sections; **T** = the brief's HUM-3 or card table, or its repository interpretation; **G** = targeted lines only.

| Row | Part | Final label | Follows? | My label | Depth |
| --- | --- | --- | --- | --- | --- |
| P-2026-12 | premise | Consistent (neighbour, ALT-3, ALT-5) | yes | same | T |
| P-2025-11 | premise | Consistent (same) | yes | same | F |
| P-2026-04 | premise | Consistent (same) | yes | same | G |
| P-2026-16 | premise | NI no-exposure | yes | same | F |
| P-2025-03 | premise | NI no-exposure | yes | same | F |
| P-2026-31 | premise | NI no-exposure | yes | same | T |
| P-2026-32 | premise | Weakens | yes | same (resolved) | F |
| P-2026-33 | premise | Consistent (same) | yes | same | T |
| P-2026-34 | premise | NI mixed-results | yes | same | T |
| P-2026-35 | premise | NI mixed-results | **no** | **Consistent (neighbour, ALT-3, ALT-5)** | F |
| P-2026-38 | premise | NI no-exposure | yes | same | T |
| P-2026-41 | premise | NI no-exposure | yes | same | T |
| P-2026-42 | premise | NI no-exposure | yes | same | T |
| P-2025-02 | mechanism | NI no-exposure | yes | same | G |
| P-2026-37 | mechanism | NI no-exposure | yes | same | T |
| P-2026-39 | mechanism | NI no-exposure | yes | same | T |
| P-2026-40 | mechanism | NI no-measure | yes | same | T |
| P-2026-41 | mechanism | NI no-exposure | yes | same | T |
| P-2026-42 | mechanism | NI no-exposure | yes | same | T |
| P-2026-31, -32, -34, -36, -38; P-2023-03 | mechanism | NI no-exposure | yes | same | F for -32; T for -34, -36, -38; G for -31, P-2023-03 |
| P-2026-13 | remedy | Weakens | defensible, but see finding 1 | Weakens, with disclosure | F |
| P-2026-33 | remedy | Consistent (neighbour, ALT-6b) | yes | same | T |
| P-2026-37, -39, -42 | remedy | NI no-exposure | yes | same | T |
| P-2026-12, -17, -08, -31; P-2024-03, P-2026-07 | remedy | NI no-exposure | yes | same | T; G for -31 |

## My resolutions
- **P-2026-32 (premise): `Weakens`, as the matrix has it.**
  - Median turnaround, a named neighbour, fell within reviewers from 20.43 to 16.75 h (adjusted p < 0.001, §4.3). The before/after comparator is one the record names.
  - That the controls show no detected difference (−1.54 h, p 0.090) is a rival explanation, and the rule says a rival does not make a contrary result `Not informative`.
  - The developers' pull request size shows no detected change (DiD +10.5 lines, p 0.053). A non-detection is not a result in the other direction, so this is not `mixed-results`.
- **P-2026-35 (premise): `Consistent` (`neighbour, ALT-3, ALT-5`).** See finding 7.
- **P-2026-39, -41, -42 (mechanism): `no-exposure`. P-2026-40: `no-measure`.** The matrix is right.
  - The rule gives no order between codes.
  - B's order (no measure, then no exposure) is applied consistently across the matrix. `other-part` would also describe the four rows.
  - P-2026-40's code was not stated to be AI-produced (brief, HUM-3 section), so it does not measure the neighbour "understanding after AI-assisted work".

## The record's open question 1 (exposure test)
- **The rule text supports the strict reading.**
  - `Consistent` requires the exposure, and `no-exposure` is a listed code.
  - "One reading for every row" says the test applies "whatever its result".
  - "Not `Not informative` merely because a rival could explain it" concerns rivals, not an absent exposure.
- So P-2025-02 and P-2026-37 do not have to be `Weakens` now. Leaving the question to the maintainer is acceptable and is not a defect.
- One refinement (not material): in the remedy matrix the labellers' test also folds in the population (AI-assisted output) and the comparator. The pre-registration lists these separately from "Exposure or intervention", which is the remedy itself.

## Material findings

### 1. The card says P-2026-13 is what it predicts, and also counts it against the part
- **Present text**, `research/hypotheses/HUM-3/card.md` lines 282-284: "This is what the card predicts for a representation that cannot be checked against the artifact, and it is one task with no later outcome." The new paragraph and matrix say `Weakens`.
- **Evidence:**
  - The pre-registration (remedy) says that for a prose summary "the prediction is that verification moves onto the summary".
  - It also says "no durable gain sufficient to justify total effort … weakens the remedy tested".
  - The brief describes natural-language comments, with no accuracy gain and longer response times (§6).
  - Both labellers chose `Weakens`, and both named `Consistent` as the alternative (A: "`Consistent` or `mixed-results`"). The record's open questions omit this.
- **Resolution:** keep `Weakens` (the falsifier is explicit, and it is the stricter reading) and disclose the tension.
- **Fix:**
  - Replace the sentence with: "This is what the card predicts for verification of a representation that cannot be checked against the artifact; the falsifier also says that no gain weakens the remedy tested. The re-labelling of 2026-12-26 records the row as `Weakens`. It is one task with no later outcome."
  - In the *Remedy* bullet of the re-labelling paragraph, after the response times, add: "The reading is not settled: the record also predicts that with a prose representation verification moves onto it, which this result fits; both labellers named `Consistent` as an alternative. `Weakens` stands on the falsifier for the remedy tested, and the maintainer is asked."
  - Add the same question to "Open questions for the maintainer" in the record.

### 2. It is false that the brief of P-2026-13 says `Cannot distinguish`
- **Evidence:** `grep -n HUM-3 evidence/primary/2026-kaufman-llm-assertion-judgment.md` returns nothing. The record's own line 230 says "the brief states no direction for HUM-3".
- **Fix, in all four places:**
  - **`card.md` lines 572-574:** "The brief of P-2026-32 still says `Cannot distinguish` for this card, the brief of P-2026-12 still says `Supports` for the premise, and the brief of P-2026-13 states no direction for this card; the briefs are not edited here, and each is aligned at its next change."
  - **Record, limit 4 (line 25):** use the same three statements.
  - **Work record, `evidence` field:** "No brief changes; the brief of P-2026-32 still says Cannot distinguish for HUM-3, that of P-2026-12 still says Supports for the premise and that of P-2026-13 states no HUM-3 direction, which the card, the record and governance/memory.md name; each is aligned at its next change."
  - **`governance/memory.md` new entry:** "The briefs of P-2026-32 and P-2026-12 still carry the earlier directions for HUM-3; that of P-2026-13 states none."

### 3. The mechanism paragraph undercounts the rows that do not favour the part
- **Present text**, `card.md` lines 549-553: "11 of the 23 report a named neighbour moving in the predicted direction and three report one that does not (P-2025-02 and P-2026-37 against it, P-2023-03 with no difference detected)".
- **Evidence:** the record says "Other rows: 12, 12 agreed". So 12 rows do not favour the mechanism, not 3, and 11 + 3 leaves 9 rows unaccounted. Among them, P-2026-32's turnaround also moved against the prediction.
- **Fix:** "By both labellers' notes, 11 of the 23 report a named neighbour moving in the predicted direction and the other 12 were not read that way: among them, P-2025-02 and P-2026-37 report one moving against it and P-2023-03 detects no difference; the rest report no detected difference, mixed directions or a comparison that does not test the direction. None of these counts either way, because the exposure test is applied alike to every row."

### 4. Two statements about the looser remedy reading are wrong
- **Present text**, `card.md` lines 566-570: "Both labellers noted that this strict reading leaves out more unfavourable than favourable results … one labeller would label P-2026-08 and P-2026-42 `Weakens`".
- **Evidence:**
  - The record attributes that observation to B only. A listed alternative labels and made no such remark.
  - P-2026-08 had no receiver ("no receiver was given the tool: it was run retrospectively", B's table; the brief calls it a retrospective comparison). It therefore fails even the condition the card states. B's list includes it, but B's own row contradicts that.
- **Fix:** "One labeller noted that this strict reading leaves out more unfavourable than favourable results: if the remedy only had to be given to a receiver, whatever the input, that labeller would label P-2026-42 `Weakens` and P-2024-03 and P-2026-17 `Weakens` or `Not informative`; it also listed P-2026-08, where no receiver was given the tool. Which reading holds is put to the maintainer."
- In the record's open question 1, add after "P-2026-08": "(B's own row says no receiver was given the tool)".

### 5. Consistent counts are cited without what the Wording and Coherence rules require
- **Rule:** the sentence or the next gives the verdict, the against, null and not-informative counts and the blocking reasons.
- **The fixes below include finding 7.** If the maintainer rejects finding 7, use 4 and 8 instead of 5 and 7.
- **`card.md` premise *Test type* (lines 588-590).** Replace "Since the re-labelling … eight are `Not informative`." with: "Since the re-labelling of 2026-12-26 no row is `Supports`. The premise is `Open`; of 13 sources, 5 report results consistent with it, each on a neighbour and also predicted by ALT-3 and ALT-5; 1 is against it, none is null and 7 are not informative."
- **`card.md` remedy *Test type* (lines 613-614):** "Test type: none available. The remedy is `Open`; since the re-labelling of 2026-12-26 one row is consistent with it, on a neighbour and also predicted by ALT-6b, one is against it, none is null and eleven are not informative."
- **`CHANGELOG.md` second bullet:** "All three parts stay `Open`. Premise: 5 rows consistent with it (each on a neighbouring measure and also predicted by ALT-3 and ALT-5), 1 against, none null, 7 not informative. Mechanism: none consistent, against or null; all 23 not informative, because no source measures volume per receiver against the checking time available. Remedy: 1 consistent with it (on a neighbouring measure and also predicted by ALT-6b), 1 against, none null, 11 not informative."
- **`research/hypotheses/register.md`, gap-map preamble**, add: "All three parts are `Open`. The `Consistent` rows are blocked by neighbour, ALT-3 and ALT-5 (premise) and by neighbour and ALT-6b (remedy); no row is null."

### 6. Two present-tense statements in the card still give the old labels
- **Line 142** (the current handoff table, not dated history): "a `Cannot distinguish` row of the remedy matrix". Replace with "a `Not informative` (`no-exposure`) row of the remedy matrix".
- **Line 184:** "(it is `Cannot distinguish` since 2026-12-26, below)". Replace with "(it was `Cannot distinguish` from 2026-12-26 and is `Consistent` since the re-labelling, below)".

### 7. P-2026-35 should be `Consistent`, not `mixed-results`
- **Evidence:**
  - The brief (§3.1) reports median time to review rising from 3.9 to 13.5 h, a named neighbour, in the predicted direction. All pull requests are agent-authored.
  - Monthly median size is flat (ρ = +0.02, §4.1). A flat series is not a result in the other direction.
  - The matrix treats P-2026-04, with a non-significant fall in lines per pull request, and P-2026-12, with nulls under month effects, as `Consistent`.
- **Limit of the row:** the early and late episodes contrast reviewer experience over time, not AI against no AI. B named `no-exposure` for this reason, but the exposure is present and measured, so that code does not fit its definition.
- **Fix:**
  - **`matrix-premise.md`:** `| P-2026-35 | Consistent | neighbour, ALT-3, ALT-5 | Weak | aidev-agent-prs |`
  - **Coherence line:** `**Coherence —** supports: 0/0 · consistent: 5/5 · against: 1/1 · null: 0 · not informative: 7 · blocked by: ALT-3 ×5; ALT-5 ×5; neighbour ×5`
  - **`register.md` gap map:** `0 / 1 / 5 / 7`
  - **Card premise bullet:** "5 report results consistent with it" (add P-2026-35 to the list) and "7 are not informative". Keep the six `no-exposure` rows. Replace the sentence beginning "Two are not informative because" with: "One is not informative because its results point in different directions: in P-2026-34 pull requests opened per repository rose while commits and merged pull requests fell. P-2026-35 reports a longer time to review, consistent with the premise but on a neighbour and also predicted by ALT-3 and ALT-5; its compared episodes differ in reviewer experience, not in whether AI was used."
  - **Card opening of the re-labelling paragraph:** replace "the more cautious label stands until the maintainer resolves it" with "the independent review resolved them".
  - **Record:** update the final counts, the premise "Stands" cell and open question 3, and mark open questions 2 and 3 as resolved by this review. In the card's mechanism bullet, replace "until this is resolved" with "as the independent review confirmed".
  - **`CHANGELOG.md`, "Three questions" bullet, and the memory entry:** name the open questions as the exposure test and the prose-representation reading (finding 1); say the disagreements and codes were resolved in review.
  - Then rebuild the register and RI.

## Non-material points
1. **E6 record.** The rule names a file `issue-<n>-<date>-strength-rating.md` holding both tables and a `rating_compare.py` rate. The two ratings are a short section of the pilot record with no rate (they agree 2/2). Add the rate or say why there is no separate file.
2. **P-2026-32 in the card.** Add two facts. The brief says it is not stated whether the reviews analysed include reviews of agent pull requests. "Elapsed turnaround" is a neighbour listed after the results were known.
3. **P-2026-33, remedy.** The brief says selection of low-risk diffs predicts the favourable result too. It is not a rival listed for the remedy, so the `Reason` cell is right, but the new paragraph should mention it.
4. **Rule 8.** The new wording ("only when the rows and the assessment derive it") is narrower than the earlier "a verdict override does not lift this". It matches what the code already enforced, so behaviour is unchanged. Tell the maintainer, since it edits approved rule text.
5. **Sibling sub-hypotheses.** `_base_id(item) == own_id` now also rejects `ALT-6b` as a blocker in any matrix whose ID is `ALT-6`, including a part such as `(ALT-6a)`. No current matrix is affected. Note it for the ALT-6 re-labelling.
6. **Code changes otherwise.** The system-model, blockquote and sub-hypothesis changes are correct and have tests; the override change is a message only.
7. **Work record.** Apart from finding 2, the fields are consistent with the diff.

## Limits of this review
- I share a model with labeller A, and all models involved are Claude-family. This is not a model-diversity check.
- No original was opened and `claim_check.py` was **not checked** (no original text). Figures rest on the briefs.
- Rows marked G or T were not checked against the whole brief. Mechanism rows outside those listed were not checked.
- The #236 issue text, the maintainer's quoted approvals and PR checks on GitHub were not verified.
- The stated limits in the record (labellers not blind, partial model independence) are honest, apart from finding 2.

## Outcome
**Corrections required**
