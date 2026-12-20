+++
source_ids = ["P-2026-27"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Sawada et al.: later commits to files created by coding agents and by people in 100 repositories

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2605.06464 lists v2 (9 May 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 8

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K44, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-8-review-2.md),
which followed the corrections from review 1. See the
[batch 8 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-8-implementation.md).

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).

## Citation, version and access

Shota Sawada, Tatsuya Shirai, Yutaro Kashiwa, Ken'ichi Yamaguchi, Hiroshi
Iwata and Hajimu Iida (National Institute of Technology, Nara College; Nara
Institute of Science and Technology). *To What Extent Does Agent-generated
Code Require Maintenance? An Empirical Study*.
[arXiv:2605.06464v2](https://arxiv.org/abs/2605.06464v2), 9 May 2026 (v1: 7
May 2026). The arXiv comment field says: "Accepted at the 30th International
Conference on Evaluation and Assessment in Software Engineering (EASE
2026)". The proceedings version was not searched for or read; the PDF's DOI
field is a placeholder.

Dependence note: the data are drawn from the AIDev dataset, which is also the
source of P-2026-24 and P-2026-25. The authors, the unit (whole files created
by agents) and the sample (100 repositories) are different, but the three
are not independent samples of projects. P-2026-25 re-runs an approximation
of this paper's design on its own data; that brief does not stand in for this
one.

**P-2026-27; primary empirical research; comparison of matched samples of
files, reported descriptively.** Reviewed object: arXiv **v2**. Read on
2026-12-15: the abstract page and the v2 PDF (6 pages), downloaded with
`curl` and converted with `pdftotext` in both modes. Read in full: sections 1
to 8, the Acknowledgments, Tables 1 and 2 and the captions of Figures 1 and
2. The values plotted in Figure 2 are not printed and could not be read. The
reference list was read. The replication package was not opened.

## Research question, design and population

Questions (§4): to what extent AI-generated files are maintained (RQ1), what
types of maintenance they receive (RQ2), and who maintains them (RQ3).

- **Data (§3).** The AIDev dataset and its list of 2,807 repositories with
  more than 100 stars. A file counts as AI-generated when it is marked as
  added in an agent pull request and the committer name matches an agent
  account (Claude Code, Cursor, GitHub Copilot, Devin). "We excluded Codex
  PRs because it does not appear as a commit owner". "We restricted the
  sample to 100 repositories to reduce the high computational cost and
  address API limits." Figure 1 labels this step "Extract top 100 repos w/
  AI-generated files"; the criterion for "top" is not stated.
- **Sample.** Up to ten AI-generated files per repository, chosen at random,
  and an equal number of human-generated files "from the same repository
  created during the same period". "In total, we collected 508 AI-generated
  files and 508 human-generated files from 100 repositories, along with 1,543
  commits modifying AI-generated files and 1,695 commits modifying
  human-generated files." Files were created before 31 July 2025 and commits
  collected to 31 January 2026.
- **Outcomes.** Commits per file per month over the first six months, and
  lines changed as a share of file size (RQ1, shown as violin plots with
  outliers excluded); commit type from an automatic classifier of
  Conventional Commits types (RQ2); whether the committer of each later
  commit is an agent account (RQ3).
- **Analysis.** Counts, percentages and plots. No statistical test, interval
  or model is reported.
- **Not measured.** Effort or cost of any change, defects, whether a file is
  used, and the complexity or role of the files compared.

## Directly observed findings

- **Fewer commits to AI-generated files in the first month, by the plots
  (favourable to agent code; no figures given).** Locator: §4, RQ1 Results
  and Figure 2a. Quote: "AI-generated files exhibited approximately half the
  commit count of human-generated files during the first month, with
  maintenance activity gradually declining over the subsequent three months."
  No counts, medians or tests accompany the plots.
- **The gap narrows later (limits the first finding).** Locator: §4, RQ1
  Results. Quote: "From the fourth month onward, the gap with human-generated
  files narrows. The commit count stays small but non-zero, indicating that
  maintenance continues over the long term to a similar extent as for
  human-generated files."
- **Smaller changes relative to file size.** Locator: §4, RQ1 Results and
  Figure 2b. Quote: "human-generated files exhibit a larger magnitude
  compared to AI-generated files." No figures are given.
- **Different mix of commit types (classifier-based).** Locator: §4, RQ2
  Results and Table 1. Quote: "For AI-generated files, the most frequent
  commit category was feat (21.78%), followed by refactor (14.19%), chore
  (13.35%), and fix (11.73%). In contrast, for human-generated files, fix was
  the most frequent category (16.76%), followed by docs (16.22%), refactor
  (15.10%), and feat (15.10%)." The classifier "achieves 77.95% precision",
  a figure from the classifier's own paper; it was not checked on this
  sample.
- **People make most later commits to AI-generated files.** Locator: §4, RQ3
  Results and Table 2. Quote: "For AI-generated files, 83.21% of commits
  (1,284) were made by human developers, while only 16.79% (259) were made
  by AI agents. Similarly, for human-generated files, human developers
  performed 92.98% of commits (1,576), with AI agents contributing only 7.02%
  (119)."

## Derived calculations

Recomputed by script. 508 + 508 = 1,016 files; 1,543 + 1,695 = 3,238 commits.
1,284 / 1,543 = 83.21%; 259 / 1,543 = 16.79%; 1,576 / 1,695 = 92.98%. Table
1's ten categories sum to 1,691 of 1,695 human commits and 1,532 of 1,543 AI
commits; the note says categories under 1% are omitted.

Over the whole collection period (not only the first six months), the totals
give 1,543 / 508 = 3.04 later commits per AI-generated file and 1,695 / 508 =
3.34 per human-generated file, a difference of about 9%. The paper does not
report this; it is far smaller than the "approximately half" described for
the first month, and the follow-up time per file is not equal across files.

The fix and refactor types together: 400 of 1,543
(25.9%) for AI-generated files and 540 of 1,695 (31.9%) for human-generated
files.

## Source-author interpretation

Answer to RQ1 (verbatim): "AI-generated files require less maintenance than
human-generated files in both frequency and magnitude. This suggests that
AI-generated code does not impose a significant maintenance burden on
developers." The abstract and introduction say "less frequent" and
"significantly less" without a test.

The authors qualify this in §5: "alternative explanations are also possible;
for example, developers may avoid modifying AI-generated code due to
difficulty in comprehending it, or some generated files may not be actively
exercised in production. Practitioners should therefore not assume that low
maintenance frequency alone indicates high code quality." On RQ2 they infer
that AI-generated code "often lacks sufficient coverage of requirements or
generality, thereby necessitating additional feature implementations after
the initial generation."

## Repository interpretation

In a sample of about a thousand new files from 100 repositories, files
created by agent accounts received somewhat fewer later commits than files
created by people in the same repositories and period, more of those commits
were labelled as features and fewer as fixes or documentation, and people
made about five in six of them.

None of this is tested, and the first-month contrast is described from a plot
with outliers removed. Commits to a file are not effort. The two groups of
files are matched only by repository and creation period: what the files are
for, how large they are and how central they are is not controlled, and the
authors note that developers "may avoid AI for critical files". A new file
that an agent creates may be a test, a script or a self-contained module
that nobody needs to touch again.

The authors' own alternative readings matter for this repository. Fewer
changes because code is sound, fewer changes because people avoid code they
find hard to understand, and fewer changes because the file is unused are
three different states of the world, and this study cannot tell them apart.
The second is the opposite of a favourable result. Likewise a larger share of
feature commits may mean the first version was incomplete (the authors' reading) or
that the file is simply being built on.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| DES-1 | Cannot distinguish (indirect; weak) | The card predicts more later change or maintenance effort. The source observes fewer later commits to agent-created files and a smaller share of fixes, which is against a simple reading of the card, but commits are not effort, the files are not comparable in role, nothing is tested, and the authors themselves offer avoidance through "difficulty in comprehending" as an alternative. The register's "May weaken DES-1" is not adopted as a direction. DEBT-1 adds that "Changed lines, short-term rework and throwaway code are not debt stock". |
| ALT-1 | Cannot distinguish (indirect; weak) | Adequate capability would predict that agent-created files need no more later work than others. The counts are in that direction; for the reasons above they do not show it. |
| ALT-3 | Context | The different mix of commit types may reflect different kinds of files and work, labelled by an automatic classifier with a stated precision of 77.95%. |
| ALT-5 | Context | The period is the first months after the tools' release, when, as the authors say, developers are "likely early adopters prioritizing feature development over maintenance"; which files are given to agents is not random. |

**Source hypothesis comparison.** DES-1 predicts more later work on
agent-written code; ALT-1 predicts no more than on human code. Fewer later
commits fits ALT-1 if the files are comparable and commits track work, and
fits DES-1's neighbouring concern if people leave code alone because they do
not understand it. The source does not measure comparability, effort or
understanding, so it does not decide between them.

## Source strength

- Source kind: study (accepted at a peer-reviewed conference according to the
  arXiv comment; the reviewed object is the preprint).
- Design (studies): descriptive, survey or case study. Two matched samples
  of files compared by counts, percentages and plots, without a statistical
  test or model.
- Selection: Major concern. How the 100 repositories were chosen from those
  with AI-generated files ("top 100") is not stated; Codex is excluded although, as the
  authors say, it has many commits; up to ten files per
  repository; only newly created files.
- Confounding: Major concern. File role, size, complexity and importance are
  uncontrolled, as the authors state; matching is by repository and creation
  period only.
- Measurement validity: Major concern. Commit counts stand for maintenance;
  commit types come from a classifier not validated on this sample;
  authorship is by committer name and undeclared AI use in human files
  cannot be detected; later commits are also attributed by committer name
  (§4, RQ3), and the paper does not say how commits that an agent authored
  but a person committed are counted, which bears directly on the 83.21%
  human share.
- Precision and reported uncertainty: Major concern. No interval or test is
  reported for any comparison, and RQ1 gives no numbers.
- Conflict of interest: No concern. University and college authors funded by
  public research grants (JSPS and JST), which the paper states in its
  Acknowledgments. A conflict-of-interest statement is not stated (none in
  the v2 PDF; read in the original on 2026-12-17; not recorded elsewhere in
  this brief). No vendor or sponsor link is visible, so a funding statement
  without a conflict statement is no concern.
- Transparency of data, method or code: Minor concern. A replication package
  is linked; it was not opened in this review. The plotted values for RQ1 are
  not reported.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; four major
  concerns.

## What the source does not establish

That agent-created files cost less to maintain; that they are of sound
quality; that the difference in commit counts is larger than chance; why
fewer commits occur; anything about code that agents add to existing files;
anything about Codex; effects beyond six months, or outside 100 popular
open-source repositories.

## Limitations, conflicts and external validity

Authors (§7): "We categorized maintenance activities by commit type but did
not control for functional complexity, which may differ between AI-generated
and human-generated files." "File importance and intended usage are also
uncontrolled: developers may avoid AI for critical files or apply it only in
specific cases." "We also cannot detect AI-assisted code undeclared in commit
messages, so human-generated files may include such code." "We studied only
508 AI-generated files from 100 repositories, which limits generalizability.
We also excluded Codex despite its many commits." Funding: JSPS KAKENHI and
JST grants, listed in the Acknowledgments.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 8. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of DES-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2026-27, arXiv v2 (2026-05-09), read
  2026-12-15.
- Search on 2026-12-15: "2605.06464", "Agent-generated Code Require",
  "Sawada" across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and
  `DOCTRINE.md` at the base `1d74638`. One prior use: the P-2026-25 brief
  names "Sawada et al., K44" as a study that paper re-runs. The #147
  discovery records mention the candidate.
- Trace and script: [batch 8 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-8-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 8 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `23398af`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-8-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `f471ce5`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-8-review-2.md).
  Its non-material observations were applied afterwards without a further
  review.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
