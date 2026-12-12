# Issue #147, C2 intake batch 1 — independent review 1

Recorded by the author from the reviewer's report; findings are the
reviewer's, shortened in wording but not in substance.

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), clean read-only session
  without the author's notes or scripts. **Date:** 2026-12-12.
- **Head reviewed:** `3383a40` on `issue-147-c2-intake-batch-1`, base
  `origin/main` `3d298f1`.
- **Flow reviewed:** Flow A — Add source, for P-2023-04, P-2024-04, P-2025-15
  and P-2026-17.
- **Rules read:** `AGENTS.md`, independent review, evidence review, status
  model, templates, the source strength rubric, and cards H0-A, ALT-1,
  REQ-1/REQ-2 and HUM-1.
- **Originals opened by the reviewer:** arXiv abstract pages and PDFs of
  2307.07381 (v1), 2404.17842 (v1), 2501.19297 (unversioned and v2,
  byte-identical) and 2608.21298 (v1), converted with `pdftotext` in both
  modes; Ronanki Figure 3 rendered and read as an image. PDF sha256 prefixes
  match the implementation record.
- **Not opened:** Hymel v1; publisher pages; both Zenodo packages; the Krishna
  GitHub repository; Krishna Figures 2–4 and Broccia Figures 3–5 as images.
- **Recomputed:** every quotation by script and by hand; Krishna Tables VI and
  VII; Hymel cost, difference and standard deviations; all 42 cell pairs of
  Ronanki Figure 3.

## Outcome

**Corrections required**

## Material findings

- **M1. Krishna, §V-B.** "changed a response-time threshold from 500 ms to
  300 ms" is reversed. Table V: old "average response time of 300 milliseconds
  or less", new "within a maximum of 500 ms"; §V-B: "increasing the threshold
  of response times from the original requirement".
- **M2. Krishna, REQ-2 row.** "LLM self-checking" is wrong: the LLMs rated the
  human-written SRS (§III-F).
- **M3. Broccia, source strength.** Confounding `Minor` understates a carryover
  the authors report ("a clear indication of a carryover effect"), with period
  tied to document and sequence allocation not stated as random; inconsistent
  with the `Major` marks for comparable confounds in the other three briefs.
  The mark changes the class a matrix row would inherit (one major concern
  against two).
- **M4. Broccia, HUM-1 "Supports (weak)".** In a two-period, two-sequence
  crossover the difference in between-period improvement across sequences is
  algebraically the treatment contrast, and carryover is aliased with the
  sequence effect. On raw means a negative ChatGPT effect would make group 1
  improve less; the paper reports the opposite beside a negative effect, so the
  "reduced learning" figure depends on model terms the manuscript does not
  show. Change to `Cannot distinguish`, or open the replication package.
- **M5. Ronanki, findings.** Two text values are contradicted by the paper's
  Figure 3: Q5 unambiguity is 6.40, not 5.4; Q5 feasibility is expert 5.68
  against ChatGPT 5.80 (ChatGPT higher), while Q2 feasibility is expert 6.28
  against ChatGPT 6.20. Expert-higher cells per Figure 3: Q1 unambiguity, Q2,
  Q3 and Q6 feasibility. The count of 4, and 38 strictly higher with no ties,
  stand.
- **M6. Ronanki, publication status.** The abstract page comments read
  "Accepted at SEAA 2023. 8 pages, 5 figures"; brief, registry, `REFERENCES.md`
  and the implementation record omit it, unlike the Krishna treatment.
- **M7. Hymel, ALT-1 row and registry.** "no less complete" and "completeness
  not different" turn a non-significant test (t(94) = 0.155, p = 0.877, on a
  three-category rating) into equivalence.

## Non-material observations

- **N1. Ronanki:** the "very general" quote is from §III-A; add the authors'
  qualifier that ChatGPT's unambiguity and feasibility averages are still
  higher than the experts' in most instances.
- **N2. Ronanki:** "favoured" against "at least as high"; "published attribute
  definitions" is not established.
- **N3. Krishna:** security-section result omitted (LLMs better on average);
  follow-on sentence on small impact on project effort; journal reference and
  DOI 10.1109/RE59067.2024.00056 not recorded; validation used the January 2024
  ChatGPT version; "excludes any time to read" overstates.
- **N4. Hymel:** "Every result" is not literal (spread, completeness by
  attribution tests, Tables A-3 and A-6); authors' "lack of creativity and
  intuition" sentence omitted.
- **N5. Hymel:** state the basis of the conflict mark; transparency `Minor` is
  borderline when nothing is released.
- **N6. Broccia:** the effect is a direct effect from a model with mediators;
  "saved no time" should be "no credible time difference"; transparency `No
  concern` for an unopened package should be `Minor`.
- **N7.** `Context` and "very weak" are not rubric values; map them when the C2
  matrices are written.
- **N8.** "descriptive" for three comparative studies; the derived class does
  not change.
- **N9.** H0-A `Context` for Hymel is defensible; no other missing card or
  rival found.
- **N10.** The implementation record is otherwise accurate (K46, K47, K12
  statements confirmed), except the K13 publication statement (M6).

## Checks on `3383a40`

Repository validator, evidence-state check and Repository Intelligence verify
all passed; working tree clean before and after. States `Reviewed brief` /
`In progress` / `—` are consistent between front matter and registry and are
allowed by Flow A step 4. No `Verified` transition is proposed.

## Human decision required

None at this stage. Corrections M1–M7, then a repeat review limited to the
corrections. The corrections are recorded in "Correction round 1" of the
[implementation record](issue-147-2026-12-12-c2-intake-batch-1-implementation.md).
