+++
source_ids = ["P-2026-37"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Collante et al.: elapsed merge and review-phase times of GitHub pull requests with and without GPT assistance in the review conversation (collected May 2024)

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

- Version check on 2026-12-25: arXiv 2508.11034 lists v1 and v2; v2 is current and is the version read.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-21, #177 AC-6, intake batch 2

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate H08, routed "Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
`Verified` is not proposed. The front-matter value `independent_review = "Corrections required"` was the pre-review placeholder used in these intakes. Independent review 1 (2026-12-21) returned `Corrections required`; its findings are applied in this text (see *Independent review*). Independent review 2 (2026-12-21) returned `Corrections required` for this state wording. Independent review 3 (2026-12-22, head `ba3efd1`), a check of those corrections, returned `Confirmed`; that is the recorded outcome. It does not set `Verified`.

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are the paper's printed page numbers, which equal the PDF pages.

## Citation, version and access

Antonio Collante, Samuel Abedu, SayedHassan Khatoonabadi (Concordia
University), Ahmad Abdellatif (University of Calgary), Ebube Alor and Emad
Shihab (Concordia University), in the PDF's author order. *The Impact of Large
Language Models (LLMs) on Code Review Process*.
[arXiv:2508.11034v2](https://arxiv.org/abs/2508.11034v2), 13 November 2025; v1
is dated 14 August 2025. Subjects cs.SE, cs.AI and cs.LG. The abstract page
shows no comment, journal reference or publisher DOI (only arXiv's own DOI), and the PDF names no venue.
Preprint; not peer reviewed as far as the PDF and the abstract page show. One
web search on 2026-12-21 for the title and authors returned only arXiv copies.

**P-2026-37; primary empirical research; observational comparison of
GPT-assisted pull requests with similar GPT-non-assisted ones on public GitHub,
with a hand-labelled sample of what GPT was asked to do.** Read on 2026-12-21:
the abstract page (https://arxiv.org/abs/2508.11034) and the v2 PDF
(https://arxiv.org/pdf/2508.11034v2; 29 pages; SHA-256
`530fa8cda9e2b07ed0e7c8f0d57fa1c3035123d959c123adc8721a4844b2a556`), fetched
with `curl -sL` and converted with `pdftotext -layout` (text SHA-256
`20e9e6ed7c6375978912b4442e147fe1f92e6663d680781beb0fc33543146b91`). Read in
full: every page, including Tables 1 to 4 and A.5 to A.7 and the reference
list. Figures 1, 2 and 3 (pages 7, 12 and 16) were rendered and read. The
replication repository named in the paper
(https://github.com/acollant/GPT-Assistance-PR) could not be opened from this
session (HTTP 403), so its content is unchecked.

Version note. The v1 PDF (31 pages) was opened only to compare the abstract,
the study-setup thresholds and sections 4.1 and 4.2. The regression table and
the phase medians are the same. In v1 the abstract, the RQ2 answer box and the
conclusion give the review-phase reduction as 33%, although its own phase
table has the same medians of 1 and 3 hours; v2 gives 66.7%. The abstract on
the arXiv listing page still carries the v1 figures (33%, 87%, "more than
60%"). Use 66.7% with the medians, not 33%.

Dependence notes. Emad Shihab is also an author of P-2026-24 and P-2026-25
(agent-authored code survival), which use different data. The paper cites
P-2024-03 (Cihan et al., [27]) as a study in which an automated review tool "led
to longer PR closure times", the opposite direction to its own result; no data
are shared. It also cites Xiao et al. ([14], HUM-3 candidates H11 and F08) and
Vijayvergiya et al. ([23], candidate H52). These are citations only.

## Research question, design and population

Questions (§1, page 3): "RQ1: Does GPT-assistance during the PR process reduce
the resolution time?"; "RQ2: How does GPT assistance impact various phases of
the PR process?"; "RQ3: Why do contributors and reviewers use GPT during the PR
process?"

- **Search and filters (§3.1, pages 8 to 9).** GitHub REST API search for
  "GPT" in project name, pull-request (PR) title, body and comments, and file
  names: 81,234 PRs. Filters: at least 10 stars, "at least two contributors are
  involved in the review process, to exclude self-reviewed PRs", and more than
  one event. Quote: "a total of 25,473 pull requests were collected from 9,254
  repositories on May 9, 2024." Figure 1 (page 7) prints the star filter as 2
  or more and the event filter as 1 or more, against 10 stars and more than one
  event in the text; v1's figure had 10 stars. The period in which the PRs were
  opened is not stated.
- **Exposure (§1, pages 2 to 3; §3, page 8).** PRs in which developers "actively
  engage with GPT in conversational exchanges to seek recommendations",
  clarifications or solutions related to code review tasks. It covers
  contributors and reviewers; results are not split by who used GPT. The study
  says it excludes "PRs generated automatically by GPT", but its first example
  is one in which "approximately 99% of the code was generated by GPT-4" (page
  3). GPT versions are not reported.
- **Comparator (§1, page 3; §3.2, page 9).** PRs "where developers either do not
  use GPT at all or use it strictly for implementation tasks (i.e., making an
  API call to a GPT model)". They come from the same keyword search, so they are
  PRs that mention GPT somewhere, "as GPT was often integrated into the
  software"; they are not a sample of ordinary PRs. GPT use that nobody wrote
  down counts as non-assisted.
- **Labelling (§3.2, pages 9 to 11; Table A.6, page 29).** Four pattern rules
  built on 450 PRs and refined over three rounds "until we obtained an accuracy
  of 95%" on those same 450 PRs; one author then reviewed the labels of the full
  set for true positives. Relevance labels: "disagreements occurred in 4% of the
  cases", with Krippendorff's α = 0.77 (§3.2.1, page 9). Section 6.1 (page 21)
  refers to Cohen's Kappa instead and gives no value.
- **Groups.** 1,600 GPT-assisted PRs, "54 remain open, 179 have been closed
  without merging, and 1,367 have been successfully merged" (§3.2.3, page 11),
  and 23,873 non-assisted (Figure 1, page 7). Each assisted PR is paired with
  the non-assisted PR at the smallest Manhattan distance on number of commits,
  PR size, changed files and project age (§3.3.1, page 11), giving 1,600 (Figure
  1). Balance after matching, distance limits and reuse of controls are not
  stated.
- **RQ1 (§4.1, pages 13 to 14).** Merged PRs only: 1,367 assisted; the number of
  merged non-assisted PRs is not stated. Linear regression of log1p(hours to
  merge) on GPT assistance, commits, PR size (added plus deleted lines), changed
  files and project age. No repository effect, author or reviewer variable or
  clustering of errors is described, and no R² is printed although the method
  mentions it.
- **RQ2 phases (§3.3.2, pages 11 to 12; Figure 2).** All are elapsed times
  between events. *At Review* runs from submission to the first response by
  someone other than the author. The paper calls it comparable to time to first
  response, "a proportion of the time needed to accomplish the first iteration
  of the code review". *At Waiting before Change* runs from the second
  review to the last but one: "spent in iterative exchanges and feedback between
  reviewers and the contributor". *At Change* runs from the last review to
  acceptance. Mann-Whitney U tests compare the groups. Numbers of PRs per phase
  are not stated; PRs without a second review have no waiting phase, and PRs
  whose only participants were the author and bots are excluded (pages 12 to
  13).
- **RQ3 (§4.3, page 18).** Two authors labelled the tasks in "a statistical
  sample of 310 randomly selected PRs" from the 1,600, by consensus, without
  "the formal calculation of inter-rater reliability metrics". The abstract says
  300.
- **Not measured.** Volume of content or PRs per reviewer; reviewer numbers or
  available time; active reviewing time; depth or coverage of review; defects;
  understanding of the change; anything after merge; cost of using GPT.

## Directly observed findings

- **GPT-assisted PRs were merged sooner, in the adjusted model.** Locator: §4.1,
  Table 2, page 15. Coefficient on GPT assistance −0.4921 (standard error 0.0745,
  p = 4.88e−11) in log1p hours, merged PRs. Quote: "GPT-assisted PRs tend to be
  merged more quickly than their non-assisted counterparts." The number of
  observations is not printed.
- **Median time to merge: about 9 against 23 hours.** Locator: §4.1, page 15;
  Figure 3, page 16. Quote: "GPT-assisted PRs have a median merge time of
  approximately 9 hours, compared to 23 hours for non-assisted PRs." Figure 3
  prints 8.9 and 22.7. The authors state the reduction as 61%. The Mann-Whitney
  test announced for this comparison (§4.1, page 13) is not reported, and no
  interval is printed.
- **Shorter time to first response.** Locator: §4.2, Table 3, page 17. Quote:
  "the median time for GPT-assisted PRs was approximately 1 hour, compared to 3
  hours for GPT-non-assisted PRs". The paper gives a 66.7% reduction.
- **Shorter period of back-and-forth before the last review.** Locator: §4.2,
  Table 3, page 17. Quote: "GPT-assisted PRs had a median waiting time of
  approximately 3 hours, while their non-assisted counterparts experienced a
  median of 24 hours." The paper gives an 87.5% reduction. For these two phases
  it says that the reductions "were statistically significant", with p-values
  "well below the conventional significance threshold (α = 0.05)"; no p-value, test
  statistic, interval or group size is printed.
- **No difference detected from last review to acceptance.** Locator: §4.2,
  Table 3 and the RQ2 answer box, page 17. Median 1 hour in both groups. Quote:
  "no significant differences are observed in the change phase." This is not a
  finding of equivalence. The text also reports no significant differences at
  submission and after acceptance (page 17), without values; it had excluded both
  phases from analysis (page 12).
- **Longer time to merge with more commits, more changed lines and older
  projects.** Locator: Table 2, page 15. log1p(commits) 0.8052 (0.0715); log1p(PR
  size) 0.1576 (0.0322); log1p(project age in months) 0.3371 (0.0275), each
  p < 0.001. Number of changed files 0.0064 (0.0702), p = 0.927, no difference
  detected. These are control variables, not a test of size.
- **GPT was asked mostly to improve or fix existing code.** Locator: §4.3, Table
  4, page 20. Share of tasks at review, waiting for change and change:
  enhancement 60.26%, 42.31%, 35.90%; bug fix 25.64%, 15.38%, 21.80%;
  documentation 11.54%, 12.82%, 10.26%; implementation 6.41%, 10.26%, 8.97%;
  testing 1.28%, 0.00%, 5.13%; other 12.82%, 17.95%, 28.20%. Labels can overlap.
  Quote on enhancement (page 18): "the rewriting of the code was for minor
  modifications". The abstract's 60%, 26% and 12% are the review-phase column
  only. The non-assisted PRs were not labelled, so task mix is not compared.
- **Some reviewers objected to GPT output.** Locator: §4.3, page 19. Quote: "We
  identified several cases in which reviewers expressed disagreement with the
  solutions generated by GPT." No count is given. One reviewer wrote "I will not
  blindly accept any AI-generated code".
- **Most assisted PRs were merged.** Locator: §3.2.3, page 11; Table A.7, page
  29. 1,367 of 1,600 merged. No merge rate is given for the non-assisted group.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-05.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Pull requests left out of the time analysis | "only pull requests with sequential timestamps were included in the analysis"; also "excluding anomalous data". No counts. | p. 12, 3.3.2; p. 22, 6.1 |
| Accuracy of the rules that detect AI use | Accuracy by rule H1 to H4: Round 1 82, 98, 96, 66%; Round 3 98, 100, 97, 97%. | p. 29, Table A.6 |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-05.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Where the time to merge starts | RQ1 is "the total time required to resolve a PR, from its submission to completion". Figure 2 draws "(6) Resolution" from "First Commit" to "Merge", over "(1) At Submission" (first commit to before pull). The RQ1 approach cites a definition of resolution time as the time to be merged "after review". The variable `time_to_merge` itself is only "the latency of PR in hours". The paper does not say which start the regression and the 8.9 / 22.7 h medians use. | p. 3 (RQ1); p. 12, Figure 2; pp. 13 and 14 |
| Phases without use of ChatGPT | "We did not identify any events that indicate any GPT-assisted activity during the Submission and Waiting after Acceptance phases". Table 3 note: "There is no evidence of GPT assistance being used during the submission or waiting after acceptance phases". "At Submission" is first commit to opening of the pull request. | p. 12, 3.3.2; p. 17, Table 3 note and text |
| What marked a pull request as assisted, first round | Round 1 sample, matches labelled "Assistance" by filter: project name 4, PR title 6, modified files 23, PR body 1; total 34 (with overlaps), against 122 "Non Assistance". This is the first round, before the rules were refined. | p. 29, Table A.5 |

## Derived calculations (repository computations)

Recomputed by script from the paper's numbers.

- Adjusted difference: exp(−0.4921) − 1 = −38.9%, on hours plus one; with ±1.96
  standard errors, −47.2% to −29.3%. The paper quotes only the unadjusted median
  reduction: 1 − 8.9 / 22.7 = 60.8%, and 1 − 9 / 23 = 60.9%. One is a ratio of
  geometric means given the controls, the other a ratio of medians, so the gap
  between 39% and 61% is not by itself a measure of confounding.
- Phases: 1 − 1 / 3 = 66.7% and 1 − 3 / 24 = 87.5%, as printed. In logarithms
  100 × ln(1 / 3) = −109.9, as printed (page 16), and 100 × ln(3 / 24) = −207.9
  against the printed −208.7. The medians are given in whole hours, so the
  percentages are coarse.
- PR size: doubling (lines plus one) goes with 2^0.1576 − 1 = +11.5% in hours
  plus one (interval +6.8% to +16.5%), at equal commits, files and project age.
- Groups: 1,600 + 23,873 = 25,473; 1,600 / 25,473 = 6.3%; 1,367 / 1,600 = 85.4%;
  54 + 179 + 1,367 = 1,600.
- Table 4: all 18 percentages equal whole counts out of 78 (for example 47, 33
  and 28 for enhancement) to within 0.01 point, and the only other denominators
  up to 319 that fit are multiples of 78. They do not fit 310, the stated sample
  size, or 300. The base of the percentages is not stated.
- Figure 3 against Table 2: the boxes run from about 8 to 10 hours and about 20
  to 25 hours (read off the figure, approximate). If there were 1,367 observations in each of two groups, a standard error of 0.0745 would imply a residual standard deviation of about 1.95 in log1p hours, which
  would put the middle half of assisted PRs at roughly 2 to 36 hours. Fewer merged controls would imply a smaller value, but still far wider than the boxes unless there were only a handful. The boxes
  are far too narrow for that, so the figure probably does not show the raw
  spread its caption, "The distribution of merge times", suggests. The paper does
  not explain it.

## Source-author interpretation

Abstract (page 1): "early adoption of GPT as assistant can boost the
effectiveness of the PR process, leading to considerable time savings at various
stages", and the findings "highlight the potential of GPT to accelerate code
reviews, improve code quality, and address persistent bottlenecks". Code quality
is not measured. The RQ1 answer (page 15) says assistance has potential "to
significantly accelerate the pull request review process", and the RQ3 answer
(page 20) says the pattern "contributes to the effectiveness and quality of the
code review process".

The threats section is more cautious. Page 22: "attributing observed reductions
in PR phase durations solely to GPT assistance remains challenging, as other
factors, such as task simplicity or team dynamics, could also influence
outcomes", and it remains to be verified that the reductions come from GPT
"rather than from external factors such as more efficient developers or
inherently simpler tasks". It proposes "matching or propensity score analysis" as
future work, although section 3.3.1 describes a similarity match.

Background cited, not measured here (page 4): of Bacchelli and Bird, that
"understanding the code and comments takes most of the review time". The
discussion (page 21) calls for study of "the risks of user over-reliance on GPT
in code review processes".

## Repository interpretation

The study compares elapsed times, not reviewing effort. Its "review time" is the
wait for a first response and contains no measure of reading. Its result, taken
at face value, is that PRs whose conversation records GPT use moved faster: about
39% less time to merge after adjustment for four covariates, and a shorter wait
for a first response. Nothing says whether the reviewer read less, read faster or
was simply available sooner.

Three features limit what the contrast shows. Assistance is recorded only when
someone writes it into the PR, so the groups differ in who discloses and in what
kind of request is discussed. The comparison PRs also mention GPT, often because
the software itself calls a GPT model, which may be different and harder work.
And assistance can be recorded at any point in a PR's life, while the outcome is
the length of that life; the first response may come before any GPT use, in
which case GPT cannot have shortened it. The paper does not address this last
point.

The study does not say which side used GPT. It is therefore neither a study of
AI-written code arriving at reviewers nor a study of a tool given to reviewers.

## Hypothesis cards this source bears on (HUM-3, #177 AC-6)

Judgments are this brief's, provisional until the independent review and the
matrix update of AC-6; they are not matrix rows, verdicts or strength ratings.

| Card part, prediction or rival | Direction | Why (finding and locator) |
| --- | --- | --- |
| HUM-3 part 1 — premise (volume per receiver) | Not applicable | No volume per reviewer, reviewer count or number of PRs per period is reported. PR size is used to match and adjust (§3.3.1, page 11; Table 2, page 15), and its level in each group is not printed. |
| HUM-3 part 2 — mechanism (four responses) | Cannot distinguish (indirect) | *Waits longer:* the observed direction is the opposite. Assisted PRs had shorter time to merge (−0.4921, standard error 0.0745; medians about 9 against 23 hours, page 15), time to first response (1 against 3 hours) and back-and-forth (3 against 24 hours), with no difference detected from last review to acceptance (1 hour each; Table 3, page 17). This does not weaken the part, because the part's trigger, higher volume per receiver, is not shown, and GPT use is not split between author and reviewer. *Checks less deeply:* not measured. *Hands checking to automation:* GPT is used during review (Table 4, page 20), but no share of human or automated coverage is given. *Displaced work:* not measured. Later understanding and detection: not measured. |
| Prediction 1 (responses scale with content, not count) | Cannot distinguish (indirect) | Larger PRs took longer to merge at equal commits, files and project age (0.1576, standard error 0.0322; Table 2, page 15), while the number of changed files shows no detected difference (0.0064, p = 0.927). This is size per PR, not content per receiver, and time to merge includes the author's revisions, so ordinary service time and revision work predict it as well. |
| Prediction 2 (checking time per unit of content falls with change size) | Not applicable | No active checking time is measured. |
| Prediction 3 (effect also without a handoff) | Not applicable | Self-reviewed PRs are excluded (§3.1.2, page 8). |
| Prediction 4 (stronger where machine checking is thinner) | Not applicable | Machine checking is not recorded. |
| Part 3, remedy 1 (smaller batches) | Not applicable | PR size is a control variable, not an intervention. |
| Part 3, remedy 2 (automated tests or checks before handoff) | Not applicable | Not studied; testing is 0.00% to 5.13% of the labelled tasks (Table 4, page 20). |
| Part 3, remedy 3 (AI-written summary or explanation) | Not applicable | Not isolated. Documentation requests are labelled but have no outcome of their own. |
| Part 3, remedy 4 (AI tools for the receiving role) | Cannot distinguish (indirect) | Shorter elapsed times with GPT in the conversation (Tables 2 and 3) point in the remedy's favour. But use by reviewers is not separated from use by contributors, the comparator is not an unchanged AI-assisted workflow, elapsed time is not intake time, and later understanding, detection and displaced cost are not measured. |
| Part 3, remedy 5 (verification returned to the author) | Not applicable | Not studied. |
| ALT-1 (capability or substitute absorbs the volume) | Cannot distinguish (indirect) | Shorter elapsed times are compatible with GPT supplying part of the work, but no higher volume is shown, no substitute is observed supplying the checking function, and quality and understanding are not measured. |
| ALT-2 (transitional adaptation) | Not applicable | One pooled cross-section; no change over time is reported. |
| ALT-3 (task mix, scope or counting) | Cannot distinguish (indirect) | The labelled assisted requests are mostly enhancements and fixes, with "minor modifications" (§4.3, page 18), and the authors name "task simplicity" as another possible cause (§6.1, page 22). The tasks of the non-assisted PRs are not labelled, so a difference in mix is possible but not observed. |
| ALT-5 (selection, setting or concurrent change) | Cannot distinguish (indirect) | Assistance is self-selected and self-disclosed, and the authors name "more efficient developers" as a possible cause (§6.2, page 22). That is a design limit, recorded under Source strength, not an observation that selection explains the result. The adjusted 39% and the unadjusted 61% are different measures, so their gap does not show an effect shrinking under a better comparison. |
| ALT-6b (remedy adds too little) | Cannot distinguish (indirect) | Shorter elapsed times point against this rival for remedy 4, but no total effort, cost, quality or later outcome is measured, and the comparison is not of a specified remedy. |

**Source hypothesis comparison.** Where more content reaches each reviewer,
HUM-3 part 2 predicts waiting, shallower checking, automation or displaced work;
ALT-1 predicts that capacity or a working substitute absorbs it; ALT-3 and ALT-5
predict that differences between assisted and other PRs reflect the kind of work
or who uses the tool. The source finds shorter elapsed times for PRs that record
GPT use. That runs against a simple reading that AI use makes review wait longer,
and it is retained here as a contrary observation. It does not test HUM-3,
because volume per receiver is not measured, and it does not favour ALT-1, ALT-3
or ALT-5 over one another, because substitution, task mix and selection are not
observed separately. An observation that could tell them apart is waiting and
active checking time per changed line, for comparable PRs, by whether the author
or the reviewer used the tool and by the reviewer's load.

## Source strength

- Source kind: study (arXiv preprint; not peer reviewed as far as the text
  shows).
- Design (studies), a class per named result:
  - adjusted time to merge (Table 2): observational with controls (similarity
    match and regression on four covariates);
  - median time to merge (9 against 23 hours): observational with controls (the
    similarity match only);
  - phase medians (Table 3): observational with controls (the similarity match
    only);
  - GPT task shares (Table 4): descriptive.
- Selection: Major concern. PRs enter the assisted group only when GPT use is
  chosen and written down; the comparison group is drawn from PRs that mention
  GPT for other reasons; RQ1 keeps merged PRs only, and the numbers of merged
  controls and of PRs in each phase are not stated. The star filter differs
  between text (10) and Figure 1 (2).
- Confounding: Major concern for the three time results. Commits, size, files
  and project age are handled; author and reviewer experience, repository, task
  type, urgency and calendar time are not. The number of commits can grow during
  review, so it may itself depend on the outcome. When in the PR's life GPT was
  used is not considered. The authors say "residual confounding may persist"
  (§6.1, page 22). Not applicable to the task shares, which make no comparison.
- Measurement validity: Major concern. Assistance is inferred from text
  patterns, and the 95% accuracy is measured on the 450 PRs used to build the
  rules; undisclosed use counts as non-assisted; use by contributors and
  reviewers is pooled; "review time" is time to first response, not reviewing.
  For the task shares, the base of the percentages is not stated and does not
  match the stated sample.
- Precision and reported uncertainty, a mark per named result:
  - adjusted time to merge: Minor concern (standard error printed, interval
    clearly below zero; but the number of observations is not printed and
    clustering of PRs within repositories is not addressed);
  - median time to merge: Major concern (no interval, test result or group size
    for controls; the spread in Figure 3 is hard to reconcile with Table 2);
  - phase medians: Major concern (described only as significant at 0.05; no
    p-value, test statistic, interval or group size);
  - task shares: Major concern (no measure of uncertainty).
- Conflict of interest: No concern. Funding statement (page 23): "This work was
  supported by the NSERC CREATE grant number 555406, 2021." A separate
  conflict-of-interest statement is not stated: none was found on the title page,
  in sections 1 to 7, in the author contributions, the acknowledgements or the
  appendix of the v2 PDF (read 2026-12-21). Product and judgment: the study
  evaluates GPT models; the authors list Concordia University and the University
  of Calgary, the data are public GitHub PRs, and no link to a vendor of such
  tools is visible.
- Transparency of data, method or code: Minor concern. The paper says "we
  publicly share our scripts and dataset online" with an address (§1, page 4);
  the repository could not be opened in this session, so what it holds is
  unchecked.
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself is
  derived per hypothesis, with fit, beside each matrix row):
  - adjusted time to merge: observational with controls; three (selection,
    confounding, measurement validity);
  - median time to merge: observational with controls; four (selection,
    confounding, measurement validity, precision);
  - phase medians: observational with controls; four (selection, confounding,
    measurement validity, precision);
  - task shares: descriptive; three (selection, measurement validity, precision).

**Facts for the E3 cap.** The rubric caps at `Weak` a study that a vendor runs on
its own customers' or users' data (`governance/hypothesis-evaluation.md`, *Caps
(#181, E3)*). Here all six authors are listed at two universities, the data were
collected through GitHub's public REST API, the stated funder is NSERC, and no
company is named as sponsor or data partner. On these facts the cap does not
apply; the decision is not this brief's.

## What the source does not establish

That GPT use caused the shorter times; that reviewers spent less time or effort,
or checked as well as before; that code quality improved; that the same holds for
AI-written code arriving at review, for GPT use by reviewers alone, or for PRs
where GPT use is not disclosed; that the last phase takes equally long in both
groups; how many changed lines or PRs each reviewer handled; anything about later
understanding, defects or maintenance; or how assisted PRs compare with ordinary
PRs that do not mention GPT.

## Limitations, conflicts and external validity

Authors: keyword identification "may introduce false negatives (when GPT
assistance is used but not explicitly mentioned) and false positives" (§6.1,
page 21). "Several potential confounding variables, such as code change
complexity, developer experience, and team workflow dynamics, can have affected
PR resolution time independently of GPT use" (§6.2, page 22). The data come only
from GitHub, and "less popular or private repositories may exhibit different
development and review practices" (§6.3, page 22).

Internal inconsistencies in v2: the star and event filters (Figure 1 against
§3.1.2); 300 against 310 sampled PRs; the Table 4 base; Krippendorff's α against
Cohen's Kappa; phases excluded from analysis but reported as showing no
significant difference; matching used and also proposed as future work; the
printed −208.7%.

Population: public GitHub repositories with two or more people in the PR and
text that mentions GPT, collected on 9 May 2024, with conversational GPT use and
not coding agents. The authors call this "early adoption". Private and company
repositories, later tools and heavy agent use are outside it. Funding and
conflicts: see *Source strength*.

## Screening record H08 compared with the original (repository review)

The H08 record was written from the arXiv abstract page. Differences from the v2
PDF:

1. *Review time.* The record gives −33%, the figure on the arXiv listing page and
   in v1. The v2 PDF gives 66.7%, which matches its medians of 1 and 3 hours.
2. *Waiting.* The record gives −87%; v2 gives 87.5% (3 against 24 hours). The
   phase is the back-and-forth between the second and the last but one review,
   not all "waiting before acceptance".
3. *What "review time" is.* The record does not say that it is time to first
   response.
4. *Adjustment.* The record calls the result "unadjusted for self-selection in
   what is shown in the abstract". The paper matches on four covariates and
   reports an adjusted coefficient (−0.4921, standard error 0.0745); neither
   removes self-selection.
5. *Omitted result.* The record leaves out that no difference was detected from
   last review to acceptance.
6. *Comparator.* The record does not say that the comparison PRs also mention
   GPT, or that RQ1 covers merged PRs only.
7. *Group sizes.* The record gives 25,473 PRs without saying that 1,600 are
   GPT-assisted and that the analysis uses those and their matches.
8. *Task mix.* The record's 60%, 26% and 12% are the review-phase column of Table
   4, not shares of all use.
9. *Who used GPT.* The record speaks of the PRs "authors choose to assist"; the
   paper pools contributors and reviewers.
10. *Period.* The record gives "2023–2024 era"; the paper states only the
    collection date, 9 May 2024.
11. *Funding and affiliations.* Unknown in the record; the PDF names NSERC and two
    universities.
12. *Direction.* The record says the source "May contradict part 2's 'wait
    longer' response". The observed direction is contrary, but volume per receiver
    is not measured, so this brief records `Cannot distinguish`.

Title, authors, version, dates and the 9 and 23 hour medians agree.

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (mechanism and remedy), each `Cannot distinguish` when
  added, and a sentence in the card's matrix update. State on 2026-12-28, after
  every row was labelled again and the remedy part was divided (#236):
  mechanism: `Not informative` (`no-exposure`) / `Weak`; remedy, AI tools for
  the receiving role: `Not informative` (`no-exposure`) / `Weak`. The matrices
  hold the current labels; the judgments on this card elsewhere in this brief
  are those made at intake and are not changed here. The register is a
  non-resetting `Current use` path.
- `REFERENCES.md`: bibliography entry added in the batch 2 intake PR (#223). No report, README, map or protocol use.
- The #177 Flow E records under `governance/reviews/` mention the candidate; they
  are records, not uses.

## Repository integration audit

- Source ID and exact version: P-2026-37, arXiv 2508.11034 v2 (13 November 2025),
  PDF SHA-256 prefix `530fa8cda9e2b07e`, read 2026-12-21.
- Search on 2026-12-21 (this session, read-only) for "Collante", "2508.11034" and
  the title across the working tree before this brief was written: hits only in
  the #177 review records. No registered source has this title, author group or
  identifier. The calling session repeats the search on the final tree and records
  the trace.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #177 AC-6 intake batch 2 source-reviewer (Claude Opus 5.6,
  `claude-opus-5-6`).
- Independent reviewer: `claude-sonnet-5-6`, clean sessions without the author's notes.
- Review 1 (Claude Sonnet 5.6, `claude-sonnet-5-6`, head `fe6133f`): **Corrections required**; [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-1-part-b.md). Its findings are applied in this text; where one was applied with a difference, the batch 2 implementation record says so.
- Review 2 (Claude Sonnet 5.6, `claude-sonnet-5-6`, head `76812b6`): **Corrections required** (state wording); [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-2-part-b.md). Applied in this text.
- Review 3 (Claude Sonnet 5.6, `claude-sonnet-5-6`, head `ba3efd1`): **Confirmed** (check of the corrections after review 2); [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-3.md).
- Final verification (2026-12-25): independent review of the head that carries `Verified`, by a model that wrote neither this brief nor the change; record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
