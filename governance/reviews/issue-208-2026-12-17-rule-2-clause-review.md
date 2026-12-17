# Issue #208 (rule 2 clause and HUM-3 card wording): second independent review

- **Reviewer model ID:** claude-sonnet-5-5. The author is claude-fable-5-2, so I am not the author. I also wrote the first review, in an earlier session. I did not see the author's notes. This report carries no user authority.
- **Date:** 2026-12-17.
- **Reviewed head:** f113bd5 (branch `issue-177-hum3-wording`). **Base:** `main` 8fee793. **Delta:** `git diff 5802926 f113bd5`. Worktree `/tmp/rv208i`, read-only.
- **Start-of-work declaration:**
  - **Role:** independent-reviewer, repeat review of the delta, role-scoped reading.
  - **Issue and flow:** active issue #208, with the card wording under #177. Flow: governance change to the strength rubric plus HUM-3 card wording. No source state change.
  - **Files in scope:** `governance/hypothesis-evaluation.md`, `CHANGELOG.md`, `governance/memory.md`, the implementation record, the work record, and the filed first-review report. The regenerated `governance/repository-intelligence/agent-context.json` is checked only through RI `verify`.
  - **Source IDs:** P-2026-13 is the only one touched (check 1). P-2026-01, P-2026-08 and P-2026-12 appear only in the check 3 spot-check.
  - **Evidence review and integration audit:** not required; no brief, registry row or `Current use` changes.
  - **Content synchronization assessment:** required; I checked the work record's surfaces.
  - **Independent reviewer:** this session.
  - **Substantive-change discussion:** triggered by the rubric change. I cannot see any decision card or the project thread. Every statement about cards and the maintainer's messages is the author's unverified statement.

## Outcome: Confirmed

I found no material discrepancy. I found two non-material findings (N1, N2), with exact fixes.

## What I read in full

- `AGENTS.md` (511 lines, read first), `DOCTRINE.md` (210), `GLOSSARY.md` (379), `.claude/agents/independent-reviewer.md` (23), `.claude/skills/independent-review/SKILL.md` (27), `governance/independent-review.md` (96). The validator-pitfalls skill came with the task.
- `governance/hypothesis-evaluation.md` lines 454–710: the whole *Source strength rubric* and *Derived verdicts* sections, each to the next `## ` heading (the next is at line 711).
- The whole first-review report (204 lines).
- The whole delta, from `git diff 5802926 f113bd5`: the first-review report as a new file, `CHANGELOG.md`, `governance/hypothesis-evaluation.md`, `governance/memory.md`, the implementation record, and the work record. For the generated RI file I read the head of the diff and ran `verify`.
- The whole implementation record (37 lines) and the whole work record (26 lines).
- `research/hypotheses/nodes/REV.md` lines 340–453, from the REV-2 tested-aids part to the end.
- The whole `## Source strength` section of the P-2026-13 brief (`evidence/primary/2026-kaufman-llm-assertion-judgment.md`, lines 195–234).
- The #208 and #177 entries of `CHANGELOG.md` (the diff, plus the entries in context), and the 2026-12-17 Evidence lines of `governance/memory.md` (visible in the diff).
- I read no mandatory item in part.
- I opened no original paper. E7 (`tools/claim_check.py`) is **not checked**, because the delta changes no brief's quotes or numbers.

## Commands run (in `/tmp/rv208i`)

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/hypothesis_register.py check`: the appendix matches `research/hypotheses/`.
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 8fee793 --head HEAD`: "Repository Gate passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "context is fresh".
- `python3 -I` TOML parse of the work record: it parses. Keys are `record_version, title, primary_flow, human_decision, independent_review, changelog, synchronization`. The `independent_review` value is `Corrections required`; it is set after review and is not a finding.
- `python3 -I` whitespace-normalised substring tests:
  - The *Precision* bullet in `governance/hypothesis-evaluation.md` at f113bd5 contains the first review's finding 2 replacement text, extracted from the filed report. **True.**
  - The rule-2 sentence is present at both 5802926 and f113bd5, with the same wording. **True.**
- `git diff 5802926 f113bd5 --name-only`: seven files, all named in this report.
- `grep` of every `Moderate` or `Strong` row in the 18 `research/hypotheses/*/matrix-*.md` files.
- I did not rerun the unit tests; the first review ran 298 and the delta touches no code.

## Status of the first-review findings

| # | Severity | Status |
| --- | --- | --- |
| 1 | Material | **Applied, word for word.** See check 1. |
| 2 | Non-material | **Applied, word for word.** See check 2. |
| 3 | Non-material | **Applied, word for word, with a marking that the list is not the author's.** See check 3. |
| 4 | Non-material | For the PR body. **Not checkable by me**, because I cannot see the PR body. |
| 5 | Non-material | **Applied.** See check 3. |
| 6 | Non-material | For the PR body. **Not checkable by me.** |

## Check 1: finding 1, three replacement texts

- **CHANGELOG.** The #208 entry now reads "was derived on 2026-12-12 with a p-value and odds ratio counted as reported uncertainty, before the precision rule of 2026-12-17; under that rule and this sentence it would derive `Weak`, and it is due for a new blind rating." This is the reviewer's text word for word.
- **`governance/memory.md`.** The Evidence line reads "was derived on 2026-12-12 with a p-value and odds ratio counted as reported uncertainty, before the 2026-12-17 precision rule; under that rule and the new sentence it would derive `Weak`, and it is due for a new blind rating". This is the reviewer's text word for word. The finding 5 addition follows it (see check 3).
- **Implementation record.** The first bullet of "What this change does not do" now reads:
  - "derived on 2026-12-12 (kept at the 2026-12-15 re-derivation) as "a design that would be `Strong`, with indirect fit", with the node's table recording "reported uncertainty" from "odds ratios and p-values reported" (`research/hypotheses/nodes/REV.md`)".
  - This is the reviewer's text word for word.
- **Accuracy against `nodes/REV.md`.**
  - Line 380: "derived from the rubric on 2026-12-12".
  - Line 387, the P-2026-13 row: Precision "m: odds ratios and p-values reported; no equivalence margin..." and Derived "Moderate (no major concern, reported uncertainty, indirect fit)".
  - Lines 391–393: "a design that would be `Strong`, with indirect fit".
  - Lines 398–400: on 2026-12-15 the "only material row against (Kaufman et al., `Moderate`)" is kept, so "kept at the 2026-12-15 re-derivation" is accurate.
  - Both dates and the quotes "reported uncertainty" and "odds ratios and p-values reported" are accurate.
- **Accuracy against the P-2026-13 checklist.**
  - It gives design "quasi-experimental" and "no major concerns".
  - It marks Precision as `Minor concern`: "a p-value and odds ratio ... but no interval in the brief".
  - Under the rubric's *Precision* bullet, that is a test statistic or p-value without an interval, so rule 1 is not met and the clause "would be `Strong` but with indirect fit" does not match. "It would derive `Weak`" follows.
  - I did not open the paper to confirm that it reports no interval (see N2).

## Check 2: finding 2, the *Precision* bullet

- **Replacement text.** The bullet reads exactly as the first review's replacement gives it. The test above is True. The sentence order is:
  1. the precision rule;
  2. the approval on "Approve all four" and "Approve all four details";
  3. the "width decides" restatement;
  4. the rule-2 sentence;
  5. "The maintainer approved this sentence ... ("Add the stricter sentence", #208)".
- **The rule sentence.** It is unchanged word for word from 5802926.
- **Attribution to the cards.** Each card is credited only with what the first-review report and the implementation record say it covered.
  - "Approve all four" is credited with the precision rule.
  - "Approve all four details" is credited with "test statistic" beside "p-value".
  - The "width decides" sentence is excluded from that approval, as the first-review report records.
  - "Add the stricter sentence" is credited with the rule-2 sentence only. The implementation record gives the question and the three options for that card.
  - The wording of the two earlier cards was already in the rubric at 5802926, and this change only moves the sentences. I cannot see any card.
- **Implementation record.** Its explanation, "Both stand at the end of the bullet, after the earlier approval record (first review, finding 2)", matches the file.

## Check 3: findings 3 and 5, and the `Moderate`-row list

- **Finding 3 text.** The added text in the second bullet of the implementation record is the reviewer's text word for word.
- **Marking.** It is marked: "(This list is the first reviewer's, from its check 4; the author did not re-derive it.)" The marking is clear and sits at the end of the passage. One small point is that "I list here" reads as the author speaking, so the first-person pronoun and the marking pull against each other. This is non-material and I do not raise a finding for it.
- **Spot-check.** `grep` over the 18 matrices finds exactly six `Moderate` rows and no `Strong` row:
  - COD-1, activity versus delivery output: P-2026-01.
  - COD-1, correct accepted useful change: P-2026-01.
  - REV-1, demand/capacity mechanism: P-2026-12, `Cannot distinguish`.
  - REV-1, review-process component: P-2026-12.
  - REV-2, specified combination: P-2026-08, `Weakens`.
  - REV-2, tested AI review aids: P-2026-13, `Weakens`.
  - The record's list (P-2026-01 in both COD-1 matrices, P-2026-12 in both REV-1 matrices, P-2026-08 in the REV-2 specified-combination matrix, plus the P-2026-13 row named separately) is complete and correct.
- **Finding 5.** `governance/memory.md` now ends the Open item with "and P-2026-08 and P-2026-13 carry opposite strengths in the two REV-2 matrices." This agrees with the matrices: P-2026-08 is `Moderate` in the specified-combination matrix, and P-2026-13 is `Moderate` in the tested-aids matrix, where P-2026-08 is `Weak` per `nodes/REV.md` line 386. I did not re-open the two matrix files for the `Weak` cells. The memory file is 44 lines, within the limit of 120.

## Check 4: sentences the delta added to the implementation and work records

- **"First independent review (2026-12-17, head 5802926, claude-sonnet-5-5): Corrections required".** Accurate. It names the report path and states "These corrections are not yet reviewed", which is true until this report.
- **"One material finding: this record, the CHANGELOG and the memory line said the P-2026-13 row 'was derived on the other reading of this clause'."** Mostly accurate, but not for the implementation record (N1).
- **The rest of that paragraph.**
  - "The node records "reported uncertainty" for it" matches `nodes/REV.md` line 387.
  - "Non-material findings 2 ..., 3 ... and 5 ... are applied" is true (checks 2 and 3).
  - "4 and 6 are for the PR body, which says that the card's reason was wrong for that row and that the decision card is not in the repository." I cannot see the PR body, so this is unverified. I raise no finding, because the report itself is not asked to prove the PR body.
- **The maintainer's "Роби далі" paragraph.** It is worded as the author's reading, not as a verified approval: "The author reads this as the approval standing; the two messages were sent within the same minute, so the PR body asks the maintainer to confirm."
  - It discloses that the maintainer may not have seen the correction before writing, and it routes the confirmation to the maintainer.
  - It does not say the approval is confirmed.
  - The thread itself is unverifiable by me, and I treat the quoted message and the timing as the author's unverified statement.
- **The work record.**
  - The TOML parses.
  - The added comment lines accurately describe the first review: outcome, head, model, "one material finding", the report path.
  - `human_decision` still says "the maintainer is told with the PR", which is consistent with the implementation record.
  - `independent_review` is set after this review and is not a finding.
- **Content synchronization.** The surfaces and non-applicable reasons are unchanged and still hold.
- **A second check of the implementation record's first bullet.** It says the checklist marks the relied-on results "as a p-value and odds ratio without an interval". The brief's actual wording is "no interval in the brief". That is N2.

## Check 5: anything outside the corrections

I found nothing else. The delta (`git diff 5802926 f113bd5 --name-only`) is these seven files:

- `CHANGELOG.md`
- `governance/hypothesis-evaluation.md`
- `governance/memory.md`
- `governance/repository-intelligence/agent-context.json`
- `governance/reviews/issue-208-2026-12-17-rule-2-clause-implementation.md`
- `governance/reviews/issue-208-2026-12-17-rule-2-clause-review-1.md`
- `governance/work-records/2026-12-17-issue-208-rule-2-clause.toml`

Details:
- **Rubric.** Only the *Precision* bullet is reordered; the rule content is unchanged.
- **Card, matrix, verdict, certainty, strength.** None changed.
- **Generated file.** The RI changes are digest changes plus the new review file entry, and `verify` passes.
- **Work record.** The comments are added and `independent_review` changes from `Review unavailable` to `Corrections required`.

## New findings

**N1. Non-material. The implementation record attributes the phrase "was derived on the other reading of this clause" to itself.**
- File and text: `governance/reviews/issue-208-2026-12-17-rule-2-clause-implementation.md`, section "First independent review", sentence "One material finding: this record, the CHANGELOG and the memory line said the P-2026-13 row "was derived on the other reading of this clause"."
- Problem: the CHANGELOG and memory said those words. At 5802926 this record did not; it said "derived on 2026-12-15 as ..." (`git show 5802926:...implementation.md`, line 23, with no occurrence of "other reading"). The first review reported all three as misstating the cause, not as using that phrase.
- Exact fix: replace the sentence with "One material finding: the CHANGELOG and the memory line said the P-2026-13 row "was derived on the other reading of this clause", and this record dated the derivation 2026-12-15 without the node's "reported uncertainty"." The rest of the paragraph is unchanged. Then rebuild and verify RI.

**N2. Non-material. The record drops "in the brief" from the checklist's statement about the interval.**
- File and text: the same file, first bullet of "What this change does not do", "and the brief's checklist marks its relied-on results as a p-value and odds ratio without an interval".
- Problem: the checklist says "no interval in the brief". That records what the brief holds. It does not say the paper reports no interval, and I did not open the paper. The record's wording reads as a fact about the paper.
- Exact fix: replace "and the brief's checklist marks its relied-on results as a p-value and odds ratio without an interval." with "and the brief's checklist marks its relied-on results as a p-value and odds ratio with "no interval in the brief" (the original was not opened for this change)." Then rebuild and verify RI.

Both findings sit in a record that is not yet merged. If the author does not apply them, the outcome above stands.

**Outcome: Confirmed**
