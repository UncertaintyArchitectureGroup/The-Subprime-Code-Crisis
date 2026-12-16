# Issue #147, C2 intake batch 4 — independent review 2 (repeat)

Recorded by the author from the reviewer's report; findings are the
reviewer's, shortened in wording but not in substance.

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), clean read-only session
  without the author's notes or scripts; not the session of review 1.
  **Date:** 2026-12-15.
- **Head reviewed:** `407f536` on `issue-147-c2-intake-batch-4`; delta
  `cf32e1c..407f536`; change base `0c19007`.
- **Originals opened by the reviewer:** the proceedings PDF (sha256 prefix
  matches), converted with `pdftotext` in both modes and read in full with
  Tables 1 to 8; arXiv 2608.25202v5 for its reference [28].
- **Not opened:** the Zenodo full version, the replication package, the SSRN
  working paper, the cited works.
- **Recomputed:** the approximate intervals ([−1.38, +0.18] and [−0.17,
  +1.17] points) and their sensitivity to rounding; the search claim.

## Outcome

**Corrections required**

## Corrections from review 1

M2 and N1 to N10: **adequate** (N3 with one item missing, see B2). M1: **not
adequate**, because the corrected sentence introduced a new error (A1).

## Material finding

- **A1. Repository interpretation.** "its only protective estimate" is
  contradicted by the paper's tables: matched defects −0.006 (p = 0.133); the
  zero-AI defect coefficient −0.016 (p = 0.377); Table 7 (−0.007, −0.005,
  −0.006, −0.005); Table 8 top-20% quality issue −0.007 (p = 0.363); the
  three-tier high-quality −0.4pp (p = 0.566); §5.3 −0.002 (p = 0.080) and
  −0.0003 (p = 0.164). The paper's own narrower statement concerns rework
  only. Proposed: "its only nominally significant protective estimate".

## Non-material observations

- **B1.** The REQ-2 row argues from the matched p-value where the approximate
  interval is the basis, says "meaningful" without a margin, understates the
  defect bound ("about one point" against −1.4), and omits the nominal
  subgroup from the rework sentence.
- **B2.** Author experience (§6.1) from review 1's N3 was not added although
  the correction table says all were applied.
- **B3.** The §5.6.5 "no relationship" quote needs its scope (98
  repositories) and a caution that it is a nonsignificant correlation.

## Confirmed by the reviewer

All other new or changed numbers and quotations with their locators; the
approximate intervals and their labelling; the three card directions; the
strength marks; no nonsignificant result presented as equivalence; registry,
bibliography, index and changelog not stronger than the brief; the search
claim.

## Checks on `407f536`

- `python3 -m tools.repository_validator`: Repository contract passed.
- `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
- Repository Intelligence `verify`: context is fresh.

## Human decision required

Yes. This is the second `Corrections required` on this change.
