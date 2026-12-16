# Issue #147, C2 intake batch 11 — Flow A implementation record

Date: 2026-12-15. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-11`, stacked on batch 10 (draft PR #193, head
`77c1440`), which is stacked on batches 9 to 1 (draft PRs #192, #191, #189,
#188, #187, #186, #185, #180 and #179, base `origin/main` `96e3b5b`).
Input: the [C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 10 implementation record](issue-147-2026-12-15-c2-intake-batch-10-implementation.md).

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
  holds one source because the paper has 82 pages and is the only
  experiment in the C2 set that measures later change effort.
- Files in scope: one new brief under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-15-issue-147-c2-intake-batch-11.toml`; RI
  output.
- Source ID in scope: P-2025-19.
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

No registered source has the arXiv identifier, the DOI or the title; a
search of `evidence/SOURCES.md` and `REFERENCES.md` for "2507.00788",
"10664-026-10889", "Echoes of AI" and "Borg" found no registered source.
Earlier discovery registers (#111, #145) list the object as a candidate on
hold or as context; the C2 register supersedes that routing for C2 use.

Versions. arXiv lists v1 (1 July 2025), v2 and v3 (26 February 2026). The
C2 register names the published article in Empirical Software Engineering
as the canonical version.

## Access method and its limits

- The abstract page and the v3 PDF were fetched from `arxiv.org` with `curl`
  into a directory of their own and converted with `pdftotext` in layout
  mode and in reading order.
- K01 v3: 82 pages, sha256 prefix `0e7527789f9d40f5`.
- **The published article was not read.** `link.springer.com` was added to
  the environment's allowed hosts with the maintainer's approval; the
  publisher's page then returned a browser check in place of the article.
  The brief, registry row, bibliography entry and changelog all say that
  the reviewed object is arXiv v3 and that the published version was not
  read. Whether the published text differs from v3 is unknown.
- Read in full: sections 1 to 7, Tables 1 to 12, figure captions, the
  Declarations, Appendices A, B.1, B.2 and C. Read for the model equations
  only: Appendices B.3 to B.5. Not read: Appendix D, the reference list
  except the entries for the registered report, He et al. and the
  replication package; v1 and v2; the registered report (arXiv 2408.10758);
  the replication package.

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K01 | P-2025-19, `evidence/primary/2025-borg-echoes-of-ai-maintainability.md` | arXiv v3, 26 February 2026 | Abstract page; PDF text (82 pages) | `0e7527789f9d40f5` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- **Canonical version.** The register names the published article; this
  intake reviewed arXiv v3 because the article could not be opened. The
  publication date the register left to Flow A stays open.
- **What is randomised.** The register calls Phase 2 an RCT, as the paper
  does. The brief adds that use of AI in Phase 1 followed stated habit and
  preference, so the code handed over comes from two groups of authors that
  differ in more than AI use; the paper says so itself (§3.2.2, §4.4).
- **Power.** Added: 75 of a planned 128 participants; power 0.57 for a
  medium effect; the authors' statement that the result is evidence against
  large effects only.
- **Bayesian results.** Confirmed: the CodeHealth estimate for code by
  habitual AI users (+0.10, +0.02 to +0.19). Added: the time estimate
  depends on the prior; perceived productivity points the other way with a
  wide interval.
- **Measurement.** Added: 67 completion times are participants' later
  estimates; 11 values removed.
- **Conflicts and funding.** Confirmed from the Declarations of v3.
- **Inconsistent figures inside the paper**, listed in the brief: the
  habitual-user speed-up (55.9%, about 60%, 59.6%); the count of Task 1
  solutions in §4.1.2 (75 against 76); Cronbach's alpha (0.82 against above
  0.85); 26.2% printed for 118 of 449. Six more were added in Correction
  round 1 (see below).

## Decisions and judgment calls

1. **Classification and ID.** Primary empirical research. The ID year
   follows first public submission (arXiv v1, 1 July 2025): P-2025-19, the
   next free number in that year.
2. **Reviewed object.** arXiv v3, stated on every surface. The alternative,
   leaving the candidate unregistered until the published article can be
   opened, would withhold the only experimental test of later change effort
   in the cluster; final verification should compare the published text.
3. **Independence.** No data shared with a registered source. The
   registered report by the same team is the design of this study, not a
   separate source of evidence.
4. **Design class.** `randomised`, for the assignment of Task 2
   participants to solutions. This is a judgment call for the reviewer,
   because the exposure the cards care about, use of AI when the code was
   first written, was not randomised. `randomised` and `quasi-experimental`
   are treated alike in the derivation rule.
5. **Directions.** DES-1 and ALT-1 `Cannot distinguish (within scope;
   weak)` (plain `Cannot distinguish` before Correction round 1); ALT-3, ALT-5,
   DEBT-1 and HUM-1 `Context`. The source measures the DES-1 endpoint
   (later change time by another developer) directly, so the label does not
   carry "indirect". The null is not read as equivalence, and so it is not
   `Weakens` for DES-1 or `Supports` for ALT-1; the authors themselves
   limit it to large effects. The scope limit (one small application, no
   coupling or ownership measure) is given in the row. No matrix row is
   written.
6. **Major concerns: four, per independent review 1** (three in the first
   version, which marked selection `Minor concern`). Selection (attrition by
   arm after randomisation is unstated), confounding (authors of the code not
   randomised; a judgment, stated as such in the brief), precision
   (underpowered by the authors' own calculation) and conflict of interest
   (the first author's employer owns the quality metric; three authors work
   for a firm that sells AI-accelerated delivery; both disclosed).
   Measurement is `Minor concern`.
7. **Conflict of interest.** `Major concern`, disclosed, consistent with
   earlier batches where company authors evaluate with or towards their own
   product or service. The result that would promote the product is the
   CodeHealth finding; the null on time does not promote either firm's
   product in an obvious way, and the brief does not claim that it does.
8. **Phase 1 results.** Reported as observational, with the authors' own
   caution. They concern the implementation step, which C1 cards cover; no
   C1 card or matrix is touched (the C1 matrices are being re-derived
   elsewhere), and the routing is left to final verification.
9. **Repository observations that are not in the paper**, marked as the
   repository's in the brief: that the Appendix B model equations have no
   term for Task 2 submissions that share a Task 1 solution; that the flow
   of Task 2 participants by group is not reported; that blinding of Task 2
   participants to how their starting code was written is not stated. Each
   is a statement about what the text does or does not contain.

## Repository-wide search and claim-to-source trace

Search on 2026-12-15 with `git grep -i` at the base `77c1440` over `report/`,
`README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` for
"2507.00788", "Echoes of AI" and "Borg": no hit.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B11-1 | One new bibliography entry | `REFERENCES.md` | The brief | Direct | Added in this commit |
| T147B11-2 | One registry row with a "Can support" summary | `evidence/SOURCES.md` | The brief | Direct | Added in this commit |
| T147B11-3 | One index entry | `evidence/primary/README.md` | The brief | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses the source. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
39+37 = 76; 40+35 = 75; 76+75 = 151; 151/449 = 33.6%;
38/118 = 32.2%; 38/106 = 35.8%; 75/225 = 33.3%; 73/151 = 48.3%; 16/38 = 42.1%;
136-173 = -37; 37/173 = 21.4%;
22/40 = 55.0%; 11/35 = 31.4%; 7/40 = 17.5%; 1/35 = 2.9%;
8/40 = 20.0%; 3/35 = 8.6%; 9/35 = 25.7%; 3/40 = 7.5%;
118/449 = 26.3%; 642.74/216.41 = 2.97;
34+2*14+3*3+4 = 75; 33+2*14+3*3+4 = 74
```

Every quotation in the brief was checked by script against the extracted
texts; the strings not found are repository phrases (register wording and
the placeholder value). One quotation that crossed a page break was
shortened.

## Correction round 1 — 2026-12-15

[Independent review 1](issue-147-2026-12-15-c2-intake-batch-11-review-1.md)
(Claude Opus 5.5, head `a687d1b`) returned **Corrections required**: three
material and twelve non-material findings. Each was checked against the
original before the text was changed; Figure 9 was rendered and read for
N1.

| Finding | Action |
| --- | --- |
| M1 (the stability of the CodeHealth estimate under all priors was omitted while the time estimate's sensitivity was reported) | Accepted; the omission was one-sided. The authors' sentence is quoted in the finding, the interpretation says the estimate is stable under all three priors and about half a standard deviation, and the registry row says so too. The three caveats stay. |
| M2 (selection is `Major concern`) | Accepted. Selection item replaced with the reviewer's text; the count is four major concerns; decision 6 changed. |
| M3 (registry row and index line misstate the Phase 2 flow) | Both reworded: 225 assigned, 75 valid solutions (40 and 35), 24 of 76 Task 1 solutions not evolved, 76 solutions from 75 participants. |
| N1 (further inconsistent figures in the paper) | Six items added to the list; Figure 9 cited for 76 and 52. |
| N2 (independence assumption concerns communication) | Reworded with the paper's phrase. |
| N3 (what the paper says about the unknown first developer) | Added. |
| N4 (Task 2 participants drawn from those outside the AI group) | Added to the Phase 2 bullet. |
| N5 (split of self-estimated times known only for Task 1) | Measurement item reworded. |
| N6 (Java skill of the evolving developers differed slightly; no model term) | Added to the Confounding item. |
| N7 (Phase 1 comments, refactoring and lint results) | One bullet added. |
| N8 (posterior probability for time; posterior mean and the authors' reading for perceived productivity) | Added. |
| N9 (He et al. is P-2025-12) | Dependence note corrected. |
| N10 (recruitment wording) | ALT-5 row quotes the paper. |
| N11 (author order) | Citation follows the paper's order. |
| N12 (direction labels) | DES-1 and ALT-1 are `Cannot distinguish (within scope; weak)`. |

Decision 9 stands with the wording of N2 and N3.

## Review 2 and correction round 2 — 2026-12-15

[Independent review 2](issue-147-2026-12-15-c2-intake-batch-11-review-2.md)
(Claude Opus 5.5, head `96584ab`) found all fifteen round-1 findings
resolved and returned **Corrections required** for one new material finding
from its fresh pass, with five non-material observations. This is the
second `Corrections required` on this change, so under the round limit the
next step is the maintainer's decision; the author did not start a third
review.

The corrections below were applied so that the text does not stay wrong
while the decision is pending. They have **not** been independently
reviewed.

| Finding | Action |
| --- | --- |
| M1 (the Source hypothesis comparison described the intervals of all three outcomes as including a moderate disadvantage; true for time only) | Accepted; the sentence was the author's own summary and was wrong for the quality score and for coverage. Replaced with the reviewer's text, which gives each interval. |
| N-a (the perceived-productivity estimate is also stable across priors) | Sentence quoted in the bullet. |
| N-b (intervals for CodeHealth and coverage; Bayesian coverage result) | Added to the two bullets. |
| N-c (Phase 1: simplification refactorings, documentation rules, unit tests, "significantly" without a test) | Bullet reworded and extended. |
| N-d (more than three invitations on a few occasions) | Added to the Selection item. |
| N-e (list of inconsistent figures in this record) | Pointer added. |

## Maintainer's decision and review 3 — 2026-12-15

The maintainer decided on 2026-12-15, on a decision card in the project
thread, that a third review of the corrected text should be done.
[Independent review 3](issue-147-2026-12-15-c2-intake-batch-11-review-3.md)
(Claude Opus 5.5, head `daedfb6`) returned **Confirmed**: review 2's
material finding and its five observations resolved, every quotation
verbatim, no new material finding, and four non-material observations on
which the outcome does not depend. Observation 3 (the stale review section)
is applied by recording the outcome: the front matter of the brief and the
work record now carry `Confirmed`. Observations 1, 2 and 4 are optional and
were not applied, so the reviewed text of the findings is unchanged. The
model-diversity check is not provided by this review.

## Quotes and numbers check (E7) — 2026-12-16

The author ran `tools/claim_check.py` on the final brief before the pull
request was marked ready for review. The reviews of this batch did not run it.

```text
python3 tools/claim_check.py evidence/primary/2025-borg-echoes-of-ai-maintainability.md --source <plain-text copy of the original>
Sections checked: Research question, design and population; Directly observed findings; Source-author interpretation; Source strength; Limitations, conflicts and external validity
Original text SHA-256 79c3e9b7f5dd509a718eed904b80321aedf34001fb0705f2efc1c0d7d40bef8f
Quotes: 47 found, 0 not found, 0 not checked
Numbers: 157 found, 1 not found, 0 not checked
  line 354: number not found: 150
```

The plain-text copy is the `pdftotext` extraction of arXiv 2507.00788v3 that
review 3 read. The one miss, 150, is a repository computation, not a number
the paper prints: the paper reports that 75 of the 225 assigned participants
submitted valid Task 2 solutions (§4.1.2), and 225 − 75 = 150. This is the
author's run, not an independent review, and it does not change the outcome
of review 3.
