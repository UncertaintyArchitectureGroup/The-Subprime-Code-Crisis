# Issue #146 — narrowed C1 hypotheses: independent review 1

PR: [#176](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/176), head `80b9349` (base `3d298f1`).

- Primary agent: Claude Code session (Opus 5.5), author of `80b9349`.
- Independent reviewer: Claude Fable 5.2 (`claude-fable-5-2`), clean sub-agent session, read-only, no access to the author's notes.
- Flow reviewed: hypothesis assessment under `governance/hypothesis-evaluation.md` (#146, C1); no source-state change.
- Materials: `AGENTS.md`; hypothesis-evaluation and independent-review playbooks; templates; full diff; Code and Review cards, system model, summary and gap map; the eight briefs; the 2026-11-29 C1 review records; H0-A/H0-B cards.
- Originals opened by the reviewer: none. Numbers were checked against the reviewed briefs only.
- Numbers recomputed from brief values: Chen–Stratton 35.8%, 36.0%, 13.7%, pooled 16.4% and 6.3%; Crupi 10.1%, 23.0%, 42.8%; Cihan +42.0%. Month-12 PR-minus-issue contrast about 22 pp, z about 1.5 (assuming independent estimates).
- Review round: 1.
- Model-diversity check for the cluster: not recorded; needed, or `Model-diversity check unavailable`, before a verdict of this level merges.
- Outcome: **Corrections required**.
- Review date: 2026-12-12.

## Findings and disposition

| # | Finding | Disposition in correction round 1 |
| --- | --- | --- |
| 1 | COD-1 (activity versus delivery output) certainty omits imprecision: Chen–Stratton tests no difference and its intervals overlap. | Applied: `Very low`, downgrades risk of bias and imprecision; summary row and CHANGELOG synchronized. |
| 2 | Limits stated selectively: commit pre-trend toward the claim, NBER sensitivity, DORA absent. | Applied: commit pre-period drift (+0.19 a month), NBER sensitivity (97.2%, 85.5%) and DORA added; "pooled synchronous tools" stated. The reviewer's common-outcome-sample figures were not quoted in round 1. Correction, 2026-12-12 (review 2, finding A): the statement made here in round 1 that they were not in the NBER brief was wrong; they are at line 242 of the brief and are quoted in the card in correction round 2. |
| 3 | Faros row does not fit the defined activity measure (merged PRs). | Applied option 1: row `Cannot distinguish`; supporting families 2; gap map 2 / 0 / 3. |
| 4 | REV-2 part: polarity, "or improve" overclaim, favourable results omitted, He et al. missing, post-hoc scope undisclosed. | Applied: proposition stated in the form weakened; Crupi 115 of 269, Cihan 73.8% and the faster project added; He et al. row `Cannot distinguish`; post-hoc scope disclosed; outcome cells rewritten. |
| 5 | 49% is not a result about an aid. | Applied: the comments result (no overall benefit, longer responses) leads; 49% stated as across conditions. |
| 6 | REV-2 certainty too high. | Applied: `Very low`, start `High` with random assignment not confirmed, downgrades indirectness (two levels) and imprecision. |
| 7 | Stale register text (primary-data list, Code metrics lead-in, system model, assessment history). | Applied to all four. |
| 8 | Strength derivation not recorded for new rows. | Applied: a row-strength note under each narrowed part. |

Non-material observations (not applied here): H0-A and H0-B rest on the same two families (flag for #149); He et al. count authored PRs (wording used); narrowed parts carry no context–mechanism–outcome fields of their own; `governance/memory.md` says "no triangulated verdicts" (dated handoff, PR #175).

Checks on `80b9349`: repository contract passed; 230 unit tests OK; RI fresh.
