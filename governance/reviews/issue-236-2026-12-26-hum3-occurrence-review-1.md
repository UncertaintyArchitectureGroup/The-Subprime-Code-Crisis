# Issue #236 (AC-5): the HUM-3 occurrence part and the alignment of the briefs - independent review 1

- **Reviewer:** `claude-sonnet-5-6`, a clean session without the author's notes. I am a Claude-family model. My model was also labeller A and rater A, in separate sessions I cannot see. This is not a model-diversity check.
- **Author:** `claude-fable-5-2`.
- **Labellers and raters:** `claude-sonnet-5-6` (A) and `claude-opus-5-6` (B).
- **Date:** 2026-12-26.
- **Reviewed head:** `02d4e113f50888753c0e69a42317833e9cab1c91`. **Base:** `10da35cd88f3d1e816f411f69b8d1341d0887d45`.
- **Worktree:** `/tmp/rv236occ1`, unchanged (`git status` clean). Scratch files are in `/tmp/rv236w1` and `/tmp/rv236orig`.
- **Outcome: Corrections required.** There are two material findings, both in text and placement. No label, strength, verdict or number in a matrix is wrong.

## Start-of-work declaration

- Issue #236 (AC-5), master plan #143, role `independent-reviewer`. I did not check the issue, its approval or the PR on GitHub.
- Flow: the second half of the #236 method pilot on HUM-3. It adds one occurrence part and dated register-path entries in 29 briefs.
- Sources in scope: the 29 with a HUM-3 row, of which 13 are in the occurrence matrix.
- No source state changes, so no integration audit is proposed. I made no substantive change.

## What I read

- **Bootstrap, in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `CONTRIBUTING.md`, the role file, both skills, `independent-review.md`, `status-model.md` and the named sections of `hypothesis-evaluation.md`.
- **Change:** the three new records, the work record, the four matrices, `state.toml`, the card, the register's summary tables and gap map, and every added line of the 29 briefs.
- **Carried points:** review 3 of the first half in full, and the first half's record through its open questions.
- **Briefs:** P-2026-12, P-2026-16, P-2025-03 and P-2026-31 read for the whole row. For the other nine I read the cited results by targeted search.
- **Sample of other uses:** none beyond the above, because every added entry was read.
- **Original:** arXiv 2607.01904v4 (P-2026-12). PDF SHA-256 `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`, the same as in the brief. No other original was opened.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | fresh |
| `hypothesis_register.py check` | appendix matches |
| `hypothesis_register.py status` | HUM-3: three causal parts `Open`; "occurrence, not cause" part `Open` |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 352 tests, OK |
| `repository_gate.py ... --base 10da35c --head HEAD` | passed |
| `rating_compare.py --direction` on the tables copied by script from the reports | 13 of 13, kappa 1.000, reason differs on P-2026-12 only |
| `rating_compare.py` on the two rating tables | 13 of 13, all `Weak`, kappa undefined |
| `claim_check.py` on the P-2026-12 brief, v4 text SHA-256 `b344e46e26f849d005fc88bdcde2390549654e8151ba43a66bce535752b22d24` | quotes 65 found, 15 not found; numbers 412 found, 8 not found. All 23 misses are at lines 467 to 490, the v3-against-v4 differences. v3 was not opened, so those are `not checked` |
| `claim_check.py` on the other briefs | `not checked`: no original text; no finding in them changed |
| `/tmp/rv236w1/b.py`, `c.py`, `d.py` | brief set, labels, word diffs, record tables |

## The ten rules of "Occurrence parts"

| Rule | Met? | Note |
| --- | --- | --- |
| 1. No attribution, no gate | Yes | No causal row, verdict or system-model link changed. |
| 2. Measured quantity | Yes | "pull requests per available reviewer"; neighbours named as neighbours. |
| 3. Label and scope | Yes | Exact `occurrence: ` form. One setting has the direct measure, so "one firm" is right. |
| 4. Pre-registration and siblings | Yes, with a recorded gap | All fields present. Two figures were missing from the sibling list; both are added post hoc and reported in the card. |
| 5. Format and directions | Yes | Re-labelled format; reason codes are allowed ones. |
| 6. Strength | Yes | All `Weak`; E3 caps change nothing. |
| 7. Certainty | Not engaged | Ungraded `Open`: `direction: Open · certainty: Not assessed · derived: yes` is the right form. |
| 8. Verdict | Yes | No `Supports` row, so E1 gives `Open`. No triangulation line or flag. |
| 9. Wording | Met in the card and register | The text after the coherence line begins with the disclaimer. No banned word found. Small paragraph gaps outside the register are in point N11. |
| 10. Separate table | Yes | Heading contains "Occurrence, not cause" and names no hypothesis ID; `status` lists the part apart. |

- **Consistent and Not informative:** met. The one `Consistent` row is in the population, measures the indicator and names its blockers.
- **Coherence line:** recomputed from the table: supports 0/0, consistent 1/1, against 0/0, null 0, not informative 12, four codes of 1 each in alphabetical order. It matches.
- **E1 to E8:**
  - E1: `Open`.
  - E2 and E4: not engaged.
  - E3: caps noted.
  - E5: the line says `retrospective` and discloses the post hoc changes.
  - E6: two raters, neither an author of rows.
  - E7: above.
  - E8: no banned verb.

## The 13 rows

All labels follow from the brief and the record. My label equals the matrix label on every row, and every strength is `Weak`.

| Row | Final direction and reason | Strength | Follows? | My label |
| --- | --- | --- | --- | --- |
| P-2026-12 | `Consistent` (`definition-change, sample-change, denominator-undefined, selective-reporting`) | `Weak` | Yes | same |
| P-2025-11 | `Not informative` (`no-measure`) | `Weak` | Yes | same |
| P-2026-04 | `Not informative` (`no-measure`) | `Weak` | Yes | same |
| P-2026-16 | `Not informative` (`no-exposure`) | `Weak` | Yes | same |
| P-2025-03 | `Not informative` (`no-exposure`) | `Weak` | Yes | same |
| P-2026-31 | `Not informative` (`no-exposure`) | `Weak` | Yes | same |
| P-2026-32 | `Not informative` (`no-measure`) | `Weak` | Yes | same |
| P-2026-33 | `Not informative` (`no-measure`) | `Weak` | Yes | same |
| P-2026-34 | `Not informative` (`no-measure`) | `Weak` | Yes | same |
| P-2026-35 | `Not informative` (`no-measure`) | `Weak` | Yes | same |
| P-2026-38 | `Not informative` (`no-measure`) | `Weak` | Yes | same |
| P-2026-41 | `Not informative` (`no-measure`) | `Weak` | Yes | same |
| P-2026-42 | `Not informative` (`no-measure`) | `Weak` | Yes | same |

- **P-2026-12, `Consistent` and not `Supports`:** right. The brief says "No rule was found in v4 beyond the words 'developers acting as reviewers', and no pool size is printed". That is the record's `denominator-undefined`. I found no counting rule in v4 either (p. 8).
- **The codes of the other rows:** right. `no-exposure` for P-2026-16, P-2025-03 and P-2026-31 follows the record's indicator, which needs a measured rise in authors' AI use. The nine others have no count per reviewer and no named neighbour.
- **`Weak` for P-2026-12:** right. `Moderate` needs "the measure and its denominator defined by the source". Naming who is in the pool does not say how or over what window it was counted. Rule 6 is first match, and `Weak` names an undefined denominator.

## Resolution of the `Reason` of P-2026-12

**The four codes. The matrix cell stays as it is.**

- **The record** says of the four rivals: "Each predicts the reported change". A rival that predicts the same result blocks, and a row leaves `Consistent` only when the brief records evidence that removes it.
- **The rule text** says the same: "**How a row leaves `Consistent`.** Only when each blocking reason is removed by evidence the brief records". Labeller B's test of a specific ground is in neither text.
- **The brief removes none of the four:**
  - `denominator-undefined`: no counting rule and no pool size.
  - `definition-change`: no counting rule and no counts for the two periods.
  - `sample-change`: no counts for the two periods. The brief also records that only 246 of the 564 developers in the sample are active in both periods.
  - `selective-reporting`: the data run from January 2024, and the ratio is given for one baseline and one end month.
- **The author's first reason holds,** and is stronger than stated, because the rule text says it too (finding M2).
- **The author's second reason holds only as a provisional choice.** The rule gives no tie-break for reasons, and E6's "more cautious value" applies to strength. The resolution does not need it.

**Follow-up when this review is filed** (not a finding): record the resolution under *Resolutions*, and update the statements that the row is unresolved. They are in:
- the labelling record, *Outcome* and *Resolutions*;
- the card, bullet *The one row with the measure*;
- the register gap map, "Whether the last three block the row is not settled";
- `CHANGELOG.md`, the second bullet of the new entry;
- `governance/memory.md`;
- the P-2026-12 brief, "with the reasons not yet resolved between the two labellers".

## Scripted checks of the briefs

- **(a)** The 29 edited briefs are exactly the 29 sources with a row in the four matrix files (62 rows).
- **(b)** Every direction, reason and strength in the new text equals the matrix: 0 mismatches. "On one labeller's reading" appears exactly for P-2024-03, P-2026-17, P-2026-07, P-2026-39 and P-2026-40.
- **(c)** Front matter is identical in all 29. The only replaced spans are:
  - `distinguish`,` became `distinguish` when added,` in the 12 briefs of P-2026-31 to P-2026-42;
  - in P-2026-11 (Singh), "row." became "row on that date..." with the new state.
  - No finding, quotation, number, locator, interpretation or state changed. All other changes are insertions.
- **(d)** Every "since 2026-12-17" and "since 2026-12-25" matches the git history (commits `540cd22`, `96ecb4a`, `18ec6d9`).
- **(e)** "Each `Cannot distinguish` when added" is true for all twelve.
- **(f) No Flow D.** The entries record where the register uses the source, on a non-resetting path. They do not rely on a finding or change a judgment. This includes the note under the P-2026-12 table and the paragraphs in the older layouts. Their placement is a separate problem (M1).
- **(g)** The history of the P-2026-12 premise row is correct: `Supports` (2026-12-17), then `Cannot distinguish` (`3479dc7`), then `Consistent` (`neighbour, ALT-3, ALT-5`, `3d19164`).
- **(h)** `evidence/SOURCES.md` and the indexes need no change. All 29 already list the register path in both places, and no index states a HUM-3 direction.
- **(i)** The review comment is answered for 27 briefs. For P-2025-02 and P-2026-04 it is answered inside historical text (M1).

## Records

- **Pre-registration:** `06443d3..02d4e11` adds lines under *Post hoc changes* only. The 47% figure, 29.42%, +4.14 (1.28), 5.34, +1.22 (0.29) and the item 2 heading all match the briefs.
- **Agreement figures:** recomputed and correct, including 3 of 3 favouring rows and 10 of 10 others.
- **Quotations** of the labellers and raters are exact. No check is credited to a run whose report does not state it. The 122-file count of the working copy reproduces.
- **Task texts:** nothing leads a labeller. One condensed restatement of a field is point N13.
- **Notes on the first half:** the quotations match the merged record and review 3, and the two applied points are applied.
- **Method findings:** 2, 3 and 4 need correction (M2, N1, N2). Finding 8 follows the rule text and the rubric. `hypothesis-evaluation.md` is unchanged.
- **Work record:** the fields are valid and true apart from the placeholder. The limits of the blinding are stated in both records and in the card.

## Material findings

### M1. Two new entries sit inside text that their briefs declare to be history

**Location and present text**
- `evidence/primary/2025-metr-task-horizon.md`, line 464: "**Hypothesis register, HUM-3 matrices** (paragraph added on 2026-12-26 under #236; ...)".
- `evidence/primary/2026-chen-stratton-firm-production.md`, lines 1176 to 1183: "- **Hypothesis register, HUM-3 matrices** (entry added on 2026-12-26 under #236; ...)".

**Evidence**
- METR, line 420: "The sections from here to the end are the v1 assessment and its review history. They are kept unchanged. Where they differ from arXiv v4 ... the #158 re-review above is current." The new paragraph is inside that block. So a current state reads as v1 history, and "kept unchanged" is now untrue.
- METR's current part (lines 95 to 97) lists matrix rows "REV-1 ... and REV-2" and no HUM-3 row.
- Chen–Stratton, lines 14 to 15: "This section is the current review of P-2026-04. It supersedes the dated sections below, which are history." The new bullet is in the #87 list *Known uses and repository integration audit*, among "Audit state: Verified" and "Last verified: 2026-10-22", after the 4 August edition material. The current use list is *Uses and protocol outcome* at line 632.

**Fix**
- METR: move the paragraph unchanged to the end of the current #158 text, directly before `## Source strength` (line 236).
- Chen–Stratton: move the entry, as a paragraph, into `### Uses and protocol outcome`, directly before "**Protocol outcome: No protocol change.**".
- Rebuild RI if it changes.

### M2. The records and the card say the rule text is silent on something it states

**Location and present text**
- Labelling record, finding 3: "The record added that a row leaves `Consistent` only when the brief records evidence that removes the rival."
- `research/hypotheses/HUM-3/card.md`, lines 804 to 806: "And the rule does not say whether a measurement rival blocks until the brief removes it, or only when the brief gives a ground for it."
- Labelling record, open question 2: "**When does a measurement rival block: until the brief removes it, or only when the brief gives a ground for it?**"

**Evidence.** `governance/hypothesis-evaluation.md`, *Consistent and Not informative*: "**How a row leaves `Consistent`.** Only when each blocking reason is removed by evidence the brief records". The record did not add this. The maintainer would be asked to decide a question on the premise that the approved text does not answer it. What is open is narrower: whether a measurement rival counts as blocking at all without a specific ground.

**Replacements**
- Finding 3, the sentence quoted above: "The rule text also says that a row leaves `Consistent` only when each blocking reason is removed by evidence the brief records (*How a row leaves Consistent*), and the record applied this to the measurement rivals. What neither text spells out is whether a rival counts as blocking when the brief gives no specific ground for it." Change the finding's title to "**The rule does not say whether a measurement rival needs a specific ground to block**".
- Open question 2: "**Does a measurement rival block without a specific ground in the brief?** (finding 3). The rule text already says that a blocking reason is removed only by evidence the brief records."
- *The one difference*, after "names what would remove each: ...": add "The rule text says the same under *How a row leaves Consistent*."
- Card: "And the rule text, which says that a blocking reason is removed only by evidence the brief records, does not spell out whether a measurement rival blocks when the brief gives no specific ground for it."
- `CHANGELOG.md` (third bullet), `governance/memory.md` and the work record `human_decision`: replace "when a measurement rival blocks" with "whether a measurement rival blocks without a specific ground".
- Rebuild the appendix and RI.

## Non-material points

- **N1. Undefined denominator.** Rule 6 grades every row, not only a `Supports` row.
  - Card, lines 802 to 804: replace "one lets it block a row, and two others grade a `Supports` row that has one" with "one lets it block a row, one lowers the strength of any row that has it, and one sets where certainty starts for a `Supports` row that has it".
  - Open question 1: replace "Either rule 5 or rules 6 and 7 need a change of wording to agree." with "Either rule 5 or the undefined-denominator clause of rule 7 needs a change of wording."
- **N2. Ceiling for retrospective parts.** E1 allows a maintainer override. In finding 4 of the labelling record and in `CHANGELOG.md`, add "except by a maintainer's verdict override (E1)" after "cannot go above `Provisional support`".
- **N3. Card, *What does not rise*.** The bullet above lists two falling coverage shares. Replace "No listed measure moves the other way." with "No listed measure of the symptom or of a named neighbour moves the other way."
- **N4. Card, P-2026-16.** The volume item is also about incoming work. Replace "its one item on incoming work is" with "its one item on AI use in incoming work is".
- **N5. Card, P-2026-32.** The brief makes the 89.2 conditional. After "by the brief's own division" add ", if all analysed reviews are by those reviewers, which the paper does not state".
- **N6. Card, P-2026-04.** After "up 4.14 percentage points on 29.42%" add "(a pooled coefficient, not a month-12 one)".
- **N7. Rise of the AI label share.** The P-2026-12 brief gives about 90% at the end and 30.2% overall, not the climb. I verified the climb in the original: Figure 2 caption, p. 4, "climbs from near zero to ∼90%". Add after the card's proposition: "The brief records the share at the end (about 90%) and over the whole window (30.2%); the climb from near zero is in the original (caption of Figure 2, p. 4), quoted in the pre-registration record."
- **N8. "Public" code.** The brief says only that the paper links code.
  - Register gap map: replace "the authors' public statistical code for that source" with "the statistical code that the authors of that source link".
  - Open question 4: replace "public analysis code" with "linked analysis code".
- **N9. "Three entries".** The record has two post-labelling entries covering three points. In the `Pre-registration` line of `matrix-occurrence.md`, replace "three entries were added" with "three points were added". In the labelling record replace "gains three entries" with "gains three points in two entries".
- **N10. P-2026-12 brief note.** The paragraphs after it still say "the support is for ...". Replace "The judgments in this table are those" with "The judgments in this table, and in the paragraphs under it, are those".
- **N11. Rule 9, causal verdicts.** Add "(the three causal parts are `Open` too)" where the occurrence verdict is cited without them:
  - the third bullet of the new `CHANGELOG.md` entry;
  - the first *Outcome* bullet of the labelling record;
  - *Effect on the matrix* in the rating record.
- **N12. "Three parts".**
  - Card, line 12: "The card has three parts" should be "The card has three causal parts".
  - Register gap map: "All three parts are `Open`." should be "All three causal parts are `Open`."
- **N13. Labelling task.** Add to the record's *Limits*: "The task's test 'is the record's indicator of AI use measured in the source's setting' condensed the record's field and left out 'which rose'."
- **N14. Finding 11** names no one, although the section says each gap is given with who raised it. Add "(the calling session)".
- **N15. `CHANGELOG.md`, third bullet.** On the matrix's four codes the denominator is not the only blocker. Replace "the part is `Open` because the one source with the measure does not say how it counts available reviewers" with "the part is `Open` because the row of the one source with the measure is blocked, on both labellers' reading by its undefined count of available reviewers".

## Limits

- Only the P-2026-12 original was opened. Figures from the other twelve sources rest on their briefs.
- Nine of the thirteen occurrence briefs were read by targeted search, not in full.
- I cannot verify that the four reports were copied from the sessions unchanged, that the runs were blind as described, or their launch order.
- I did not check GitHub, PR #240's comment (I used the quotation in my task) or the maintainer's quoted approvals.
- I share a model with one labeller and one rater. This is not a model-diversity check.

## Outcome

**Corrections required**

This applies to head `02d4e11`. The repeat review can be limited to M1, M2 and whatever their corrections and any applied points touch.

**Report files and originals** (no report file was written):
- `/tmp/rv236occ1` (reviewed worktree)
- `/tmp/rv236orig/he.pdf`, `/tmp/rv236orig/he.txt`
- `/tmp/rv236w1` (scripts and outputs)
