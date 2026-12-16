# Issue #147, C2 intake batch 2 — independent review 2 (repeat)

Recorded by the author from the reviewer's report; findings are the
reviewer's, shortened in wording but not in substance.

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), clean read-only session
  without the author's notes or scripts; not the reviewer session of review 1.
  **Date:** 2026-12-12.
- **Head reviewed:** `df2b5e5` on `issue-147-c2-intake-batch-2`; delta
  `2fb6145..df2b5e5`; change base `7ef572e`.
- **Originals opened by the reviewer:** PDFs of 2507.19113v1, 2608.17177v2 and
  2611.20195v1, downloaded again and converted with `pdftotext` in both modes
  (sha256 prefixes match the implementation record); the arXiv abstract pages
  of 2611.20195 and 2608.25202.
- **Not opened:** publisher pages, appendices and replication repositories;
  Tufano v1; the K19 text; figures as images.
- **Recomputed:** the within-group standard deviation and approximate interval
  for the Onagh RQ1 contrast ([0.431, 0.647]); the Onagh percentages; the
  Pasquale rejection counts.

## Outcome

**Confirmed**

## Corrections from review 1

F1 to F13: each **adequate**, checked against the originals (Tufano Table 2,
Table 4, §2, §3.1, §4.2, §7; Onagh Fig. 4, Tables I and IV, §X, §XII,
reference [122]; Pasquale Table II and §IV-B; the register entries K11 and
K19). The new ALT-6b rows, `Cannot distinguish`, are allowed by the card
because each source gives at most part of the cost. Pasquale REQ-1 as
`Context` is consistent with batch 1. The "indirect; weak" labels on the Onagh
rows follow the rubric.

## Non-material observations

- **N1. Onagh, ALT-6b row and comparison.** "added little … the pattern ALT-6b
  predicts" leans on a nonsignificant, imprecise estimate (IRR 0.95 [0.50,
  1.82]); say that it neither shows nor excludes a meaningful benefit.
- **N2. Pasquale.** The quoted sentence about GPT-4 is exact but Table II
  shows GPT-3.5 higher on internal consistency (3 against 2.95); note it.
- **N3. Onagh, REQ-2 row.** "tests that neither the person nor the model saw"
  does not separate this source from P-2026-18, whose agent was also blind to
  the bug; the difference is who states the obligations and what is measured.
- **N4. K19 (batch 3, outside this change).** arXiv now lists v5 (16 November
  2026); v1 is 25 August 2026, not 27 August as in the register.
- **N5. Index.** "weaker meaning" in the P-2025-16 index line is slightly
  stronger than the corrected brief's "no better meaning".

## Checks on `df2b5e5`

- `python3 -m tools.repository_validator`: Repository contract passed.
- `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
- Repository Intelligence `verify`: context is fresh.

## Human decision required

Merge decision for the batch. `Verified` is not proposed; it is left to the
final-verification PR for the C2 intake.
