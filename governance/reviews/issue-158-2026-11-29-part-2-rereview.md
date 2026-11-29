# Issue #158 (part 2) — independent re-review of correction round 1 (Chen–Stratton wording; REV-1 proposal condition; P-2025-02 proposed final verification)

Date: 2026-11-29. Owning issue: [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158).
Candidate: branch `issue-158-flow-c-part-2`, head
`3a7a640daef356db1da490722d7a5d0aa50da1c5`, base `main` at `c56bd54`.
Reviewed object: exactly `git diff 8aff2a6 3a7a640` (9 files). The
[first review](issue-158-2026-11-29-part-2-review.md) covered
`git diff c56bd54 8aff2a6` and returned `Corrections required`; it is not
repeated here. Author's response: "Correction round 1 (2026-11-29)" in the
[part 2 implementation record](issue-158-2026-11-29-part-2-implementation.md).

This is a pre-merge candidate review. It does not state that anything is merged
or ready for merge, and it sets no state. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of commits `e303acd`, `8aff2a6` and `3a7a640` and of the implementation record, including its correction section.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change, the corrections or the first review.
- **Reviewer model ID and session:** `claude-fable-5-2`. Separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`.
- **Access to the author's notes or session:** none. Inputs: the committed tree, the first review record, the implementation record with its correction section, the work record, and the launching brief (scope, the source passages to check, the checks to run).
- **Flow reviewed:** Flow C, correction delta only, for P-2026-04; the same-PR final verification condition for P-2025-02 on the new head.
- **Originals opened by the reviewer:** `/tmp/src/jellyfish.txt` (maintainer-supplied text extract of the 19 November 2026 Chen–Stratton edition), SHA256 `dbd7eea48b51c6f2b89612e0459b3c7013ad024110c2a06d4f43318b7e0fb32e`, matches; 5,646 lines. Read with `grep`, `sed` and `awk` only; nothing in that directory was executed. The PDF was not available, so no plot was inspected. The METR PDF was not reopened: the delta changes no P-2025-02 file or use.
- **Numbers recomputed:** none needed. The delta adds locators, quoted strings and one already-reviewed figure (p = 0.624) and changes no estimate.
- **Outcome:** `Confirmed`
- **Discrepancies found:** none that requires correction. Three observations are listed under *New findings*.
- **Corrections completed:** none by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** unchanged. The maintainer's decision on the conditional REV-1 proposal remains open; the route to the 19 November PDF (plots) remains open.
- **Review date:** 2026-11-29.

## Scope

| File in `git diff 8aff2a6 3a7a640` | Treatment |
| --- | --- |
| `README.md` (l.19 and the firm-production evidence row) | Read in full; checked against the extract |
| `evidence/SOURCES.md` (P-2026-04 scope cell) | Read in full; state cells compared |
| `evidence/primary/2026-chen-stratton-firm-production.md` (7 hunks) | Read in full; every new statement checked against the extract |
| `report/01_the_illusion.md` (l.42, l.404, l.406, l.408) | Read in full; checked against the extract |
| `report/appendices/mechanism-hypotheses.md` (E-CHEN-STRATTON; Code and Review "Assessment after #158 (part 2)") | Read in full; checked against the extract; matrix rows compared |
| `governance/reviews/issue-158-2026-11-29-part-2-implementation.md` (COD-1 and REV-1 reasons, proposal condition (b), new correction section) | Read in full |
| `governance/work-records/2026-11-29-issue-158-flow-c-part-2.toml` (comment only) | Read; `independent_review` value is unchanged (`"Corrections required"`) |
| `governance/reviews/issue-158-2026-11-29-part-2-review.md` (added) | The first review record itself; not reviewed. Its SHA256 `bf42ad53…b0a568` equals the hash recorded for it in `agent-context.json` |
| `governance/repository-intelligence/agent-context.json` | Sanity check only: the digest, seven changed file hashes, the P-2026-04 `can_support` text and the two entries for the first review record are the expected consequences of the files above; `verify` reports the context fresh |

No file of P-2025-02 is in the delta: `evidence/primary/2025-metr-task-horizon.md`,
`report/02_broken_mechanics.md` and `REFERENCES.md` are untouched, and the
`README.md` and register hunks change only Chen–Stratton text.

## Source passages checked

Page numbers are the printed numbers that follow each page's text in the extract.

| Statement in the delta | Extract | Result |
| --- | --- | --- |
| Authors assess parallel trends "by examining pre-period coefficients, displayed in the results" (p.30) | l.1399–1400: "We assess the parallel trends assumption empirically by examining pre-period coefficients, displayed in the results of the sections below."; page 30 | Exact |
| Pre-trend test result stated in the text only for added lines, p = 0.624 (§4.4, p.32) | l.1462 "all show flat pre-periods"; l.1472 "evidence of pre-trends (𝑝 = 0.624)"; page 32. No other "pre-trend", "pre-period" or "parallel trends" statement about completion, employment or a review outcome occurs in the text | Confirmed |
| Figures 4–5 and 7A–B plot from month −8 (pp.52–53, 55) | Figure 4 A–D (l.2290–2326, page 52), Figure 5 A–B (l.2336–2358, page 53), Figure 7A "Time from submission to merge" and 7B "Size of backlog" (l.2426–2442, page 55): each axis reads "-8 -6 -4 -2 0 2 …". Notes call them event studies | Confirmed. That coefficients are drawn at those months follows from the axis and the p.30 sentence; the extract cannot show them, as the delta says |
| Figure 7C–D has no pre-period | l.2443–2478: Panels C and D have category axes ("Time in backlog", "Time in active review", "% blocked", "% with a comment", "Comments per PR"); notes: "Panels C and D display 𝛽̂12, with its 95% confidence interval" | Confirmed |
| Bug reports: §4.5, p.34; App. Figure A12, p.80 | §4.5 starts l.1536; the bug-report paragraph is l.1567–1572 ("We do not observe a significant change in quality after either tool's adoption"), page 34. Figure A12 l.3398–3422, page 80; Panel B: baseline 1.09, β12 = −0.06 (s.e. 0.15); axis from −8 | Confirmed |
| §5.4: "test whether it is equal across groups" (pp.39–40) | l.1767–1774: "In the heterogeneity figures, we report 𝛽̂ᵍ_last — the effect in the final month of the event window — as a percent of each group's pre-adoption mean, and test whether it is equal across groups."; the sentence crosses pages 39–40; §5.4 heading l.1744 | Exact. No test result appears in the text |
| App. G.2 moments (p.108) | l.4968–4973: "We measure the six elements of ̂𝑚 … For the percent changes, we estimate them from the last post-period of the event study. For the rates, we estimate them from the slope of the event study (i.e., based on the last and first post-periods of the event studies). Finally, for the change in bug rate, we simply take the change in levels."; page 108; G.2 heading l.4890 | Confirmed |
| "Pooled β" is printed and not defined; other uses "the pooled specification" (p.33) and "the pooled estimates" (Figure A9 notes) | "Pooled β = …" occurs 50 times, always in a figure's statistic line. `grep -i '\bpool'` finds two other lines: l.1531 "the overidentification test in the pooled specification" (page 33) and l.3330 "taking the pooled estimates from our paper" (Figure A9 notes, page 77). No definition | Confirmed (see observation N1) |
| Pooled values used: merge time +1.09 days on 3.56 (about 31%); PRs +0.79 on 4.83 (about +16%); issues +0.16 on 2.55 (about +6%) | Figure 7A l.2434; Figure 3 l.2280; Figure 4B l.2308 | Unchanged from `8aff2a6`; match |

## Resolution of the first review's findings

The first review numbers its corrections 4 to 8 and one addition under 9.

| Finding | Resolution on `3a7a640` |
| --- | --- |
| 4 — pre-period wording | **Resolved.** Every listed location now separates what the text states from what could not be inspected: chapter 1 l.42 and l.408; `README.md` l.19 and the evidence row; `evidence/SOURCES.md` scope cell (short form, as the review allowed); register E-CHEN-STRATTON, Code card and Review card; the brief's identification paragraph, *Limitations* and ALT-5 bearing; the record's COD-1 and REV-1 reasons. Each says that a result is stated only for added lines, that the Figure 7A–B (and, where relevant, Figures 4–5) pre-period coefficients are plotted but not inspected from the extract, and that only the Figure 7C–D decomposition has no pre-period. No location still says the paper has no pre-period evidence for review outcomes. C2's ALT-5 row is unchanged, which the first review permitted. |
| 5 — "much smaller" | **Resolved.** Chapter 1 l.42 reads "smaller and statistically uncertain". The remaining "much smaller" in the brief (l.811) is the quoted #87 treatment of the 4 August edition, in a history section. |
| 6 — "averaged over the post-adoption months" | **Resolved.** No current use says "averaged over" or "pooled over the post-adoption months". `README.md` l.19, chapter 1 l.42, l.404, l.406 and the two register passages say "pooled post-adoption coefficient(s)". The brief's units note says the statistic is printed as "Pooled β" and not defined, and *Reporting ambiguities* item 8 records it. |
| 7 — bug-report locator | **Resolved.** Chapter 1 l.406: "Figure 7, p55; §4.5, p34; App. Figure A12, p80; source measures". |
| 8a — tercile test | **Resolved.** The heterogeneity bullet quotes "test whether it is equal across groups" (§5.4, pp.39–40) and says the results are not readable from the extract. |
| 8b — moments | **Resolved.** *Model* describes the six moments as App. G.2 does (p.108). |
| 9 — REV-1 proposal, condition (b) | **Resolved.** Condition (b) now requires both P-2026-04 and P-2026-12 to be Reviewed brief / Verified. The registry row of P-2026-12 on this head is Reviewed brief / Needs re-verification / —, as the record says, and the Review matrix lists P-2026-12 as `Supports` / `Moderate` / `cmu-vasilescu-group`. The proposal is still not implemented. The advisory part of finding 9 was not required. |

## Unchanged items confirmed

- **Numbers.** The delta changes no estimate, SE, baseline, percentage or
  interval. New numerals are locators (p.30, pp.39–40, p.108, §4.5 p34, Figure
  A12 p80, month −8) and the already-reviewed p = 0.624; each was checked above.
- **States.** `evidence/SOURCES.md` changes one scope cell. P-2026-04 stays
  Needs re-review / Needs re-verification / —. No brief front matter changes.
- **Verdicts and matrix rows.** The register hunks are prose in E-CHEN-STRATTON
  and in two dated assessment paragraphs. No table row, verdict, direction,
  strength or family label is in the delta.
- **P-2025-02.** No file or use of P-2025-02 changes.
- **Work record.** Only the comment changes; `independent_review` still reads
  `"Corrections required"`, which correctly describes the first review.

## New findings

No required correction. Three observations, none of which blocks the outcome:

- **N1 (brief, *Reporting ambiguities* item 8).** "Every event-study figure
  prints 'Pooled β = …'" is slightly broad. Appendix Figure A8 (two-stage least
  squares, per adopting worker, p.76) prints "Pooled θ = …" beside θ16 and θ12,
  and it is likewise undefined. The item's conclusion (the pooled statistic is
  not defined; whether it includes the binned tail is not stated) is unaffected.
  Related: the notes to Appendix Figure A20 (p.88) describe a
  difference-in-differences estimate that "compares months 0 to 16 after
  adoption … with the eight months before adoption", with months outside the
  window as separate indicators. That describes Figure A20 only and does not
  define "Pooled β", but it is the nearest description of a pooled design in the
  extract and could be cited in item 8 when the brief is next edited.
- **N2 (register C2, ALT-5 row).** The row keeps "a pre-trend check is reported
  only for added lines". The first review left this row to the author, and its
  second clause is accurate. For consistency with the corrected wording, it
  could read "stated in the text" when the row is next edited.
- **N3 (implementation record, *Per-use audit trace*).** The "Action (after)"
  cells keep the pre-review wording; the correction section says so and names
  the affected rows. This is an acceptable way to keep the trace.

## P-2025-02: same-PR final verification on this head

The first review found no correction needed for P-2025-02 (its findings 1–3) and
withheld confirmation only because the head as a whole needed corrections. On
`3a7a640`:

| Condition ([status model](../status-model.md#same-pr-final-verification)) | Result |
| --- | --- |
| 1. Every correction is in the head; completion gates pass | The corrections of findings 4–9 are in `3a7a640`. Checks below pass. The Repository Gate fails only on the work-record value, which condition 3 sets after review |
| 2. Head carries the proposed state and date in registry and brief | Registry row: Reviewed brief / Verified / 2026-11-29. Brief front matter: `evidence_review = "Reviewed brief"`, `integration_audit = "Verified"`, `last_verified = "2026-11-29"`, `independent_review = "Confirmed"`. `Current use` matches between registry and brief (`README.md`, `report/02_broken_mechanics.md`, the register, `REFERENCES.md`). Against `main`, the registry row differs only in the three state cells |
| 2. Review is `Confirmed` for this exact head, state and date | The P-2025-02 content was reviewed in full on `8aff2a6` without correction; `git diff 8aff2a6 3a7a640` contains no P-2025-02 file and no change to a P-2025-02 use; this re-review's outcome for `3a7a640` is `Confirmed`. The review date equals the proposed date, 2026-11-29 |
| 3. Head up to date with `main` | `origin/main`, local `main` and the merge base are all `c56bd54`; `git ls-remote origin refs/heads/main` returned `c56bd54` at review time |

So the proposed Reviewed brief / Verified / 2026-11-29 for P-2025-02 meets the
rule on this head, subject to the remaining steps that this review cannot
perform: only a record-only commit may follow (this record, the work record's
`independent_review` value, regenerated Repository Intelligence); the diff from
`3a7a640` to the final head must contain nothing else; and the PR must be merged
with a merge commit while `main` is still `c56bd54`.

## Checks run

All on head `3a7a640`, with `PYTHONDONTWRITEBYTECODE=1`, before this record was
added. The working tree was clean before the checks and after them.

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Repository Intelligence context is fresh |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` (additional) | Failed with one issue, as designed before the record-only commit: "Verified transition introduced for P-2025-02 requires work record independent_review = "Confirmed"" |

## What the outcome covers

`Confirmed` applies to head `3a7a640`: the corrections required by the first
review are made, each new statement matches the text extract, no number, state,
verdict or matrix row changed in the delta, and no new error was found. Together
with the first review's findings 1–3, it covers the proposed P-2025-02 state and
date on this head.

It does not cover: the Chen–Stratton plots (not inspectable from the extract, so
P-2026-04 correctly stays Needs re-review / Needs re-verification / —); the
conditional REV-1 proposal, which is the maintainer's decision; and anything
added after `3a7a640`. This record sets no state and does not say the branch is
ready for merge.
