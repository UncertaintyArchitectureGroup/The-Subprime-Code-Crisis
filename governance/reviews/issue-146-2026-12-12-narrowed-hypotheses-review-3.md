# Issue #146 — narrowed C1 hypotheses: independent review 3

PR: [#176](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/176), head `a5f5c3f`, delta `af33d67..a5f5c3f` (whole change `3d298f1..a5f5c3f` consulted for context).

This record is the reviewer's hand-back, transcribed by the author session;
recomputation details are condensed and every finding is kept.

- Primary agent: Claude Fable 5.2 session (author of `a5f5c3f`); earlier commits by an Opus 5.5 session.
- Independent reviewer: Claude Opus 5.5 (`claude-opus-5-5`), clean sub-agent session, read-only, no access to the author's notes or session. Disclosure: this is the same model as the session that wrote `80b9349` and `1c6ecaf`. It is not Claude Fable 5.2, so it meets the maintainer's condition; the delta under review was written by Fable 5.2.
- Scope: findings A–F and everything they touched in the register, `CHANGELOG.md`, the review-1 record correction, the work record, and both source strength marks tables against the eight briefs.
- Originals: not opened. `arxiv.org` (Kaufman et al.) and `www.nber.org` (w35275, Table OA8) were each tried once and refused by the proxy. Numbers and marks were checked against the reviewed briefs only. Random assignment in Kaufman et al. and the NBER OA8 cells stay unresolved; they are not validated.
- Numbers recomputed by script from brief values: Chen–Stratton month-12 and pooled percentages and intervals, commit pre-period slope +0.186 a month; NBER intervals, including common-sample releases 23.0–47.0 against commits 103.0 and PRs 112.4; Crupi 10.07%, 23.04%, 42.75%; Cihan 352 to 500 min (+42.0%), 366 to 187 min; He et al. 451 + 113 = 564. Every number in the changed text matches its brief.
- Checks on `a5f5c3f`: repository contract passed; evidence-state integrity passed; RI fresh; 230 unit tests OK.
- Model-diversity check for the cluster: `Model-diversity check unavailable`. This review is by a Claude-family model and does not satisfy the check.
- Review round: 3.
- Outcome: **Corrections required**
- Review date: 2026-12-12

## Status of review-2 findings

| # | Status |
| --- | --- |
| A | Fixed. |
| B | Fixed as worded; the new sentence contradicts the `Direct` fit given to P-2026-08 (finding 1). |
| C | Fixed. |
| D | Applied; one derivation is wrong. Re-derived independently: P-2026-04 `Weak` (selection and transparency are major whatever precision is marked); P-2026-01 `Moderate` under a lenient transparency reading (observation 2); P-2026-13 `Moderate`; P-2024-03, P-2026-12, P-2025-11, P-2025-10 `Weak`; P-2026-08 should be `Weak` (finding 1). |
| E | Fixed; the rationale no longer states the levels taken for each reason (observation 4). |
| F | Fixed for the records named. A similar verdict–certainty tension for REV-2 (tested AI review aids) is not recorded as raised (finding 2). |

## Findings

**1. P-2026-08 fit and strength contradict the card's own text (blocking).**
The proposition is that the aids "preserve review detection or judgment
accuracy at equal or lower review time". The primary-data paragraph says this
part is measured by neighbouring outcomes only, the certainty rationale names
Crupi under indirectness, and the brief says human comments are the reference,
not ground truth. Yet the marks table gives Crupi `Direct` fit, while Kaufman,
whose judgment accuracy the proposition names, is `Indirect`. Crupi is a
comparison that is neither randomised nor quasi-experimental, with one major
concern and indirect fit: rule 3 gives `Weak`. Fix: mark P-2026-08 fit
`Indirect` and strength `Weak` in the marks table and the matrix; mark
P-2024-03 fit `Indirect: PR closure time, not review time or detection`;
reword the outcome cells of the summary and gap-map rows to name the needed
outcome and its neighbours; replace the Kaufman sentence under the marks table
with one that states both changes and that the `Weakens` direction rests on
one `Moderate` row and two `Weak` rows; record the change in the next
correction record. The verdict and the assessment line do not change.

**2. REV-2 (tested AI review aids) verdict–certainty tension not recorded as
raised (non-blocking; required record).** `Weakened / rejected within scope`
at certainty `Very low` is tenable under the vocabulary, but after finding 1
it rests on one indirect `Moderate` row. For COD-1 the maintainer kept the
weaker verdict when one row derived `Weak`, so the same question arises. The
playbook says such a tension is raised for the owning cluster, not resolved by
editing either. Fix: record it as raised to the maintainer, with the date.

## Non-material observations

1. P-2026-04 precision `M` rests on the hypothesis-specific contrast, which is a fit judgment; `m` with the contrast moved to the fit cell is cleaner. Derived `Weak` is unchanged.
2. Transparency is marked unevenly: Crupi and Cihan get `M` for "not stated in the brief", NBER gets `m` with no stated code availability. A strict reading would make P-2026-01 `Weak`; verdict, start and certainty would not change. One stated rule should apply to all three.
3. NBER is labelled quasi-experimental; its brief says it remains an observational design (matched event study). Strength and start are unaffected.
4. The REV-2 (tested AI review aids) rationale omits the levels taken per reason.
5. Marks lack source locators; several cells are a bare letter; the Faros row marks three of five grey items. The briefs still need `Source strength` sections when next reviewed.
6. Kaufman's design class is not named in the marks table.
7. The same source carries different strengths in two matrices of one hypothesis (P-2026-13 in REV-2; P-2026-04 in COD-1). The rubric allows earlier rows to keep their strength; #146 owns the follow-up to re-derive them.
8. No other leftover found: card text, labels, assessment lines, summary rows, gap-map counts, system model, verdicts-by-function tables, assessment history and CHANGELOG agree.
9. The work record correctly keeps `Review unavailable`. This is the third `Corrections required`; under the round limit the remaining findings go to the maintainer, who decides whether to correct, accept with a recorded limit, or stop. A maintainer acceptance is not `Confirmed`.

## Human decision required

The maintainer decides after this third `Corrections required` outcome. Before
any merge the maintainer also decides on `Model-diversity check unavailable`
for C1 and receives the REV-2 verdict–certainty point (finding 2). No
correction from this round is applied in the commit that adds this record.
