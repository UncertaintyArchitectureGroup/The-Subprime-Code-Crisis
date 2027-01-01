+++
source_ids = ["P-2026-09"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Armesto and Kolb: four successive agentic delivery configurations in three modernization programs

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a session compared this brief with the original for REV-1 and TST-2. What it
found is added under *Further results of the original*, and one passage that was wrong,
imprecise or out of date is corrected
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-2 `Cannot distinguish` / `Weak` (`armesto-chiron-vendor`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`armesto-chiron-vendor`); TST-1 `Cannot distinguish` / `Weak` (`armesto-chiron-vendor`); TST-2 `Cannot distinguish` / `Weak` (`armesto-chiron-vendor`);
the assessment sentences that name it are traced in the
[C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md) (section "Flow D integration audit (cluster
end, same PR)"). `report/appendices/mechanism-hypotheses.md` is added to
`Current use` here and in the [Source Registry](../SOURCES.md). Source, version
and findings are unchanged; evidence review stays **Reviewed brief**.

Integration audit is proposed as **Verified / 2026-11-30** in the separate
final verification PR for #146 (verification-proposal commit of 2026-11-30). PR
#159 merged the #146 use with this source at `Needs re-verification` / —,
because its previous `Last verified` (2026-11-29, #153) left no strictly later
date on that day. The cluster-end audit of the #146 use, in the C1
implementation record, was part of the head that the #146 review 3
([record](../../governance/reviews/issue-146-2026-11-29-c1-review-3.md))
confirmed; that review did not verify this source. The final audit against
`main` at `84d32ed` (after PRs #160 and #161) is in the
[final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md):
every use, this brief, the registry row and `Current use` are unchanged since
#159, and no sentence that names this source changed on `main` after #159.
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv submission history lists v1 (20 March 2026) only.
Correction round 2 (2026-11-30, PR #164, repeat independent review F-2): the source
calls only V1 "tool-centric" and describes V2 as CLI-orchestrated pipelines, so the
register's COD-2, REV-1 and TST-1 sentences, the registry support limit and this
brief's title and summary lines now name V1 and V2 separately instead of grouping
both as tool-centric. Figures, matrix directions and strengths are unchanged.

As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, this head already carries the proposed state, the proposed date and
`independent_review = "Confirmed"` in the front matter. **No independent review
of this final verification has taken place yet**: these values are a proposal
for the review to be recorded at
`governance/reviews/issue-146-2026-11-30-final-verification-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-11-30;
any other outcome or date changes the state or date in a new commit and the
review is repeated. The #153 sections and bullets below (*Current state*, the
dated #153 search and the *Integration status* history under *Repository
integration audit*, and *Independent review*) are history: the #153
reviews confirmed this source and its earlier use with `Verified /
2026-11-29`, which #146 reset; this section supersedes them as the current
state.

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D24, routed "Accept for Flow A" in the
[#111 Candidate Register continuation](../../governance/reviews/issue-111-2026-10-23-candidates-continuation.json)).
Evidence review is **Reviewed brief**; integration audit is proposed as
**Verified / 2026-11-29** in this verification-proposal commit (implementation
record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new
commit and the review is repeated. The work record keeps a non-`Confirmed` value
until the record-only commit (F-4). See the
[Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).

## Citation, version and access

Maximiliano Armesto and Christophe Kolb. *Orchestrating Human-AI Software
Delivery: A Retrospective Longitudinal Field Study of Three Software Modernization
Programs*. [arXiv:2603.20028v1](https://arxiv.org/abs/2603.20028v1), 20 March 2026,
the only version listed (comment: 18 pages, 4 figures, 12 tables). No journal
reference; preprint.

**P-2026-09; primary empirical research; retrospective descriptive field study by the
platform developer.** Reviewed object: arXiv **v1**. Read on 2026-11-29 through WebFetch
(abstract page and v1 HTML, two passes; quotes and Table 3 confirmed by exact-string
prompts; per-project table values extracted by the helper model and cross-checked by
recomputing Table 3 from them; figures seen only as captions until 2026-12-31, when
Figures 1 to 3 were read as images).

## Research question, design and population

RQ1: how delivery durations change across platform versions and relative to a
traditional baseline; RQ2: validation outcomes and first-release coverage; RQ3:
modelled raw and senior-equivalent effort under staffing scenarios; RQ4: which
platform changes are most plausibly associated with the gains (§2.4). Three
modernization programs at one firm: Bank (~30k LOC, COBOL to Python/Next.js/
PostgreSQL), ACAS (~400k LOC accounting system) and Mortgage (~30k LOC, .NET 3 to 8,
Angular to React). Five configurations: a traditional baseline, then V1
(tool-centric agent use), V2 (CLI-orchestrated pipelines), V3 (shared workspace,
task board, acceptance-criteria validation) and V4 (repository and PR workflows,
code review, monitoring, hybrid human–agent execution) of the authors' platform,
Chiron; 15 project-version cells, successive and dependent, no significance tests.
**Provenance of the cells is not stated.** The paper does not say whether any of the
three programs was actually delivered by a traditional team, or whether a program
was executed again under each platform version; Table 2 gives a traditional
duration per project without saying how it was obtained. It states only that the
benchmark "was compiled retrospectively from engineering records and practitioner
recall", that "The versions are not independent replications" and that the source
manuscript "did not contain a cell-level provenance matrix" (partial quotes). The
15 cells are therefore a retrospective benchmark, not 15 observed deliveries.
Observed: stage durations (analysis, planning, implementation, validation; deployment
excluded), task counts, validation-stage issues and first-release coverage. Abstract
(verbatim): "The benchmark was assembled retrospectively from engineering records
and practitioner recall." Effort is modelled (§3.3, verbatim): "These scenarios are
used only for modeled effort calculations. They are not direct labor-hour logs."

## Directly observed and modelled findings

Every summary result of §4:

- **Portfolio (Table 3).** Summed weeks / raw person-days (modelled) /
  senior-equivalent days (modelled) / validation issues per 100 tasks / task-weighted
  coverage: Traditional 36.0 / 1,080 / 1,080 / 8.03 / 77.0%; V1 28.6 / 715 / 429 /
  8.63 / 52.6%; V2 26.4 / 660 / 396 / 8.17 / 57.6%; V3 13.8 / 345 / 207 / 4.19 /
  83.4%; V4 9.3 / 232.5 / 139.5 / 2.09 / 90.5%.
- **Contrasts (Table 4).** Traditional → V4: 3.87× faster, issue load −74.0%,
  coverage +13.4 points; modelled effort −78.5% (raw) and −87.1% (senior-equivalent).
  V1 → V4: 3.08× faster, issue load −75.8%, coverage +37.9 points.
- **Absolute counts (Tables 6–8, summed).** Tasks: 3,200 (traditional) and 5,850
  for each of V1–V4 (Bank 400 → 800, ACAS 2,500 → 4,500, Mortgage 300 → 550).
  Validation issues: 257 (traditional), 505 (V1), 478 (V2), 245 (V3), 122 (V4).
  Against the baseline in absolute terms: V1 +96.5%, V2 +86.0%, V3 −4.7%, V4
  −52.5% (per 100 tasks: +7.5%, +1.7%, −47.8%, −74.0%). Because the task
  denominator rises by 83%, the normalized loads understate the V1/V2 increase
  and overstate the V4 reduction.
- **Adverse results for V1 (tool-centric) and V2 (CLI-orchestrated) (Tables 3, 6–9).** V1 and V2 had higher
  validation issue loads than the baseline at portfolio level (8.63, 8.17 versus
  8.03), lower coverage in every project, and longer validation stages in every
  project (Bank 3.0 versus 2.0 weeks; ACAS 7.0 versus 4.0; Mortgage 2.0 versus 1.5),
  while implementation stages shortened.
- **V4 review containment (Table 12).** About half the issues found before
  validation were contained (251 pre-validation, 122 reached validation; counts
  approximate per the source).
- **Sensitivity.** Senior-equivalent effort reduction 78.5–91.4% across junior
  weights 1.00–0.25 (Table 5); leave-one-project-out duration ratio 0.243–0.275 and
  coverage gain +7.8 to +14.3 points (Table 11).
- **Where gains fall (§4.4, verbatim).** "The interpretation is that the system
  reduces time-to-engineering-readiness, not only time-to-code."
- **Caution (§4.5, verbatim).** "The main downstream quality metric is not a pure
  measure of defect generation" (partial quote).

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REV-1 and TST-2 are labelled under the records of
2026-12-31, a session that had seen no label compared this brief with the original for
results that it did not record (rule *What a brief leaves out*,
`governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-06.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Members of the modelled teams | "Traditional team = {1 architect, 2 backend, 1 frontend, 2 QA}" (6 people). "Agentic team = {1 senior architect, 2 junior AI operators, 2 junior QA}" (5 people). These are staffing scenarios, "not direct labor-hour logs". No reviewer role or review time is listed. | p. 6, §3.3 |
| Stages that are measured | The measured stages are S = {Analysis, Planning, Implementation, Validation}. PR review (added in V4) is not a stage and has no duration or effort of its own. | pp. 6 and 11 |
| Issue load of version 4 without one program | Table 11 also gives the issue-load ratio (V4/traditional): all projects .260; without Bank .255; without ACAS .291; without Mortgage .256. | p. 17, Table 11 |
| Weeks of validation, by program | Validation weeks for Bank/ACAS/Mortgage: traditional 2.0/4.0/1.5; V3 1.5/2.0/1.0; V4 1.0/1.5/0.8. Sums (repository calculation): 7.5 for the traditional process, 12 (V1), 12 (V2), 4.5 (V3), 3.3 (V4). | p. 15, Tables 6-8; p. 11, Figure 4 |
| Checks in each version | V1 had "limited integrated validation or repository-native review". V2 is "CLI-orchestrated delivery pipelines for context preparation, implementation, and validation". Figure 1: acceptance criteria are created in planning ("define done before code"), validation is "check against task acceptance criteria", and the tool execution layer does "edit, test, migrate, validate". The paper does not say who writes the criteria or whether a person or a tool decides in validation. | p. 4, Table 1; p. 2, Figure 1 |
| Reviewer and shared responsibility in Figure 1 | Figure 1 shows a human "Reviewer" and a "PR / review loop", and "centaur = human-agent co-execution and shared responsibility". No share or depth of review and no ownership measure is reported. | p. 2, Figure 1 (text is inside the image) |
| The authors on what changed between versions | "Across V1 through V4, multiple things can change at once: model capability, prompts, context-construction procedures, workflow maturity, review habits, and operator skill." | p. 12, §5.1; p. 13, §6 |
| Issues found before validation | Pre-validation counts exist "For V4 only". The paper nevertheless says §4.5 shows that "review-stage containment increases in V4", with no count for any other configuration. It also says V4 moves discovery to review "where rework is usually cheaper" (rework not measured) and that review "likely diverts some issues". | p. 5, §3.2; p. 10, §4.3; p. 11, §4.5; pp. 13-14, §6 |
| Issue load of version 2, by program | ACAS V2 issue load is 8.00 per 100 tasks, equal to its baseline of 8.00. Bank and Mortgage are higher. | p. 16, Table 9; Figure 3 |

## Derived calculations

Recomputed by script from the per-project values: summed weeks, raw and
senior-equivalent days (5 days × headcount or SEE × weeks), issue load and
task-weighted coverage reproduce every Table 3 row exactly. 36.0 / 9.3 = **3.87**;
28.6 / 9.3 = **3.08**; 90.5 − 77.0 = 13.5 points from rounded values (stated
13.4, rounding); containment 1 − 122 / 251 = **51.4%**. From Tables 6–8: task
totals 400 + 2,500 + 300 = 3,200 and 800 + 4,500 + 550 = 5,850 (+82.8%);
validation issues 35 + 200 + 22 = 257, 80 + 380 + 45 = 505, 76 + 360 + 42 = 478,
40 + 180 + 25 = 245, 20 + 90 + 12 = 122; 257 / 32.00 = 8.03 and 122 / 58.50 = 2.09
per 100 tasks, matching Table 3; absolute changes 505 / 257 − 1 = +96.5%,
478 / 257 − 1 = +86.0%, 245 / 257 − 1 = −4.7%, 122 / 257 − 1 = −52.5%.

## Source-author interpretation

Abstract (verbatim): "the largest gains from agentic software delivery appear when
AI is embedded in an orchestrated workflow" and "the results should be interpreted
descriptively rather than causally". §1 (verbatim): "It does not identify the
contribution of any single foundation model, prompt, tool, or workflow feature."

## Repository interpretation

A vendor-authored, retrospective, descriptive record with a pattern directly relevant to
the thesis: the first two agentic configurations, V1 (tool-centric agent use) and V2
(CLI-orchestrated pipelines), shortened implementation but lengthened validation and,
over the three projects together, raised validation-stage issue load relative to the
traditional baseline (in one project, ACAS, the load with V2 equals the baseline, 8.00
per 100 tasks, Table 9; the count of issues there rose from 200 to 360 with the number
of tasks, Table 7), while later configurations that added shared planning,
acceptance-criteria validation and review workflows shortened every stage and lowered
issue load. Successive configurations at one firm are confounded with learning, time and
backlog changes; §6 (verbatim): "Agentic configurations produce more granular backlogs
than the traditional baseline." Effort figures are scenarios, not measured labour. No
post-release defects, maintenance or lifecycle cost.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| H0-B | Supports (weak, descriptive) | In V1/V2, faster implementation coincided with longer validation in all three projects and higher issue load at portfolio level (Tables 3, 6–9; in absolute terms validation issues rose from 257 to 505 and 478 while tasks rose from 3,200 to 5,850): a downstream-constraint pattern. The baseline's provenance is unstated: the paper does not say that any program was delivered by a traditional team or re-executed under each version, and the cells come from records and recall with no cell-level provenance. Available capability and required work were not measured independently, and useful delivery is not measured; retrospective, recalled, no tests, authors' own platform. |
| H0-R | Context (consistent, not a test) | V3/V4, which changed planning, validation and review workflows, coincide with shorter stages and lower validation issue load than both V1/V2 and the baseline. H0-R requires a predefined change aimed at an independently identified constraint and warns against inferring the constraint from success; the versions were not specified in advance as such a test and are not ablations, so no component is identified. |
| BAL-1 | Context (consistent, not a test) | Same observation framed as improving the constraint rather than local output; confounded with time, learning and backlog granularity. |
| ALT-2 | Context | The V1→V4 sequence could reflect transitional adaptation as much as the specified workflow change; the design cannot separate them. |
| ALT-5 | Context | One firm, three dependent programs, authors who lead the platform developer, recall-based data without a provenance matrix. |
| ALT-6a | Context | Effort reductions are modelled staffing scenarios; no cost, post-release or user outcome. |

**Source hypothesis comparison.** The thesis predicts that tool-level acceleration
without downstream adaptation shifts load to validation, and that rebalancing the
workflow improves the system; ALT-2 predicts the same sequence from learning alone.
The V1/V2 pattern is predicted more specifically by the downstream-constraint
account, but the source cannot separate H0-R from ALT-2 or from backlog and
selection changes. Strength if used: weak (descriptive, vendor-authored,
retrospective).

## Source strength

- Source kind: study (arXiv v1 preprint; retrospective field study by the
  platform developer).
- Design (studies): descriptive, survey or case study. A retrospective
  longitudinal field study of 15 project-version cells (three programs, a
  traditional baseline and V1–V4), successive and dependent, with no
  significance tests; the abstract asks for a descriptive, not causal, reading
  (Research question, design and population; Source-author interpretation).
- Selection: Major concern. One firm; three modernization programs "chosen
  because they differ in scale, technology mix, and legacy burden", which the
  authors say are not a representative sample (read in the original on
  2026-12-17, v1 PDF, §2.3; not recorded elsewhere in this brief). Whether any
  program was delivered by a traditional team, or executed again under each
  platform version, is not stated (Research question, design and population).
- Confounding: Major concern. Successive configurations at one firm are
  confounded with learning, time and backlog changes; the versions are
  cumulative, not ablations or independent replications (§1, §6); the task
  denominator rises by 83% (Tables 6–8).
- Measurement validity: Major concern. Cells were compiled from engineering
  records and practitioner recall without a cell-level provenance matrix
  (§3.2; §6); effort is modelled from staffing scenarios, "not direct
  labor-hour logs" (§3.3); issue load counts escapes to validation, not total
  defects, and coverage is measured at handoff (§4.5, §6).
- Precision and reported uncertainty: Major concern. No significance tests and
  no interval or standard error; the sensitivity ranges (Tables 5 and 11) vary
  staffing weights and leave one project out, and are not uncertainty
  measures.
- Conflict of interest: Minor concern. §7 (verbatim): "Both authors hold
  executive roles at Taller Technologies, the company that developed Chiron."
  The authors state that this creates incentives toward favourable
  interpretation and that no independent audit was done; no funding statement
  appears. A company link is visible in the author affiliations, and the
  company developed the platform studied, but neither the paper nor a
  registered source says that Taller Technologies sells Chiron or a delivery
  service of the kind studied, so no product or judgment is recorded here: the
  product question is open, and the mark stays at the rule's default.
- Transparency of data, method or code: Minor concern. The per-project tables
  for all 15 cells are printed (Tables 6–9; the brief recomputes Table 3 from
  them) and the method is described; the paper does
  not say whether the underlying engineering records can be inspected: data
  availability is not stated (read in the original on
  2026-12-17, v1 PDF, §3.2, §7 and Appendix A; not recorded elsewhere in this
  brief).
- Grey literature only: Not applicable (the source reports a research design).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; four major
  concerns (selection, confounding, measurement, precision).

## What the source does not establish

Causal effects of any configuration or feature; measured labour savings; defect
rates after release; generalization beyond one firm's modernization programs;
independent replication.

## Limitations, conflicts and external validity

§6: retrospective records and recall without cell-level provenance, and no
statement that a traditional delivery or a per-version re-execution was observed;
one
organization; cumulative versions, not ablations; changing backlog granularity;
issue load counts escapes to validation, not total defects; coverage measured at
handoff; modelled effort depends on staffing and junior weights; descriptive only.
§7 (verbatim): "Both authors hold executive roles at Taller Technologies, the
company that developed Chiron."; the authors state this creates incentives toward
favourable interpretation and that no independent audit was done. No funding
statement appears.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-2 `Cannot distinguish` / `Weak` (`armesto-chiron-vendor`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`armesto-chiron-vendor`); TST-1 `Cannot distinguish` / `Weak` (`armesto-chiron-vendor`); TST-2 `Cannot distinguish` / `Weak` (`armesto-chiron-vendor`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).

**TST-2 on 2026-12-31,** after every row of its matrix was labelled again (#236, step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-tst2-labelling.md)):
`Not informative` (`mixed-results`) / `Weak`. The matrix holds the current label, and
what this brief says elsewhere of TST-2 is history. The register is a non-resetting
`Current use` path.

## Repository integration audit

- Source ID and exact version: P-2026-09, arXiv v1 (2026-03-20), read 2026-11-29.
- Search on 2026-11-29: ID, "2603.20028", "Armesto", "Taller", "Chiron", title
  fragments across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  Only the #111 review records mention it.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status: proposed **Verified**, Last verified 2026-11-30, pending
  the #146 final verification review named in the first section; not yet
  confirmed. History: #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

## Independent review

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the corrected head
  (correction round 1) under repeat review, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review records: the first independent review (Claude Fable 5.2, 2026-11-29,
  head `37153f9`) is recorded in two parts, [part 1](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md`, the seven
  sources P-2023-03, P-2025-13, P-2025-14 and P-2026-07 to P-2026-10, which include
  this one); the other six sources are in [part 2](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md`). Its outcome was `Corrections
  required`; the corrections are applied in correction round 1 of the
  [implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
  The repeat review of the corrected head is to be recorded at
  `governance/reviews/issue-153-2026-11-29-batch-b-rereview.md` (not yet written).
- Review date: — (repeat review pending; the first review on 2026-11-29 did not
  confirm head `37153f9`).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
