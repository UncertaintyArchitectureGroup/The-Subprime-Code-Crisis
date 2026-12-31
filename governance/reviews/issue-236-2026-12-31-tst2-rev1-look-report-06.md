# Issue #236: what the briefs of P-2026-07, P-2026-09, P-2026-18, P-2026-13 left out for REV-1 and TST-2, report 6 of 8 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the look at the originals that the rule *What a brief leaves out* of `governance/hypothesis-evaluation.md` asks for before a matrix is labelled, here for the rows of TST-2 and of the two parts of REV-1. A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-tst2-rev1-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-tst2-rev1-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-07

## 1. What was opened and searched

- Read the brief `evidence/primary/2026-du-llm-static-false-positives.md` in full, then the original (arXiv 2601.18844v1, 12 pages).
- Text of all pages with `pdftotext -layout`, including the reference list.
- Viewed as images: pages 5, 6, 7, 8 (Tables 2-4) and 9 (Figure 3, at 150 dpi). Figures 1 and 2 and Table 1 were read in the text, and Figure 2 also on the page 6 image.
- The paper has no appendix. The replication package was not opened.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
| --- | --- | --- | --- |
| TST-2, N2 (false-alarm burden) and N1 | Precision, F1 and FPR_P for every method. LLM4SA precision .63/.68/.85/.77, F1 .72/.70/.74/.81 (GPT-4o/Claude/Qwen/DeepSeek). LLM4PFA precision .93/.83/.93/.84, F1 .83/.85/.86/.85. Standalone prompting precision .26-.46. Devign, ReGVD, LLMAO, LineVul precision .35/.26/.22/.00 | p. 8, Tables 2 and 3 | No precision, F1 or FPR_P. Accuracy appears only as the low of 0.40 for basic prompting (and Devign 0.44) and in Figure 3 by bug type. |
| TST-2, N1 | "their capacity to discover new bugs remains bounded by the detection capabilities of static analyzers themselves" | p. 10, §5.1.1 | Absent. |
| TST-2, comparator (actual checking) and what detection is held to | The two-round manual inspection is the routine process: "this review phase is part of Tencent's routine code review workflow", and its records are the ground-truth labels. BkCheck is "a critical gated check-in by scanning each commit". | p. 4, §3.1; p. 6, §4.2 and Figure 2 | "labelled in two manual rounds (developers, then reviewers, seniors for disputes)". It does not say that these rounds are the actual checking itself, so its detection on these alarms is the reference by construction (my inference). |
| TST-2, exposure (elements 1 and 3) | LLM4SA gives the model "extensive code context surrounding the reported sink (e.g., callers, callees, and hundreds of lines of relevant code)". LLM4PFA "integrates static analysis-derived path constraints with agent-driven, context-aware reasoning" to judge source-to-sink reachability. Few-shot examples "were manually constructed". | p. 5, §3.2; p. 10, §5.2 | The methods are named only ("two hybrid techniques, LLM4SA and LLM4PFA"). |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| TST-2, N3 (machine time) | Time per alarm over all methods is 2.1-109.5 s. LLM4PFA is 12.6-58.3 s. | p. 8, Table 4 | "Machine time is about 10× to 95× below the 600-1,200-second interview estimate". This holds for LLM4PFA only (600/58.3 to 1,200/12.6), and the sentence does not say so. Over all printed methods the ratio is about 5.5× to 570× (my calculation). |
| TST-2, N1 (whether true bugs were lost before the evaluation) | "it is highly unlikely that true positives were inadvertently discarded" stands in the paragraph on manual review (labelling), before the sentence on unresolved warnings. The dataset filtering is a separate paragraph on p. 4 and carries no such assurance. | p. 4, §3.1 | "unresolved or context-incomplete cases were removed, and §3.1 asserts 'it is highly unlikely that true positives were inadvertently discarded'". This reads as a statement about the removed cases. |

## 4. Data or code that the source links

- Replication package, reference [43]: https://github.com/LLM4SFPR/static-bug-false-positives-reduction-in-practice. The brief mentions a replication package (in its strength section) but gives no link and does not say whether it was opened. It was not opened here.
- What it would probably show: the paper says it holds "all methods and detailed results", the code, the prompts and the interview questions, and that the dataset is not released. It may give recall by bug type, results for all four models by type and results per run. None of these is in the paper.

# P-2026-09

## 1. What was opened and searched

- Read the brief `evidence/primary/2026-armesto-orchestrated-delivery.md` in full, then the original (arXiv 2603.20028v1, 18 pages).
- Text of all pages with `pdftotext -layout`, including Appendices A and B (Tables 6-12).
- Viewed as images: pages 2, 3, 9, 10 (Figures 1-3; Figure 1 also enlarged). Pages 9-11 were rendered at 150 dpi but Figure 4 was checked from the text layer only (its twelve ratios agree with Tables 6-8).
- Table sums recomputed by script. No footnotes found.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
| --- | --- | --- | --- |
| REV-1, capacity (element 2); TST-2, effort | "Traditional team = {1 architect, 2 backend, 1 frontend, 2 QA}" (6 people). "Agentic team = {1 senior architect, 2 junior AI operators, 2 junior QA}" (5 people). These are staffing scenarios, "not direct labor-hour logs". No reviewer role or review time is listed. | p. 6, §3.3 | Says effort is modelled from staffing scenarios. Gives no team composition or headcount. |
| REV-1, waiting and N3 | The measured stages are S = {Analysis, Planning, Implementation, Validation}. PR review (added in V4) is not a stage and has no duration or effort of its own. | pp. 6 and 11 | Lists the stages (deployment excluded) but does not say that review time is not measured. |
| REV-1, (b) quality; TST-2, N4 and leave-one-out | Table 11 also gives the issue-load ratio (V4/traditional): all projects .260; without Bank .255; without ACAS .291; without Mortgage .256 | p. 17, Table 11 | Records only the duration ratio and the coverage gain from Table 11. |
| TST-2, N3 (checking time); REV-1, rework proxy | Validation weeks for Bank/ACAS/Mortgage: traditional 2.0/4.0/1.5; V3 1.5/2.0/1.0; V4 1.0/1.5/0.8. Sums from the tables: 7.5, 12 (V1), 12 (V2), 4.5 (V3), 3.3 (V4). | p. 15, Tables 6-8; p. 11, Figure 4 | Gives the V1 and V2 values against baseline. For V3 and V4 it says only that they "shortened every stage" (Repository interpretation). |
| TST-2, exposure (elements 1 and 3) | V1 had "limited integrated validation or repository-native review". V2 is "CLI-orchestrated delivery pipelines for context preparation, implementation, and validation". Figure 1: acceptance criteria are created in planning ("define done before code"), validation is "check against task acceptance criteria", and the tool execution layer does "edit, test, migrate, validate". The paper does not say who writes the criteria or whether a person or a tool decides in validation. | p. 4, Table 1; p. 2, Figure 1 | "V2 (CLI-orchestrated pipelines), V3 (... acceptance-criteria validation)". Nothing on validation in V1 or V2, on where the criteria come from or on who validates. |
| REV-1, N1 (human review) and (c) ownership (description only) | Figure 1 shows a human "Reviewer" and a "PR / review loop", and "centaur = human-agent co-execution and shared responsibility". No share or depth of review and no ownership measure is reported. | p. 2, Figure 1 (text is inside the image) | "code review ... hybrid human-agent execution". The brief's header notes figures were seen only as captions. |
| TST-2, exposure contrast and the rival "tool or model improvement" | "Across V1 through V4, multiple things can change at once: model capability, prompts, context-construction procedures, workflow maturity, review habits, and operator skill." | p. 12, §5.1; p. 13, §6 | "confounded with learning, time and backlog changes". Model, prompt and review-habit changes are not named. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| REV-1, (b) quality; TST-2, N1 | Pre-validation counts exist "For V4 only". The paper nevertheless says §4.5 shows that "review-stage containment increases in V4", with no count for any other configuration. It also says V4 moves discovery to review "where rework is usually cheaper" (rework not measured) and that review "likely diverts some issues". | p. 5, §3.2; p. 10, §4.3; p. 11, §4.5; pp. 13-14, §6 | "V4 review containment (Table 12). About half ... were contained". It does not say that only V4 has the count, so that 51% is a level with no comparison. Per project 50.0%, 52.1%, 47.8% are also absent. |
| REV-1, (b) quality; TST-2, N4 | ACAS V2 issue load is 8.00 per 100 tasks, equal to its baseline of 8.00. Bank and Mortgage are higher. | p. 16, Table 9; Figure 3 | Repository interpretation: V1 and V2 "raised validation-stage issue load relative to the traditional baseline". This is true of the portfolio (as the findings bullet says) and of V1 in every project, not of V2 in ACAS. |

## 4. Data or code that the source links

None. The text has no data or code link (searched for URLs and availability statements; the only link annotation in the PDF is to arXiv). The brief says that data availability is not stated.

# P-2026-18

## 1. What was opened and searched

- Read the brief `evidence/primary/2026-tufano-spec-driven-test-generation.md` in full, then the original (arXiv 2608.17177v2, 11 pages).
- Text of all pages with `pdftotext -layout`; reference list skimmed for links.
- Viewed as images: pages 4, 7 (Table 2, Figures 2 and 3; figures also enlarged), 8 (Table 3) and 9 (Table 4). Figure 1 (overview) and Listing 1 were read in the text only.
- The paper has no appendix.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
| --- | --- | --- | --- |
| TST-2, exposure (contrast between the arms) | "both the baseline and spec-driven agents are permitted to freely create and iterate on temporary auxiliary files during their run, such as markdown specifications (.spec.mds), task lists, and scratchpads" | p. 5, §4.3.1 | "The baseline writes a test suite directly." Nothing says the baseline was allowed to write specification files. |
| TST-2, N1 (distribution of detection) | Bugs at 0% or 100% detection across runs: baseline 59 of 90 (65.6%), spec-driven 52 of 90 (57.8%), "by shifting several previously undetected (0%) bugs into the intermediate region" | p. 6, §5.1.2 | Absent. |
| TST-2, N1 (per-budget values) | detect@2 45.3% [36.2, 54.6] against 51.3% [42.2, 60.3], p = 0.4545; detect@3 49.4% against 56.6%; detect@4 51.8% [41.8, 61.8] against 60.5% [50.7, 70.0]; detect@1 intervals [28.4, 45.3] and [32.9, 49.3] | p. 7, Table 2 | Gives the differences and p-values in part, not the levels or intervals at k = 2 to 4. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| TST-2, N2 (false alarms) | pass@k is the rate at which "the entire generated test suite compiles and passes on the fixed code". Baseline against spec-driven: 94.4/94.2% (k = 1), 98.0/97.8, 98.4/98.3, 98.7/98.7, 98.9/98.9. No test is printed. A suite that does not pass on fixed code includes compile failures as well as failing tests. | p. 5, §4.4.1; p. 6, Table 1 | Records "about 94%" and "98.9%", but says "False alarms on correct code other than the fixed version were not measured" and lists "false-alarm rates" as not established. It does not say that Table 1 is a (mixed) measure of suites failing on the correct code, about 6% per single run in both arms. |
| TST-2, exposure (element 1: where the contract comes from) | The agent cross-references "docstrings, comments, existing tests, and caller-site API usage patterns"; in Phase I it is "actively discovering additional relevant tests across the codebase". The evaluation removes only the target's own test suite. | pp. 2-4, §2, §3.1, §4.3 | "whatever repository text it finds (requirements, docstrings, comments, call sites)". Existing tests elsewhere in the repository are not named. |

## 4. Data or code that the source links

None for this study: no data, code or prompt link. (The only URLs are the DOI and links in the reference list.) The brief says that nothing is released.

# P-2026-13

## 1. What was opened and searched

- Read the brief `evidence/primary/2026-kaufman-llm-assertion-judgment.md` in full, then the original (arXiv 2607.08885v1, 12 pages).
- Text of all pages with `pdftotext -layout`, including the reference list.
- Viewed as images: pages 5, 7, 8 (Figures 5 and 6; page 8 also at 200 and 250 dpi) and the Figure 4 half of page 6. Figures 1-3 were read in the text only.
- The paper has no appendix.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
| --- | --- | --- | --- |
| TST-2, N1 and N2; REV-1, (b) (think-aloud, by strategy) | Flows without printed numbers, read off the figure: every negative-example flow ends in "Perceived Incorrect", for correct postconditions too (false rejections) as for incorrect ones. On incorrect postconditions positive-example flows also all end in "Incorrect", and most intuition flows end in "Correct" (misses). | p. 8, Figure 6 | "Figure 6 has no numbers". No flow is recorded. |
| TST-2, N1 and N2 (think-aloud split; derived, not printed) | Each participant saw "3 incorrect postconditions and 2 correct", so 30 and 20 responses. With 11 wrong (p. 9) and 29 "perceived to be incorrect" (p. 8), this gives 6 of 30 incorrect accepted and 5 of 20 correct rejected, if all 50 had a verdict. | p. 4, §3.2; pp. 8-9 | Records 50 responses and 11 wrong. Not the 3/2 split or any split of the errors. It would be a derived calculation. |
| TST-2, N1; REV-1, (b) (detection by function) | has_close_elements: 17.6% of the incorrect and 76.9% of the correct postconditions identified; any_int: 75.0% and 82.4% | p. 8, Figure 5 | Records common and match_parens (and the choose_num row anomaly), not these two. |
| TST-2, N1 (think-aloud, null) | "We observed no clear relationship between the number of strategies used and response correctness, nor with stimulus." | p. 8, §6.4 | Absent. |
| TST-2, exposure (element 1: source of the assertion) | LLMs are "fairly proficient (but not yet perfect) at generating valid assertions from documentation"; the corpus postconditions come from Endres et al. The paper does not say whether the generating model saw the implementation. | p. 1, §1; pp. 3-4, §3.1.2 | Gives the model, not the input it generated from, and does not say that this is not reported. |

## 3. Wrong or imprecise in the brief

none

## 4. Data or code that the source links

- OSF replication package, reference [1]: https://osf.io/q6d2m/overview?view_only=442a1b8d82554de0baa4b4083987a6b6 ; pre-registration, reference [37]: osf.io/5f73u. The brief says that the OSF repository was not opened. It was not opened here.
- What it would probably show that the paper does not: accuracy, confidence and time for the exact, over-specified and incorrect comment conditions; comment condition by postcondition correctness (misses and false rejections separately); all test results; response-level data that explain 737 records against 860.

# 5. What I could not decide

- P-2026-07: whether the time and API cost per alarm in Table 4 cover one call or the three runs of the majority vote. The paper does not say.
- P-2026-09: whether the V4 reviewer is only human. Figure 1 shows a "Reviewer" person icon; Table 1 and the text say "code review" without saying who does it. Also whether V3/V4 "validation" is a tool's decision (element 3).
- P-2026-18: §5.2 says the judge compared "the 83 successfully generated tests", but the printed shares (77.8, 56.7, 65.6, 68.9, 83.3%) are whole numbers of 90 and not of 83. This concerns LLM-judged quality, which is not a named neighbour, so I did not list it as a finding. The number of runs discarded per arm (modified source files) is not reported.
- P-2026-18: the dimension shares of the judged quality (best practices, readability, edge cases) are not in the brief. I left them out as concerning no registered field.
- P-2026-13: the confidence distributions of Figure 4 are not in the brief. I left them out, as confidence is neither an outcome nor a named neighbour of these parts.
- P-2026-13: the Figure 6 reading is by eye from flow shapes.

# 6. What I could see of earlier judgments

- TST-2 pre-registration record: states that P-2026-18's brief judges it "Supports (weak; detection only)" for TST-2; which sources have a TST-2 row (P-2026-07, P-2026-09, P-2026-13) and which do not; that P-2026-17 is "Weakens" in a HUM-3 part (not one of my sources).
- REV-1 pre-registration record: which sources have a row in each part (P-2026-09 and P-2026-13 among them), with no label.
- P-2026-07 brief, Repository interpretation: "a candidate functional substitute for one review/test chore, alarm triage, not a whole-node improvement"; and the strength marks.
- P-2026-09 brief, Repository interpretation: "a pattern directly relevant to the thesis"; and the strength marks.
- P-2026-18 brief, Repository interpretation: "a moderate gain in detection", "not that such a contract is an independent oracle"; strength marks; a mention of rows in REQ-2 matrices (no label).
- P-2026-13 brief: repository interpretation (not a row label) and strength marks.
- No label of a row of these sources for the parts listed was otherwise visible, and I know none from background.

Model ID: claude-sonnet-5-6
