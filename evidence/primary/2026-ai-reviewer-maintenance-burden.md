+++
source_ids = ["P-2026-31"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Xu, Medappa and Tunc: pull requests reviewed per maintainer, pull-request size and time to merge after maintainers adopt GitHub Copilot Reviewer in 3,937 Python repositories (March 2024 to February 2026)

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 4 passages that were wrong, imprecise
or out of date are corrected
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

- Version check on 2026-12-25: arXiv 2611.22793 lists v1 (the only version) as current, which is the version read.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-21, #177 AC-6, intake batch 1

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate H01, routed "Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`. The front-matter value `independent_review
= "Corrections required"` was the pre-review placeholder used in these intakes.
Independent review 1 (2026-12-21) returned `Corrections required`; its findings
are applied in this text, except those that the batch 1 implementation record
lists as not changed (see *Independent review*). The calling session's
implementation record for intake batch 1 describes the registration and the
shared files.

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are the paper's printed page numbers, which equal the PDF page
numbers in this file.

## Citation, version and access

Feiyang (Amber) Xu, Poonacha K. Medappa and Murat M. Tunc (Tilburg University,
the Netherlands). *Does the AI Reviewer Alleviate or Aggravate the Maintenance
Burden? Evidence from GitHub Copilot Reviewer*.
[arXiv:2611.22793v1](https://arxiv.org/abs/2611.22793v1) [econ.GN], submitted
17 November 2026, the only version listed on the abstract page on 2026-12-21.
Preprint. The arXiv comment reads "Presented at WISE 2026, ICIS 2026, INFORMS
2026, CIST 2026, SCECR 2026"; presentations do not establish peer review. The
Candidate Register also names an ICIS 2026 proceedings page (paper
ICIS2026-2975); that page was not opened for this brief, so whether a
proceedings version exists, differs from v1 or was peer reviewed is not
checked here.

Read on 2026-12-21: the abstract page and the v1 PDF (24 pages, 650,037
bytes, sha256 `868ce9cb2e7c1aac1add05514b4a82281bfb239057a15727114c579797dad10d`),
downloaded with `curl` from https://arxiv.org/pdf/2611.22793 and converted with
`pdftotext` in layout and raw modes. Read in full: abstract, sections 1 to 8
with footnotes 1 to 10, Tables 1 to 7 and the reference list. Figures 3, 4, 5
and 6 were rendered and read; Figures 1 and 2 (a workflow diagram and screen
shots) were read for their captions only. No replication material is linked.

Dependence notes.

- The same three authors, with two more (Vroegindeweij and Fransoo), wrote
  [P-2025-03](2025-xu-copilot-oss-activity.md) (arXiv 2510.10165), which this
  paper cites as Xu et al. (2025a). The data differ: P-2025-03 studies
  Microsoft-owned repositories from July 2020 to July 2022 by language
  availability; this paper studies Python repositories from March 2024 to
  February 2026 by adoption of an AI reviewer. Same author family, different
  dataset and design.
- The paper cites [P-2024-07](2024-hoffmann-generative-ai-nature-of-work.md)
  (Hoffmann et al.) and P-2026-01 (Demirer, Musolff and Yang, *Writing Code vs.
  Shipping Code*); its footnote 3 uses Demirer et al.'s definition to classify
  agent bot accounts. Citations only; no shared data stated.

**P-2026-31; primary empirical research; staggered difference-in-differences
at the maintainer level (maintainer-month panel), with Cox models of time to
merge at the pull-request level.**

## Research question, design and population

Question (p. 3): "How does the adoption of AI Reviewer impact knowledge
production and maintenance in Open Source Communities?" Hypotheses (pp. 8–9):
adoption increases maintenance load (H1), reduces contributions by humans
(H2a), increases contributions by rule-based bots (H2b), raises review
efficiency for human pull requests (H3a) and lowers it for bot pull requests
(H3b).

- **Setting and tool (§4.1, pp. 9–11).** GitHub introduced Copilot Reviewer in
  public preview on 26 February 2025 (footnote 4). It comments on lines of
  code, gives summary feedback and recommends revisions; the human maintainer
  makes the final merge decision (Figure 1 caption, p. 3).
- **Sample (§4.1, p. 11).** Repositories "primarily written in Python that were
  initiated between July 2022 and February 2024", active as of February 2026,
  with at least 100 stars and at least 10 pull requests, with at least one
  before and one after the announcement. Quote: "Our dataset consists of 3,937
  repositories." About 974,654 pull requests (p. 11).
- **Treatment (§4.2, p. 11).** At the maintainer level: "A maintainer is classified as
  treated once “Copilot Reviewer” appears in a maintainer’s PR review process." Quote:
  "689 maintainers are assigned to the treatment group." The control group is "1,902
  maintainers with no observed Copilot Reviewer assisted PR review during the study
  period". The first Copilot-reviewed pull request of each maintainer is excluded "to
  mitigate adoption bias". Adoption is not assigned: a maintainer counts as treated once
  the tool appears in the review process of their pull requests; how a person is
  identified as a maintainer is not stated. First adoption is March 2025 (Figure 3, p.
  11); Figure 4 (p. 12, "Number of Repos") shows cohorts from March 2025 to February
  2026, largest in April 2025.
- **Panel and outcomes (§4.3, Table 1, p. 13).** Monthly panel "from March
  2024 to Feb 2026"; the Table 1 note says "The unit of observation is
  maintainer-month", the text below it says repository-month. All outcomes are
  log(1 + x). Definitions (Table 1): Reviewed Comments, "Number of PR Review
  comments per PR checked" (the cell continues "by maintainer" on the next
  table line); Maintained PRs, "Number of PRs
  reviewed"; Maintained Repos, cumulative unique repositories reviewed; Human
  and Bot PR Count, pull requests reviewed by author type; size measures are
  average additions, files and commits per human or bot pull request. Whether
  Copilot Reviewer's own comments are among the review comments counted is not
  stated.
- **Author type (§4.3, footnotes 3 and 8).** Account type "User" or "Bot" from
  the GitHub API. Contributors' own use of AI is not observed: "We do not
  observe or classify the extent to which individual contributors use AI
  assistance." Most bot pull requests come from rule-based bots: "out of 119
  bot account, 13 accounts can be classified as agent bot account, which count
  for 1.7% of total PRs."
- **Estimators (§4.4, pp. 13–14; table notes).** Callaway and Sant'Anna
  staggered difference-in-differences with maintainer and month fixed effects
  and standard errors clustered by maintainer; the table notes name the control
  group as "not-yet-treated maintainers", while §4.2 describes never-treated
  controls. Cox proportional hazards models of time from creation to merge
  (unit: days), stratified by repository, with year-month fixed effects and
  standard errors clustered by repository; unmerged pull requests are
  censored and the last month is dropped. The Cox models compare
  Copilot-reviewed with non-Copilot-reviewed pull requests; they are not a
  difference-in-differences.
- **Robustness (§7.1 and footnote 6).** A continuous-treatment estimator (de
  Chaisemartin et al.) using the monthly share of a maintainer's reviewed pull
  requests also reviewed by Copilot (Table 7). Footnote 6 reports two
  exclusions of repository owners' activity with results "qualitatively
  similar"; no numbers are shown.
- **Not measured.** Time or effort spent reviewing; contributors' AI use;
  whether review was correct, defects found or escaped, or later
  understanding; the content of Copilot Reviewer's comments; closed or
  rejected pull requests as an outcome (§4.3: "we only look at the successful
  code development: the merged PRs", although the Cox models censor unmerged
  pull requests); cost of the tool.

## Directly observed findings

- **More pull requests reviewed and more review comments per pull request per
  maintainer after adoption (receiving-side counts).** Locator: §5, pp. 14–15,
  Table 2. Quote: "more comments per PR and 10% more PRs after treatment"
  (preceded by "maintainers review approximately 14%", with a footnote marker
  between), and the number of repositories "under their stewardship slightly
  decreases." Table 2 (log outcomes, 62,184
  maintainer-months, standard errors clustered by maintainer): Reviewed
  Comments 0.131 (0.039), p < 0.01; Maintained PRs 0.099 (0.036), p < 0.01;
  Maintained Repositories −0.006 (0.003), p < 0.05. Footnote 9 gives
  (e^0.131 − 1) × 100 = 14%. These are counts of pull requests and comments,
  not lines to read or time spent.
- **Both human-authored and bot-authored pull requests reviewed rise on
  average.** Locator: §5, p. 15, Table 3. Table 3: Human-Authored PRs 0.079
  (0.037), p < 0.05; Bot-Authored PRs 0.053 (0.015), p < 0.01; 62,184
  observations. The text gives these as "approximately 8% and 5%" but
  attributes them to Table 7 (quote: "Table 7 further shows that maintainers
  face a higher overall PR maintenance workload following treatment."); Table
  7 prints other values (below). The dependent variable is pull requests
  reviewed per maintainer by author type; the text calls it "submissions".
- **Human-authored pull requests spike in the adoption month and later fall below the
  comparison; bot-authored pull requests stay higher.** Locator: §5, p. 15, Figure 5 (p.
  16; the text calls it "Figures 4a and 4b"). Quotes: human PRs "eventually falls below
  that of the control group", and "bot-initiated PRs exhibit a steady and sustained
  increase over time." Read off the rendered Figure 5a (approximate; what the bars show
  is not stated): leads from −12 to −2 lie between about −0.01 and +0.06, with bars that
  mostly include zero; lead −1 is about +0.07 with a bar that appears to exclude zero;
  month 0 is about +0.32, month 1 about +0.18, months 2 to 4 about +0.10 to +0.12,
  months 5 and 6 about +0.04 and +0.03, months 7 to 9 about −0.02, −0.05 and −0.10 with
  bars including zero, month 10 about −0.17 with a bar reaching about zero, and month 11
  about −0.40 (bar about −0.64 to −0.15). Figure 5b (bot): leads between about −0.02 and
  +0.03; months 0 to 11 between about +0.03 and +0.11; the bars of months 4, 5 and 7
  include zero, the other nine do not. In Figure 5a the bars of months 0 to 4 exclude
  zero above it and the bar of month 11 excludes it below. Because first adoption is
  March 2025 and the panel ends February 2026, months 10 and 11 can come only from the
  earliest cohorts.
- **Human pull requests get smaller; bot pull requests get larger in
  additions.** Locator: §5, pp. 15–16, Table 4. Quote: "Table 4 shows that
  human-initiated PRs decrease in size." Text: "code additions −14.1%, modified
  files −33.8% and submitted commits −15.9%". Table 4: human additions −0.152
  (0.061), p < 0.05; files −0.413 (0.145), p < 0.01; commits −0.173 (0.066),
  p < 0.01. Bot additions 0.037 (0.015), p < 0.05; bot files 0.071 (0.044) and
  bot commits 0.020 (0.021), not significant. The text says of bots "All three
  measures have positive coefficients, with average code additions increasing
  significantly by 3.8%."
- **Copilot-reviewed human pull requests merge sooner; Copilot-reviewed bot pull
  requests later (elapsed time, not effort).** Locator: §5, p. 17, Table 5. Table 5
  (643,272 pull requests, 500,419 merges, concordance 0.541; baseline: pull requests not
  reviewed by Copilot): Copilot Reviewed × Human PR 0.041 (0.011), hazard ratio 1.042, p
  < .01; Copilot Reviewed × Bot PR −0.242 (0.078), hazard ratio 0.785, p < .05. Quote:
  "corresponding to an approximately 4.2% increase in the instantaneous probability of
  merge". Quote: "implying a 21.5% reduction in the likelihood of merge". The Figure 6
  Kaplan–Meier curves (p. 17; restricted to the treated period) lie close together in
  the first part of the axis, where the curve of Copilot-reviewed bot pull requests is
  above the other two, and separate later; read off the figure (approximate), the share
  not yet merged at the right end is about 0.14 for Copilot-reviewed human, 0.24 for not
  Copilot-reviewed and 0.30 for Copilot-reviewed bot pull requests. The note says the
  axis is log10(hours + 1), but the axis runs to about 9, which would exceed the panel's
  length on a log10 scale; the scale cannot be confirmed from the figure. No test of
  proportional hazards is reported.
- **The merge-speed advantage of Copilot review shrinks as pull requests get
  larger; larger pull requests merge more slowly.** Locator: §6.1, pp. 18–19,
  Table 6 (full sample, 643,272 pull requests). Copilot reviewed 0.146
  (0.012), hazard ratio 1.157; additions (log, mean-centred) −0.100 (0.001),
  hazard ratio 0.904; Copilot reviewed × log additions −0.030 (0.005), hazard
  ratio 0.971, marked p < 0.01. Quote: "its speed advantage becomes weaker as
  the amount of submitted code increases". The text gives "HR = 0.971, p =
  0.005" and "doubling additions reduces Copilot’s relative hazard advantage by
  approximately 2.0%". The authors call this "a mechanism-relevant moderation
  test" and not mediation. The table lists "Project FE" where the text
  describes repository-stratified hazards.
- **The continuous-treatment check prints larger coefficients with inconsistent marks.**
  Locator: §7.1, p. 20, Table 7 (31,092 observations, half of the 62,184 of the main
  panel, which the paper does not explain). Human-Authored PRs 0.216 (0.234), marked p <
  0.01; Bot-Authored PRs 0.233 (0.102), marked p < 0.01. Quote: "the results remain
  consistent under the on and off switching identification". The first standard error is
  larger than its coefficient (see Derived calculations).

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-03.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| What Copilot Reviewer posts on a pull request | The screenshots show Copilot posting a "Pull Request Overview" (prose summary with bullets), a "Reviewed Changes" table of File and Description, "Copilot reviewed 3 out of 3 changed files and generated 1 comment", "Files not reviewed (1)" and "Comments suppressed due to low confidence (1)". The second screenshot is an open PR with "At least 1 approving review is required" | p. 10, Figure 2a and 2b |
| Share of pull requests that Copilot Reviewer covers | "Not every PR in the tratement repo is reviewed by Copilot Reviewer." The section names "limited usage, where only a small portion of PRs are review by Copilot Reviewer" and "on-and-off switching". No share or count is printed. | §7.1, p. 19 |
| Pull requests over time, switching estimator | Under the switching estimator, "there is an respond spike by human-initiated PRs in the first month but dissipates quickly, falling below that of the control group; bot-initiated PRs exhibit a steady and sustained increase over time". No figure or coefficient is shown, and Table 7 prints only positive averages (0.216, 0.233) | §7.1, pp. 19 to 20 |
| A maintainer's comment on a pull request that grew | An illustration, not a measurement: a maintainer's comment "after a very long PR review back and forth between a human author and Copilot Reviewer that led to an expansion of the PR's scope", asking for smaller PRs because it "currently does multiple unrelated things" | §8.2, p. 21, footnote 10 |
| Who asks for the Copilot review | Treatment is assigned once "Copilot Reviewer" appears "in a maintainer's PR review process"; who requested it is not used. Figure 2b is labelled "A contributor requested an instant Copilot review"; in both screenshots of Figure 2 the person who asks is not the author of the pull request, and in Figure 2b that person also approves the change. The tool gives feedback "prior to or alongside human review". §8.2 describes a human author going back and forth with it. | §4.2, p. 11; Figure 2b and p. 10; p. 21 |
| Consistency of Table 1 | Table 1: Additions [Bot] mean 2.182 (log), max 14.781; Bot PR Count mean 0.084 (log(1+x)). If months with no bot PR are zero, at most 0.084 / ln 2 = 12% of months are non-zero, so the additions mean cannot exceed about 1.79. Additions [Human] mean 4.478 with SD 0.375 and min 0 also does not fit a count series with SD above its mean. These are repository computations. | p. 13, Table 1 |
| Pull requests by month since adoption: which intervals exclude zero | Human series: the bars for months 0 to 4 exclude zero above it (about +0.32, +0.18, +0.10, +0.11, +0.11) and the bar for month 11 excludes it below (about −0.40); months 5 to 10 include or reach zero. Bot series: the bars for months 0 to 3, 6 and 8 to 11 exclude zero; only 4, 5 and 7 include it. | p. 16, Figure 5 |
| Time to merge, curves of Figure 6 | The Copilot-reviewed bot curve lies above the other two (slower merging) from near the start, by roughly 0.05 to 0.08 between about 1 and 2.5 log-hours; its wide band only touches the other curve there. | p. 17, Figure 6 |
| Number of observations in Table 7 | Table 7 has 31,092 observations, exactly half of 62,184. The paper does not explain this. | p. 20, Table 7 |

## Derived calculations

Recomputed by script (repository computations from the paper's printed
values).

- Relative effects, e^b − 1: Table 2, 0.131 → 14.0%, 0.099 → 10.4%, −0.006 →
  −0.6%; Table 3, 0.079 → 8.2%, 0.053 → 5.4%; Table 4, −0.152 → −14.1%,
  −0.413 → −33.8%, −0.173 → −15.9%, 0.037 → 3.8%, 0.071 → 7.4%, 0.020 →
  2.0%; Table 7, 0.216 → 24.1%, 0.233 → 26.2%. The text's percentages match
  Tables 2 to 4.
- Approximate 95% intervals from the printed standard errors (b ± 1.96 SE,
  then e^x − 1): pull requests reviewed per maintainer 2.9% to 18.5%; review
  comments per pull request 5.6% to 23.1%; human-authored pull requests
  reviewed 0.7% to 16.4%; bot-authored 2.4% to 8.6%; human additions per pull
  request −23.8% to −3.2%.
- Panel size: 689 + 1,902 = 2,591 maintainers; 2,591 × 24 months (March 2024
  to February 2026) = 62,184, the printed number of observations, so the panel
  is balanced at the maintainer level. The Table 1 mean of the treatment dummy,
  0.089, corresponds to about 5,534 treated maintainer-months. Figure 4's bars
  (read approximately) sum to about 714, in units of repositories, against 689
  treated maintainers.
- Significance marks against standard errors: Table 7 human 0.216 / 0.234 =
  0.92 (about p = 0.36, two-sided), marked p < 0.01; Table 7 bot 0.233 / 0.102
  = 2.28 (about p = 0.02), marked p < 0.01; Table 5 bot 0.242 / 0.078 = 3.10
  (about p = 0.002), marked only p < .05; Table 6 interaction 0.030 / 0.005 =
  6.0 (p far below 0.001), where the text gives p = 0.005. The marks and the
  standard errors cannot all be right as printed.
- Content per maintainer is not computed in the paper. Adding the log coefficients for
  human pull requests reviewed (0.079) and human additions per pull request (−0.152)
  gives −0.073, which would point to slightly fewer human-added lines per
  maintainer-month; this is indicative only, because both outcomes are log(1 + x) of
  different quantities (a count, and an average; the paper adds one before the logarithm
  "to address zeros" and does not say how months without such pull requests enter),
  estimated separately, with no joint uncertainty. For bot pull requests the same sum is
  0.053 + 0.037 = 0.090, with the same caveats.

## Source-author interpretation

Abstract (verbatim): "Our findings suggest that while AI reviewers increase
review efficiency, they aggravate the maintenance burden by encouraging more
code contributions via humans and bots."

- They read the human pattern as an initial enthusiasm that fades (pp. 15–16:
  "Hypothesis 1 holds in the short run and Hypothesis 2a holds in the long
  run") and the bot pattern as delegation to automated accounts (p. 21:
  "we observe more PRs being delegated to automated agents"). Contributors'
  AI use and delegation are not observed, and most bot pull requests come from
  rule-based bots (footnote 3).
- They read merge timing as a proxy for quality (p. 18): "a lower bot PR merge
  rate indicates lower average quality or greater mismatch with project
  requirements."
- §8.1 (p. 20) states "While AI code reviewers reduce the cognitive burden on
  repository maintainers", "ultimately leading to higher rates of PR failure"
  and "The GenAI reviewer is resolving the workflow bottleneck problem
  of lacking repo maintainers." Cognitive burden, failure rates and a
  maintainer shortage are not measured in the paper.
- §8.2 (pp. 21–22): collaboration efficiency remains "constrained by human
  cognitive limits" (a page break falls after "remains"), and "the ability to keep code contributions at a scale
  that is manageable for human reviewers may represent an important dimension
  of collaborative efficiency". They state "Our analysis shows that smaller
  human-initiated PRs are more likely to be merged"; the size interaction they
  report (Table 6) is estimated on all pull requests, not human ones only, and
  concerns time to merge. §6.1 calls the size result "consistent with the H3b",
  which concerns bot pull requests.
- §8.1 (p. 20): "this study represents the first empirical investigation of
  GenAI code review activities."

## Repository interpretation

Repository inference, not a finding of the source.

The study's exposure is an AI tool on the receiving side of the code-review handoff,
adopted by maintainers, not AI assistance upstream. The paper does not use who asked for
each review. In both of its screenshots (Figure 2, p. 10) it is someone other than the
author of the pull request; §8.2 (p. 21) mentions one author's long exchange with the
tool. After adoption, maintainers review about 10% more pull requests per month
(interval about 3% to 19%) and see about 14% more review comments per pull request,
while human pull requests are smaller on every size measure and bot pull requests carry
slightly more additions. Counts of pull requests reviewed (a throughput count, not
arrivals) and of comments per pull request per maintainer therefore rise, but content
per receiver is not computed, and for human pull requests the size fall is larger than
the count rise. The comment measure may include the AI reviewer's own comments; if it
does, part of its rise is mechanical.

Two things move in opposite directions and both are kept here. On elapsed time
to merge, human pull requests reviewed by Copilot merge sooner (hazard ratio
1.042) and bot pull requests later (0.785); the advantage of Copilot review
shrinks with pull-request size. On receiving-side counts, the tool is followed
by more pull requests and comments per maintainer, not fewer. Neither tells us
how long maintainers actually spent checking, how deeply they checked, or
whether defects or understanding changed. Hazard ratios mix how soon and
whether a pull request merges, and the PR-level comparison is between pull
requests that someone chose to send to Copilot and pull requests that were not,
within repositories, without controls for pull-request characteristics in
Table 5.

The human series is large in the adoption month (about +0.32 in logs) with a
positive lead at month −1, then falls; only the last one or two lags, which
rest on the earliest cohorts, lie clearly below zero. A burst of activity that
leads maintainers to request Copilot review would produce the same spike, so
the timing of adoption is a live alternative to a response to the tool. The
paper reports no formal pre-trend test and no estimates with the owner
exclusions of footnote 6.

## HUM-3: relationship of this source to the card's parts and rivals

Directions are `Supports`, `Weakens`, `Cannot distinguish` or `Not
applicable`; "direct" means the source measures the card's own exposure and
outcome, "indirect" a neighbour of them. These are intake judgments for the
later matrix update; they are not matrix rows, strengths or verdicts.

**Part 1 — premise (volume per receiver under upstream AI use).** `Cannot
distinguish`, indirect. The source has a receiving-side count, pull requests
reviewed per maintainer, +0.099 (0.036) (Table 2), and human and bot pull
requests reviewed per maintainer both rise (Table 3). But the exposure is an
AI tool given to the receiver, not measured AI use upstream (footnote 8:
contributors' AI use is not observed; footnote 3: agent bots are 1.7% of
pull requests), so the comparison is not the one the card specifies. Content
per receiver is not computed, and human pull requests became smaller
(additions −14.1%, files −33.8%, commits −15.9%; Table 4), which is the card's
own weakening pattern ("changes get smaller"); bot pull requests became
slightly larger in additions (+3.8%). The direction of content per maintainer
is therefore not established by the source.

**Part 2 — mechanism and consequences.** `Cannot distinguish`, indirect.
No comprehension rate, active checking time, depth of checking, later
understanding or detection is measured. Of the four responses, handing checking
to automation is the study's treatment, not an observed response to measured
volume; "waits longer" is observed only as elapsed time to merge, which moves
in both directions (human pull requests sooner, hazard ratio 1.042; bot later,
0.785; Table 5). Review comments per pull request rise by about 14% (Table 2),
which would point against "checks less deeply" if the comments are human, but
the definition does not say whether Copilot's comments are counted.

- Prediction 1 (responses scale with content, not count): not tested. Table 6
  relates pull-request size to elapsed time to merge per pull request
  (hazard ratio 0.904 per log unit of additions), and the size by Copilot
  interaction (0.971); it does not compare content and count per receiver at
  equal count, and per-change size is not volume per receiver. `Cannot
  distinguish`, indirect.
- Prediction 2 (active checking time per unit of content falls with size,
  with later loss): active time and later loss are not measured; the slower
  merging of larger pull requests is elapsed time. `Cannot distinguish`,
  indirect.
- Prediction 3 (self-check without a handoff): `Not applicable`; the study
  concerns review by maintainers.
- Prediction 4 (stronger where machine checking is thinner): machine checking
  (tests, types, CI) is not measured or varied. `Not applicable`.

**Part 3 — remedy (verifiable compression).**

- Remedy 4, AI tools for the receiving role: `Cannot distinguish`, indirect.
  This is the intervention studied, so the source is the nearest registered
  test of this remedy; but the comparator is maintainers without the tool, not
  the unchanged AI-assisted workflow, and intake time (active), later
  understanding, detection and ownership are not measured. In one direction,
  Copilot-reviewed human pull requests merge sooner (1.042; 1.157 for an
  average-sized pull request in the full sample, Table 6). In the other,
  Copilot-reviewed bot pull requests merge later (0.785), the advantage
  shrinks with size (0.971), and maintainers review more pull requests (+10%)
  and see more comments per pull request (+14%) after adoption, which is more
  receiving-side work by these counts, not less (pull requests reviewed is a
  throughput count, not arrivals; a rise can also reflect more review capacity,
  as ALT-1 allows). The card's named risk for this remedy
  (automation replacing human coverage) is not observed either way: the human
  maintainer still decides merges, and the share of content covered by human
  review is not measured.
- Remedy 1, smaller batches: `Cannot distinguish`, indirect. Larger pull
  requests merge more slowly (Table 6) and human pull requests became smaller
  after adoption (Table 4), but batch size was not an intervention, and only
  elapsed time is measured.
- Remedy 2, automated tests or checks before handoff: `Not applicable`
  (not measured).
- Remedy 3, AI-written summary: `Not applicable` as a separate test. The paper
  says the maintainer can judge "based on a short report generated by Copilot
  Reviewer" (p. 2), but the report is not separated from the rest of the tool
  and what maintainers read is not measured.
- Remedy 5, verification returned to the author: `Not applicable` (not
  measured; Copilot's feedback reaches contributors, but its effect on who
  checks is not observed).

**Rivals.**

- ALT-1 (adequate capability or working substitute): `Cannot distinguish`,
  indirect. Human pull requests merge sooner while maintainers review more of
  them, which fits volume absorbed by spare capacity or by the tool as a
  substitute, and fits equally shallower checking. Capacity, active time and
  quality of review are not measured; the merge-time proxy for quality is the
  authors' reading.
- ALT-2 (transitional adaptation): `Cannot distinguish`, indirect. The human
  series rises and then falls (Figure 5a) and the bot series stays up
  (Figure 5b); that is a change in the inflow of contributions, not an
  observed recovery from a mismatch, and the late lags rest on the earliest
  cohorts. No defined adaptation period is stated.
- ALT-3 (task mix, scope or counting): `Cannot distinguish`, indirect. The
  count of pull requests per maintainer rises while human pull requests get
  smaller, so a rise in counts can come from splitting work rather than more
  content; the bot share of counts also rises. This is the counting problem
  ALT-3 names, but without content per receiver the source shows neither that
  counting explains the rise nor that it does not.
- ALT-5 (selection or concurrent changes): `Cannot distinguish`, indirect.
  Adoption is chosen; the staggered design with not-yet-treated controls and
  plotted leads addresses some of this, and most leads are near zero. But
  the human lead at month −1 is positive with a bar that appears to exclude
  zero, the adoption-month spike fits adoption timed to a burst of activity,
  repositories had to be active in February 2026 (a condition after
  treatment), the Cox comparison has no control for which pull requests were
  sent to Copilot, and the authors note that other automation tools are hard
  to separate (p. 22). No pre-trend test or owner-exclusion estimates are
  shown.
- ALT-6b (insufficient incremental value of the remedy): `Cannot distinguish`,
  indirect. The source has benefits (sooner merging of human pull requests)
  and costs (later merging of bot pull requests, more pull requests and
  comments per maintainer) on proxies; setup, subscription, active effort and
  later outcomes are not counted, so incremental value cannot be judged.

**Source hypothesis comparison.** For the code-review handoff, HUM-3's remedy
part predicts that an AI tool for the receiver cuts intake time without loss
of later understanding or detection; ALT-6b predicts too little added value
for the cost; ALT-1 predicts adequate absorption. The source observes sooner
merging for human pull requests and later merging for bot pull requests, with
more pull requests and comments per maintainer after adoption, all on elapsed
time and counts. All three accounts accommodate this pattern, and selection of
adopters (ALT-5) predicts the adoption-month spike as well. The source cannot
distinguish among them because active intake time, depth of checking and
later outcomes are missing. It is the nearest registered study of remedy 4,
and it adds the observation that adoption of the receiving-side tool coincides
with more receiving-side counts, not fewer.

## Source strength

- Source kind: study (preprint; presentations listed, peer review not
  established).
- Design (studies), per named result: maintainer-level counts and sizes
  (Tables 2 to 4, 7): quasi-experimental (staggered difference-in-differences
  with self-selected adoption). Time to merge (Tables 5 and 6, Figure 6):
  observational with controls (Cox models stratified by repository with month
  effects, comparing pull requests reviewed and not reviewed by Copilot).
- Selection: Major concern. Adoption is not assigned; a maintainer counts as treated
  once the tool appears in their review process (§4.2, p. 11); the sample requires
  repositories active in February 2026, after treatment (§4.1, p. 11); the funnel from
  3,937 repositories to the 689 treated and 1,902 control maintainers, and how
  maintainers are identified, is not stated; which pull requests are sent to Copilot is
  not addressed in the PR-level models.
- Confounding, per named result: counts and sizes: Major concern. Leads are
  plotted (Figure 5) and mostly near zero, but the human lead at −1 is
  positive, no pre-trend test is reported, the control group is described as
  never-treated (§4.2) and as not-yet-treated (table notes), concurrent
  automation and agent tools are not handled (authors, p. 22), and the
  owner-exclusion checks are not shown (footnote 6). Time to merge: Major
  concern. A within-repository comparison of Copilot-reviewed and other pull
  requests, with no pull-request controls in Table 5 and the per-PR choice to
  request Copilot review unaddressed.
- Measurement validity: Major concern. "Workload" is a count of pull requests
  reviewed and of review comments per pull request (Table 1), not time or
  effort; whether Copilot's own comments are counted is not stated; time to
  merge is elapsed time and a hazard that mixes speed and merging; "bot" is
  mostly rule-based (footnote 3) and contributors' AI use is not observed
  (footnote 8); the unit of observation is stated as maintainer-month and as
  repository-month (p. 13); the Figure 6 axis does not match its stated
  scale.
- Precision and reported uncertainty, per named result: counts and sizes:
  Minor concern. Standard errors are reported for every estimate; Table 7's
  marks do not match its standard errors; what the Figure 5 bars show is not
  stated. Time to merge: Minor concern. Standard errors are reported; the
  Table 5 bot mark and the Table 6 p-value in the text do not match the
  standard errors; concordance is 0.541; no proportional-hazards check.
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: no funding, acknowledgement or conflict statement was found in
  the title page, the end of §8 or the footnotes of the v1 PDF (read
  2026-12-21). The authors are listed at Tilburg University. The tool studied
  is GitHub Copilot Reviewer, sold by GitHub; no link to GitHub or another
  vendor is visible in the affiliations, the data source (public GitHub API,
  §4.2) or any acknowledged support, so the rubric's major-concern condition
  is not met. Product and judgment: the product studied is GitHub's; no
  author, funder or data provider with a visible link to a seller of AI review
  tools; `Minor concern` for the missing statement. Facts for the E3 cap: the
  study is not run by a vendor and does not use a vendor's customer or user
  records beyond public GitHub API data; on these facts the cap's condition
  does not appear to be met.
- Transparency of data, method or code: Major concern. Data and code
  availability are not stated; the repository list is not given; the method
  is described in outline, but maintainer identification and the comment
  measure are not defined precisely, and the robustness results of footnote 6
  are not shown.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): counts and sizes,
  quasi-experimental, four major concerns (selection, confounding,
  measurement validity, transparency); time to merge, observational with
  controls, four major concerns (selection, confounding, measurement validity,
  transparency).

## What the source does not establish

That maintainers spent more or less time or effort reviewing; that the volume
of content (lines) each maintainer must read rose; that AI-assisted production
upstream raised the load, since contributors' AI use is not observed; that
Copilot Reviewer reduced "cognitive burden", raised "PR failure" or resolved a
shortage of maintainers, which the discussion states and the paper does not
measure; that review quality, detected defects, escaped defects or
contributors' and maintainers' understanding changed; that faster merging is
better review; that the late fall in human pull requests is a lasting effect,
given that it rests on the earliest cohorts; effects of AI coding agents,
which are 1.7% of pull requests; anything about closed-source or non-Python
settings.

## Limitations, conflicts and external validity

Authors (§8.3, p. 22): "Automation tools have long been integrated into
software development workflows on GitHub, making it difficult to isolate the
distinct effects of GenAI." "our study focuses primarily on open-source
coding." On the size proxies: "we acknowledge that they may not capture all
dimensions of PR quality."

Internal inconsistencies in this version: the 8% and 5% are attributed in the
text to Table 7 but come from Table 3; the lead-lag figure is called Figures
4a and 4b in the text and is Figure 5; the bot survival result is said to be
"shown in Figure 5" and is in Figure 6; the control group is never-treated in
§4.2 and not-yet-treated in the table notes; the unit is maintainer-month in
Table 1 and repository-month in the text; Figure 4 counts repositories where
the text speaks of maintainers; significance marks in Tables 5 and 7 and the
p-value in §6.1 do not match their standard errors; Table 1 prints the same
standard deviation (1.068) for human and bot pull-request counts; §6.1 links
its size result to H3b; "approximately 974,654 PRs" (p. 11) against 643,272 in
the Cox models, not reconciled. No funding statement, no conflict statement,
no data availability statement.

External validity: public Python repositories with at least 100 stars,
started from July 2022 to February 2024 and still active in February 2026;
maintainers who chose to use Copilot Reviewer from March 2025; a follow-up of
at most eleven months after adoption; a tool in its first year; mostly
rule-based bots.

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (premise, mechanism and remedy), each `Cannot distinguish`
  when added, and a sentence in the card's matrix update. State on 2026-12-28,
  after every row was labelled again and the remedy part was divided (#236):
  premise: `Not informative` (`no-exposure`) / `Weak`; mechanism:
  `Not informative` (`no-exposure`) / `Weak`; remedy, AI tools for the receiving
  role: `Weakens` / `Weak`; occurrence part (pull requests per available
  reviewer; one firm): `Not informative` (`no-exposure`) / `Weak`. The matrices
  hold the current labels; the judgments on this card elsewhere in this brief
  are those made at intake and are not changed here. The register is a
  non-resetting `Current use` path.
- `REFERENCES.md`: bibliography entry added in #177 intake batch 1 (by the
  calling session). No report, README, map, protocol or attribution use.

## Repository integration audit

- Source ID and exact version: P-2026-31, arXiv 2611.22793v1 (17 November
  2026), read 2026-12-21.
- Search on 2026-12-21 for "2611.22793", "Copilot Reviewer", "Medappa",
  "Alleviate or Aggravate" and "P-2026-31" across the working tree at base
  `80db487`: no use in `report/`, `README.md`, `protocols/`, `REFERENCES.md`
  or `evidence/`; the #177 search records under `governance/reviews/` mention
  the candidate. The same authors' P-2025-03 is registered and cited
  separately.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #177 intake batch 1 source-reviewer (Claude Opus 5.5,
  `claude-opus-5-5`).
- Independent reviewer: a different model in a clean session without
  the author's notes, opening the original.
- Review 1 (Claude Sonnet 5.5, `claude-sonnet-5-5`, head `0a29fb6`):
  **Corrections required**; [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-1-part-a.md).
  Its findings are applied in this text, except those that the batch 1
  implementation record lists as not changed; where a fix was applied with a
  difference, the batch 1 implementation record says so.
- Review 2 (Claude Sonnet 5.5, head `101505d`): **Confirmed** for this source;
  [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-2-part-a.md).
- Review 3 (short check, Claude Sonnet 5.6, `claude-sonnet-5-6`, head
  `b707a3e`): **Confirmed**;
  [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-3.md).
  Its wording observation on this brief (N4) was not applied at intake; it is
  applied in the #177 final verification change, so that sentence differs from
  the text review 3 confirmed.
- Final verification (2026-12-25): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
