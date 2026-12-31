+++
source_ids = ["P-2026-35"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Yu et al.: approval rate, inline comments and time to review of 400 repeat reviewers of AI-agent pull requests on GitHub (January to July 2025)

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and one passage that was wrong, imprecise
or out of date is corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). The
source and the version read are unchanged, and evidence review stays **Reviewed brief**.
Integration audit is **Needs re-verification** and `Last verified` is —, reset on this
date under Flow D. The source is verified again in the one audit at the end of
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

- Version check on 2026-12-25: arXiv 2606.22721 lists v1 (the only version) as current, which is the version read.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-21, #177 AC-6, intake batch 2

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate H03, screened also as F02 by the disconfirmation arm; routed
"Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`. Independent review 1 (2026-12-21, head `fe6133f`) returned `Corrections required`; its corrections are applied in commit `76812b6`. Independent review 2, part A (2026-12-21, head `76812b6`) also returned `Corrections required`. Independent review 3 (2026-12-22, head `ba3efd1`), a check of the corrections after review 2, returned `Confirmed`; the front-matter value records that outcome. It does not set `Verified`. The calling session's batch 2 implementation record holds the registration,
synchronisation and trace.

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are PDF pages of the v1 file (the paper prints no page numbers).

## Citation, version and access

Haoran Yu, Lifei Liu, Xiaochong Jiang, Yuwen Jia (each listed as "Independent
Researcher"), Su Wang, Pin Qian (Carnegie Mellon University) and Yihang Chen
(Georgia Institute of Technology). *Habituation at the Gate: Rising Approval
and Declining Scrutiny in Human Review of AI Agent Code*.
[arXiv:2606.22721v1](https://arxiv.org/abs/2606.22721v1), submitted 21 June
2026, the only version listed on 2026-12-21. arXiv comment: "5 pages, 2
figures, 2 tables. Accepted at the KDD 2026 Workshop on Agentic Software
Engineering (SE 3.0)". The PDF itself names no venue. The acceptance is the
authors' statement on arXiv; no workshop page or workshop version was opened,
and the review process of the workshop was not checked. No DOI other than the
arXiv one is shown.

**P-2026-35; primary empirical research; observational longitudinal analysis
of review records in a public dataset of agent pull requests, comparing each
reviewer's earlier and later reviews, with a population-level comparison with
reviews of human pull requests.** Read on 2026-12-21: the abstract page
(https://arxiv.org/abs/2606.22721) and the v1 PDF
(https://arxiv.org/pdf/2606.22721v1; 5 pages; SHA-256
`2c6176f628a7ec047f320a4600d49dcc56eafd452318346fca93c4c17ef13471`), each
fetched once with `curl -sL` and converted with `pdftotext` in layout and raw
modes. Read in full: every page, both tables, both figures (rendered), the
footnotes and the reference list. The analysis scripts named in footnote 2
(page 5, an anonymous.4open.science address) were not opened: the network
proxy refused the host on 2026-12-21.

Dependence notes. The data are the AIDev dataset (reference [5], Li, Zhang and
Hassan, arXiv:2507.15003). Registered sources P-2026-02, P-2026-24, P-2026-25,
P-2026-27 and P-2026-32 also use AIDev, as their briefs state; whether the
repositories or reviewers overlap was not checked. P-2026-32 (Hamza et al.)
asks a neighbouring question (developers' own reviewing before and after the
first agent pull request in a repository) with controls from repositories
without agents; the two are not independent in data. The paper cites Peng et
al. (reference [8], registered as P-2023-01) for whether "AI-generated PRs pass
review", which is not what P-2023-01 measures; this is a citation only.

## Research question, design and population

Question (§1, page 1): "Do individual reviewers become systematically more
approving of AI agent pull requests as they accumulate reviewing experience?"

- **Data (§2.1, pages 1 to 2).** AIDev: pull requests submitted by AI coding
  agents to GitHub repositories with at least 100 stars. Quote: "contains
  16,895 human reviews across 2,494 unique reviewers", covering GitHub Copilot
  Autofix, Devin, OpenAI Codex CLI, Cursor and Claude Code (Claude Code
  contributes under 2% of repeat-reviewer reviews).
- **Cohort (§2.1, page 2).** Quote: "the 400 repeat reviewers who each reviewed
  10 or more agent PRs, yielding 11,429 reviews". Quote: "52 heavy reviewers
  contributed 50 or more reviews each, with individual observation spans up to
  178 days (the full dataset covers 207 days)". The median is 17 reviews per
  reviewer (§3.1, page 2). How the cohort differs from the other 2,094
  reviewers is not reported.
- **Early against late (§2.2, page 2).** Each reviewer's reviews are sorted by
  time and split "at the temporal midpoint into an early and a late episode".
  The shift in approval rate is late minus early. Test: Wilcoxon signed-rank
  on the 400 pairs.
- **Experience deciles (§2.2, page 2).** All cohort reviews are pooled,
  ordered by the review's index within its reviewer, and the authors "map
  indices to deciles". Whether the index is first scaled to each reviewer's own
  total is not stated. If it is not, the upper deciles hold mainly the heavy
  reviewers.
- **Outcomes (§2.4, page 2).** Approval rate: share of reviews with outcome
  approved. Change-request rate: share with outcome changes requested. Quote:
  "Review latency: hours between PR opening and review submission (median per
  episode)." Inline comments per review and comment words per review are
  introduced in §3.2 (page 3), where the comments come "from the same
  reviewers".
- **Comparison with human pull requests (§3.5, page 3).** Quote: "review
  records for 6,618 human-authored PRs from the same repositories via the
  GitHub API, obtaining 11,415 reviews from 1,851 reviewers. Of these, 728
  reviewers appear in both the agent and human PR review pools." How the 6,618
  were selected is not stated. Approval rate by calendar month only; latency
  and comments on human pull requests are not reported.
- **Other checks.** A logistic regression per reviewer on experience index and
  calendar date (§4.1, page 4); shifts by agent (Table 2, page 3); shifts for
  reviewers of two or more agents (§3.4, page 3); monthly median pull-request
  size (§4.1, page 4).
- **Not measured.** The number of pull requests or lines each reviewer received
  per unit of time, the time available for review, active review time,
  correctness of the approved code, defects found later, reviewers'
  understanding, automated checks or automated review, and whether the reviewer
  had also asked the agent for the change.

## Directly observed findings

Results that point in different directions for HUM-3 are listed with equal
detail. "No difference detected" is not a finding of no effect or of
equivalence.

- **Higher approval rate in later reviews, over all reviewers together.** Locator: §3.1
  and footnote 1, page 2. Quote: "aggregate AR rising from 30.1% to 36.8% (+6.7 pp)"
  (all reviews pooled); means of per-reviewer rates "30.5% → 36.6% (+6.1 pp)". The
  Wilcoxon signed-rank test on 400 pairs gives p < 10⁻⁶; Cohen's d is 0.25 and the
  standard deviation of the shift 0.25. No interval is printed.
- **About half of the reviewers became more approving; the others did not.**
  Locator: §3.1, page 2. Quote: "52% of reviewers showed a positive ΔAR (i.e.
  became more approving) while only 28% became less approving and 20% showed no
  change (ΔAR = 0)." Among those with a change of at least 0.05 in either
  direction, "65% moved toward more approval and 35% toward less" (§4.4, page
  4).
- **Approval rises and change requests fall across experience deciles, not
  steadily.** Locator: Table 1 and Figure 1, page 2. Approval by decile 1 to
  10: 27.9, 27.1, 30.0, 28.1, 33.3, 35.6, 32.6, 34.2, 38.6 and 42.4%
  ("+14.5 pp AR"). Change-request rate: 11.2, 11.3, 8.0, 7.9, 6.2, 7.0, 7.3,
  6.6, 6.9 and 5.6%. No uncertainty is printed for the deciles.
- **Longer time from opening to review.** Locator: §3.1, page 2. Quote:
  "reviewers take a median of 3.9 hours in their early episode but 13.5 hours
  in their late episode". No test, interval or spread is printed. This is
  elapsed time, not active review time. The authors add that it "may reflect
  reviewers accumulating a larger review backlog over time, deprioritizing
  routine agent PRs, or changes in PR submission timing rather than slower
  active inspection."
- **Longer time to review was not detectably related to approval.** Locator:
  §4.2, page 4. Mean correlation between latency and approval +0.08, p ≈ 0.21.
- **Fewer inline comments and fewer comment words per review.** Locator: §3.2,
  page 3. Quote: "the mean number of inline comments per review drops from 1.01
  (first decile) to 0.79 (tenth decile), a 22% decline. Total comment word
  count per review decreases from 18.6 to 13.5 words (−28%)." The paired
  early-against-late tests give p = 0.0014 for comments and p = 0.0029 for
  words. The p-values belong to the early-late comparison, whose means are not
  printed; the 22% and 28% belong to the deciles.
- **The comment fall is concentrated among reviewers who approve more.**
  Locator: §3.2, page 3. Spearman ρ = −0.556 (p < 10⁻⁴) between the shift in
  approval and the shift in comments per review. Quote: "Among reviewers who
  drifted upward (ΔAR > +0.10), inline comments decreased by 0.48 per review on
  average; among stable reviewers (|ΔAR| < 0.05), comments were unchanged
  (+0.10)." No uncertainty is printed for the two subgroup means, and comments
  among reviewers who became less approving are not reported.
- **By agent, the interval excludes zero for Copilot only.** Locator: Table 2,
  page 3 (reviewers with at least five reviews for that agent). Copilot, n =
  241: +9.1 pp, 95% CI [+5.8, +12.3]. Devin, n = 95: +3.8 [−0.8, +8.3]. Codex,
  n = 51: +1.8 [−6.4, +9.6]. Cursor, n = 18: −1.4 [−14.8, +10.3]. For the last
  three no shift was detected.
- **Among reviewers of two or more agents, the shifts are similar for three
  agents.** Locator: §3.4, page 3. Among 75 reviewer-agent pairs, the mean
  shifts are "Codex +9.4 pp, Copilot +9.8 pp, Devin +8.7 pp. Cursor (n = 10
  pairs) shows −10.3 pp, but this estimate is extremely noisy". No uncertainty
  is printed, and the paper calls this check "underpowered".
- **Approval of agent pull requests ended higher than approval of human ones,
  after starting lower; the path between is uneven.** Locator: §3.5 and Figure
  2, page 3. Quote: "In January 2025, agent PRs were approved less often than
  human PRs (30.7% vs. 37.8%, Δ = −7.1 pp)", and "agent AR rises to 41.7% by
  July while human AR declines to 29.1% by June (22.2% in July, though with
  only n = 207 reviews)". Figure 2 (rendered; values read off the figure,
  January to July): agent about 30.7, 30.9, 43.7, 39.4, 28.6, 39.0 and 41.7%;
  human about 37.8, 30.9, 32.4, 37.1, 30.2, 29.1 and 22.2%. The two are level
  in February, and in May the agent rate is the lower one with overlapping
  bands. The text does not mention the rise to March or the fall to May. The
  95% bands treat reviews as independent (binomial).
- **The number of agent reviews per month grew many times.** Locator: Figure
  2, bottom panel, page 3 (values read off the figure). Agent reviews: about
  0.4, 0.4, 0.6, 0.85, 2.8, 5.9 and 5.9 thousand from January to July; human
  reviews about 1.3, 1.8, 1.9, 1.9, 2.0, 2.1 and 0.2 thousand. The number of
  reviewers per month is not given.
- **In the authors' per-reviewer models the shift goes with experience more than with date; the two coefficients are not shown to be on a common scale.** Locator: §4.1, page
  4. For 343 reviewers whose model converged, a logistic regression each on
  experience index and calendar date. Quote: "experience carries the signal
  (mean coefficient +0.11, 65% of reviewers positive) while calendar time
  contributes little (mean −0.007, 46% positive)". No standard error, interval
  or test is printed. Excluded: 57 reviewers "with no outcome variation—52
  never approved, 5 always approved".
- **Pull-request size did not fall over the months.** Locator: §4.1, page 4.
  Quote: "Monthly median PR size (lines changed) does not decline over the
  observation window (Spearman ρ = +0.02, p = 0.009, negligible magnitude)."
  This is for agent pull requests by calendar time, not by reviewer
  experience, and the medians are not printed.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-04.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Approval rates in the early period | Table 2 column "AR early (%)": Copilot 28.1, Devin 33.0, Codex 35.5, Cursor 39.8 (the levels to which the shifts +9.1, +3.8, +1.8, -1.4 pp apply). | p. 3, Table 2 |
| Comparison of agent and human pull requests | The population comparison is not a within-reviewer test: "the per-reviewer calendar split yields only 26 agent-side reviewers with sufficient data in both periods". | p. 3-4 (3.5) |
| The same reviewer across agents | "only 1-2 reviewer-agent pairs overlap for direct within-reviewer, within-agent comparison". Also stated without any statistic: "a reviewer who becomes more approving of Copilot PRs also tends to become more approving of Devin and Codex PRs." | p. 3 (3.4) |
| Reviewers whose approval rate rose, fell or stayed | "52% of reviewers showed a positive ΔAR ... while only 28% became less approving and 20% showed no change" (the rise is an aggregate). | p. 2 (3.1) |

## Derived calculations (repository computations)

Recomputed by script from the paper's numbers.

- 36.8 − 30.1 = 6.7 pp; 36.6 − 30.5 = 6.1 pp; 42.4 − 27.9 = 14.5 pp; 0.79 /
  1.01 = −21.8%; 13.5 / 18.6 = −27.4% (printed −28%); 13.5 / 3.9 = 3.46 times
  (printed "+3.5×", which is a ratio, not an increase of 3.5 times).
- Approximate 95% interval of the mean per-reviewer shift, from the printed
  standard deviation of 0.25 and N = 400: 6.1 ± 2.45 = 3.7 to 8.5 pp. It
  assumes independent reviewers.
- The first-to-tenth decile gap (14.5 pp) is more than twice the early-to-late
  shift (6.7 pp). They are different contrasts of the same reviews, not two
  results. The unweighted mean of deciles 1 to 5 is 29.3% and of 6 to 10 is
  36.7%, close to the early-late figures.
- Change requests: the same means are 8.9% and 6.7%. The text gives the
  early-late change as 11.2% to 5.6%, which are exactly the values of deciles
  1 and 10. An early half at 11.2% is hard to reconcile with Table 1, so the
  printed early-late figures for change requests are probably the decile
  values. This brief relies only on Table 1 for them.
- Detectable effect: d = 0.14 at a standard deviation of 0.25 is 3.5 pp, not
  the printed "approximately 2.1 pp".
- Figure 2: the agent bars sum to about 16.8 thousand and the human bars to
  about 11.2 thousand, close to the full 16,895 and 11,415 reviews. The figure
  therefore appears to show all reviewers in each dataset, not the 400 repeat
  reviewers nor the 728 in both pools, although its title and caption say
  "Same reviewer pool". 728 is 39% of 1,851 and 29% of 2,494.
- The cohort is 400 / 2,494 = 16% of reviewers and 11,429 / 16,895 = 68% of
  reviews.

## Source-author interpretation

Abstract (page 1, verbatim): "The combination of rising approval, declining
comment effort, and increasing queue time is most consistent with reflexive
habituation under growing workload rather than rational trust calibration
alone."

The authors name three accounts (§4.2, page 4): "Progressive trust
calibration", "Deliberation under workload" and "Reflexive habituation". They
prefer the third because "under pure trust calibration, reviewers would approve
more but maintain inspection depth", and read the latency increase as "longer
queue time but shorter active review". Neither queue time nor active review
time is measured. They add: "We cannot fully exclude (1), as some effort
reduction may be rational, but the magnitude suggests effort reduction beyond
rational updating."

They call the shift "agent-specific" in the abstract and conclusion because
human approval did not rise in parallel (§3.5, §4.1), and "consistent with a
reviewer-general phenomenon rather than one driven by a single agent’s code
quality improving" in §3.4 (page 3) because it is similar across agents.

On cause (§1, page 1): "We cannot establish causality: agent code may genuinely
improve over the observation window (all four agents received updates during
2025), confounding reviewer behavior change with rational re-calibration."

Proposals, not tested (§4.4, page 4): "Rotation policies", "Streak audits" and
"Trend dashboards" for teams that rely on human review.

## Repository interpretation

The study shows that repeat reviewers of agent pull requests, on average,
approved a larger share and wrote fewer inline comments in their later reviews
than in their earlier ones, within a window of at most 207 days, and that their later
reviews came longer after the pull request was opened. It does not show why.

Fewer comments per review is an indicator of effort, not a measure of checking
depth. An approval can need no comment, so when the mix of outcomes moves
towards approval, comments per review can fall without any change in how
carefully each pull request is read. The correlation of −0.556 between the two
shifts is what habituation predicts and also what that change of mix would
give. The paper does not report comments within one review outcome, which would
help to separate them.

Latency is counted from the opening of the pull request to each review. A
second or third review of the same pull request is later by construction, so
more review rounds, a longer queue, lower priority and a different time of
submission could all lengthen it. The unit of analysis is a review; how many
reviews belong to the same pull request is not reported.

The comparison with human pull requests concerns approval only, by calendar
month, for populations that mostly do not coincide. It speaks against one
simple rival, a general rise in leniency, and its path is uneven. It says
nothing about whether comments or latency changed only for agent pull requests.

The authors' "growing workload" is an inference. Agent reviews per month grew
many times in the dataset, but reviewers per month, reviews per reviewer per
month and lines per reviewer are not given. That growth may also reflect more
repositories and reviewers taking part. A count of reviews done is throughput,
not arrivals or content.

The mechanism the authors propose, habituation through repeated approval, is
driven by accumulated experience. HUM-3's mechanism is driven by volume against
available time. The two can coexist; this study models experience and not
volume.

## Hypothesis cards this source bears on (HUM-3, #177 AC-6)

Judgments are this brief's, provisional until the independent review and the
matrix update of AC-6; they are not matrix rows, verdicts or strength
ratings.

| Card part, prediction or rival | Direction | Why (finding and locator) |
| --- | --- | --- |
| HUM-3 part 1 — premise (volume per receiver) | Cannot distinguish (indirect) | Toward the premise: agent reviews per month grew from about 0.4 to about 5.9 thousand while human reviews went from about 1.3 to about 2.1 thousand between January and June (Figure 2, page 3, read off the figure). Not toward it: monthly median pull-request size was flat (ρ = +0.02; §4.1, page 4). Neither is volume per receiver: reviewers per month are not given, reviews done are throughput, not arrivals, and growth may come from more reviewers and repositories. The authors' "larger review backlog" (§3.1, page 2) is offered as a possibility, not measured. |
| HUM-3 part 2 — mechanism (four responses) | Cannot distinguish (indirect) | Waits longer: median time from opening to review 3.9 to 13.5 hours (§3.1, page 2; no test or interval; elapsed time, not checking time). Checks less deeply: inline comments per review 1.01 to 0.79 and words 18.6 to 13.5 across deciles (the paired early-late tests, a different contrast, give p = 0.0014 and 0.0029), and approval 30.1% to 36.8% (§3.1 and §3.2, pages 2 to 3); a proxy that also moves with the mix of outcomes. Pointing the other way or not detected: 28% of reviewers became less approving and 20% did not change; comments were "unchanged (+0.10)" among stable reviewers; latency and approval were not detectably correlated (+0.08, p ≈ 0.21; §4.2, page 4). Hands checking to automation, displaced work: not measured. The responses are related to accumulated experience, not to volume per receiver or available time, and later understanding and detection are not measured. The two observed changes are in the direction part 2 predicts; habituation without a volume limit and calibrated trust predict lower commenting as well. |
| Prediction 1 (responses scale with content, not count) | Not applicable (not measured) | No response is related to content or to the count of changes per receiver and period. The experience index is a cumulative count of reviews, not a load. |
| Prediction 2 (checking time per unit of content falls with change size) | Not applicable (not measured) | No active checking time; size is reported only as a monthly trend; no detection or understanding outcome. |
| Prediction 3 (effect also without a handoff) | Not applicable (not measured) | Whether a reviewer had requested the agent's change, and so checked their own AI-assisted work, is not reported. |
| Prediction 4 (stronger where machine checking is thinner) | Not applicable (not measured) | No measure of tests, types or CI. |
| HUM-3 part 3 — remedy (five remedies) | Not applicable | None of the five (smaller batches, automated checks before handoff, AI-written summary, AI tools for the receiver, verification returned to the author) is studied. Rotation, streak audits and dashboards (§4.4, page 4) are other remedies, proposed and not tested. |
| ALT-1 (capability or substitute absorbs the volume) | Cannot distinguish (indirect) | Fewer comments and more approvals would also follow if reviewers learned which agent changes are sound, or if full reading was never the baseline (approval began near 30% with about one inline comment per review; Table 1, page 2, and §3.2, page 3). Longer latency is not what spare capacity alone would suggest, but it is elapsed time without a test. Quality is not measured: "we lack a direct measure of agent code quality over time" (§4.5, page 4). |
| ALT-2 (transitional adaptation) | Cannot distinguish (indirect) | Within a window of at most 207 days, latency was longer and comments fewer late than early, so no recovery on these proxies is seen. But no early mismatch is measured, no adaptation period was set, and calibrated trust, one of the authors' three accounts (§4.2, page 4), would itself be an adaptation. Without a quality or detection outcome the source shows neither successful nor failed adaptation. |
| ALT-3 (task mix, scope or counting) | Cannot distinguish (indirect) | Flat monthly median size (§4.1, page 4) speaks against smaller pull requests as the reason for more approvals. Task type, risk, repository and review round are not controlled, and size is not reported by reviewer experience. Fewer comments per review may partly be a change in the mix of review outcomes. |
| ALT-5 (selection, setting or concurrent change) | Cannot distinguish (indirect) | The authors report that the shift goes with experience rather than date in per-reviewer models (mean coefficients +0.11 and −0.007, without uncertainty; §4.1, page 4). The paper does not say that either predictor is standardised; as one counts reviews and the other days, the two sizes may not be comparable. Human approval did not rise in parallel (Figure 2, page 3), which speaks against a general rise in leniency, not against improving agents. Leaving ALT-5 open: agents were updated during the window (§1, page 1); the interval excludes zero for Copilot only (Table 2, page 3); the human comparison is population-level and the agent rate fell to the human level again in May; and, of the within-reviewer test against human pull requests, the authors say that "the per-reviewer calendar split yields only 26 agent-side reviewers with sufficient data in both periods" (page 4). The cohort is those who went on to review at least ten agent pull requests. No comparison tests the association between volume per receiver and the responses, which is what ALT-5 addresses in part 2. The design limits are recorded under *Source strength*. |
| ALT-6b (remedy adds too little) | Not applicable | No remedy is compared with unchanged practice. |

**Source hypothesis comparison.** HUM-3 part 2 predicts longer waiting or
shallower checking that scales with volume per receiver, then lower detection
or understanding. The authors' habituation account predicts less effort with
repeated approval at any volume. Calibrated trust predicts less effort where
code has proved sound (ALT-1, or ALT-2 as learning), and ALT-5 predicts the
same shift from improving agents. The source observes higher approval, fewer
comments and longer latency with experience, at a flat monthly median size.
All these accounts accommodate the first two. Longer latency fits a growing
queue, and also lower priority and changed submission times, as the authors
say. What would separate them is not in the study: arrivals per reviewer,
active time, comments within an outcome, the correctness of what was approved,
and comments and latency on human pull requests by the same reviewers.

## Source strength

- Source kind: study (arXiv preprint; accepted at a workshop according to the
  authors' arXiv comment).
- Design (studies), a class per named result:
  - early against late, per reviewer (approval, comments, words, latency):
    descriptive (paired before-and-after comparison without adjustment or
    comparison group);
  - experience deciles: descriptive;
  - shifts by agent (Table 2 and §3.4): descriptive;
  - per-reviewer logistic regressions on experience and date: observational
    with controls (calendar date only);
  - agent against human approval by month: descriptive comparison of two
    populations, without adjustment;
  - pull-request size by month: descriptive.
- Selection: Major concern. The cohort is defined by an outcome of the period
  itself, reviewing at least ten agent pull requests: 400 of 2,494 reviewers,
  who chose to go on reviewing. They are not compared with those who stopped.
  The deciles weight heavy reviewers more, and how indices were mapped is not
  fully stated. The selection of the 6,618 human pull requests is not stated.
- Confounding: Major concern for every result. Agents changed during the
  window; repository, task type, risk and review round are not controlled;
  experience and calendar date rise together for each reviewer; the comparison
  with human pull requests is at population level and covers approval only. The
  authors state that they cannot establish causality.
- Measurement validity: Major concern. "Scrutiny" and "inspection effort" are
  inferred from approvals and comment counts, and comments depend on the review
  outcome; latency is elapsed time from opening; workload, active time and code
  quality are not measured; "Same reviewer pool" in Figure 2 does not fit the
  review totals plotted.
- Precision and reported uncertainty, a mark per named result:
  - approval, early against late: Minor concern (p-value, standard deviation
    and d; no interval printed);
  - comments and words, early against late: Minor concern (p-values only; the
    early and late means are not printed);
  - correlation of approval and comment shifts: Minor concern (p-value only);
  - latency: Major concern (medians only, no measure of uncertainty);
  - experience deciles, including the 22% and 28% falls: Major concern (no
    measure of uncertainty);
  - shifts by agent, Table 2: Minor concern (95% intervals; narrow enough to
    exclude zero for Copilot only);
  - shifts among reviewers of several agents (§3.4): Major concern (no measure
    of uncertainty);
  - per-reviewer regressions: Major concern (mean coefficients without
    uncertainty);
  - agent against human approval by month: Minor concern (95% binomial bands
    that ignore repeated reviews by one reviewer);
  - pull-request size: Minor concern (ρ and p-value only).
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: no funding, acknowledgement or conflict statement was found in
  the title block, sections 1 to 6, the footnotes or after the references of
  the v1 PDF (read 2026-12-21). Four authors are listed as independent
  researchers, two with Carnegie Mellon University and one with Georgia
  Institute of Technology; no employer is stated for the independent
  researchers. Product and judgment: the study evaluates human review of code
  from GitHub Copilot, Devin, OpenAI Codex, Cursor and Claude Code; no link to
  their vendors, or to a seller of tools of that kind, is visible in the
  paper.
- Transparency of data, method or code: Minor concern. AIDev is public and the
  paper gives an address for its analysis scripts (footnote 2, page 5), which
  could not be opened in this review. The decile mapping and the selection of
  human pull requests are not fully described, and some printed figures do not
  agree with each other (see *Limitations*).
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself
  is derived per hypothesis, with fit, beside each matrix row):
  - approval, early against late: descriptive; three major concerns
    (selection, confounding, measurement validity);
  - comments and words, early against late: descriptive; three (the same);
  - correlation of approval and comment shifts: descriptive; three (the same);
  - latency: descriptive; four (the same and precision);
  - experience deciles: descriptive; four (the same and precision);
  - shifts by agent, Table 2: descriptive; three (selection, confounding,
    measurement validity);
  - shifts among reviewers of several agents: descriptive; four (the same and
    precision);
  - per-reviewer regressions: observational with controls; four (selection,
    confounding, measurement validity, precision);
  - agent against human approval by month: descriptive; three (selection,
    confounding, measurement validity);
  - pull-request size: descriptive; three (the same).

**Facts for the E3 cap.** The rubric caps at `Weak` a study that a vendor runs
on its own customers' or users' data (`governance/hypothesis-evaluation.md`,
*Caps (#181, E3)*). Here the authors are listed as independent or at two
universities, the data are a public dataset of GitHub pull requests and the
GitHub API, and no company is named as a data partner, funder or sponsor. On
these facts the cap does not apply; the decision is not this brief's.

## What the source does not establish

That AI use, growing volume or experience caused the shift; that volume per
reviewer rose, or by how much; that reviewers spent less active time; that
review became worse, that wrong code was approved or that defects escaped;
that the shift is irrational; that fewer comments or longer latency are
specific to agent pull requests; that a majority of all reviewers changed (the
cohort is 16% of them, and 52% of the cohort became more approving); a shift
for Devin, Codex or Cursor taken alone, or its absence; anything about private
or company repositories; the effect of rotation, audits or dashboards.

## Limitations, conflicts and external validity

Authors (§4.5, page 4): the data cover only repositories with more than 100
stars, so "enterprise repositories may differ"; "Our observation window spans
at most 207 days"; Cursor and Codex have few reviewers; the human comparison
"loses volume after June 2025 (n = 207 in July)"; "We cannot rule out that the
latency increase reflects systematic changes in PR submission timing rather
than reviewer behavior. Crucially, we lack a direct measure of agent code
quality over time; if agents genuinely improved, rising approval would be
rational rather than habituative." On the human comparison: "this is a
population-level comparison" and not a "within-reviewer paired test" (§3.5,
pages 3 and 4).

Internal inconsistencies in this version (repository reading):

1. Change-request rates of 11.2% and 5.6% are printed both for early against
   late (§3.1) and for deciles 1 and 10 (Table 1).
2. The detectable effect of "approximately 2.1 pp" does not follow from d =
   0.14 and a standard deviation of 0.25 (3.5 pp).
3. Figure 2 says "Same reviewer pool"; §3.5 reports 728 shared reviewers of
   1,851, and the plotted volumes sum to about the full datasets.
4. §4.3 (page 4) says that Copilot and Devin "both show clear positive shift",
   while Table 2 gives Devin an interval that includes zero.
5. §4.2 speaks of "28% less commenting"; 28% is the fall in words, and comments
   fell 22%.
6. §4.4 speaks of "a growing majority of reviewers"; 52% of the cohort became
   more approving, and no trend in that share is reported.
7. The abstract joins the 22% decile fall in comments to p = 0.0014, which is
   the p-value of the early-late test.

Funding and conflicts: not stated (see *Source strength*). Population: people
who repeatedly review agent pull requests in public GitHub repositories with at
least 100 stars, January to July 2025, mostly Copilot by number of reviewers
(Table 2).

## Screening record H03 compared with the original (repository review)

The record joins the primary arm (H03) and the disconfirmation arm (F02).
Differences found against the v1 PDF:

1. *Relationship to ALT-2.* The primary arm says the paper "contradicts ALT-2 as adaptation that preserves scrutiny, but fits ALT-2 read as learning to trust", and F02 calls it "the opposite of
   successful adaptation". The paper measures neither an initial mismatch nor
   quality, and keeps rational calibration open; this brief records
   `Cannot distinguish`.
2. *Results left out.* Neither arm records that 28% of reviewers became less
   approving and 20% did not change; that the intervals for Devin, Codex and
   Cursor include zero; that latency and approval were not detectably
   correlated (p ≈ 0.21); that comments did not fall among stable reviewers; or
   the comment-approval correlation (−0.556).
3. *Latency.* Both give 3.9 to 13.5 hours without saying that no test or
   uncertainty is printed.
4. *Comments.* The primary arm attaches p = 0.0014 to the 22% fall, as the
   abstract does; F02 separates them correctly.
5. *Flat size.* The primary arm says "shallower checking per PR with longer
   waiting, at flat size". The flat size is a monthly median of the dataset,
   not size by reviewer experience.
6. *Human comparison.* Both say that human approval fell over the same period.
   Neither says that the comparison is population-level, covers approval only
   and is uneven (Figure 2), or that July has 207 reviews.
7. *Alternatives named by the authors.* F02 says that "reviewer composition and
   agent improvement are named as alternatives". The authors name agent
   improvement. They argue that composition does not explain the main trend
   (§3.1, page 2) and mention the pool of reviewers only for the difference
   between agents (§3.3, page 3).
8. *Page count and cohort.* F02 says 8 pages and reviewers "with at least 5
   reviews". The PDF has 5 pages; the cohort has at least 10 agent pull
   requests, and five reviews is the threshold for the per-agent results.
9. *Affiliations, funding and conflicts.* Both arms leave affiliations unread;
   they are on page 1. Funding and conflicts are not stated in the full text.
10. *Change requests.* F02 repeats 11.2% to 5.6% without the inconsistency
    noted above.
11. *Dependence.* The record says that AIDev data are shared with H02, H05 and
    H07. By its title in the same register, H05 analyses pull requests from
    vLLM and SGLang; whether it uses AIDev was not checked here.
12. *Routing and relevance.* "Accept for Flow A" and tier A are consistent with
    the original.

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (premise and mechanism), each `Cannot distinguish` when
  added, and a sentence in the card's matrix update. State on 2026-12-26, after
  the re-labelling under #236 and the addition of an occurrence part: premise
  `Consistent` (`neighbour, ALT-3, ALT-5`) / `Weak`; mechanism `Not informative`
  (`no-exposure`) / `Weak`; occurrence part (pull requests per available
  reviewer; one firm) `Not informative` (`no-measure`) / `Weak`. On 2026-12-30
  (#236, under the rules on the exposure) the premise row became
  `Not informative` (`no-exposure`) / `Weak`: the early and the late reviews are
  all of pull requests by AI agents, so the two do not differ in AI use upstream.
  The matrices hold the current labels; the judgments on this card elsewhere in this brief
  are those made at intake and are not changed here. The register is a
  non-resetting `Current use` path.
- `REFERENCES.md`: bibliography entry added in the batch 2 intake PR (#223) by the calling session. No report, README, map or protocol use.
- The #177 Flow E records under `governance/reviews/` mention the candidate;
  they are records, not uses.
- `evidence/primary/2026-working-with-ai-agents-code-test-review.md`
  (P-2026-32) names this paper as candidate H03 in its dependence note, from
  the Candidate Register. That is a mention, not a use of its results as
  evidence.

## Repository integration audit

- Source ID and exact version: P-2026-35, arXiv 2606.22721 v1 (21 June 2026),
  PDF SHA-256 prefix `2c6176f628a7ec04`, read 2026-12-21.
- Search on 2026-12-21 (this session, read-only) for "2606.22721",
  "Habituation at the Gate" and "P-2026-35" across the working tree: hits only
  in the #177 records and the P-2026-32 brief named above. The registry had no
  row for this work or another version of it. The calling session repeats the
  search on the final tree and records the trace in the batch 2 implementation
  record.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #177 AC-6 intake batch 2 source-reviewer (Claude Opus 5.6,
  `claude-opus-5-6`).
- Independent reviewer: `claude-sonnet-5-6`, clean sessions without the author's notes; review 1, part A, at head `fe6133f`; review 2, part A, at head `76812b6`.
- Outcome: `Corrections required` in reviews 1 and 2; `Confirmed` in review 3 (`claude-sonnet-5-6`, head `ba3efd1`, a check of the corrections after review 2). Reports: [review 1, part A](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-1-part-a.md), [review 2, part A](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-2-part-a.md) and [review 3](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-3.md). No `Verified` state was proposed at intake.
- Final verification (2026-12-25): independent review of the head that carries `Verified`, by a model that wrote neither this brief nor the change; record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
