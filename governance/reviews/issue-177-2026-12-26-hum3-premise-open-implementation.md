# Issue #177: HUM-3 premise lowered to `Open` after the outside check — implementation record

Date: 2026-12-26. Author: Claude (Fable 5.2), the same model family that wrote
the HUM-3 card and matrices. Owning issue: #177 (AC-8).

## What prompted the change

The model-diversity check of `governance/independent-review.md` (#163, M9) was
answered with reasons on 2026-12-26 by a reviewer outside the Claude family;
the answer names its model as GPT-6 and was run by the maintainer outside
GitHub. The verbatim answer and a check of each of its quotations are in the
[form record](issue-177-2026-12-26-hum3-model-diversity-form.md). The reviewer
disagreed with three of five claims and answered that the premise verdict
should be `Open`.

## Human decision

On 2026-12-26 at 08:40 UTC the maintainer, shown three options (lower the
premise to `Open`; keep the verdict and fix the wording; decide under #236),
asked for the author's advice, received the recommendation to lower it, and
answered "Ок роби". This is the maintainer's decision under the
model-diversity rule.

## What changed

1. `research/hypotheses/HUM-3/matrix-premise.md`: the P-2026-12 row goes from
   `Supports` to `Cannot distinguish`; strength `Weak` and the independence
   family are unchanged. The assessment line takes the ungraded form
   `direction: Open · certainty: Not assessed · derived: yes`, and the label
   reads `verdict: Open`. With thirteen `Cannot distinguish` rows, E1 derives
   `Open` ("No `Supports` row and no material `Weakens`/`Contradicts` row").
2. `research/hypotheses/HUM-3/card.md`:
   - the opening summary says the premise was lowered to `Open` on 2026-12-26;
   - the first sentence of the premise paragraph no longer says that one
     source "observes both components of volume per receiver"; it names the
     two quantities the source reports;
   - "This is consistent with more new content per reviewer where AI use rose"
     gains "but it does not show it";
   - two dated sentences ("The He et al. row is `Supports` because…", "The
     verdict stays `Provisional support`…") are put in the past with a pointer
     to the new paragraph;
   - a new dated paragraph, *Outside check and change of the premise verdict,
     2026-12-26*, gives the reviewer's three objections, the brief's facts
     behind them, the brief's fact on reviews per median reviewer, the
     decision and what it does not change;
   - the premise's *Test type* method field reads "none available since
     2026-12-26";
   - *Next* names the second outside answer and leaves the maintainer's
     acceptance as what remains.
3. `research/hypotheses/register.md`: the summary row of the premise
   (`Open` · `Open` · `Not assessed` · — · — · 0 · `None available`), the gap
   map row (0 / 0 / 13, `None available`), and three dated sentences.
   `report/appendices/mechanism-hypotheses.md` is rebuilt from these.
4. `research/hypotheses/HUM-3/state.toml`: `next_action`.
5. `CHANGELOG.md` and `governance/memory.md`: one entry each.

## Where each figure in the new paragraph comes from

All from the brief `evidence/primary/2026-he-enterprise-2x-mandate.md`, read
on this branch:

- "pull requests per available reviewer", numerator "includes PRs that got no
  human review": *Review load per reviewer*, second bullet.
- Any human review "fell from 89% to 68%"; automated review "increased from
  ∼19% to ∼84%": *Human and automated review coverage*, first bullet.
- Median reviewer's commented reviews flat at about 3 a month, silent
  approvals rising; read off Figure 7 about 10 to 12 a month in January to May
  2025 and 16 in April 2026: *Review load per reviewer*, last bullet. The
  paper's own words there are that silent approvals "roughly doubled"; the
  brief's reading of the figure is that they doubled from the December 2025
  low and rose by roughly half from early 2025. The card paragraph gives the
  read-off values and does not say "doubled".
- "so the median reviewer's reviews rose, mostly as approvals without
  comment": the author's summary of that bullet, whose quotation says "most of
  the added load went to approvals without comment".

The original paper was not opened again for this change; the brief was
verified against arXiv v4 on 2026-12-25 (PR #234).

## What was not done, and why

- **Strength rating (E6).** The row's direction changes, so E6 applies. Two raters (`claude-sonnet-5-6`, `claude-opus-5-6`), neither of which authored the row, rated it `Weak` and `Weak` ([record](issue-177-2026-12-26-hum3-premise-strength-rating.md)). The matrix carries `Weak`. The rating was **not blind**: both raters report that the context copied into their sessions at spawn held the outside reviewer's answer, which names a strength and a direction for this row. The record says so; whether a rating from a session without that context is needed is for the maintainer. (The first version of this record said no rating was needed because the strength did not change; independent review 1, M1, found that wrong.)
- **The brief is not edited.** Its table *Hypothesis cards this source bears
  on* still reads `Supports`, indirect and narrow, for the HUM-3 premise, and
  its table *Repository locations using the source* still reads "HUM-3
  premise, `Supports` / `Weak`". The brief is `Verified`; a change to it goes
  through Flow C. The card says so, and `governance/memory.md` carries the
  item for the source's next change. This follows the precedent recorded in
  `governance/memory.md` on 2026-12-16 for P-2026-04.
- **No other row was re-assessed.** The reviewer read only the P-2026-12
  brief; the twelve other rows were already `Cannot distinguish`.
- **No rule changes.** Whether an observed rise can be graded separately from
  its cause is the open question of #236.
- **The other nine rows that cite P-2026-12** (COD-1 ×2, COD-2, REV-1 ×2,
  REV-2 ×2 and the two other HUM-3 rows) are not touched. Some use the same
  figures as the premise row (COD-2 the median pull-request size; the REV-1
  demand/capacity and HUM-3 mechanism rows the load or coverage series), but
  none of those is `Supports`. The one `Supports` row among the nine (REV-1,
  review-process component) rests on Table IV, and the one `Weakens` row
  (COD-1) on merged pull requests.

## After independent review 1

[Review 1](issue-177-2026-12-26-hum3-premise-open-review-1.md) (claude-sonnet-5-6, head `3479dc7`) returned `Corrections required`: it judged the row change permitted and defensible and found four material defects around it.

- M1 (E6 rating not run): the rating was run and filed; see above. Its blindness limit is new and is stated.
- M2 (the other nine rows): the reviewer's replacement text is applied above.
- M3 (account of the Codex runs in the form record): applied in the form the reviewer allowed for a session observation, because the author did see the automatic run's result in the session.
- M4 (PR title and body): rewritten for the current head.
- N1 (the rule that makes the row `Cannot distinguish`; "without requiring people to take in more"): applied in the card.
- N2 ("The support is narrow" becomes "The observation is narrow"): applied in the card.
- N3 (the rubric quotation is verbatim) and N4 (the change was made on this branch): added to the form record as dated updates.
- N7 ("its next change" for "its next Flow C"): applied in the card, memory and this record.
- N5 (the premise matrix keeps its `Pre-registration` line) and N6 (test type `None available`): left as they are; the reviewer calls both allowed or defensible.
- N8 (issues #177, #143 and the cluster comments): after merge.
- N9: no change; the reviewer says it no longer matters.

## Checks

Recorded in the pull request after the last commit.
