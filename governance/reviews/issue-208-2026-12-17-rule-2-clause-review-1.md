# Issue #208 (rule 2 clause and HUM-3 card wording): independent review

- **Reviewer model ID:** claude-sonnet-5-5. The author is claude-fable-5-2, so I am not the author. I am the same model as the fourth and fifth reviewers of PR #207, but in a different session with no memory of them. I did not see the author's notes. This report carries no user authority.
- **Date:** 2026-12-17.
- **Reviewed head:** 5802926 (branch `issue-177-hum3-wording`). **Base:** `main` 8fee793. Worktree `/tmp/rv208h`, read-only.
- **Start-of-work declaration:**
  - Role: independent-reviewer, role-scoped reading.
  - Active issue: #208 (rule sentence); the card wording belongs to #177.
  - Flow: governance change to the source strength rubric, plus wording corrections to the HUM-3 card. No source state change.
  - Files in scope: `governance/hypothesis-evaluation.md`, `research/hypotheses/HUM-3/card.md` and its built register, `CHANGELOG.md`, `governance/memory.md`, the implementation record and the work record.
  - Source IDs touched for check 4: P-2026-13, P-2026-14, P-2026-12, P-2026-01, P-2026-08.
  - Evidence review and integration audit: not required, because no source or `Current use` changes.
  - Content synchronization assessment: required, and I checked the work record's surfaces.
  - Independent reviewer available: yes (this session).
  - Substantive-change discussion: triggered, because the rubric changes. I checked the approval, but I cannot see it.

## Outcome: Corrections required

I found one material finding (finding 1) and five non-material ones (findings 2 to 6). I checked the approval claim only against the author's statement of the decision card, which I cannot see. That statement is unverified (see check 2).

## What I read in full, first line to last

- `AGENTS.md` (511 lines, first), `DOCTRINE.md` (210), `GLOSSARY.md` (379), `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, and `governance/independent-review.md` (96).
- `.claude/skills/validator-pitfalls/SKILL.md`, as supplied in the task.
- `governance/hypothesis-evaluation.md` lines 454–711: the whole *Source strength rubric* and *Derived verdicts* sections, each to the next `## ` heading. I did not read the rest of the file.
- The whole delta, from `git diff 8fee793 5802926`:
  - `CHANGELOG.md`, `governance/memory.md`, `governance/hypothesis-evaluation.md`.
  - `research/hypotheses/HUM-3/card.md`.
  - The diff of the built register `report/appendices/mechanism-hypotheses.md`.
  - The implementation record `governance/reviews/issue-208-2026-12-17-rule-2-clause-implementation.md` (31 lines).
  - The work record `governance/work-records/2026-12-17-issue-208-rule-2-clause.toml` (23 lines).
  - I did not read the regenerated `governance/repository-intelligence/` files, except that `verify` passes.
- The whole `research/hypotheses/HUM-3/card.md` (359 lines).
- The whole fourth-review report (198 lines) and the whole fifth-review report (257 lines).
- `research/hypotheses/nodes/REV.md` from line 330 (before the REV-2 tested-aids part at line 342) to its end at line 453. I also read lines 165–262 and 290–330, and part of `nodes/COD.md` (lines 255–300), for the derivations.
- The `## Source strength` sections of the P-2026-13 brief (`evidence/primary/2026-kaufman-llm-assertion-judgment.md`) and the P-2026-14 brief (`evidence/primary/2026-balepur-agent-comprehension.md`), both whole.
- For check 4 I also read the `## Source strength` sections of P-2026-12 and P-2026-08. The P-2026-01 brief has no such section.
- I read all 18 `research/hypotheses/**/matrix-*.md` tables and assessment lines.
- Not read: `governance/reviews/issue-177-2026-12-17-hum3-strength-rating.md`. I did not need it, because the fourth and fifth reports quote its tables and I checked their statements against the card instead.
- Not opened: any original source. E7 (`tools/claim_check.py`) is **not checked**, because this change alters no brief's quotes or numbers and I opened no original.
- I read no mandatory item in part.

## Commands run

In `/tmp/rv208h`:

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/hypothesis_register.py check`: the appendix matches `research/hypotheses/`.
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 8fee793 --head HEAD`: "Repository Gate passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "context is fresh".
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- `python3 -I -c` TOML parse of the work record: parses, with keys `record_version, title, primary_flow, human_decision, independent_review, changelog, synchronization`.
- Whitespace-normalised substring test of the task's quoted sentence against `governance/hypothesis-evaluation.md` at 5802926: **True**. The string "except direct fit" is absent, so the text is the fourth review's, not the fifth's.
- `grep -E '\| *(Moderate|Strong) *\|' research/hypotheses/*/matrix-*.md`, plus a read of every matrix header, for check 4.
- `git log -S` on the REV-2 tested-aids row, to date the Kaufman `Moderate`.
- `grep` for leftover "until it is resolved", "rated blind three times" and "every brief had" outside `governance/reviews/` and the generated files. No stale text remains, apart from the filed reports quoting it.

## Check 1: the rule sentence and its approval sentence

- **Word for word.** The added sentence matches the text the author says the card quoted: the fourth review's proposal, "except fit", with no difference.
- **Contradictions.** I found none.
  - Rule 1 requires design, no major concern, reported uncertainty and direct fit. The sentence holds all of them fixed except fit.
  - The existing sentence "such a source derives at most `Moderate`" stays true.
  - A p-value-only comparison with direct fit still derives `Moderate` under the first clause of rule 2.
  - With indirect fit it falls to rule 3, whose wording ("any other source that measures only a neighbouring outcome") agrees.
  - The only other clause of rule 2 is grey literature, so "unless another clause of rule 2 applies" is accurate and not empty.
- **Scope of the approval.** The approval sentence ("the sentence on derivation rule 2 ... 'Add the stricter sentence', #208") claims no more than the author states the card covered.
  - The card question named a randomised study. The sentence also covers quasi-experimental designs, because "would be `Strong`" includes them.
  - The author says the sentence was quoted in full on the card, so this is covered. It is not a finding.
- **Placement.** The new sentence sits between the precision rule and that rule's own approval sentence, which says "The maintainer approved **this rule** ... ('Approve all four')". That is non-material finding 2.

## Check 2: AGENTS.md rule on playbook changes

- *Governance change procedure*, last paragraph, and constitution principles 6, 7 and 12 apply, because the sentence changes how a verdict-feeding strength is derived.
- The approval sentence is **recorded** in the rubric and in the implementation record. The work record's `human_decision` quotes the card.
- It is **explicit** according to the author's statement.
- It is **prior** according to the author's statement only. The card, its date and the chosen option appear nowhere in the repository except in text the author wrote. I cannot verify any of it, so it is the author's unverified statement. The maintainer's merge decision remains the check.
- The recorded consequence on the card ("nothing needs re-rating") was wrong for at least one row (check 4). The implementation record and work record disclose this, and they say the maintainer is told with the PR.
  - That is the right handling. See non-material finding 4 on keeping it visible, since the approval rested partly on that reason.
- Nothing else in the delta is a rule change.
  - The card edits apply reviewer-supplied wording and do not change a verdict, row or certainty.
  - The CHANGELOG and memory lines are records.
- I found no other obligation, gate, status or transition changed.

## Check 3: HUM-3 card changes

I compared each changed sentence with the reviewers' texts.

- **First sentence of the premise rating paragraph.**
  - It reads "Strength was rated blind in three runs on 2026-12-17 (E6); the reports of the first were lost, so two runs are filed. In the rating of record, made after each of the 13 briefs rated had a source strength checklist (#208), both".
  - This is the fifth review's finding 1 and 3 replacement, word for word, and it is accurate against those findings.
- **Resolution paragraph.**
  - The text is the fourth review's suggested text (its lines 157–159), word for word, plus the added "(fourth review, repeated as the fifth)".
  - "Repeated as the fifth" is accurate. The fifth review chose `Weak` by the same reasoning, wrote its resolution before reading the fourth, and reached the same value. Both are in the `governance/reviews/` directory.
- **Agreement with the rubric.** The paragraph agrees with the rubric as it now stands.
  - It says the comprehension result "does not meet the reported-uncertainty condition of the first derivation rule", which matches the Precision bullet.
  - It says "the second clause of the second rule does not apply", which is what the new sentence states.
  - It does not mention that the rubric now says so. That is acceptable, because the paragraph records a dated resolution, not the current rule.
- The built register shows the same two changes, and `hypothesis_register.py check` passes.
- Other surfaces:
  - CHANGELOG and memory now say "each of the 13 briefs rated", and that the difference "was resolved at `Weak` by independent review". Both agree with the card.
  - A blank line is restored before the `#208` heading.

## Check 4: the REV-2 tested-aids row, and every `Moderate` or `Strong` row

**The record's statement about P-2026-13 (REV-2 tested aids).** Verified, except for how it describes the cause (finding 1).

- The matrix `research/hypotheses/REV-2/matrix-tested-ai-review-aids.md` has P-2026-13 `Weakens` / `Moderate`.
- `nodes/REV.md` lines 387 and 391–393 derive it as "Moderate (no major concern, reported uncertainty, indirect fit)", and say "(a design that would be `Strong`, with indirect fit)".
- The brief's checklist says the design is quasi-experimental with no major concerns. It marks precision as `Minor concern`: "a p-value and odds ratio ... but no interval in the brief".
- Under the new sentence and the earlier precision rule, that row would derive `Weak`.
- The part's verdict stays `Open`. If the row became `Weak`, the part would have no material contrary row, which also derives `Open`. The assessment line's graded form (`certainty: Very low · start: Moderate`) would then change to the `Not assessed` form.

**All `Moderate` or `Strong` rows.** There are no `Strong` rows. There are six `Moderate` rows. Every other row in the 18 matrices is `Weak`.

| # | Matrix | Row | Direction | Would the new sentence change the derivation? | Basis |
| --- | --- | --- | --- | --- | --- |
| 1 | COD-1 (activity versus delivery output) | P-2026-01 `Moderate` | Supports | **No** | `nodes/COD.md` line 268: "Observational with controls ... Direct ... Moderate (one major concern)". This is the first clause of rule 2 (direct fit), not the clause the sentence governs. |
| 2 | COD-1 (correct accepted useful change) | P-2026-01 `Moderate` | Supports | **No** | Same design, observational with controls, so the "would be `Strong`" clause cannot apply. I did not find a per-row derivation text for this matrix. The P-2026-01 brief has no `## Source strength` section, so the row is unrated under the checklist rule. That is a separate matter from this sentence. |
| 3 | REV-1 (review-process component) | P-2026-12 `Moderate` | Supports | **No, on the evidence available** | The outcome is per-PR elapsed time, which is direct. The brief marks the Table I and IV uncertainty as significance stars with standard errors not printed, so rule 1 already caps it at `Moderate`. No per-row derivation is recorded in the node. If fit were treated as indirect, it would become `Weak`. |
| 4 | REV-1 (demand/capacity mechanism) | P-2026-12 `Moderate` | Cannot distinguish | **Possibly** | No per-row derivation is recorded. The brief says the review-load and review-share series are descriptive, with two major concerns. The HUM-3 raters gave the same source `Weak` for its mechanism. If `Moderate` came from "would be `Strong`, indirect fit" with the star-only uncertainty of Tables I and IV, the sentence changes it to `Weak`. It is `Cannot distinguish`, so it does not enter any verdict. |
| 5 | REV-2 (specified combination) | P-2026-08 `Moderate` | Weakens | **No** | The brief's design is descriptive and it has a major precision concern, so the clause cannot apply. The row is inconsistent with the same source being `Weak` in the tested-aids matrix, and inconsistent with the brief's own checklist. That inconsistency exists independently of this sentence. |
| 6 | REV-2 (tested AI review aids) | P-2026-13 `Moderate` | Weakens | **Yes** | See the first paragraph above. |

**"At least one row".** The wording in the CHANGELOG and the implementation record is accurate and not misleading as a count. The author says the other matrices were not checked, and the records say older matrices are not rated again here.

- Rows 3, 4 and 5 are not named. Row 4 may also change.
- The disclosure is adequate for the rule change (non-material finding 3).
- The wording of the cause is not accurate (finding 1).

## Check 5: CHANGELOG, memory and work record

- **Entries.**
  - The #208 CHANGELOG entry and the memory line are accurate on the following points:
    - the sentence's content;
    - that the maintainer approved it (the author's statement);
    - "No HUM-3 strength changes";
    - that older matrices are not rated again here.
  - They are inaccurate on the cause of the P-2026-13 difference (finding 1).
- **Memory.** It is 44 lines, within the 120-line limit.
- **Work record.**
  - It parses.
  - Its `changelog` and `synchronization` statements are accurate.
  - `non_applicable` reasons hold. I found no restatement of the clause in `.claude/` or `governance/templates.md`.
  - `independent_review = "Review unavailable"` is set after this review and is not a finding.
- **Gate and generated files.** The Gate, validator, evidence-state check, register check, RI `verify` and the unit tests all pass.

## Findings

**1. Material. CHANGELOG, memory and implementation record misstate why the P-2026-13 row differs.**

- Locations:
  - `CHANGELOG.md`, #208 entry: "was derived on the other reading of this clause and is due for a new blind rating".
  - `governance/memory.md`, new Evidence line: "was derived on the other reading and is due for a new blind rating".
  - `governance/reviews/issue-208-2026-12-17-rule-2-clause-implementation.md`, section "What this change does not do", first bullet: "derived on 2026-12-15 as ...".
- Problem:
  - The node text (`nodes/REV.md` line 387) records the derivation as "no major concern, **reported uncertainty**, indirect fit". It treated the p-values and odds ratios as reported uncertainty.
  - That is the strict reading of the clause, combined with a counting of p-value and odds ratio as reported uncertainty that the 2026-12-17 precision rule now rules out.
  - So the row was not derived "on the other reading of this clause". It was derived before the precision rule.
  - A reader is told the row follows from a clause ambiguity. It follows from the precision rule, and from this sentence only together with it.
  - The date is also off: the node says the strength was derived on 2026-12-12, and the 2026-12-15 re-derivation kept it.
- Exact fixes (full replacement text):
  - CHANGELOG: replace "at least one row (Kaufman et al., P-2026-13, REV-2 tested AI review aids, `Moderate`) was derived on the other reading of this clause and is due for a new blind rating." with "at least one row (Kaufman et al., P-2026-13, REV-2 tested AI review aids, `Moderate`) was derived on 2026-12-12 with a p-value and odds ratio counted as reported uncertainty, before the precision rule of 2026-12-17; under that rule and this sentence it would derive `Weak`, and it is due for a new blind rating."
  - memory.md: replace "the REV-2 tested-aids row for P-2026-13 (`Moderate`) was derived on the other reading and is due for a new blind rating." with "the REV-2 tested-aids row for P-2026-13 (`Moderate`) was derived on 2026-12-12 with a p-value and odds ratio counted as reported uncertainty, before the 2026-12-17 precision rule; under that rule and the new sentence it would derive `Weak`, and it is due for a new blind rating."
  - Implementation record: replace "derived on 2026-12-15 as \"a design that would be `Strong`, with indirect fit\" (`research/hypotheses/nodes/REV.md`)" with "derived on 2026-12-12 (kept at the 2026-12-15 re-derivation) as \"a design that would be `Strong`, with indirect fit\", with the node's table recording \"reported uncertainty\" from \"odds ratios and p-values reported\" (`research/hypotheses/nodes/REV.md`)".
  - Then rebuild RI (`build`, `verify`).

**2. Non-material. The new rule sentence separates the precision rule from its approval record, so "this rule" can read as the new sentence.**

- Location: `governance/hypothesis-evaluation.md`, the *Precision* bullet. The new sentence comes before "The maintainer approved this rule on a decision card ... (\"Approve all four\", #208)".
- Problem: "this rule" now follows the new sentence. A reader may take the "Approve all four" card to cover it. The last sentence of the bullet corrects this, but only at the end.
- Exact fix: move the new sentence to the end of the bullet. The bullet then reads "...A test statistic or p-value without an interval or standard error is `Minor concern`. A result with no measure of uncertainty is `Major concern`. For derivation rule 1, a result with an interval or standard error has reported uncertainty; a result with a test statistic or p-value alone does not, and such a source derives at most `Moderate`. The maintainer approved this rule on a decision card on 2026-12-17 (\"Approve all four\", #208), and \"test statistic\" beside \"p-value\" on the card \"Approve all four details\". The sentence \"its width decides between `No concern` and a concern\" restates the base rubric item 5 and is not part of that approval. In derivation rule 2, 'a design that would be `Strong` but with indirect fit' means a result that meets every condition of rule 1 except fit, including reported uncertainty; a result with a test statistic or p-value alone and indirect fit does not match that clause and derives `Weak` unless another clause of rule 2 applies. The maintainer approved this sentence on a decision card on 2026-12-17 (\"Add the stricter sentence\", #208).". Then rebuild RI.

**3. Non-material. The "not rated again here" disclosure names only one row.**

- Location: the implementation record, "What this change does not do".
- Problem: it names only the P-2026-13 row. Row 4 of the table (REV-1 demand/capacity, P-2026-12 `Moderate`) may also change, and rows 2 and 5 sit on briefs with no checklist or an inconsistent `Moderate`.
- Exact fix: add to the second bullet: "I list here the other `Moderate` rows in the 18 matrices: P-2026-01 in both COD-1 matrices and P-2026-12 in both REV-1 matrices, and P-2026-08 in the REV-2 specified-combination matrix. The new sentence does not change P-2026-01 or P-2026-08. It would change the P-2026-12 demand/capacity row (`Cannot distinguish`, no effect on a verdict) only if that row was derived as a design that would be `Strong` with indirect fit; the node does not record its derivation."

**4. Non-material. The approval rested partly on a wrong reason, and only the PR discloses it.**

- Location: the implementation record, the work record's `human_decision`, and the PR.
- Problem: the card said "nothing needs re-rating". That was wrong for row 6, and the author did not check the other matrices before posting.
- Exact fix: state in the PR body, as the first line of the decision section, "The decision card said nothing needs re-rating. The REV-2 tested-aids row for P-2026-13 would derive `Weak`. Please confirm the approval of the sentence stands." No file change is needed.

**5. Non-material. The REV-2 matrices disagree with each other on the same two sources.**

- Locations: `research/hypotheses/REV-2/matrix-tested-ai-review-aids.md` (P-2026-08 `Weak`, P-2026-13 `Moderate`) and `matrix-specified-combination.md` (P-2026-08 `Moderate`, P-2026-13 `Weak`).
- Problem: the same sources carry opposite strengths in two matrices of one hypothesis. This is not caused by this PR, but a new blind rating should treat both matrices.
- Exact fix: none in this PR. Add to the memory line "Open": "... and P-2026-08 and P-2026-13 carry opposite strengths in the two REV-2 matrices."

**6. Non-material, an observation. The work record's `primary_flow` calls the change "Governance change ... with the maintainer's prior approval".**

- Location: `governance/work-records/2026-12-17-issue-208-rule-2-clause.toml`.
- Problem: the prior approval is the author's unverified statement. This review cannot confirm it.
- Exact fix: none. The PR body should mention that the decision card is not in the repository.

## Other notes

- I did not open any original source. The brief checks above are against the briefs and node files, not against the papers.
- The same-family limit applies: the author and I are both Claude-family models. A review by this model family does not satisfy the cluster's model-diversity check.

**Outcome: Corrections required**
