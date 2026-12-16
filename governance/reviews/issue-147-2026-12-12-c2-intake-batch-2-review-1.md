# Issue #147, C2 intake batch 2 — independent review 1

Recorded by the author from the reviewer's report; findings are the
reviewer's, shortened in wording but not in substance.

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), clean read-only session
  without the author's notes or scripts. **Date:** 2026-12-12.
- **Head reviewed:** `2fb6145` on `issue-147-c2-intake-batch-2`, base
  `7ef572e` (batch 1 head).
- **Flow reviewed:** Flow A — Add source, for P-2025-16, P-2026-18 and
  P-2026-19.
- **Rules read:** `AGENTS.md` (competing explanations), the source strength
  rubric, the source hypothesis comparison template, and cards REQ-1, REQ-2,
  ALT-1, ALT-6b, H0-B, TST-1 and TST-2; the register entries K11, K18, K19 and
  K50; the batch 1 briefs for Broccia and Hymel.
- **Originals opened by the reviewer:** arXiv abstract pages and PDFs of
  2507.19113 (v1), 2608.17177 (v2) and 2611.20195 (v1), converted with
  `pdftotext` in both modes and read to the references; the abstract page and
  page count of 2608.25202 (K19). PDF sha256 prefixes match the implementation
  record.
- **Not opened:** publisher pages; the online appendix and replication
  packages; Tufano v1; the K19 text; figures as images.
- **Recomputed:** every quotation by script and by hand; all derived
  calculations in the three briefs, including the exact McNemar p of 0.0352;
  the search claims.

## Outcome

**Corrections required**

## Material findings

- **F1. Tufano, Repository interpretation.** "reaches significance only when
  five independent runs are pooled" is wrong. Table 2 gives +8.7% with
  p = 0.0352 at four runs and marginal significance (p = 0.0574) at three. The
  brief's own Source strength section and the bibliography entry say four and
  five. The findings bullet omits the three- and four-run results.
- **F2. Tufano and Onagh, AC-2.** The register gives the comparison for K18
  and K50 as "REQ-2 vs ALT-6b", and both sources compare a remedy with
  unchanged AI-assisted practice. Neither brief has an ALT-6b row or a reason
  it does not apply. Tufano reports the remedy's cost (tokens per uniquely
  detected bug +16.2%); Onagh shows the lighter remedy adding little (IRR 0.95
  [0.50, 1.82]) and reports no cost.

## Non-material observations

- **F3. Onagh.** "over-estimation … became under-estimation" implies change in
  one group; G1 and G3 are different participants.
- **F4. Onagh.** "the same class labels" holds for four of five classes in the
  G3 template; G2 also names constraints and assumptions and gained little.
- **F5. Onagh, Confounding.** The source says "planning and reflection", and
  that timing was the same across groups; it does not say extra planning time.
- **F6. Onagh, venue.** The replication address reads "ICSE2027", §XII speaks
  of archiving "upon acceptance", and v1 postdates ICSE 2026; these belong
  under "not confirmed". The implementation record presents the register's
  accurate observation as if it were an error.
- **F7. Onagh.** The ANOVA and the adjusted interval [0.24, 0.93] are not
  mutually consistent (reviewer's approximation from Table I: about [0.43,
  0.65]); the brief should say so and not imply the adjusted interval is the
  more reliable.
- **F8. Tufano.** "no person or independent record supplies the intended
  behaviour" is slightly overstated: the agent also reads requirements,
  docstrings, comments and call sites. The conclusion (no independent
  grounding) stands.
- **F9. Tufano, Confounding "No concern".** The extra phase and 38% more
  tokens could cause the gain apart from the contract's content; the authors
  name other scaffolding techniques as future comparisons (§7). Minor concern;
  the class does not change.
- **F10. Tufano, TST-2 row.** The card says "per total effort"; the row should
  name tokens per detected bug, unmeasured human effort and the agent
  baseline.
- **F11. Pasquale.** The semantic bullet lists only the two criteria on which
  the analysts lead or tie; GPT-4o is above the analysts on RC, PO and IC, and
  "no better meaning" rests on rejection rates one or two stories apart.
- **F12. Consistency.** Tufano REQ-2 `Context` against Onagh REQ-2 "Supports
  (partial)"; Pasquale REQ-1 "Supports (weak) for the precondition" against
  batch 1 Broccia REQ-1 `Context`; no strength labels on the Onagh rows, which
  all derive weak as indirect fits.
- **F13. Implementation record.** The register's K11 entry does mention the
  arXiv preprint; the register's K19 v4 date differs from arXiv by one day.

## Confirmed by the reviewer

Authors, affiliations, versions and dates; all quotations; the numbers taken
from Tables I, II and IV (Pasquale), 1 to 4 (Tufano) and I to V (Onagh); all
derived calculations; no nonsignificant result written as equivalence; states
in front matter and registry; registry, bibliography, index and changelog
entries not stronger than the briefs. Source strength: Pasquale descriptive
with three major concerns (weak); Tufano quasi-experimental with two (weak);
Onagh randomised with one (moderate for a direct fit, weak for the indirect
fits the brief has).

## Checks on `2fb6145`

- `python3 -m tools.repository_validator`: Repository contract passed.
- `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
- Repository Intelligence `verify`: context is fresh.
- Search claims re-run at `7ef572e`: confirmed.

## Human decision required

None for this round. Corrections are recorded in the
[implementation record](issue-147-2026-12-12-c2-intake-batch-2-implementation.md)
and go to a repeat review.
