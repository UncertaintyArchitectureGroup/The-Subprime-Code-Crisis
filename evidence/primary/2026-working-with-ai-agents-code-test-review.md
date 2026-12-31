+++
source_ids = ["P-2026-32"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Hamza, Siemon and Awan: developers' own pull requests, tests and reviews before and after the first agent-authored pull request in 103 open-source repositories, against 148 repositories without agents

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

## Final verification proposal — 2026-12-25, #177 (HUM-3)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-25 in
the final verification PR of the HUM-3 intake
([implementation record](../../governance/reviews/issue-177-2026-12-25-hum3-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-25: the file served at the Dagstuhl address of DOI 10.4230/LIPIcs.ESEM.2026.67 has the same SHA-256 (`342b776c…5cb545ab0f`) as the copy read.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-21, #177 AC-6 intake batch 1

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate H02, screened independently by the disconfirmation arm as F01,
routed "Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`. The front-matter value `independent_review
= "Corrections required"` was the pre-review placeholder used in these intakes,
because the front matter accepts only review outcomes. Independent review 1
(2026-12-21) returned `Corrections required`; its findings are applied in this
text, except those that the batch 1 implementation record lists as not changed
(see *Independent review*).

Each finding below carries a locator and a short verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are the article's printed page numbers (67:1 to 67:13), which
equal the PDF page numbers.

## Citation, version and access

Muhammad Hamza, Dominik Siemon and Wardah Naeem Awan (Department of Software
Engineering, LUT University, Lahti, Finland). *Does Working with AI Agents
Change How Developers Code, Test, and Review?* 20th International Symposium
on Empirical Software Engineering and Measurement (ESEM 2026), Leibniz
International Proceedings in Informatics (LIPIcs) vol. 394, article 67,
pages 67:1–67:13, category "Emerging Results, Vision & Reflection Track
Paper".
[DOI 10.4230/LIPIcs.ESEM.2026.67](https://doi.org/10.4230/LIPIcs.ESEM.2026.67),
publication date 5 October 2026 on the publisher's page, CC BY 4.0. The
paper and the publisher's page do not state the review process of this
track; peer review is inferred from the symposium proceedings and was not
checked with the venue.

**P-2026-32; primary empirical research; within-developer before/after
comparison with a difference-in-differences comparison against developers in
repositories without agent activity.** Reviewed object: the published
proceedings PDF, downloaded with `curl` on 2026-12-21 from
`https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.67/LIPIcs.ESEM.2026.67.pdf`
(the PDF link of the DOI landing page; the URL named in the candidate
record). 13 pages, PDF creation date 18 September 2026, sha256
`342b776c023a75dd9a17cf1b0494e6e264c4358340fa48a6e58cdd5cb545ab0f`.
Converted with `pdftotext -layout` (text sha256
`b9b37a155df0a529e74d837b90994be70904423b9fab51bdb8611ccf16323926`) and in
raw mode. Read in full: abstract, front matter, sections 1 to 6, the data
availability statement, Tables 1 to 5 and the reference list. Figures 1, 2
and 4 were rendered and read (Figure 1 at 300 dpi); Figure 3 was read only
at page resolution. The publisher's landing page was read for the date,
licence and page count. No later version is listed there.

The replication package (DOI 10.5281/zenodo.20442228, cited as reference [1]
with the author "Anonymous") was not opened: the network proxy refused the
host on 2026-12-21. Several results the paper cites are only in that package
(see *Source strength*).

Dependence note.

- **Same dataset as other registered and candidate sources.** The data are
  the AIDev dataset (reference [11], Li, Zhang and Hassan, arXiv:2602.09185).
  The registered sources P-2026-24, P-2026-25 and P-2026-27 use AIDev, and
  P-2026-02 uses AIDev v3, as their briefs state. The paper does not say
  which AIDev release it used. Whether the repositories overlap was not
  checked.
- **Candidate H03 of the same register** (Yu et al., *Habituation at the
  Gate*, arXiv 2606.22721) analyses the same public dataset and, as the
  Candidate Register records it, reaches a different reading: rising approval
  and falling inline comments for agent pull requests with longer review
  latency, specific to agent pull requests against human ones. H03 was not
  read for this brief and is not briefed here. The two studies differ in unit:
  H03 follows reviews of agent pull requests by repeat reviewers; this paper
  follows reviewers active in both periods in treatment repositories, without
  saying whether the reviews analysed include reviews of agent-authored pull
  requests. They are one dataset family, not independent replications.
- The paper cites Peng et al. (reference [15]), registered here as
  P-2023-01, for a productivity figure in its related work; citation only.

## Research question, design and population

Question (§1, p. 67:2): "RQ: How does the observable adoption of AI coding
agents reshape developers’ coding effort, testing practices, and code review
behavior?" The framing is automation complacency theory, which, as the
paper states it, "predicts reduced human monitoring and verification effort
under reliable automation" (§1).

- **Treatment and adoption point (§3, p. 67:3).** For each treatment
  repository the adoption point is the first observable agent-authored pull
  request: "we define the adoption point as the timestamp of the first
  observable" agent-authored pull request (the quote stops at a line-end
  hyphen in the original). Exposure is at the repository
  level; whether a given developer or reviewer used an agent is not observed.
- **Control (§3, p. 67:3).** 148 repositories "that contain no agent
  activity". Their pre/post split is a pseudo-adoption date: "we use the
  median pull request creation date as a pseudo-adoption point". Table 1
  gives the control observation window as "Full history" against "7 months
  before/after first agent PR" for treatment. How the 148 control
  repositories were found (from AIDev or elsewhere) is not stated.
- **Sampling (§3, p. 67:3).** Treatment repositories with agent activity
  spanning at least 90 days between the first and last agent-authored pull
  request, human-authored merged pull requests in both periods and at least
  one qualifying developer. Developers with "at least five merged PRs in
  both periods within the same repository". Review turnaround above 720
  hours (30 days) is excluded and only reviewers active in both periods are
  kept. Coding metrics are "filtered to reduce the influence of extreme
  values" (rule not stated), and "when developer-period groups exceed 20
  PRs, we randomly subsample 20".
- **Sample (Table 1, p. 67:4).** Treatment: 103 repositories, 669
  developer–repository pairs, 22,792 enriched pull requests, 47,468 reviews
  analysed, 532 qualified reviewers, median 349 / 344 days before/after.
  Control: 148 repositories, 228 developer–repository pairs, 6,656 enriched
  pull requests, 7,168 reviews analysed; qualified reviewers and median days
  are blank ("–"). The abstract calls the units "669 developers" and "228
  control developers".
- **Outcomes (§3, p. 67:4).** Eleven metrics per developer and period
  (medians for volume metrics, means for proportions). Coding effort: pull
  request size, files changed, commits per pull request, pull request
  description length. Testing discipline: test file ratio, co-change rate,
  production-conditioned co-change rate, with test files found by filename
  heuristics. Review behaviour: inline comments, review turnaround time,
  changes-requested ratio, approval rate. Review turnaround is not defined
  further (from request to first review, or to approval, is not stated).
- **Analysis (§3, p. 67:4).** Wilcoxon signed-rank tests within developers
  with rank-biserial correlation r; "per-developer DiD deltas using the
  Mann-Whitney U test"; two-way fixed-effects models with
  repository-clustered standard errors "used to validate the consistency of
  the findings rather than as the primary basis for interpretation";
  one-to-one nearest-neighbour propensity-score matching on programming
  language and log star count (83.2% language overlap, median log
  star-distance 0.52); an exposure split at the median of 14 agent pull
  requests per repository. "All p-values are adjusted using the
  Benjamini–Hochberg [4] procedure across 11 tests". The fixed-effects and
  matching estimates are not printed in the paper.
- **Not measured.** The agent-authored pull requests themselves (their size,
  number or review); the number of pull requests per developer or per
  reviewer in each period; content per reviewer; active review or checking
  time (turnaround is elapsed time); defects found or missed in review; later
  defects, understanding or ownership; whether the developers or reviewers
  used agents or other AI assistants; who wrote the pull request
  descriptions.

## Directly observed findings

- **Within developers, every review metric changes in the direction of
  faster, less detailed and more permissive review (before/after, no
  comparator).** Locator: §4.3, p. 67:8 (text; Figure 4 shows the
  distributions). Quote: "The median number of inline comments per review
  decreases from 5.0 to 4.0 (−20.0%, padj < 0.001, r = 0.244)." Turnaround:
  "Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, padj
  < 0.001, r = 0.192), with 57.0% of reviewers completing reviews more
  quickly." Changes requested: "The proportion of reviews requesting changes
  declines (3.5% → 2.6%, padj < 0.001, r = 0.259)." Approval: "The approval
  rate increases from 0.333 to 0.441 (+32.2%, padj < 0.001, r = 0.411)",
  with 60.2% of reviewers approving a higher share. Only 34.8% of reviewers
  increase their inline comments and 18.2% their rate of requesting changes.
  Population: the 532 reviewers active in both periods in the 103 treatment
  repositories. No interval is reported for any of these results.
- **Against the control group, no difference is detected for any review
  metric (not an equivalence result).** Locator: §4.3, Table 4, pp.
  67:8–67:9. Quote: "None of the four metrics remains significant after DiD
  validation." Table 4 (treatment median change, control median change,
  DiD, adjusted p, r): inline comments −1.00, +0.00, −1.00, 0.649, −0.039;
  turnaround (hours) −1.59, −0.05, −1.54, 0.090, 0.094; changes requested
  +0.00, +0.00, +0.00, 0.828, 0.022; approval rate +0.05, +0.00, +0.05,
  0.877, −0.009. No interval or standard error is printed. The number of
  control reviewers in this comparison is not given (Table 1 leaves it
  blank), and the control group has 7,168 reviews against 47,468 in
  treatment.
- **The text says controls moved in the same direction; the table's control
  medians are zero for three of the four review metrics.** Locator: §4.3,
  p. 67:8. Quote: "Control developers exhibit the same directional patterns
  as treatment developers, including fewer comments, faster reviews, and
  higher approval rates." Table 4 prints control median changes of +0.00
  for inline comments, changes requested and approval rate, and −0.05 hours
  for turnaround. No within-control test of change is printed. The DiD
  results show that the treatment–control difference is not distinguishable
  from zero under these tests; they do not show a control trend of the same
  size.
- **Turnaround: the largest treatment–control difference, faster in
  treatment, not significant after correction.** Locator: §4.3, pp.
  67:8–67:9. Quote (p. 67:8): "Turnaround time shows the largest
  treatment–control difference (−1.54"; quote (p. 67:9, after the page
  break): "but does not survive multiple testing correction (padj = 0.090)."
  The direction is shorter elapsed review time in treatment
  relative to control, not longer waiting.
- **Developers' own pull request size: no difference detected within
  developers; against controls the point estimate is larger in treatment,
  just above the threshold.** Locator: §4.1, p. 67:5; Table 2, p. 67:6;
  Table 5, p. 67:10. Quote: "shows no significant change (padj = 0.805, r =
  0.011, negligible)". Quote: "The near-equal split between developers who
  increase versus decrease PR size (49.8% vs. 50.2%) indicates the absence
  of any systematic directional shift." Table 2: treatment +0.0, control
  −10.5, DiD +10.5, adjusted p 0.053, r −0.101, agent-specific "No"; Table 5
  labels it "No effect". The size is the median lines of the developer's own
  merged pull requests (filtered, at most 20 per period), not of
  agent-authored pull requests. The authors add (p. 67:5): "Despite agents
  generating substantial code in the same repositories, developers do not
  reduce the volume of code they personally write". The volume of agent code
  is not reported.
- **Files changed and commits per pull request: within-developer
  differences that disappear against controls.** Locator: §4.1, p. 67:5;
  Table 2. Within developers adjusted p 0.004 and 0.022 "despite identical
  medians"; DiD +0.0 for both, adjusted p 0.877 and 0.836.
- **Pull request description length rises, also against controls (the one
  large effect).** Locator: §4.1, pp. 67:5–67:6; Table 2. Quote: "The median
  increases from 304.0 to 537.5 characters (+76.8%, padj < 0.001, r = 0.561,
  large)", with 65.3% of developers increasing and a median paired difference
  of +117 characters. DiD: "Treatment developers increase descriptions by
  +121.5 characters, while control developers show no change (padj < 0.001,
  r = −0.323, medium effect)." By exposure: low-exposure repositories +67.5%
  (p < 0.001, r = 0.601), high-exposure +107.4% (p < 0.001, r = 0.545), "a
  difference of +39.8 percentage points"; no test of that difference is
  printed although the text calls it significant.
- **Tests included with developers' own pull requests rise, also against
  controls (small effects).** Locator: §4.2, pp. 67:6–67:7; Table 3. The
  median test file ratio is zero in both periods (within-developer adjusted
  p 0.021, r 0.203; 16.9% of developers increase it). Quote: "The co-change
  rate increases from a median of 0.150 to 0.200, corresponding to a 33.3%
  relative increase (padj = 0.008, r = 0.144, small)." Production-conditioned
  co-change 0.211 to 0.231 (+9.6%, adjusted p 0.010, r 0.137). Table 3: the
  treatment, control and DiD median changes are 0.0 for all three, with
  adjusted p < 0.001, < 0.001 and 0.006 and r −0.158, −0.157 and −0.139.
  Quote: "the effect is distributional rather than a shift in the median."
- **Summary count printed by the authors.** Locator: §4, p. 67:5. Quote:
  "seven of ten within-subject significant findings do not survive DiD
  validation, corresponding to a potential 70% misattribution rate". Table 5
  lists ten metrics significant within developers, of which six are not
  significant against controls (see *Derived calculations*).
- **Pre-adoption trends are shown for three coding metrics only.** Locator:
  Figure 1, p. 67:5, rendered at 300 dpi and read. Quote (p. 67:5): "Figure
  1 shows approximately parallel pre-adoption trends between treatment and
  control groups, supporting the validity of the DiD analysis." The panels
  are pull request size, pull request description and files changed,
  normalised to the pre-period mean, with 95% bootstrap bands (figure note,
  read from the image). No review or testing metric is shown. Values read
  off the figure, approximate: treatment description length rises from about
  0.8 at month −4 to about 1.3 at month −2, before the adoption month; the
  control pull request size falls from about 1.2 at month −3 to about 0.7 at
  month 0 while treatment stays between about 0.85 and 1.2; the control
  bands are wide.
- **Exposure split.** Locator: §3, p. 67:4; §4.1, p. 67:6. Repositories are
  divided at the median of 14 agent pull requests ("low exposure: ≤14 agent
  PRs; high exposure: >14"). Exposure results are printed only for
  description length.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-03.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Column "Conf." of Table 5 | Table 5 column "Conf.": PR Size 0/4, Files Changed 1/4, Commits/PR 1/4, PR Description 4/4, Test File Ratio 3/4, Co-change 4/4, Prod. Co-change 3/4, Inline Comments 1/4, Turnaround 2/4, Changes Req'd 1/4, Approval Rate 1/4. The column is not defined. If it counts how many of four analyses support a change (repository reading), two do so for turnaround; the difference-in-differences estimate for turnaround has p = 0.090. | p. 67:10, Table 5 |
| Medians before and after (Figure 2) | Median labels: PR size 57.0 lines before and 57.0 after; files 3.0 and 3.0; commits 2.0 and 2.0; PR description 317.5 and 587.0 characters. The text gives 304.0 and 537.5 for the same before/after. The paper does not reconcile them. | p. 67:6, Figure 2; text p. 67:5 |
| Reviews that request changes | The Changes Requested Ratio median is 0.00 before and 0.00 after. The text gives "3.5% → 2.6%" for the proportion of reviews requesting changes, so those are not the plotted medians (the statistic is not said) | p. 67:8, Figure 4 |
| Files and commits per pull request | For files and commits the within-developer differences "reflect compression in the upper tails": developers with broader multi-file PRs "narrow their scope". The text says the same pattern is seen in controls; Table 2 prints control +0.0. | p. 67:5 |
| Earlier use of assistants | "Earlier exposure to AI coding assistants may also attenuate observable changes in coding-related metrics, such as pull request size" | p. 67:10, §5 |
| Size of pull requests by month since adoption | After adoption the treatment PR size stays at about 0.87 to 1.0 of its pre-period mean (months 1 to 6) and files changed stays flat at about 0.92; the control is below treatment in size in every post month (about 0.5 to 0.97), with wide bands. | p. 67:5, Figure 1 |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-04.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Spread of the turnaround | Violin plot of turnaround with an inner box, values read off the figure and approximate: upper quartile about 55 h before and 48 h after; upper whisker about 108 h and 101 h; the violin reaches about 510 h after and about 700 h, near the top of the axis, before. | p. 67:8, Figure 4 |
| The authors on what else may move the review measures | "These measures may also be influenced by factors such as pull request quality, team conventions, or increased use of automated quality assurance tools." | p. 67:11, section 5 |
| The authors on differences between developers | "developers differ substantially in both the magnitude and direction of behavioral change"; the authors suggest "repository norms, development practices, and developer roles". The paper's examples are description length and inline comments, not turnaround. | p. 67:9, section 4.4 |

## Derived calculations

Recomputed by script (repository computations from the paper's printed
values).

- Approval rate 0.441 / 0.333 − 1 = +32.4%, against the printed +32.2%.
  Production-conditioned co-change 0.231 / 0.211 − 1 = +9.5%, against
  +9.6%. Changes requested 2.6 / 3.5 − 1 = −25.7% relative (not printed).
  Inline comments 4.0 / 5.0 − 1 = −20.0%, turnaround 16.75 / 20.43 − 1 =
  −18.0%, description 537.5 / 304.0 − 1 = +76.8% and co-change 0.200 /
  0.150 − 1 = +33.3%, as printed. The small differences may come from
  rounding of the printed inputs.
- Exposure gap 107.4 − 67.5 = 39.9 percentage points, against the printed
  39.8.
- Table 5: ten metrics have a within-developer adjusted p below 0.05 (all
  but pull request size); six of them have a DiD adjusted p above 0.05
  (files changed, commits per pull request and the four review metrics), not
  seven. The printed "seven of ten" and "70%" do not match the table; 6 / 10
  = 60%.
- Within-developer change in median turnaround 16.75 − 20.43 = −3.68 hours;
  Table 4 prints a treatment change of −1.59 hours. The two are different
  statistics (a change in medians against a median of per-developer
  changes, as far as the paper's description allows); the paper does not
  reconcile them. The same applies to +117 (median paired difference) and
  +121.5 characters (Table 2) for description length.
- Seven months is about 213 days; Table 1 gives treatment medians of 349
  and 344 days before and after. The paper does not explain the difference.
- Reviews per qualified reviewer, 47,468 / 532 = 89.2 over both periods
  combined, if all analysed reviews are by those reviewers, which the paper
  does not state. No split by period is printed, so no change in reviews per
  reviewer can be computed. Enriched pull requests per developer–repository
  pair: 22,792 / 669 = 34.1 (treatment) and 6,656 / 228 = 29.2 (control),
  after subsampling to at most 20 per period.

## Source-author interpretation

Abstract (verbatim): "Although review behavior changes noticeably – reviews
become faster, less detailed, and more permissive – these patterns are also
observed in control repositories and therefore appear to reflect broader
ecosystem trends rather than agent adoption." And: "Overall, we find no
evidence that developers reduce productive effort when working with AI
agents."

- Review (§4.3, p. 67:8): the faster turnaround "together with reduced
  commenting activity, this suggests less thorough review behavior rather
  than purely improved efficiency". After the DiD (p. 67:9): "These findings
  suggest that the observed changes reflect broader ecosystem-wide trends
  rather than agent-associated effects." They describe the review results as
  conservative because only reviewers active in both periods (n = 532) are
  included.
- Causes they propose for the ecosystem trend (§5, p. 67:10): "potentially
  driven by increasing development velocity, growing reliance on automated
  quality assurance tools, and evolving collaboration norms". These are not
  measured.
- Documentation and testing (§5): "social adaptation" or "compensatory
  behavior"; they read the exposure gradient as "consistent with behavioral
  adaptation rather than incidental template reuse" (§4.4, p. 67:9), and
  state that "these explanations cannot be fully disentangled using
  observational repository data" (§5, p. 67:11).
- Theory (§4.4, p. 67:9): "Automation complacency, as classically defined,
  is therefore not supported by the observed comparative evidence."
- Practice (§5, p. 67:11): "declining review thoroughness appears to be an
  ecosystem-wide challenge rather than a challenge uniquely associated with
  agent adoption".
- Method (§5): within-developer analyses alone "may be insufficient on their
  own for distinguishing agent-associated changes from concurrent ecosystem
  trends".

## Repository interpretation

Labelled as the repository's reading; not findings of the source.

Among reviewers active before and after the first agent-authored pull request
in their repository, review proxies moved towards fewer inline comments,
fewer change requests, more approvals and shorter elapsed turnaround. Against
developers in repositories without agents, split at their own median pull
request date, no difference in these changes is detected. That supports the
authors' caution against reading the before/after change as an effect of
agent adoption. It does not show that agent adoption has no effect on review:
the tests print no interval, so the size of an agent-specific effect that the
data exclude is unknown; the turnaround difference (−1.54 hours, adjusted p
0.090) is near the threshold; the control group's review sample is about
15% of the treatment's and its reviewer count is not given; and the
table's control medians are zero for three of four review metrics, so the
"same directional patterns" claim rests on the text, not on a printed control
estimate.

The control comparison is weaker as a test of a concurrent ecosystem trend
than its label suggests. The control repositories are split at their own
median pull request date over their full history, not at the calendar dates
of the treatment adoptions, so the control "after" period need not overlap
the treatment "after" period in time. A trend shared by both groups in
calendar time is therefore not what the design isolates. The pre-trend
figure covers three coding metrics and none of the review metrics, and it
shows the treatment description length rising before the adoption month.

"Ecosystem trend" here means "not distinguishable from the change in
repositories without agent-authored pull requests". Those repositories may
still use AI assistants (the authors say treatment developers may have done
so before adoption, §5), so the comparison is between repositories with and
without visible agent pull requests, not between AI-assisted and unassisted
work.

The source measures each developer's own pull requests and each reviewer's
review behaviour. It does not count the agent-authored pull requests, the
pull requests or lines each reviewer received, or the time a reviewer spent
checking. Review turnaround is elapsed time. None of its outcomes is new
content per receiving person, active checking time, detection or later
understanding.

The 76.8% longer pull request descriptions are more text that a reviewer
receives per pull request. The paper reads them as communication effort; it
does not say who or what wrote them, and the authors name template changes
as a possible cause.

## Hypothesis cards this source bears on: HUM-3 (AC-6)

Judgments are provisional for the matrix update of AC-6; no matrix row,
verdict or strength rating is set here. "Direct" means the source measures
the card's own outcome in the card's scope; "indirect" means a neighbouring
outcome.

| Card part, prediction, remedy or rival | Judgment | Finding and locator it rests on |
| --- | --- | --- |
| Part 1, premise (new content per receiving person rises) | Cannot distinguish (indirect) | The only volume measure is the median size of developers' own merged pull requests: no difference detected within developers (adjusted p 0.805, r 0.011; §4.1) and a DiD point estimate of +10.5 lines relative to controls, adjusted p 0.053 (Table 2). This is output per author, filtered and subsampled to at most 20 pull requests per period. Agent-authored pull requests, pull request counts and content per reviewer are not reported. The card's weakening condition ("changes get smaller or fewer are admitted") is not observed: no fall in developers' pull request size is detected, and the DiD point estimate is positive. The 76.8% longer descriptions (§4.1) are more text per pull request, not measured against receivers. |
| Part 2, mechanism: response "waits longer" | Cannot distinguish (indirect) | Elapsed turnaround fell within reviewers (20.43 to 16.75 hours; §4.3), and relative to controls the point estimate is −1.54 hours, adjusted p 0.090 (Table 4). The direction is shorter, not longer, elapsed review time, with no volume per receiver measured. Exposure is a repository's first agent pull request, not volume against available checking time, so the result does not test the card's trigger: an absent trigger cannot be told apart from a trigger with no response. |
| Part 2, response "checks less deeply" | Cannot distinguish (indirect) | Within reviewers: inline comments 5.0 to 4.0, changes requested 3.5% to 2.6%, approval 0.333 to 0.441 (§4.3). Against controls no difference is detected for any of them (Table 4). The within-reviewer pattern fits the response; the DiD shows it is not attributable to agent adoption in this design, which is not the card's exposure (volume per receiver). Comments and approvals are proxies for depth; detection is not measured. |
| Part 2, response "hands checking to automation" | Not applicable | Automated review or checks are not measured. The authors' mention of "growing reliance on automated quality assurance tools" (§5) is a proposed cause, not an observation. |
| Part 2, response "more active checking time, displaced work" | Not applicable | Active checking time, hours and other work are not measured; turnaround is elapsed time. |
| Part 2, consequences (later understanding, detection) | Not applicable | Not measured. |
| Prediction 1 (responses scale with content, not with count) | Not applicable | Neither content nor count per reviewer is measured. |
| Prediction 2 (checking time per unit of content falls with change size, more steeply under higher volume) | Not applicable | No active checking time, no analysis by change size. |
| Prediction 3 (effect without a handoff, self-check) | Not applicable | Self-checking of AI-assisted work and comprehension are not measured. The rise in tests co-changed with developers' own pull requests (Table 3) is behaviour, not understanding. |
| Prediction 4 (effect stronger where machine checking is thinner) | Not applicable | No review outcome is analysed by the presence of tests or other machine checks. |
| Part 3, remedy: smaller batches | Not applicable | No intervention on batch size; developers' pull request size shows no detected change. |
| Part 3, remedy: automated tests or checks before handoff | Not applicable | Tests included with developers' own pull requests rise with agent adoption, also against controls (co-change 0.150 to 0.200; Table 3, adjusted p < 0.001, small effects), but no comparison of intake time with later understanding or detection follows. This is an observed change in what arrives with a pull request, not a test of the remedy. |
| Part 3, remedy: AI-written summary or explanation | Not applicable | Description length rises (§4.1), but who wrote the descriptions is not observed and no receiver outcome is measured. |
| Part 3, remedy: AI tools for the receiving role | Not applicable | Not studied. |
| Part 3, remedy: verification returned to the author | Not applicable | The test co-change rise (Table 3) is author-side testing, but no receiver outcome or displaced cost is measured. |
| ALT-1 (adequate capability or substitution; full reading never the baseline) | Cannot distinguish (indirect) | Faster turnaround with fewer comments and more approvals (§4.3) fits shallower checking and also more efficient review with adequate capability; the authors themselves offer both readings. No demand, capacity, quality or detection measure separates them. |
| ALT-2 (transitional adaptation) | Cannot distinguish (indirect) | Seven months after adoption only; no time course of review metrics is shown (Figure 1 has coding metrics only). No initial mismatch is measured whose recovery could be followed. The authors' "behavioral adaptation" concerns documentation and testing, a different sense. |
| ALT-3 (task mix, scope or counting) | Cannot distinguish (indirect) | No higher volume is observed for ALT-3 to explain. The within-developer changes in files changed and commits per pull request with identical medians, which disappear against controls (Table 2), and the subsampling to 20 pull requests show that counting choices shape these metrics, without bearing on volume per receiver. |
| ALT-5 (selection or concurrent change explains the association) | Cannot distinguish (indirect; compatible with ALT-5 for the attribution of these review changes to agent adoption, which is not the card's exposure) | Both results are carried: all four review metrics change within reviewers (r 0.192 to 0.411), and none differs detectably from controls (adjusted p 0.090 to 0.877; Tables 4 and 5). The second is non-significance without intervals, under a control split that is not calendar-aligned, so it does not show that no agent-specific effect exists. The study does not test ALT-5 as the card defines it, the association between volume per receiver and the response. Further limits of the control comparison: the control reviewer count is not given, the control medians in Table 4 are zero for three metrics, and turnaround is near the threshold (adjusted p 0.090). In the other direction, description length and the three testing metrics do differ from controls (Tables 2 and 3), so the source does not support ALT-5 for those outcomes, which are not HUM-3 outcomes. |
| ALT-6b (insufficient incremental value of a specified remedy) | Not applicable | No remedy is specified or compared. |

**Source hypothesis comparison.** HUM-3 part 2 predicts that, where content per
receiver outgrows checking capacity, reviewers wait longer, check less deeply,
hand checking to automation or spend displaced time. ALT-5 predicts that an
apparent change in review after AI adoption reflects who adopted or a
concurrent change. The source observes shallower and faster review within
reviewers after a repository's first agent pull request, and no detected
difference from repositories without agent pull requests. That is compatible
with ALT-5 for the attribution of these review changes to agent adoption, but
it does not favour ALT-5 over HUM-3, because no interval excludes an
agent-specific effect and the exposure is not volume per receiver. It cannot
separate HUM-3 from ALT-5 or ALT-1, because it measures neither the card's
exposure (content per receiver against available checking time) nor its
consequences (detection, later understanding), and the control repositories may
have rising AI-assisted volume of their own. A shared before/after decline in
review depth across both groups is compatible with HUM-3 operating in both, and
equally with a change in review norms unrelated to volume.

## Source strength

Two kinds of result are named: (R1) the within-developer before/after
changes (§4.1 to §4.3) and (R2) the difference-in-differences comparisons
against control repositories (Tables 2 to 5).

- Source kind: study (symposium paper, Emerging Results, Vision & Reflection
  track; peer review not stated in the paper and not checked with the venue).
- Design (studies): R1 descriptive (before/after within developers, no
  comparator). R2 quasi-experimental (difference-in-differences of
  per-developer changes against developers in 148 repositories without agent
  activity, split at a pseudo-adoption date), with two-way fixed-effects and
  propensity-matched checks whose estimates are not printed.
- Selection: Major concern. How the 148 control repositories were chosen is
  not stated (§3). Developers need at least five merged pull requests in
  both periods and reviewers must be active in both periods, so leavers and
  newcomers are excluded; treatment repositories need agent activity
  spanning at least 90 days. Pull requests are subsampled to 20 per
  developer and period, and coding metrics are filtered by an unstated rule.
  The number of control reviewers is not given (Table 1).
- Confounding: R1 Major concern: no comparator; the paper's own DiD shows
  that most within-developer changes are not distinguishable from the
  control group's. R2 Major concern: the control split is each repository's
  median pull request date over its full history, not the treatment's
  calendar window (Table 1), so concurrent calendar trends are not aligned;
  pre-trends are shown only for three coding metrics, with a rise in
  treatment description length before adoption (Figure 1); matching uses only
  language and star count; prior use of AI assistants and concurrent
  template or workflow changes are named by the authors as uncontrolled (§5).
- Measurement validity: Major concern. Exposure is a repository's first
  agent-authored pull request, not any developer's or reviewer's agent use.
  Whether the reviews analysed include reviews of agent pull requests is not
  stated. Review depth is proxied by inline comment counts, change requests
  and approvals, and turnaround is elapsed time with no stated start and
  end; the authors state these capture "observable review behavior rather
  than review quality itself" (§5). Tests are identified by filename
  heuristics. Description length is not description quality (§5).
- Precision and reported uncertainty: R1 Minor concern: adjusted p-values and
  rank-biserial r, no interval or standard error. R2 Minor concern: adjusted
  p-values and r, no interval or standard error; the fixed-effects standard
  errors are not printed; for the review results, which are not
  significant, the size of effect the data exclude is not known. Figure 1
  shows bootstrap bands for monthly means, not for the estimates.
- Conflict of interest: Minor concern. Funding statement (front matter, p.
  67:1): "This research was fully funded by the Managed AI-powered Software
  Innovations (MAISA) project (Project No. 23B3C109YT10)." No
  conflict-of-interest statement: none in the front matter, the sections,
  the data availability statement or the end matter. Authors at LUT
  University; the data are a public academic dataset (reference [11]). The
  paper does not name the project's funder or partners. Outside the paper,
  Tampere University's project page (opened 2026-12-21,
  https://www.tuni.fi/en/research/managed-ai-powered-software-innovations-maisa)
  names Business Finland as funder, Tampere University as lead, LUT and Oulu
  as university partners, and companies including Bittium, DIMECC, Eficode,
  Koivu Solutions, Liana Technologies, Netum, Tietoevry and Q4US. Whether any
  of these companies sells AI coding agents or a service of that kind, and
  whether any company money paid for this work, was not checked. Product and
  judgment: no seller of the tools studied is visible in the affiliations,
  the data source or the acknowledged support as printed; the consortium
  link is visible only outside the paper. That is not the rubric's `Major
  concern`; it is marked `Minor concern` rather than `No concern` for the
  unexamined company partners of the funded project (a judgment for the
  independent reviewer). The results are mixed for the tools: favourable on
  documentation and testing, no agent-specific change detected in review.
- Transparency of data, method or code: Minor concern. The data availability
  statement (p. 67:12) says a replication package with "processed datasets,
  analysis scripts, supplementary statistical tables" is public; it was not
  opened (the host was refused by the network proxy on 2026-12-21). The
  within-developer test details, the fixed-effects and matching estimates and
  the methods behind the "Conf." column of Table 5 are only in that package;
  the filtering rule for coding metrics and the selection of control
  repositories are not stated in the paper.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): R1 descriptive, three major
  concerns (selection, confounding, measurement validity). R2
  quasi-experimental, three major concerns (selection, confounding,
  measurement validity).

**Facts for the E3 cap.** The cap concerns a study that a vendor runs on its
own customers' or users' data. Here the three authors are listed at LUT
University; the data are AIDev, a public dataset of agent-authored pull
requests on GitHub published by academic authors (reference [11]; their
affiliations are not printed in this paper); the funding is a named research
project that, according to a page outside the paper, is funded by Business
Finland and includes software companies among its partners. No vendor is
named as running the analysis or supplying the data.

## What the source does not establish

That agent adoption has no effect on review: no difference was detected
against controls, without intervals and with a control split that is not
calendar-aligned. That the review changes are an ecosystem-wide trend in
calendar time, or what drives them. That review quality, detection or
understanding fell or held. Anything about the volume of content each
reviewer receives, the agent pull requests themselves, or active checking
time. That longer descriptions are better or that they were written by the
developers. That the testing rise improves quality. Effects beyond seven
months, in closed-source or enterprise settings, or for developers and
reviewers who left or joined.

## Limitations, conflicts and external validity

Authors (§3, p. 67:4): "the seven-month observation window captures only
short-term behavioral changes; longer-term dynamics, including the gradual
emergence of complacency effects predicted by classical theory, remain an
important direction for future work." (§5, p. 67:10): "Our adoption point
corresponds to the first observable agent-authored pull request rather than
the first use of AI-assisted programming tools within a repository." (§5, p.
67:11): "inline review comments, approval rates, and review turnaround time
capture observable review behavior rather than review quality itself." On the
control construction (§5, p. 67:11): "future work should investigate
alternative constructions of comparable control windows" (it names symmetric
pseudo-observation windows and calendar-matched controls as examples).

Internal inconsistencies in this version (computed values in *Derived
calculations*): "seven of ten" and 70% against six of ten in Table 5; the
printed +32.2% for approval and the printed 39.8 percentage-point exposure
gap against their recomputed values; medians of 349 and 344
days against a seven-month window (Table 1); the text's statement that
controls show "the same directional patterns" against control median changes
of zero in Table 4; "669 developers" (abstract) against 669 developer–repository
pairs (Table 1).

The population is open-source GitHub repositories in AIDev with sustained
agent activity, and developers and reviewers active before and after the
first agent pull request, against repositories with no agent activity. The
agents are not listed by name for the sample. Funding as above; no conflict
statement.

## Screening record review: differences from the original

Compared with candidate H02 and its second arm F01 in the Candidate Register,
field by field:

- Page count: F01 records a "full PDF, 6 pages"; the PDF and the publisher's
  page have 13 pages.
- Publication date: H02 records "exact online date not recorded"; the
  publisher's page gives 5 October 2026.
- Peer review: H02 calls it a "peer-reviewed conference short paper per
  venue" and F01's decision reason says "Peer-reviewed venue"; neither the
  paper nor the landing page states the review process (F01's version field
  says so correctly).
- Locator: H02 places the within-reviewer review numbers in "Table 4"; they
  are in the text of §4.3, and Table 4 holds the DiD results.
- Turnaround DiD: H02 omits the −1.54 hours, adjusted p 0.090, r 0.094
  (Table 4); its "|r| ≤ 0.039 for three metrics" is correct but leaves out
  the fourth.
- Pull request size: H02 says "PR size stable under both analyses", which is
  the authors' wording (§4.4); Table 2 prints a DiD of +10.5 lines with
  adjusted p 0.053, which H02 leaves out (F01 records it).
- Units and matching: H02 writes "669 developers" and "228 matched control
  developers"; Table 1 counts developer–repository pairs, and the 228 are
  not described as matched (matching is a robustness check on repositories).
- Pre-trends: H02 records "approximately parallel pre-trends (Figure 1)";
  Figure 1 shows three coding metrics only, none for review, and the
  treatment description length rises before adoption.
- Control trend: H02's relationship field says the same shift "appears in
  control repositories"; that is the authors' text, while Table 4's control
  medians are zero for three of the four review metrics. The evidence is a
  non-significant DiD, not a printed control trend.
- Control window: neither record notes that the control split is at each
  repository's median pull request date over its full history, not aligned
  with the treatment's calendar window (Table 1); F01 records the
  pseudo-adoption date but not the full-history window.
- Agents: F01 lists "Copilot, Devin, Codex, Cursor, Claude Code"; the paper
  names GitHub Copilot, Cursor and Claude Code only as examples (§1) and
  does not list the agents in its sample.
- Premise judgment: F01 says the source "weakens the premise as far as
  authored PR size per developer is concerned"; this brief judges it
  `Cannot distinguish`, because authored pull request size is output per
  author, not content per receiver, and the DiD point estimate is positive.
- Neither record notes the "seven of ten" count that Table 5 does not
  reproduce, the absence of intervals, the missing control reviewer count, or
  that whether reviews of agent pull requests are included is not stated.
- Correct in both records: authors, affiliation, DOI, funding quotation, the
  within-reviewer figures, the DiD adjusted p-values for comments and
  approval, the 532 reviewers, and the conflicts field ("none declared").

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (premise and mechanism), each `Cannot distinguish` when
  added, and a sentence in the card's matrix update. State on 2026-12-26, after
  the re-labelling under #236 and the addition of an occurrence part: premise
  `Weakens` / `Weak`; mechanism `Not informative` (`no-exposure`) / `Weak`;
  occurrence part (pull requests per available reviewer; one firm)
  `Not informative` (`no-measure`) / `Weak`. The matrices hold the current
  labels; the judgments on this card elsewhere in this brief are those made at
  intake and are not changed here. The register is a non-resetting `Current use`
  path.
- `REFERENCES.md`: bibliography entry added in #177 intake batch 1 (by
  the calling session). No report, README, map, protocol or attribution use.

## Repository integration audit

- Source ID and exact version: P-2026-32, ESEM 2026 proceedings PDF
  (LIPIcs vol. 394, article 67, published 2026-10-05), sha256
  `342b776c023a75dd9a17cf1b0494e6e264c4358340fa48a6e58cdd5cb545ab0f`, read
  2026-12-21.
- Search on 2026-12-21 for "Hamza", "ESEM.2026.67", "Working with AI Agents"
  and "MAISA" across the working tree at base `80db487`: hits only in the
  #177 Flow E records (`governance/reviews/issue-177-2026-12-21-hum3-candidates.json`
  and `governance/reviews/issue-177-2026-12-21-hum3-queries.json`). No
  report, README, protocol, register or brief use.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #177 AC-6 intake batch 1 source-reviewer (Claude Opus 5.5,
  `claude-opus-5-5`).
- Independent reviewer: a different model in a clean session
  without the author's notes, opening the original.
- Review 1 (Claude Sonnet 5.5, `claude-sonnet-5-5`, head `0a29fb6`):
  **Corrections required**; [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-1-part-b.md).
  Its findings are applied in this text, except those that the batch 1
  implementation record lists as not changed; where a fix was applied with a
  difference, the batch 1 implementation record says so.
- Review 2 (Claude Sonnet 5.5, head `101505d`): **Corrections required**; its
  findings are applied;
  [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-2-part-b.md).
- Review 3 (short check, Claude Sonnet 5.6, `claude-sonnet-5-6`, head
  `b707a3e`): **Confirmed**;
  [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-3.md).
  Review 3 listed no wording observation on this brief that was left unapplied.
- Final verification (2026-12-25): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
