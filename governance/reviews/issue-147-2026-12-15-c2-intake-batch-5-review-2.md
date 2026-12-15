# Issue #147, C2 intake batch 5: independent review 2

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`). I worked as a read-only subagent and had no access to the author's working notes or scripts.
  - Disclosure: the attribution line in this environment carries the same session URL (`session_01K7YjB1KYFN27bYPXvtxJa3`) as the `Claude-Session` trailers of 1684379 and db23523.
  - The reviewer is a different model from the author (Claude Fable 5.2) and ran in a separate context, but it was launched from the same parent session.
- **Date:** 2026-12-15.
- **Commits reviewed:** `1684379` and `db23523` on base `14b889e`, in the worktree `/tmp/review147k`. Most of the effort went to the correction commit `db23523`, as a delta review. Both briefs were also read again as a whole.
- **Flow reviewed:** Flow A (Add source) for P-2026-22 (K53) and P-2025-17 (K25).
- **Rules read:**
  - `governance/independent-review.md`, in full.
  - The source strength rubric in `governance/hypothesis-evaluation.md`.
  - The cards ALT-1 and REQ-1/REQ-2 in `report/appendices/mechanism-hypotheses.md`. The headings of INT-2, H0-B and HUM-1 were located, but their bodies were not reread.
  - The relevant parts of `AGENTS.md`.
- **Materials opened:**
  - `/tmp/src/2606.24060/flow.txt` and `/tmp/src/2510.02504/flow.txt`, read in full up to the reference lists.
  - `paper.txt` of 2510.02504, split at its form feeds, to place text on pages.
  - The URI strings in `paper.pdf` of 2510.02504, to confirm the footnote-1 link to `docs.google.com/document/d/1tuNQB6ij9wxsO-…`.
  - Both `abs.html` files. Each lists only `[v1]`.
  - From the change: both briefs, the `evidence/SOURCES.md` rows, the `evidence/primary/README.md` lines, the `REFERENCES.md` and `CHANGELOG.md` entries, the implementation record, the review-1 record and the work record.
  - The conflict-of-interest lines of the earlier primary briefs, to check the claim in decision 6.
- **Recomputed by script or by hand:**
  - Every quotation in both briefs, by a whitespace- and hyphenation-normalised substring script (`/tmp/rv2/q2.py`, run with `python3 -I`). Every source quotation was found; the only strings not found are register and repository phrases.
  - Table II comparisons:
    - A against C, criterion by criterion.
    - B−C: 0.5, 0.5, 0.5, 0, 0, 1.0, 0.5.
    - D−C: 1.0, 0.5, 0.5, 0, 0.5, 1.0, 0.5.
    - D−A: positive on all seven criteria.
    - B−A and D−B.
    - The six-criterion means: 2.58, 3.75, 3.33 and 3.92.
  - Table III values, A and B.
  - K25 counts:
    - 885 − 150 = 735, and 91 / 735 = 12.4%.
    - 77 / 150 = 51.3%.
    - Table 1 sums: 731, 731, 726, 712, 102% and 1,249.
  - Every locator added or changed in db23523, checked by hand against section headings and page breaks.
- **Checks run on `db23523`:**
  - `python3 -m tools.repository_validator` → "Repository contract passed."
  - `python3 -m tools.evidence_state_check` → "Evidence-state integrity passed."
  - `python3 tools/repository_intelligence.py … verify` → "Repository Intelligence context is fresh."
  - `git diff --name-only 14b889e db23523` lists only the 10 expected files.
- **Not checked:**
  - Bar values inside the figures.
  - The reference lists.
  - The Google Doc linked from footnote 1 of 2510.02504.
  - Whether published versions exist.
  - The content of `agent-context.json`.
  - Earlier batches, apart from the conflict-of-interest lines.
  - Whether "150" in §4.1.3 of 2510.02504 is the total number of manager respondents or only those who answered that item.

## Review-1 findings

| Finding | Correction checked against the original | Assessment |
| --- | --- | --- |
| M1 | The brief now reads "the two documents in which a model wrote up a human discussion (B and D) at or above … (C)", and says that A was rated below C on all seven criteria. Table II: B ≥ C and D ≥ C on all seven, with differences of 0 to 1.0. A < C on all seven (3.5/4.0, 2.0/3.5, 3.0/3.5, 2.5/3.5, 2.5/3.0, 2.0/2.5, 2.5/3.5). | Adequate |
| M2 | The second sentence of §III-B Condition C is now quoted verbatim. C is called "author-run" in the headings and the ALT-1 row. The ALT-1 basis is now D against A: D > A on all seven criteria, overall 4.0 against 2.5. See non-material observation O2 on D. | Adequate |
| M3 | Conflict of interest is now marked Major, with the rubric reason. There are six major concerns (I counted six: Selection, Confounding, Measurement, Precision, Conflict of interest, Transparency). Implementation decision 6 is updated. Its claim that earlier academic briefs with no statement were marked `No concern` holds for Broccia, Onagh, Krishna and Hill. | Adequate |
| M4 | Footnote 1 is quoted verbatim ("This is a link to the survey, interview guide, and a methods diagram"). The footnote is attached in §3.2.1, and the PDF carries the Google Docs URI. The document is recorded as not opened. The reason for Major is now that no data or codebook is offered. | Adequate |
| M5 | The locator is now "§4.1.4 (body text, page 6)", in the findings, the H0-B row and the registry row. Page 6 is confirmed from the form-feed split: "72%" and the Figure 4 caption both fall on page 6. The quotes are verbatim. | Adequate |
| N1 | "on overall quality" was added. B and D are both 4.0, the highest. | Adequate |
| N2 | The brief now quotes "primarily supports textual interactions" (§III-F) verbatim. | Adequate |
| N3 | "consistent with thirds rounded to one decimal". The values listed (3.3, 4.3, 4.7, 5.0, 3.0) are the distinct values in Table III. | Adequate |
| N4 | "without further manual modification" (§III-A) is verbatim and correctly placed. | Adequate |
| N5 | The scope is stated in the row ("documentation step only") and in the comparison paragraph. | Adequate |
| N6 | The reference to Table 1 is removed, and 735 and 12.4% are correct. The wording "It gives the number of managers as 150" goes slightly beyond the text (see O3). | Adequate |
| N7 | The Mann–Whitney test is quoted, with no result reported; I found none in the paper. The coding sentence from §3.3.1 is quoted. The word "most" in the Measurement item is not supported (see O4). | Adequate |
| N8 | P329 is in §4.2.2. Confirmed on page 7, in §4.2.2. | Adequate |
| N9 | P440 (§4.2.1), P236 (§4.3.4), "22 participants", "high overhead (e.g., validating output)…", the 77/150 manager figure and the 30% figure are all added. All are verbatim and correctly located. The new manager sentence introduces a ranking error (see O1). | Adequate |
| N10 | RQ2 is now quoted verbatim. | Adequate |

## New findings

### Material

None.

### Non-material observations

None of these prevents `Confirmed`. O1 is a factual slip that should be fixed in the next edit of the brief.

- **O1. P-2025-17, Barriers: "most often", added in db23523, is contradicted by the source's own numbers.**
  - Brief: "Managers (multi-select, n = 150) most often named difficulty integrating the tools into existing workflows: "77 managers (51% of 150)"."
  - Source, §4.1.3 (page 5): "The most reported was difficulty integrating GenAI tools into existing workflows, cited by 77 managers (51% of 150). Next was not enough time to experiment / adopt new processes (55%), followed by concern about accuracy or bias (54%)."
  - 55% and 54% are both above 51%. The paper's ranking is internally inconsistent, and the brief repeats it as a finding.
  - Correction: drop "most often". Quote all three figures, and note that the paper calls 51% "the most reported" although two later items are higher. This could also be recorded under Derived calculations.
  - Why non-material: the sentence is not used in any card row, in the registry, or in the strength assessment.
- **O2. P-2026-22, the authors' involvement in Condition D is not stated alongside the new ALT-1 basis.**
  - Brief, ALT-1 row: "The basis is D against A: the same group discussion written up by a model". Confounding item: "C was run by the authors; D reuses group A's discussion".
  - Source, §III-B: "Condition D (Discussion Transcript + LLM). We provided the discussion transcript produced during Condition A to a Large Language Model". §III-F: "the outputs produced by the Writer applet and the LLM-based conditions depend on prompt formulation".
  - The authors also ran D, with an unnamed model and prompts that are not reported. The paper simply does not report any consensus step for D, as it does for C.
  - Correction: add to the ALT-1 row and the Confounding item that D was also produced by the authors, with an unnamed model and unreported prompts.
  - The direction can stand. It is already "very weak; documentation step only".
- **O3. P-2025-17, Derived calculations: "It gives the number of managers as 150 (§4.1.3)".**
  - The source gives 150 only as the base of one multi-select manager item ("51% of 150").
  - Correction: say "if 150 is the number of manager respondents (the base of the multi-select item in §4.1.3), 735 individual contributors remain…". The fit with "91 (12%)" can stay.
- **O4. P-2025-17, Measurement validity: "most open survey questions by one researcher each (three were double-coded)".**
  - Source, §3.3.1: "Three questions were double-coded by two authors; the remaining questions were coded by one researcher." The number of open questions is not stated, so "most" is not supported.
  - Correction: "the remaining open survey questions by one researcher (three were double-coded)".
- **O5. P-2026-22, Repository interpretation: "so the pattern is about model synthesis of a discussion, not about discussion as such".**
  - With one document per condition, and the brief's own next sentence saying the design cannot separate approach, group, platform and model formatting, this is phrased more firmly than the design supports.
  - Suggest "the pattern is consistent with model synthesis of a discussion rather than discussion as such".
- **O6. Implementation record: text that db23523 did not update.**
  - Decision 5 still reads "K53: ALT-1 `Supports (very weak; document ratings only)`". The brief now reads "documentation step only", and the basis changed to D against A.
  - The K53 bullet under "Differences from the C2 Candidate Register" still says "the model-only scores", which is the wording M2 removed from the brief.
  - Update both to match the brief.

## Scope and states

- No report text, verdict, matrix, protocol, map or attribution file is changed. `git diff --name-only 14b889e db23523` lists `CHANGELOG.md`, `REFERENCES.md`, `evidence/SOURCES.md`, the two briefs, `evidence/primary/README.md`, `agent-context.json`, the implementation record, the review-1 record and the work record.
- Both briefs and both registry rows agree on `Reviewed brief` / `In progress` / `—`. `Current use` is `REFERENCES.md` only.
- The front matter and the work-record value `independent_review = "Corrections required"` now record the outcome of review 1, and the text says a repeat review is pending. This is consistent.
- The index lines, bibliography entries and changelog wording are unchanged by db23523, and they still match the corrected briefs.
- The registry rows were checked:
  - K53: "rated lowest on all seven criteria" holds, because A is strictly lowest on each. "highest or joint highest on overall quality" holds.
  - K25: "the text says effort has not decreased for 56%" holds.
- All three repository checks pass.

## Outcome

**Confirmed**

## Human decision required

None for this round. Review 1 already noted that the maintainer may want to settle how the rubric's "unstated counts as Major" rule applies to a missing conflict-of-interest statement. The corrected briefs now apply that rule for K53, while earlier C2 briefs did not, and implementation decision 6 records this inconsistency.
