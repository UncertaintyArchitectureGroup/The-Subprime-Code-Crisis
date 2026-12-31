# Issue #236 (step 6): the released data of P-2026-14, a corrected Code card, and the rule on what a brief leaves out — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-31. Branch: `issue-236-released-data-and-brief-gaps`, from `e38af82` (pull request #257). Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6; live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143). This is the author's record and not an independent review.

Primary flow: a governance change of one rule, approved word for word, and Flow D for P-2026-14 with [same-PR final verification](../status-model.md#same-pr-final-verification), as the first use of that rule. Two existing rows are labelled and rated again.

## Approval

The maintainer accepted all four parts of the [proposal, draft 3](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8258256361) on 2026-12-31 at 15:37 UTC with the words "Ок роби всі" ("OK, do all"), in the project chat, in answer to a request in Ukrainian that listed the four parts with their consequences ([decision record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8258430642)). This change carries out part 1, the rule text of part 2, and the first use of the rule. The one-time look at the other sources of HUM-3 and REQ-1 is the next change. Part 3 (no other general rules now) and part 4 (the order of the remaining matrices) need no text here.

## Part 1: the Code card and the brief of P-2026-14

The card called this experiment "a result that points against this part and is not counted". The data that the paper links, opened after #257 was merged, show that the starter file very probably has 36 lines, and that whether the code or the requirements met grew more depends on how the code is counted. The approved paragraph replaces the old one in `research/hypotheses/nodes/COD.md`. A script took it from the posted proposal and wrapped it; the words "labelling record" became a link.

**This removes a point against our own hypothesis from the card.** The reviewer is asked to compute every count from the data and to say whether the new text is fair to the old reading.

## Part 2: the rule

`governance/hypothesis-evaluation.md` gets one item, **What a brief leaves out**, after *Re-labelling an existing matrix*. A script took it from the posted proposal and wrapped it at 79 columns; with it taken out again the rest of the file equals `e38af82`.

- *Classification of the signal:* a missing step. No rule asked for a look at the original before a label stands.
- *What it extends:* the labelling of a matrix. No flow, gate, state or transition is added or removed.
- *Alternatives considered:* the rule for new matrices only; no rule, and the same care as a habit (part 2 of the proposal).
- *Effect on labelled matrices:* the maintainer agreed that the rule by itself alters no label of a matrix that is already labelled. Only a row whose source's brief changes is labelled again.
- *Not changed:* `AGENTS.md`, the role files, the skills, the templates and `research/workflow.yaml` do not mention the item. `AGENTS.md` lets a labeller read copies in place of the briefs and says nothing of the session that makes the look; that session read copies too, so that it stayed blind.

## The first use of the rule: what the look found

A session of `claude-sonnet-5-6` that had seen no label of this source read the whole paper, all figures and appendices, and the released data ([report](issue-236-2026-12-31-released-data-look-report.md)). The author checked each finding against the paper or the data before it went into the brief.

| Finding | In the brief now | Difference from the report, or why not taken |
| --- | --- | --- |
| The starter file and the growth of the code under many counts | *Released data*, a table of ten counts with the bootstrap interval, the medians without the two starter users and the limits | The report has more counts of the same kinds; the brief says so and links it. The author had calculated the main ones before and separately |
| The combined comprehension score and the fourth panel of Figure 1 | Yes | — |
| Two chatbot users have no reasoning score | Yes | — |
| The five dropped users by condition | Yes, in the design and in the *Selection* item | The mark stays `Minor concern` |
| The n behind Tables 5 and 6; the function counts and the entropy that were "not read" | Yes | — |
| Figure 8 with intervals and Takeaway 3; the regressions of Appendix A.4 with the p-values of the notebooks; the other rows of Tables 1, 2 and 4 | Yes | The category `other` of the notebook, which Table 1 omits, is not taken: the paper does not report it |
| Figures 5 to 7 as drawn fit the reasoning score alone, the text and the notebook the combined score | Yes, for Figure 6 with both estimates; for Figure 5 the notebook's values | A repository calculation. The brief first called the coefficient of Figure 6 the group difference; it is the difference at a background score of zero, and both that and the difference at the mean background are given now |
| Panel (a) of Figure 9 | Yes | It is headed "Standardized" and has the unstandardised numbers |
| The chatbot's time in Figure 4(c) fits the data only without one user | Yes | — |
| The checks of the questions; what users were told; the warm-up; the 20-minute limit; diffs and summaries of the agent | Yes | — |
| §6.2, users' feedback, and the unrequested features in one submission | Yes, as printed in the paper | Quotations that stand only in the released sheets are not taken: the release has no license file |
| A limit that the authors name (Appendix A.9.2) | Yes | Added by the author, not in the report |
| Time-stamped editor events, from which a checking time might be derived | That they exist and that nothing was calculated | It bears on what HUM-3 lacks. A calculation of ours could give no row a direction |
| Accuracy rule by rule; the growth of HTML and CSS alone; that a released script does not run as written | No | They change nothing that the brief says of the outcome; the report has them |
| One of the three question types with a detected difference has a medium effect (d 0.59), so "large margin" overstates it | Not changed | The sentence is a repository interpretation. A new wording was put to the maintainer (below) |

## What changed beyond the approved words

1. **A strength changes.** The proposal expected no change of a label or a strength. The labels stay. The strength of the COD-1 row goes from `Moderate` to `Weak`, because both labels rest on the first task and both raters gave that result `Weak` ([rating record](issue-236-2026-12-31-p-2026-14-strength-rating.md)). The row counts for no verdict.
2. **The Code card has a second short paragraph** that states this change of the strength. It gives facts and no reading of the evidence. The maintainer has not approved it in advance.
3. **The HUM-3 row was rated twice.** The rating record says why.
4. **Three wordings wait for the maintainer.** After the approval the look showed that counts of the JavaScript file without comments grew about as much as the requirements or less, and that the medians rest on few users. Both facts are in the brief. The approved card text mentions neither. The author put to the maintainer, on a decision card on 2026-12-31, whether to add them to the card and to replace "by a large margin" in the brief. There was no answer when this record was written, so the approved text stands.
5. **P-2025-10.** One sentence of its brief said "no measure of coding activity", and the report has two self-reported items on activity, commit frequency and the lines of the most recent change, which it does not use as outcomes of adoption; it now says "no outcome that measures coding activity". Review 3 of #257 had noted it. No finding changes, and the source gets no new date.

## Other files

`research/hypotheses/COD-1/matrix-correct-accepted-useful-change.md` (one strength), `evidence/SOURCES.md` (*Can support* of P-2026-14), `report/appendices/mechanism-hypotheses.md` (built), the [labelling record](issue-236-2026-12-31-released-data-labelling.md) with its three files, `CHANGELOG.md`, `governance/memory.md`, the work record and Repository Intelligence.

## Integration audit trace of P-2026-14 (2026-12-31, final tree)

Search over the working tree for `P-2026-14`, `Balepur`, `2607.26375` and the file name of the brief. `CHANGELOG.md`, `governance/memory.md`, work records and review records are dated history and are not in the table; generated files are not in it either. "1.5" marks each place that uses the ratio of lines.

| ID | Location | Claim there | Source result and locator; what changed in the brief | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| 1 | `nodes/COD.md`, *A comparison that gives no direction* (**1.5**) | How the requirements met and the code grew | Figure 4(b), Table 5; the released data, commit `5bab733` | Direct; the growths are derived by the repository | Changed here (approved text) |
| 2 | `nodes/COD.md`, bullet on the other 15 rows | Reports lines and the accuracy of an assigned task | Figure 4(b), Table 5 | Direct | Keep |
| 3 | `nodes/COD.md`, sections of 2026-11-29 and 2026-12-20 | The row had `Moderate` on the extension result | Figure 9, SE 0.103 | Repository judgment, dated history | Keep; the new paragraph on the strength follows the current text |
| 4 | `COD-1`, row | `Not informative` (`no-measure`) | As 1 | Repository judgment | Strength changed here |
| 5 | `HUM-3/card.md`, table of nodes and the paragraph on self-checks | Lower comprehension on three of four question types; no detected total difference in the next task | Table 7; Figure 9; the brief gained the combined score, which agrees | Direct | Keep |
| 6 | `HUM-3/card.md`, the same paragraph (**1.5**) | About 1.5 times as many lines "in the agent arm's final code" | Table 5, whole file; the brief gained the growth beyond the starter file | Derived | Keep: it speaks of the final code, and calls it confounded with who wrote it |
| 7 | `HUM-3/card.md`, the same paragraph | An exploratory difference between users who auto-accepted and users who accepted file by file (0.615, n = 6; 0.777, n = 7) | Table 2; the brief gained the regression of Appendix A.4 (−0.334, p = .21) | Direct | Keep; that the regression detects no difference is for the next change of this card |
| 8 | `HUM-3/card.md`, note on the readings still to do | §5.3 of this paper is still to be read | §5.3, Figure 8, read here | Status | Keep; the next change reads P-2025-01 too and replaces the sentence |
| 9 | `HUM-3/card.md`, rating of record; notes on the two labellers' readings; the missing element | The comprehension result has p-values and no interval; the final file is at most a rough measure of the volume | Figure 1, Table 7 | Repository judgment | Keep: the second rating confirms the first |
| 10 | `HUM-3` mechanism, row | `Not informative` (`no-exposure`) / `Weak` | As 9 | Repository judgment | Keep; labelled and rated again |
| 11 | `nodes/REV.md`, adjacent sources; file-by-file acceptance "suggests, but does not test, a review practice"; the rows in REV-1 and REV-2 | An exploratory association (n = 7 versus 6) | Table 2; as 7 | Direct; the rows are repository judgments | Keep; the rows are labelled with their matrices |
| 12 | `nodes/COD.md`, list of assistants' studies | The source is named | Identity | Listing | Keep |
| 13 | `evidence/SOURCES.md` | What the source can support | The released data | Direct | *Can support* changed here; the *Source* cell keeps older words (below) |
| 14 | `REFERENCES.md`, `evidence/primary/README.md`, `evidence/primary/2025-chen-agent-vs-copilot.md` | Identity; higher initial success, lower comprehension; a shared author | Identity; Figures 1 and 4 | Direct | Keep |

No file under `protocols/`, no chapter of the report and no README outside `evidence/` uses the source.

**Protocol outcome: No protocol change.**

## Source states

P-2026-14 keeps `Reviewed brief`, and `Verified` is proposed with `Last verified` 2026-12-31 and the event `issue-236-2026-12-31-released-data-review`. It stands only if the independent review confirms the head that carries it.

## Not in this change

- **The registry's *Source* cell of P-2026-14** still says "main-outcome group means are figure-only and not read". The transition gate takes a change of that cell for a changed source. *Can support* in the same row says what holds.
- **Figure 8 on the HUM-3 card.** Within the agent group a longer file goes with lower comprehension by the point estimate (−0.055 per standard deviation, 95% CI −0.116 to 0.006), which is not detected. The card does not name it. A new text of the card needs the maintainer's approval and comes with the look at the other sources of HUM-3.
- **The other 38 sources of HUM-3 and REQ-1.** The one-time look is the next change; the original of P-2026-16 is missing.
- **Older merged records** call the comparison of P-2026-14 a result against COD-1 (the records of #257 and the changelog of that date). They are history and are not edited; the card says what it called the comparison before.

## Independent review

Pending. The outcome is in the work record and in its own report beside this record.

## Next

The one-time look at the other sources of HUM-3 and REQ-1; then the conditions of TST-2 for the maintainer.
