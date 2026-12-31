# Issue #236: what the briefs of P-2025-02, P-2025-03, P-2026-07, P-2026-08, P-2024-03 left out, report 8 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2025-02

## What was opened and searched
Original: P-2025-02-arxiv-2503.14499v4.pdf, 45 pages. All pages read as `pdftotext -layout` text and viewed as page images (mostly several pages to a sheet; p. 22 at full size), including references and appendices A to J, figures, tables, captions and footnotes. Values plotted in small figures were not read off the images. Part: HUM-3 mechanism. Link annotations listed with `pdfinfo -url`; none opened.

## Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Mechanism; neighbour "time to score or review a change against time to write it" (per-issue write times) | Maintainer minutes for issues 1, 8, 9-1, 9-2, 10, 11: 5, 20, 235, 5, 20, 5. Baseliner minutes: 81 (score 1), 113 (score .25), none, 69 (score 1, "run on a slight variant"), none, 93 (score .75). Slowdown 16x, ~5.5x, 14x, 18.6x | pp. 21-22, Tables 3 and 5 | Only the "5-18x" range, the two scoring means and "all issues faster to score than to complete"; no per-issue write times |
| Mechanism; same neighbour (what was timed, and spread) | Times are those "to score model solutions"; "Different issues had different average times to score, with easier issues generally being much quicker to score"; the scoring ratio was "less dramatic than time to complete" | p. 23, C.2 "Time to score" | Means "per run" and "all issues faster to score than to complete"; not that scoring time differed by issue or that the contractor/maintainer ratio was smaller than for writing |
| Mechanism; detection (consistency of the check, by checker's context) | "repo maintainers scored results much more consistently than contractors. Contractor correlations were between 50-60%. Repo maintainer correlations were between 88-91%" (no sample size or definition given) | p. 23, C.2 "Manual scoring methods and results" | Nothing |
| Mechanism; neighbour "approval or merge rates" (scores defined by mergeability) | Scale 0 / 0.25 / 0.75 / 1.0 ("could be merged as is"). Mean scores GPT-4o / Claude 3.5 Sonnet (New) / o1 (trials): issue 1 .35(5)/.45(5)/.875(6); 8: 0/0/0; 9-1: 0/0/0; 9-2: 0(5)/1.0(5)/.85(5); 10: 0/0/0; 11: .02(12)/0(11)/0(8) | pp. 21-22, Table 4 | The scale's top value and a verbal summary (performance worse than maintainer time predicts, consistent with contractor time); no scores |

## Wrong or imprecise in the brief
none

## Data or code that the source links
- App. I (p. 42, "Code"): "Code and data to reproduce some of the core figures in this paper will be provided in the supplementary material; the full codebase is infeasible to publicize". No URL. The brief records this; it does not say the material was opened. It would probably show nothing about the internal-PR scoring.
- https://github.com/swe-bench/experiments/ (p. 37): third-party benchmark results; not in the brief; would probably show nothing on the outcome, a neighbour or the exposure.
- p. 26: "links to the transcripts of the full runs" for some public tasks; scaffold "repositories" mentioned on p. 24 without a URL in the text. The brief does not mention opening them. Transcripts would probably show agent behaviour only, not human checking.

# P-2025-03

## What was opened and searched
Original: P-2025-03-arxiv-2510.10165v3.pdf, 29 pages. All pages read as `pdftotext -layout` text and viewed as images, including Figures 1-5, Tables 1-14, footnotes and references. Parts: HUM-3 occurrence and premise. Page numbers are PDF pages. The "Supplementary Material" named for lead-lag results was not found as a separate file.

## Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Occurrence N1/N2 (level of reviewing per contributor); premise (output per author) | "Microsoft core contributors in our dataset conduct on average, 976 commits, 160 PRs, and 166 PR reviews annually before its introduction"; "expected to review approximately 10 more PRs annually"; "a reduction of 164 commits and 9 PR contributions per year per core contributor" | p. 23, §7.1 | Nothing |
| Occurrence N2; premise | Interaction model, PR Review: Copilot .04 (SE .023, no star), Core x Copilot .06* (.035, p<.1). PR Reviewed Repos: .008 (.012), .045** (.018). PRs: Copilot .091*** (.03), Core x Copilot -.027 (.042) | p. 18, Table 6 | Names Table 6 only for the .142/.408 commit inconsistency; no review or PR estimates |
| Occurrence N1/N2, other 75% of contributors | PR reviews: 0-25% .0099 (SE .0243, p=.685); 25-50% .0117 (.0300, p=.697); 50-75% -.0073 (.0352, p=.835) | p. 29, Table 11 | Top quartile only (.0628, p=.086) |
| Occurrence (repositories reviewed, beside N2) | Reviewed repositories, lower three quartiles: .0061 (p=.670), .0078 (p=.630), .0125 (p=.486) | p. 29, Table 12 | Top quartile only |
| Premise (output per author) | PRs, middle quartiles: .0756 (SE .0399, p=.059), .0373 (.0465, p=.423) | p. 29, Table 14 | Bottom quartile and top p=.147 only |
| Premise; occurrence (robustness of volume) | CEM-matched project sample (2,510 repositories, N=60,240): code added .202*** (.06), commits .051** (.021), PRs .038*** (.015), rework .019** (.01). No matched estimate for reviews | p. 19, Table 8 | Says matching was done; no numbers |
| Premise; occurrence (raw totals) | Pre vs post: commits core 4.1 to 3.4, peripheral 1.0 to 1.3 (x10^5); PRs core 6.8 to 6.4, peripheral 3.7 to 4.1 (x10^4). So total PRs 10.5 before and 10.5 after (my addition). No test; whether treatment and control are pooled is not stated | p. 14, Figure 3 | Nothing |
| Premise exposure; occurrence AI-use indicator | Preview access "restricted to selected GitHub contributors, specifically employees of Microsoft/GitHub and maintainers of popular repositories who volunteered"; public paid release June 2022, inside the window ending July 2022, with endorsement gradually added for C and Java (control languages). No figure that use rose | pp. 10-11, fn. 10 and §3.1 | "language support; individual use unobserved"; not the restricted access or the June 2022 release inside the window |
| Occurrence measurement rivals (who is counted) | 37,334 contributors; "we filtered out 5,308 contributors who participated in more than three of the repositories", then a language filter to 1,699 | p. 12, fn. 14 | "separately filtered panel"; "contributor-filter wording is ambiguous"; no numbers or rule |

## Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| Occurrence N1/N2 (what is counted) | PR reviews "are defined as the number of PR for which the contributor provides formal review during the observation period"; Table 2: "count of PR reviews conducted by a contributor in a given month" | p. 13, §3.3.2; pp. 12-13, Table 2 | "Reviews: formal PR reviews, not time"; the unit "number of PRs reviewed" is not recorded |
| Occurrence; premise (what the review estimate conditions on) | Review regressions are "PR controlled" | p. 17, §4.2; p. 18, Table 6; p. 29, Table 11 title | Row "Reviews, top/core quartile .0628" and the outcome row do not say that the estimate is conditional on PR count (the brief says so only for rework) |

## Data or code that the source links
No data or code link; the data came from GitHub's API. The brief says no data or code availability is stated, which matches. "Supplementary Material" (p. 17) has no URL.

# P-2026-07

## What was opened and searched
Original: P-2026-07-arxiv-2601.18844v1.pdf, 12 pages. All pages read as text and viewed as images; Tables 1-4 and Figure 3 read, Figure 3 at high resolution. Part: HUM-3 remedy, AI tools for the receiving role. The replication package was not opened.

## Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Remedy; neighbour "alarm volume removed with recall", by bug type. Values are NPD/OOB/DBZ for basic, CoT, few-shot, bug-type, LLM4SA, LLM4PFA | GPT-4o accuracy: .33/.51/.64; .49/.52/.46; .36/.42/.70; .35/.63/.59; .77/.83/.95; .92/.88/.97. GPT-4o FPR_R: .32/.35/.61; .42/.38/.39; .27/.26/.65; .23/.77/.59; .75/.82/.94; .95/1.00/.99. Qwen accuracy: .47/.50/.66; .40/.46/.56; .56/.79/.78; .41/.68/.82; .92/.84/.98; .96/.86/.98. Qwen FPR_R: .48/.34/.67; .31/.23/.51; .52/.87/.78; .30/.79/.83; .93/.96/.99; .95/1.00/.99. No recall by type | p. 9, Figure 3 (values printed on bars) | "figure values not read" |
| Remedy; same neighbour, recall of the other methods | Recall: basic .66/.83/.62/.84 (GPT-4o/Claude/Qwen/DeepSeek); CoT .76/.94/.79/.90 (two reach 90%); few-shot .64/.74/.59/.83; bug-type .54/.87/.64/.83; Devign .61, ReGVD .87, LLMAO .67 (LineVul .00) | p. 8, Tables 2 and 3 | FPR_R ranges only for standalone prompting and learning methods (recall only for LineVul) |
| Remedy; total effort and the guarding level | "recall remains below the enterprise-expected threshold of 90% ... Nevertheless, LLM-based methods can feasibly replace at least one round of manual review in multi-stage validation workflows, reducing overall human effort significantly" (not measured) | p. 9, §5.1.1 | The first half (recall below threshold) and the 10-to-3-minute claim; not the replacement claim |
| Remedy; scope of the neighbour result | Strong performance "partly reflects the limited context sensitivity of the static analyzers used, where most warnings involve only short code fragments. For cases requiring deeper interprocedural reasoning, effectiveness degrades" | pp. 9-10, §5.1.1 | Nothing |
| Remedy; where detection fails | Functions of all-method failures: 95.6 lines longer than the dataset average, 67.7 longer than cases only LLM4PFA got right; conditionals 21 and 18.9 higher | p. 9, §4.5 | "long functions and many conditionals", no numbers |

## Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| Remedy; neighbour, by bug type | The prose says performance "is lowest on Null Pointer Dereference", but Figure 3 has OOB below NPD for LLM4PFA accuracy (GPT-4o .88 vs .92; Qwen .86 vs .96) and LLM4SA Qwen accuracy (.84 vs .92); CoT GPT-4o is lowest on DBZ for accuracy (.46) | p. 9, §4.5 and Figure 3 | "most methods did best on divide-by-zero and worst on null pointers (figure values not read)"; it follows the prose, and the figure does not bear it out for the best methods |

## Data or code that the source links
https://github.com/LLM4SFPR/static-bug-false-positives-reduction-in-practice (ref. [43]): said to hold the interview questions, the baseline implementation code, and the results of all methods with all LLMs; the dataset is not released. The brief mentions a replication package and does not say it was opened. It would probably show results by bug type for all four models, possibly recall by type and variation across the three runs, and the interview questions.

# P-2026-08

## What was opened and searched
Original: P-2026-08-arxiv-2602.11925v1.pdf, 12 pages. All pages read as text and viewed as images; Figure 1 at 350 dpi; Tables 1-3. Part: HUM-3 remedy, AI tools for the receiving role. Bar values in Figure 1 have no printed percentages and were estimated from bar lengths.

## Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Remedy; neighbour "agreement of automated reviewer with human recommendations", fuller-context prompt; total effort | 384 unmatched comments (1,189 with the original prompt); 194 classified; 48% "not meaningful" (25% before); generic 11%, 9%, 1% | p. 9, §4.2 | Only "31% of 173 evaluated unmatched comments were meaningful" |
| Remedy; same neighbour, bug-fixing and other root categories | Bug-fixing: 90 comments (80 PRs), about 11% matched and 31% matched or partial (bars). Other roots: Documentation 56, Other 60, Testing 31, Logging 10, Object design 10; "10% of human comments matched" for Logging, Object design and Other | pp. 6-7, Figure 1 and §4 | Refactoring only (266, 8%) |
| Remedy; errors of the tool (total effort) | ChatGPT said a method was "already annotated with '@Transactional'"; it was not. Practitioners should expect "wrong/misleading comments posted in some cases" | p. 7, §4; p. 10 | Nothing |

## Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| Remedy; neighbour agreement, by category | The under-33% statement is about root categories only (dark grey). Figure 1 has light-grey subcategories, defined as "more than 33% but less than 66%": e.g. Remove magic number (about 50%, 4 comments), Replace string literals (about 50%, 2), Simplify method call (about 50%, 2), Remove unneeded annotation (about 50%, 4), Introduce if statement (about 43%, 7), Annotation (about 38%, 8), Fix syntax error (about 33%, 9), Simplify if condition, Fix typo, Remove deprecated comment, Add env variable (about 33%, 3 each) | p. 5, §4 (colour scheme and root categories); p. 6, Figure 1 | "No category exceeded 33% (as extracted)". This is wrong |
| Remedy; volume of comments the receiver gets | "ChatGPT tends to recommend a higher number of code changes as compared to human reviewers (~2.4x more)", printed twice (the basis of 2.4 is not shown; 1,290/447 is 2.9) | p. 1, abstract and §1 | "a ratio for this was not confirmed verbatim and is not adopted" |
| Data and code (locator) | The replication package is reference [12]; [44] is the BLEU paper | p. 2, §3; p. 11, references | "a replication package on GitHub (reference [44]; ...)" |

## Data or code that the source links
https://github.com/crupig/human-vs-dl-CR_RP (ref. [12]): "All code and data used in our study is publicly available". The brief says it was not opened. It would probably show exact matched and partial counts by category, the labels of each comment, and the fuller-context reviews.

# P-2024-03

## What was opened and searched
Original: P-2024-03-arxiv-2412.18531v2.pdf, 12 pages. All pages read as text and viewed as images; Figures 5-12 at higher resolution; Tables I-III. Part: HUM-3 remedy, AI tools for the receiving role. The Zenodo package was not opened.

## Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Remedy; intake time (self-report) | Development pace, 22 respondents: 3 minor deterioration, 4 no effect, 5 do not know, 8 minor improvement, 2 major improvement | p. 6, Figure 7 Q1 | Nothing on the general survey's answers |
| Remedy; later understanding (self-report) | Knowledge sharing: 9 no effect, 5 do not know, 5 minor and 3 major improvement, no deterioration | p. 6, Figure 7 Q2 | Nothing |
| Remedy; quality (self-report) | Code quality: 1 minor deterioration, 1 no effect, 3 do not know, 14 minor and 3 major improvement. §V-A prints "68.8% perceived a minor improvement", while the figure gives 14 of 22 (63.6%) | p. 6, Figure 7 Q3; p. 9, §V-A | Nothing |
| Remedy; detection (self-report) and usefulness | Could respondents have found the issues themselves (1 none to 5 all), counts for 1-5: 1, 6, 10, 2, 3. Importance (1 trivial to 5 serious): 2, 6, 8, 4, 2. Relatedness: 0, 4, 7, 9, 2 | p. 6, Figure 8 | Nothing |
| Remedy; self-reported usefulness per PR | Mean rating 3.46 (SD 1.79), by project 4.04, 2.72, 3.00; of 10 survey answers 8 gave "5" for agreeableness and 9 for presentation, one gave "1" on both | pp. 5-6, §IV-A, Figures 5 and 6 | Counts of who answered only |
| Remedy; neighbour "comment resolution" (denominator, other labels) | 1,408 of 4,408 bot comments analysed (after the policy date, not active or pending, merged PRs); 21.3% "Won't Fix" | p. 7, §IV-C.1, Figure 9 | "73.8% of automated comments were resolved" |
| Remedy; comment resolution by project | Closed/Resolved/Won't Fix: P1 21/314/234 (55% resolved), P2 9/105/37 (70%), P3 38/621/29 (90%) | p. 7, Figure 9 | Nothing |
| Remedy; comment reliability | Developers "might also disregard the expected labeling policy and use 'Resolved'"; the mandatory policy's users "do not provide reliable comment resolution labels" (authors' threat) | p. 7, §IV-C.2; p. 9, §VI-B | Resolution is called "a usefulness proxy"; not this caveat |
| Remedy; effect on the change | 88 commits after the bot and before a human comment, 69 after the human comment (P1 40/38, P2 10/23, P3 38/8) | p. 7, §IV-C.2, Figure 10 | Nothing |
| Remedy; volume the receiver handles (total effort) | "CodeReviewBot left a higher average of 3.65 comments per pull request" (human 0.31 before, 0.28 after) | p. 8, §IV-C.4 | Human comments only |
| Remedy; human review activity by project | P1 0.14 to 0.29 (significant rise, p<0.05), P2 0.37 to 0.08 (significant fall, p<0.05), P3 0.50 to 0.49 (p>=0.05); Poisson regression | p. 8, §IV-C.4, Figure 12 | "by project up, down and unchanged"; no numbers or tests |
| Remedy; intake (elapsed) by project, test | All three project changes "statistically significant (p-value < 0.001)" | p. 8, §IV-C.3 | Gives the times; says p-values exist in the original but not what they are |
| Remedy; total effort, authors' own conclusion | "we did not find conclusive evidence supporting consistent time or effort savings" | p. 9, §V-A | Nothing |
| Remedy; open answers, favourable | 13 of 20 named quality advantages; some said it shortens review and helps spot overlooked code smells and potential bugs; auto-generated PR descriptions "were cited as beneficial in expediting the review process" (the tool also writes descriptions) | p. 8, §IV-D | Nothing |
| Remedy; open answers, adverse (detection, effort) | Irrelevant suggestions "could slow down reviews"; automated reviews "missed critical issues that a human reviewer would catch"; altering context could introduce severe bugs; "reviewers may ignore ... the bot would have written it"; repeated reviews "often become redundant and unhelpful" | pp. 8-9, §IV-D, §V-B, §V-C | Only "faulty reviews, unnecessary corrections, and irrelevant comments" |

## Wrong or imprecise in the brief
none

## Data or code that the source links
https://doi.org/10.5281/zenodo.13917481: "data analysis scripts, survey questions, and results". The brief says it was not opened. It would probably show the survey answers one by one and the per-project test details; whether it holds PR-level data (closure times, sizes) is not stated.
(https://github.com/Codium-ai/pr-agent is the open-source tool, not study data; it would show nothing on the outcome.)

# What I could not decide
- P-2025-02: whether the agent results about checking its own work are within the mechanism's "self-checks" (p. 7, Table 2: premature abandonment, including submitting "without checking", GPT-4 8 of 31 and o1 16 of 32; p. 28, agents struggle without clear feedback). They concern the AI producer, not a human receiver, so I did not list them as findings.
- P-2025-02: p. 23 says models did not complete issue 11 "once in 30 runs"; Table 4 has 31 trials (12+11+8), with a GPT-4o mean of .02. This is internal to the source.
- P-2025-03: the source's definition reads as "PRs reviewed per contributor" (the wording of N1), and the occurrence record files the measure under N2. I did not settle which it is.
- P-2025-03: Table 6 prints .04 with SE .023 and no star, while .06 with SE .035 carries one. The stars for the pooled review estimate do not agree on their face.
- P-2026-08: Figure 1 percentages are estimates from bar lengths.
- P-2024-03: the text of §IV-B leaves out the "do not know" answers, and §V-A's 68.8% does not match Figure 7. I took the figure's counts.

# What I could see of earlier judgments
No label of any row of these five sources was seen, and I know none from the background I was given (the only background is a decision about a "54 students" study, which is unrelated).

Places where something of an earlier judgment shows:
- issue-236-2026-12-26 occurrence record, "Limit of the blinding": says the rule text gives this very part, as an example of form, with the verdict `Provisional support`. I did not use it.
- Same record, "Sibling measures" item 6 files P-2025-03 under N2; "Post hoc changes" says the author knew P-2025-03's result when writing what is not the AI-use indicator. It also names claude-sonnet-5-6, my model ID, as one of the two labellers of that part.
- issue-177-2026-12-17 record, §3.6 and the list of known sources: which part each source's row is in (no labels).
- METR brief: calls the internal-PR result a "scoring counterexample" (sections "Repository interpretation and hypothesis bearings after #158" and near the end); strength notes on "the register rows".
- All five briefs: their own "Repository interpretation" and "Source strength" sections (for Du, "a candidate functional substitute for one review/test chore"); "[passage removed]" markers.

Model ID: claude-sonnet-5-6
