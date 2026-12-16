# Issue #147, C2 intake batch 4 — Flow A implementation record

Date: 2026-12-15. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-4`, stacked on batch 3 (branch
`issue-147-c2-intake-batch-3`, head `0c19007`, no PR yet), which is stacked on
batches 2 and 1 (draft PRs #180 and #179, base `origin/main` `3d298f1`).
Input: the [C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 3 implementation record](issue-147-2026-12-14-c2-intake-batch-3-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #147 (C2); #143.
- Maintainer approval: maintainer's instruction of 2026-12-12 in the project
  thread (Flow A intake of the 26 accepted C2 candidates in reviewed
  batches); the decision of 2026-12-14 recorded in
  [#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)
  lets intake continue while new matrices and verdicts wait for its phase 2.
  The maintainer approved access to the publisher's host on 2026-12-15.
- Selected primary flow: **Flow A — Add source**, for one object.
- Files in scope: one new brief under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-15-issue-147-c2-intake-batch-4.toml`; RI
  output.
- Source IDs in scope: P-2026-21.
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

No registered source has the DOI, the title or the author. P-2026-20 cites
an earlier version of this study (an SSRN working paper, "Does spec-driven
development reduce defects? An empirical test of industry claims across 119
open-source repositories") and notes that its treatment is defined at the
pull-request level; the two are by different authors with different data.
The SSRN version and the full version on Zenodo were not opened; the reviewed
object is the proceedings paper.

## Access method and its limits

- DOI resolved on 2026-12-15 to the publisher's landing page
  (`drops.dagstuhl.de`); the proceedings PDF was fetched with `curl` into a
  directory of its own and converted with `pdftotext` in layout mode and in
  reading order. sha256 prefix: `c28a29ded7936c57`; 20 pages.
- Read in full: abstract to the end of section 8. Not read: the reference
  list; the full version on Zenodo; the replication package.
- Tables 1 to 8 were read from the text layer.

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K39 | P-2026-21, `evidence/primary/2026-hill-specification-artifacts-defects.md` | Published version, 2026-10-05 | Landing page; proceedings PDF text (20 pages) | `c28a29ded7936c57` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- The register's figures are confirmed: 88,052 pull requests, 119
  repositories, matched defects −0.6 pp (p = 0.133), matched rework +0.5 pp
  (p = 0.146), within-author rework +1.2 pp (p = 0.001), the no-detected-AI
  subgroup −3.3 pp (p = 0.014), AI detection recall 24.2%.
- "25,209 specified PRs quality-scored": 25,209 pull requests were scored, of
  which 1,015 were later reclassified as unspecified (§4.2.2).
- "Funding: Unknown" and "Conflicts: Unknown": the paper has no funding or
  conflict statement.
- Added: the treatment is an issue or ticket reference in 97.5% of cases; the
  matched estimates carry no intervals; the sample was extended while no
  effect was evident; the author states that a small protective effect cannot
  be excluded.

## Decisions and judgment calls

1. **Classification and ID.** Primary empirical research, observational with
   controls. ID P-2026-21: publication year and the next free number.
2. **States.** `Reviewed brief` / `In progress` / —, as in earlier batches.
3. **Locator and quote per finding**, anticipating E7 of #181.
4. **Directions.** REQ-2 and ALT-6b are `Cannot distinguish`: the treatment is
   not the remedy a C2 card specifies, cost is not measured, and
   nonsignificant matched differences are not treated as evidence of no
   effect. The brief records that the rework estimates weigh against a
   rework reduction larger than about 0.2 points for this weaker form, and
   that the matched defect estimate does not exclude a reduction of up to
   about 1.4 points. The
   register's relationship "May weaken REQ-2 (in the issue/ticket-reference
   form)" is therefore not adopted as a direction. No matrix row is written.
5. **Title against body.** The title says specification artifacts "Do Not
   Reduce Defects"; the body says a small protective effect cannot be
   excluded. The brief follows the body.
6. **Conflict of interest** marked No concern, as in earlier briefs whose
   authors state nothing and sell nothing the result promotes.

## Repository-wide search and claim-to-source trace

Search on 2026-12-15 with `git grep` at `7ef572e` and at the base `0c19007` over `report/`, `README.md`,
`protocols/`, `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
`GLOSSARY.md` and `DOCTRINE.md` for "ESEM.2026.84", "Brenn Hill", "19415187"
and "Specification Artifacts in Open-Source": no hit.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B4-1 | One new bibliography entry | `REFERENCES.md` | The brief | Direct | Added in this commit |
| T147B4-2 | One registry row with a "Can support" summary | `evidence/SOURCES.md` | The brief | Direct | Added in this commit |
| T147B4-3 | One index entry | `evidence/primary/README.md` | The brief | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses the source. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
K39: 24,298/88,052 = 27.6%; (11,348+7,252+5,112)/24,298 = 97.6% (paper: 97.5%);
     18,600/24,298 = 76.5%; 100,247-12,195 = 88,052; 5,989/88,052 = 6.8%;
     9,754/77,814 = 12.5%; 11,820/88,052 = 13.4%; 25,209/88,052 = 28.6%;
     1/0.012 = 83
```

## Open items

- Independent review of this batch.
- The Intent and Design candidates; matrices and verdicts after phase 2 of
  #181; one final-verification PR for the whole C2 intake.

## Correction round 1 — 2026-12-15

The first independent review (Claude Opus 5.5, head `cf32e1c`,
[record](issue-147-2026-12-15-c2-intake-batch-4-review-1.md)) returned
`Corrections required` with two material findings and ten non-material ones.
All are applied:

| Finding | Correction |
| --- | --- |
| M1 (material) "no protective association under any of its models" | Now "that survives correction", naming the one nominal protective subgroup estimate. Index and changelog wording follow (N4). |
| M2 (material) REQ-2 row: nonsignificant defect result read as weighing against a reduction | The row now separates rework (estimates weigh against a meaningful reduction, subject to confounding) from defects (matched estimate in the claimed direction, not significant, a reduction of about one point not excluded). |
| N1 matched estimates "do not bound" the effect | The brief says the paper reports no interval and gives its own normal-approximation intervals, labelled as such. |
| N2 "within-author intervals" | "size-controlled within-author intervals", with the just-in-time-controlled results. |
| N3 omitted robustness results | Added: high-quality tiers and rework; issue-linked; recent months; size-only quality trend and the two near-significant dimensions; repository level; escaped defects. |
| N5 analysis bullet mislabelled models | Each level is named as in §4.3. |
| N6 AI-tagged defect sample | 5,324 for defects, 5,989 for rework. |
| N7 P-2026-20 cites an earlier version | Stated in the brief and in the version check above. |
| N8 search at an older commit | Re-run at the base `0c19007`; no hit. |
| N9 register relationship not listed as a difference | Recorded in decision 4. |
| N10 conflict-of-interest mark | Now No concern, as in earlier briefs. |

Author's check of the approximate intervals: defects z = 1.50, standard error
0.40 points, interval [−1.38, +0.18]; rework z = 1.45, standard error 0.34
points, interval [−0.17, +1.17].

## Review 2 and correction round 2 — 2026-12-15

The repeat review (Claude Opus 5.5, head `407f536`,
[record](issue-147-2026-12-15-c2-intake-batch-4-review-2.md)) found eleven of
the twelve corrections adequate and returned `Corrections required` on one
phrase in the correction to M1:

| Finding | Correction |
| --- | --- |
| A1 (material) "its only protective estimate" | Now "its only nominally significant protective estimate", followed by the nonsignificant estimates in the protective direction (matched defects, high-quality tiers, size-only quality coefficient). The phrase came from review 1's proposed wording, which the author adopted without checking it against Tables 4, 7 and 8. |
| B1 margins in the REQ-2 row and interpretation | Rework: "a reduction larger than about 0.2 points", citing the brief's approximate interval and the nominal subgroup; defects: "up to about 1.4 points". |
| B2 author experience (review 1, N3) not added although the table above says all were applied | Added to the REQ-1 row (median 64 against 116 prior commits, §6.1). The statement "All are applied" in round 1 was wrong on this item. |
| B3 repository-level quote | Scope (98 repositories) and the caution on nonsignificance added. |

This was the second `Corrections required` on this change. The corrections of
this round are not reviewed; the maintainer decides what follows.

## Maintainer decision — 2026-12-15

After the second `Corrections required` on this batch and the third on batch
3 (K19, P-2026-20), the maintainer chose on a decision card in the project
thread to accept both briefs with a recorded limitation: the corrections made
after the last review of each (batch 3 head `0c19007`, batch 4 head `41f3e4f`)
are not independently reviewed. Draft PRs are opened on that basis. The work
records keep `independent_review = "Corrections required"`, the outcome of the
last review actually held; neither brief is proposed as `Verified`, and the
final-verification PR for the C2 intake must review both again.
