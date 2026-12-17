# Issue #177 (HUM-3 matrices): independent review, part A

**Reviewer model ID:** claude-sonnet-5-5. **Author:** claude-fable-5-2, so the reviewer is a different model.
Two disclosures:
- Rater A of the strength-rating record is also claude-sonnet-5-5, so this review does not add model diversity on strength.
- No model outside the Claude family has checked this part.

**Date:** 2026-12-17. **Reviewed head:** 540cd22 (base 95895fb), in the clean worktree `/tmp/rvh3`.
**Part:** A (code-review sources P-2026-12, P-2025-11, P-2026-04, P-2026-16).

## Outcome: Confirmed

No material finding. There are 7 non-material findings, listed below, and I ask for their fixes before merge. Two checks stay unresolved because I could not open the originals. The card figures for those two sources are checked only against their briefs, which earlier reviews confirmed (see Originals, numbers and E7).

## What I read

**Read in full, first line to last:**
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `.claude/skills/validator-pitfalls/SKILL.md`
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`
- `evidence/README.md`, `evidence/SOURCES.md`
- `governance/independent-review.md`
- In `governance/hypothesis-evaluation.md`, lines 255–746: *Hypothesis verdict vocabulary*, *Direction and certainty*, *Evidence matrix*, *Source strength rubric*, *Derived verdicts*, *Mechanism, test type and system links*, and the closing sections.
- `research/hypotheses/HUM-3/card.md`, `matrix-premise.md`, `matrix-mechanism.md`, `matrix-remedy.md`.
- The four part-A briefs: P-2026-12 (`2026-he-enterprise-2x-mandate.md`), P-2025-11 (`2025-faros-ai-productivity-paradox.md`), P-2026-16 (`2026-linux-foundation-oss-genai-survey.md`) and P-2026-04 (`2026-chen-stratton-firm-production.md`, all 1147 lines).
- The three author records: preregistration, strength-rating and implementation, plus the work record, the CHANGELOG and memory diff, and the register.md diff.

**Read in part only** (the screening check you asked for):
- P-2025-10 brief, lines 95–215 (design, findings, "does not establish").
- P-2026-24 brief, lines 60–135 (design, findings, "not measured").
- P-2026-25 brief, lines 60–125.

Other briefs opened only to check for omitted rows:
- P-2026-26: the findings and bearing table, lines 158–275.
- P-2025-03: lines 128–175.
- P-2025-12, P-2026-09, P-2026-01, P-2026-02: grep for review-related text only.

## Commands and originals used

- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the register matches `research/hypotheses/`.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- `python3 tools/repository_intelligence.py ... verify`: fresh.
- Repository Gate against 95895fb: fails only on the work-record `independent_review` placeholder. You said this is expected, so it is not a finding.
- `python3 tools/rating_compare.py`, run on tables I extracted from the rating record: 18 rated by both, 16 agreed (88.9%), kappa −0.059, and the same two disagreements as the record states.
- `python3 -I` arithmetic: 3.1/1.5 = 2.07; 44.3/21.2 = 2.09; 3.1/2.09 = 1.48; −221.76/1208.23 = −18.4%; interval −690 to +247.

**Originals, numbers and E7:**
- **P-2026-12:** I opened the arXiv v3 HTML (I fetched it with `curl`; the text is in `/tmp/rv_a_dl/he.txt`, SHA-256 66ab9326b2e1f21021e0adc2bf585a76bc7638d5d508c15d7b90f8a57aaa3fb1). Verified in it:
  - PR volume 3.1×
  - "the pool of developers acting as reviewers grew only 1.5×, so the load per reviewer roughly doubled (2.0×)"
  - median PR size 35 to 61
  - human review 89% to 68%
  - automated review about 19% to about 84%
  - the "single time series ... report them descriptively" sentence
  - no funding or acknowledgements text anywhere in v3 (searched for "Acknowledg" and "funding")
  - E7 result from `python3 tools/claim_check.py evidence/primary/2026-he-enterprise-2x-mandate.md --source /tmp/rv_a_dl/he.txt`: numbers 107 found, 0 not found; quotes 17 found, 13 not found.
  - The 13 quotes not found: I hand-checked the two in my scope (brief lines 181 and 186). They are differences in how the converted text renders math markup and "~", not content differences. I did not examine the other eleven, which lie outside the HUM-3 use.
- **P-2025-11:** the report page, read through WebFetch (a helper-model reading, not a byte copy). It confirms "merge 98% more pull requests", "a 154% increase in average PR size", and the "no significant correlation" sentence. It gives no reviewer count. `claim_check`: not checked, because there is no plain-text copy.
- **P-2026-16:** the report page does not state the 64% or 59% figures. The PDF host is blocked in this session. **Unresolved:** I did not open the original PDF.
- **P-2026-04:** `fion.ac` is blocked in this session, and no copy is listed in `text-paths.txt`. **Unresolved:** I did not open the original PDF.
- **Card figures for P-2026-16 and P-2026-04** (59%, 64%, −221.8, SE 239.0, month 12) match their briefs, which earlier reviews confirmed against the originals. I did not re-open those originals myself, and `claim_check` was not run for either.
- **P-2025-10, P-2026-24, P-2026-25:** I did not open the originals. The briefs support the implementation record's screening statement.

## Checks that passed

**Premise matrix**
- **Premise rows, directions.** I accept all four directions: P-2026-12 `Supports`; P-2025-11, P-2026-04 and P-2026-16 `Cannot distinguish`.
- **Premise rows, strengths.** I re-derived every strength from the rubric and the E3 caps. All are `Weak` in both rater tables, except P-2026-12 premise, which is the E6 disagreement (see E6 resolution below). I confirmed each row against rater A, rater B and the matrix.
- **Independence families.**
  - `cmu-vasilescu-group` for P-2026-12 follows the brief's dependence note.
  - Faros, Jellyfish and Linux Foundation are separate, consistent with the briefs.
  - The one `Supports` row gives 1 supporting family.
- **Assessment line.**
  - Direction `Supports`, start `Moderate`, downgrades `indirectness` and `risk of bias`, certainty `Very low`, triangulated `no`, `derived: yes`.
  - Under E1 this derives `Provisional support`: one `Supports` row, no material contrary row, E2 not met, certainty below `Moderate`.
  - The pre-registration line (retrospective, `post hoc: none`) matches E5.

**Mechanism and remedy matrices**
- **Mechanism rows (P-2026-12, P-2026-04, P-2025-11, P-2026-16).** All four are `Cannot distinguish`/`Weak`; the derived verdict is `Open`, which matches the label. The strengths follow the rubric and E3: P-2026-04 and P-2025-11 are capped at `Weak`, and P-2026-16 is a survey with no comparison.
- **Remedy row (P-2026-12).** It is `Cannot distinguish`/`Weak`, because automated review is not a specified remedy compared with an unchanged workflow.
- **Mechanism direction judgment.** I considered whether the code-review rows should be `Supports`. The rows are the 89→68% coverage fall, substantive human review 39→21%, longer waits, and Faros's +91% review time. I accept `Cannot distinguish`. The card's own separating prediction needs scaling to content per receiver, none of these rows scales to it, and the card's own text treats these readings as made after the results were known. A `Supports` reading would give `Provisional support` at `Very low`, so someone should reconsider it once a scaled measure exists. The premise row and the mechanism rows are treated asymmetrically, which finding 2 covers.

**Card text**
- Every figure in the *Premise* paragraph, the "Waiting and coverage at code review" bullet and the premise method fields matches the briefs and, for P-2026-12, the original.
- The −221.8 (SE 239.0) per-PR size result is worded as "no significant change", not as no effect.
- The summary-of-findings and gap-map rows match the matrices: counts 1/0/3, 0/0/8 and 0/0/6; supporting families 1; test types `Straw in the wind` and `None available`.

## E6 resolution: P-2026-12 | HUM-3 premise (A: Moderate, B: Weak)

**I choose `Weak`.** The matrix already carries `Weak`, so no row changes. Reasons:

1. **The supporting measure is not a comparison.** The figures that carry the `Supports` direction (PRs per reviewer about 2.0×, median PR size 35 to 61) are, in the paper's own words, a "single time series ... report[ed] descriptively". They are not difference-in-differences outputs, and the brief's design note says so. Rater A's reasoning grants this, then applies the difference-in-differences design to the row anyway.
2. **The fit is indirect.** The pre-registration lists a count of changes per receiver, and the size of a change, as neighbours of the direct outcome, not as the outcome itself. Content per reviewer is never computed. Rule 1 (`Strong`) needs direct fit, and rule 2 needs either direct fit or a design that "would be Strong".
3. **Under the rubric read literally the "would be Strong" route fails.**
   - The series reports no uncertainty (precision).
   - There is no comparison group or concurrent control (confounding).
   - Adoption is self-selected in one firm.
   - The data are proprietary.
   - The paper has no funding or acknowledgements statement, which I verified in v3. That counts as a `Major concern`, as rater B said.
   - Any two major concerns remove the route, and several apply here, not only the funding one.
4. **Rule 3 therefore gives `Weak`.** It does not rest on the funding item alone.
5. **The verdict is unchanged either way.** Under E1 a `Supports` row counts at any strength.

**Assessment of the rating record as a basis for E6.**
- The second run is the rating of record. It is acceptable, with limits.
- The run-1 values rest on the author's recollection only, and the record says so and does not use them as evidence.
- The record also discloses that the author knew the run-1 values when starting run 2, and that the raters did not.
- Three of 18 pairs changed between runs.
- Cautious values were carried everywhere.
- Both raters are Claude-family models, and rater A is the reviewer's own model.
- The instability matters little for part A, because every part-A row is `Weak`. The one exception is the premise pair resolved above, and it cannot change a verdict.

## Findings (all non-material)

1. **Non-material. Resolved E6 pair is still described as unresolved.**
   - Files: `research/hypotheses/HUM-3/card.md` lines 169–174; `CHANGELOG.md` (the sentence "the two differences are unresolved and carry the more cautious value"); `governance/memory.md` ("Two blind-rating differences are unresolved (P-2026-12 premise, P-2026-13 remedy)"); the implementation record's open item 1; and the rating record's disagreements table.
   - Fix: record that the P-2026-12 premise difference is resolved at `Weak` by this review (reasons above). In card.md replace "The more cautious value, `Weak`, stands until the difference is resolved (E6)." with "The independent review of 2026-12-17 resolved the difference at `Weak` (E6): the series behind the 2.0 times is descriptive, has no comparison group or reported uncertainty, and fits the outcome only indirectly; the paper has no funding statement." Change the other places to say that only P-2026-13 (remedy) remains for the maintainer or the second reviewer.

2. **Non-material. The rule that separates `Supports` from `Cannot distinguish` in the premise matrix is not stated, and two of its supports are thin.**
   - Files: `research/hypotheses/HUM-3/card.md` lines 149–167, and the implementation record "Directions" paragraph.
   - **First point.** The paper does not define "the pool of developers acting as reviewers". The ratio 3.1 / 2.09 (authored PRs per active developer) is 1.48, close to the stated 1.5, which suggests, as my own derivation and not a paper figure, that the pool tracks active developers.
     - The 2.0× then differs little from the per-author counts in Faros (+98% merged PRs per developer) and Chen–Stratton (PRs per worker), which are entered as `Cannot distinguish`.
     - The original also reports "lines changed per developer-month increased faster than PR counts (+0.81 vs +0.57 log points)", a content-per-developer measure that the card does not use.
   - **Second point.** Linux Foundation maintainers' "increased contribution volume" (59%) is reported by the receivers themselves. The card's reason, "no count of receivers", does not fit that source well.
   - Fix: state the rule in the card in one sentence, for example "A row is `Supports` only where the source gives a reviewer-side count; the paper defines the reviewer pool only as 'the pool of developers acting as reviewers', and the ratio of 3.1 to the per-developer 2.09 is about 1.5, so this row adds little to the per-author rows."
   - Verdict and certainty are unaffected: all rows are `Weak`, a second family would still not triangulate, and `Open` would apply only if all four rows were `Cannot distinguish`.

3. **Non-material. The new summary and gap-map headings name a hypothesis ID.**
   - File: `research/hypotheses/register.md` lines 958 and 966, "### Summary of findings — HUM-3 (comprehension asymmetry)" and "### Evidence gap map — HUM-3 (comprehension asymmetry)".
   - The playbook says a summary of findings sits "under a heading that names no hypothesis ID". The validator does not check this, and review must. The C1 and C2 headings follow the rule.
   - Fix: rename to "### Summary of findings — comprehension asymmetry (cross-cutting card)" and "### Evidence gap map — comprehension asymmetry (cross-cutting card)". The validator does not use the heading text, and the table cells keep the IDs.

4. **Non-material. The record of considered-and-not-entered sources is incomplete for the mechanism matrix.**
   - File: `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md` lines 54–59.
   - Unlisted: P-2026-26 (Xia & Miller). Its brief records a no-review rate associated with a higher agentic burden (1.75, interval 1.01 to 3.04, from an exploratory model explaining 6% of the variation) and the authors' generation-review argument, which they say they do not measure.
   - Also unlisted: P-2025-03, P-2025-12, P-2026-09, P-2025-10 and P-2026-01, which are rows in the REV-1 mechanism matrix but not in the HUM-3 mechanism matrix.
   - All would be `Cannot distinguish`, so the verdict stays `Open`.
   - Fix: either add `Cannot distinguish`/`Weak` rows with the families used elsewhere (for example, Xia and Miller with a new family label), or add them to "Considered and not entered" with a one-line reason each. Keep the sentence that the screen was made by reading.
   - The screening statement for P-2025-10, P-2026-24 and P-2026-25 holds: none has a per-receiver measure. My reading of those three briefs was partial.

5. **Non-material. A stale sentence in the register's cross-cutting history.**
   - File: `research/hypotheses/register.md` around line 151, "three parts, each starting `Open`; this adds a card and assesses no evidence."
   - It is dated 2026-12-12 and now reads as the current state.
   - Fix: append "On 2026-12-17 #177 assessed the three parts: the premise has `Provisional support` at `Very low` certainty, and the mechanism and remedy stay `Open`." Rebuild the register afterwards.

6. **Non-material. The `start: Moderate` rationale is not explained.**
   - Files: `research/hypotheses/HUM-3/matrix-premise.md` and the implementation record, "Assessment lines".
   - The only `Supports` row is graded `Weak`, because its figures are a descriptive series. The start is `Moderate`, taken from the source's difference-in-differences design for authored PRs.
   - By the rule "best design among the rows that carry the direction" this is allowed. The certainty is `Very low` either way, because a `Very low` start would also end at `Very low`.
   - Fix: add one clause to the implementation record saying that start `Moderate` follows the source's design, that the supporting series is descriptive (carried by `indirectness`), and that the level would be the same with a `Very low` start.

7. **Non-material. Wording.**
   - File: `research/hypotheses/HUM-3/card.md` lines 251–252, "Not expected where changes get smaller or fewer are admitted."
   - Fix: "Not expected where changes get smaller or fewer changes are admitted."

## Outcome

**Confirmed** (part A). No material finding; the non-material findings above should be applied before merge.

Unresolved checks, not validated: the originals of P-2026-04 and P-2026-16 (could not be opened) and the P-2026-12 quote check (13 quotes not found: two hand-checked as markup differences, eleven not examined).
