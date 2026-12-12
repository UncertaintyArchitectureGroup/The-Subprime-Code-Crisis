# Issue #147, C2 intake batch 2 — Flow A implementation record

Date: 2026-12-12. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-2`, stacked on batch 1 (branch
`issue-147-c2-intake-batch-1`, head `7ef572e`, draft PR #179), which is based on
`origin/main` `3d298f1`. Input: the
[C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json). Model: the
[batch 1 implementation record](issue-147-2026-12-12-c2-intake-batch-1-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #147 (C2); #143.
- Maintainer approval: as for batch 1 (maintainer's instruction of 2026-12-12
  in the project thread: Flow A intake of the 26 accepted C2 candidates in
  reviewed batches).
- Selected primary flow: **Flow A — Add source**, for three objects.
- Files in scope: three new briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-12-issue-147-c2-intake-batch-2.toml`; RI
  output.
- Source IDs in scope: P-2025-16, P-2026-18, P-2026-19.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model (Claude Opus 5.5) in a
  clean session.
- Substantive-change discussion potentially required: No finding touched a
  report claim, verdict, protocol, map or attribution text.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
protocols, maps and `governance/memory.md`.

## Batch choice and what is deferred

The remaining Requirements candidates were K11, K18, K19, K39 and K50. This
batch takes K11, K18 and K50. Deferred to batch 3, as a pair on spec-driven
development in practice:

- **K39** (ESEM 2026, LIPIcs): the only copy is at `drops.dagstuhl.de`, which
  this session's network settings do not allow; an arXiv title search found no
  preprint. It needs the host to be allowed.
- **K19** (arXiv 2608.25202): downloaded; the current version is **v5**
  (16 November 2026), not the v4 the register records, and the abstract page
  gives 25 August 2026 as the first submission, not 27 August. It is 31 pages
  and is read with K39.

## Duplicate and version check against the registry

Each candidate was searched in `evidence/SOURCES.md` and across the repository
by arXiv ID, DOI fragment, first author and organisation. None is registered
and none is a version of a registered object. Notes on names: Michele Tufano
(K18) is not Rosalia Tufano, co-author of P-2026-08. K11 cites Ronanki et al.,
registered in batch 1 as P-2023-04; this is a citation only.

## Access method and its limits

- Abstract pages and PDFs were downloaded from arxiv.org with `curl` and
  converted with `pdftotext` in layout mode and in reading order. K11 was
  located through an arXiv title search (the register lists only its IEEE DOI);
  the IEEE version was not opened.
- K11 and K50 were read in full to the end of the conclusion; K18 sections 1 to
  6 in full and its related-work section in part. Reference lists were not
  read.
- Every quotation in the briefs was compared by script with the converted text
  and abstract page after normalising white space and line-break hyphens; all
  matched. This is a comparison with a text conversion, not with PDF bytes.
- Figures were not inspected as images; no brief records a value that exists
  only in a figure. No appendix, replication package, publisher page or code
  repository was opened.

## Per-source record

| C2 ID | Source ID, file | Version reviewed | Access depth | PDF sha256 (first 16) | States set |
| --- | --- | --- | --- | --- | --- |
| K11 | P-2025-16, `evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md` | arXiv v1, 2025-07-25 | Abstract page; v1 PDF text (11 pages) | `c82525d41d1ad20a` | Reviewed brief / In progress / — |
| K18 | P-2026-18, `evidence/primary/2026-tufano-spec-driven-test-generation.md` | arXiv v2, 2026-08-21 | Abstract page; v2 PDF text (11 pages) | `26462b014d182346` | Reviewed brief / In progress / — |
| K50 | P-2026-19, `evidence/primary/2026-onagh-specification-explicitness.md` | arXiv v1, 2026-11-15 | Abstract page; v1 PDF text (15 pages) | `b45088b8bcafcd28` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- K11: reviewed object is the arXiv v1 preprint, not the IEEE version (the
  register's `canonical_version` also names "arXiv v1 25 July 2025" as the
  preprint, without its identifier). The
  register's defect and rejection figures are confirmed. The "internally
  inconsistent semantic average row" is specified: for the three models the
  printed average equals the internal-consistency score, and the recomputed
  means are 2.69, 2.72 and 2.60 against 2.71 for analysts. One author interned
  at the company. The time saving is one analyst's estimate.
- K18: figures confirmed. Added: differences at one and two runs are not
  significant; line coverage is not higher; the comparison with human-written
  tests is by an LLM judge only; tokens per uniquely detected bug are 16.2%
  higher.
- K50: first submission is 15 November 2026 (register: 17 November). The
  source conflicts with itself on the venue: the arXiv comments field and the
  manuscript say ICSE 2026, while the replication URL reads ICSE2027, as the
  register correctly notes, and §XII speaks of archiving "upon acceptance".
  The adjusted G3 contrast has a Holm-adjusted p of 0.205.
  Calibration in G3 reverses sign and keeps its size. No time is reported, as
  the register notes.

## Decisions and judgment calls

1. **Classification and IDs.** All three are primary empirical research. IDs
   take the year of first submission and the next free number after batch 1
   (P-2025-16; P-2026-18 and P-2026-19 in order of submission).
2. **States.** `Reviewed brief` / `In progress` / —, as in batch 1 and for the
   same reason; one later PR verifies the whole C2 intake.
3. **K18 design class.** Marked quasi-experimental: a paired comparison of two
   configurations on the same bugs, with no assignment to randomise. Its two
   major concerns (vendor authorship; nothing released) are recorded.
4. **K50 measurement mark.** Marked a major concern because the hidden tests
   encode the authors' unstated intended rules for deliberately ambiguous
   tasks, under class labels of which the fullest template names four. The
   randomised design is otherwise sound.
5. **Hypothesis directions (AC-2)** are inputs for the C2 matrices. K50 is
   entered as support within scope for REQ-1 and partial support for REQ-2,
   with the limits that the LLM is present in every condition, the examples
   are not independently grounded and effort is unmeasured; every K50 row is
   an indirect fit and derives weak strength. K11 is `Context` for REQ-1 (it
   shows the precondition, not propagation, as in batch 1) and weakens ALT-1
   within scope. K18 bears mainly on the Test cards of C1 (TST-1, TST-2),
   which #146 owns; its REQ-2 entry is `Context` because the contract is the
   agent's own. K18 and K50 each carry an ALT-6b row, `Cannot distinguish`,
   as the register's comparison "REQ-2 vs ALT-6b" requires (added after
   review 1).
6. **Abstract against body.** K11 "reducing time and human effort" against an
   unmeasured estimate; K18 "matching expert human engineering rigor" against
   an LLM-judged comparison; K50 "improved calibration" against Table IV. Each
   brief records both and follows the body.
7. **Proposed card HUM-3** (draft PR #178, not on `main`): K50's
   over-confidence result and K18's pre-handoff test generation bear on it;
   no brief names the card. To be linked under #177.

## Repository-wide search and claim-to-source trace

Search on 2026-12-12 with `git grep -i` over `report/`, `README.md`,
`protocols/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and
`DOCTRINE.md` for "2507.19113", "2608.17177", "2611.20195", "Pasquale",
"Fincons", "Onagh", "Nayebi" and "Spec-Driven Test": no hit. "Tufano" in
`evidence/SOURCES.md`: P-2026-08 (a different person) and the new row.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B2-1 | Three new bibliography entries | `REFERENCES.md` | Each brief | Direct | Added in this commit |
| T147B2-2 | Three registry rows with a "Can support" summary | `evidence/SOURCES.md` | Each brief | Direct | Added in this commit |
| T147B2-3 | Three index entries | `evidence/primary/README.md` | Each brief | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses any of the three. **Protocol outcome for all three: No protocol
change.**

### Numbers recomputed (script)

```text
K11: 7/19 = 36.8%; 7/13 = 53.85%; 2/20 = 10%; 1/14 = 7.14%;
     row means: analysts 2.708, GPT-3.5 2.694, GPT-4o 2.72, Llama 2.60;
     3/19 = 15.79%; 3/13 = 23.08%; 4/20 = 20%; 4/14 = 28.57%; 31/13 = 2.385
K18: 151/275 = 54.9%; 34/175 = 19.4%; (151+34)/450 = 41.1%; 175-34 = 141;
     275-151 = 124 = 110+14; 45+12 = 57; 45+3 = 48; exact McNemar on 12 vs 3:
     p = 0.0352; 336.7/243.9 = 1.38
K50: (21.54-11.38)/21.54 = 47.2%; (21.54-19.67)/21.54 = 8.7%;
     (4.04-3.21)/4.04 = 20.5%; (92.71-31.46)/92.71 = 66.1%;
     (58.33-23.61)/58.33 = 59.5%; (0.38-0.17)/0.38 = 55.3%;
     (2.38-0.70)/2.38 = 70.6%; 11.38/33 = 34.5%; 21.54/33 = 65.3%
```

## Open items

- Independent review of this head (different model, clean session).
- Batch 3 (K19, K39) once `drops.dagstuhl.de` is reachable; then the Intent and
  Design candidates.
- Final verification of all C2 intake sources in one later PR.

## Correction round 1 — 2026-12-12

The first independent review (Claude Opus 5.5, head `2fb6145`,
[record](issue-147-2026-12-12-c2-intake-batch-2-review-1.md)) returned
`Corrections required` with two material findings and eleven non-material
ones. All are applied:

| Finding | Correction |
| --- | --- |
| F1 (material) K18: interpretation said significance "only when five independent runs are pooled" | Now "only at four and five runs (p = 0.0352 at both; marginal at three, p = 0.0574)"; the three- and four-run results are added to the findings; the index line says four and five runs. |
| F2 (material) K18 and K50: rival ALT-6b missing | Each brief has an ALT-6b row, `Cannot distinguish`, with the reported cost (K18: 1.38× tokens, +16.2% tokens per uniquely detected bug, human effort unmeasured; K50: no time or cost; the lighter template added little), and a sentence in the source hypothesis comparison. |
| F3 K50: calibration read as change in one group | Reworded as different groups (G1 about +23; G3 about −22 and −18), with the authors' contrast −45.33 [−60.87, −29.80]. |
| F4 K50: "same class labels" overstated | Now four of five classes in the G3 template; G2 names two and gained little on them (76.49% to 71.06%; 58.33% to 49.54%). |
| F5 K50: "extra planning time" | Now "specification work, including planning and reflection"; same session timing; time on the specification not separated or reported. |
| F6 K50: venue signals incomplete | "ICSE2027" in the replication address, "upon acceptance" in §XII and the v1 date are recorded as a conflict inside the source; the register note above is reworded. |
| F7 K50: two RQ1 analyses presented without noting they disagree | The brief says the ANOVA and the adjusted interval do not sit together, gives an approximate check, and treats neither as more reliable. |
| F8 K18: oracle independence overstated | Now: inferred by the agent from the fixed code and repository text (requirements, docstrings, comments, call sites), with no human review. |
| F9 K18: Confounding "No concern" | Now Minor: the extra phase and 38% more tokens are not separated from the contract's content. Still two major concerns. |
| F10 K18: TST-2 row and total effort | Row is "Supports (weak; detection only)" and names tokens per detected bug, unmeasured human effort and the agent baseline. |
| F11 K11: semantic bullet selective | Rationale clarity, problem orientation and internal consistency added with the authors' sentence on GPT-4o; "no better meaning" now says the rejection rates differ by one or two stories. |
| F12 directions inconsistent across briefs | K11 REQ-1 is now `Context` (precondition only), as in batch 1. K50 rows carry "indirect; weak". The K18 and K50 REQ-2 rows each say why one is `Context` and the other partial support (who states the obligations, and against what they are checked). |
| F13 this record: register details | K11 note corrected above. K19: the register's v4 date (16 October 2026) differs from arXiv's 15 October 2026 (UTC); to be recorded with K19 in batch 3. |

Checks after the corrections: quotation script, repository validator,
evidence-state check, Repository Intelligence rebuild and verify, local
Repository Gate and the test suite. This is the first `Corrections required`
on this change; a second would pass the decision to the maintainer.

## Review 2 and record commit — 2026-12-12

The repeat review (Claude Opus 5.5, head `df2b5e5`,
[record](issue-147-2026-12-12-c2-intake-batch-2-review-2.md)) returned
**Confirmed**: all thirteen corrections adequate, no material finding. The
record commit sets `independent_review = "Confirmed"` in the three briefs and
the work record, and applies the reviewer's non-material observations N1, N2,
N3 and N5 (wording only; no direction, strength or number changes). These
last edits were not reviewed again. N4 concerns K19 and goes to batch 3.
