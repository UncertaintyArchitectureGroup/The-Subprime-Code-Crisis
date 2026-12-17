# Issue #208: one clause of the source strength rule made explicit, and the HUM-3 card wording that follows (implementation record)

- Date: 2026-12-17. Author: claude-fable-5-2. Owning issue: #208; the card wording belongs to #177.
- Base: `main` at `8fee793` (merge of PR #207).

## What changed and why

1. **Rule sentence.** In `governance/hypothesis-evaluation.md`, *Source strength rubric*, *Concerns*, the *Precision* bullet gains one sentence after "...derives at most `Moderate`.":

   > In derivation rule 2, 'a design that would be `Strong` but with indirect fit' means a result that meets every condition of rule 1 except fit, including reported uncertainty; a result with a test statistic or p-value alone and indirect fit does not match that clause and derives `Weak` unless another clause of rule 2 applies.

   Reason: in the HUM-3 blind rating of record the two raters differed on one row (P-2026-14, mechanism) only because they read this clause differently. The fourth and the fifth independent review of PR #207 each chose the stricter reading and proposed this sentence (the text here is the fourth review's, which is the text the decision card showed; the fifth review's differs by one word, "except direct fit"). The bullet also gains one sentence that records the approval.

2. **Maintainer decision.** The sentence was shown in full on a decision card on 2026-12-17 with the question "Decide how to rate a randomised study that reports only p-values and measures a neighbouring outcome." and the options "Add the stricter sentence", "Count the design only" and "Leave the rule as is". The maintainer chose "Add the stricter sentence".

3. **HUM-3 card** (`research/hypotheses/HUM-3/card.md`; the register is rebuilt), from the non-material findings of the fourth and fifth reviews of PR #207, which could not be applied after `Confirmed`:
   - fifth review, findings 1 and 3: the first sentence of the premise rating paragraph now reads "Strength was rated blind in three runs on 2026-12-17 (E6); the reports of the first were lost, so two runs are filed. In the rating of record, made after each of the 13 briefs rated had a source strength checklist (#208), both";
   - the paragraph on the one blind-rating difference now records the resolution, with the fourth review's suggested text and one addition, "(fourth review, repeated as the fifth)".
4. **`CHANGELOG.md` and `governance/memory.md`**: the #177 lines say "each of the 13 briefs rated" (fifth review, finding 1) and that the difference was resolved; a blank line is restored before a heading (finding 4); one new entry each for this change.

## What this change does not do

- **A correction to what the decision card said.** The card gave as a reason that the stricter reading "matches the ratings already on main, so nothing needs re-rating". That is true of the HUM-3 matrices and not of every matrix. The REV-2 matrix for tested AI review aids carries P-2026-13 (Kaufman et al.) at `Moderate`, derived on 2026-12-15 as "a design that would be `Strong`, with indirect fit" (`research/hypotheses/nodes/REV.md`), and the brief's checklist marks its relied-on results as a p-value and odds ratio without an interval. Under the sentence added here that row would derive `Weak`. The verdict of that part is already `Open` at `Very low`. The author did not check the other matrices before posting the card; the maintainer is told of this with the PR.
- No matrix is changed: no row, strength, verdict or certainty changes in this PR. The C1 matrices were rated before their briefs had strength checklists and are not rated again here. A new blind rating of them (E6) is not in an acceptance criterion of #208 and is proposed to the maintainer as a further criterion.
- Not applied, because merged review records are not edited: fifth-review finding 2 and the implementation-record part of finding 1 (both in `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md`), and the disagreement table of the HUM-3 rating record, which still says "Not resolved". The resolution is in the fourth and fifth review reports and now in the card.
- Not applied: fifth-review finding 5 (the P-2026-14 brief does not record the "±" values of Table 7 or what Figures 4 to 7 show). It changes a `Verified` brief (Flow C) and then requires a new rating of the P-2026-14 rows; it is left for #208 AC-6, where the C2 checklists are checked against the rule.
- `.claude/agents/strength-rater.md`, `governance/templates.md` and the Flow A skill do not restate this clause (checked with a search for "would be `Strong`"), so they are unchanged.

## Checks

Validator, evidence-state check, register check, Repository Intelligence, Repository Gate and the unit tests: results are in the PR.
