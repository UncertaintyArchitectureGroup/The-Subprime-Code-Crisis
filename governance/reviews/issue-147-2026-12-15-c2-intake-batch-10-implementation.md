# Issue #147, C2 intake batch 10 — Flow A implementation record

Date: 2026-12-15. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-10`, stacked on batch 9 (draft PR #192, head
`600f8e4`), which is stacked on batches 8 to 1 (draft PRs #191, #189, #188,
#187, #186, #185, #180 and #179, base `origin/main` `96e3b5b`).
Input: the [C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 9 implementation record](issue-147-2026-12-15-c2-intake-batch-9-implementation.md).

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
- Selected primary flow: **Flow A — Add source**, for one object. The batch
  holds one source because the next candidate (K01, 82 pages) is taken
  separately.
- Files in scope: one new brief under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-15-issue-147-c2-intake-batch-10.toml`; RI
  output.
- Source ID in scope: P-2026-30.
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

No registered source has the arXiv identifier or title; a search of
`evidence/SOURCES.md` and `REFERENCES.md` for "2611.29916", "Ghimire" and
"Damian" found no registered source. The paper has one arXiv version. It is
set in a journal manuscript template; no published version was searched for.

## Access method and its limits

- The abstract page and PDF were fetched from `arxiv.org` with `curl` into a
  directory of their own and converted with `pdftotext` in layout mode and in
  reading order.
- K68 v1: 41 pages, sha256 prefix `ff646a8bfc933193`.
- Read in full: sections 1 to 8, Tables 1 to 9, figure captions and printed
  numbers, Statements and Declarations. Not read: the reference list except
  entries [31], [46], [72] and [73]; the replication package. In Figure 6b
  the extracted text prints the two group sizes in the wrong order beside the
  labels; the sizes were taken from the body text (1,728 agent-assisted).

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K68 | P-2026-30, `evidence/primary/2026-ghimire-agent-context-files-architecture.md` | arXiv v1, submitted 2026-11-23 | Abstract page; PDF text (41 pages) | `ff646a8bfc933193` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- The register's figures match the paper. Its date "24 November 2026"
  differs from the abstract page (23 November); the brief records both. The
  affiliation "University of Victoria (to confirm in Flow A)" is confirmed.
  Added: the odds ratio and its interval (2.6, 0.7 to 10.2) and the
  sensitivity checks; the equal pooled rates of flagged commits before review
  (the within-project odds ratio before review is 2.4);
  the repair counts; the lower-bound nature of the broken-rule count; that
  rule-breaking code mostly predates the rules; the median window of 67
  days; the second reviewer was not independent of the first author's
  labels. Funding and conflicts: stated (not applicable; none).

## Decisions and judgment calls

1. **Classification and ID.** Primary empirical research, first submitted in
   2026: P-2026-30, the next free number.
2. **Independence.** It cites P-2026-28 as related work and shares no data
   with a registered source.
3. **Design class.** `observational with controls` for the part that bears
   on the cards (the within-project commit comparison); the path-claim and
   rule-status results are descriptive measurements. This is a judgment call
   for the reviewer.
4. **States.** `Reviewed brief` / `In progress` / —, as in earlier batches.
5. **Directions.** DES-1 and ALT-1 `Cannot distinguish (indirect; weak)`
   (ALT-1 was `Context` before Correction round 1); DES-2, ALT-5 and DEBT-1
   `Context`. The commit comparison has the card's direction
   and an interval that includes no difference; nonsignificance is not read
   as equivalence in either direction. No matrix row is written.
6. **Major concerns.** Confounding and precision, both for the commit
   comparison. The path-claim estimates are more precise; the single
   precision mark follows the part that bears on the cards. This is a
   judgment call for the reviewer.
7. **Conflict of interest.** `No concern`; the paper states funding (not
   applicable) and competing interests (none), so the open question about
   unstated items does not arise here.
8. **Derived observation (corrected in Correction round 1).** The pooled
   rates of flagged commits are equal in the two groups (0.41% and 0.40%;
   the paper says "0.4% of each group"), while the within-project odds ratio
   before review is 2.4 (0.9 to 6.5). The paper does not report whether
   review was blind to commit group. The first version of this decision and
   of the brief said that the difference "appears after human review" and
   that review "was not blind"; review 1 showed both statements to be wrong
   or unsupported.

## Repository-wide search and claim-to-source trace

Search on 2026-12-15 with `git grep -i` at the base `600f8e4` over `report/`,
`README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` for
"2611.29916", "Map Match the Territory" and "Ghimire": no hit.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B10-1 | One new bibliography entry | `REFERENCES.md` | The brief | Direct | Added in this commit |
| T147B10-2 | One registry row with a "Can support" summary | `evidence/SOURCES.md` | The brief | Direct | Added in this commit |
| T147B10-3 | One index entry | `evidence/primary/README.md` | The brief | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses the source. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
33/184 = 17.9%; 54/184 = 29.3%; 32/184 = 17.4%; 5/40 = 12.5%;
1,728/7,480 = 23.1%; 7,480-1,728 = 5,752;
5/1,728 = 0.29%; 9/5,752 = 0.16%; ratio 1.85;
7/1,728 = 0.41%; 23/5,752 = 0.40%; 29 x 0.231 = 6.7;
1,332+65+331 = 1,728; 331/1,397 = 23.7%; 14/58 = 24.1%; 19/126 = 15.1%
```

Every quotation in the brief was checked by script against the extracted
texts; the strings not found are repository phrases (register wording, the
placeholder value and a phrase of the DES-2 card).

## Correction round 1 — 2026-12-15

[Independent review 1](issue-147-2026-12-15-c2-intake-batch-10-review-1.md)
(Claude Opus 5.5, head `6b7609d`) returned **Corrections required**: one
material and four non-material findings. Each was checked against the
original before the text was changed.

| Finding | Action |
| --- | --- |
| M1 (the author's observation that the difference "appears after human review", and the blinding remark) | Accepted; the error was the author's own inference, not a transcription. The paper's robustness check gives an odds ratio of 2.4 (0.9 to 6.5) on flagged breaks before review, a figure the brief itself printed. Derived calculations and Repository interpretation now state that the pooled flagged rates are equal while the within-project estimate before review is 2.4, and that the paper does not report blinding. Decision 8 and the Differences list are corrected. |
| N1 (67 days is a per-file window, not rule follow-up) | Repository interpretation and DEBT-1 row reworded. |
| N2 (omitted results) | Four quotations added to the findings: rules broken later (4), projects with any confirmed break (8 of 51), rules written without an agent trace (24 of 33), and raw missing rates for files first committed with an agent trace. |
| N3 (ALT-1 direction inconsistent with the comparison) | ALT-1 set to `Cannot distinguish (indirect; weak)`. |
| N4 (registry row labels pooled rates as within-project) | Registry row reworded. |

## Review 2 — 2026-12-15

[Independent review 2](issue-147-2026-12-15-c2-intake-batch-10-review-2.md)
(Claude Opus 5.5, head `2ccad7f`) returned **Confirmed** with four
non-material observations (N-a to N-d). All four were applied afterwards,
each checked against the original, and have not been reviewed again:
decision 5 names ALT-1 with DES-1; the odds ratio of 2.4 before review is
attributed to the paper (§4.3) rather than listed as a recomputation; the
four rules broken after writing are marked as the checker's status for each
rule; the corrected paragraphs are re-wrapped. The front matter of the brief
and the work record now carry `Confirmed`. The reviewer notes that the
cluster's model-diversity check is not provided by this review.

## Quotes and numbers check (E7) — 2026-12-16

Added after an automated PR comment noted that the record lacked the E7 run.
`tools/claim_check.py` entered the repository on 2026-12-15 at 15:12 UTC,
after review 2 was filed (11:30 UTC), so neither review could run it. The
author ran it on the final brief at head `a58f915`:

```text
python3 tools/claim_check.py evidence/primary/2026-ghimire-agent-context-files-architecture.md --source <plain-text copy of the original>
Sections checked: Research question, design and population; Directly observed findings; Source-author interpretation; Source strength; Limitations, conflicts and external validity
Original text SHA-256 ac6dd80e0708bc24e3e39f105a844d72e91b43ad2e57c3a191434ab39d45035b
Quotes: 29 found, 0 not found, 0 not checked
Numbers: 74 found, 0 not found, 0 not checked
```

The plain-text copy is the same `pdftotext` extraction of the arXiv PDF that
review 2 read. This is the author's run, not an independent review, and it
does not change the outcome of review 2.

Known limit of review 2, recorded by the reviewer and unchanged here: its
session read the independent-review skill and the round-1 record but did not
re-read `AGENTS.md`, `governance/independent-review.md` or the Flow A playbook
in full. Whether that requires a repeated review is the maintainer's decision;
the source stays `In progress` until final verification either way.
