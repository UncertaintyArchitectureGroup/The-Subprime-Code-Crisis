# Issue #236: what the briefs of P-2025-02, P-2026-01, P-2025-12, P-2025-10 left out for REV-1 and TST-2, report 7 of 8 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the look at the originals that the rule *What a brief leaves out* of `governance/hypothesis-evaluation.md` asks for before a matrix is labelled, here for the rows of TST-2 and of the two parts of REV-1. A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-tst2-rev1-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-tst2-rev1-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# What the briefs leave out: P-2025-02, P-2026-01, P-2025-12, P-2025-10 (REV-1, demand/capacity and quality/ownership part)

Nothing is labelled here, and no result is said to support or oppose a hypothesis. Page numbers are PDF page numbers. Fields: outcome (a) waiting or rework, (b) review's quality function, (c) ownership; neighbours N1 (share or depth of human review), N2 (reverts and later fixes), N3 (review effort); exposure elements 1 (admitted review demand), 2 (review capacity), 3 (demand against capacity).

# P-2025-02

## 1. What was opened and searched
- All 45 pages: text (`pdftotext -layout`) read in full; every page viewed as an image at low resolution; p.22 (Tables 3 to 5) at 90 dpi. Appendices included.
- Not opened: any linked page or data.
- No admitted review demand or review capacity is measured in the paper.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| N3, review effort (minor; a description) | A model is cost competitive only if its total cost is below the maintainer's cost "(plus ancilliary costs, e.g. the time of a code reviewer)", which is why scoring time was tracked; the authors plan a cost metric that "takes into account scoring effort, model cost, and model success rate". | p.23, App. C.2 "Time to score" | Records the scoring times (3.5 and 8 minutes per run) as times "to score model solutions". Not the link to reviewer time in the cost of using a model. |

## 3. Wrong or imprecise in the brief
None found. The "Further results of the original" values on per-issue times, scores and agreement match Tables 3 to 5.

## 4. Data or code that the source links
- No link to the paper's own data or code was found. App. I (p.42): code and data for some core figures "will be provided in the supplementary material"; other code on reviewer request. The brief records App. I and does not say it was opened. It would probably show horizon-analysis inputs, nothing on review.
- Footnote 12 (p.16): a small subset of HCAST tasks on request. Not opened.
- https://github.com/swe-bench/experiments/ (p.37): SWE-bench results used for horizons. Not opened; nothing on review expected.
- App. D.2 mentions links to transcripts for some public tasks; I found no URL for them in the PDF.
- Per-issue data of the internal PRs would probably show scoring times and scorer agreement by issue. No link is given.

# P-2026-01

## 1. What was opened and searched
- All 134 pages: text read in full (main text, references, Appendices A to G, tables); every page viewed as an image at 40 dpi; p.44 (Figure 10) and p.126 (Figure OA-16) at 80 dpi.
- Figure values that are not printed are read off the figure and marked so.
- Not opened: linked sites. The paper measures no review time, reviewers, review effort, defects let through or reverts, and no review capacity.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| (a) rework | Weeks 21 to 30, % (SE). Lines added against deleted: autocomplete 155.7 (12.9) against 244.7 (19.1); pooled sync 599.5 (12.3) against 1,115.7 (20.5). Text: deletions up 12.2 times, additions 7.0 times, "so more of what they write is rewritten or discarded", "a substantial rise in the reworking of code". These are gross deleted lines, not rework of reviewed changes. | p.39 Table 7 A; p.5, p.40 | Says Section 6.2/Table 7 "examines added/deleted lines"; no value and no rework reading. |
| Exposure 1 (size of changes, on all commits, not admitted review demand) | Lines per commit, pooled sync +67.3 (7.9), autocomplete +32.7 (12.1); files per commit +22.2 (1.3) and +6.5 (2.1). "no evidence of a decline in commit size". | p.39 Table 7 A; p.32; p.39-40 | None. |
| (a) rework / experimentation | Branches created +78.6 (2.4), deleted +109.0 (3.6), pooled sync. | p.39 Table 7 A | Says branch creation/deletion is examined; no value. |
| (a) rework, N1 | On agent-initiated PRs, human developers "can, in principle, contribute commits", but "such cases are extremely rare". No number. | p.82, App. C.4.3 | None. |
| Exposure 1 (PRs created; developer's own, not shown to be admitted to review) | Sensitivity of PR effects, pooled sync (autocomplete), against 86.0 (18.3) baseline: contemporaneous controls 63.6 (11.1); no activity window 72.9 (21.1); 0.1% winsorization 154.2 (19.5); longer pre-windows 89.9 to 142.5; balanced five-outcome sample 131.5 (18.1). | p.132 OA-11; p.128 OA-7; p.133 OA-12; p.129 OA-8 B | Records 86.0 and, from OA-8 Panel A, PRs 112.4. For OA-7 and OA-11 it gives commits only. |
| Exposure 1 (heterogeneity) | Pooled sync PRs created by decile of prior activity, D1 to D10: 330.5, 239.5, 152.7, 109.5, 99.7, 83.3, 68.1, 54.4, 43.6, 21.2%. | p.130 OA-9 | None. |
| Exposure 1 (merged PRs are work done, not demand) | Monthly merged PRs on public GitHub break from the pre-2025 linear trend around early 2025. Read off the figure, approximately: extrapolated trend about 4.5 million a month, three-month average about 12 million by mid-2026. No test. | p.44 Figure 10(b); p.45 text | Nothing on this aggregate in the September sections. |
| Population, capacity (description) | Review and approval processes "that open-source developers largely avoid"; the developers studied "work individually or in small teams and face less of this friction". | p.50; p.37 | None. |
| Review as the limit (authors' claim, not a measurement) | "code review, quality control, and release capacity limit" how much reaches later stages; "the binding constraint appears to be shifting from writing code to reviewing, integrating, and distributing it"; agent PRs "still require human review before they can be merged". | p.5, p.38; p.50; p.4 | Records that review is part of the assumed model technology, that the authors favor complementarity and experimentation, and keeps this apart from an observed bottleneck. These claims of the authors are not recorded. |

## 3. Wrong or imprecise in the brief
None found on the fields. Checked: abandonment 60.0 to 69.0, bug-fix proxy about +1pp and -1pp, per-product and placebo values quoted, sensitivity values quoted.

## 4. Data or code that the source links
- The paper prints no data or code availability statement and links no data or code of its own. The brief does not say this.
- Sources named or linked: GitHub REST API and GHArchive (https://www.gharchive.org/), https://www.claudescode.dev, SimilarWeb, chrome-stats.com, SourceForge; Microsoft tool-use records (confidential). None opened by me.
- Collected but not reported: requested reviewers and assignees of PRs, `merged_at` and PR state, the PR behind each merge event (App. C, pp.73, 81, 87-88). These could show review requests and time to merge. No link to them is given.

# P-2025-12

## 1. What was opened and searched
- All 19 pages: text read in full, including Appendices A to D and Tables 1 to 9; every page viewed as an image; pp.8, 9, 16, 17 at 100-110 dpi (Figures 3, 4, 6, 7; Tables 3, 6, 7).
- Not opened: the Zenodo package and other links. Figures 4 and 7 print no values.
- The paper measures no waiting, review activity, reverts or review capacity.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| (b) proxies, quality: other estimators | Two-way fixed effects (TWFE): warnings +18.48% (±4.92), complexity +26.04% (±5.62), both significant. Callaway and Sant'Anna: warnings -10.49% (±11.2), complexity -3.80% (±10.9), duplicates -0.34%, none significant. Authors: quality estimates "vary significantly" and should be read "with appropriate caution". TWFE complexity shows marginally significant pre-trends. | pp.15-16, App. B.3, Table 6, Figure 6 | None. Calls the persistence finding "the strongest part" without saying that one of the authors' three estimators does not find the rise. |
| Same estimators, output | Lines added: TWFE +82.74%, Callaway and Sant'Anna +53.60%. Commits: TWFE +17.83% (significant), Callaway and Sant'Anna -0.73% (not). | p.16 Table 6 | Only the Borusyak values (+28.6%, +2.63%). |
| (b) proxies: robustness subsets | Warnings and complexity effects "stronger" in high-adoption and config-change subsets; weaker in very active repositories; consistent by language and cohort (slightly weaker in some cohorts); heavy adopters "may exhibit modest increases" in duplication; velocity gain persists longer where Cursor files keep changing. | pp.9-10, 16-17, Figures 4 and 7, Table 7 | None of these checks. |
| (b) proxies: warning types | New warnings per repository per month, before and after: 16 of 20 categories up; Logic Error 7.57 to 9.66; Security 1.78 to 3.76; Error Handling 5.28 to 6.44; API Usage down 17.77 to 13.42. A convenience sample, descriptive only; authors call security ones "critical bugs". | pp.18-19, App. D, Table 8 | None. |
| (c) understanding the code | Cognitive complexity "quantifies code understandability". Conjecture: a "comprehension tax", code that is "structurally valid but semantically opaque". No direct measure of anyone's understanding. | p.5; p.11 | Records complexity as a maintainability proxy; neither statement. |
| N1, N3, capacity (descriptions and conjectures) | Warnings "should be viewed as an estimate of the effort required to review potential issues"; open-source coordination is "potentially reducing systematic code review"; AI code should get "extra scrutiny during review". | p.5; p.10 §5.1.3; p.11 | Says the source does not establish review effort. These statements are not recorded. |
| Population, exposure 1 (baseline only) | Per repository over its life: pull requests median 18 (25th percentile 1, mean 719.6); contributors median 3 (25th percentile 1). Before adoption, treated against control means: PRs 1,075.58 against 266.03; users involved 1,247.79 against 414.90. No change in PRs after adoption is estimated. | p.4 Table 1; p.14 Table 5 | Says matching is imperfect; no PR or contributor figures. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| (b) proxies, Table 3 key | "\*\*\*p<0.001, \*\*p<0.01, \*p<0.05". | p.8 Table 3 notes | "\*\*p<0.05". |
| Population of the estimates | The estimation settings have 801 treated and 1,172 control repositories (21,699 observations, "Original"); 806 and 1,380 are the counts at identification and matching. | p.17 Table 7; p.2 | Gives 806 and 1,380 as treated and controls and computes their ratio; not 801 and 1,172. |

## 4. Data or code that the source links
- https://doi.org/10.5281/zenodo.18368661, replication package (p.11). The brief says not opened. It would probably hold the repository list and monthly panel, including the covariates (contributors, issues, comments) and possibly PR counts from GHArchive, from which a change in PRs or comments after adoption might be computed. This is my inference.
- https://arxiv.org/abs/2511.04427 for the appendix (in the PDF read).

# P-2025-10

## 1. What was opened and searched
- All 142 pages: text read through; every page viewed as an image at 40 dpi; pp.46, 47, 70 at 100 dpi. The pages the brief calls unread (52 to 142) were read.
- Figure values not printed (Figures 28 to 30, 31 to 51) were read by eye only; I did not re-read the Figure 28 intervals.
- Not opened: any link, the companion blog posts, the separate capabilities report.
- No admitted review demand or review capacity is measured.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| (c) ownership (self-reported feeling, not ability to explain, change or recover) | "with 78% certainty" AI adoption is not associated with a diminished sense of personal ownership of code; a "21%" probability that AI decreases it. Figure 30 shows lower mean agreement with AI than without on the four positive items, with intervals that overlap (read by eye). | p.46, Figure 30 | None (see section 3). |
| (c), N1 context | AI adoption did not change the perceived importance of "Reading and reviewing code" or "Understanding your team's codebase" (only prompt engineering and syntax memorization rose). | p.47 | None. |
| (a) rework (instability) | Checked whether AI adoption weakens the harm of instability: "no evidence of such a moderating effect". | p.41 | None. |
| (a), N2, (c) recover (moderator, not an AI effect on reverts) | More frequent rollback use amplifies AI's association with team performance; "rollback reliance does not directly reduce instability". | pp.56-57, Figure 39 | None. |
| (b) proxy, perceived code quality | 59% say AI improved their code quality (31% only "slightly"), 30% no impact, 10% worsened. | p.30, Figure 25 | Records the modelled association with code quality, not this distribution. |
| (b) proxy, throughput: moderators | AI-accessible internal data amplifies AI's association with code quality ("high degree of certainty"); a clear AI stance amplifies the one with throughput ("lesser degree of certainty"). | pp.55-56, Figure 37; p.52, Figure 34 | Only the AI-stance result of p.51, "within the pages read". |
| N1 (AI takes part in review) | 56% of those who perform code review use AI for it (53% of respondents perform it). | p.27, Figure 21 | None. |
| N3, verification effort (conjecture) | Friction "shifts from manual grind to deciding and verifying", including "assessing code that looks remarkably similar to correct code". | p.40 | Records the change-volume sentence of the same page, not this one. |
| (a) waiting at review (argument, not a result) | Code written faster "still needs to go through testing and review queues"; delivery pace is unlikely to change unless the surrounding workflows change. | p.81 | None. |
| (a), N2 baseline, no AI comparison | Rework rate (share of deployments unplanned to fix a user-facing bug), shares of respondents: 6.9, 5.8, 13.7, 26.1, 24.7, 15.4, 7.3% over the bands 0-2% to >64%. Change failure rate: 8.5, 8.1, 19.6, 26, 19.5, 12.5, 5.9%. Lead time commit to production: from under one hour 9.4% to over six months 2%. | pp.20-21, Figures 11, 14, 15 | None. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| (c) | The report does report an ownership outcome (psychological ownership of code). | p.46 | "What the source does not establish: ... review load or ownership outcomes". Review load is indeed not measured; "ownership outcomes" is imprecise. |
| (a) rework, exposure 1 (size), review | On instability: "We have hypothesized that this is likely, in part, because it is harder to review larger batches of code." p.64: AI "can increase the volume and velocity of changes, which can also lead to more instability". A hypothesis of the authors, not a result. | p.57; p.64 | "the change-volume account of instability is stated in the announcement post, not in the report pages read". True of pp.1-51; the report itself states it, with review as the reason. |
| (a) what throughput and instability are | Throughput has three factors: lead time for changes (commit to production), deployment frequency, failed deployment recovery time. Instability has two: change fail rate, rework rate. The survey items are listed in the appendix. None counts changes admitted to review, and lead time from commit is not a review time. | p.13; pp.138-139 | "the extracted layout of the third factors is unclear (p. 13)"; gives the definitions only. |

Outside the fields, for whoever updates the brief: the methodology chapter (pp.113-130) and the appendix have now been read by me. The estimates printed there (for example 0.199 on individual effectiveness, p.124) are from simulated data and are not results. Recruitment (organic and panel) and random assignment to four survey flows are described on p.114.

## 4. Data or code that the source links
- https://dora.dev/research/2025/questions (p.96), the survey questions. Not opened; the brief does not mention it. It would probably show whether any item asks about review time, share or effort.
- https://dora.dev/publications/errata (p.137). The brief says it was read on 2026-11-30.
- No link to response data or analysis code. The R code on pp.116-129 is a simplified example on simulated data.

# What I could not decide
- P-2025-10, pp.40-41: higher expectations of work output, so that "the balance between demands and resources remains the same", and an interview quote on stakeholders expecting more work. This is demand against capacity for work in general, not admitted review demand. Not listed.
- P-2025-10, p.22 and p.76: hypothetical examples in which code reviews take longer or are the bottleneck. Not results; not listed. The same for the advice on AI first-pass review (p.82) and the foreword's opinion that control systems must speed up (p.9).
- P-2025-10: whether psychological ownership (p.46) is within outcome (c) as the record words it. Listed, with the difference stated.
- P-2026-01: whether PRs a developer creates count as changes "admitted to review". The paper does not say what share was reviewed. Table OA-2 (p.73) shows "requested reviewer" as the fallback link for 27.35% of GitHub Agent PRs, which is not a share of human review.
- P-2026-01, p.37: third-party company figures on rises in code per engineer. Secondary; not listed.
- P-2025-12: whether static-analysis warnings and complexity belong to outcome (b), "defects found, or defects let through". I listed them as proxies.
- P-2025-02: whether the one sentence on reviewer time matters at all.

# What I could see of earlier judgments
No label of a row of these four sources was visible, and I have none from background. These places show something of earlier judgments:
- DORA brief, "Source-author interpretation", p.40 bullet: says the friction conjecture "is context for REV-1 (verification cost) only".
- DORA brief, "Repository interpretation" and "What the source does not establish": the repository's reading of the associations; the dated top section says the "direction of every card row" is unchanged, without giving it.
- NBER brief: the Code card "names the placebo row beside ALT-5"; the #124 section treats capacity migration as "a repository hypothesis", not an identified shortage; "Repository interpretation" lines keep the model apart from an observed bottleneck.
- He brief: "Repository interpretation" says the GMM results limit a volume-to-debt reading; the review history names cards whose directions changed (COD-1, DEBT-1, H0-D, ALT-2, ALT-3, ALT-5), without the values.
- METR brief: passages on the #146 matrix rows and on HUM-3 relabelling, with the labels removed; it says what the source does not support.
- The preregistration record lists which sources have a REV-1 row. It also says that a red team on `claude-sonnet-5-6` read two drafts of the record. My model ID is the same; I am a separate session and have no memory of those readings.
- The output folder held other look reports; I saw their file names only and did not open them.

Model ID: claude-sonnet-5-6
