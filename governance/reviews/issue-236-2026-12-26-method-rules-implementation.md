# Issue #236: `Consistent` / `Not informative`, the coherence line and occurrence parts — implementation record

Date: 2026-12-26. Author: Claude (Fable 5.2). Owning issue: #236 (AC-2, AC-3, AC-4).

## Substantive-change discussion (AC-2)

- 2026-12-26, 08:14–08:16 UTC: the maintainer objected that no hypothesis has strong evidence although the comprehension asymmetry is visibly occurring, and asked for an issue (#236).
- 2026-12-26, 10:44 UTC: on a decision card the maintainer chose "First three, pilot on HUM-3": options A (occurrence graded separately), B (split `Cannot distinguish`) and C (coherence line) adopted; option D (let several weak sources raise a causal verdict) rejected.
- Version 1 of the rule text was attacked by a second model (`claude-opus-5-6`, red-team role). It recommended "approve with the listed fixes", with five objections that block approval (O1 to O5) and four to fix before merge (O6 to O9). Version 1, the report (verbatim) and version 2 are comments [8091200546](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8091200546), [8091200781](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8091200781) and [8091201004](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8091201004) of #236.
- 2026-12-26, 15:52 UTC: on a decision card ("Approve the rule text for the three method changes?") the maintainer chose "Approve the revised draft". The card said that approving also adds one sentence to `AGENTS.md`.

The decision cards and the maintainer's messages are in the maintainer's project thread; a reader of the repository cannot see them, and this record is the author's account.

## What changed

**Rules.**

- `governance/hypothesis-evaluation.md`: three new subsections before *Source strength rubric* — *Consistent and Not informative*, *Coherence line*, *Occurrence parts* — with a paragraph on what the validator checks and cannot check. Five existing sentences gain a pointer or an exception: the `Direction` bullet; the summary-of-findings rule; E6 (a change from `Cannot distinguish` to the new values alone does not trigger a strength rating); *System links*; *Node output* (`Evidence-backed`).
- `AGENTS.md`, edition criterion: one sentence — the verdict of an occurrence part is not a hypothesis verdict for the criterion.
- `governance/content-synchronization.md`, edition release check, step 3: the same limit.
- `governance/templates.md`: a new template, *Re-labelled evidence matrix*, with the occurrence summary table.
- `.claude/agents/strength-rater.md`: a paragraph on direction labelling.

**Tools.**

- `tools/repository_validator/evidence_matrix.py`: the five-column format and its values; no mixing of old and new values; the `Reason` cell; `derived: yes` required; the coherence line recomputed from the table; occurrence parts (format, start no higher than `Moderate`, no triangulated verdict, opening sentence, attribution words, separate summary table).
- `tools/repository_validator/derived_verdict.py`: an occurrence part reaches `Supported within scope` only with a `Supports` row of strength `Moderate` or `Strong` and is never triangulated; a `retrospective` occurrence part names `risk of bias`; a re-labelled matrix needs its `Pre-registration` line even when `Open`.
- `tools/repository_validator/system_model.py`: a link that cites an occurrence part is rejected, and an occurrence verdict is not counted as a verdict of its hypothesis ID.
- `tools/repository_validator/hypothesis_cards.py`: `status` lists occurrence parts after "occurrence, not cause".
- `tools/rating_compare.py`: `--direction` compares two blind labellings and reports the prevailing label.

**Tests.** `tests/repository_validator/test_relabelled_matrix.py` (42 tests after review 1; 34 before it), nine tests added to `tests/test_rating_compare.py` (5) and `tests/test_system_model.py` (4). The suite has 349 tests (298 on `main`; 337 at the commit review 1 read).

**Not changed.** No matrix, row, verdict, card or source state. No matrix on `main` uses the new values yet; the pilot (AC-5) is a later change.

## Where the merged text differs from the approved version 2, and why

Each difference makes a rule checkable or closes a gap found while writing the checks. None loosens a guard.

1. **A.9, the opening sentence.** Approved: "The first sentence of the card on an occurrence part says …". Merged: "The text that follows the coherence line of an occurrence matrix begins with the sentence …". The validator can check the second and not the first.
2. **A.9, "a sentence that names an occurrence part".** Defined as a sentence that has the hypothesis ID and the word "occurrence", so that the word list can be checked. A colon ends a sentence for the check (an existing limit of the E8 check), which a test pins and the rule text states.
3. **C, order of `blocked by`.** "Most frequent first" gains "and then in alphabetical order", so that the line has one correct form.
4. **A.10, status output.** Approved: occurrence parts "on a separate line". Merged: on the same line after the words "occurrence, not cause", because the status table has one row per hypothesis.
5. **B, `derived: yes`.** A re-labelled matrix must carry it. Version 2 implied it (every matrix changed since 2026-12-14 is derived); the rule now says it.
6. **A.1, system model.** The validator rejects a link that cites an occurrence part, and no longer counts an occurrence verdict as "the" verdict of its ID. Version 2 had the rule in words only.
7. **A.5.** "An occurrence matrix is a re-labelled matrix" is stated; version 2 implied it through the `Reason` codes.
8. **A.8.** "or a `Triangulation` line" added to what an occurrence part never carries.
9. **B, re-labelling.** The text names the `strength-rater` role and `tools/rating_compare.py --direction`; version 2 said "two raters on two models".

10. **C, the review duty for prose.** Version 2 said "Independent review checks the citing rule in prose." The first commit of this change dropped the sentence while this record said it was in the rule text (review 1, F4). It is restored after the citing example, and now also names the banned words.
11. **A.6, E6.** Rule 6 adds "and E6 rates the strength twice, blind", which E6 already required.
12. **A.5, `neighbour`.** Rule 5 says "Only `neighbour` and the measurement rivals" block an occurrence row; version 2 named only the measurement rivals there and `neighbour` in the directions.
13. **A.10, heading.** The heading of the separate table "names no hypothesis ID". The validator does not check this; the template placeholder is `<cluster> (<nodes>)`.
14. **Tie-break order in `tools/rating_compare.py --direction`.** Besides the two approved rules it ranks `Consistent` over `Supports` and `Contradicts` over `Weakens`, the more cautious of each pair.

## Changes after review 1

Review 1 (`issue-236-2026-12-26-method-rules-review-1.md`) returned `Corrections required` with four material findings. All four were applied as the review wrote them:

- **F1.** A part whose name carries the word "occurrence" in any spelling is an occurrence part for every check; a new issue `occurrence-label` rejects a name that does not begin exactly `occurrence: `. The system-model check rejects a support cell that carries the word, and a citation of a hypothesis whose only matrices are occurrence parts. The status output uses the same test. Tests cover each input the review named.
- **F2.** The wording check joins lines into paragraphs and list items before it splits sentences, and reads every such unit of the register, not only the section that holds the matrix. Tests cover a wrapped sentence and a sentence in another section. The colon limit stays and is stated.
- **F3.** The three sentences the review wrote were added to the *Source strength rubric*, the *Strength* bullet and the **Start** bullet, and the `strength-rater` role now reads rule 6 and *Consistent and Not informative*.
- **F4.** The dropped sentence is restored, and the cannot-check list gained the four items the review named.

Non-material points:

- **N1** applied (differences 11 to 14 above). **N2** applied (template placeholder).
- **N3** applied in the stricter form: a verdict override does not give an occurrence part `Supported within scope` (rule 8, code and a test).
- **N4** applied in part: `tools/rating_compare.py --direction` now reports rows where the direction agrees and the reasons differ, and counts them as unresolved. No rule picks one reason list; a rule needs the maintainer.
- **N5** applied: the pre-registration template has the fields of an occurrence part. The HUM-3 pilot will say `retrospective`.
- **N6** applied as a clarification that needs the maintainer's eye: for an occurrence row a result of no change that is too imprecise to exclude the stated change is `Not informative` (`null-imprecise`); a result of no change that is precise is `Weakens`. Version 2 left this open. It follows the causal rule already approved.
- **N7** not applied: adding "causes", "owing to" and "attributable to" to the approved word list is the maintainer's decision. It is put to the maintainer with the pull request.
- **N8** applied in part: a `Consistent` row cannot name its own hypothesis as the blocking reason. An ID with a lower-case suffix whose base has a card (`ALT-3z`) is still accepted, because sub-hypotheses use such suffixes and the register does not list them.
- Missing tests the review named (the `Triangulation` line and the flag on an occurrence part) were added.

## What the rules say the validator cannot check

Stated in the rule text and left to independent review: the label a row was given and its blocking reasons; that an occurrence proposition is stated in the measured quantity; that its scope equals the settings observed; that all sibling measures are listed; that `imprecision` is named where the precision mark is `Major concern`; wording in sentences that do not name the part or that a colon splits; the banned words and the citing rule in prose that cites a coherence line; the "consistent with" wording for `Consistent` rows; that a paragraph citing an occurrence verdict gives the causal parts' verdicts; that the start follows rule 7. The edition release check is a manual procedure; its step 3 is text, not code.

## Red-team objections and where they are

| Objection | Rule text | Check in code |
| --- | --- | --- |
| O1 occurrence verdicts pass causal gates | *Occurrence parts* 1 and 10; `AGENTS.md`; release check step 3; *Node output*; *System links* | separate summary table; system-model check; status output |
| O2 raised start removes the brake | 6, 7, 8 | start ≤ `Moderate`; `Supported within scope` needs a material row; never triangulated |
| O3 symptom, setting, period chosen after the fact | 3, 4 | `risk of bias` for `retrospective`; the rest is for review |
| O4 nulls vanish; false symmetry | *Consistent and Not informative*: codes, nulls, stated asymmetry, reassessment clause | `Reason` codes; `null` counted on the coherence line |
| O5 coherence line as vote counting | *Coherence line*: banned words, citing rule | banned words on the line; prose is for review |
| O6 reason vocabulary | 5 | measurement codes only in occurrence matrices |
| O7 exposure test, mixed results, pre-registration line | *Consistent and Not informative* | `mixed-results` code; pre-registration line required |
| O8 E6 conflict, tie-break | re-labelling paragraph; E6 exception | `rating_compare.py --direction` |
| O9 thin wording check | 8 ("observed"), 9 | word list and opening sentence |

## Checks

Recorded in the pull request after the last commit.
