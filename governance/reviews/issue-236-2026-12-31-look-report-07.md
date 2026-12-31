# Issue #236: what the briefs of P-2026-05, P-2026-10, P-2026-11, P-2026-15, P-2023-03 left out, report 7 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# Look 7: what the briefs leave out (HUM-3 mechanism; five sources)

Date: 2026-12-31. No label is given and nothing below says whether a result supports a hypothesis. "Figure estimate" means a value read by eye from a plot; it is approximate and the source does not print it.

# P-2026-05

## 1. What was opened and searched
Original arXiv 2601.20245v2, 31 pages: all text by `pdftotext -layout`; Figures 1-27 and Tables 1-7 viewed as page images; appendices included. Brief read first. Code, transcripts, preregistration and library documentation not opened.

## 2. Not in the brief
| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| HUM-3 mechanism; exposure (time), neighbour (time to write) | AI participants "spent much less active time on the task"; "Time spent coding shifted to time spent interacting with AI and understanding AI generations". Within each condition higher active time goes with a lower quiz score. Reading or checking time is not measured separately; no test. | p12; §6.3 and Fig 16, p18 | Nothing on active time |
| Same | Participants spent "up to 11 minutes composing AI queries in total"; single queries up to about 6 minutes. | p12, p14, Fig 12 p15 | Nothing |
| Exposure (volume received) | Of 25 AI participants, 16 used the assistant to generate code, 4 asked only for generation, 21 asked explanation questions; queries: explanation 79, generation 51, debugging 9. | p14; Table 3, p16 | Only that the AI arm was offered and encouraged to use the assistant |
| Outcome (later understanding) | Quiz by subarea, figure estimates, AI vs No AI: debugging ~38% vs ~59%; conceptual ~47 vs ~63; code reading ~57 vs ~67; Task 1 items ~52 vs ~66; Task 2 items ~45 vs ~60. The text names debugging as the largest gap and code reading as the smallest. Exploratory, no tests. | Fig 8 and text, p11 | Only that the domain breakdown is exploratory |
| Outcome and neighbour (task time) | Group means, figure estimates: quiz AI ~50% (CI ~42-59), No AI ~65% (~59-72); task time AI ~23.0 min (~20.7-25.5), No AI ~24.7 (~21.7-27.6). | Fig 6, p10 | No group means; says intervals are not tabulated |
| Outcome by experience | Figure estimates, quiz AI vs No AI: 1-3 years ~49 vs ~55; 4-6 years ~49 vs ~70; 7+ years ~51 vs ~64. Time at 1-3 years ~22 vs ~33.5 min. The text says the control group scored higher at every level; no tests by level. | Fig 7, p10; text p11 | Nothing |
| Outcome by use pattern | Mean quiz score / minutes: generation-then-comprehension 86% / 24 (n=2); hybrid code-explanation 68% / 24 (n=3); conceptual inquiry 65% / 22 (n=7); AI delegation 39% / 19.5 (n=4); progressive reliance 35% / 22 (n=4); iterative AI debugging 24% / 31 (n=4). The abstract says three patterns "preserve learning outcomes". Post hoc, small groups. | Fig 11, p13; abstract | Names six patterns, gives no numbers |
| Outcome; neighbour | Share of debugging queries goes with longer task time (r=0.43, p=.033) and lower quiz score (r=-0.41, p=.043); total queries r=0.35 (p=.088) and r=-0.22 (p=.293). | p14; Figs 18-19, p27 | Nothing |
| Neighbour (self-report) | Self-reported learning (7-point), figure estimates, AI ~4.1 vs No AI ~4.85; the text says the control group reported higher learning. Enjoyment ~5.3 vs ~5.8. Task difficulty (5-point) ~2.7 vs ~3.3; quiz difficulty ~3.7 vs ~3.8. | Figs 9-10, p12; p11 | No values |
| Exposure (checking), self-report only | AI participants wrote that they "didn't read the Trio library intro and code examples as closely" or wished they had paid more attention. Qualitative. | §6.4 and Table 6, p18 and p26 | Nothing |

## 3. Wrong or imprecise in the brief
| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| Neighbour (errors during work) | Table 4 counts all errors encountered; the text and Figures 14-15 say they include syntax errors as well as Trio errors. Per-task medians also differ (Task 1 and Task 2: 0 with AI, 2 without). | p12; Table 4, p17; Figs 14-15 | "Encountered runtime errors", median 1 vs 3 |
| Pilot D figures (quiz outcome; task time) | The text gives d = 1.11 and d = 1.7 and cites Figure 5, but the treatment-effect panel of Figure 5 plots about 1.0 and 1.3 (figure estimate). Text and figure disagree inside the source. Figure estimates of means: time ~22 vs ~30 min, quiz ~42 vs ~59. | p9, Fig 5 | Quotes the text values "(Figure 5)"; does not note the disagreement |

## 4. Data or code that the source links
- https://github.com/safety-research/how-ai-impacts-skill-formation : the brief says it was inspected at a named commit (52 annotated transcripts with task times and observations; no quiz scores). Not opened by me. The transcripts would probably show per-participant query, paste and reading times and how much generated code each person received, which the paper does not tabulate.
- https://osf.io/w49e7 (preregistration): the brief records HTTP 403, so not opened. It would probably show which outcomes were planned.
- Library documentation links are not study data.

# P-2026-10

## 1. What was opened and searched
Original arXiv 2604.18538v1, 22 pages: all text; Figures 1-4 and Tables 1-4 viewed. Online appendices and the Zenodo deposit not opened.

## 2. Not in the brief
| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| Exposure (checking time) | Participants "were instructed to use any extra time to study their solutions with their teammate" if the four tasks were finished in under 20 minutes. | §3.5, p8 | Records the instruction to "balance productivity and understanding", not this one |
| Exposure (checking time), differs between arms | Copilot sessions left "plenty of time for passive studying"; human pairs "sometimes finished late or with little time to review and consolidate"; with Copilot "participants rarely needed additional time". No minutes are reported and study time is not measured. | §5.2, p16; §5.5, p17 | Only that AI teams finished faster |
| Outcome (share covered by automated checks) | Each task came with a testing file (Pytest) and the IDE was set up to run and test code, in both conditions. | §3.2, p6 | Nothing |
| Outcome (later performance) | Score distributions, figure estimates of medians: Session 1 human ~82, AI ~90; solo retest human ~88, AI ~77; the AI-condition retest distribution has a second mode at low scores (about 20-45). The score includes time left. | Fig 3b, p11 | No medians or distribution |
| Outcome (model values) | Human-condition constants: retest change -2.65, CI [-15.74, 10.34]; retest score 71.65 [59.40, 83.81]. Weaker-teammate retest difference CI [-30.46, 18.96], g = -0.20; stronger g = -0.28. | Table 2 | Gives B and p values; no constants, no CI for weaker teammates |
| Outcome (understanding); self-report | Unfavourable: k12 "didn't even think about the task" when pasting it to the AI; k15 said Copilot often removed the need to think; k7 reported a limited ability to think. Favourable to the human partner: k8, better understanding between the two people. Favourable to AI: k1 and k15 said it helped them understand code. | §4.1, p10; §4.2, pp11-12 | No participant reflections on understanding |

## 3. Wrong or imprecise in the brief
none. (The derived sentence "not a much lower retest level" rests on the model estimate; the Figure 3b medians in section 2 differ by about 11 points. This is a gap rather than an error.)

## 4. Data or code that the source links
- https://doi.org/10.5281/zenodo.19665253 : the brief says it was not opened. The paper lists study materials there (screening tasks, task folders, questionnaires); whether per-participant data are included is not stated. It would probably show the test files, not the time each team had left.
- github.com/openai/human-eval: source of the tasks, not study data.
- A video link is marked as removed for review.

# P-2026-11

## 1. What was opened and searched
Original arXiv 2604.19931v1, 12 pages: all text; Figures 1-6 (including the two the brief did not read, 5 and 6) and Tables 1-2 viewed. Linked dataset not opened.

## 2. Not in the brief
| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| Outcome (later understanding: delayed diagnosis) | The post-test was taken "at the end of the course", after the hint tasks of weeks 1-2 in a four-week course, and assessed knowledge of data manipulation, "particularly debugging skills". | pp4-5 | Item counts only; neither timing nor debugging content |
| Exposure (what was checked) | Each assignment showed one incorrect solution taken from earlier learners, next to a correct one. | pp4-5 | "buggy code" |
| Exposure (volume received) | GPT-hints averaged 685 characters (SD 125) in Week 1 and 619 (SD 168) in Week 2; final student hints 450 / 372 / 305 and 370 / 298 / 246 characters by condition (order as in the table). | p6; Table 1, p7 | Nothing |
| Exposure (time) | Week 2 median minutes 10.12 / 10.30 / 12.73 (order of Table 1). The p = 0.02 of Week 1 is a three-group test. Time for writing the first hint and for reviewing the GPT-hint "could not" be measured separately. | Table 1, p7; p10 | Week 1 medians; Week 2 only as p = 0.35 |
| Outcome (detection) | Students in both AI arms "struggled to identify mistakes that were not identified in the GPT-hint"; most of them missed one trivial mistake (rounding to 5 decimals). | p9 | Nothing |
| Outcome (detection); exposure (checking) | About 17% of AI-assistance students "appeared to disregard the GPT-hint despite viewing it", missing mistakes that it explained. | p8 | Has 17% negative influence and 20% never viewed, not this second 17% |
| Outcome (hint quality), null side | About 34% of AI-assistance hints showed no negative influence; 32% of Deferred hints showed no major quality difference after revision. | p8 | Gives the negative and improved shares only |
| Outcome (hint quality), distribution | Figure estimates of the share rated 1..7: Baseline .46, .05, .085, .12, .12, .12, .035; AI .25, .08, .145, .105, .185, .185, .05; Deferred .125, .07, .16, .25, .18, .14, .07. Share rated 6-7: AI ~.235, Deferred ~.21. | Fig 5, p7 | Figure not read |
| Neighbour (self-report) | Agree or strongly agree, figure estimates, Baseline / AI / Deferred: would engage again ~93 / 81 / 69%; helpful for debugging ~93 / 81 / 83%; for data manipulation ~78 / 79 / 59%. "Think critically about ChatGPT responses": AI ~78%, Deferred ~90%. | Fig 6, p9 | Figure values not read |

## 3. Wrong or imprecise in the brief
| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| Comparison groups for the delayed outcome | p = 0.09 is the difference in pre-test scores of the 62 students who took the post-test ("these students"), not of all 97. | p7 | "full-sample pre-test differences marginal (p = 0.09)", in the findings and under Selection |
| Self-report | On debugging the Deferred bar is not below the AI-assistance bar, and on thinking critically about ChatGPT responses it is above it; it is lower on engaging again and data manipulation. | Fig 6, p9 | "the Deferred condition was perceived less positively" |

## 4. Data or code that the source links
- https://tinyurl.com/25xvsjpn (footnote 2: hints dataset, rubric, task instructions, GPT-4 prompts): the brief calls it an OSF record and says it was not opened; the redirect target cannot be checked without the network. It would probably show the hint texts, their lengths and the incorrect solutions; test scores and times probably not.
- A Python documentation link is not study data.

# P-2026-15

## 1. What was opened and searched
Original arXiv 2609.21194v1, 17 pages: all text; Figures 1-9, Tables 1-7 and Appendix A viewed. Searched the text for data, code and repository links.

## 2. Not in the brief
| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| Outcome (delayed recall of lines) | At 48 hours accurate line recall 65% (17/26) without AI, 45% (13/29) with AI; no recall 4% (1) vs 41% (12). Immediately, no recall 4% (1) vs 24% (7). Descriptive. | §4.2.1 and Fig 4, pp8-9 | Immediate accurate recall only |
| Outcome (nature of the delayed test) | The same instrument was used twice; the advertisement announced a 48-hour follow-up and participants were reminded of it after the first recall test. The delayed test was not a surprise or held-out one. | p4 | Does not say it was announced |
| Exposure (time), neighbour (time to write) | Minutes, mean / median, No AI vs AI: Task 1 3.9/3.8 vs 4.0/3.3; Task 2 8.8/6.4 vs 6.4/4.4; Task 3 11.4/9.2 vs 5.9/5.5. No test reported. | Table 3, p7 | Totals only |
| Exposure (checking time) | Three AI participants completed Task 3 in under 60 seconds; the authors write of "little deliberation". | p7, §5.2 p12 | Nothing |
| Exposure (how output was used) | The 15 who pasted instructions or starter code into ChatGPT were also "accepting the solution from ChatGPT". | p13 | The partial quote stops before these words |
| Neighbour (self-reported effort) | No AI effort rose at Task 2 (β = 1.31 [0.39, 2.22], p = .005) and Task 3 (β = 1.13 [0.22, 2.05], p = .015); group F(1,53) = 5.14, p = .027; group by task F = 4.46, p = .014. | pp8-9, Fig 5 | Says effort rose, without these values |
| Physiological measure (load) | An exploratory contrast at Task 3 found smaller pupil diameter with AI (β = 0.04 [0.002, 0.081], p = .039). | p9 | Pupil reported only as not significant |

## 3. Wrong or imprecise in the brief
none.

## 4. Data or code that the source links
none found. The survey instrument is appended; no data or code repository is linked.

# P-2023-03

## 1. What was opened and searched
Original arXiv 2302.07427v2, 23 pages: all text; Figures 1-11 (including 10 and 11, which the brief did not read) and Tables 1-2 viewed; appendix task tables (A-E) and reference pages looked at as page thumbnails and headings, not read item by item. Repository not opened.

## 2. Not in the brief
| Part and field | What the original says | Where | What the brief says now |
|---|---|---|---|
| Outcome (later unaided performance), high prior competency | Codex (n=16) vs Baseline (n=18), retention test: authoring 86 vs 63 (p=.011, d=0.95); modifying 71 vs 49 (p=.015, d=0.90); multiple-choice 65 vs 44 (p=.014, d=0.93). Immediate: 81 vs 76 (p=.566); 82 vs 76 (p=.418); 71 vs 53 (p=.011). Exploratory subgroup, many tests. | Fig 10, p12 | "Subgroup test statistics are in Figure 10 only (not read)" |
| Same, low prior competency | Codex (n=17) vs Baseline (n=18), retention: 34 vs 36 (p=.805); 26 vs 21 (p=.569); 24 vs 25 (p=.856). Immediate: 43 vs 50 (p=.505); 38 vs 42 (p=.758); 28 vs 31 (p=.706). | Fig 10, p12 | "nearly similar performance levels", no numbers |
| Same figure, pre-test and training | High: pre-test 86 vs 83 (p=.332); training authoring 90 vs 59 (p<.001), modifying 81 vs 73 (p=.179), multiple-choice 66 vs 55 (p=.110). Low: training authoring 71 vs 29 (p<.001), modifying 52 vs 44 (p=.311), multiple-choice 33 vs 36 (p=.617). | Fig 10, p12 | Not given |
| Outcome (checks on the learner's output, human) | Researchers graded each training submission live, returned or accepted it with personalised feedback, and the learner fixed it before going on. Feedback per task 0.33 vs 0.31 (p=.805); direct hints 2.9 vs 3.7 (p=.25); length 65.8 vs 67.5 characters (p=.60). | §4.1.2, pp6-7; §5.1, p8 | Nothing about this checking |
| Exposure (checking by the receiver) | Apart from the 32% of tasks where the prompt was written with almost no effort, learners "almost always actively tested the AI generated code before submission". No count given. | §6, RQ1, p12 | Nothing |
| Exposure (volume and use) | Share of tasks with generator use by topic 48 / 61 / 75 / 84 / 85%; fully generated 36 / 34 / 38 / 60 / 52%; 1.21 uses per task (SD .66); final solution 63% similar to generated code (SD 42); 10 of 33 used the copy-the-whole-task pattern on fewer than 4 of 45 tasks, 14 of 33 on more than half; 12.9% broke the task into subgoals. Lines of generated code are not measured. | Fig 8 and text, p10 | Has 49%, 32% and 26.5% only |
| Neighbour (time, errors after AI-assisted work) | No meaningful difference in completion time or error rate on the immediate post-test; similar completion times at retention. | §5.2, p11 | Retention error results only; no completion-time results for either post-test |
| Outcome (analysis set) | Evaluation tasks were excluded for topics where the learner progressed less than 50% in training. | §5.2, p11 | Nothing |
| Neighbour (during AI-assisted work) | Training multiple-choice 48.8 vs 45.2% (p=.510), arrays 37.6 vs 10.5% (p=.001). Documentation access on authoring 22.1 vs 54.3% (p<.001), on modifying 13.4 vs 17.7% (p=.129). Syntax errors 0.87 vs 1.67 (p=.001). | §5.1, pp8-10 | Not given |
| Neighbour (time to write) | The training times (210 vs 361 s) are active time: gaps of inactivity over one minute are removed. | §4.4, Table 2 | Gives the times without saying they are active time |
| Outcome (understanding), self-report and qualitative | Perception items include feeling confident without Codex and learning after using it; P18 reports never getting an explanation of why the generated code was what it was. | Fig 11 and §5.4, p12 onward | Stress and eagerness only; Figure 11 not read |

## 3. Wrong or imprecise in the brief
none that changes a field. (Inside the source only: the Figure 10 caption speaks of completion rate by group while the figure shows correctness; Figure 9 prints p=.093 where the text has p=.092.)

## 4. Data or code that the source links
- https://github.com/MajeedKazemi/coding-steps (p3): the brief says the source code of the study environment is public and records it from the paper; it does not say the repository was opened. It would probably show the application and task definitions; participant logs or scores probably not.

# 5. What I could not decide
- Whether values read by eye from figures count as results the brief should record; they are listed and marked as estimates.
- Whether "active coding time" (P-2026-05), time on task (P-2026-15) or spare time (P-2026-10) is the record's "checking time available to that receiver". None of them is a measured checking time, and a limit on a whole task is not one.
- Whether self-reported difficulty, effort or workload belongs to the neighbour "self-reported review burden"; it concerns task work, not review.
- Whether hint quality in P-2026-11 counts as a detection outcome, or only the mistakes identified or missed.
- What the P-2026-11 tinyurl link resolves to.
- Whether the P-2023-03 live grading is a "human check" in the record's sense: it was done by researchers on learners' work, not by the receivers.

# 6. What I could see of earlier judgments
No label of any row of these sources was seen. Seen and not used:
- A background note in my session said that the coordinating session chose an option on a card about three edits to texts on an experiment with 54 students. It gives no row label.
- The briefs carry "[passage removed]" markers; P-2026-11 says it was named in card text "(mechanism, self-check)" and has a matrix row; P-2026-15 says a HUM-3 card cell repeated "recall of one's own code" and was corrected; the P-2023-03 and other briefs keep their own repository interpretations (for example, P-2023-03: counters a universal claim that AI use harms novice learning).
- The preregistration record names registered sources already known for the part.

Model ID: claude-sonnet-5-6
