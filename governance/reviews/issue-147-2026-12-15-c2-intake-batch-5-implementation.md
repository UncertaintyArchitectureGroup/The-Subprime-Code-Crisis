# Issue #147, C2 intake batch 5 — Flow A implementation record

Date: 2026-12-15. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-5`, stacked on batch 4 (draft PR #186, head
`14b889e`), which is stacked on batches 3, 2 and 1 (draft PRs #185, #180 and
#179, base `origin/main` `3d298f1`).
Input: the [C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 4 implementation record](issue-147-2026-12-15-c2-intake-batch-4-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #147 (C2); #143.
- Maintainer approval: maintainer's instruction of 2026-12-12 in the project
  thread (Flow A intake of the 26 accepted C2 candidates in reviewed
  batches); the decision of 2026-12-14 recorded in
  [#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)
  lets intake continue while new matrices and verdicts wait for its phase 2.
- Selected primary flow: **Flow A — Add source**, for two objects.
- Files in scope: two new briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-15-issue-147-c2-intake-batch-5.toml`; RI
  output.
- Source IDs in scope: P-2026-22, P-2025-17.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model (Claude Opus 5.5) in a
  clean session.
- Substantive-change discussion potentially required: No finding touched a
  report claim, verdict, protocol, map or attribution text.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
protocols, maps and `governance/memory.md`.

## Duplicate and version check against the registry

No registered source has either arXiv identifier or title. Courtney Miller, a
co-author of K25, is a co-author of P-2025-12 (a different study with
different data); a surname search of `evidence/SOURCES.md` found no other
overlap. Both abstract pages list one version only on 2026-12-15. Published
versions were not searched for.

## Access method and its limits

- Both abstract pages and PDFs were fetched from `arxiv.org` with `curl` into
  directories of their own and converted with `pdftotext` in layout mode and
  in reading order.
- K53: 8 pages, sha256 prefix `ab9c35e2f3fccda6`. K25: 12 pages, sha256 prefix
  `5f1cef0bc28e6530`.
- Read in full: both texts up to the reference lists. Not read: the reference
  lists; the content of figures beyond captions (K25 Figures 1 to 4, K53
  Figures 1 and 2).

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K53 | P-2026-22, `evidence/primary/2026-salgado-neto-ai-supported-requirements-elicitation.md` | arXiv v1, 2026-06-23 | Abstract page; PDF text (8 pages) | `ab9c35e2f3fccda6` | Reviewed brief / In progress / — |
| K25 | P-2025-17, `evidence/primary/2025-ulloa-product-manager-genai-delegation.md` | arXiv v1, 2025-10-02 | Abstract page; PDF text (12 pages) | `5f1cef0bc28e6530` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- K53. The register's figures are confirmed (manual document overall 2.5; AI
  conditions 3.5 to 4.0). Added: one document per condition; conditions C and
  D have no participants and C was run by the authors; the rating scale and
  blinding are not stated; the models in C and D are not named; the paper has
  no funding or conflict statement ("Unknown at screening depth" in the
  register). The text's statement that the model-only scores "remained below"
  the collaborative-plus-AI conditions holds on five of seven criteria against
  B and six of seven against D; two criteria tie with B and one with D.
- K25. The register's figures are confirmed (885 responses, 17%; telemetry for
  731; 15 interviews). "Funding: Microsoft" is the register's inference; the
  paper has no funding statement. Added: all seven authors list a Microsoft
  affiliation; the percentages "of ICs" have no stated denominator and do not
  reconcile with Table 1; the statement on hesitating to delegate
  specifications carries no count; "performative posturing" is one
  respondent's phrase.

## Decisions and judgment calls

1. **Classification and IDs.** Both are primary empirical research, design
   class descriptive. P-2026-22 and P-2025-17: year of first submission and
   the next free number in each year.
2. **Design class of K53.** The authors call it a controlled experiment and a
   quasi-experiment. With one group and one document per condition, two
   conditions without participants and no assignment procedure, the brief
   classes it as descriptive and records the authors' labels.
3. **States.** `Reviewed brief` / `In progress` / —, as in earlier batches.
4. **Locator and quote per finding**, anticipating E7 of #181.
5. **Directions.** K53: ALT-1 `Supports (very weak; document ratings only)`,
   in line with the three drafting comparisons of batch 1; REQ-1 and REQ-2
   `Context`. K25: INT-2, REQ-2, REQ-1, H0-B and HUM-1 all `Context`, because
   the study compares nothing and measures no outcome; the register's "may
   support the ownership condition in INT-2/REQ-2" is not adopted as a
   direction. No matrix row is written.
6. **Conflict of interest.** K25 Major concern (authors affiliated with the
   maker of the tools studied; no statement). K53 Minor concern (no statement;
   relationship to the evaluated platform not stated in the paper, and not
   investigated outside it).
7. **Card HUM-3** is not referenced, because it is not on `main` (PR #178).

## Repository-wide search and claim-to-source trace

Search on 2026-12-15 with `git grep -i` at the base `14b889e` over `report/`,
`README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` for
"2606.24060", "2510.02504", "Salgado", "Strateegia", "Ulloa" and "Delegating
Work to Generative": no hit.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B5-1 | Two new bibliography entries | `REFERENCES.md` | The briefs | Direct | Added in this commit |
| T147B5-2 | Two registry rows with "Can support" summaries | `evidence/SOURCES.md` | The briefs | Direct | Added in this commit |
| T147B5-3 | Two index entries | `evidence/primary/README.md` | The briefs | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses either source. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
K53: B-A = +1.0, +2.0, +1.0, +1.0, +0.5, +1.5, +1.5; D-B = +0.5, 0, 0, 0, +0.5, 0, 0;
     B-C = +0.5, +0.5, +0.5, 0, 0, +1.0, +0.5;
     mean of six criteria: A 2.58, B 3.75, C 3.33, D 3.92
K25: 885/5,111 = 17.3%; 731/885 = 82.6%; 604+127 = 731; 28+125+186+114+278 = 731;
     436+270+17+2+1 = 726; 474+58+26+19+135 = 712; 66+8+4+3+21 = 102;
     379+263+224+69+314 = 1,249; 62+16+3 = 81 (+ two of "<1%"); 91/0.12 = 758
```

Every quotation in the two briefs was checked by script against the extracted
texts; the only strings not found are repository phrases (register routing and
relationship wording, the placeholder value).

## Open items

- Independent review of this batch.
- The remaining Intent and Design candidates; matrices and verdicts after
  phase 2 of #181; one final-verification PR for the whole C2 intake.
