+++
source_ids = ["P-2026-34"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Fang et al.: AI chat logs and repository activity before and after the first logged chat in young open-source repositories (2024 to 2026)

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 3 passages that were wrong, imprecise
or out of date are corrected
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

- Version check on 2026-12-25: arXiv 2607.05677 lists v1 (the only version) as current, which is the version read.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-21, #177 AC-6, intake batch 1

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate H55, routed "Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`. The front-matter value `independent_review
= "Corrections required"` was the pre-review placeholder used in these intakes
(the validator accepts only the four review outcomes). Independent review 1
(2026-12-21) returned `Corrections required`; its findings are applied in this
text, except those that the batch 1 implementation record lists as not changed
(see *Independent review*). The calling session's batch 1 implementation record
holds the registration, synchronisation and trace.

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are PDF pages of the v1 file (the paper prints no page numbers).

The Flow E search's last check
([search review 4](../../governance/reviews/issue-177-2026-12-21-hum3-search-review-4.md),
finding M-1) found the H55 screening record one-sided: it kept the flat
reviewer and review-comment results and the fall in source-code churn, and
left out the rise in pull requests opened, the fall in commits and the longer
issue resolution. This brief reports all of them (see *Directly observed
findings*, RQ2).

## Citation, version and access

Zihan Fang, Yueke Zhang (Vanderbilt University), Ningzhi Tang, Collin
McMillan, Toby Jia-Jun Li (University of Notre Dame) and Yu Huang (Vanderbilt
University), in the PDF's author order: Fang, Zhang, Tang, McMillan, Li,
Huang. *From Conversation to Contribution: Characterizing Coding Agent in
Open-Source Software* (arXiv listing title and PDF metadata title); the title
printed on page 1 of the PDF reads *From Conversation to Contribution:
Characterizing Vibe Coding in Open-Source Software*.
[arXiv:2607.05677v1](https://arxiv.org/abs/2607.05677v1), submitted 6 July
2026 (Mon, 6 Jul 2026 22:44:45 UTC), the only version listed on 2026-12-21.
arXiv comment on the abstract page: "10 pages, 3 figures"; subjects cs.SE and cs.HC. No journal
reference, DOI or venue is stated. Preprint; not peer reviewed as far as the
text and the abstract page show.

**P-2026-34; primary empirical research; repository mining of public GitHub repositories
that commit AI chat logs, with before-and-after comparisons and interrupted time series
around the first logged chat in each repository, and a small developer survey.** Read on
2026-12-21: the abstract page (https://arxiv.org/abs/2607.05677) and the v1 PDF
(https://arxiv.org/pdf/2607.05677; 12 pages; SHA-256
`fc6aaa86c4db34e8076e8ae07ca2ffa3dbfde5d7bbd33ff891d404a556829943`), each fetched once
with `curl -sL` and converted with `pdftotext` in layout and raw modes. Read in full:
every page, including Tables I and II, Figures 1 to 3 and the reference list. Figure 3
(page 7) and Table II (page 9) were rendered and read; Figures 1 and 2 were read only
for their captions and labels. The words "replication package" on page 3 link to
https://anonymous.4open.science/r/vibe_coding_oss-CFE4/ (the address is not printed as
text); the package was not opened.

Dependence notes. Tang, Huang, McMillan and Li are also authors of HUM-3
candidate H19 (Tang et al. 2024, eye tracking and IDE actions), which is a
different study with different data. Reference [32] (Tang, Chen, Fang, Xu,
Dhakal, Shi, McMillan, Huang and Li, "Programming by chat", 11,579 sessions)
is the authors' earlier work whose collection method and chat taxonomy this
paper follows; it is not registered here, and whether its sessions overlap
with these is not stated. The paper cites registered sources P-2025-12 ([11],
He et al., Cursor adoption), P-2026-02 ([12], Agarwal et al.), P-2023-01 ([9],
Peng et al.) and, by title, the Xu et al. paper registered as P-2025-03 ([10]);
these are citations only, with no shared data stated. The paper uses
P-2025-12 as an external "sanity check" of its commit trend.

## Research question, design and population

Questions (§III, page 3): "RQ1: How do OSS repositories use AI coding
assistants?"; RQ2: how repository dynamics change after AI adoption; RQ3: how
developers perceive AI tool usage through vibe coding in OSS.

- **Chat data (§III-A1, page 3).** Chat logs kept by the SpecStory tool under
  `.specstory/history/` for tools such as Cursor, GitHub Copilot and Claude
  Code, found with GitHub Code Search. Quote (abstract, page 1): "we collected
  13,360 AI conversation sessions comprising 79,172 user messages from 1,356
  OSS repositories". The sessions span September 2024 to March 2026.
- **Repository data and funnel (§III-A2, page 3).** Full histories from the
  GitHub REST API. Quote: "Of the 1,356 repositories, 1,287 had complete and
  accessible histories". Then "This process excluded 47 repositories (3.7%)
  judged to be toy, homework, template, or otherwise trivial projects." Quote:
  "The final dataset comprised 1,240 repositories created between April 2013
  and March 2026, with 12,108 AI-chat sessions retained for analysis". Bots:
  "recognized bot and automated-agent accounts were excluded from all
  human-contributor analyses". The data hold 9,510 pull requests and 6,902
  pull-request reviews across all 1,240 repositories and all periods.
- **Exposure and timing (§III-B1, page 4).** Quote: "We therefore define a
  repository's first observed AI adoption as the timestamp of its earliest
  AI-chat session in our dataset." Quote: "632 of the 1,240 repositories had
  their first observed AI chat at or before the GitHub repository creation
  timestamp"; the other 608 are the RQ2 main cohort. AI use before the first
  logged chat, or without SpecStory, is not observed. "AI-related commits"
  are commits that contain a chat-log file (§III-B2, page 4): "AI-related
  commits refers to all artifact-containing commits".
- **Cohorts (§III-B3, pages 4 to 5).** Main cohort n = 608 (49.0% of 1,240).
  Validation cohort: "a more mature and larger cohort of 114 repositories
  filtered from the main group, averaging 5.0 contributors and 3.5 years of
  age". The filter rule is not stated. There is no group of repositories
  without AI chat logs.
- **Comparisons (§III-B3 and §III-B5, page 5).** Before against after: one
  pre-adoption and one post-adoption value per repository, compared with
  "paired Wilcoxon signed-rank tests", the adoption month excluded. For issues
  and pull requests the method says the authors "then compared pre/post
  counts per repository"; whether these are counts over unequal periods or
  monthly rates is not stated (Table II calls them rates). Resolution and
  merge times use only repositories "with at least one resolved issue or
  merged PR in both periods"; how many is not stated. Interrupted time series
  on repository-months: log(1 + Y) on pre-adoption time, a post indicator,
  post-adoption time and log(1 + age), with repository fixed effects;
  "Standard errors were clustered by repository". Multiple comparisons are
  corrected with the Benjamini–Hochberg procedure "within families of related
  tests rather than globally across all analyses", and raw p-values are
  reported with q-values.
- **Receiver-side measures (§III-B3, RQ2-4, page 5).** Comments per issue or
  pull request, pull-request review comments per pull request, unique
  issue/PR commenters, unique PR reviewers, and concentration (top-commenter
  share, commenter and reviewer HHI).
- **Labels (§III-A3 and §III-A2, page 3).** Chat purposes by a GPT-5
  classifier (macro-F1 0.83 against human labels); project type by a language
  model with manual checks (90.5% accuracy on 200); file types by path rules,
  with "an initial misclassification rate of 3.0%" on 100 files before the
  rules were refined.
- **Survey (§III-A4, page 4).** 652 developers with public email addresses,
  589 delivered invitations. Quote: "We received 25 responses, yielding a
  4.2% response rate among delivered invitations". Lottery incentive of a $30
  gift card per 20 participants; IRB approved.
- **Not measured.** Content reaching a reviewer, time spent checking, review
  depth, waiting for review per pull request with numbers, defects found
  later, understanding of the code, which code was written by AI, and any
  comparison with repositories that do not log AI chats.

## Directly observed findings

### RQ1: use of AI assistants (all 1,240 repositories)

- **AI-related commits are a large and falling share of commits after the
  first chat.** Locator: §IV-A1, page 6. AI-related commits were 44.3% of
  post-adoption commits on average (median 34.3%). The share
  fell "from 32.8% of post-adoption commits in the first month to 16.1% by
  six months and 4.4% by twelve months" (Spearman ρ = −0.940, p < .001;
  binomial OR = 0.762 per month, p = .015). The 44.3% average and the 32.8%
  first-month value are different aggregations that the paper does not
  reconcile.
- **Total churn of AI-related commits rises over months, source-code churn
  falls.** Locator: §IV-A1, page 6. Total churn per AI-related commit: mean
  19,947 lines, median 1,789. Quote: "a log-scale model estimated a 7.1%
  increase per relative month after adoption (p = .007)" and "source-code
  churn decreased by 13.2% per month (p = .002)". Mean source churn 2,211
  lines in the adoption month, 1,456 in months 4–6 and 1,911 in months 7–12;
  medians 113, 28.5 and 32. These trends are within the post-adoption period
  among AI-related commits; there is no comparison with other commits.
- **AI-related commits are broad.** Locator: §IV-A1, page 6. Quote: "each
  AI-related commit changed 25.7 files (median = 7.0)", across 3.3 file-type
  categories on average; source files are 43.6% of files changed, test files
  3.2%.
- **AI use is heavier in smaller repositories with fewer contributors.**
  Locator: §IV-A1, page 6. In a multivariable binomial model only repository
  size in MB (OR = 0.834, p = .010) and contributor count (OR = 0.531,
  p = .047) remain significant negative predictors of AI-related commits.
- **Most chats are followed by a commit.** Locator: §IV-A2, page 6. Quote:
  "Nearly all sessions (98.9%) had subsequent activity"; 96.1% were followed
  by a commit changing at least one development file. Code Writing is the
  dominant purpose in 53.9% of repositories (Table I). Chat purpose did not
  significantly predict the size or breadth of the next commit, except
  source-code churn (p = .001, q = .007).

### RQ2: before and after the first logged chat (main cohort n = 608)

Results that point in different directions for HUM-3 are listed with equal
detail. "Not significant" below means no difference was detected; it is not a
finding of no effect or of equivalence.

- **Commits per repository-month fell (before against after).** Locator:
  §IV-B1, page 7. Quote: "fell from 19.2 to 7.7, and the median fell from 4.8
  to 1.0 (p < .001, q < .001)" (mean commits per repository-month). Source-code
  commits: mean 13.4 to 4.7, median 2.3 to 1.0 (p < .001, q < .001). The
  validation cohort "showed the same direction of change".
- **In the time-series models the post-adoption trend is negative and not
  significant.** Locator: §IV-B1, page 7. Quote: "activity was increasing
  before adoption and showed no reliable immediate post-adoption jump", and
  "though this change was not statistically significant for total commits
  (−2.00%) or source-code commits (−1.36%)". No standard error, interval or
  p-value is printed for these estimates. In the validation cohort there is "a
  short post-adoption burst followed by a significant decline", with no
  number given.
- **Figure 3 (rendered and read).** Main cohort, average commits per
  repository-month: about 6.5 to 12.5 in months −12 to −3, about 10.5 at −2
  and 17.5 at −1, a peak of about 37 in the adoption month, about 12.5 at +1,
  7.5 at +2, below 5 from +3 and about 1 from +10. Validation cohort: peak
  about 21. The two cohorts' lines coincide from −12 to −5, which the authors
  attribute to most sampled repositories being young. The meaning of the
  shaded bands is not stated. Values read off the figure are approximate. The
  pre-adoption mean of 19.2 in the text is higher than every pre-adoption
  month plotted (at most about 17.5); the paper does not reconcile them
  (different aggregation or window is possible).
- **More pull requests opened before against after; not in the time-series
  models.** Locator: §IV-B3, page 8. Quote: "mean PR openings increased from
  5.1 to 6.3, while the mean merged PRs changed only slightly from 4.1 to 3.9
  (both p < .001, q < .001), with medians remaining 0." The share of pull
  requests among opened items rose from 70.4% to 80.8% (p = .001, q = .002),
  and "the PR merge share did not decrease significantly". Quote: "relative-month
  ITS models showed no reliable immediate or trend-level changes in issue
  openings, issue closings, PR openings, or merged PRs." Table II marks the
  PR opening rate as an FDR-significant rise (↗*) and the PR merge rate as a
  non-significant fall (↘), with the same pattern in the validation cohort.
- **Issues became rarer and slower to resolve.** Locator: §IV-B3, page 8.
  Quote: "mean issue openings decreased from 3.6 to 0.8 per repository" and
  mean closings from 2.7 to 0.6, both not significant (medians 0). Issue share
  of opened items fell from 29.6% to 19.2% (p = .001, q = .002); the
  closure-to-opening ratio rose from 40.0% to 95.7% (p < .001, q = .001).
  Resolution time: "the mean rose from 10.5 to 29.4 days and the median from
  6.6 to 50.1 days (p = .002, q = .008)". Quote: "PR merge time, by comparison,
  showed no significant increase"; no merge-time values are printed. The
  validation cohort showed the same pattern "with weaker statistical
  support".
- **Review activity per pull request: no difference detected.** Locator:
  §IV-B4, page 8. Quote: "comments per issue/PR increased from 1.4 to 2.0,
  and PR review comments per PR from 1.7 to 2.1, but neither change was
  statistically significant". No p-values are printed for these two.
- **Reviewers: described, not quantified.** Locator: §IV-B4, page 8. Quote:
  "unique commenters and reviewers per repository remained low and stable".
  No count, before or after value or test is printed for unique reviewers or
  commenters. Concentration: none of the concentration measures (top-commenter
  share, commenter HHI, reviewer HHI) "changed significantly"; Table II
  shows communication concentration as a non-significant rise (↗). Quote:
  "the communication and review were already highly concentrated before
  adoption and remained unchanged afterward."
- **Committing contributors rose on average in the main cohort, not in the
  validation cohort.** Locator: §IV-B4, page 8. Quote: "active contributors
  increased from 1.4 to 1.7 per repository, although the median remained 1.0
  in both periods" (p < .001, q < .001). The "active-contributor share" rose
  from a mean of 78.9% to 86.8% (median 100% in both); the term is not
  defined. Validation cohort: the share "decreased from 87.9% to 74.1% on
  average" (p = .002, q = .004). Quote: "the main-cohort pattern
  may reflect cohort composition rather than a generalizable effect." Table II
  marks contributor concentration as an FDR-significant fall (↘*) in the main
  cohort; no number for it is printed in the text. The validation cohort does
  not show the same pattern for contributor concentration either (Table II,
  ✗).
- **Quality signals: bug/fix share up with fewer commits; tests and CI
  without detected change.** Locator: §IV-B2, pages 7 to 8. Quote: "The mean
  bug/fix commit share per repository increased from 9.6% (pre-adoption) to
  16.9%" (median 0.0% to 11.1%, p < .001, q < .001); raw bug/fix commits mean
  17.3 to 16.1, median 0.0 to 2.0 (p < .001, q < .001); bug-labelled issues
  mean 0.2 to 0.1. In the ITS models bug/fix commits rose non-significantly by
  13.3% immediately and bug/fix share by 3.63%. Test-touching commit share
  5.2% to 6.0% (median 0.0%), ITS +6.7% not significant; "mean failure rates
  changed from 29.1% to 27.4%" and success rates from 70.9% to 72.6%.

### RQ3: survey (25 respondents of 589 delivered invitations)

- **Perceived asymmetry between one's own and others' AI-generated code.**
  Locator: §IV-C, page 9. Quote: "Concern about others' AI-generated code was
  significantly above neutral (mean = 3.9, p = .009)", while concern about
  one's own was "lower and not statistically significant (mean = 3.1)". Quote:
  "a separate paired comparison focused specifically on maintenance burden
  found that respondents rated others' AI-generated code as more likely to
  require extra maintenance than their own (p = .029)". No paired test of the
  two concern items is printed.
- **Access and disclosure.** Locator: §IV-C, pages 8 to 9. 76% agreed AI
  lowers barriers to contribution; the access construct mean was 3.8
  (p = .002); 80.0% and 68% agreed with two items on confidence; responsibility
  and disclosure guidelines mean 4.2 (p < .001); social-image concern mean 2.9;
  68% would share their chat history. Those who would not cited reputational
  risks and "practical risks, such as increased reviewer burden or exposing
  ideas to competitors or AI vendors" (no count given).
- **Respondents.** Locator: §III-A4, page 4. 36% software developers, 20%
  students; 92% at least intermediate experience; 72% programming three or
  more years; 76% very or extremely familiar with vibe coding; 84% use it for
  OSS contributions.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-04.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Length of the periods compared | Unequal pre and post windows: "To handle imbalanced pre- and post-adoption periods, we used normalized measures where appropriate". The PR openings result is described as "a significant before/after shift in raw volume: mean PR openings increased from 5.1 to 6.3". | p. 4-5 (III-B3); p. 8 (IV-B3) |
| Communication and review in the validation cohort | "The validation cohort showed the same overall lack of broadening in communication and review activity." | p. 8 (IV-B4) |
| Time to merge | Table II, row "PR merge time": main-cohort arrow up (not FDR-significant), validation "same pattern" (tick). | p. 9, Table II |
| Bug-labelled issues, bug-fix commits and CI results | Bug-labelled issue share "rose non-significantly from a mean of 5.5% to 7.3%" (median 0.0% both). Bug/fix commits after the immediate rise "declined non-significantly month over month". CI medians: failure 12.2% to 13.8%, success 87.8% to 86.2% (means 29.1 to 27.4, 70.9 to 72.6). Testing and CI: "The validation cohort showed broadly consistent but more pronounced trends." | p. 8 (IV-B2) |
| Chat sessions per repository | "Repositories had an average of 9.8 chat sessions (median = 2.0) and used an average of 2.1 distinct chat purposes" | p. 6 (IV-A2) |
| Lines changed in the commit that follows a chat | Table I, lines changed in the commit that follows a chat, mean/median by purpose. Total: Code Writing 97,755/1,224; Failure Reporting 16,400/293; Delegation 18,460/1,104; Inquiry 25,246/205; Context 18,931/958; Workflow 10,213/644; Validation 15,835/48. Source: 3,792/88; 2,797/32; 3,342/37; 2,152/7; 2,574/156; 1,982/115; 1,728/0. A level under AI use, with no pre-adoption value. | p. 6, Table I |
| Commits per repository in the validation cohort | Figure 3, validation cohort after month 0, read off the figure: about 15.5 (+1), 10 (+2), 7 (+3), 6.5 to 8 (+4 to +6), 5.5 to 6 (+7, +8), 1 to 3 (+9 to +12). | p. 7, Figure 3 |
| Replication package | "Our replication package includes all scripts and materials." The words "replication package" are a hyperlink to https://anonymous.4open.science/r/vibe_coding_oss-CFE4/ (two link annotations on p. 3, because the words wrap). The address is not printed as text. | p. 3 (III-A) |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-04.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| How the time to merge is measured | "issue-resolution time measured creation to closure, and PR-merge time measured creation to merge"; for efficiency "issues and PRs were assigned by creation time"; "mean and median times per repository before and after adoption" | p. 5, section III-B3 (RQ2-3) |
| The authors on what a repository does not show | A commit "may show the final code change, but not whether AI was used..." and the purpose and reasoning "are usually not visible in the repository"; "important design reasoning and debugging context may become less accessible to maintainers and future contributors". Also "AI may help contributors work more independently by supporting code understanding, debugging, and implementation" | p. 10, sections VI-A and VI-B |
| The authors on AI use after adoption | AI assistance "was used most heavily right after adoption and progressively phased out as repositories matured" (authors' reading of the falling share) | p. 6, section IV-A1 |
| The authors on the validation cohort | For the validation cohort "the main patterns held" (section V-1; Table II shows two exceptions) | p. 9 |
| Contributors and comments in the data | 2,369 contributors and 25,418 issue or pull-request comments across the dataset (all repositories and periods) | p. 3, section III-A2 |
| Responsibility for AI-assisted code, survey | "Respondents also generally believed that human contributors remain responsible for AI-assisted code, and that OSS communities need clearer disclosure guidelines (mean = 4.2, p < .001)." | p. 9, section IV-C |
| What counts as an AI-related commit | "AI-related commits refers to all artifact-containing commits, while analyses of AI-related development activity focus on mixed AI-artifact development commits"; chat-history-only commits are a separate class; files and churn are computed "after excluding AI-artifact files" | p. 4, section III-B2 |

## Derived calculations (repository computations)

Recomputed by script from the paper's numbers.

- Funnel: 1,356 − 1,287 = 69 inaccessible; 1,287 − 47 = 1,240; 47 / 1,287 =
  3.65% (printed 3.7%); 632 + 608 = 1,240; 608 / 1,240 = 49.0%; 25 / 589 =
  4.24% (printed 4.2%).
- Pull requests, before against after (ratio of means, not the paper's
  per-repository test): openings 6.3 / 5.1 = +23.5%; merged 3.9 / 4.1 =
  −4.9%; merged over opened 4.1 / 5.1 = 0.80 before and 3.9 / 6.3 = 0.62
  after. The paper's per-repository PR merge share "did not decrease
  significantly"; a ratio of means and a mean of ratios can differ.
- Commits: 7.7 / 19.2 = −59.9%; source-code commits 4.7 / 13.4 = −64.9%.
  Commits per active contributor, as a ratio of means (indicative only):
  19.2 / 1.4 = 13.7 before and 7.7 / 1.7 = 4.5 after.
- Issue resolution time: 29.4 / 10.5 = 2.8 times the mean; 50.1 / 6.6 = 7.6
  times the median.
- Review comments per PR 2.1 / 1.7 = +23.5% (not significant); comments per
  issue or PR 2.0 / 1.4 = +42.9% (not significant).
- Across all 1,240 repositories and periods: 6,902 reviews / 9,510 pull
  requests = 0.73 reviews per pull request.
- Source churn means: 1,456 / 2,211 = −34.1% (months 4–6) and 1,911 / 2,211 =
  −13.6% (months 7–12), not monotonic, against the model's −13.2% per month.
- PR openings per reviewer are not computed by the paper and cannot be
  computed from it: no reviewer count is printed.

## Source-author interpretation

Abstract (verbatim): "We find no broad deterioration in code-quality signals
or pull request merging rates. However, developers perceive others'
AI-generated code as harder to maintain than their own (p = .029)". The
abstract's p = .029 is the paired maintenance-burden comparison; the RQ3
summary box (page 9) attributes the same p-value to being "more concerned
about others' AI-generated code than their own", for which no paired test is
printed.

On issues and pull requests (§IV-B3, page 8): "This points to a reallocation
of effort toward PR-based contribution rather than a net expansion of
development activity, alongside reduced responsiveness to the issues that
remain." On bug/fix share (§IV-B2, page 8): "the same or fewer bug/fix
commits now make up a larger share of a smaller total". On churn (§IV-A1,
page 6): "the increase in total churn appears to be driven by non-source
changes or unusually large commits". On commits (§IV-B1, page 7): a
"burst-then-decline interpretation", supported by P-2025-12. RQ2 summary box
(page 8): AI adoption was associated with short-term shifts "but not with
sustained productivity gains, code-quality decline, or broader OSS
collaboration". The conclusion (pages 10 and 11) says "projects generally gained
contributors" and "code quality/merge rates held steady"; the first is
qualified in §IV-B4 by the unchanged median and the opposite validation
result.

Discussion (§VI, page 10): AI may let contributors work more independently;
the authors ask "whether AI-assisted OSS contribution shifts collaboration from
shared problem solving toward post-hoc review, documentation, and
accountability". They propose, without testing, structured summaries or
"AI-assisted" tags so that "Maintainers could then calibrate review effort
based on the risk and scope of the change", and "Maintainers could also
require targeted review steps for AI-heavy contributions, such as tests or
human-written documentation".

Causality (§V-1, page 9): "We therefore interpret our results as associations
with AI adoption rather than causal effects."

## Repository interpretation

What is compared is each repository before and after its first chat log in a
public repository, mostly young, small and solo-maintained, with no
repository that does not log chats as a comparison. The first logged chat
falls at a burst of commits (Figure 3) close to the start of each project's
public history, so after adoption also means later in the project's life.

The results relevant to volume at review point in both directions. Pull
requests opened per repository rose from 5.1 to 6.3 before against after, which
is the direction of more change arriving for review; the same rise is not
reliable in the time-series models, and the unit (count over unequal periods or
rate) is not stated unambiguously. Commits per repository-month fell by about
60%, a count of commits and not of content, and the adoption month, where
Figure 3 peaks, is excluded from that comparison (§IV-B1). Churn of AI-related
commits moved both ways within the post-adoption period (total +7.1% per month,
source code −13.2% per month), with no comparison with the period before.
Merged pull requests did not rise. Reviewers are described as "low and stable"
without a number, so no ratio of pull requests or content per reviewer can be
formed. With a median of one committing contributor, the person who receives
most changes is often their author.

On the receiving side, no change was detected in review comments per pull
request (point estimates rose) or in concentration. Issue resolution became
slower (mean 10.5 to 29.4 days); pull-request merge time showed no
significant increase, with no values printed. Both are elapsed times, not
checking effort, and the issue result is not tied to AI-related content.

The survey shows that 25 respondents rate others' AI-generated code as more
likely than their own to need extra maintenance. That is a stated perception
of an own-versus-others asymmetry, not a measure of comprehension.

## Hypothesis cards this source bears on (HUM-3, #177 AC-6)

Judgments are this brief's, provisional until the independent review and the
matrix update of AC-6; they are not matrix rows, verdicts or strength
ratings.

| Card part, prediction or rival | Direction | Why (finding and locator) |
| --- | --- | --- |
| HUM-3 part 1 — premise (volume per receiver) | Cannot distinguish (indirect) | Points both ways at repository level. Toward the premise: PR openings per repository 5.1 to 6.3 before against after (p < .001; medians 0; §IV-B3, page 8), with reviewers described as "low and stable" (§IV-B4). Against: commits per repository-month 19.2 to 7.7 (p < .001; §IV-B1, page 7; a count of commits, not content, and the adoption month, where Figure 3 peaks, is excluded from this comparison) and merged PRs 4.1 to 3.9. Within the post-adoption period, among AI-related commits only, total churn rose 7.1% per relative month (p = .007) and source-code churn fell 13.2% per month (p = .002; §IV-A1, page 6); neither is compared with the period before, so neither points either way for part 1. The PR rise is not reliable in the ITS models; no reviewer count, PR count per reviewer or content per reviewer is reported; exposure is the first logged chat, not AI-produced content; most repositories have one committing contributor; no comparison group. A count of pull requests per author is not content per receiver. |
| HUM-3 part 2 — mechanism (four responses) | Cannot distinguish (indirect) | Waits longer: issue resolution mean 10.5 to 29.4 days (p = .002), PR merge time no significant increase (§IV-B3, page 8); both elapsed time, not active checking time, and neither scaled to volume per receiver. Checks less deeply: review comments per PR 1.7 to 2.1, not significant (§IV-B4); no difference detected, which is not equivalence and not a depth measure. Hands checking to automation: test-touching share 5.2% to 6.0% and CI outcomes without detected change (§IV-B2); no automated-review measure. Displaced work: not measured. Later understanding or detection: not measured. |
| Prediction 1 (responses scale with content, not count) | Not applicable | No response is related to content or to count per receiver. |
| Prediction 2 (checking time per unit of content falls with change size) | Not applicable | No checking time is measured. |
| Prediction 3 (effect also without a handoff) | Cannot distinguish (indirect; self-report) | Most changes are self-checked by solo maintainers, but understanding is not measured. The survey's own-versus-others maintenance comparison (p = .029, n = 25; §IV-C, page 9) is a perception of an asymmetry between handoff and self-check, not a test of comprehension at equal volume. |
| Prediction 4 (stronger where machine checking is thinner) | Not applicable | Test and CI signals are measured, but no outcome is compared across levels of machine checking. |
| HUM-3 part 3 — remedy (five remedies) | Not applicable | No remedy is tested. Smaller batches, verification returned to the author and AI tools for the receiver are not studied. Automated checks appear only as test-touching share and CI rates, not as a compared intervention. AI-written summaries, "AI-assisted" tags and targeted review steps with tests or human-written documentation are the authors' untested proposals (§VI, page 10). |
| ALT-1 (capability or substitute absorbs the volume) | Cannot distinguish (indirect) | No difference detected in review comments per PR, CI outcomes, test share or PR merge time, and mean bug/fix commit counts did not rise (17.3 to 16.1; the median rose from 0.0 to 2.0; §IV-B2 to B4): compatible with ALT-1. But higher demand per receiver is not independently measured, issue resolution slowed, and absent detection of a difference is not equivalence. |
| ALT-2 (transitional adaptation) | Cannot distinguish (indirect) | Commits show a burst then a decline (Figure 3, §IV-B1) and the AI-related commit share falls from 32.8% to 4.4% by month 12 (§IV-A1). That is a change in activity and AI-log use over the project's life, not an observed adaptation to a mismatch. |
| ALT-3 (task mix, scope or counting) | Cannot distinguish (indirect) | The rise in PR openings (5.1 to 6.3) comes with a fall in the issue share (29.6% to 19.2%) and in commits; for issues and pull requests the authors read this as "a reallocation of effort toward PR-based contribution rather than a net expansion" (§IV-B3, page 8). That fits a change in mix, as ALT-3 predicts for a count rise, but the PR rise is not reliable in the time-series models, the medians are 0, the unit (counts over unequal periods or rates) is not stated, there is no comparison group and no reviewer count. It does not separate ALT-3 from the premise, and it does not show that AI-assisted production did not raise volume. |
| ALT-5 (selection, setting or concurrent change) | Cannot distinguish (indirect) | Repositories select themselves by publishing chat logs; the first logged chat falls at a commit burst after rising pre-adoption activity, early in young projects (Figure 3; 90% created in 2025 or later, §V-1, page 9); AI use is heavier in smaller repositories with fewer contributors (§IV-A1); the contributor result reverses in the validation cohort (§IV-B4); and the authors name concurrent changes in contributors, project phase or maintenance practice as possible causes (§V-1). This is a limit on attributing the before-after contrasts to AI, recorded under Source strength. No result is predicted specifically by selection rather than by the premise or ALT-3, so the source cannot distinguish selection from them. |
| ALT-6b (remedy adds too little) | Not applicable | No remedy is compared with unchanged practice. |

**Source hypothesis comparison.** HUM-3's premise predicts more new content per
receiving person after AI use rises; ALT-3 predicts that apparent volume
changes reflect a changed mix or counting; ALT-5 predicts that adoption timing
and setting explain before-after differences. This source finds, at repository
level and without a comparison group, more pull requests opened and fewer
commits and issues after the first logged chat, a falling modelled trend in the source-code churn of AI-related commits within the post-adoption period (total churn rising), no detected change in review comments per pull request and reviewers
described as stable. The pattern is compatible with ALT-3 and ALT-5 as well as
with the premise and does not separate them: the count rise is confined to pull
requests while total activity falls and adoption coincides with a project-phase
burst, but the pull-request rise is not reliable in the time-series models and
there is no comparison group. It cannot test the premise or the mechanism,
because volume per receiver, checking time, understanding and detection are not
measured and most repositories have a single maintainer. It tests no remedy.

## Source strength

- Source kind: study (arXiv preprint; not peer reviewed as far as the text
  shows).
- Design (studies), a class per named result:
  - before-against-after comparisons of repository measures (commits, pull
    requests, issues, resolution time, review comments, contributors):
    descriptive (one pre and one post value per repository, paired Wilcoxon
    tests, no comparison group, no adjustment);
  - relative-month interrupted time series (commits, quality signals, issue
    and PR openings): observational with controls (repository fixed effects
    and age; no comparison group and no calendar-time control);
  - unique reviewers and commenters: descriptive statement without numbers;
  - churn trends among AI-related commits: descriptive trend model within the
    post-adoption period;
  - survey: descriptive survey.
- Selection: Major concern. Repositories enter the data only by committing
  SpecStory chat logs, so exposure is self-selected and the sample is a narrow group; 632 of 1,240 repositories are left out of RQ2 because their first
  chat predates their GitHub history; the rule that filters the 114-repository
  validation cohort is not stated. The funnel from 1,356 to 1,240 and 608 is
  reported. For the survey the concern is the same mark and larger: 25
  responses from 589 delivered invitations (4.2%), from developers with public
  email addresses.
- Confounding: Major concern for every repository result. No repository
  without AI chat logs is compared; adoption is dated by the first logged
  chat, which coincides with a commit burst early in young projects;
  activity was rising before adoption; the before-after tests have no
  adjustment and the ITS models no calendar-time control; the authors state
  that other changes "could independently affect commits, testing, issues,
  pull requests, and CI outcomes" (§V-1, page 9). Not applicable to the survey's
  descriptive perceptions.
- Measurement validity: Major concern. Exposure is the first chat found in
  committed SpecStory logs; AI use before it or through other tools is not
  observed, so the pre-period is not known to be free of AI; "AI-related
  commits" contain a chat file and are not shown to hold AI-written code;
  the unit of the PR and issue before-after measures (counts over unequal
  periods or rates) is not stated unambiguously; reviewers are not
  quantified; "active-contributor share" is not defined; bug/fix commits are
  identified by keywords and tests by path rules; the authors call their
  metrics "proxies for development activity rather than direct measures of
  correctness, maintainability, or developer intent" (§V-3, page 10). Survey
  items are self-reports.
- Precision and reported uncertainty, a mark per named result:
  - before-against-after comparisons: Minor concern (p- and q-values, no
    intervals or standard errors; review comments per PR reported as not
    significant without p-values);
  - ITS estimates (−2.00%, −1.36%, +13.3%, +3.63%, +6.7%): Major concern
    (described as significant or not, with no standard error, interval or
    p-value printed);
  - unique reviewers and commenters ("low and stable"): Major concern (no
    number and no measure of uncertainty);
  - churn trends (+7.1%, −13.2% per month): Minor concern (p-values only);
  - survey: Minor concern (p-values only, n = 25).
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: no funding, acknowledgement or conflict statement was found in
  the title block, footnotes, sections I to VII or the end matter of the v1
  PDF (read 2026-12-21). The authors are listed at Vanderbilt University and
  the University of Notre Dame. No vendor or sponsor link is visible: the data
  are public GitHub repositories; SpecStory is the chat-logging tool whose
  files were mined, with no stated partnership; the tools whose use is
  studied (Cursor, GitHub Copilot, Claude Code) are named but no author is
  listed with their vendors. Product and judgment: no product of an author's
  or sponsor's employer is visible; not a vendor study.
- Transparency of data, method or code: Minor concern. The method is described in detail
  and the repositories are public; the paper states "Our replication package includes
  all scripts and materials." (§III-A, page 3) and links to it without printing the
  address; it was not opened; classifier prompts are not shown.
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength
  itself is derived per hypothesis, with fit, beside each matrix row):
  - before-against-after repository comparisons: descriptive; three major
    concerns (selection, confounding, measurement validity);
  - ITS estimates: observational with controls; four (selection,
    confounding, measurement validity, precision);
  - unique reviewers and commenters: descriptive; four (selection,
    confounding, measurement validity, precision);
  - churn trends: descriptive; three (selection, confounding, measurement
    validity);
  - survey: descriptive survey; two (selection, measurement validity).

**Facts for the E3 cap.** The rubric caps at `Weak` a study that a vendor
runs on its own customers' or users' data (`governance/hypothesis-evaluation.md`,
*Caps (#181, E3)*). Here: all six authors are listed
at two universities; the data are public GitHub repositories found through
GitHub Code Search and the GitHub REST API; no company is named as a data
partner, funder or sponsor; the survey was run through Qualtrics with a gift
card lottery. On these facts the cap does not apply; the decision is not this
brief's.

## What the source does not establish

That AI use caused any of the before-after changes; that more content per
reviewer arrived at review, or that it did not; how many reviewers each
repository had, before or after; that review became shallower or did not
(no difference detected in review comments per pull request is not
equivalence); active checking time, waiting per pull request in numbers,
later understanding or defects found; that the code in "AI-related commits"
was written by AI; effects in mature, multi-maintainer, private or company
repositories; effects of any remedy; that others' AI-generated code is harder
to maintain, beyond the stated perception of 25 respondents.

## Limitations, conflicts and external validity

Authors (§V-1, page 9): "Because most repositories in our sample (90%) were
created in 2025 or later and are relatively small or solo-maintained",
generalisation to established projects "may be limited". "Repositories may
adopt AI while undergoing other changes" (shifts in contributors, project
phase, maintenance practices). §V-2: claims are limited to public OSS; the
survey "yielded only 25 valid responses"; results reflect the period and the
tools of the time. §V-3: chat and project labels from language-model
classification "may still introduce errors". The validation cohort is drawn
from the main cohort, so it is not an independent replication, and it
disagrees with the main cohort on contributors. Funding and conflicts: not
stated (see *Source strength*). Period: chat sessions September 2024 to March
2026; repository histories from April 2013 to March 2026. Population: public
GitHub repositories that commit SpecStory chat logs, with TypeScript (25.8%),
Python (22.8%) and JavaScript (12.9%) the most common primary languages.

## Screening record H55 compared with the original (repository review)

The H55 record in the Candidate Register was written from a partial read.
Differences found against the v1 PDF:

1. *Direction.* The record says "May weaken part 1" and gives
   `expected_direction` "Weakens part 1 at repository level". It omits PR
   openings 5.1 to 6.3 (p < .001), merged PRs 4.1 to 3.9, PR share 70.4% to
   80.8%, the ITS statement that PR openings showed no reliable change, the
   fall in commits per repository-month (19.2 to 7.7, p < .001) and issue
   resolution time 10.5 to 29.4 days (p = .002). With these the picture for
   part 1 is mixed, as search review 4 (M-1) found; this brief records
   `Cannot distinguish`.
2. *Reviewers.* The record says unique reviewers "did not change detectably"
   and "flat"; the paper gives no number or test, only "low and stable".
3. *Churn.* The record calls source-code churn "per AI-related commit" lower
   "after AI adoption"; the 13.2% per month is a trend within the post-adoption
   period among AI-related commits, with no pre-adoption comparison.
4. *Survey p-value.* The record attributes p = .029 to concern about others'
   code against one's own; in the results it belongs to the paired
   maintenance-burden comparison, while concern about others' code is above
   neutral at p = .009 and about one's own is not (mean 3.1). The abstract and
   RQ3 box blur the two (search review 4, N-5).
5. *Citation.* The record's PDF-title note gives only the subtitle, and its
   author list is regrouped by affiliation; the PDF order is Fang, Zhang,
   Tang, McMillan, Li, Huang (search review 4, N-4).
6. *Funnel.* The record omits the final dataset of 1,240 repositories and
   12,108 sessions retained for analysis, the split of 632 and 608, and that
   the validation cohort's filter rule is not stated.
7. *Contributors.* The record gives the active-contributor means but not the
   p-values (main p < .001; validation decrease p = .002) or that the
   abstract and conclusion state the main-cohort rise without the
   validation-cohort reversal.
8. *Dependence.* The record does not note the four authors shared with H19
   (search review 4, N-6) or the reliance on reference [32].
9. *Replication package.* The record does not mention the package that the paper links
   to.
10. *Routing and relevance.* Accept for Flow A and Tier A are consistent with
    the original; ALT-3 and ALT-5 are recorded here as Cannot distinguish (indirect); the
    screening record's support is not kept.

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (premise and mechanism), each `Cannot distinguish` when
  added, and a sentence in the card's matrix update. State on 2026-12-28, after
  every row was labelled again and the remedy part was divided (#236): premise:
  `Weakens` / `Weak`; mechanism: `Not informative` (`no-exposure`) / `Weak`;
  occurrence part (pull requests per available reviewer; one firm):
  `Not informative` (`no-measure`) / `Weak`. The matrices hold the current
  labels; the judgments on this card elsewhere in this brief are those made at
  intake and are not changed here. The register is a non-resetting `Current use`
  path.
- `REFERENCES.md`: bibliography entry added in #177 intake batch 1 by the
  calling session. No report, README, map or protocol use.
- The #177 Flow E records (strategy, Candidate Register, discovery report and
  search reviews under `governance/reviews/`) mention the candidate; they are
  records, not uses.

## Repository integration audit

- Source ID and exact version: P-2026-34, arXiv 2607.05677 v1 (6 July 2026),
  PDF SHA-256 prefix `fc6aaa86c4db34e8`, read 2026-12-21.
- Search on 2026-12-21 (this session, read-only) for "2607.05677",
  "Conversation to Contribution" and "P-2026-34" across the working tree:
  hits only in the #177 review records named above. The calling session
  repeats the search on the final tree and records the trace in the batch 1
  implementation record.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #177 AC-6 intake batch 1 source-reviewer (Claude Opus 5.5,
  `claude-opus-5-5`).
- Independent reviewer: a model that did not write this brief, in a
  clean session without the author's notes, opening the original.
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
  Its wording observation on this brief (N3) was not applied at intake; it is
  applied in the #177 final verification change, so that sentence differs from
  the text review 3 confirmed.
- Final verification (2026-12-25): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
