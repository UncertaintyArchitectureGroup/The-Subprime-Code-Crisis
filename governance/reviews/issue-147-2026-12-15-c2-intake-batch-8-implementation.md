# Issue #147, C2 intake batch 8 — Flow A implementation record

Date: 2026-12-15. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-8`, stacked on batch 7 (draft PR #189, head
`1d74638`), which is stacked on batches 6, 5, 4, 3, 2 and 1 (draft PRs #188,
#187, #186, #185, #180 and #179, base `origin/main` `96e3b5b`).
Input: the [C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 7 implementation record](issue-147-2026-12-15-c2-intake-batch-7-implementation.md).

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
  `governance/work-records/2026-12-15-issue-147-c2-intake-batch-8.toml`; RI
  output.
- Source IDs in scope: P-2026-26, P-2026-27.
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
`evidence/SOURCES.md` and `REFERENCES.md` for "2607.09902", "2605.06464",
"Xia" and "Sawada" found no registered source. K43 has one version (10 July
2026), as screened. K44 has two versions (7 and 9 May 2026); the reviewed
object is v2, as screened; v1 was not read or compared. The arXiv comment on
K44 reports acceptance at EASE 2026; the proceedings version was not searched
for or read.

## Access method and its limits

- Both abstract pages and PDFs were fetched from `arxiv.org` with `curl` into
  directories of their own and converted with `pdftotext` in layout mode and
  in reading order.
- K43 v1: 13 pages, sha256 prefix `e7d586692aeba706`. K44 v2: 6 pages, sha256
  prefix `fae032e3dad5b9ae`.
- K43, read in full: sections I to IX, Tables I to VI, figure captions and
  the numbers printed in the figures. Not read: the reference list except
  entries [47], [49], [58], [84] and [85]; the artifact repository.
- K44, read in full: sections 1 to 8, the Acknowledgments, both tables and the
  reference list. The values plotted in Figure 2 are not printed, so the RQ1
  comparison could be read only from the authors' description. Not read: the
  replication package.

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K43 | P-2026-26, `evidence/primary/2026-xia-post-merge-fate-of-agentic-code.md` | arXiv v1, 2026-07-10 | Abstract page; PDF text (13 pages) | `e7d586692aeba706` | Reviewed brief / In progress / — |
| K44 | P-2026-27, `evidence/primary/2026-sawada-maintenance-of-agent-generated-files.md` | arXiv v2, 2026-05-09 | Abstract page; PDF text (6 pages) | `fae032e3dad5b9ae` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- K43. The register's "University of Illinois / Carnegie Mellon (to
  confirm)" is corrected: the affiliations are University of Illinois
  Urbana-Champaign and George Washington University. Added: the overall
  result is a null with a wide interval (0.85 to 1.45); the corrective
  estimates have lower bounds of 1.02 to 1.06 and are given as two different
  pairs of figures in the introduction and the results; intent labels were
  validated by one author on 100 commits; agentic commits make close to half
  of the changes to agentic lines; the no-review association comes from a
  model with covariates chosen after exploratory screening that explains 6%
  of the variation; the window is May 2025 to May 2026. The register's "May
  support DES-1" was first adopted as `Supports (very weak; indirect proxy)`
  and, after review 1, is not adopted as a direction (see Correction round
  1).
  Funding and conflicts: no statement in the paper.
- K44. The register's "Over 1,000 AI-generated files, about 3,200 changes" is
  corrected: 508 AI-generated and 508 human-generated files, with 1,543 and
  1,695 later commits. Added: no statistical test or interval is reported and
  RQ1 gives no numbers; Codex is excluded; the selection of the 100
  repositories is not explained; the authors name two alternative
  explanations for fewer commits. The register's "May weaken DES-1" is not
  adopted as a direction. Funding: JSPS and JST grants, stated in the paper.

## Decisions and judgment calls

1. **Classification and IDs.** Both are primary empirical research, first
   submitted in 2026: P-2026-26 and P-2026-27, the next free numbers.
2. **Independence.** K43 uses the Agents in the Wild dataset and different
   authors from P-2026-24 and P-2026-25, and is treated as a separate
   evidence family; Courtney Miller also co-authors P-2025-12 and P-2025-17,
   on other data. (Correction round 1: for P-2025-17 the identity rests on
   the name; see the brief's independence notes.) K44 draws on AIDev, the dataset behind P-2026-24 and
   P-2026-25, with different authors, unit and sample; each brief and
   registry entry says so. Whether K44 counts as a family of its own is left
   to the matrix stage.
3. **Design class.** K43 `observational with controls`. K44 `descriptive`:
   the samples are matched by repository and period, but no model, test or
   interval is reported, so the comparison is not treated as a controlled
   observational estimate. This is a judgment call for the reviewer.
4. **States.** `Reviewed brief` / `In progress` / —, as in earlier batches.
5. **Directions (as first written; changed for K43 in Correction round 1 to
   `Cannot distinguish (indirect; weak)` for DES-1 and ALT-1).** K43: DES-1
   `Supports (very weak; indirect proxy)`, ALT-1
   `Weakens (very weak; indirect proxy)`, REV-1, DES-2 and ALT-5 `Context`.
   The difference from P-2026-24 and P-2026-25 (`Cannot distinguish`) is that
   K43's outcome separates changes by bug-fixing commits from other changes,
   which is nearer to the later corrective work DES-1 predicts than time to
   first change of a line; it is still a proxy and the direction is marked
   very weak. K44: DES-1 and ALT-1 `Cannot distinguish (indirect; weak)`,
   ALT-3 and ALT-5 `Context`. No matrix row is written. These directions are
   a judgment call for the reviewer.
6. **Major concerns.** K43: confounding and measurement validity. K44:
   selection, confounding, measurement validity and precision.
7. **Conflict of interest.** `No concern` for both: K43 by the reading
   applied since batch 6 (university authors, no statement); K44 states
   public research grants. The open question about unstated items remains
   for the final-verification PR and the maintainer.
8. **The discussion section of K43** argues for an imbalance between the
   speed of generation and the speed of human review. It is recorded as the
   authors' argument, which they say they do not measure, and is not used as
   a finding. It is relevant to H0-B and to the HUM-3 card proposed in #177
   (draft PR #178, not merged), which this change does not touch.

## Repository-wide search and claim-to-source trace

Search on 2026-12-15 with `git grep -i` at the base `1d74638` over `report/`,
`README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` for
"2607.09902", "2605.06464", "Violent Delights", "Post-Merge Fate",
"Agent-generated Code Require", "Chunqiu", "Sawada" and "Xia and Miller": one
file, the P-2026-25 brief, which names "Xia and Miller, K43" and "Sawada et
al., K44" as studies that paper re-runs in approximation. That text is in
batch 7 and is not changed here.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B8-1 | Two new bibliography entries | `REFERENCES.md` | The briefs | Direct | Added in this commit |
| T147B8-2 | Two registry rows with "Can support" summaries | `evidence/SOURCES.md` | The briefs | Direct | Added in this commit |
| T147B8-3 | Two index entries | `evidence/primary/README.md` | The briefs | Direct | Added in this commit |
| T147B8-4 | P-2026-25 brief: these two studies named as re-run in approximation | `evidence/primary/2026-rahman-survival-measurement-choices.md` | P-2026-25, not these papers | Indirect (a third paper's account) | None; both new briefs say that account does not stand in for the originals |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses either source. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
K43: 2,860-29-2,631-1-17 = 182; 182-5 = 177; 1.75^0.1 = 1.058;
     157,388+13,729 = 171,117; 46,320/217,437 = 21.3%;
     169.8/(169.8+1,860.7) = 8.4%; 2,273.5-169.8-1,860.7 = 243.0
K44: 508+508 = 1,016; 1,543+1,695 = 3,238; 1,284/1,543 = 83.21%;
     259/1,543 = 16.79%; 1,576/1,695 = 92.98%; Table 1 sums 1,691 and 1,532;
     1,543/508 = 3.04; 1,695/508 = 3.34; 3.04/3.34 = 0.91;
     (181+219)/1,543 = 25.9%; (284+256)/1,695 = 31.9%
```

Every quotation in the two briefs was checked by script against the extracted
texts; the strings not found are repository phrases (register wording, the
placeholder value, one sentence of the hypothesis register, and the two
phrases quoted from the P-2026-25 brief).

## Correction round 1 — 2026-12-15

[Independent review 1](issue-147-2026-12-15-c2-intake-batch-8-review-1.md)
(Claude Opus 5.5, head `23398af`) returned **Corrections required**: two
material and ten non-material findings. Each was checked against the original
before the text was changed.

| Finding | Action |
| --- | --- |
| M1 (K43: `Supports` for DES-1 and `Weakens` for ALT-1 not supported; asymmetric with batch 7) | Accepted. Both rows are now `Cannot distinguish (indirect; weak)` with the reviewer's wording, checked against Tables IV and V, §IV-A and P-2026-25 §11.1; the source hypothesis comparison is rewritten. |
| M2 (K43: nonsignificance read as no difference) | Findings heading, corrective-split sentence, Repository interpretation, comparison, registry row, index line, bibliography entry and changelog now say "no significant difference" with the interval. |
| N1 | "Agentic maintenance burden" defined in the findings bullet, the REV-1 row and the registry row as the per-project hazard ratio for overall termination; "later cost" replaced. |
| N2 | Source-author interpretation notes that the test-share estimate lies opposite to the authors' stated expectation; DES-2 row qualified. |
| N3 | Calendar-period check added to the ALT-5 row. |
| N4 | The limitation about unobservable AI assistance in the human baseline added, with the authors' note on intent labels near category boundaries. |
| N5 | One sentence on the removal bars of Figure 7 added; the bar values are not transcribed, because they were read by position. |
| N6 | The sentence on clustering now distinguishes the survival models from the mixed models. |
| N7 | Independence notes reworded: datasets, not repositories; the identity of the P-2025-17 co-author rests on the name; [58] is a citation only. |
| N8 | K44 Measurement item: later commits attributed by committer name. |
| N9, N10 | No change; the conflict-of-interest question stays open for the maintainer. |

Added by the author while checking M2 against Table IV, not raised by the
reviewer: the housekeeping finding in the K43 brief omitted two significant
operational categories (merge, release or versioning 0.28 [0.16, 0.51];
build, configuration or CI 0.58 [0.34, 0.99]) and the test estimate (1.54
[0.96, 2.47]); these are now reported, with the count of 18 estimates and
the absence of a stated adjustment for multiple comparisons. The changelog
sentence that the two papers "point in different directions" is replaced,
because neither now carries a direction.

## Review 2 — 2026-12-15

[Independent review 2](issue-147-2026-12-15-c2-intake-batch-8-review-2.md)
(Claude Opus 5.5, head `f471ce5`) returned **Confirmed** with four
non-material observations (N-a to N-d). All four were applied afterwards,
each checked against the original, and have not been reviewed again: the
P-2026-25 re-run figures are again marked as not significant, with §10 as
locator; the lower bounds are attributed to their tables (1.02 Fine-Gray,
Table IV; 1.05 to 1.06 Cox, Table V) in the brief and the registry row;
decision 2 carries a note on the name-based identity; the independence notes
record that P-2026-25 describes this paper's attribution differently. The
front matter of both briefs and the work record now carry `Confirmed`.
