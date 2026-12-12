# Issue #147, C2 intake batch 1 — independent review 2 (delta review)

Recorded by the author from the reviewer's report; findings are the
reviewer's, shortened in wording but not in substance.

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), clean read-only session on
  a separate worktree, without the author's notes or the first reviewer's
  original report. **Date:** 2026-12-12.
- **Head reviewed:** `18e4045` on `issue-147-c2-intake-batch-1`; delta
  `3383a40..18e4045`; base `origin/main` `3d298f1`.
- **Flow reviewed:** Flow A, repeat review limited to corrections M1–M7 and the
  text they touched.
- **Originals opened by the reviewer:** arXiv abstract pages and PDFs of
  2307.07381v1, 2404.17842v1, 2501.19297v2 and 2608.21298v1 (sha256 prefixes
  match the implementation record), converted with `pdftotext` in both modes;
  Ronanki page 4 rendered at 200 and 500 dpi and Figure 3 read as an image for
  all six questions (42 cell pairs); Krishna Tables IV and V in layout text.
- **Not opened:** publisher pages (SEAA 2023, IEEE RE 2024); both Zenodo
  packages; the Krishna repository; Hymel v1; Krishna Figures 2–4 and Broccia
  Figures 3–5 as images. Card texts REQ-1/REQ-2 and ALT-1 were not reread in
  full, because no correction changes a card's scope.

## Outcome

**Confirmed**

All seven material findings of review 1 are resolved and correct against the
originals. No new material discrepancy.

## Material findings of review 1

| Finding | Status | Evidence |
| --- | --- | --- |
| M1 Krishna: response-time change reversed | Resolved | Table V (CodeLlama): old "average response time of 300 milliseconds or less under normal load", new "within a maximum of 500 ms under normal traffic conditions"; §V-B "increasing the threshold of response times". |
| M2 Krishna: "self-checking" | Resolved | REQ-2 row now "LLM rating of a human-written SRS on form criteria"; matches §III-F. |
| M3 Broccia: Confounding `Minor` | Resolved | Now `Major`; §3.2 states matching and no randomisation of groups to sequences; design line "two major concerns (confounding, precision)" agrees with the checklist. |
| M4 Broccia: HUM-1 `Supports (weak)` | Resolved | Now `Cannot distinguish` in brief and implementation record. Algebra checked: with treatment effect τ, period effect Δπ and differential carryover λ, group 1 gain = Δπ + τ, group 2 gain = Δπ − τ + λ, difference = 2τ − λ. The brief's statements are correct and not overstated. |
| M5 Ronanki: values contradicted by Figure 3 | Resolved | Figure 3 read for Q1–Q6: expert higher only in Q1 unambiguity (5.64 / 4.60), Q2 feasibility (6.28 / 6.20), Q3 feasibility (6.00 / 5.40) and Q6 feasibility (5.20 / 4.20); Q5 unambiguity 6.40 and feasibility 5.68 / 5.80. 38 of 42 ChatGPT-higher, no ties; 32 and 3 of 35 for Q1–Q5. |
| M6 Ronanki: acceptance note omitted | Resolved | Abstract page comments: "Accepted at SEAA 2023. 8 pages, 5 figures"; now in brief, registry, `REFERENCES.md` and implementation record. |
| M7 Hymel: non-significance as equivalence | Resolved where cited | ALT-1 row and registry now say no significant difference, not an equivalence test. One residual heading: N-3. |

Other new text checked and found correct: Krishna security-section quotation,
related DOI, January 2024 version, §VI paraphrases; Hymel t(84) = 5.24 and
6.30, 57.1% (Table A-3), both added quotations, five major concerns; Broccia
mediator statement (§3.6.1–3.6.2) and transparency mark; registry, index and
CHANGELOG wording not stronger than the briefs; review-1 record consistent
with the diff.

## New findings (all non-material)

- **N-1. Krishna, §V-B bullet.** "loosened" is not exact, since an average
  bound and a maximum bound are different metrics; use "changed".
- **N-2. Ronanki, comparison bullet.** "disagrees with the text on one cell"
  should be "on the fourth expert-higher cell" (two cells are classified
  differently).
- **N-3. Hymel, heading.** "Completeness (no difference)" should be "no
  significant difference" (residual of M7).
- **N-4. Broccia.** Three places still read as an established absence of a time
  difference: the RQ1 heading, "in the same time" in the REQ-1 row, and "no
  time saving" in the source hypothesis comparison.
- **N-5. All four briefs and the implementation record.** Review-status text is
  stale now that review 1 exists; the access section says no figure was read
  although Ronanki Figure 3 now is.
- **N-6. Broccia HUM-1 row and implementation record.** "aliased with the
  treatment and sequence effects" is loose: the gain contrast is the treatment
  contrast confounded with differential carryover, which is aliased with
  sequence.

## Checks on `18e4045`

Repository validator, evidence-state check and Repository Intelligence verify
passed; working tree clean before and after. States remain `Reviewed brief` /
`In progress` / `—`, consistent between front matter and registry. No
`Verified` transition is proposed.

## Human decision required

None. The reviewer states that N-1 to N-6 may be applied at the author's
discretion and need no further review round.

## Author's note after the review

N-1 to N-6 were applied in the commit that adds this record, together with the
`Confirmed` value in the work record and the brief front matter. Those edits
were not reviewed again; `git diff 18e4045 HEAD` shows them in full.
