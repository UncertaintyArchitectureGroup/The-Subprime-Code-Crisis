+++
source_ids = ["P-2026-30"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Ghimire and Damian: architectural claims in agent context files checked against the code of 3,346 projects

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2611.29916 lists v1 (23 November 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 10

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K68, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-10-review-2.md),
which followed the corrections from review 1. See the
[batch 10 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-10-implementation.md).

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).

## Citation, version and access

Bachan Ghimire and Daniela Damian (University of Victoria). *Does the
Agent's Map Match the Territory? Architectural Claims in AI Agent Context
Files and Their Fit with the Code*.
[arXiv:2611.29916v1](https://arxiv.org/abs/2611.29916v1), the only version
listed on 2026-12-15. The abstract page gives the submission date as 23
November 2026; the C2 Candidate Register recorded "arXiv v1, 24 November
2026". The PDF uses the manuscript template of the journal Empirical
Software Engineering; no acceptance is stated. Preprint, not peer reviewed
as far as the text shows.

Dependence note. The paper cites Larsen and Moghaddam (registered here as
P-2026-28) as related work and describes it as finding "no change in the
number of architectural smells"; it shares no data with it. Its project
sample comes from a public dataset by other authors (Galster et al.) that is
not a registered source.

**P-2026-30; primary empirical research; repository mining with human-reviewed
checks, and an exploratory within-project comparison of commits.** Reviewed
object: arXiv **v1**. Read on 2026-12-15: the abstract page and the v1 PDF (41
pages), downloaded with `curl` and converted with `pdftotext` in both modes.
Read in full: sections 1 to 8, Tables 1 to 9, the captions and printed numbers
of Figures 1 to 6, and the Statements and Declarations. The reference list
was read only for entries [31], [46], [72] and [73]. The replication package
was not opened.

## Research question, design and population

Questions (§1): how accurate path claims and dependency rules in context
files are, compared with READMEs (RQ1); whether path claims stay accurate as
code changes (RQ2); what happens to dependency rules after they are written,
and whether agent-assisted commits break them more often than other commits
(RQ3). The authors call the last part exploratory.

- **Sample (§3.3).** From a public dataset of 36,710 "engineered" GitHub
  projects, all projects with a project-level context file (`AGENTS.md`,
  `CLAUDE.md`, Copilot instructions and two others) that makes at least one
  path claim: 3,346 projects and 3,602 files, in ten languages.
- **Window (§3.2).** From two days before a project's first context file to
  a snapshot in early 2026. "The median window is 67 days per file."
- **Path claims (§3.4).** 41,090 claims extracted by rules and checked against
  the file tree; samples of 300 missing and 100 found claims labelled by
  hand.
- **Dependency rules (§3.6).** A keyword filter gives 1,645 candidate
  sentences; a language model classifies and structures them; the first
  author reviews each. The result is 184 checkable rules in 115 projects. An
  import checker tests them at the commit where the rule was written, at the
  snapshot and at each later commit that touches covered code.
- **Commit comparison (§3.7).** Among 7,480 commits that could break a rule,
  agent-assisted commits (identified by commit message, account or pull
  request traces) are compared with other commits within projects, using a
  Mantel-Haenszel odds ratio on breaks confirmed by human review.
- **Not measured.** Whether agents read or followed the files; any effort,
  cost, defect or maintenance outcome; coupling beyond the stated rules.

## Directly observed findings

- **Path claims are mostly accurate (favourable).** Locator: abstract and
  §4.1. Quote: "About 5% of path claims point to paths we cannot find, but we
  estimate that only 2.2% are real errors, similar to READMEs (3.5%)." The
  intervals are 1.9% to 2.6% and 2.7% to 4.6%. On raw missing rates, without
  a test: "Files first committed with an agent trace show a similar rate to
  other files (4.9% vs. 5.5%). We did not estimate precision for each
  subgroup, so small differences may be noise."
- **Stale path claims are often fixed with the code change (favourable).**
  Locator: abstract and §4.2. Quote: "When code moves, 61% of claims that
  became stale are fixed, most in the same commit." The other 39% were still
  in place at the snapshot, a median of 59 days after the path was removed.
- **Close to one dependency rule in five was already broken when written
  (adverse for rules as boundaries).** Locator: abstract and §4.3. Quote: "33
  of 184 (18%) were confirmed broken on the day they were written, usually by
  older code, and nearly all stayed broken." The checker flagged 51; review
  confirmed 33. Of the 51, 50 were still broken at the snapshot. By the
  checker's status for each rule (Figure 6a), erosion after writing was
  uncommon: "Only 4 rules held when written and were broken later."
- **The count of broken rules is a lower bound.** Locator: §4.3. Quote: "In a
  sample of 40 rules that our checker found intact, 5 had a break that it
  missed."
- **The rule-breaking code mostly predates the rule.** Locator: §4.3. Quote:
  "In 26 of the 33 confirmed cases, every rule-breaking import was already in
  the code before the project’s first context file existed." The authors
  read such rules as describing "a target architecture rather than the
  current one". Also: "Most of these rules (24 of 33) were written in commits
  without an agent trace. In three projects, agent-assisted commits wrote
  both a rule and some of the code that broke it."
- **New breaks after a rule is written are rare in both groups (favourable or
  neutral).** Locator: §4.3. Of 7,480 exposed commits, 1,728 were
  agent-assisted. The checker flagged 30 commits. Quote: "Human review
  confirmed 14 of them: 5 agent-assisted commits and 9 other commits." A
  check of 100 unflagged commits found no missed break.
- **Agent-assisted commits break rules more often in this sample, not
  significantly (adverse direction; null).** Locator: §4.3. Quote: "Comparing
  the groups within projects, the odds ratio is 2.6, with a wide 95% interval
  from 0.7 to 10.2 (p = 0.21)." And: "The data are therefore compatible both
  with no difference and with a several times higher rate in agent-assisted
  commits." Per 1,000 exposed commits the confirmed breaks are 2.9 and 1.6.
  The estimate rests on few projects: "Only 8 of the 51 projects with both
  groups had any confirmed break."
- **Fewer repairs by agent-assisted commits (adverse direction; untested).**
  Locator: §4.3. Quote: "Of the 29 commits that removed rule-breaking
  imports, only 2 were agent-assisted, against about 7 expected at equal
  rates." No test is reported for this.
- **Sensitivity of the comparison.** Locator: §4.3. With all 30 flagged
  breaks the odds ratio is 2.4 (0.9 to 6.5); with message traces only, 2.7
  (0.7 to 10.3). Quote: "Leaving out one project at a time gives odds ratios
  between 1.9 and 5.4. In one case, p falls just below 0.05." The authors
  estimate that "Detecting a difference of 1.8 times with 80% power would
  need about 54,000 exposed commits".

## Derived calculations

Recomputed by script. 33 / 184 = 17.9%; 54 / 184 = 29.3% flagged at the
snapshot and 32 / 184 = 17.4% confirmed; 5 / 40 = 12.5% of sampled intact
rules had a missed break. 1,728 / 7,480 = 23.1%; 7,480 − 1,728 = 5,752 other
commits. Confirmed breaks: 5 / 1,728 = 0.29% and 9 / 5,752 = 0.16%, a ratio
of 1.85. Flagged breaks: 7 / 1,728 = 0.41% and 23 / 5,752 = 0.40%, which
the paper reports as "0.4% of each group"; review confirmed 5 of 7
agent-assisted and 9 of 23 other flagged commits (71% and 39%). Pooled over
projects the flagged rates are therefore equal, but compared within
projects, as the paper's test does, the paper reports an odds ratio of 2.4
(0.9 to 6.5, p = 0.13) for the flagged breaks before review (§4.3), against
2.6 after it. Expected agent-assisted repairs at equal rates: 29 × 0.231 =
6.7. Trace counts: 1,332 + 65 + 331 = 1,728; 331 / 1,397 = 23.7%.
Rules broken when written: 14 / 58 = 24.1% for library rules and 19 / 126 =
15.1% for rules between internal modules.

## Source-author interpretation

Abstract (verbatim): "Context files are good maps but less reliable
rulebooks: their rules often describe the architecture a team wants, not the
one it has." On the commit comparison the abstract says it is "an early
signal, not evidence of a difference or of its absence."

§5.3 gives two readings of the comparison: agent-assisted commits "may
mostly respect explicit negative rules", or "there is a real difference that
our data are too small to show". §5.6 recommends marking rules that are
goals and enforcing important rules with a linter. §5.4 reads aspirational
rules as a form of "intent debt"; that is the authors' framing, not a
measurement.

## Repository interpretation

The paper measures something this repository's design remedy assumes:
whether boundaries written down for agents are true of the code. For
locations they mostly are. For dependency rules, close to a fifth were
already violated on the day they were written, mostly by code older than the
rule, and nearly all stayed violated to the snapshot, within observation
windows with a median of 67 days per context file; the paper does not report
how long each rule was followed. A
written boundary is therefore not the same as a boundary that holds, and the
paper does not observe whether an agent that reads a violated rule follows
the text or the code.

On whether agents break stated boundaries more than people do, the paper
gives a direction and no more. Fourteen confirmed breaks in 7,480 commits,
five of them agent-assisted, yield an odds ratio whose interval runs from 0.7
to 10.2. Pooled over projects, the rates of commits flagged by the checker
are equal in the two groups (0.4% each); within projects, as the paper
compares them, the flagged breaks already give an odds ratio of 2.4 (0.9 to
6.5) before human review. The paper does not say whether the review of
flagged commits was blind to the commit group; a second reviewer, who saw
the first author's labels, checked all 35 flagged commit-rule pairs and
accepted 34. New breaks were rare in both
groups.

The comparison group contains some unmarked agent work (3 of 53 sampled),
which the authors say "makes the groups look more alike than they are".
Commits differ in what they change, and only project is held fixed. Rules
that can be checked by imports are about half of the rule sentences found,
and 115 projects have any.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| DES-1 | Cannot distinguish (indirect; weak) | The card's chain runs from faster local implementation through expanded coupling or dependencies to later effort. The source's nearest observation is whether agent-assisted commits add imports that break stated dependency rules more often than other commits: odds ratio 2.6, interval 0.7 to 10.2, on 14 breaks. The direction is the card's; the interval includes no difference; breaks were rare in both groups; assessment, ownership and later effort are not measured. |
| DES-2 | Context | The card's remedy includes boundaries and architectural checks. The source shows that written rules are often untrue of the code when written (33 of 184 confirmed), and it recommends linters. It does not compare outcomes with and without rules or checks, and measures no later burden. |
| ALT-1 | Cannot distinguish (indirect; weak) | Rare new breaks in both commit groups are compatible with existing practice holding stated boundaries; with this sample the paper cannot say more. |
| ALT-5 | Context | Open-source projects that adopted context files; agent use is visible only through traces; 115 projects have checkable rules. |
| DEBT-1 | Context | The authors read rules that the code breaks as unmarked architectural debt; 50 of 51 flagged rules were still broken at the snapshot. Persistence is observed up to the snapshot, within observation windows with a median of 67 days per context file; no cost is measured. |

**Source hypothesis comparison.** DES-1 predicts that agent-assisted work
adds dependencies across boundaries faster than assessment keeps up; ALT-1
predicts that existing practice contains it. The source finds few new
boundary breaks in either group and a higher rate in agent-assisted commits
that is not statistically distinguishable from no difference. It cannot
decide between the two. Its firmer result concerns the remedy side: stated
rules frequently did not describe the code to begin with, which bears on how
DES-2's "architectural checks" would have to be specified.

## Source strength

- Source kind: study (preprint in a journal manuscript template; not peer
  reviewed as far as the text shows).
- Design (studies): observational with controls for the commit comparison
  (within-project stratified odds ratio); the path-claim and rule-status
  results are descriptive measurements with validated checkers.
- Selection: Minor concern. All engineered projects with a project-level
  context file in a public dataset; rules that can be checked by imports are
  about half of the rule sentences, and recall of rule finding was not
  measured, as the authors state.
- Confounding: Major concern for the commit comparison. "RQ3 is
  observational and supports no causal claim." Only project is held fixed;
  what a commit changes, its size and its author are not controlled. Not
  applicable for the path-claim and rule-status results, which are
  descriptive measurements of whether written claims and rules match the
  code and estimate no effect of an exposure.
- Measurement validity: Minor concern. The checker was reviewed in both
  directions and misses some breaks (5 of 40); a language model proposed
  labels and one author set them; the second reviewer "saw the first
  author’s labels"; whether review of flagged commits was blind to commit
  group is not stated; agent detection by traces was checked on a sample.
- Precision and reported uncertainty: Major concern for the commit
  comparison. Intervals are reported and are very wide (0.7 to 10.2 on 14
  events); one project can move the estimate. No concern for the path-claim
  estimates, which have narrow intervals (2.2%, 1.9% to 2.6%; READMEs 3.5%,
  2.7% to 4.6%). Major concern for the rule-status results (33 of 184 rules
  broken when written; 4 broken later), which carry no measure of
  uncertainty; the count is a lower bound (5 missed breaks in a sample of 40).
- Conflict of interest: No concern. University authors; the paper states
  "Funding. Not applicable." and that the authors "have no competing
  interests".
- Transparency of data, method or code: Minor concern. A replication package
  with data, labels, codebook, prompts and raw model outputs is linked; it
  was not opened in this review.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): observational with controls
  for the commit comparison, two major concerns (confounding, precision);
  descriptive for the path-claim results, no major concern; descriptive for
  the rule-status results, one major concern (precision).

## What the source does not establish

That agent-assisted commits break architectural rules more often than other
commits, or that they do not; that context files or rules change what agents
do; that broken rules cause later cost; anything about closed-source
projects, longer periods or architectural properties other than paths and
import rules.

## Limitations, conflicts and external validity

Authors (§6): "RQ3 is observational and supports no causal claim." "Still,
agents that leave no trace stay hidden." The second reviewer "saw the first
author’s labels, so their agreement may be higher than two fully independent
labellings would give." "We study open-source projects with project-level
context files, over a short window (median 67 days per file)." "The absence
of a significant difference is therefore not evidence that the groups behave
the same." Two labellers using the same model "can share errors". Funding:
not applicable; no competing interests declared.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 10. No report,
  README, map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of DES-1 and DES-2 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2026-30, arXiv v1 (submitted 2026-11-23),
  read 2026-12-15.
- Search on 2026-12-15: "2611.29916", "Map Match the Territory", "Ghimire"
  across `report/`, `README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` at the
  base `600f8e4`: no hit. The #147 discovery records mention the candidate.
- Trace and script: [batch 10 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-10-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 10 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `6b7609d`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-10-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `2ccad7f`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-10-review-2.md).
  Its non-material observations were applied afterwards without a further
  review.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
