# Issue #236: what the briefs of P-2026-34, P-2026-35, P-2026-38 left out, report 4 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# Look for what the briefs leave out: P-2026-34, P-2026-35, P-2026-38 (HUM-3 mechanism, occurrence, premise)

No row is labelled here and nothing is said about whether a result supports a hypothesis. Read first: AGENTS.md; "Consistent and Not informative" and "Occurrence parts"; the HUM-3 record of 2026-12-17 (with its dated entries) and the occurrence record of 2026-12-26; each brief before its original. Nothing was fetched and no linked data or code was opened.

# P-2026-34

## 1. What was opened and searched
- Original: all 12 PDF pages (SHA-256 fc6aaa86..., the version the brief names). Text with `pdftotext -layout` and `pdftotext`; all sections, Tables I and II, footnotes and reference list (there is no appendix). Link annotations with `pdfinfo -url`.
- Viewed as images: pages 3, 6, 7 (Figures 2 and 3), 8, 9 (Table II). Pages 1, 2, 4, 5 and 10 to 12 were read as text only. Figure 1 (page 3) is a pipeline diagram.
- Not opened: the replication package, specstory, qualtrics and news links.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
|---|---|---|---|
| Premise: outcome and comparator (volume per receiver; neighbour "total output per author"). Occurrence: measure, comparison over periods | Unequal pre and post windows: "To handle imbalanced pre- and post-adoption periods, we used normalized measures where appropriate". The PR openings result is described as "a significant before/after shift in raw volume: mean PR openings increased from 5.1 to 6.3". | p. 4-5 (III-B3); p. 8 (IV-B3) | "whether these are counts over unequal periods or monthly rates is not stated (Table II calls them rates)". Neither the words "raw volume" nor the sentence on normalized measures is recorded. The two statements pull against Table II's "PR opening rate". |
| Premise, occurrence and mechanism: receiving side in the second cohort | "The validation cohort showed the same overall lack of broadening in communication and review activity." | p. 8 (IV-B4) | Validation cohort recorded for commits, PR opening and merge share, contributors and issue resolution; not for communication or review activity. |
| Mechanism: neighbour "elapsed merge or review time without active time" | Table II, row "PR merge time": main-cohort arrow up (not FDR-significant), validation "same pattern" (tick). | p. 9, Table II | "pull-request merge time showed no significant increase"; the direction of the estimate and the validation mark are not given. |
| Mechanism: outcome "detection (escaped defects)" (proxies) | Bug-labelled issue share "rose non-significantly from a mean of 5.5% to 7.3%" (median 0.0% both). Bug/fix commits after the immediate rise "declined non-significantly month over month". CI medians: failure 12.2% to 13.8%, success 87.8% to 86.2% (means 29.1 to 27.4, 70.9 to 72.6). Testing and CI: "The validation cohort showed broadly consistent but more pronounced trends." | p. 8 (IV-B2) | Bug-labelled issue counts, the two immediate ITS rises, test share and CI means are recorded; the share 5.5 to 7.3, the month-over-month decline, the CI medians and the validation sentence are not. |
| All three parts: indicator / exposure (how much AI use) | "Repositories had an average of 9.8 chat sessions (median = 2.0) and used an average of 2.1 distinct chat purposes" | p. 6 (IV-A2) | Not recorded (only the totals of sessions and repositories). |
| Premise: neighbour "the size of a change without the number of receivers" | Table I, lines changed in the commit that follows a chat, mean/median by purpose. Total: Code Writing 97,755/1,224; Failure Reporting 16,400/293; Delegation 18,460/1,104; Inquiry 25,246/205; Context 18,931/958; Workflow 10,213/644; Validation 15,835/48. Source: 3,792/88; 2,797/32; 3,342/37; 2,152/7; 2,574/156; 1,982/115; 1,728/0. A level under AI use, with no pre-adoption value. | p. 6, Table I | Only that purpose did not predict size except source churn (p = .001, q = .007), and the overall AI-commit churn. No Table I values. |
| Premise: neighbour "total output per author" (commits are per repository, not per author) | Figure 3, validation cohort after month 0, read off the figure: about 15.5 (+1), 10 (+2), 7 (+3), 6.5 to 8 (+4 to +6), 5.5 to 6 (+7, +8), 1 to 3 (+9 to +12). | p. 7, Figure 3 | Only its peak "about 21" and "a short post-adoption burst followed by a significant decline ... with no number given". |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| All three parts: data and code (and the transparency mark) | "Our replication package includes all scripts and materials." The words "replication package" are a hyperlink to https://anonymous.4open.science/r/vibe_coding_oss-CFE4/ (two link annotations on p. 3, because the words wrap). The address is not printed as text, so `pdftotext` does not show it. | p. 3 (III-A) | "The replication package is mentioned but no location is given, so it was not opened"; "gives no location in v1, so it could not be inspected"; screening item 9 "stated without a location". All three are wrong. |

## 4. Data or code that the source links
- Replication package: https://anonymous.4open.science/r/vibe_coding_oss-CFE4/ (hyperlink, p. 3). The brief does not say it was opened; it says no location exists. Not opened here. It would probably show (inference from "all scripts and materials"; contents unseen): the window lengths and whether PR and issue figures are counts or monthly rates; unique reviewers and commenters before and after (so whether openings per reviewer can be formed); review comments per PR with p-values; PR merge times; ITS coefficients with standard errors; the validation-cohort filter; per-repository AI-session counts.
- Other links (specstory.com, qualtrics.com, news and forum pages in the references) carry no study data.

# P-2026-35

## 1. What was opened and searched
- Original: all 5 pages (SHA-256 2c6176f6..., as the brief names). Full text; Tables 1 and 2, Figures 1 and 2, footnotes 1 and 2, references. No appendix.
- Viewed as images: pages 2, 3, 4 (Figure 2 also enlarged). Pages 1 and 5 read as text.
- Not opened: the analysis scripts, AIDev, DOI links.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| Mechanism: neighbour "approval or merge rates" | Table 2 column "AR early (%)": Copilot 28.1, Devin 33.0, Codex 35.5, Cursor 39.8 (the levels to which the shifts +9.1, +3.8, +1.8, -1.4 pp apply). | p. 3, Table 2 | n, shift and interval for each agent; no early levels. |
| Mechanism: neighbour "approval or merge rates" (agent against human) | The population comparison is not a within-reviewer test: "the per-reviewer calendar split yields only 26 agent-side reviewers with sufficient data in both periods". | p. 3-4 (3.5) | Quotes "this is a population-level comparison" and not a "within-reviewer paired test"; the count of 26 is not recorded. |
| Mechanism: neighbour "approval or merge rates" (cross-agent check) | "only 1-2 reviewer-agent pairs overlap for direct within-reviewer, within-agent comparison". Also stated without any statistic: "a reviewer who becomes more approving of Copilot PRs also tends to become more approving of Devin and Codex PRs." | p. 3 (3.4) | Means over 75 pairs and "underpowered"; neither the 1-2 overlap nor the per-reviewer claim. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| Mechanism: neighbour "approval or merge rates" | "52% of reviewers showed a positive ΔAR ... while only 28% became less approving and 20% showed no change" (the rise is an aggregate). | p. 2 (3.1) | A finding's heading reads "Higher approval rate in each reviewer's later reviews". The next finding gives 52/28/20, so the body is right and the heading is not. |

## 4. Data or code that the source links
- Analysis scripts: https://anonymous.4open.science/r/reviewer-behavioral-shift-FE86 (footnote 2, p. 5). The brief says they were not opened (proxy refused on 2026-12-21). Not opened here. They would probably show (inference): the decile mapping; how human PRs were selected; early and late means of comments and words; comments by review outcome; latency per review round; possibly reviewers and reviews per reviewer per month, which the paper does not give.
- Data: AIDev is cited as reference [5] (arXiv:2507.15003), with no separate data link. It would probably allow counts of PRs and reviews per reviewer per month; not opened.

# P-2026-38

## 1. What was opened and searched
- Original: all 14 pages (SHA-256 2e228e9a..., as the brief names). Full text; Tables I to VIII, Figures 1 to 3, footnotes 1 to 8, acknowledgements, references. No appendix.
- Viewed as images: all 14 pages; Figures 2 and 3 also enlarged.
- Not opened: the replication package and every other link.

## 2. Not in the brief

Values read off figures are approximate. WAI = AI allowed, NAI = not allowed.

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| Mechanism: prediction (a response scales with volume of content) | Lines of Code shows no association with implementation time (estimate -0.00, CI [-0.00, 0.00], p = 0.633) or with answering time (0.00, [-0.00, 0.00], p = 0.189). Main effects, printed to two decimals; LOC is not defined as accepted AI content. | p. 9, Table VI; p. 11, Table VIII | LOC is recorded only for correct answers (OR 1.00, p = 0.529). |
| Mechanism: outcome (comprehension; time spent answering, which is after the task and not checking time) | "BSc students were the only ones for which we did not observe an increase in the response time ... For Researchers and Professional developers, the increase in answering time was instead quite noticeable." Figure 3 medians, minutes, WAI/NAI: BSc about 10/11; MSc 15.5/14.7; researchers 15.8/10.6; professionals 13.6/10.9. No test by category. | p. 10, Figure 3; p. 11 | Overall medians (14/11) and models only; nothing by category. |
| Premise: neighbour "total output per author" | Completeness medians by category, WAI/NAI, Figure 2: BSc about 80/38; MSc 80/10; researchers 86/54; professionals 85/37. "All of them experienced a significant increase in completeness and a reduction in the implementation time"; "professional developers benefited more ... as compared to BSc students". No test by category is printed. | p. 8, Figure 2 and text | Overall and D4 figures only; the sentence on all categories appears only among the text inconsistencies. No category values. |
| Mechanism: neighbour (time to write); outcome (active time) | Implementation-time medians by category, WAI/NAI, Figure 2: BSc about 42/47; MSc 40/47; researchers 53/72; professionals 39/69 minutes. | p. 8, Figure 2 | Overall medians 43/63 only. |
| Mechanism and premise: period checks on the outcomes and on output | Treatment x Session: completeness p = 0.337, implementation time p = 0.142, answering time p = 0.124. Session 2 main effects: completeness +8.56 [1.78, 15.34], p = 0.014; answering time -0.18 [-0.29, -0.07], p = 0.002. | p. 9, text and Table V; p. 11, text and Table VIII | The treatment estimates of the interaction and session-1 models are recorded; the interaction p only for correct answers (0.473); the session effects not. |
| Mechanism: measurement of the outcome | The replication package shows "no relevant differences in the number of questions for the WAI and NAI treatment" (valid questions). | p. 7 | Average 7.6 and range 4 to 9; nothing by treatment. |
| Mechanism: unit of the answering-time response | The model has "the number of valid questions included as an offset", "effectively modeling the average time per question". | p. 7 | "log-scale estimate 0.18"; does not say it is time per question. |
| Mechanism: measurement of time | Logistic model of who had time logs: each further year of experience raised the odds (OR = 1.83); "treatment assignment was not associated with inclusion". | p. 12 | Only that 53 of 69 have time data, because 16 students stopped the plugin. |
| All parts: exposure and comparator | The setting of each participant was "double-checked ... by the experimenters present in the room, who also monitored the task execution" so that NAI participants did not use AI tools. | p. 4 (II-B) | That AI was forbidden in NAI and two users were excluded; not the monitoring. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| Premise (output per author) and mechanism (loss against amount) | For D4: "this is the task for which we observed the strongest help given by AI". No completeness gain is printed for any other task; Table V's "Task: D4 22.50" is a main effect on the level across treatments, not a gain. The MSc category (tasks D4 and E4) shows a median gap of about 70 in Figure 2, above D4's 57.5 (100 against 42.5). Medians do not add, so this does not show that another task gained more. | p. 8-9; Figure 2; Table V | Repository interpretation states as a descriptive result that "the task with the largest completeness gain had the largest loss". This is the authors' statement, which the printed per-task numbers cannot check; it should be attributed to them. |

## 4. Data or code that the source links
- Replication package: https://github.com/seart-group/productivity-ownership-study (reference [11], p. 14; cited on p. 2, 3, 5, 6, 7, 11). The brief says it was not opened (refused). Not opened here. By the paper it holds task descriptions, checklists, scripts and prompts, an "Experiment reporting" document, the distribution of valid questions per task and cohort, editor-switch boxplots and Q-Q plots, and "study material and data". It would probably show: lines of code per submission by treatment (the paper says only "usually larger"); completeness and correct answers per task, including E4; values by category; answering time per question.
- Other links are tools and documentation (references [1], [2], [14] to [21]).

# 5. What I could not decide
- P-2026-34: whether the PR and issue figures (5.1 to 6.3 and others) are raw counts over unequal windows or normalized values. "Raw volume" (p. 8) points to counts; "normalized measures where appropriate" (p. 4-5) and Table II's "rate" point the other way. The package would settle it.
- P-2026-34: "active-contributor share" and Table II's "Contributor concentration" (down) may be the same quantity under two names; the paper does not say. It is outside the three parts' fields.
- P-2026-34: whether Figure 3's commit counts, per repository and not per author, belong to any named neighbour. Listed with that limit.
- P-2026-38: whether category-level figures without tests, read off boxplots, need to go into the brief; listed because they concern a named neighbour or response.
- P-2026-38: the Lines of Code intervals are printed as [-0.00, 0.00] and [1.00, 1.01], so their precision against any meaningful size cannot be judged without the data or the unit of the coefficient.

# 6. What I could see of earlier judgments
I saw no direction, reason code or strength of any row of these three sources. Visible, and not used:
- The occurrence record, "Sibling measures" items 11 and 12 and the paragraph "No measure at this handoff ...": states what measures P-2026-34, P-2026-35 and P-2026-38 have or lack for that part. The same record says that the rule text gives this very part with the verdict `Provisional support` as an example (a part's verdict, not a row's label).
- P-2026-34 brief, "Repository interpretation": PR openings "is the direction of more change arriving for review"; the survey is "not a measure of comprehension".
- P-2026-35 brief, "Repository interpretation": "this study models experience and not volume"; "what habituation predicts".
- P-2026-38 brief, "Repository interpretation": "One descriptive result bears on the idea that understanding falls as the amount of content rises".
- All three briefs: source-strength marks of the study itself (checklist), and notes that rows exist in the premise and mechanism matrices, with "[passage removed]" where labels stood.
- The briefs name `claude-sonnet-5-6` (my model) as their independent reviewer (all three), and the occurrence record names it as a labeller. I have no memory of those sessions.
- Background copied into this session mentions a maintainer decision about texts on an experiment with 54 students; it states no label and I did not connect it to any of these sources.

Model ID: claude-sonnet-5-6
