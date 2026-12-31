+++
source_ids = ["P-2026-08"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Crupi et al.: what human and ChatGPT reviewers recommend on the same changes

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 3 passages that were wrong, imprecise
or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). The
source and the version read are unchanged, and evidence review stays **Reviewed brief**.
Integration audit is **Needs re-verification** and `Last verified` is —, reset on this
date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: REV-2 `Weakens` / `Moderate` (`usi-review-comparison`);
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
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv abstract page gives v1 (12 February 2026) as the current version; no later version.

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
Batch B (#111 candidate D14, routed "Accept for Flow A" in the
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

Giuseppe Crupi, Rosalia Tufano and Gabriele Bavota. *Studying Quality
Improvements Recommended via Manual and Automated Code Review*.
[arXiv:2602.11925v1](https://arxiv.org/abs/2602.11925v1), 12 February 2026, the
only version listed. The manuscript header names ICPC '26 (Rio de Janeiro,
12–13 April 2026) and DOI 10.1145/3794763.3794809; the publisher page was not
opened, so acceptance and equivalence are not independently confirmed.

**P-2026-08; primary empirical research; retrospective comparison study.**
Reviewed object: arXiv **v1**. Read on 2026-11-29 through WebFetch (abstract page
and v1 HTML, two passes covering characters 0–100,000 of 104,739; the unread tail
is the end of the reference list; quotes confirmed by exact-string prompts).

## Research question, design and population

RQ (§3, verbatim): "Which code quality improvements are recommended during manual
and automated code review?" Data (§3.1, Table 1): Python and Java GitHub projects
with at least 10 contributors, 500 commits and 100 PRs; after exclusions 46
repositories; from each project's 100 most recent merged, non-bot PRs with
comments, 739 human review comments were sampled (40 projects, 240 PRs). Two
authors labelled each comment (conflicts on 290 of 739); **447 valid comments
from 179 PRs** remained, 292 discarded (e.g., thanks or unclear). Automated
reviewer: ChatGPT-4 Turbo, prompted per file with that file and its diff to act as an
expert code reviewer and list issues (on average 7.21 comments per review). Each human comment
was classed as matched, partially matched or missed by the ChatGPT review; the
first author classified all 447 and the second and third checked them (99
disagreements, resolved). A sample of ChatGPT comments that matched no human
comment was rated for validity by two authors.

## Directly observed findings

Every summary result of §4:

- **Overlap (adverse for substitution).** §4 (verbatim): "only for 45 of them (10%)
  ChatGPT managed to match the human reviewer recommendation"; "If we consider both the
  matched and partially matched comments, this number goes up to 103 (23%)". No root
  category exceeded 33%; some small subcategories did (see *Further results of the
  original*). Refactoring, the largest category (266 comments), was 8% matched.
- **Additional suggestions (favourable in part).** 1,290 ChatGPT comments, of
  which 1,189 matched no human comment; 142 of 179 PRs (79%) had at least one
  (Table 2, categories led by bugs, robustness and error handling in 126 PRs).
  Of 292 sampled unmatched comments, 23 were not evaluated; of the remaining
  269, **115 meaningful**, 68 not meaningful and 86 generic (asking to
  double-check, asking about further changes or summarizing) (Table 3). Abstract
  (verbatim): "∼40% of the additional comments generated by the LLM point to
  meaningful quality issues".
- **More context did not help (§4.2).** With PR title, description, all impacted
  files and imports (155 PRs that fit), exact matches fell from 10% to 4% and
  matched-or-partial from 23% to 6%; ChatGPT approved the change with no issues in
  56% of PRs (versus 4% with the original prompt), all of which had human-found
  issues; 31% of 173 evaluated unmatched comments were meaningful.
- **Targeted prompts (§5).** For three specific categories, prompts pointing to
  the issue still returned "ok" (as extracted).
- **Conclusions (verbatim).** Abstract: automated review "should not be considered
  as a valid alternative to them nor as a mean to save code review time" (partial
  quote; "them" = human reviewers). §4.2: "We expect ChatGPT to increase the review
  cost rather than reducing it"; the authors add that the cost may be offset by
  later quality gains.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-08.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Unmatched comments with the prompt that has more context | 384 unmatched comments (1,189 with the original prompt); 194 classified; 48% "not meaningful" (25% before); generic 11%, 9%, 1%. | p. 9, §4.2 |
| Other root categories of human comments | Bug-fixing: 90 comments (80 PRs), about 11% matched and 31% matched or partial (bars). Other roots: Documentation 56, Other 60, Testing 31, Logging 10, Object design 10; "10% of human comments matched" for Logging, Object design and Other. | pp. 6-7, Figure 1 and §4 |
| A wrong statement of the tool | ChatGPT said a method was "already annotated with '@Transactional'"; it was not. Practitioners should expect "wrong/misleading comments posted in some cases" | p. 7, §4; p. 10 |
| Subcategories above one third | The under-33% statement is about root categories only (dark grey). Figure 1 has light-grey subcategories, defined as "more than 33% but less than 66%": e.g. Remove magic number (about 50%, 4 comments), Replace string literals (about 50%, 2), Simplify method call (about 50%, 2), Remove unneeded annotation (about 50%, 4), Introduce if statement (about 43%, 7), Annotation (about 38%, 8), Fix syntax error (about 33%, 9), Simplify if condition, Fix typo, Remove deprecated comment, Add env variable (about 33%, 3 each) | p. 5, §4 (colour scheme and root categories); p. 6, Figure 1 |
| Number of recommended changes | "ChatGPT tends to recommend a higher number of code changes as compared to human reviewers (~2.4x more)", printed twice (the basis of 2.4 is not shown; 1,290/447 is 2.9) | p. 1, abstract and §1 |
| Where the replication package is cited | The replication package is reference [12]; [44] is the BLEU paper. | p. 2, §3; p. 11, references |

## Derived calculations

Recomputed by script: 45 / 447 = **10.1%**; 103 / 447 = **23.0%**; 115 / 269 = **42.8%**
meaningful, 68 / 269 = 25.3% not meaningful, 86 / 269 = 32.0% generic; 142 / 179 =
79.3%; 739 − 447 = 292. The abstract's "∼40%" rounds the §4.1 value 42.8%. The abstract
also says ChatGPT tends to recommend more code changes than human reviewers "(~2.4x
more)"; the basis of this ratio is not shown, and 1,290 / 447 is 2.9.

## Source-author interpretation

LLM review is best treated as an additional check on top of human review; it
does not replace human reviewers or save review time, and its extra comments need
human triage. Missing context does not explain the low overlap.

## Repository interpretation

A retrospective comparison on merged OSS changes with one 2024-era model: the LLM
reproduced a small share of the improvements human reviewers asked for and added
many comments, of which roughly four in ten sampled were meaningful and the rest
needed triage. This weakens the claim that such a reviewer can substitute for
human review's defect-and-quality function, while leaving open a complementary
role whose net value was not measured. Matching comment content is not reviewer
effort, complete defect detection or ownership; human comments are the reference,
not ground truth.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REV-2 | Mixed (weakens replacement; complement unquantified) | 10% exact / 23% partial overlap with human recommendations and a 56% no-issue approval rate with fuller context weaken "AI assistance preserves detection at lower cost" as a substitute. About 43% of sampled extra comments were meaningful, so a complementary role remains possible; total review cost was not measured. |
| ALT-1 | Weakens (within scope) | The automated reviewer did not supply most of the human review recommendations in this setting. |
| ALT-6b | Context | Extra comments include about 57% not meaningful or generic (sampled), a triage cost the source does not price against the meaningful additions. |

**Source hypothesis comparison.** A substitution account predicts high overlap
with human recommendations; a complement account predicts low overlap but useful
additions. The source observes low overlap and some useful additions, which
favours the complement account over substitution in this setting, without
showing that the complement is worth its triage cost. Strength if used: moderate
for the overlap result (447 labelled comments, double-checked), weak for net
value.

## Source strength

- Source kind: study.
- Design (studies): descriptive, survey or case study. A retrospective paired
  comparison: human and ChatGPT-4 Turbo reviews of the same merged PRs; no
  intervention assigned, and the paper reports no control for confounders
  beyond using the same changes for both reviewers (§3; §6 names controlled
  experiments as future work).
- Selection: Minor concern. Projects by stated criteria (46 repositories);
  739 sampled human comments, 292 discarded, 447 valid from 179 PRs (§3.1,
  Table 1). Merged, non-bot PRs in Python and Java only.
- Confounding: Minor concern. Both reviewers saw the same changes, but the base
  prompt gave only one file and its diff; a fuller-context prompt (155 PRs) did
  not raise overlap (§4.2). One model; prompt dependence (§5).
- Measurement validity: Minor concern. Matching is subjective labelling, done by
  the first author and checked by two others (99 disagreements, resolved); human
  comments are the reference, not ground truth (§3, §5).
- Precision and reported uncertainty: Major concern. Counts and percentages
  only; no interval or test for the 10%, 23% or 42.8% results. The paper states
  sample-size confidence levels for the sampling design (§3.1, §3.2.2), not
  uncertainty for the results (read in the original on 2026-12-17, §3.1,
  §3.2.2, §4; not recorded elsewhere in this brief).
- Conflict of interest: No concern. Public funding: "We acknowledge the
  financial support of the Swiss National Science Foundation for the PARSED
  project" (partial quote; Acknowledgment); all authors at Università della
  Svizzera italiana.
- Transparency of data, method or code: No concern. §3: "All code and data used in our
  study is publicly available", citing a replication package on GitHub (reference [12];
  repository not opened) (read in the original on 2026-12-17, §3, §4.2, §6; not recorded
  elsewhere in this brief).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive (retrospective
  paired comparison); one major concern.

## What the source does not establish

Effects of current or review-tuned models; reviewer effort or time; defects that
both humans and LLM missed; the value of meaningful extra comments after triage;
effects on AI-generated code (the reviewed changes are ordinary merged PRs).

## Limitations, conflicts and external validity

§5: subjective labelling (mitigated by two evaluators); prompt dependence; Java and
Python only; one model; 447 comments. Only one file and its diff in the base
prompt. Funding: "We acknowledge the financial support of the Swiss National
Science Foundation for the PARSED project" (partial quote; SNF 219294).
All authors at Università della Svizzera italiana. No conflict is evident.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (REV-2 `Weakens` / `Moderate` (`usi-review-comparison`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had a row there since 2026-12-17, under
  #177). State on 2026-12-28, after every row was labelled again and the remedy
  part was divided (#236): remedy, AI tools for the receiving role: `Weakens` /
  `Weak`. The matrices hold the current labels. The register is a non-resetting
  `Current use` path, so no state or date changes.

## Repository integration audit

- Source ID and exact version: P-2026-08, arXiv v1 (2026-02-12), read 2026-11-29.
- Search on 2026-11-29: ID, "2602.11925", "Crupi", "Tufano", "Bavota", title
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
