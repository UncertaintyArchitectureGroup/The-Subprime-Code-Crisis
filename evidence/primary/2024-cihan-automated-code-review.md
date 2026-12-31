+++
source_ids = ["P-2024-03"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Cihan et al.: an LLM review tool in one company

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). On the
same day a further session compared it with the original for REV-1. What it found is
added under *Further results of the original, second look*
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
after #146 (C1), 2026-11-29". This source appears in these matrix rows: REV-1 (review-process component) `Cannot distinguish` / `Weak` (`beko-case-study`); REV-2 `Weakens` / `Weak` (`beko-case-study`);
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
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv submission history lists v1 (24 December 2024) and v2 (28 December 2024) only, with the ICSE 2025 SEIP comment and no journal reference.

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

## Current state — 2026-11-29, #153

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(R0 candidate R12 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145)).
Evidence review is **Reviewed brief**; integration audit is proposed as **Verified / 2026-11-29** in this
verification-proposal commit (implementation record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new commit
and the review is repeated. The work record keeps a non-`Confirmed` value until
the record-only commit (F-4). See the
[implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).

## Citation, version and access

Umut Cihan, Vahid Haratian, Arda İçöz, Mert Kaan Gül, Ömercan Devran, Emircan
Furkan Bayendur, Baykal Mehmet Uçar and Eray Tüzün.
*Automated Code Review In Practice*.
[arXiv:2412.18531v2](https://arxiv.org/abs/2412.18531v2), 28 December 2024
(v1: 24 December 2024). arXiv comment: to be presented at ICSE 2025, Software
Engineering in Practice (SEIP) track. No journal reference is listed on arXiv.

**P-2024-03; primary empirical research; industrial case study.** Reviewed
object: arXiv **v2**, the current version (R0 read v1). The ICSE-SEIP proceedings
version was not opened, so acceptance and equivalence to the published paper are
not independently confirmed here. Read on 2026-11-29 through WebFetch (abstract
page and v2 PDF; helper-model text conversion; quotes confirmed by exact-string
prompts; figures not inspected; direct download refused by the egress proxy).

## Research question, design and population

Four research questions (§III-B): usefulness of LLM-based automated reviews (RQ1),
effect on the pace of pull-request closure (RQ2), effect on the volume of human
review activity (RQ3) and developer perceptions (RQ4). Setting: Beko, one
company; about 238 practitioners had tool access across ten projects; three focus
projects were analysed. The tool is Qodo PR Agent, deployed as "CodeReviewBot";
the paper names GPT-4-32K in §III-A and §VI-C but GPT-4 Turbo in §I (a
source-internal inconsistency). Data: 4,335 pull requests, of which 1,568 were
created after adoption; a per-PR survey (38 PRs rated, ten authors responding)
and a general survey (22 respondents used: 23 responses received, one without
consent to inclusion in published results, §IV-B; the abstract says 22).
Comparison: closure time before versus after tool introduction, independent-samples t-test; no adjustment for PR size or other
confounders is described; an outlier threshold covering 93% of PRs and a
main-branch filter were applied.

## Directly observed findings (verbatim checks against the abstract)

- "73.8% of automated comments were resolved".
- "the average pull request closure duration increased from five hours 52
  minutes to eight hours 20 minutes" (reported p < 0.001).
- Drawbacks included "faulty reviews, unnecessary corrections, and irrelevant comments".
- Background framing: "Code review is a widespread practice to improve software
  quality and transfer knowledge".
- Per project (§IV-C.3, as extracted): 2h48m → 4h38m, 6h06m → 3h07m and
  20h22m → 30h51m. Human comments per PR 0.31 → 0.28, reported not significant;
  by project up, down and unchanged (§IV-C.4).
- Tool cost: about 3,937 tokens and $0.48 per pull request (§V-A).

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-08.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Survey: pace of development | Development pace, 22 respondents: 3 minor deterioration, 4 no effect, 5 do not know, 8 minor improvement, 2 major improvement. | p. 6, Figure 7 Q1 |
| Survey: knowledge sharing | Knowledge sharing: 9 no effect, 5 do not know, 5 minor and 3 major improvement, no deterioration. | p. 6, Figure 7 Q2 |
| Survey: code quality | Code quality: 1 minor deterioration, 1 no effect, 3 do not know, 14 minor and 3 major improvement. §V-A prints "68.8% perceived a minor improvement", while the figure gives 14 of 22 (63.6%) | p. 6, Figure 7 Q3; p. 9, §V-A |
| Survey: could the issues be found without the bot, importance, relatedness | Could respondents have found the issues themselves (1 none to 5 all), counts for 1-5: 1, 6, 10, 2, 3. Importance (1 trivial to 5 serious): 2, 6, 8, 4, 2. Relatedness: 0, 4, 7, 9, 2. | p. 6, Figure 8 |
| Ratings per pull request | Mean rating 3.46 (SD 1.79), by project 4.04, 2.72, 3.00; of 10 survey answers 8 gave "5" for agreeableness and 9 for presentation, one gave "1" on both. | pp. 5-6, §IV-A, Figures 5 and 6 |
| Which comments were analysed | 1,408 of 4,408 bot comments analysed (after the policy date, not active or pending, merged PRs); 21.3% "Won't Fix" | p. 7, §IV-C.1, Figure 9 |
| Labels of comments by project | Closed/Resolved/Won't Fix: P1 21/314/234 (55% resolved), P2 9/105/37 (70%), P3 38/621/29 (90%) | p. 7, Figure 9 |
| Reliability of the labels | Developers "might also disregard the expected labeling policy and use 'Resolved'"; the mandatory policy's users "do not provide reliable comment resolution labels" (authors' threat) | p. 7, §IV-C.2; p. 9, §VI-B |
| Commits after the comments | 88 commits after the bot and before a human comment, 69 after the human comment (P1 40/38, P2 10/23, P3 38/8) | p. 7, §IV-C.2, Figure 10 |
| Comments per pull request | "CodeReviewBot left a higher average of 3.65 comments per pull request" (human 0.31 before, 0.28 after) | p. 8, §IV-C.4 |
| Human comments per pull request by project | P1 0.14 to 0.29 (significant rise, p<0.05), P2 0.37 to 0.08 (significant fall, p<0.05), P3 0.50 to 0.49 (p>=0.05); Poisson regression. | p. 8, §IV-C.4, Figure 12 |
| Closure time by project, test | All three project changes "statistically significant (p-value < 0.001)" | p. 8, §IV-C.3 |
| The authors on time and effort | "we did not find conclusive evidence supporting consistent time or effort savings" | p. 9, §V-A |
| Open answers on advantages | 13 of 20 named quality advantages; some said it shortens review and helps spot overlooked code smells and potential bugs; auto-generated PR descriptions "were cited as beneficial in expediting the review process" (the tool also writes descriptions) | p. 8, §IV-D |
| Open answers on disadvantages | Irrelevant suggestions "could slow down reviews"; automated reviews "missed critical issues that a human reviewer would catch"; altering context could introduce severe bugs; "reviewers may ignore ... the bot would have written it"; repeated reviews "often become redundant and unhelpful" | pp. 8-9, §IV-D, §V-B, §V-C |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-03.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| A rule that keeps a pull request open | A mandatory comment resolution policy was added after the tool, in place from 24 May 2024: "the comment resolution policy put in place after CodeReviewBot, so we do not have the same data from prior pull requests". "Active" and "Pending" comments "would not allow the pull request to be closed". Part of the period after the tool, and none of the period before it, therefore had a rule that holds closure until the bot's comments are dealt with. The authors say the policy "could be considered time-consuming for practitioners" (p. 10), but do not connect it to the before/after closure times. | p. 4 §III-C.2; p. 3 §III-A and Figure 1; p. 10 §VI-B |
| What closure time is | "closure duration" has no stated start or end. A pull request is "either accepted or rejected". The outlier step says "the time it took to merge the PRs", and then "manually removed the remaining 7%" | pp. 4-5 §III-C.3 and 4 |
| Pull requests closed before the tool commented | "some pull requests were closed before the CodeReviewBot could comment. The comments created by the tool arrived after the pull request was closed" | p. 5 §III-C.4; p. 10 §VI-B |
| Dates of the study | Investigation from 25.08.2023; tool starts: Project 1 7 Nov 2023, Project 2 13 Nov 2023, Project 3 3 Apr 2024; data end 20 Sep 2024. The after period differs by project (about 10 months and about 6 months); the start of the before period is not given. | p. 3, §III-A and Figure 1 |
| Number of practitioners and developers | "238 practitioners" (software division; abstract: across ten projects), but also "The size of their development teams (103 developers) and the diversity of projects (10 projects) employing the tool" | p. 1; p. 3 §III-A |

## Derived calculations

Recomputed by script (inputs as reported; minutes): overall closure time
352 → 500 min, **+42.0%**; project 1 **+65.5%**; project 2 **−48.9%**; project 3
**+51.5%**; human comments per PR **−9.7%**; post-adoption share of PRs
1,568 / 4,335 = **36.2%**. These are descriptive before/after differences, not
causal effects.

## Source-author interpretation

Automated review "can positively impact software development", with unintended
effects and disadvantages (§VII). The authors treat the closure-time rise as an
effect of addressing the bot's comments and note seasonality as a threat.

## Repository interpretation

One firm's before/after observation that an AI reviewer was used (most comments
resolved) while PR closure took longer on average and human comment volume did
not measurably change. The direction differs across the three projects. It
concerns AI as **reviewer**; the paper does not say whether the reviewed code was
written with AI assistance. Its quality/knowledge-transfer statement is a
background definition of review, not a measured outcome.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REV-2 | Mixed | The specified remedy includes "appropriate AI assistance" in review. Here AI comments were mostly resolved (a usefulness proxy), but average closure time rose ~42% and per-project results diverge; defect detection and ownership were not measured. |
| REV-1 | Context | Elapsed closure time rose without a change in admitted demand being measured; this is not the REV-1 exposure (AI-generated change volume). |
| ALT-6b | Supports (weak) | A review add-on brought extra closure time and false or irrelevant comments; benefit relative to its full cost is unquantified, which fits the "too little incremental value" question without settling it. |
| ALT-5 | Context | Single firm, unadjusted before/after design; seasonality and concurrent changes cannot be excluded. |

**Source hypothesis comparison.** REV-2 predicts preserved detection and ownership
at lower total review-path cost; the elapsed-time rise weakens a "lower cost"
reading only for elapsed time, not active labour, and the study measured neither
detection nor ownership. ALT-2 (transitional adaptation) is not testable: no
later period. Strength if used: weak (one firm, unadjusted, short horizon).

## Source strength

- Source kind: study (arXiv v2 preprint; ICSE 2025 SEIP comment; proceedings
  version not opened).
- Design (studies): descriptive, survey or case study. Industrial case study in
  one company, with an unadjusted before/after comparison of closure time
  (independent-samples t-test) and two surveys (research questions in §III-B).
- Selection: Major concern. One company, Beko; three focus projects of ten.
  Beko was chosen because it had used the tool for a long time, and the three
  projects because they adopted it earliest; the other seven adopted later and
  had little data (read in the original on 2026-12-17, §III-A; not recorded
  elsewhere in this brief). The per-PR survey covers 38 PRs rated by ten
  authors and the general survey 22 respondents; response rates are not stated
  (*Limitations*). An outlier threshold covering 93% of PRs and a main-branch
  filter were applied.
- Confounding: Major concern. Closure time before versus after tool
  introduction, with no adjustment for PR size or other confounders described.
  The authors note summer seasonality as a threat; concurrent changes cannot be
  excluded (§IV-C.3; §VI-B).
- Measurement validity: Minor concern. Comment resolution is a usefulness
  proxy, and closure time is elapsed time, not active labour. Surveys are
  self-report. The model behind the tool is named inconsistently (GPT-4-32K in
  §III-A and §VI-C, GPT-4 Turbo in §I).
- Precision and reported uncertainty: Minor concern. The overall closure-time
  rise is reported with p < 0.001 only, without an interval or standard error;
  human comments per PR are "reported not significant" (§IV-C.4) without an
  interval; per-project results have t-test p-values in the original (read in
  the original on 2026-12-17, §IV-C.3), no interval.
- Conflict of interest: Minor concern. Four authors work at Beko, the adopting
  firm; the paper states that "Some authors of this paper are part of Beko's
  software development organization" and that one is in a managerial position
  (§VI-B), mitigated by non-practitioner authors writing results. No author
  link to the tool vendor is visible in this brief. The v2 acknowledgements
  name support from the ITEA4 GENIUS project.
- Transparency of data, method or code: Minor concern. Data analysis scripts,
  survey questions and results are shared in a Zenodo replication package (not
  opened); whether the pull-request data themselves are shared is not stated
  (read in the original on 2026-12-17, §III-E and its footnote; not recorded
  elsewhere in this brief).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive (case study); two
  major concerns (selection, confounding).

## What the source does not establish

Causal effect of the tool; defect detection, security or ownership outcomes;
effects on AI-generated code; generalization to other tools, models or firms;
peer-review acceptance of this exact text.

## Limitations, conflicts and external validity

Four authors work at Beko; the paper states that "Some authors of this paper are
part of Beko's software development organization" and that one is in a managerial
position (§VI-B), mitigated by non-practitioner authors writing results. The v2
acknowledgements name support from the ITEA4 GENIUS project (R0 recorded no
funding statement in v1; this difference was not reconciled). Small surveys,
no response rates, one company, summer seasonality, late-2024 GPT-4-class tool.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (REV-1 (review-process component) `Cannot distinguish` / `Weak` (`beko-case-study`); REV-2 `Weakens` / `Weak` (`beko-case-study`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had a row there since 2026-12-17, under
  #177). State on 2026-12-28, after every row was labelled again and the remedy
  part was divided (#236): remedy, AI tools for the receiving role: `Weakens` /
  `Weak`. The matrices hold the current labels. The register is a non-resetting
  `Current use` path, so no state or date changes.

## Repository integration audit

- Source ID and exact version: P-2024-03, arXiv v2 (2024-12-28), read 2026-11-29.
- Search on 2026-11-29: ID, "Cihan", "2412.18531", "Qodo", "CodeReviewBot", "Beko",
  the closure times and 73.8% across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`. Only #111 and R0
  review records mention it.
- Trace and script: [implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).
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

- Primary agent: #153 implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the
  verification-proposal head, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review record: to be added at
  `governance/reviews/issue-153-2026-11-29-independent-review.md`.
- Review date: — (pending).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
