# Issue #147, C2 intake batch 1 — Flow A implementation record

Date: 2026-12-12. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-1`, base `origin/main` `3d298f1`. Input: the
[C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json) and the
[C2 discovery report](issue-147-2026-12-01-c2-discovery-report.md). Model: the
[#153 Batch B implementation record](issue-153-2026-11-29-batch-b-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #147 (C2); #143.
- Maintainer approval: C2 is the active cluster in #143; the maintainer's
  instruction of 2026-12-12 in the project thread approves, in this order,
  the open C1 PRs, the HUM-3 card and then the Flow A intake of the 26 accepted
  C2 candidates in reviewed batches.
- Selected primary flow: **Flow A — Add source**, for four objects.
- Files in scope: four new briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-12-issue-147-c2-intake-batch-1.toml`; RI
  output.
- Source IDs in scope: P-2023-04, P-2024-04, P-2025-15, P-2026-17.
- Evidence review required: Yes. Integration audit required: Yes
  (repository-wide); started here, not completed to `Verified`.
- Content synchronization assessment required: Yes (registry, briefs, index,
  bibliography).
- Independent reviewer available: Yes, a different model (Claude Opus 5.5) in a
  clean session.
- Substantive-change discussion potentially required: only if an audit finding
  touched a report claim, verdict, protocol, map or attribution text. None did.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
protocols, maps, `TERMINOLOGY_AND_ATTRIBUTION.md` and `governance/memory.md`
(open PR #175 refreshes the handoff; it is left to that PR to avoid a
conflict). The other 22 accepted C2 candidates follow in later batches.

## Batch choice

Batch 1 takes four of the nine accepted candidates of the Requirements node:
K46, K47, K12 and K13. K46 is the only controlled experiment on a requirements
function; K47, K12 and K13 are the three drafting-quality comparisons, read
together so that their common limits are judged the same way. Remaining
Requirements candidates: K11, K18, K19, K39 and K50.

## Duplicate and version check against the registry

Each candidate was searched in `evidence/SOURCES.md` and across the repository
by arXiv ID, first author and organisation. None is registered and none is a
version of a registered object. Related objects: none of the four shares an
author with a registered source. K46 cites Stray et al. (registered as
P-2025-14) in its discussion; this is a citation, not a dependence of results.

## Access method and its limits

- arxiv.org is reachable from this session since 2026-12-12. Each abstract page
  and PDF was downloaded with `curl` and the PDF converted with `pdftotext`,
  both in layout mode and in reading order. Every original was read in full as
  text.
- Every quotation in the briefs was compared by script with the converted text
  after normalising white space and line-break hyphens
  (`/tmp/w/qc.py`, not committed). All matched except one K12 quotation that
  spans a figure in the conversion; its two parts were read in place (§IV-A).
  This is a comparison with a text conversion, not with the PDF bytes.
- Figures were not inspected as images. Where a result exists only in a figure
  (K12 Figures 2–4; K13 Figures 3–5; K46 intervals in Figures 3–5), the brief
  says so and records no value from it.
- No supplementary package, publisher page or code repository was opened. No
  form was submitted and no account was used.

## Per-source record

| C2 ID | Source ID, file | Version reviewed | Access depth | PDF sha256 (first 16) | States set |
| --- | --- | --- | --- | --- | --- |
| K13 | P-2023-04, `evidence/primary/2023-ronanki-chatgpt-requirements-elicitation.md` | arXiv v1, 2023-07-14 | Abstract page; whole v1 PDF text (8 pages) | `0fed696bd801d3e2` | Reviewed brief / In progress / — |
| K12 | P-2024-04, `evidence/primary/2024-krishna-llm-srs-drafting.md` | arXiv v1, 2024-04-27 | Abstract page; whole v1 PDF text (9 pages) | `4d1062cdee07181b` | Reviewed brief / In progress / — |
| K47 | P-2025-15, `evidence/primary/2025-hymel-llm-vs-expert-requirements.md` | arXiv v2, 2025-02-04 | Abstract page; whole v2 PDF text (8 pages) | `ae099002ff3ff708` | Reviewed brief / In progress / — |
| K46 | P-2026-17, `evidence/primary/2026-broccia-llm-requirements-inspection.md` | arXiv v1, 2026-08-21 | Abstract page; whole v1 PDF text (21 pages) | `ec69c332939790ee` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- K46: the second affiliation is Chalmers University of Technology, not
  Blekinge; Florence and Trinity College Dublin are also named. Groups were
  matched on two self-reported scales; the text does not say the sequence was
  assigned at random. Every participant inspected Arkanoid in period 1 and
  Snake in period 2, so period is tied to document. The ChatGPT-first group's
  gain is "∼ 7%" in §4.2 and "6%" in the answer box. No funding statement.
- K47: the AI document was always "Document 01" and the human document
  "Document 02". The LLM prompt asked for at least 40 user stories, the job
  post for at least 20 features. The mean difference stated (1.122) differs
  from Table A-1 (1.103), and the test has 48 degrees of freedom against a
  stated n of 50. "720×" appears only in the abstract. The register's
  description of the sponsor's products is not in the paper and is not adopted.
- K12: the arXiv comments field names RE@Next! 2024 (the register had the venue
  as not stated). The register's "LLMs comparable to an entry-level engineer"
  is the abstract's claim; §IV-A ranks the human first draft best overall. The
  benchmark's author is described in three different ways. Timing used
  CodeLlama-13b, rating CodeLlama-34b. No funding statement and no threats
  section.
- K13: screened at abstract depth; now read in full. Affiliation printed on the
  paper is the University of Gothenburg. The questions ask for general
  requirements, not for a system. Funding: Vinnova project ASPECT. The arXiv
  comments field says "Accepted at SEAA 2023"; the publisher's page was not
  opened (corrected in round 1).

## Decisions and judgment calls

1. **Classification and IDs.** All four are primary empirical research (`P-`).
   IDs take the year of first submission and the next free number in that year.
2. **States.** All four are `Reviewed brief` because each original was read in
   full as text. Integration audit is `In progress` with `Last verified = —`.
   This PR does **not** propose `Verified`: three other PRs are open against
   `main` (#175, #176, #178), so the reviewed head would not stay up to date
   with `main`, which the same-PR rule requires. Final verification is planned
   as one separate PR for the whole C2 intake.
3. **Pre-review placeholder.** Briefs and work record carry `Corrections
   required` as a placeholder, as in #153; it records no reviewer finding.
4. **Source strength.** Each brief has the source strength checklist of
   `governance/templates.md`. Strength per hypothesis is not derived here; it
   is derived with fit beside each matrix row when the C2 matrices are written.
5. **Hypothesis directions (AC-2)** are inputs for the C2 matrices; no matrix
   or verdict is written. The three drafting comparisons are entered as weak or
   very weak support for ALT-1 for drafting only, and as `Context` for REQ-1,
   because none measures anything after the draft. K46 is `Context` for REQ-1
   (it concerns the ambiguity-discovery function, with LLM-assisted inspection
   and no propagation measure), weak `Weakens` for ALT-1 and `Cannot
   distinguish` for HUM-1 (changed from weak `Supports` in correction round 1).
6. **Proposed card HUM-3.** K46 also bears on the comprehension-asymmetry card
   proposed in draft PR #178 (an LLM aid at a checking step did not raise the
   checker's detection or save time). That card is not on `main`, so no brief
   names it; the link is to be made under #177 after #178 is decided.
7. **Abstract against body.** Where an abstract is stronger than the results
   section (K46 "negatively affects" against overlapping intervals; K12 "can
   match" against the human draft rated best), the brief records both and the
   repository interpretation follows the results section.

## Repository-wide search and claim-to-source trace

Search on 2026-12-12 with `git grep -i` over `report/`, `README.md`,
`protocols/`, `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
`GLOSSARY.md` and `DOCTRINE.md` for "2608.21298", "2501.19297", "2404.17842",
"2307.07381", "Broccia", "Hymel", "Crowdbotics", "Ronanki", "Jalote" and
"CodeLlama": no hit outside the files added or changed here. "requirements
inspection", "requirements smell" and "Requirements Elicitation" in `report/`,
`README.md` and `protocols/`: no hit.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147-1 | Four new bibliography entries | `REFERENCES.md` | Each brief | Direct | Added in this commit |
| T147-2 | Four registry rows with a "Can support" summary | `evidence/SOURCES.md` | Each brief | Direct | Added in this commit |
| T147-3 | Four index entries | `evidence/primary/README.md` | Each brief | Direct | Added in this commit |

No report chapter, README table, Evidence Map, Crisis Map, hypothesis card,
protocol or attribution text uses any of the four. **Protocol outcome for all
four: No protocol change.**

### Numbers recomputed (script)

Inputs are the reported values; output on 2026-12-12:

```text
K47: 272*0.00003 + 862*0.00006 = 0.05988; 0.05988/100 = 0.06%;
     8.450 - 7.347 = 1.103 (stated 1.122); sqrt(1.838) = 1.356 (printed SD 1.344);
     sqrt(5.231) = 2.287 (printed SD 2.266); 3600/720 = 5 s
K12: ChatGPT 840/38.67 = 21.7; 1440/33.33 = 43.2; 240/31 = 7.7; 720/28 = 25.7;
     mean of ratios 24.6; 810/32.75 = 24.7
     CodeLlama-13b 840/29.67 = 28.3; 1440/30.33 = 47.5; 240/16.67 = 14.4;
     720/26 = 27.7; mean of ratios 29.5
K13: 42 - 4 = 38
K46: none
```

## Checks

Recorded in the PR description for the pushed head: repository validator,
evidence-state check, Repository Intelligence build and verify, unit tests and
the local Repository Gate.

## Open items

- Independent review of this head (different model, clean session).
- Final verification of all C2 intake sources in one later PR.
- `governance/memory.md` is not updated here; see "Out of scope".

## Correction round 1 — 2026-12-12

The first independent review (Claude Opus 5.5, head `3383a40`,
[record](issue-147-2026-12-12-c2-intake-batch-1-review-1.md)) returned
`Corrections required` with seven material findings. All are applied:

| Finding | Correction |
| --- | --- |
| M1 Krishna: response-time change reversed | Now "from an average of 300 ms or less to a maximum of 500 ms" (Table V). |
| M2 Krishna: REQ-2 row said "self-checking" | Now "LLM rating of a human-written SRS on form criteria". |
| M3 Broccia: Confounding marked Minor | Now Major (carryover reported, period tied to document, sequence allocation not stated as random); two major concerns. |
| M4 Broccia: HUM-1 "Supports (weak)" | Now `Cannot distinguish`; the brief explains that in a two-by-two crossover the gain contrast is the treatment contrast, confounded with differential carryover, and that the figures depend on unprinted model terms. The replication package was not opened. |
| M5 Ronanki: text values contradicted by Figure 3 | Figure 3 rows for questions 1 to 5 were rendered and read by the author; the brief records the disagreements (Q5 unambiguity 6.40 not 5.4; Q5 feasibility ChatGPT higher; Q2 feasibility expert higher). The question 6 block was not read by the author and rests on the text. |
| M6 Ronanki: acceptance note omitted | "Accepted at SEAA 2023" per arXiv comments, not checked, in the brief, registry and `REFERENCES.md`. |
| M7 Hymel: non-significance written as equivalence | Brief and registry now say no significant difference in perceived completeness, not an equivalence test. |

Non-material observations applied: N1 (section label; authors' qualifier),
N2 (wording), N3 (security result, follow-on sentence, related DOI, January
2024 version, interpretation of LLM time), N4 ("main results"; spread and
attribution results; limiting interpretation), N5 (basis for the conflict mark;
Hymel transparency now Major, five major concerns), N6 (mediator adjustment;
"no credible time difference"; Broccia transparency now Minor). Left for the
C2 matrices: N7 (mapping `Context` and "very weak" to rubric values) and N8
(design class label; the derived class does not change).

## Review 2 and record commit — 2026-12-12

The repeat review (Claude Opus 5.5, head `18e4045`,
[record](issue-147-2026-12-12-c2-intake-batch-1-review-2.md)) returned
`Confirmed`: M1–M7 resolved, no new material finding, six non-material
observations. Applied after the review, in the same commit as the record and
**not reviewed again**: N-1 ("changed" for "loosened"), N-2 (wording of the
Figure 3 disagreement), N-3 and N-4 ("no significant" or "no credible"
difference in three headings and sentences), N-5 (review status text in the
briefs; front matter and work record set to `Confirmed`) and N-6 (wording of
the crossover contrast). Correction to the access section above: Ronanki
Figure 3, rows for questions 1 to 5, was read as an image in correction round
1; the reviewer also read question 6, which agrees with the text. No state
changes: all four sources stay `Reviewed brief` / `In progress` / —.
