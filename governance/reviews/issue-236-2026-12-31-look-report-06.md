# Issue #236: what the briefs of P-2026-39, P-2026-40, P-2026-13 left out, report 6 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-39

## 1. What was opened and searched

- Original: arXiv 2403.02491v1, all 15 pages. Text by `pdftotext -layout` (abstract through reference list and Appendices A to C, with footnotes 1 to 4). Page images at 100 dpi (p. 9 also at 170 dpi) viewed for pp. 1, 2, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, which hold Figures 1 to 10. There are no tables.
- Brief: read in full before the original.
- Not opened: supplemental material, video, CHI version of record.
- Figure values read from the images are marked as such.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Both parts; exposure (what the representation consists of; test of 3.4) | The example expression-level prompt: "explain the unfamiliar vocabulary and structures with less than 15 words each. Include ranges for parameter values and describe how changes in these parameters will affect the output." The text asks for statements about behaviour. Example block notes are one-line summaries ("1. Creates a figure with two vertical subplots."). | p. 5, Figure 3; p. 7, Figure 5 | "short language-model explanations ... typically one or two sentences long". Nothing on what the prompt asks the text to state. Figures 1 to 5 "were read as text only". |
| Both parts; exposure (what the receiver could do with the artifact; 3.4) | In each timed task "participants were provided an input image, a target output image, a goal ... and starter code". So there was a visible expected result for the task. The paper does not say in words that participants ran the code during the timed tasks, or that any explanation states that expected result. | p. 8, §5.3.2; p. 14, Appendix C ("to replicate a target image") | Tasks: "write a short piece of image-processing code that calls one OpenCV function". No target image. |
| Both parts; outcome (total effort, intake time), self-report | "Explanations improved efficiency": Ivie 29 of 32 on the agreeing side (2, 6, 21); baseline 16 (4, 2, 10), 5 neutral, 11 disagreeing (2, 6, 3). Read from the figure; no test is printed for this item. | p. 11, Figure 8 | Not recorded. |
| Both parts; outcome, neighbour (understanding, self-report against the other representation) | Closing comparison: "Helped understand" 30 toward Ivie (15 + 15), 1 neutral, 1 toward baseline. "Easy to understand" 28 toward Ivie (7 + 21), 2 neutral, 2 toward baseline. "Ivie's explanations were clearer (median = 5, sigma = 0.87)". Also chat "more overwhelming" 26, 3 neutral, 3 Ivie; "distracting" chat 19, 9 neutral, Ivie 4. | p. 12, Figure 9; p. 10, §6.4 | Records "Would rather use" (26, 4, 2) and that no test is printed for "overwhelming". The other closing counts are absent. |
| Both parts; exposure and total effort (reading load) | Some participants said the chat explanations gave "too much information" (P2, P6, P9, P24) and praised Ivie's as concise and "easier to understand" (P22, P25). Against the representation: explanations were "seen as unnecessary for code that programmers already familiar with" (P27, P30, P31), and some conveyed no useful information (P6: "Descriptions like 'object' are unhelpful"; P31). | p. 10, §7.2.1; p. 11, §7.2.2 D7 | Records only the gains of chat (follow-ups, concepts, detail). Neither the reading-load remarks nor the unhelpful explanations appear. |
| HUM-3 mechanism and prose part; a representation that may not hold for the artifact | In the paper's own example, the label on `on='City'` reads "Only rows with matching 'City' values in both DataFrames will be merged", beside the label on `how='left'`: "Retains all rows from df_all". The first is at least misleading for a left join (my reading; the paper does not remark on it). | p. 6, Figure 4 | Not recorded. Only the 97% correctness test on two other calls. |
| Both parts; exposure (stability of the representation) | For whole-file requests "the explanations might change each time a request is made. This is an artifact of the current implementation". This concerns the after-acceptance button, not the suggestion-time labels. | p. 6, §3.2.3 | Not recorded. |

## 3. Wrong or imprecise in the brief

none. The printed numbers I compared (§6 results, Figure 8 "understood" counts, Figure 9 "would rather use", Appendix C distances) agree with the original.

## 4. Data or code that the source links

- No URL to data or code. The paper names "supplemental material" (prompts and parameters, questionnaires, task instructions, starter code, assessments with all questions, graphics links) and a video figure.
- The brief says the supplemental material and the video were not opened.
- What it would probably show beyond the paper: the block-level prompt and full expression prompt (what the text was asked to state), the 20 questions and their overlap with the explanation wording, how "unsure" was offered, and the task goals. Nothing suggests it holds response data or gaze logs.

# P-2026-40

## 1. What was opened and searched

- Journal page print (3 very long pages): full text by `pdftotext -layout` (abstract, §1 to §7, footnotes 1 to 8, Tables 1 to 6, captions, Appendices A and B). Viewed as images: the three pages at overview size; Table 1 and Figure 1 as extracted embedded images; crops of Tables 2, 4, 5 and 6. Table 3 was read as text only.
- Not readable in the print: the images of journal Figures 2, 3, A1 and A2; the reference list beyond the first entries.
- arXiv v1 (12 pages): full text; images of pp. 2, 5, 8, 9, 10 (Figures 1 to 3, Tables I to III).
- Brief: read in full before the originals.
- Not opened: the OSF package.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Both parts; exposure (what the representation consists of; 3.4) | The templates: function comments are a doc block with "@brief", a "detailed explanation of the function's purpose and functionality", "@param", "@return [Description of the return value]", "@exception [ExceptionType] [... when it can occur]"; inline ones are "Function: ... Approach: ..." and "Cond: [Conditions] ... Function: ...". | Journal Table 4; v1 Table I, p. 5 | "prompts ChatGPT-3.5 with a template for that type"; template contents are not given. |
| Both parts; exposure (what receivers read, three versions side by side) | One function with human, plain ChatGPT and COMCAT comments. COMCAT's is a long doc block ("@return 1 if successful, 0 otherwise") plus several inline lines ("// Cond: If the Worksheet or the specified cell is NULL / // Function: Return 0, ending execution early"). The human one is a short header with a "Usage:" line. The text states return behaviour. No test or expected input and output is given with it. | Journal §1, Table 1 (image) | Says Table 1 was read as an image; records none of its content. |
| Both parts; outcome (total effort) | "COMCAT typically takes less than a minute to run per 100 lines of code. Though this runtime is not trivial, developers can accomplish alternative tasks in parallel". No measurement is described. | Journal §6.2 | Not recorded. |
| Both parts; outcome (what counted as correct understanding) | The rubric "defines correctness based on whether the participant's response accurately reflects the intended behavior of the code Snippet". Short answers must describe the functionality, identify key elements and have no "critical misunderstandings". Code writing and debugging allow minor errors because code could not be run; code writing gave predefined function signatures. The short-answer questions include "How can we tell that this function has executed correctly?" and "What will be the direct impact of this change?" | Journal §5.1 | "Each answer is marked correct or incorrect on a rubric with an answer key"; the criterion and the question wordings are absent. |
| Both parts; exposure (amount and kind of added text) | Comments per 100 lines, human against COMCAT: function 0.42 and 2.28; variable 0.24 and 8.34; block 2.46 and 3.67; branch 0.31 and 7.4; total 3.43 and 21.76. The added comments are mostly variable and branch. (Dataset figure, v1; the journal figure is not readable.) | v1 Figure 3, p. 9 | Gives the v1 totals only (21.76 and 3.43). |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| Both parts; outcome (number of items behind the correctness shares) | "This is a 16 question survey" and also "Each participant is given 10 code files ... and is asked to answer three short answer questions per file", with three code-writing questions. 30 + 3 + any debugging exceeds 16 unless a "question" means a code window. The paper does not resolve this. | Journal §5.1 (v1 §V-A the same) | States both ("a 16 question survey": 10 files with three short-answer questions each, three code-writing and "by subtraction" three debugging) without saying that the counts conflict. The "three debugging questions" and the derived p-value check rest on that subtraction (the brief does call the number an assumption there). |

## 4. Data or code that the source links

- OSF, `https://osf.io/tf2eu/?view_only=4dcf8efa50a346dc96d28b139b0d3b90` (footnote 2 in both versions): dataset, snippets, human comments, anonymized participant data, further examples (Appendix A).
- The brief says it was not opened (refused by the proxy).
- What it would probably show beyond the paper: the exact comments shown under each source (whether they hold for the code, including in the debugging items); responses per source, task, trial and population, so the COMCAT side of the ChatGPT comparison; discarded responses by source; times per question; the number of items; the rubric.

# P-2026-13

## 1. What was opened and searched

- arXiv 2607.08885v1, all 12 pages: full text by `pdftotext -layout`, including the reference list; page images of pp. 4, 6 and 8 (Figures 1 to 6). There are no other figures, and no table or appendix.
- Brief: read in full before the original.
- Not opened: the OSF repository and pre-registration.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Prose part; the move (how receivers with a comment checked the artifact); think-aloud, exact comments only | "Participants frequently used negative examples when they perceived a postcondition to be incorrect (18/29 cases), typically to confirm an initial judgment" (14/18). Easier postconditions "tended to afford clause comparison". No condition without a comment. | p. 6 (top right) and p. 8, §6.4 | Names the five strategies, the reading order and the intuition counts; not these. |
| Prose part; exposure (the artifacts the comments describe) | Kept postconditions had to be "logically incorrect, rather than syntactically" for the incorrect one; cases where either was "logically trivial, prohibitively long, or referenced out-of-context functions" were filtered out. | p. 3, §3.1.2 | Gives 26 functions and the source dataset; not these filters. |

## 3. Wrong or imprecise in the brief

none. The condition means, p-values, odds ratios, RQ1 shares and times that I compared agree with the original.

## 4. Data or code that the source links

- `https://osf.io/q6d2m/overview?view_only=442a1b8d82554de0baa4b4083987a6b6` (reference [1]): replication package with stimuli, pre-registration, data, analysis scripts and results. `osf.io/5f73u` (reference [37]): pre-registration.
- The brief says the OSF repository was not opened.
- What it would probably show beyond the paper: accuracy and confidence for all five comment conditions, split by correctness of the postcondition; "the results of all conducted statistical tests", including under-specified against no comment and the pairwise times; response counts per cell; all 260 stimuli, so whether each comment holds for the function; the question wording shown to participants.

# What I could not decide

- P-2026-39, Figure 4: whether the `on='City'` label is false or only badly worded ("merged" could mean "matched"). It is an illustration, not a study stimulus.
- P-2026-39: whether the target output image and the runnable task code count as an operation "available to the receiver" for what the explanations state. I did not judge this under 3.4; I only report that the brief lacks the fact.
- P-2026-13, Figure 2: the over-specified example adds "appear in both lists exactly once", which by the docstring and code is not required of the function; what the "incorrect" example adds (all common elements) does hold. The brief says "not reported", which is right about the paper. This is my own reading of the figure, so I did not list it as a finding.
- P-2026-40: what "question" counts in "16 question survey", and hence the number of debugging items.
- P-2026-40: what journal Figures 2 and 3 show; the print does not render them.
- Which of the smaller rows touch a field closely enough to matter (the think-aloud and corpus-filter rows of P-2026-13 are marginal).

# What I could see of earlier judgments

I saw no direction, reason code or strength of any matrix row. I did see the following.

- All three briefs carry per-result strength appraisals ("Source strength": design class and concern marks) and "Repository interpretation" paragraphs with judgments made at intake, for example "This is a test of how an AI-written explanation is delivered, not of whether to have one" (P-2026-39) and "The study shows a bounded gain" (P-2026-40).
- All three briefs say that the source has rows in HUM-3 matrices or cards, without labels where "[passage removed]" stands.
- The HUM-3 record, section 3.6, states how the inline comments of P-2026-40 are classified ("By the test of 3.4 they are prose") and, in its note of 2026-12-28, calls the study of P-2026-13 a laboratory task in the card's sense. It also says that rows had been labelled in two rounds, without the labels.
- The session background held one line about an unrelated decision card (three edits to texts about a study with 54 students); I did not use it.

Model ID: claude-sonnet-5-6
