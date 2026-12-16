# Issue #177 — HUM-3 card: independent review 1 and correction round 1

PR: [#178](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/178), head `85ff598` (base `3d298f1`).

The review part is the reviewer's hand-back, transcribed and condensed by the
author session; every finding is kept. The disposition column is the author's.

- Primary agent: Claude Fable 5.2 session, author of `85ff598`.
- Independent reviewer: Claude Opus 5.5 (`claude-opus-5-5`), clean sub-agent session, read-only, no access to the author's notes. A different model from the author, in the same Claude family.
- Flow reviewed: hypothesis definition under `governance/hypothesis-evaluation.md`; a new cross-cutting card with three parts, each `Open`; no Flow A–E.
- Materials: `AGENTS.md`, the hypothesis-evaluation and independent-review playbooks, templates, `TERMINOLOGY_AND_ATTRIBUTION.md`, the status model, the neighbouring cards and ALT cards, the briefs for P-2026-12, P-2025-11, P-2025-02, P-2026-13, P-2026-16, P-2026-14 and P-2026-15 (registry rows and register text for P-2026-04 and P-2026-05), the R0 discovery report and candidates, issues #146–#149 and #177.
- Originals opened: none (the proxy refused `arxiv.org`). Source statements were checked against the reviewed briefs and the registry only.
- Numbers recomputed: 3.1 / 1.5 = 2.07; Kaufman's comment-condition means 105.3–114.5 s against 94.3 s.
- Full-check scope: every sentence of the card and its handoff table, both added notes, the CHANGELOG entry and the work record.
- Checks on `85ff598`: repository contract passed; evidence-state integrity passed; RI fresh; 230 unit tests OK.
- Model-diversity check: not applicable; no verdict of `Provisional support` or above is assigned.
- Review round: 1.
- Outcome: **Corrections required**
- Review date: 2026-12-12

## Findings and disposition

| # | Finding | Disposition in correction round 1 |
| --- | --- | --- |
| B1 | The R0 claim is broader than R0 supports: the general shift of the constraint is public from 2023; review-specific statements are located from 2025. | Applied with the reviewer's wording. |
| B2 | Part 1 names no rival; ALT-3 and ALT-5 challenge the premise but sat under part 2. | Applied: ALT-3 and ALT-5 under part 1; part 2 keeps ALT-1, ALT-2 and ALT-5 for the response. |
| B3 | Circular exposure in part 2: active checking time was both exposure and outcome. | Applied: exposure is volume against available checking time recorded beforehand. |
| B4 | The forced choice left out displaced work, and "no adequate substitute" had an escape route. | Applied: four responses including displaced work (link to HUM-2); the precondition is judged from the workflow beforehand; the falsifier requires unchanged active checking time. |
| B5 | Predictions 1 and 2 did not discriminate as stated. | Applied with the reviewer's wording. |
| B6 | The code-to-review cell omitted caveats the briefs carry and attributed the 2× unclearly. | Applied; the Linux Foundation percentage is not quoted, because the brief's sentence does not make its base clear. |
| B7 | P-2026-14 compares an editing agent with a restricted chatbot, not AI with no AI; the self-check evidence does not separate the card from HUM-1. | Applied in the cell and in prediction 3. |
| N1 | No matrix, test type, context–mechanism–outcome fields or system links; the owner table gives HUM cards to #149 while the card names #177. The rules do not settle a new `Open` card. | Sentence added that these are pending under #177. The reading and the owner are a maintainer decision. |
| N2 | Parts 1 and 2 stated no comparator or period. | Applied. |
| N3 | The remedy definition conflicted with the remedy table. | Applied. |
| N5 | The work record's M2 reason was inaccurate. | Applied in the work record and the PR body. |
| N6 | Placement of the assessment-history note. | Applied. |

Also recorded by the reviewer, without a correction: prediction 4 mixes several
differences when it compares node types; a within-node contrast (changes with
and without test coverage) would be cleaner.

## Changes to issue #177

AC-2 in the issue body is updated to the corrected predictions, with a dated
note; the original wording stays in the issue history.

## Human decision required

1. Whether a new card may start `Open` without a matrix and the #163 method fields until #177 AC-3, and whether #177 or #149 owns HUM-3's matrices (N1).
2. The rewording in B2–B5 and B7 changes the card's predictions and falsifiers; it is presented to the maintainer in the PR.
3. A repeat review limited to the corrected text follows.
