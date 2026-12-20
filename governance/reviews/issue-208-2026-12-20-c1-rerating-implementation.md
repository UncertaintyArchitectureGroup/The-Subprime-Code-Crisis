# Issue #208, AC-7 — blind re-rating of the C1 evidence matrices from the checklists (implementation record)

Date: 2026-12-20. Owning issue: [#208](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/208), AC-7.
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-208-c1-rerating`, from `main` at `52fde9c`.

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

**Current state after the first review (2026-12-20).** The sections from *What was done* to *Least-sure judgments* describe the change as first submitted (head `c39b421`). Where they differ from the section *First independent review and corrections* below, that section is current: ten rows change strength, not eight; P-2026-13 is `Weak` and P-2026-14 `Moderate`; eight briefs, not three, carry superseded dated matrix values; both REV-2 matrices are `Not assessed`; open points 1 and 2 are resolved by the reviewer. The section *Automated review finding on rater B, and a third rater* below is also current: there are three raters of record (18 sessions); the declaration's 'twelve sessions of record' and the 'rated twice, blind, on two models … 69 of 69' statement in *What was done* describe raters A and B as first submitted.

Author: thread session, model ID `claude-fable-5-2` (hypothesis-steward work;
the role's assigned model is `opus`, and the session that ran the earlier #208
work continued).

## Start-of-work declaration

- Active issue and live master plan: #208; #143.
- Role: hypothesis-steward for the matrices; the `strength-rater` role ran the
  ratings (twelve sessions of record and three discarded ones).
- Maintainer approvals: the maintainer approved #208 and its order of work
  ("Так роби", "Роби далі", 2026-12-17) and agreed to AC-7 ("Так звісно",
  2026-12-17).
- Selected primary flow: hypothesis assessment under
  `governance/hypothesis-evaluation.md` (E1, E6); no source state changes and
  no new search.
- Files in scope: the matrix files of COD-1, REV-1 and REV-2 under
  `research/hypotheses/`; `research/hypotheses/nodes/COD.md` and `REV.md`;
  `research/hypotheses/register.md` (one summary row); the generated
  `report/appendices/mechanism-hypotheses.md`; the rating record; this record;
  the work record; `CHANGELOG.md`; `governance/memory.md`; RI output.
- Source IDs in scope: the 26 sources the nine C1 matrices cite (states
  unchanged; all `Verified`). No brief is edited.
- Evidence review required: No (no source or brief changes). Integration
  audit: the register is a non-resetting `Current use` path (`AGENTS.md`, M2).
- Content synchronization assessment required: Yes.
- Independent reviewer: arranged after this record (independent-reviewer role,
  `sonnet`).
- Mandatory reading done: `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`,
  `governance/hypothesis-evaluation.md` (*Source strength rubric*, *Derived
  verdicts*), `governance/independent-review.md`, the nine matrix files, the
  Code, Review and Test cards, the earlier rating records
  (`issue-181-2026-12-16-strength-rating.md`,
  `issue-177-2026-12-17-hum3-strength-rating.md`) and the checklist of each of
  the 26 briefs.

## What was done

1. All 69 rows of the nine C1 matrices were rated twice, blind, on two models
   (claude-sonnet-5-5 and claude-opus-5-5) from sanitized copies of the briefs
   with their checklists and from scopes restating the cards. Materials,
   blindness, the scopes text, both tables, the discarded sessions and the
   limits are in the
   [rating record](issue-208-2026-12-20-c1-strength-rating.md).
   `python3 tools/rating_compare.py`: 69 of 69 agree.
2. Eight rows change strength (table in the rating record): P-2026-01 to
   `Weak` in both COD-1 matrices; P-2026-02, P-2025-01, P-2025-13 and
   P-2026-10 to `Moderate` in COD-1 (correct accepted useful change), all
   `Cannot distinguish`; P-2026-12 to `Weak` in REV-1 (demand/capacity
   mechanism); P-2026-08 to `Weak` in REV-2 (specified combination).
3. One row keeps the more cautious value against a conditional agreed value:
   P-2026-14 in COD-1 (correct accepted useful change) stays `Weak` (rating
   record, *Resolution*). This is the author's reading and is put to the
   reviewer.
4. Verdicts were derived again by the validator. No verdict label changes.
   REV-2 (specified combination) has no material contrary row left, so its
   assessment line takes the form `direction: Open · certainty: Not assessed`,
   its pre-registration line is removed (E5 asks for it on assessed matrices
   only; COD-2 and TST-1 carry none), and its summary-of-findings row shows
   `Not assessed`, `—`, `—`.
5. The Code and Review cards gain three dated paragraphs that state the
   changes and mark the earlier `Moderate` mentions and the 2026-12-12 marks
   tables as history. No earlier paragraph is rewritten.
6. The register was rebuilt (`python3 tools/hypothesis_register.py build`).

## What did not change, and why it matters

- **REV-2 (tested AI review aids), P-2026-13 stays `Moderate`.** #208 named
  this row as one that "would derive `Weak`". That expectation rested on the
  2026-12-12 judgment that its fit is indirect. Both blind raters judged the
  fit direct for this part, each calling it the closest call. The matrix
  therefore keeps one material contrary row and its graded `Open` at
  `Very low`. If the reviewer or the maintainer reads the fit as indirect, the
  row is `Weak` and the matrix takes the ungraded `Open` form; the verdict
  label is `Open` either way.
- The scopes given to the raters list "judgment of single generated assertions
  outside review" as a neighbouring measure for this part, from the card's own
  wording. Both raters saw that line and still judged the comparison direct,
  because the part's statement includes "judgment accuracy". The tension is in
  the card, not introduced here.

## Content synchronization assessment

- Report: the generated register changes (eight cells, one assessment line,
  one pre-registration line removed, one summary row, three card paragraphs).
  No chapter text relies on a changed strength: `report/01_the_illusion.md` and
  `report/02_broken_mechanics.md` name no row strength.
- Evidence: no brief is edited. Three briefs state dated matrix values that
  are now superseded: P-2026-01 (line 16, COD-1 `Supports` / `Moderate`),
  P-2026-08 (lines 16 and 224, REV-2 `Weakens` / `Moderate`) and P-2026-12
  (lines 16 and 367, REV-1 mechanism `Cannot distinguish` / `Moderate`). They
  are dated "after #146 (C1), 2026-11-29" and are left for each brief's next
  Flow C, on the precedent of P-2026-04 (2026-12-16); `governance/memory.md`
  records this.
- Source registry, indexes, references, protocols, doctrine, governance rules:
  unchanged.
- History: `CHANGELOG.md` and `governance/memory.md` gain one entry each.

## Open points for the maintainer (not changed)

1. Fit of Kaufman et al. (P-2026-13) to REV-2 (tested AI review aids): direct
   (both raters; row `Moderate`) or indirect (2026-12-12 marks; row `Weak`).
2. P-2026-14 in COD-1 (correct accepted useful change): `Weak` (kept) or the
   raters' conditional `Moderate`. The brief's Flow C note is still open.
3. The rule-2 clause gives `Moderate` to four `Cannot distinguish` rows whose
   sources measure something else well. This is the rule as written; whether a
   `Cannot distinguish` row should carry a strength above `Weak` is a question
   about the rubric, not decided here.
4. The reading questions left with PR #216 and PR #217 carry into these
   values, since the raters took the checklist marks as written.
5. COD-1 now has no `Moderate` supporting row in either matrix. The verdict
   stays `Provisional support` under E1. The report's wording about COD-1 was
   not reviewed for tone against this.
6. P-2025-13 (Chen et al.) is `Moderate` in COD-1 (correct accepted useful
   change) only while its conflict-of-interest mark is `Minor concern`; the
   All Hands AI question left with PR #216 decides it (review 1, finding 6).

## Least-sure judgments

- The result named for each per-result checklist (rating record, table). The
  P-2026-12 rows in REV-1 (demand/capacity mechanism) and REV-2 (tested aids)
  also draw on quality proxies that the checklist does not class separately.
- Discarding three rater A sessions for incomplete reading and running them
  again. The values of record match the discarded ones on 29 of 30 pairs; the
  one that differs is P-2026-14 above.
- Removing the pre-registration line from REV-2 (specified combination).

## First independent review and corrections (2026-12-20)

[Review 1](issue-208-2026-12-20-c1-rerating-review-1.md) (claude-sonnet-5-5,
head `c39b421`): `Corrections required`. The sections above describe the change
as first submitted; where they differ from this section, this section is the
current state.

1. Material: P-2026-13 in REV-2 (tested AI review aids) is `Weak`, not
   `Moderate`. The reviewer resolved the fit as indirect under E6. Applied: the
   row, the assessment line (`Not assessed`), the pre-registration line
   (removed), the summary row, the Review card paragraph and the
   verdicts-by-function cell, with the reviewer's texts.
2. Non-material: P-2026-14 in COD-1 (correct accepted useful change) is
   `Moderate`, not `Weak`. The reviewer resolved it under E6 and noted that the
   author's own choice does not satisfy E6. Applied: the row and the Code card
   paragraph, with the reviewer's text.
3. Material (a count): the briefs with superseded dated matrix values are
   eight, not three: P-2026-01 (COD-1 `Moderate`), P-2026-08 (REV-2
   `Moderate`), P-2026-12 (REV-1 mechanism `Moderate`), and P-2026-02,
   P-2025-01, P-2025-13, P-2026-10 and P-2026-14 (COD-1 `Weak`, now
   `Moderate`). The P-2026-13 brief states REV-2 `Weak`, which matches the
   matrix again. Corrected in the work record and `governance/memory.md`; the
   "Evidence" bullet above is superseded by this item.
4. Non-material: the sentence about "one `Moderate` row and one `Weak` row" in
   the Code card is marked as history, with the reviewer's sentence.
5. Non-material: two named results did not match the cards' text (P-2026-12 in
   COD-2; P-2025-12 in TST-1 and REV-1 mechanism). The reviewer's sentences are
   added to the rating record; no value changes.
6. Observation: P-2025-13's `Moderate` depends on the conflict-of-interest mark
   for All Hands AI, which the brief says "develops OpenHands", the tool
   studied. If the maintainer counts that as a seller of tools of the kind
   studied, the mark becomes `Major concern` and the row `Weak`. Added to the
   open points; no verdict depends on it.

State after the corrections: ten rows change strength against `main` (the
eight above, P-2026-13 and P-2026-14); no verdict label changes; both REV-2
matrices are `Open` in the ungraded form. Open points 1 and 2 above are
resolved by the reviewer, and the maintainer may overrule either. A sentence
is added to the register's status paragraph (`research/hypotheses/register.md`)
dating this change.

## Second independent review and the maintainer's decision (2026-12-20)

[Review 2](issue-208-2026-12-20-c1-rerating-review-2.md) (claude-sonnet-5-5,
head `d54a83a`): `Corrections required`. It confirms every matrix value, agrees
with both resolutions of the first review and finds the six findings applied.
Two findings: (1, material) a sentence in the Review card still described
REV-2 (tested AI review aids) as graded at `Very low`; (2, non-material) this
record kept its first-submitted statements with the warning only at its end.

This was the second `Corrections required`, so the maintainer decided. On a
decision card on 2026-12-20 the maintainer chose "Fix, then one short check".
Both fixes are applied with the reviewer's texts: the parenthetical in
`research/hypotheses/nodes/REV.md` and the paragraph *Current state after the
first review* near the top of this record. The reviewer's optional rewrite of
the Evidence bullet is not applied; the bullet is marked as superseded.

## Automated review finding on rater B, and a third rater (2026-12-20)

After the third review (`Confirmed` for head `d7828b9`), the automated review
of PR #218 raised one finding: rater B ran on claude-opus-5-5, a model that
authored C1 rows, so the second rating does not meet the non-author condition
of E6 and of `AGENTS.md`, *Reviewer model*. The finding is correct; the rating
record had disclosed the authorship but still used the model.

What was done: all 69 pairs were rated a third time on claude-haiku-5-5
(rater C, six sessions, same prompts, copies and scopes). Rater A against
rater C: 67 of 69 agree, kappa 0.818. The two differences are the two pairs
review 1 resolved. Rater C gives P-2026-13 for REV-2 (tested AI review aids)
`Weak`, the reviewer's value. Rater C gives P-2026-14 for COD-1 (correct
accepted useful change) `Weak` on the initial-task reading and says the
extension reading would derive `Moderate`; the matrix holds `Moderate`, the
reviewer's choice of reading. No matrix value, verdict, card text or register
text is changed. Changed files: the rating record (the paragraph *Third rater* at the top, *Outcome*,
*Resolutions*, *Limits*, a new section with rater C's tables), this record,
the work record, the change log entry, `governance/memory.md` and the
regenerated index.

Open for the maintainer: haiku is not a model `research/models.yaml` names for
the `strength-rater` role; and the two reviewer-resolved rows stay open as
before.

Because these edits follow a confirmed head, a fourth, short review is
requested for them.

## Fourth independent review and the maintainer's decision (2026-12-20)

[Review 4](issue-208-2026-12-20-c1-rerating-review-4.md) (claude-sonnet-5-5,
head `8e63236`): `Corrections required`. It confirms every matrix value and,
for the two rows on which raters A and C differ, chooses the values the
matrices hold (`Weak` for P-2026-13 in REV-2 (tested AI review aids);
`Moderate` for P-2026-14 in COD-1 (correct accepted useful change), with lower
confidence). One material finding: three card paragraphs still said the two
raters agreed on every row. Five non-material findings; it leaves the use of
haiku to the maintainer.

This was the third `Corrections required` on this change, so the maintainer
decided. On a decision card on 2026-12-20 the maintainer chose "Fix, then one
short check"; the card said that both of its options accept haiku as the third
rater unless the maintainer says otherwise. Findings 1, 2, 4, 5 and 6 and the
optional parts of findings 1 and 3 are applied with the reviewer's texts
(commit `88d875f`): the paragraphs in `research/hypotheses/nodes/COD.md` and
`research/hypotheses/nodes/REV.md`, the rebuilt register, the rating record,
this record and the change log entry. The optional sentence of finding 6 on 52
commits is not applied. No matrix value changes.

## Checks run on this head

Recorded in the work record and the PR after the final commit.
