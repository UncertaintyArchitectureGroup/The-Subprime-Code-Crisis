# Issue #147, C2 intake batch 7 — Flow A implementation record

Date: 2026-12-15. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-7`, stacked on batch 6 (draft PR #188, head
`022a710`), which is stacked on batches 5, 4, 3, 2 and 1 (draft PRs #187,
#186, #185, #180 and #179, base `origin/main` `96e3b5b`).
Input: the [C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 6 implementation record](issue-147-2026-12-15-c2-intake-batch-6-implementation.md).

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
  `governance/work-records/2026-12-15-issue-147-c2-intake-batch-7.toml`; RI
  output.
- Source IDs in scope: P-2026-24, P-2026-25.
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
`evidence/SOURCES.md` and `REFERENCES.md` for "Rahman" and "Begoug" found
nothing. K41 has three versions (23 January, 12 November and 14 November
2026); the register screened "v2, 13 November 2026 (v1 26 January 2026)" and
the reviewed object is v3, the latest. K42 has two versions (16 and 19
November 2026); the reviewed object is v2, as screened. Earlier versions were
not read or compared. Published versions were not searched for.

## Access method and its limits

- Both abstract pages and PDFs were fetched from `arxiv.org` with `curl` into
  directories of their own and converted with `pdftotext` in layout mode and
  in reading order.
- K41 v3: 12 pages, sha256 prefix `dd0c838048b9521f`. K42 v2: 60 pages, sha256
  prefix `5b41367adbfbe975`.
- K41, read in full: sections 1 to 9, Data Availability, Acknowledgement.
  K42, read in full: sections 1 to 13, Data Availability, Acknowledgement.
  Not read: both reference lists (K42's entries [82] and [83] excepted); both
  replication packages. Figures were read through their captions and the
  numbers printed in them.

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K41 | P-2026-24, `evidence/primary/2026-rahman-fate-of-agent-authored-code.md` | arXiv v3, 2026-11-14 | Abstract page; PDF text (12 pages) | `dd0c838048b9521f` | Reviewed brief / In progress / — |
| K42 | P-2026-25, `evidence/primary/2026-rahman-survival-measurement-choices.md` | arXiv v2, 2026-11-19 | Abstract page; PDF text (60 pages) | `5b41367adbfbe975` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- K41. The reviewed version is v3, not v2, and the abstract page gives other
  dates than the register. Added: the result is not confirmed within
  repository and merge month (0.96, 0.74 to 1.24); no difference in the first
  14 days and in restricted mean survival time; standard errors are clustered
  by PR; the intent classifier is unvalidated; the audit found the agent made
  substantive changes in 87.3% of audited cohort PRs. The register's "May
  weaken DES-1 (agent code not modified sooner)" is not adopted as a
  direction, because neither the card's exposure (coupling) nor its endpoint
  (later effort) is measured. Funding and conflicts: no statement in the
  paper.
- K42. The register's figures match the paper. Added: the 31-repository Devin
  comparison can detect only hazard ratios below 0.32 or above 3.13; Copilot
  carries the human-supervised effect; the manual intent labels show an
  adverse difference for human-supervised code (p = 0.038, 0.076 after
  correction) that the authors attribute to the labelled sample; 21.0% of
  sampled human-baseline PRs come from automation bots and 5.5% show
  undetected AI use; the window dimension was added after seeing results; two
  reporting gaps about second raters.

## Decisions and judgment calls

1. **Classification and IDs.** Both are primary empirical research, first
   submitted in 2026: P-2026-24 and P-2026-25, the next free numbers.
2. **One evidence family.** Same authors, same cohort; the second paper
   re-measures the first. Each brief, registry row and bibliography entry
   says so. When matrices are written, the two must not count as two
   supporting families.
3. **Design class.** Both `observational with controls` (survival models
   stratified by repository with covariates). The specification curve in K42
   is a robustness device, not a different design.
4. **States.** `Reviewed brief` / `In progress` / —, as in earlier batches.
5. **Directions.** Both: DES-1 and ALT-1 `Cannot distinguish (indirect;
   weak)`; ALT-3 and ALT-5 `Context`. Time to first change of a merged line is
   compatible with DES-1 (cost appearing as effort or propagation, unseen
   here) and with ALT-1. No matrix row is written.
6. **Major concerns.** K41: confounding and measurement validity. K42:
   confounding only; its measurement item is `Minor concern` because the
   tracker, the structural rule and the classifiers are validated against
   manual labels, and the proxy-to-effort gap is recorded as fit, not
   measurement. This is a judgment call for the reviewer.
7. **Conflict of interest.** `No concern` for both, by the reading applied to
   P-2026-23 in batch 6 (university authors, assessable from affiliation
   without a statement). The open question about unstated items remains for
   the final-verification PR and the maintainer.
8. **Re-runs of other studies in K42** are reported as the authors'
   approximations and are not used as evidence about those studies; K43 and
   K44 will be read from their originals.

## Repository-wide search and claim-to-source trace

Search on 2026-12-15 with `git grep -i` at the base `022a710` over `report/`,
`README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` for
"2601.16809", "2611.21784", "Will It Survive", "Revisiting the Survival" and
"Begoug": no hit.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B7-1 | Two new bibliography entries | `REFERENCES.md` | The briefs | Direct | Added in this commit |
| T147B7-2 | Two registry rows with "Can support" summaries | `evidence/SOURCES.md` | The briefs | Direct | Added in this commit |
| T147B7-3 | Two index entries | `evidence/primary/README.md` | The briefs | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses either source. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
K41: 492+491+412+44+31 = 1,470; 1,470+1,332 = 2,802;
     489+491+44+31 = 1,055; 1,055+412+1,327 = 2,794;
     218+71+20+16 = 325; (218+71)/325 = 88.9%; 218/325 = 67.1%;
     382,042+179,124+87,793 = 648,959; 2,347+3,765 = 6,112; 28.0-34.5 = -6.5
K42: 854,139-205,180-4,102 = 644,857; -680 = 644,177; 854,139-205,180 = 648,959;
     378,756+177,787+87,634 = 644,177; 67,398+48,867+48,182+13,340 = 177,787;
     36,537/87,634 = 41.7%; 140+21+10+44 = 215; 10/171 = 0.058; 161/215 = 74.9%;
     1,453+617+3,230 = 5,300; 166+88 = 254; (2,070-254)/2,070 = 87.7%;
     224+144+250 = 618; 0.38/0.008 = 47.5;
     Table 10 rows sum to Figure 10's 24/19/1 and 1/40/3
```

Every quotation in the two briefs was checked by script against the extracted
texts; the strings not found are repository phrases (register wording, the
placeholder value, one sentence of the hypothesis register) and, in the
P-2026-25 brief, one phrase quoted from P-2026-24 ("the 5,600 commits that
modify our lines"), which was found in that paper's text.

## Correction round 1 — 2026-12-15

[Independent review 1](issue-147-2026-12-15-c2-intake-batch-7-review-1.md)
(Claude Opus 5.5, head `d8dc4f2`) returned **Corrections required**: three
material and fourteen non-material findings. Each was checked against the
original before the text was changed.

| Finding | Action |
| --- | --- |
| M1 (K41: result for PRs merged from 16 May 2025 omitted) | Findings bullet added with the three estimates and the 133 Devin PRs; Repository interpretation, ALT-5 row, registry row and bibliography entry changed. |
| M2 (K42: "structural definition only" wrong) | Bullet heading reworded; PR-weighted within-repository result (0.765) and the estimate with file covariates added. |
| M3 (K42: adverse Devin results understated) | DES-1 row, source hypothesis comparison and Repository interpretation rewritten; findings bullet added for the window-variant permutation results and Table 6, marked post hoc. |
| N1, N6 | K41: task-type and file-history adjustments added as a finding and in the interpretation and Confounding item. |
| N2 | K41: second sentence of §6.1 quoted, with the kappa 0.38 note. |
| N3 | K41: the tension with "in any design we examined" stated; registry row says "in the paper's line-level designs". |
| N4 | K41: Table 2's own reason quoted; the two Devin estimates related to the tier and per-agent models of §3.2, stated as possible because the tables do not say it. |
| N5 | Registry row names the supervised-assistant estimate. |
| N7 | K41 Measurement item now rests on tracker, attribution and classifier; the proxy gap is recorded as fit, as in K42. |
| N8 | K42: like-for-like comparison with K41 Table 3 "Line, unweighted". |
| N9 | K42: reworded as a repository remark citing §12.2 and §12.3; "lower bound" removed. |
| N10 | K42: validation of the human baseline described as in §4.3; Figure 1 cited in the reporting gap. |
| N11 | K42: findings added for the first month, agent self-modification and the 37.7% figure. |
| N12 | DEBT-1 `Context` row added to K41; DEBT-1 named in K42's DES-1 row. |
| N13 | No change; the open question stays with the maintainer. |
| N14 | K42: §4.5 locator added; "for Devin" added to the interpretation. |

The suggested correction for N4 said the two tables "need not agree"; the
brief states this as a possibility, because the paper does not say which
model each table reports.

## Review 2 — 2026-12-15

[Independent review 2](issue-147-2026-12-15-c2-intake-batch-7-review-2.md)
(Claude Opus 5.5, head `a020e14`) returned **Confirmed** with six non-material
observations (N-a to N-f). All six were applied afterwards, each checked
against the original, and have not been reviewed again: the registry row and
one heading now limit the unweighted null to the main designs; the task-type
heading follows the paper; the two-week Devin share is described as an
untested descriptive share; the tracker note gives both locators and the
papers' differing accounts of renamed files; the exception for hunk units
with line-number tracking is stated; the first-month heading follows §5.2.
The front matter of both briefs and the work record now carry `Confirmed`.
