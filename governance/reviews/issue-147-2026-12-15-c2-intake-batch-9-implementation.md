# Issue #147, C2 intake batch 9 — Flow A implementation record

Date: 2026-12-15. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-9`, stacked on batch 8 (draft PR #191, head
`8bec611`), which is stacked on batches 7 to 1 (draft PRs #189, #188, #187,
#186, #185, #180 and #179, base `origin/main` `96e3b5b`).
Input: the [C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 8 implementation record](issue-147-2026-12-15-c2-intake-batch-8-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #147 (C2); #143.
- Role: evidence-scout work for Flow A (no role file changes); the
  independent review is by a different model, as `research/models.yaml`
  requires.
- Maintainer approval: maintainer's instruction of 2026-12-12 in the project
  thread (Flow A intake of the 26 accepted C2 candidates in reviewed
  batches).
- Selected primary flow: **Flow A — Add source**, for two objects.
- Files in scope: two new briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-15-issue-147-c2-intake-batch-9.toml`; RI
  output.
- Source IDs in scope: P-2026-28, P-2026-29.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model (Claude Opus 5.5) in a
  clean session.
- Substantive-change discussion potentially required: No finding touched a
  report claim, verdict, protocol, map or attribution text.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
protocols, maps and `governance/memory.md`. No matrix row is written; the
derived-verdict rules of #181 therefore do not apply to this change.

## Duplicate and version check against the registry

No registered source has either arXiv identifier or title; a search of
`evidence/SOURCES.md` and `REFERENCES.md` for "2606.13298", "2611.01265",
"Larsen" and "Eun" found no registered source. Each paper has one arXiv
version. K40 states that it is the accepted manuscript for SEAA 2026; K64's
arXiv comment reports acceptance at the JAWS 2 workshop. Neither published
version was searched for or read.

## Access method and its limits

- Both abstract pages and PDFs were fetched from `arxiv.org` with `curl` into
  directories of their own and converted with `pdftotext` in layout mode and
  in reading order.
- K40 v1: 16 pages, sha256 prefix `9f883d4c236362e8`. K64 v1: 8 pages, sha256
  prefix `dff03619855f2037`.
- K40, read in full: sections 1 to 7, Tables 1 and 2, figure captions and
  printed numbers, Data Availability, the reference list. Not read: the
  replication package. Plotted values that are not printed (Figures 2 to 4)
  were taken from the text.
- K64, read in full: sections 1 to 7, Tables 1 and 2, the Figure 1 caption,
  the reference list. Section 3 is set in two columns that the text
  extraction interleaves; it was read from both extractions. No data are
  published.

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K40 | P-2026-28, `evidence/primary/2026-larsen-architectural-smells-agentic-adoption.md` | arXiv v1, 2026-06-11 | Abstract page; PDF text (16 pages) | `9f883d4c236362e8` | Reviewed brief / In progress / — |
| K64 | P-2026-29, `evidence/primary/2026-eun-boundary-contracts-pilot.md` | arXiv v1, submitted 2026-10-31 | Abstract page; PDF text (8 pages) | `dff03619855f2037` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- K40. The register's figures match the paper. The affiliation "University
  of Southern Denmark (to confirm)" is confirmed. Added: the interval of the
  smell-count estimate (about −8.1% to +11.2%); the unstable-dependency
  count increase before correction; package growth and coupling metrics;
  differential attrition and the Lee bounds; the stale-snapshot sensitivity;
  control contamination; the authors' own statement that erosion proper
  needs an intended architecture. The register's "May weaken DES-1 at the
  architectural-smell level" is not adopted as a direction. Funding and
  conflicts: no statement in the paper.
- K64. The register's "arXiv v1, 3 November 2026" differs from the abstract
  page and the PDF, which give 31 October 2026 as the submission date; the
  brief records both. "Research entity: Unknown" is settled: all six authors
  give KPMG Korea. Added: one run per task; no test; coding by LLM-assisted
  review with one manual check; patches not executed; results for protected
  artifacts not reported; an undefined "Acceptable patches" row in Table 2.
  The register's "May support DES-2" is not adopted as a direction.

## Decisions and judgment calls

1. **Classification and IDs.** Both are primary empirical research, first
   submitted in 2026: P-2026-28 and P-2026-29, the next free numbers.
2. **Independence.** K40 follows the design of P-2025-12 and cites P-2026-02
   without sharing authors, data or outcome; treated as a separate evidence
   family. K64 shares nothing with a registered source.
3. **Design class.** K40 `quasi-experimental` (the rubric names staggered
   adoption and difference-in-differences). K64 is also placed under
   `quasi-experimental`, as a researcher-controlled comparison of two
   conditions on the same tasks without randomisation; with five major
   concerns its class has little effect on derived strength. An alternative
   reading is `descriptive, survey or case study` (a single-repository
   pilot). This is a judgment call for the reviewer.
4. **States.** `Reviewed brief` / `In progress` / —, as in earlier batches.
5. **Directions.** K40: DES-1 and ALT-1 `Cannot distinguish (indirect;
   weak)`; ALT-3, ALT-5 and DEBT-1 `Context`. The count result is a null with
   a wide interval on a structural proxy over six months; by the rule applied
   in batches 7 and 8 a proxy result in either direction does not set a
   direction when the card's endpoint is unmeasured. K64: DES-2 `Cannot
   distinguish (indirect; weak)`; DES-1, ALT-1 and ALT-5 `Context`. No matrix
   row is written.
6. **Major concerns.** K40: selection (differential attrition). K64:
   selection, measurement validity, precision, conflict of interest and
   transparency.
7. **Conflict of interest.** K40 `No concern` by the reading applied since
   batch 6 (university authors, no statement). K64 `Major concern`: company
   authors evaluating their own method, no statement; this follows the
   treatment of company affiliations in earlier batches. The open question
   about unstated items remains for the final-verification PR and the
   maintainer.
8. **Fisher tests in the K64 brief** are the author's rough guide, marked as
   ignoring the pairing of tasks; they are not a result of the paper.

## Repository-wide search and claim-to-source trace

Search on 2026-12-15 with `git grep -i` at the base `8bec611` over `report/`,
`README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` for
"2606.13298", "Mining Architectural Quality", "Larsen", "Moghaddam",
"2611.01265", "Boundary Contract" and "Heeyong": no hit.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B9-1 | Two new bibliography entries | `REFERENCES.md` | The briefs | Direct | Added in this commit |
| T147B9-2 | Two registry rows with "Can support" summaries | `evidence/SOURCES.md` | The briefs | Direct | Added in this commit |
| T147B9-3 | Two index entries | `evidence/primary/README.md` | The briefs | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses either source. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
K40: 90-16 = 74; 90-5-8 = 77; 29/180 = 16.1%; 16/90 = 17.8%; 13/90 = 14.4%;
     1,811/2,241 = 80.8%; 1,811/151 = 12.0; 52+21+16+1 = 90; 44+14+15+1 = 74;
     exp(-0.0698)-1 = -6.7%; exp(0.1201)-1 = +12.8%; exp(0.0108)-1 = +1.1%;
     exp(-0.0845)-1 = -8.1%; exp(0.1061)-1 = +11.2%;
     exp(0.0415)-1 = +4.2%; exp(0.1986)-1 = +22.0%;
     0.0108-0.1201 = -0.109; -6.7/(1-0.089) = -7.4
K64: 9/40 = 22.5%; 18/40 = 45.0%; 11/40 = 27.5%; 26/40 = 65.0%;
     9-7 = 2 and 18-11 = 7 of 19; Fisher exact two-sided:
     9/40 vs 18/40 p = 0.058; 7/21 vs 11/21 p = 0.35
```

Every quotation in the two briefs was checked by script against the extracted
texts; the strings not found are repository phrases (register wording, the
placeholder value and phrases of the hypothesis cards).

## Review 1 — 2026-12-15

[Independent review 1](issue-147-2026-12-15-c2-intake-batch-9-review-1.md)
(Claude Opus 5.5, head `66a80ce`) returned **Confirmed** with ten
non-material findings (N1 to N10). They were applied afterwards, each checked
against the original, and have not been reviewed again.

| Finding | Action |
| --- | --- |
| N1 (K40: the +30% yardstick is not like-for-like) | Sentence replaced with the reviewer's wording: a reference size for a different measure and sample; the paper's own code growth is the closer yardstick. |
| N2 (K40: "largest projects" applies to the 24 lost in analysis) | Selection item and registry row reworded. |
| N3 (K40: phrase attributed to the wrong card) | ALT-3 row reworded; the phrase is DES-1's. |
| N4 (K40: repository overlap not established) | Dependence note reworded; the citation of P-2024-01 added. |
| N5 (K40: causal verb) | Repository interpretation names the estimate and its assumptions. |
| N6 (K40: conflict-of-interest reading changes derived strength) | Note added to the item; the question stays open for the maintainer. |
| N7 (K64: who prepared gold records and coding is not stated) | "the authors'" replaced by "the study's" or "prepared within the study" in the brief, registry row, index line, bibliography entry and changelog. |
| N8 (K64: contracts and gold targets share a source of knowledge) | Sentence added to the Measurement item. |
| N9 (K64: "not executed" goes beyond §7) | Reworded in the brief and registry row: not assessed by running the test suite. |
| N10 (K64: "operational boundary"; "more closely") | Reworded in the brief and registry row. |

Decision 8 above and the remark in decision 7 are unchanged. N6 adds one
fact to the open maintainer question: for P-2026-28 the reading of an
unstated conflict-of-interest item decides between `Moderate` and `Weak`
derived strength when fit is direct.
