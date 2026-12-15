# Issue #146 — narrowed C1 hypotheses: independent review 4 (delta only)

PR: [#176](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/176), head `c522aa1`, delta `43188b5..c522aa1`.

This record is the reviewer's hand-back, transcribed by the author session.

- Primary agent: Claude Fable 5.2 session (author of `c522aa1`).
- Independent reviewer: Claude Opus 5.5 (`claude-opus-5-5`), clean sub-agent session, read-only, no access to the author's notes or session.
- Review round: 4, delta only: the round-3 corrections and anything they touched.
- Originals: not opened (the proxy refused `arxiv.org` and `nber.org` in round 3; not retried). Numbers and marks were checked against the briefs only.
- Recomputed: Chen–Stratton resolved-issue interval (0.35 ± 1.96 × 0.22) / 2.55 = −3.2% to +30.6%.
- Checks on `c522aa1`: repository contract passed; evidence-state integrity passed; RI fresh; 230 unit tests OK.
- Model-diversity check for C1: `Model-diversity check unavailable` (this review is by a Claude-family model).
- Outcome: **Confirmed** (no material discrepancy; two non-material findings)
- Review date: 2026-12-12

## Status of review-3 items

| Item | Status |
| --- | --- |
| Finding 1 | Fixed. P-2026-08 re-derived as `Weak` (indirect fit, not quasi-experimental); matrix, marks table, sentence under it, summary and gap-map outcome cells agree; nothing elsewhere contradicts it. |
| Finding 2 | Recorded correctly; verdict, assessment line and summary verdict unchanged. |
| Observation 1 | Applied, correct: P-2026-04 `Weak` on selection and transparency. |
| Observation 2 | Applied, with one inconsistency (finding 1 below). |
| Observation 3 | Applied, correct: P-2026-01 `Moderate`; start attributed to Chen–Stratton; arithmetic matches the assessment line. |
| Observation 4 | Applied; arithmetic correct. |
| Observation 6 | Applied, correct. |
| CHANGELOG and work record | Accurate; neither claims `Confirmed`. |

## Non-material findings (not applied)

1. The P-2026-12 transparency mark is `m` in both marks tables, while the new uniform rule makes proprietary data without access `M`. The derived value stays `Weak` either way. To be corrected when #146 next touches these tables.
2. The observation-7 follow-up should also name the P-2026-08 row of REV-2 (specified combination), which keeps `Moderate` while the narrowed part now has `Weak`.

A judgment recorded without a finding: P-2026-01 mixes public outcome traces
with usage telemetry that is not public; the rule does not say how mixed inputs
are marked, the cell discloses it, and the derived `Moderate` depends on it.

This `Confirmed` covers the delta only and permits no `Verified` transition.
The maintainer's acceptance of the REV-2 (tested AI review aids) verdict with
a recorded limit is a recorded decision and was not re-examined. The
model-diversity decision is still with the maintainer before merge.
