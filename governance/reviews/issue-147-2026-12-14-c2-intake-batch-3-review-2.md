# Issue #147, C2 intake batch 3 — independent review 2 (repeat)

Recorded by the author from the reviewer's report; findings are the
reviewer's, shortened in wording but not in substance.

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), clean read-only session
  without the author's notes or scripts; not the session of review 1.
  **Date:** 2026-12-14.
- **Head reviewed:** `468984f` on `issue-147-c2-intake-batch-3`; delta
  `4a1dfc4..468984f`; change base `03cbe3c`.
- **Originals opened by the reviewer:** the v5 PDF of 2608.25202 (hash and
  page count match), converted with `pdftotext` in both modes; §III preamble,
  §III-A, the judge passage of §III-C, §IV-C, §IV-D, §V-C, §V-D, §VI,
  Appendix B (LLM judging), Appendix C (Table VII), Appendix H and Appendix J
  (Table X); whole-text searches for judge validation.
- **Not opened:** versions 1 to 4, the replication package, the dataset,
  Appendices D to G and I beyond searches.
- **Recomputed:** all 37 quotations by script; the participant counts in
  Table X.

## Outcome

**Corrections required**

## Corrections from review 1

F2 to F12: **adequate**. F1: **not adequate**, because the correction
introduced a new error (N1).

## Material findings

- **N1.** The brief calls participants who set or checked acceptance criteria
  a "minority" (finding heading, interpretation, REQ-2 row). Appendix J,
  Table X assigns "human-anchored verification (acceptance criteria or
  human-defined tests)" to 11 of 21 participants. "Most reported practice
  lacks the independent grounding" and "mostly not the remedy" lose their
  support; whether human-set criteria meet REQ-2's grounding is not reported.
  The narrower Appendix H group (human-defined tests or a separate test team,
  6 of 21) is a minority, so the TST-1 row stands.
- **N2.** "fewer verification difficulties among those who set acceptance
  criteria" turns "did not raise verification as a challenge" into evidence of
  fewer difficulties.
- **N3.** The heading label "favourable to REQ-2 and TST-2" asserts a
  direction for TST-2, which has no row, and the source measures neither
  assurance nor effort.
- **N5.** "of the appendices, only the passages of Appendix B … and of
  Appendix D" is no longer true: the brief now cites Appendices C and H.

## Non-material observation

- **N4.** "Agent-run consistency checks are costly and unreliable" is broader
  than the source: the checks were self-built, "unreliable" applies when
  agents ran them, and one example supports it.

## Confirmed by the reviewer

Every quotation verbatim with correct locators; the independence note against
the three registered briefs; strength marks (descriptive, three major
concerns, weak); directions allowed by the card texts; registry, index,
bibliography and changelog not stronger than the brief; no report presented
as a measurement.

## Checks on `468984f`

- `python3 -m tools.repository_validator`: Repository contract passed.
- `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
- Repository Intelligence `verify`: context is fresh.

## Human decision required

Yes. This is the second `Corrections required` on this change; the maintainer
decides between a third review of the corrected text, acceptance with a
recorded limitation, or withdrawal of the source from this batch.
