# Issue #236 (AC-5): the HUM-3 occurrence part and the alignment of the briefs - independent review 2

- **Reviewer:** `claude-opus-5-6`, a separate session without the author's notes.
- **Author:** `claude-fable-5-2`.
- **First reviewer:** `claude-sonnet-5-6`.
- **Labellers and raters:** `claude-sonnet-5-6` (labeller A, rater A) and `claude-opus-5-6` (labeller B, rater B).
- **My independence:**
  - Labeller B and rater B ran on my model, in sessions I cannot see.
  - The briefs name my model as primary author of the P-2026-12 rewrite and of the briefs of P-2026-35, P-2026-38, P-2026-41 and P-2026-42.
  - I am a Claude-family model. This is not a model-diversity check.
- **Date:** 2026-12-26.
- **Reviewed head:** `d2a3e4dbc2bf9169e51982ef1dee4a44c2e38eb4` (tree `2b4e2c6b4bb4a4b67373f5b60164ba14583a02de`). **Base:** `10da35cd88f3d1e816f411f69b8d1341d0887d45`.
- **Outcome: Corrections required.**
  - There is one material finding (M3). Point N2 of review 1 was applied as worded, but it is wrong. The changelog and finding 4 now name a route above `Provisional support` that the adopted method closes.
  - M1 and M2 are corrected. No label, strength, verdict or count is wrong.

## Scope

This is a repeat review of the delta `02d4e11..d2a3e4d` and what it touched. I did not repeat review 1. The scripted brief checks cover all 29 briefs against the base.

## Start-of-work declaration

- Issue #236 (AC-5), master plan #143, role `independent-reviewer`. I did not check the issue, its approval or the PR on GitHub.
- Flow: the second half of the #236 pilot. No source state changes, no integration audit is proposed, and I made no substantive change.
- The worktree `/tmp/rv236occ2` stayed clean. Scratch files are in `/tmp/rv236w2`.

## What I read

- **Bootstrap:** the files the task lists, including the named sections of `hypothesis-evaluation.md`, and also its strength rubric.
- **In full:**
  - review 1, the delta and the pre-registration record;
  - the labelling record, except its appendix with the task text;
  - `matrix-occurrence.md`, the named card sections, the register table and the gap map;
  - the work record, the new changelog and memory entries, and `state.toml`.
- **In part:**
  - the brief of P-2026-12, nearly all of it; I skipped part of the v3-against-v4 section;
  - the briefs of P-2025-02 and P-2026-04 around the moved entries, their headings and their statements about history;
  - the use lists of P-2025-03 and P-2026-05, and single lines in P-2026-16 and P-2026-32;
  - the rating record up to rater A's first rows, plus its changed sentence.
- **For M3:** `tools/repository_validator/derived_verdict.py`, `tests/repository_validator/test_relabelled_matrix.py`, the method change's implementation record (its section on changes after review 1), and the override lines of that change's two reviews.
- **Original:** arXiv 2607.01904v4, from the copy review 1 left in `/tmp/rv236orig`.
  - The PDF SHA-256 is `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`, the same as in the brief.
  - I extracted the text again and got SHA-256 `b344e46e26f849d005fc88bdcde2390549654e8151ba43a66bce535752b22d24`.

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
| `claim_check.py` on the P-2026-12 brief | quotes 65 found, 15 not found; numbers 412 found, 8 not found. Same as review 1, which places every miss in the v3 comparison. v3 was not opened |
| `/tmp/rv236w2/b.py` | brief set, labels, word diffs, placement |
| `/tmp/rv236w2/ov.py` | override on a retrospective occurrence part (M3) |
| Inline scripts | replacement texts, quotations, wording rules, both labellers' tables |

## M1, M2 and N1 to N15

| Point | Applied? | Note |
| --- | --- | --- |
| M1 | Yes | Both entries stand where review 1 asked. Their words are identical to `02d4e11`; only line breaks changed. |
| M2 | Yes, in every place named | All replacement texts are present and unaltered. For the added sentence in open question 2, see P1. |
| N1 | As worded | "in three places" is true: rule 5 blocks, rule 6 lowers strength, rule 7 sets the start. |
| N2 | As worded, **but false** | See M3. |
| N3 | As worded | The next sentence no longer fits. See P2. |
| N4 | As worded | True. |
| N5 | As worded | Matches the brief of P-2026-32. |
| N6 | As worded | Matches the brief of P-2026-04. |
| N7 | As worded | Checked in the original: caption of Figure 2, p. 4. |
| N8 | As worded, both places | |
| N9 | As worded, both places | Two entries, three points: true. |
| N10 | As worded | |
| N11 | As worded, three places | Other places remain. See P3. |
| N12 | As worded, both places | |
| N13 | As worded, as limit 9 | |
| N14 | As worded | |
| N15 | With a difference | The N11 bracket was put inside the sentence. The meaning is unchanged. |

**M1, the author's account of the other 27 briefs: true.**
- By script, 25 of the 29 entries stand under *Repository locations using the source*. The other four are P-2025-02, P-2026-04, P-2025-03 and P-2026-05.
- No entry now stands under a heading or statement that declares its text history or "kept unchanged".
- In P-2025-02, the later section supersedes the #158 section "as the current state" and calls only its state paragraph and access limits history. The new paragraph is in neither.
- The list in P-2026-05 has a different, small problem (P4).

**M2, the two reworded sentences of finding 3: true.**
- "If it does, ..." follows the pre-registration record's list of what removes each rival, and labeller A's point 2. The quotation "say this is intended" is exact.
- "If it does not, ..." matches labeller B's reading.

**"The exception is independent review 1's":** true as a statement of origin. The exception itself is wrong (M3).

## The resolution of the `Reason` of P-2026-12

**The statements about it are accurate.**
- All five quotations in *Resolutions* are exact.
- The grounds given for each code are review 1's. No check is credited to it that its report does not state.
- The limit, that review 1 ran on labeller A's model, is stated where the resolution is recorded.
- The card, gap map, changelog, memory and brief say only that review 1 resolved the row as the four codes, with its ground where they give one.

**My view: I concur. The cell is the four codes.** My model gave the other reading as labeller B, so this agreement goes against my own model's label.
- **The decisive text is the record's.** It says: "a measurement rival that predicts the same reported result blocks the row", and "A row leaves `Consistent` only when the brief records evidence that removes the rival." It names what would remove each rival. No text asks for a specific ground first.
- **The rule text carries less weight than review 1 gives it.** *How a row leaves Consistent* speaks of reasons that already block. It does not say when a rival starts to block. That gap is open question 2.
- **The brief removes none of the four:**
  - `denominator-undefined`: no counting rule and no pool size.
  - `definition-change`: no rule or count shows that "reviewer" meant the same in both periods.
  - `sample-change`: no reviewer counts by period, and only 246 of the 564 developers are active in both.
  - `selective-reporting`: one baseline and one end month for this ratio. This is the weakest code, because the baseline is the paper's general one and April 2026 is its last month. The record still asks for "the other measures and baselines reported in full".

There is no disagreement between reviewers on this cell.

## Statements about originals

They are true and consistent. The pre-registration record says its two quotations come from "a text copy of the arXiv PDF, 2607.01904v4, read on 2026-12-26". I found both in the original, on p. 8 and in the caption of Figure 2 on p. 4. The card, work record, labelling record and changelog limit "no original was read" to the labelling, the rating or the briefs. Two leftovers are in P5.

## Scripted checks of the briefs

- **(a)** The 29 edited briefs equal the 29 sources in the four matrix files (62 rows).
- **(b)** Every direction, reason and strength in the new text equals the matrix: 0 mismatches.
- **(c)** Front matter is identical in all 29. The only replaced spans against `10da35c` are these:
  - `distinguish`,` became `distinguish` when added,` in the 12 briefs P-2026-31 to P-2026-42.
  - In P-2026-11, "row." became "row on that date. ..." with the new state.
  - Everything else is insertion. No finding, quotation, number, locator, interpretation or state changed.
- **(d)** The note and the paragraph in the brief of P-2026-12 are true, including what they say about the resolution.
- Between `02d4e11` and `d2a3e4d` only three briefs changed: P-2025-02, P-2026-04 and P-2026-12.

## Wording, stale text and the work record

- **Wording.**
  - The text after the coherence line begins with the disclaimer. I found no banned joining word in a sentence naming the part, and none of the banned coherence words.
  - The coherence counts are cited with the verdict and the blocking reasons.
  - The gaps in rule 9 (causal verdicts) are in P3.
- **Stale text.** No statement still presents the reason as unresolved or the briefs as unaligned. The table heading "In the matrix until resolved" and the tool's "reported as unresolved" describe the comparison as it was run.
- **Work record.** The fields are valid and true. `independent_review = "Corrections required"` is right for now.

## Material finding

### M3. The changelog and finding 4 name an exception that the adopted method closes

**Present text**
- `governance/reviews/issue-236-2026-12-26-hum3-occurrence-labelling.md`, line 66: "**A retrospective occurrence part cannot go above `Provisional support` except by a maintainer's verdict override (E1)** (the calling session's reading of rules 4 and 7 with E1; not raised by a labeller; the exception is independent review 1's)."
- `CHANGELOG.md`, line 7: "a retrospective occurrence part cannot go above `Provisional support` except by a maintainer's verdict override (E1);"

**Evidence**
- `governance/hypothesis-evaluation.md`, *Occurrence parts*, rule 8: "a verdict override does not lift this. It never carries `Plausible — triangulated`".
- `governance/reviews/issue-236-2026-12-26-method-rules-implementation.md`, line 68: "**N3** applied in the stricter form: a verdict override does not give an occurrence part `Supported within scope` (rule 8, code and a test)."
- `tools/repository_validator/derived_verdict.py`, the override check: "it is given only when the rows and the assessment derive it".
- I tested a retrospective part at `Low` certainty with an override to `Supported within scope`. It fails with `derived-verdict-override` for a `Weak`, a `Moderate` and a `Strong` `Supports` row. The same parts pass at `Provisional support`.

A retrospective part never derives more than `Provisional support`, by finding 4's own reasoning. So an override can never lift one.

**Why it is material.** Open question 3 asks the maintainer whether this ceiling is intended and points to finding 4. The maintainer would decide on the belief that an override remains available. This is the same kind of fault as M2. It comes from review 1's N2, not from the author's own reading. The text at `02d4e11` was right.

**Replacements**
1. Labelling record, line 66, the title and bracket quoted above: "**A retrospective occurrence part cannot go above `Provisional support`, and a maintainer's verdict override does not lift this** (the calling session's reading of rules 4 and 7 with E1; not raised by a labeller; that an override does not lift it is rule 8 as the method change applied it, pointed out by independent review 2)."
2. Same item, after "E1 needs at least `Moderate` for `Supported within scope`.": add "The method change applied rule 8 in the stricter form: an override does not give an occurrence part `Supported within scope` ([implementation record](issue-236-2026-12-26-method-rules-implementation.md), N3), and the validator rejects one."
3. `CHANGELOG.md`, line 7: "a retrospective occurrence part cannot go above `Provisional support`, and a maintainer's verdict override does not lift this (rule 8);"
4. Labelling record, line 259: replace "the maintainer's override in finding 4 and in the changelog (N2)" with "the maintainer's override in finding 4 and in the changelog (N2, withdrawn after independent review 2, because an override does not give an occurrence part `Supported within scope`)".
5. Rebuild RI.

The memory entry and open question 3 speak only of the ceiling and need no change.

## Non-material points

- **P1. Open question 2, labelling record, line 81.** "would leave `denominator-undefined` alone, which is labeller B's reading" is more certain than the reports. Labeller A wrote that under that reading the reason would be "`denominator-undefined`, perhaps with `sample-change`". Replace with: "would leave `denominator-undefined` alone on labeller B's reading, and perhaps `sample-change` as well on labeller A's".
- **P2. Card, line 768.** After N3, "Two give little or no change" reads as two measures of the symptom or of a named neighbour. The record says that reviews with comments, taken alone, are not a neighbour. Replace "Two give little or no change:" with "Two listed measures give little or no change, the first of them not a neighbour by the record:". Rebuild the appendix.
- **P3. Rule 9, causal verdicts.** Three places cite the occurrence verdict without them:
  - labelling record, line 63: after "it comes out `Open`.**" add "The three causal parts are `Open` too.";
  - labelling record, line 264: replace "13 rows, `Open`," with "13 rows, `Open` (as the three causal parts are),";
  - work record: in `primary_flow`, after "every row Weak" add "; the three causal parts stay Open"; in the changelog `reason`, after "with the verdict Open" add " (the three causal parts are Open too)".
- **P4. Brief of P-2026-05, lines 369 to 374.** The entry is the last item of a list introduced by "Accepted substantive uses implemented for #4:". The HUM-3 row was not made for #4. Turn the bullet into a separate paragraph after the list, before "**No protocol change.**".
- **P5. Labelling record.**
  - Line 3: replace "no source original was read again for the labelling" with "no source original was read for the labelling".
  - Line 260: the changelog sentence was changed too. Replace "the card, the work record and this record said" with "the card, the work record, the changelog and this record said".
- **P6. Outside this change.** Rule 8's text ties "a verdict override does not lift this" to the row-strength condition only, while the code and the implementation record are stricter. That gap probably led to N2. Carry it to the maintainer with the pilot report. Do not edit the rule here.

## Limits

- I opened only the P-2026-12 original. Figures from other sources rest on their briefs.
- I did not judge the 13 labels again beyond the P-2026-12 cell. I confirmed by script that the two labellers' filed tables agree on 13 of 13 directions and differ in reason only on P-2026-12.
- I cannot verify that the filed reports are verbatim, or how blind the runs were.
- I did not check GitHub.
- I share a model with one labeller, one rater and the author of five briefs in scope.

## Outcome

**Corrections required**

This applies to head `d2a3e4d` and rests on M3 alone. It is the second `Corrections required` on this change. Under the round limit in `governance/independent-review.md` (#163, M9), the author does not start a third round alone. M3, the author's position and this review go to the maintainer, who decides whether to correct, accept with a recorded limit, or stop. If the maintainer chooses to correct, a further review can be limited to M3 and any applied points.
