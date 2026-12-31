# Issue #236: what the briefs of P-2026-16, P-2025-03, P-2024-03 left out for REV-1 and TST-2, report 3 of 8 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the look at the originals that the rule *What a brief leaves out* of `governance/hypothesis-evaluation.md` asks for before a matrix is labelled, here for the rows of TST-2 and of the two parts of REV-1. A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-tst2-rev1-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-tst2-rev1-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-16

## 1. What was opened and searched
- Original: all 37 pages, `pdftotext -layout`, read in full. All pages also rendered as images: contact sheets at 50 dpi for pp. 1-8, 13-22 and 25-36; pp. 8, 9, 10, 11, 12, 15, 23, 24 and 35 opened at 100 dpi. p. 37 (back cover) read as text only.
- Figures 1-35, Table 1, footnotes 1-11, the infographic (p. 2), Methodology (p. 29) and demographics (pp. 30-35). There is no appendix.
- Not opened: the Zenodo community, the report web page, the linked blogs and posts.

## 2. Not in the brief
| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
|---|---|---|---|
| Review-process component, neighbour N2 (changes waiting); second part, outcome (a) waiting | "review the mounting backlog of contribution proposals as they grow in both volume and complexity". No backlog, queue or complexity is measured. p. 27 cites "mounting review queues" as part of anecdotal public discussion; what it then says the study confirms does not name queues | p. 11 text; p. 27 | Records the 59% volume rise and the "partial counterweight against the added review burden"; no backlog, queue or complexity |
| Second part, exposure element 2 (capacity) | "scale amplifies exposure to low-effort AI submissions rather than diluting it across a larger reviewer pool"; "amplifies the burden rather than disbursing it across more hands"; "even more work for already time-constrained maintainers". The number of reviewers and their time for review are not measured by segment | p. 9; p. 5 (foreword); p. 20 | Not recorded (hours per week on all OSS work is recorded) |
| Second part, neighbour N3 (effort) and capacity; favourable side | Maintainers' larger savings on discussion are "consistent with their heavier review and communication workload and suggesting genAI is easing exactly the coordination burden that scales with project size". Also: "genAI is not shrinking the overall OSS workload so much as reallocating it". Author interpretation, not measured | p. 24; p. 26 | Records the percentages (p. 24) and the reinvestment shares; neither sentence |
| Review-process component, outcome (review time) | Foreword: "The largest projects report the longest review times". The survey measures no length of review time, only the share reporting an increase or reduction. p. 8 also calls the lengthening "measurably" so, on the same perception item | p. 5; p. 8 | Records that these are perceptions, not observed times; does not record either statement |

All four are descriptions or assertions, not new measured results.

## 3. Wrong or imprecise in the brief
None found on the outcome, neighbours or exposure.

## 4. Data or code that the source links
- "DATA ACCESS https://zenodo.org/communities/linux-foundation-research" (p. 29). The brief says it was not opened. It is a community page, not a specific record. If it holds this survey's data, it would probably show the full answer options and wording of Q39 (the 31% of all maintainers not shown in Figure 1), the n for each segment, and cross-tabulations of review time against volume, policy, AI vetting use and hours.
- No code link.

# P-2025-03

## 1. What was opened and searched
- Original: all 29 pages, `pdftotext -layout`; no embedded files. Images opened for pp. 10, 11, 14, 17, 18, 19, 21 (also at 200 dpi) and 29. The other pages were read as text only.
- Figures 1-5, Tables 1-14, footnotes 1-16, the appendix (pp. 29 and the lead-lag table).
- Not opened: any external link.

## 2. Not in the brief
| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
|---|---|---|---|
| Both parts, outcome: rework (second part (a)); rival ALT-5 (earlier trend) | Event study, monthly coefficients for PR rework (baseline month -1). All pre-period months not significant (p .154 to .789; months -7 to -3 negative, about -.02 to -.03). Post months 0-5: none below .05 (month 5: .046, p=.064). Month 6 .077 (p=.003), 7 .054 (.044), 8 .039 (.169), 9 .077 (.004), 10 .096 (.001), 11 .055 (.065). Text: "an upward trend ... gradually becomes more positive over time". The test is run for rework only, not for reviews | p. 17 and Figure 4; Appendix Table 10; §3.4.2 | Says only that the "PR-rework event study/lead-lag analysis ... address particular concerns"; no value, pattern or result of the pre-period test |
| Both parts, outcome: rework; ALT-5 | Oster analysis: rework coefficient .037 uncontrolled, .023 controlled; R-squared .000 and .818; delta 7.82; Rmax 1.00. The text instead says Rmax is 1.3 times the controlled R-squared, and the specification is "PR, repo x time FE" | p. 19, Table 9 and text | Names "omitted-variable sensitivity"; no result |
| Second part, exposure element 2 (capacity) | "growing burden of maintenance on a shrinking pool of experts"; "maintenance costs are concentrated among a shrinking pool of core contributors". No change in the number of reviewers or core contributors is measured; p. 17 speaks of "limited time", also not measured | p. 1 abstract; p. 4; p. 22 §7.1; p. 17 | Says counts do not measure hours; does not record the shrinking-pool claim or that no count of reviewers over time supports it |
| Comparator; ALT-5 (selection) | Before matching, treated and control repositories differ at baseline: code added (log) 3.670 v 4.143 (p=.008), commits 1.470 v 1.664 (p=.012), PRs 1.066 v 1.202 (p=.032). After matching p=.210, .269, .572 | p. 18, Table 7 | Records the matched estimates and names matching; not the baseline imbalance |
| Second part, level of rework, reviews and admitted PRs (minor) | Whole-sample means: PR rework (log) .273, PRs (log) .358 (repository-month); PR reviews (log) .789 (contributor-month) | pp. 14-15, Tables 3 and 4 | Not recorded |

## 3. Wrong or imprecise in the brief
| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
|---|---|---|---|
| Second part, outcome: rework (and admitted PRs) | Matched sample: code added 0.202***, commits 0.051**, PRs 0.038***, rework 0.019** (stars: * p<.1, ** p<.05, *** p<.01) | p. 19, Table 8 | "code added .202* (.06), commits .051 (.021), PRs .038* (.015), rework .019 (.01)". In the table's notation this reads as p<.1 or not significant; the matched rework result is significant at p<.05 |
| Second part, admitted demand and review count | Table 6: PRs, Copilot 0.091*** ; PR Reviewed Repos, Core x Copilot 0.045** | p. 18, Table 6 | "PRs: Copilot .091* (.03)"; "PR Reviewed Repos: ... .045 (.018)" |
| Second part, admitted demand and review count | §7.1: core contributors review "approximately 10 more PRs annually", with "a reduction of 164 commits and 9 PR contributions per year". The paper's own estimates do not give the last figure: top-quartile PRs are +.0644 (p=.147, Table 14), and Table 6 gives .091 - .027 = +.064. 164 of 976 commits is 16.8%, against the 19.3% of Table 13 (which would be about 189) | p. 23; pp. 18, 29 | Repeats the figures under "Further results" with no note that they do not follow from the tables |

## 4. Data or code that the source links
- No link to data or code. The brief says that none is stated. Data came from GitHub's API (§3.2).
- p. 17 says that the lead-lag "regression results are provided in the Supplementary Material"; no link is given and the brief does not mention it. The values are in Appendix Table 10.

# P-2024-03

## 1. What was opened and searched
- Original: all 12 pages. Text with `pdftotext -layout` and `-raw`, read through to the conclusion and acknowledgements; reference list only partly read. Images opened for pp. 1-8.
- Figures 1-12, Tables I-III, footnotes 1-6. No appendix. pp. 9-12 read as text only (no figures or tables there).
- Not opened: the Zenodo package and other links.

## 2. Not in the brief
| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
|---|---|---|---|
| Review-process component, outcome (time to close); ALT-5 (another change at the same time) | A mandatory comment resolution policy was added after the tool, in place from 24 May 2024: "the comment resolution policy put in place after CodeReviewBot, so we do not have the same data from prior pull requests". "Active" and "Pending" comments "would not allow the pull request to be closed". So part of the after period, and none of the before period, had a rule that holds closure until the bot's comments are dealt with. The authors say the policy "could be considered time-consuming for practitioners" (p. 10), but do not connect it to the before/after closure times | p. 4 §III-C.2; p. 3 §III-A and Figure 1; p. 10 §VI-B | Mentions the policy only for which comments were analysed and for the reliability of labels; not that it blocks closure or is a change between before and after. Source strength names seasonality and unnamed "concurrent changes" |
| Review-process component, outcome: what the time is | "closure duration" has no stated start or end. A pull request is "either accepted or rejected". The outlier step says "the time it took to merge the PRs", and then "manually removed the remaining 7%" | pp. 4-5 §III-C.3 and 4 | "closure time is elapsed time"; records the 93% threshold; not that start and end are undefined or that the text speaks both of closure with rejection and of time to merge |
| Review-process component, outcome (time); exposure of the tool | "some pull requests were closed before the CodeReviewBot could comment. The comments created by the tool arrived after the pull request was closed" | p. 5 §III-C.4; p. 10 §VI-B | Not recorded |
| Comparator and horizon | Investigation from 25.08.2023; tool starts: Project 1 7 Nov 2023, Project 2 13 Nov 2023, Project 3 3 Apr 2024; data end 20 Sep 2024. The after period differs by project (about 10 months and about 6 months); the start of the before period is not given | p. 3, §III-A and Figure 1 | Says the three adopted earliest; no dates |

## 3. Wrong or imprecise in the brief
| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
|---|---|---|---|
| Population (minor; source-internal) | "238 practitioners" (software division; abstract: across ten projects), but also "The size of their development teams (103 developers) and the diversity of projects (10 projects) employing the tool" | p. 1; p. 3 §III-A | "about 238 practitioners had tool access across ten projects", without the 103 |

## 4. Data or code that the source links
- Replication package https://doi.org/10.5281/zenodo.13917481: "data analysis scripts, survey questions, and results" (p. 5). The brief says it was not opened. It would probably show how closure time is computed (start, end, whether rejected PRs are in, the 93% cut), the before and after PR counts for each project, and perhaps the date the before period starts, and distributions, medians or intervals if the shared results include them.
- The other GitHub links are to other review tools and to the PR-Agent tool, not to study data.

# 5. What I could not decide
- P-2025-03, stars in Tables 6 and 8 of the brief: the pattern (*** shown as *, ** missing) is what removal of paired asterisks would give. I read the copy in /tmp/look236r13-3 and cannot tell whether the copying script or the brief itself caused it. Check the brief in the repository before correcting.
- P-2025-03, Figure 5(a): the bar for the bottom quartile looks near +48%, while the text and Table 13 give 43.5%. Commits are not an outcome of either part, so it is not listed as a finding.
- P-2024-03: whether "closure" means merge only. The text supports both readings.
- P-2026-16: project-size classes differ between footnote 1 (small = fewer than 10; large = more than 50) and Figures 34-35 text (small 2-10, micro, very large 500+). It concerns no field of the parts; not listed.

# 6. What I could see of earlier judgments
No statement of how a row of these three sources was labelled, and nothing about that in my background. What is visible:
- The record says that these sources "have a row" (both lists of registered sources), without labels. It also says of P-2024-02 (not one of my sources) that its speed figure "is against this part".
- Each brief has its own "Source strength" section with concern ratings and a design class (P-2026-16, P-2025-03, P-2024-03).
- Each brief has repository-interpretation prose (for P-2025-03: "motivates testing displacement of development work by review").
- The record says that its red team ran on claude-sonnet-5-6, the model ID I am. I was not among the excluded models and have no memory of that work.

Model ID: claude-sonnet-5-6
