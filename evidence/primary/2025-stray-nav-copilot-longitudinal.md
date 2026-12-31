+++
source_ids = ["P-2025-14"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-30"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Stray et al.: Copilot users and non-users at NAV over two years

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Cannot distinguish` / `Weak` (`stray-nav-case`);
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
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv submission history lists v1 (24 September 2025) and v2 (28 January 2026) only, with the HICSS-59 journal reference recorded below.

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
Batch B (#111 candidate D19, routed "Accept for Flow A" in the
[#111 Candidate Register](../../governance/reviews/issue-111-2026-10-23-candidates.json)).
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

Viktoria Stray, Elias Goldmann Brandtzæg, Viggo Tellefsen Wivestad, Astri Barbala
and Nils Brede Moe. *Developer Productivity With and Without GitHub Copilot: A
Longitudinal Mixed-Methods Case Study*. [arXiv:2509.20353v2](https://arxiv.org/abs/2509.20353v2),
28 January 2026 (v1 24 September 2025). arXiv journal reference: Proceedings of
the 59th Hawaii International Conference on System Sciences (HICSS-59), 2026,
pp. 7413–7422; related DOI 10.24251/HICSS.2026.880 (proceedings version not opened).

**P-2025-14; primary empirical research; longitudinal mixed-methods case study.**
Reviewed object: arXiv **v2** (the version #111 screened). What changed from v1 is
not stated and v1 was not compared. Read on 2026-11-29 through WebFetch (abstract
page and v2 HTML, two passes; quotes confirmed by exact-string prompts; figures,
which carry the plotted series, not inspected).

## Research question, design and population

RQ1 (verbatim): "How does Copilot adoption influence GitHub activity?" RQ2: how
perceived productivity relates to commit activity among Copilot users. Setting:
NAV IT, the technology division of a large Norwegian public-sector
organization (nearly 1,000 employees, as extracted); 100 developers volunteered for Copilot
licences in September 2023, 250 users by May 2025. Sample: 63 survey respondents
shared their GitHub usernames; after cleaning (including excluding fewer than one
commit per week) **39 developers: 25 Copilot users and 14 non-users**. Data: 105
weeks; 703 repositories; 37,974 commits reduced to **26,317 non-merge commits**
(duplicates removed, 95th-percentile trimming, zero-filled inactive weeks; 4,095
developer-weeks); a survey (March–April 2024) and 13 interviews (November–December
2023). The organizational launch date is the adoption point; no individual
adoption dates. Methods: Mann–Whitney U tests, Spearman correlations, Bonferroni
correction over six tests (α = 0.0083). No difference-in-differences or
time-series model.

## Directly observed findings

Every summary result of §4:

- **No measured activity change (null).** Abstract (verbatim): "We did not find
  any statistically significant changes in commit-based activity for Copilot
  users" (partial quote). No spike in activity after the launch in either group
  (as extracted).
- **Pre-existing difference (selection).** §4.1 (verbatim): "Copilot users were
  significantly more active than non-users", both before and after adoption
  (p < 0.00555); users committed more than twice as often (as extracted).
- **Small volume shifts.** Users' insertions "ticked up slightly (to 200/week)"
  (partial quote; from 188), deletions fell (105 to 98, as extracted), "yielding an
  increase in net lines of code (+16 net lines as average weekly)" (partial quote);
  the authors call the shifts relatively small. Comparison group (as extracted):
  non-users averaged about 80 additions and 40 deletions per week before the launch
  ("compared to non-users' 80 additions and 40 deletions") and "showed a small
  decline in both additions (70) and deletions (30) in the same period" after, "a
  roughly flat net change" (the symbol before 70 and 30 is lost in the HTML
  conversion, so the values are read as about 70 and about 30).
- **Code quality (stated, not measured in the text).** §4.1 (verbatim): "It is
  important to note that we found no evidence of any negative impact on code
  quality metrics from Copilot adoption." The next sentence gives its only basis: "The structural metrics (e.g.,
  function complexity, average module size) remained virtually unchanged"
  (partial quote; it continues that they showed no significant differences
  between users and non-users). The method section (§3) describes only commit
  data (lines changed, commit frequency) and no collection of structural metrics,
  and no value or test for them is reported. This is an unsupported statement in
  the paper, **not a measured null**.
- **Perception versus activity (null correlation).** The strongest correlation was
  for commit count, ρ ≈ 0.17, p = 0.40; none of the six activity metrics correlated
  significantly with perceived productivity change. No Copilot user reported a
  productivity decrease in the survey; most answered between no change and a slight
  increase. Abstract (verbatim): "This suggests a discrepancy between changes in
  commit-based metrics and the subjective experience of productivity."
- **Interviews.** Users described faster solutions and less time stuck, mainly
  on routine tasks; no interviewee reported degraded quality; concerns were hidden
  mistakes and subtle bugs (as extracted).

## Derived calculations

Recomputed by script: 25 + 14 = 39; 105 weeks × 39 = 4,095 developer-weeks.
From the extracted weekly means, users' net lines are 188 − 105 = 83 before and
200 − 98 = 102 after, a difference of 19, not the stated +16; the paper's
averaging may differ from this subtraction, so the +16 is quoted, not recomputed.

## Source-author interpretation

Adopters were already more active before adoption (§5.1, verbatim: "Copilot
adopters were already among the more active and productive developers prior to
adoption."), adoption did not measurably change commit-based output, and developers
nonetheless perceived gains; productivity measures need to go beyond output counts.

## Repository interpretation

A public-sector case where commit-based activity of 25 self-selected Copilot users
did not change significantly after adoption, while users perceived gains and
already differed from non-users beforehand. This is an absent trigger for the
thesis's volume mechanism in this setting (no activity increase), not a test of
downstream harm. A non-significant change is not equivalence, and commits are not
useful delivery.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| ALT-5 | Supports (within scope) | Users were significantly more active than non-users both before and after adoption, which the authors read as self-selection. |
| H0-A | Context | No significant commit-activity change, so no implementation-stage gain is observed to compare with downstream stages; no delivery measure. |
| COD-1 | Context | Commit and line counts only; no accepted useful change. |
| ALT-3 | Context (consistent) | Perceived gains with unchanged commit metrics fit the view that activity counts miss parts of the work. |
| H0-B | Context | Absent trigger: no measured increase in admitted work, so attenuation is not tested. |

**Source hypothesis comparison.** The thesis expects activity gains that may not
reach delivery; a null activity effect means the premise is absent here rather than
contradicted downstream. ALT-5 is supported by the pre-adoption gap. Strength if
used: weak (39 developers, descriptive tests, early adoption).

## Source strength

- Source kind: study (arXiv v2; HICSS-59 proceedings version not opened).
- Design (studies): descriptive, survey or case study. A longitudinal
  mixed-methods case study at one organization: Mann–Whitney U tests of 25
  Copilot users against 14 non-users before and after the organizational
  launch date, Spearman correlations with perceived productivity, a survey and
  13 interviews; neither a difference-in-differences nor a time-series model
  is used (Research question, design and population).
- Selection: Major concern. Developers volunteered for licences; 39 of 63
  survey respondents who shared GitHub usernames remained after cleaning;
  users were significantly more active than non-users before adoption (§4.1;
  §5.1).
- Confounding: Major concern. The organizational launch date is the adoption
  point, with no individual adoption dates, and the group comparisons are not
  adjusted for other changes over the 105 weeks (Research question, design and
  population).
- Measurement validity: Minor concern. Commit-based activity (non-merge
  commits, insertions, deletions) after duplicate removal, 95th-percentile
  trimming and zero-filling of inactive weeks measures activity, not delivery
  or quality; the code-quality statement has no described method, values or
  test (Directly observed findings, §3, §4.1); perceptions are self-reported.
- Precision and reported uncertainty: Minor concern. Test statistics and
  p-values without intervals: p < 0.00555 for the pre-existing difference
  (§4.1), ρ ≈ 0.17, p = 0.40 for the strongest correlation, Bonferroni
  correction over six tests (α = 0.0083).
- Conflict of interest: No concern. Funding statement: Research Council of
  Norway, projects TransformIT and Kairos; University of Oslo and SINTEF
  affiliations; no vendor or sponsor link is visible. A separate
  conflict-of-interest statement is not stated: the Acknowledgments thank NAV
  IT and participants only (read in the original on 2026-12-17, v2 PDF,
  Acknowledgments; not recorded elsewhere in this brief).
- Transparency of data, method or code: Minor concern. The scripts for mining,
  cleaning, analysis, tests and plots are public on figshare (read in the
  original on 2026-12-17, v2 PDF, Appendix A; not recorded elsewhere in this
  brief); whether the commit, survey or interview data can be inspected is not
  stated.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive (case study); two
  major concerns (selection, confounding).

## What the source does not establish

That Copilot has no effect (no equivalence margin); any code-quality result (the
"structural metrics" statement has no described method, values or test); delivery,
quality in production, review or user outcomes; causal attribution;
generalization beyond NAV.

## Limitations, conflicts and external validity

Small self-selected sample from one organization; early adoption window;
self-reported perceptions; commit metrics only; trimming and zero-filling choices;
findings partly reported in earlier papers from the same NAV research programme, so
those are not independent confirmations. Funding: "This work was supported by the
Research Council of Norway through the projects TransformIT" (partial quote; also
Kairos). Affiliations: University of Oslo and SINTEF. No conflict is evident.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-1 `Cannot distinguish` / `Weak` (`stray-nav-case`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`no-measure`) / `Weak`. The matrices
hold the current labels, and what this brief says elsewhere of its COD-1 rows is
history. The register is a non-resetting `Current use` path.

## Repository integration audit

- Source ID and exact version: P-2025-14, arXiv v2 (2026-01-28), read 2026-11-29.
- Search on 2026-11-29: ID, "2509.20353", "Stray", "Wivestad", "NAV", title
  fragments across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  Only the #111 review records mention it.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry and, dependence notes or review-record pointers in other
  briefs; trace in the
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
