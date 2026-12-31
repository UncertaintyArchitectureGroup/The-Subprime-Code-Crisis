# Issue #236: P-2026-14, the two labelling reports and the task text (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This file is part of the [labelling record](issue-236-2026-12-31-p-2026-14-labelling.md), which compares the reports and says what follows from them. It holds each report as the session wrote it to a file, and the task text. No line of a report was changed. The labels here are each labeller's own; the matrices hold the current ones. File paths that begin with `/tmp/` name working directories that are not kept.

# Labeller A (`claude-sonnet-5-6`)

# Direction labelling (#236): P-2026-14, two pairs (labeller: claude-sonnet-5-6)

Role: strength-rater, direction labelling. I am neither claude-fable-5-2 nor claude-opus-5-5. All locators are those the brief records (`evidence/primary/2026-balepur-agent-comprehension.md`).

## 1. Labels

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-14 | COD-1 (correct accepted useful change) | Not informative | no-measure | The label rests on the initial task, agent against restricted chatbot: lines of the JavaScript file 124.89 vs 83.08 (Appendix A, Table 5) give the activity side, but the only later-type figure is task accuracy, 0.55 vs 0.95 (Figure 4(b)), the share of rubric rules met as judged by a language model, and "No person accepts or rejects the code". That is neither the record's outcome ("correct, accepted useful change") nor a named neighbour ("releases, resolved issues, merged PRs"), so by reading 1 one side only is reported. The one exposure element would not be met either, since both arms use an AI assistant, and the setting (CS students in a study) is outside the population; `no-measure` comes first in the order. The direction of the source's figures gives no label (see Hard pairs). |
| P-2026-14 | HUM-3 mechanism | Not informative | no-exposure | The label rests on comprehension of the user's own code, agent against chatbot (Figure 1 caption; Figure 4(d): recall 0.65 vs 0.85, p=0.00; reasoning 0.68 vs 0.81, p=0.08), which is the named neighbour "understanding after AI-assisted work without a volume measure", not the record's direct outcome. Element 1 (volume per receiver) has a measure in lines of code (124.89 vs 83.08), but element 2 (checking time available to the receiver) is not measured in either arm, and both elements are needed. The setting is a lab study of students' self-check, where neither that the premise holds nor the absence of an earlier substitute is shown. The comprehension result goes in the predicted direction, but without the exposure it gives no direction. |

## 2. Results considered

### COD-1: step 1 (results on either side of the outcome or a neighbour)

"Side" is by "How the outcome is read". No source-reported interval exists for any growth below.

| # | Measure | Side | Comparison | Growth and baseline | Location | Test or interval for the growth |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Lines, JavaScript file, initial task | Candidate activity (lines) | Agent vs chatbot | 124.89 ± 3.61 vs 83.08 ± 5.27 (baseline: chatbot); 1.50, +50.3% (brief's derived ratio) | Appendix A, Table 5 | No test reported; ± values only |
| 2 | Task accuracy (rubric share, LLM-judged, 15 rules), initial task | Not a named later measure; not "accepted" | Agent vs chatbot | 0.55 to 0.95 (means read from the drawing: 0.548, 0.951); 1.74, +73.5%; median 0.40 vs 1.00 | Figure 4(b); §3.2; §4.1 | p=0.00, d=1.4; no interval or SE |
| 3 | Lines, whole JavaScript file, extension task (includes initial-task code) | Candidate activity (lines) | Former agent users vs former chatbot users, both with the chatbot | 144.79 vs 103.56; 1.40, +39.8% | Appendix A, Table 6 | No test reported |
| 4 | Task accuracy, extension task (12 rules) | Same status as 2 | Same as 3 | 0.45 to 0.53 (0.454, 0.534); 1.18, +17.6% | Figure 4(b) | p=0.45, d=0.2 (non-detection) |
| 5 | Extension accuracy, path model: total group effect | Same status as 2 | Same as 3 | 0.038, unstandardized; no baseline of its own | Appendix A, Figure 9 | SE 0.103, p=.712 |
| 6 | Minutes until submission, initial and extension tasks | Neither side | Agent vs chatbot | 30.2 to 13.0; 14.0 to 14.7 | Figure 4(c) | p=0.00, d=1.2; p=0.69, d=0.1 |
| 7 | Code volume, entropy, comment-line share | Neither side (not lines, commits or PRs) | Agent vs chatbot | Volume 3929.71 vs 2786.78 and 4870.47 vs 3765.15; entropy 5.40 vs 5.21 (initial); comments 0.13 vs 0.07 and 0.12 vs 0.07 | Appendix A, Tables 5-6 | None reported |
| 8 | Prompt or message counts | Neither side | Agent vs chatbot | 5.8 ± 0.4 vs 11.6 ± 2.5 (initial); 6.8 ± 0.9 vs 4.7 ± 0.6 (extension) | §3.5 | None reported |

**Both sides over the same change of condition.** Not on the record's terms, because no result is correct and accepted change or a named neighbour. If task accuracy were counted as the later measure, rows 1+2 and 3+4 would each give a pair. One tool setup (GPT-4.1, Aider-based agent against chatbot), two time points (initial and extension), one sample (54, 27 per group). For completeness, on that alternative reading:

- Initial: quotient of growths (later / activity) = (1.7354 − 1) / (1.5032 − 1) = 73.54 / 50.32 = **1.46**; in log points 0.551 / 0.408 = **1.35**. Both are at least 0.9, so "proportional or larger", which is against the hypothesis.
- Extension: (1.1762 − 1) / (1.3981 − 1) = 17.62 / 39.81 = **0.44**; in log points 0.162 / 0.335 = **0.48**. Below 0.9, but the accuracy rise is not detected, both groups used the chatbot, and the lines include the initial-task code.
- The source reports no test and no interval for the difference between the two growths, at either time point.

### COD-1: step 2 (exposure)

- Element 1, "the use or adoption of an AI coding assistant or agent". The source assigns it in both arms: "we randomly assign users one of two prompt-based ai using GPT-4.1". The agent is "an editing agent that changes the user's code"; the chatbot "gives short snippets only"; in the extension task "All users finish this task with the chatbot."
- Initial-task comparisons (rows 1, 2, 6-8): the conditions differ in the kind of assistant, not in whether an AI coding assistant or agent is used. The source reports no measure of how much use each arm made (message counts run the other way and are not offered as a measure of use). By "The conditions compared": "Where the measure shows both alike, or is reported for neither, the difference gives no direction", so these would be `no-exposure`. The alternative is that a restricted chatbot is "less of" the use than an editing agent; the brief records no measure that says so.
- Extension comparisons (rows 3-6): both arms use the chatbot during the measured task; they differ only in what they used earlier. Same case, more clearly.

### COD-1: step 3 (population)

Record: "teams adopting AI coding assistants or agents, in settings like the observed public-GitHub cohorts and firms." Brief: "We recruit 59 CS students in two U.S. colleges"; "randomized between-subjects user study"; "A randomized, short, single-task study with CS students". **Outside** the population: no teams adopting, not a public-GitHub cohort or a firm.

### COD-1: step 4

Not informative, `no-measure`. It rests on the absence of any accepted-change or named later-stage measure beside the lines of code.

### HUM-3 mechanism: step 1 (outcome and neighbours)

"Favours" or "against" below is the direction of the number against the record's Prediction, before the exposure test. No result yields a label.

| # | Measure; field or neighbour | Comparison | Location | Test or interval; what it shows | Direction |
| --- | --- | --- | --- | --- | --- |
| 1 | Comprehension, code recall; neighbour "understanding after AI-assisted work without a volume measure" | Agent 0.65 vs chatbot 0.85 | Figure 4(d) | p=0.00, d=1.3; detected | Favours |
| 2 | Comprehension, code reasoning; same neighbour | 0.68 vs 0.81 | Figure 4(d) | p=0.08, d=0.5; non-detection | No direction |
| 3 | Comprehension overall and after controlling for initial accuracy; same neighbour | Agent vs chatbot | Figure 1 caption; §4.3; Figure 6 caption | "p<0.002, Cohen's d>0.80"; "still have significantly lower comprehension" | Favours |
| 4 | Comprehension by question type; same neighbour (subgroups) | Agent vs chatbot: select 0.701/0.793; identify 0.593/0.960; purpose 0.630/0.860; change 0.741/0.750 | Appendix A, Table 7 | p=.035; p=.000; p=.004; p=.916 | Favours in 3 of 4; change: no direction |
| 5 | Comprehension by file type; same neighbour (subgroups) | HTML Δ −0.203; CSS Δ −0.127; JavaScript Δ −0.309 | Appendix A, Table 7 | p=.010; p=.061; p=.000 | Favours for HTML and JavaScript; CSS: no direction |
| 6 | Extension accuracy (modifying own code after the task; not a delayed explanation or diagnosis, both with chatbot); nearest to the same neighbour | 0.45 vs 0.53; path total effect 0.038 (SE 0.103) | Figure 4(b); Appendix A, Figure 9 | p=.45; p=.712; non-detection | No direction |
| 7 | Indirect path through comprehension to extension accuracy | Agent vs chatbot: −0.204 (with +0.177 through initial accuracy) | Appendix A, Figure 9 | p=.003; detected component of a total that is not detected | Favours as a mediation path; not a separate outcome contrast |
| 8 | Self-reported "reviewed responses" (checking behaviour; near "self-reported review burden") | 3.2 ± 0.3 vs 4.0 ± 0.2 | Table 3 | No test reported | Less reported review by agent users; a behaviour, not a volume-scaled response |
| 9 | Self-report "took mental effort" (near "self-reported review burden") | 1.9 ± 0.2 vs 3.7 ± 0.2 | Table 3 | No test reported | Against a higher burden, if read as review burden (the item is not said to be about review) |
| 10 | Self-reports "I understand how my code works" (3.3 vs 4.2) and "easily extend" (3.1 vs 3.2) | Agent vs chatbot | Table 3 | No test reported | Lower / about equal; perceptions, not held-out tasks |
| 11 | Comprehension by interaction pattern (criteria copied 0.654, n=25, vs instructions 0.743, n=9; auto-accept 0.615, n=6, vs file by file 0.777, n=7) | Within-workflow groups, exploratory | §5; Tables 1-2 | No test recorded in the brief; "all analyses are exploratory" | Point estimates favour "shallower checking, lower understanding"; no volume or checking-time measure |

Not on the outcome or a neighbour: task accuracy and minutes (initial and extension submission time is not the neighbour "time to score or review a change against time to write it"), and the Table 8 perceived-against-measured regressions.

### HUM-3 mechanism: step 2 (elements, entry of 2026-12-29: "both needed")

- Element 1, "the volume per receiver". Measured in part, and I count it as present for this step: "lines 124.89 ± 3.61 (agent) versus 83.08 ± 5.27 (chatbot)" for the JavaScript file, each user being the receiver of their own code. Limits: one file type, lines not stated to be new content, no test.
- Element 2, "the checking time available to that receiver". **Not measured.** The brief gives only "an initial website task (50 minutes, rubric-scored with an LLM, as extracted)" and "Minutes until submission". The entry says "A time limit on a whole task is not checking time." No checking time for the comprehension stage is recorded.
- "Both are recorded before outcomes are measured and not inferred from them": lines come from the submitted code; checking time is not recorded at all.
- Conditions compared: results 1-7 and 8-10 compare agent with chatbot; the arms differ in element 1 by lines, and element 2 is reported for neither. Since "The source measures every element in the condition that has the exposure, or more of it", the agent arm does not meet this. Result 11 compares interaction patterns for which neither element is reported. All fall to `no-exposure`.

### HUM-3 mechanism: step 3 (population)

Record: "handoffs and self-checks where the premise holds and where, before the volume rose, no substitute had been shown to supply the checking function." Brief: "We recruit 59 CS students in two U.S. colleges"; "twelve comprehension questions about the user's own code"; "A randomized, short, single-task study". The setting can be read as a self-check, but it has no before-and-after of volume and no handoff in which the premise was established, and the brief says nothing about an earlier substitute. It **is not placed** inside the population.

### HUM-3 mechanism: step 4

Not informative, `no-exposure`. It rests on the missing element 2; the result that would otherwise matter is the lower comprehension (results 1, 3, 4).

## 3. Subgroups

Neither pair's direction or code rests on a subgroup result. For information (HUM-3 results 4-5): the brief records 4 question types and 3 file types; it records no correction for multiple tests.

## 4. Favours / does not favour / no result

- COD-1 (correct accepted useful change): **no result** on the outcome or a named neighbour. (If task accuracy were counted: initial task does not favour, later growth at least proportional; extension pair point estimates favour, with no detected accuracy rise.)
- HUM-3 mechanism: **favours** on a named neighbour (lower comprehension after agent use: recall and overall detected, reasoning not), with no result on the direct outcome.

## 5. Hard pairs

**COD-1.** The other label considered was Not informative `no-exposure`. It would apply if LLM-judged rubric accuracy per assigned task counted as the direct measure. The record names "correct, accepted useful change" and "per assigned task", and its expected test speaks of an "independently assessed measure of correct and accepted change". Neither the record nor the rules say whether correctness against a task rubric, with no acceptance decision, meets this. I read "accepted" as a separate requirement that the source states it does not observe. The Direction is the same under both readings; only the code differs. The second open point is whether an editing agent against a snippet-only chatbot is more of "the use or adoption" than the chatbot. The record has "or with less of it", and reading "Use that an experiment assigns or allows counts", but says nothing on two AI tools of different autonomy. If both points went the other way (accuracy is the measure and the agent is more use), the initial-task quotient of 1.46 would be against the hypothesis at 0.9 or more, giving `Weakens`, set against a 0.44 extension pair. I did not take that route because neither step is supported by the text as written, but it is the reading that would change the Direction.

**HUM-3.** The other labels considered were `Consistent` (neighbour, plus rivals ALT-1, ALT-5 or HUM-1) on the lower comprehension. Element 2 decides against it: `Consistent` requires the source to measure the exposure. HUM-1 ("lower understanding follows delegated practice, without a volume mechanism") would be a natural rival here in any case. Left open: whether lines in one file of one's own code count as "volume per receiver" in a self-check. This does not change the label.

## 6. What I could see of earlier judgments

No place states how either P-2026-14 row is, was or was expected to be labelled or rated. These places carry adjacent information; I did not use them.

- Brief, "Final verification proposal — 2026-12-31": a COD-1 labeller asked for the Figure 4 means, a review read two of them, and "what task accuracy is" and "the ratios that follow" were then added. This shows that initial-task accuracy and time mattered to an earlier COD-1 labelling, not what was decided.
- Brief, same file: "[passage removed]" markers beside "Initial task", "Comprehension", the change-question result and in "Repository locations"; the last says that the COD-1 matrices were labelled again and that HUM-3 has a row for this source since 2026-12-17.
- COD-1 record, entry of 2026-12-31: states how the pair of another source (P-2026-04) reads in the first part ("against the hypothesis"), and says that rows had been labelled. COD-1 record, approval paragraph: "[passage removed]" after option A.
- HUM-3 record, mechanism fields: "Expected strongest test type" says straws in the wind are possible from "understanding measured separately", and lists P-2026-14 as a known source. This is a pre-registration field.
- Coordinator background shown to me contained one word unrelated to these rows; nothing about labels or another model's view.

## 7. Unclear, missing or contradictory

- "Accepted" in the COD-1 outcome is not defined for experiments, where a rubric or test suite can stand in for acceptance. Nothing says whether a correctness-only measure is the direct measure, a neighbour or neither. A rubric share is also a level of quality per task rather than a count of change.
- The COD-1 record's neighbour line "later-stage proxy (releases, resolved issues, merged PRs)" does not say whether the parenthesis is exhaustive. I read task accuracy as not a later-stage proxy in either case.
- "The conditions compared" does not say how to treat two AI tools that differ in autonomy when the exposure is "assistant or agent" and the source has no measure of amount of use.
- Reading 2 of the COD-1 record does not say whether a line count of a whole file that includes starting or earlier code is activity over the change of condition.
- HUM-3 mechanism: "where the premise holds" cannot be checked in a single-session experiment, and "self-checks" has no stated criterion for a person questioned about code they or their agent just wrote.
- The brief does not say whether the "±" values are standard errors or standard deviations.

## 8. What I read

In `/tmp/lab236r9-p14-a`: `.claude/agents/strength-rater.md` (all); the validator-pitfalls skill (all); `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the `evidence/SOURCES.md` extract (all); the COD-1 record (all); the brief (all 388 lines). `governance/hypothesis-evaluation.md`: lines 1-130 (the opening, all of "Compare explanations" and the first lines of "Inventory the whole node"), then "Evidence matrix", "Consistent and Not informative", "Coherence line" (all); the rest unread. The HUM-3 record: all 154 lines, so more than the sections asked for (premise and remedy parts and all post hoc entries included). `governance/templates.md` not read. No originals, other checkouts or web. Start-of-work: read-only labelling under #236, source P-2026-14, no edits to the repository; live base/head and handoff checks not possible in this partial copy.

## 9. Model ID

claude-sonnet-5-6

# Labeller B (`claude-opus-5-6`)

# Direction labelling of P-2026-14: COD-1 (correct accepted useful change) and HUM-3 mechanism

Locators: "brief l. N" is a line of `evidence/primary/2026-balepur-agent-comprehension.md` in `/tmp/lab236r9-p14-b`. Figure, Table and § numbers are those of the source as the brief gives them. "Rules" is `governance/hypothesis-evaluation.md`, *Consistent and Not informative*.

## 1. Labels

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-14 | COD-1 (correct accepted useful change) | Not informative | no-measure | The source has the activity side: lines in the JavaScript file after the initial task, 124.89 ± 3.61 with the agent against 83.08 ± 5.27 with the chatbot (+50.3%; Appendix A, Table 5). Its nearest later measure is task accuracy, 0.95 against 0.55 (Figure 4(b), p=0.00, d=1.4), "the proportion of met rubric rules" judged by a language model, of which the brief says "No person accepts or rejects the code"; that is neither the record's "correct, accepted useful change" nor one of its named neighbours "(releases, resolved issues, merged PRs)", so only one side is measured and reading 1 of the record gives `no-measure`. The one element of the exposure is measured by assignment, but both groups were assigned an AI tool, so `no-exposure` would be the code if accuracy were taken as the outcome; `no-measure` comes first in the order. The setting ("59 CS students in two U.S. colleges", one website task) is outside "teams adopting AI coding assistants or agents, in settings like the observed public-GitHub cohorts and firms". There is no direction on the outcome or a named neighbour; the nearest pair of growths (accuracy +73.5% against lines +50.3%) would go against the prediction. |
| P-2026-14 | HUM-3 mechanism | Not informative | no-exposure | The result is comprehension of the user's own code after the initial task, lower with the agent than with the chatbot (code recall 0.65 against 0.85, p=0.00, d=1.3; code reasoning 0.68 against 0.81, p=0.08, d=0.5; Figure 4(d); "p<0.002, Cohen's d>0.80", Figure 1 caption). It is the named neighbour "understanding after AI-assisted work without a volume measure", not the direct later, delayed understanding, and it goes in the predicted direction. Element 1, the volume per receiver, is measured in part (lines per user in one file, Table 5); element 2, the checking time available to that receiver, is not measured: the brief has a 50-minute limit and the minutes until submission of the whole task, and the record says "A time limit on a whole task is not checking time." Both elements are needed, so the code is `no-exposure` whatever the result. The setting is a self-check, which the record's population includes, but the brief does not state whether a substitute for the checking function had been shown before. |

## 2. Results considered

### 2.1 P-2026-14 against COD-1 (correct accepted useful change)

**Step 1. Results on either side of the outcome or of a named neighbour.** The record's outcome: "direct, growth in correct, accepted useful change relative to growth in candidate coding activity, per assigned task or per active worker-month. Neighbours: growth in a later-stage proxy (releases, resolved issues, merged PRs) relative to growth in candidate coding activity." The comparison is agent group against chatbot group throughout, 27 users each; the chatbot group is the only baseline.

- Lines, initial task, JavaScript file: 124.89 ± 3.61 (agent), 83.08 ± 5.27 (chatbot). Side: candidate coding activity ("Lines, commits and PRs opened, submitted or authored are candidate coding activity"). Growth +50.3% (ratio 1.503; the brief prints 1.50). Appendix A, Table 5; brief l. 202-203, 237-238. The brief gives a ± for each group (it does not say what the ± is) and no test or interval for the growth.
- Lines, extension task, JavaScript file: 144.79 (agent), 103.56 (chatbot). Side: activity. Growth +39.8% (ratio 1.398; the brief prints 1.40), "for the whole file, the code of the initial task included". Table 6; brief l. 205, 238-239. No test or interval in the brief. The number of functions was not read (brief l. 111-112).
- Volume of the code, initial task 3929.71 against 2786.78 (+41.0%), extension 4870.47 against 3765.15 (+29.4%). Reading 2 does not name this measure on either side. Tables 5-6; brief l. 203-206. No test. Entropy (5.40 against 5.21) and the comment-line proportion (0.13 against 0.07; 0.12 against 0.07) are properties of the code and on neither side.
- Task accuracy, initial task: means 0.95 against 0.55 (0.951 and 0.548 read from the drawing), p=0.00, d=1.4; growth +73.5%; medians 1.00 against 0.40. Figure 4(b) and §4.1; brief l. 145, 152-155, 159-160, 230-232. The difference is tested; no interval or standard error. Side: none that the record names. It is "the proportion of met rubric rules" (§3.2), "judged by a language model: 15 rules in the initial task, 12 in the extension task. No person accepts or rejects the code."
- Task accuracy, extension task, both groups with the chatbot: 0.53 against 0.45 (0.534 and 0.454), p=0.45, d=0.2; growth +17.6%; path model total effect 0.038, SE 0.103, p=.712. Figure 4(b) and Figure 9; brief l. 146, 188-201. Tested, no difference detected. Side: as in the line above.
- Minutes until submission: initial 13.0 against 30.2, p=0.00, d=1.2; extension 14.7 against 14.0, p=0.69, d=0.1. Figure 4(c); brief l. 147-148. A time, on neither side.
- Releases, resolved issues, merged PRs, commits, PRs opened: none in the brief.

*Both sides over the same change of condition?* No. The source has the activity side (lines) and no measure of the later side as the record names it. The record: "A source that reports one side only does not measure them, whatever that side shows (`no-measure`)."

*The growths beside each other, if task accuracy were read as the later side* (record, reading 4: growth relative to the source's own baseline, compared with lines because no PRs or commits are reported; inputs of the script in section 8):

| Time point | Accuracy growth | Lines growth | Quotient of the growths | In log points |
| --- | --- | --- | --- | --- |
| Initial task, means | 0.951/0.548 - 1 = 73.5% | 124.89/83.08 - 1 = 50.3% | 73.5/50.3 = 1.46 | 0.551/0.408 = 1.35 |
| Initial task, rounded means 0.95 and 0.55 | 72.7% | 50.3% | 1.45 | 0.547/0.408 = 1.34 |
| Initial task, median accuracy 1.00 and 0.40 | 150.0% | 50.3% (mean) | 2.98 | 0.916/0.408 = 2.25 |
| Extension task, whole file | 0.534/0.454 - 1 = 17.6% | 144.79/103.56 - 1 = 39.8% | 17.6/39.8 = 0.44 | 0.162/0.335 = 0.48 |

There is one agent setup and one sample. The brief reports no test or interval for the difference between the two growths at either time point. The two measures do not cover the same object: accuracy is of the website task, lines are of the JavaScript file only.

**Step 2. Exposure.** One element: "the use or adoption of an AI coding assistant or agent", with "Use that an experiment assigns or allows counts, because it is the treatment that the source compares".

- Element 1: measured, by assignment. Brief l. 120-123: "we randomly assign users one of two prompt-based ai using GPT-4.1"; "Agent: an editing agent that changes the user's code (Aider-based, as extracted); chatbot: gives short snippets only (as extracted)."
- *The conditions compared*, initial task: both groups were assigned an AI tool for the coding task. The comparator of the record is "the same or comparable developers, teams or repositories without that use or adoption, or with less of it." The brief: "The comparator is a restricted chatbot, not unassisted work" (l. 257). The only measure of an amount of use is the count of prompts, 5.8 ± 0.4 (agent) against 11.6 ± 2.5 messages (chatbot) (l. 165-168), which does not show more use in the agent group. The groups differ in the kind of tool. By the source's own measure this is the case "Where the measure shows both alike", and the difference gives no direction.
- *The conditions compared*, extension task: "All users finish this task with the chatbot" (l. 125-126). The tool is the same in both groups during this task; they differ only in what they used before. Both alike.

**Step 3. Setting.** Outside the registered population. Population of the record: "teams adopting AI coding assistants or agents, in settings like the observed public-GitHub cohorts and firms." Brief: "We recruit 59 CS students in two U.S. colleges" (l. 119) and "A randomized, short, single-task study with CS students" (l. 250). Two conditions are not met: teams that adopt a tool, and a setting like the public-GitHub cohorts or firms.

**Step 4. Choice.** `Not informative`, `no-measure`. It rests on the lines of code (Table 5) being the only side of the outcome that the source measures, and on task accuracy (Figure 4(b)) being neither the outcome nor a named neighbour. `no-exposure` would also fit, for the reason in step 2, and comes later in the order.

### 2.2 P-2026-14 against HUM-3 mechanism

**Step 1. Results on the outcome or a named neighbour.** The record's outcome: "direct, the four responses scaled to volume (elapsed waiting; active checking time per unit of content; the share of content covered by human and by automated checks; active checking time taken from other work or hours), followed by later independent understanding (a delayed held-out explanation or diagnosis task) and detection (escaped defects), over a follow-up period set before testing. Neighbours: elapsed merge or review time without active time; understanding after AI-assisted work without a volume measure; approval or merge rates; short-horizon revert rates; time to score or review a change against time to write it; self-reported review burden." The comparison is agent against chatbot unless stated.

Neighbour "understanding after AI-assisted work without a volume measure":

- Comprehension, twelve questions about the user's own code after the initial task: "Relative to chatbots, agents initially help users complete the task but largely harm comprehension", "(Cohen, 2013, p<0.002, Cohen's d>0.80)". Figure 1 caption, Abstract; brief l. 169-172. Tested, detected, no interval. Lower with the agent: in the predicted direction.
- Code recall: 0.65 against 0.85, p=0.00, d=1.3. Figure 4(d); brief l. 149. Tested, detected, no interval. Predicted direction.
- Code reasoning: 0.68 against 0.81, p=0.08, d=0.5. Figure 4(d); brief l. 150. Tested, not detected at 5%; the estimate is on the predicted side.
- Regression with initial accuracy controlled: "The regression also reveals that agent users still have significantly lower comprehension". §4.3; brief l. 172-175. Reported as significant, no statistic in the brief. Predicted direction.
- By question type, Appendix A, Table 7; brief l. 177-181. Tested, no interval:
  - select names and IDs: 0.701 against 0.793, p = 0.035, d 0.592; detected, predicted direction;
  - identify own code: 0.593 against 0.960, p = 0.000, d 1.873; detected, predicted direction;
  - purpose: 0.630 against 0.860, p = 0.004, d 0.826; detected, predicted direction;
  - change: 0.741 against 0.750, Δ −0.009, p = 0.916, d 0.030; not detected, no direction.
- By file type, Appendix A, Table 7; brief l. 181-184. Tested, no interval:
  - HTML: Δ −0.203, p = 0.010; detected, predicted direction;
  - CSS: Δ −0.127, p = 0.061; not detected;
  - JavaScript: Δ −0.309, p = 0.000; detected, predicted direction.
- Path model, group through comprehension to extension accuracy: −0.204, p = .003. Figure 9; brief l. 192-196. Tested, detected. It is an indirect effect that starts from the group and not from a volume; the comprehension part is in the predicted direction.
- Exploratory, inside the agent workflow, by way of accepting edits: 0.615 for auto-accept (n = 6) against 0.777 for file by file (n = 7). Tables 1-2; brief l. 207-212. No test or interval in the brief; the source calls "all analyses" of §5 exploratory. Lower understanding with shallower checking: predicted direction, association only.
- Exploratory, by prompting style: 0.654 (criteria copied into the prompt, n = 25) against 0.743 (code-level instructions, n = 9). Tables 1-2; brief l. 207-209. No test in the brief. It is not a comparison of checking or volume.
- Self-reported understanding, "I understand how my code works": 3.3 ± 0.3 against 4.2 ± 0.2 on a scale of 1 to 5. Table 3; brief l. 217. "No tests for these rows are reported in the text read." Lower with the agent.

Read and found on no field and no named neighbour:

- "reviewed responses" 3.2 ± 0.3 against 4.0 ± 0.2 (Table 3; brief l. 215): agreement with having reviewed. It is not a share of content covered, a checking time or a burden. No test.
- "took mental effort" 1.9 ± 0.2 against 3.7 ± 0.2 (Table 3; brief l. 214-215): about the task, not a review burden. No test.
- "I could easily extend my code" 3.1 ± 0.3 against 3.2 ± 0.2 (Table 3; brief l. 217-218): no test.
- Minutes until submission: 13.0 against 30.2, p=0.00, d=1.2; extension 14.7 against 14.0, p=0.69, d=0.1 (Figure 4(c); brief l. 147-148): the time of the whole task, not waiting, review time or active checking time.
- Extension accuracy: 0.53 against 0.45, p=0.45, d=0.2; total effect 0.038, SE 0.103, p=.712 (Figure 4(b), Figure 9; brief l. 146, 188-201): a task done with the chatbot directly afterwards, so not "a delayed held-out explanation or diagnosis task" and "not an unaided capability test" (l. 258). Not detected.
- Escaped defects, approvals, merges, reverts: none in the brief.

**Step 2. Elements of the exposure** (entry of 2026-12-29: "**Mechanism**, both needed. 1. the volume per receiver; 2. the checking time available to that receiver. Both are recorded before outcomes are measured and not inferred from them. A time limit on a whole task is not checking time.").

- Element 1, the volume per receiver: measured in part. "lines 124.89 ± 3.61 (agent) versus 83.08 ± 5.27 (chatbot)" (Table 5, "JavaScript file, as extracted"; brief l. 202-203). At a self-check the user is the receiver, and the lines are those of the code the questions are about. It covers one of three file types, and the brief reports no analysis of understanding against it. It comes from the submission of the initial task, a stage before the questions (brief l. 123-125). I count it as measured; how well is a matter of strength.
- Element 2, the checking time available to that receiver: not measured. The brief has "an initial website task (50 minutes, rubric-scored with an LLM, as extracted)" (l. 123-124), which is a time limit on a whole task, and the minutes until submission, 13.0 against 30.2 (l. 147), which is the time that writing and checking took together. "reviewed responses 3.2 ± 0.3 versus 4.0 ± 0.2" (l. 215) is a rating and not a time. **This is the missing element.**
- *The conditions compared*, all agent-chatbot results: the groups differ in element 1 (124.89 against 83.08 lines, more with the agent). The rule asks that "The source measures every element in the condition that has the exposure, or more of it", and element 2 is not measured in the agent condition, nor in the other. So the difference gives no direction for this part.
- *The conditions compared*, the exploratory results inside the agent group (auto-accept against file by file; prompting style): the users are split by how they worked, and the brief reports neither element for these splits. "reported for neither": no direction.
- The results by question type and by file type are agent-chatbot results and fall under the first of these two cases.

**Step 3. Setting.** Population of the record: "handoffs and self-checks where the premise holds and where, before the volume rose, no substitute had been shown to supply the checking function." Self-check: met; "twelve comprehension questions about the user's own code" (brief l. 124-125). Premise holds: the lines per user are higher with the agent (Table 5), in the one file measured. No substitute shown: the brief does not state it; it does not say whether the users had tests or other automatic checks. So the setting is in the kind of place that the record names, and one of its conditions is not stated. This does not decide the code, because `outside-population` comes after `no-exposure`.

**Step 4. Choice.** `Not informative`, `no-exposure`. `no-measure` does not fit, because the source measures a named neighbour. The label rests on the missing element 2; the result set aside by it is the comprehension comparison (Figure 4(d), Figure 1 caption, Table 7), which is in the predicted direction.

## 3. Subgroups

- COD-1 (correct accepted useful change): the code rests on no subgroup result. The brief records no subgroup analysis of lines; for accuracy it records only that background ability predicts initial accuracy among the chatbot users (Figure 5 caption).
- HUM-3 mechanism: the code rests on no subgroup result; it rests on the missing element. For completeness: comprehension was examined by four question types and three file types (Table 7) and by two groups of question types (Figure 4(d)). The brief does not record whether the source corrected for this.

## 4. Favours / does not favour / no result

- COD-1 (correct accepted useful change): no result on the outcome or on a named neighbour. The nearest figures, which are not one, do not go in the direction of the field "Prediction" in the initial task (accuracy +73.5%, lines +50.3%); in the extension task they do as point estimates (accuracy +17.6%, not detected; lines +39.8%).
- HUM-3 mechanism: favours. Understanding after AI-assisted work, a named neighbour, is lower with the agent, as "shallower checking is followed by lower later understanding and detection; the effect appears at self-check" predicts. The source does not relate it to volume or to checking time.

## 5. Hard pairs

**P-2026-14 against COD-1 (correct accepted useful change): hard as to the code, less so as to the direction.**

- *What is left open.* The record does not say what makes a change "accepted", or whether a share of rubric rules met in an assigned task, scored by a language model, is a measure of "correct, accepted useful change ... per assigned task". Reading 2 places lines, commits, PRs opened and merged PRs and does not place a score of the finished task.
- *What decided `no-measure`.* The outcome asks for change that is correct and accepted; the field "Expected strongest test type" repeats both words ("an independently assessed measure of correct and accepted change"). The score bears on the first, and the brief says of the second "No person accepts or rejects the code." A measure that lacks a feature of the outcome counts when the record names it as a neighbour, and this one is not in the list "(releases, resolved issues, merged PRs)". I would read the score the same way if it had grown less than the lines.
- *Other code considered: `no-exposure`.* If the score is taken as the outcome, both sides are measured, and the next question is whether the groups differ in "the use or adoption of an AI coding assistant or agent". Both used an AI tool, and the source's only measure of an amount (prompts) does not show more use with the agent. The code is then `no-exposure`, and the card would list the source as one whose result goes against the prediction.
- *Other direction considered: `Weakens`.* It needs two readings at once: the score is the outcome, and an agent that edits the code is "more" of the exposure than a chatbot that gives snippets. Then the initial task gives a quotient of 1.46, above the record's nine tenths, which "is against the hypothesis, whether or not the source tests the difference". The extension task (0.44) would not set this aside: accuracy shows no detected difference there, the lines include those of the initial task, and both groups used the chatbot. I found neither reading in the record: the first for the reason above, the second because the exposure is one element, "assistant or agent", with no order between the two.
- The maintainer could settle it by a dated entry that says whether a score of a finished assigned task is on the later side, and whether an agent against a chatbot is a difference in the exposure.

**P-2026-14 against HUM-3 mechanism: not hard.** The other label considered was `Consistent` with `neighbour, HUM-1`. The record's list of elements decides: element 2 is not measured, and the record says in terms that a time limit on a whole task is not checking time. If element 1 were read as not measured either, because it covers one file only, the label would be the same.

No pair was left out of the table: the record sends neither of them to the maintainer first.

## 6. What I could see of earlier judgments

None of these decided a label. No place states a direction, a reason code or a strength of a row of P-2026-14.

- Brief, l. 17-24: a labeller of COD-1 asked for the group means of Figure 4, "among them the accuracy and the time of the initial task", and a reviewer of that labelling read two of them from the plot. This lets one infer that an earlier labelling of the COD-1 rows looked at initial-task accuracy.
- Brief, l. 152-155 and 230-233: the sentence "No person accepts or rejects the code" and the ratios 1.74 and 1.18 were added in that same change. They are facts about the source, and I used them as such; that they were added after a labelling shows which question had been asked.
- Brief, l. 40-41, 327-335 and 337-342: the source has rows in the Code, Review and Test matrices, in the HUM-3 matrices since 2026-12-17, and in COD-1, whose rows were labelled again on 2026-12-31; "what this brief says elsewhere of its COD-1 rows is history". The labels are removed.
- Brief, l. 159, 163, 169, 181 and 262: places marked "[passage removed]" beside the results on the initial task, on comprehension and on the change questions; a judgment stood there. The content is not visible.
- COD-1 record, l. 66-72: the entry on P-2026-04 says that "by reading 4 the result is against the hypothesis in the first part". This is an earlier reading of another row of the same matrix.
- COD-1 record, l. 20: P-2024-07 "has a judgment for COD-1 in its brief and no row in the matrix". Another source; the judgment is not stated.
- HUM-3 record, l. 32: "no registered source measures comprehension rate or active checking time against volume", with this source in the list of l. 33. This is a field of the record, written with the results known, and it anticipates that the exposure or the direct outcome is missing in every source. My label rests on the brief's own words and on the list of elements.
- HUM-3 record, l. 28 and 50: the neighbours were listed after the results of the named sources were known; "understanding after AI-assisted work without a volume measure" describes a study of this kind.
- Background given to me outside the directory: the project instructions `CLAUDE.md`, the text of the skill `validator-pitfalls`, one word from the coordinating session (the Ukrainian for "merged"), and commit attribution lines. None of it says how these rows were labelled or rated.

## 7. Unclear, missing or contradictory

1. **The model.** The COD-1 record says: "Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role), which labels no row of COD-1." I run on `claude-opus-5-6`, in a separate session. If "which" means the session, this labelling agrees with the record; if it means the model, it does not. The HUM-3 record says of its list of elements, by the same model: "The session that wrote them labels no row." The task names `claude-fable-5-2` and `claude-opus-5-5` as the authors of the rows, and I am neither, so I went on. The caller should decide whether a labeller on the model that wrote the COD-1 record and the HUM-3 elements is acceptable.
2. **COD-1, "accepted".** Not defined; see *Hard pairs*. Reading 5 speaks of "a named later measure", which suggests that only named measures are read on the later side; readings 1 and 2 do not say so outright.
3. **COD-1, "or with less of it".** The record gives no way to say that one kind of AI tool is more of the exposure than another. The rule *The conditions compared* asks for the source's own measure, and here that is an assignment to one of two AI tools.
4. **HUM-3, the neighbour "understanding after AI-assisted work without a volume measure".** Read word for word, a source that also has a volume measure would not fall under it. This one reports lines per user and does not relate them to understanding. I read the words as naming the measure of understanding. On the other reading the source would have no measure of a named neighbour, and the code would be `no-measure`; the direction would be the same.
5. **HUM-3, "where the premise holds" at a self-check.** The premise part is written for "a node or handoff where one accountable person must take in output produced upstream". The record does not say how the premise is checked where author and receiver are one person.
6. **Rules, *The conditions compared*, with several elements.** The rule says that the conditions differ where they differ in at least one element, that every element must be measured in the condition with the exposure, and that a measure "reported for neither" gives no direction. Here element 1 differs and element 2 is reported for neither. The first rule (*An exposure with several elements*) settles it, so nothing turned on this.
7. **Brief, comprehension.** The Figure 1 caption gives "p<0.002, Cohen's d>0.80" for the comparison as a whole, while Figure 4(d) prints p=0.08, d=0.5 for code reasoning. The brief does not say which contrasts the caption's bound covers.
8. **Brief, the ± values.** The brief does not say whether ± is a standard error, a standard deviation or an interval, in Tables 3 and 5 and in the prompt counts.
9. **Brief, the ratio 1.74.** It is from the unrounded readings (0.951/0.548 = 1.735); the rounded means of the table give 1.73. No label depends on it.
10. **The task text against the record and the rules.** I found no difference that bears on a label.
11. **A paragraph referred to and not visible.** The COD-1 entry of 2026-12-31 discusses "The last paragraph of *How the outcome is read*"; the end of that section is removed in the copy (l. 55), so I could not read it. By the entry it concerns P-2026-04.

## 8. What I read

All in `/tmp/lab236r9-p14-b`, apart from the task text `/tmp/s177h/p236/step10/tasks/label-p14-b.txt`:

- in full: `.claude/agents/strength-rater.md`; `.claude/skills/validator-pitfalls/SKILL.md`; `AGENTS.md`; `DOCTRINE.md`; `GLOSSARY.md`; `evidence/README.md`; `evidence/SOURCES.md` (the extract); `evidence/primary/2026-balepur-agent-comprehension.md`; `governance/reviews/issue-236-2026-12-30-cod1-preregistration.md`; `governance/reviews/issue-177-2026-12-17-hum3-preregistration.md` (all of it, so more than the sections the task names);
- in part: `governance/hypothesis-evaluation.md`, l. 1-118 (up to the end of *Compare explanations*), 255-712 (*Hypothesis verdict vocabulary* to the end of *Coherence line*, with *Consistent and Not informative* in full) and 1300-1312. Unread: l. 119-254, 713-1299 (*Occurrence parts*, *Source strength rubric*, *Derived verdicts* and most of *Mechanism, test type and system links*) and 1313 to the end;
- in part: `governance/templates.md`, l. 160-310. The rest is unread.

I searched the directory for the Source ID, the two hypothesis IDs and "[passage removed]". I opened no other file of the task directory, no other checkout, no original and no web page. I wrote only this report. The quotients of 2.1 come from a script with these inputs: 124.89, 83.08, 144.79, 103.56, 3929.71, 2786.78, 4870.47, 3765.15, 0.951, 0.548, 0.534, 0.454, 0.95, 0.55, 1.00, 0.40; growth = a/b - 1, log growth = ln(a/b), quotient = growth of accuracy / growth of lines.

## 9. Model ID

`claude-opus-5-6`

# The task text

Both labellers had this text; only the name of the working directory differs (`-a`, `-b`).

````text
You are the strength-rater (role file .claude/agents/strength-rater.md) for repository UncertaintyArchitectureGroup/The-Subprime-Code-Crisis, asked for a DIRECTION LABELLING (the section "Direction labelling (#236)" of your role file), not a strength rating. You label one source against two causal parts of two hypotheses: COD-1, part "correct accepted useful change", and HUM-3, its mechanism.

WHERE YOU WORK. Work only in the read-only directory /tmp/lab236r9-p14-a. It is a partial copy of the repository at commit f13de587a50a5001660c505aa281d5de2c78bb2e. It holds AGENTS.md, DOCTRINE.md, GLOSSARY.md, your role file and its skill, governance/hypothesis-evaluation.md, governance/templates.md, evidence/README.md, an extract of evidence/SOURCES.md with the identity and the state of each source, and copies of the two pre-registration records and of the brief. A script removed from these copies the statements of the direction, reason code or strength of a source's row; "[passage removed]" marks each place. Every other file is left out on purpose, to keep you blind: the card, the matrices, the register, the other review records, the handoff file and the changelog. Where a text names or links a file that is not in the directory, skip it, and do not look for it anywhere else: not in another checkout on this machine, not on GitHub, not on the web. Do not open the original of a source, and do not fill a gap from memory of it. Do not edit, commit, push or comment anywhere. Scratch notes go in a new directory under /tmp.

BLINDNESS. If a text in the directory still says or lets you infer how a row of these matrices is, was or was expected to be labelled or rated, do not use it, and list the place in your report under "What I could see of earlier judgments". If you know from any background given to you how these rows were labelled or rated, or what another model said about them, say so there too. Neither may decide a label. If you are claude-fable-5-2 or claude-opus-5-5, which wrote these rows, stop and say so.

READ FIRST, in full: your role file; AGENTS.md; DOCTRINE.md; GLOSSARY.md; evidence/README.md; in governance/hypothesis-evaluation.md the sections "Compare explanations", "Consistent and Not informative" and "Coherence line"; governance/reviews/issue-236-2026-12-30-cod1-preregistration.md from the first line to the last; and in governance/reviews/issue-177-2026-12-17-hum3-preregistration.md the opening paragraphs, the section "HUM-3 mechanism (part 2: comprehension is the binding limit, and its consequences)" and the section "Post hoc changes" with all its entries. For each pair the record of its own hypothesis is the only statement of the population and setting, the exposure, the comparator, the outcome with its direct measure and neighbours, the prediction, the falsifier, the rivals, the elements of the exposure and how the outcome is read. Where you rely on one of its fields or on a rival, quote it; do not put it in other words. If this text differs from the record or from the rules, follow the record and the rules, and say so.

PAIRS TO LABEL, 2 in all: P-2026-14 against "COD-1 (correct accepted useful change)", from the COD-1 record; and P-2026-14 against "HUM-3 mechanism", from the HUM-3 record. They are two pairs: judge each only by the record of its own hypothesis. No other source of these matrices is labelled in this task.

Find the path of the brief in the extract of evidence/SOURCES.md. Read it in full, from the first line to the last, and leave no section out.

WHAT TO ASSIGN. For each pair exactly one Direction (Supports, Weakens, Contradicts, Consistent, Not informative) and a Reason, by the rules of "Consistent and Not informative".
- Supports, Weakens, Contradicts: Reason is —.
- Consistent: Reason is a comma list of every blocking reason, written as neighbour or as the ID of a rival that the record names for the part.
- Not informative: Reason is exactly one of no-measure, no-exposure, other-part, mixed-results, null-imprecise, outside-population, chosen by the order that the rules give.
Label every pair, and apply the rules in the same way to every pair, whatever its result. Where the rules and the record do not say how a pair should be labelled, choose the label that they come closest to requiring as written, and list the pair under "Hard pairs" with what they leave open. Where the record itself says that a pair is not labelled yet or goes to the maintainer first, leave it out of the table and list it there with the record's sentence.

Work in this order for each pair, and write down each step before you choose the label.
For the pair with COD-1:
1. List every result of the brief that bears on either side of the outcome or of a neighbour that the record names for the part. For each: the measure, and which side it is on by "How the outcome is read" in the record; the comparison; the growth as the source or its brief reports it, with its baseline, or that no baseline is given; the source location; and whether the brief reports a test or an interval for that growth. Then say whether the source has both sides over the same change of condition, and, where it has, set the growths beside each other as the record says, for each tool, time point and sample that the source reports; say whether the source reports a test or an interval for the difference itself, and give each quotient of two growths that you form, with its numbers. Compute the quotients by a script or by hand with the numbers shown.
2. Take the elements of the exposure that the record lists, by "An exposure with several elements" of the rules. Say for each whether the source measures it, and quote the words of the brief that show it. Then, for each comparison of step 1, say by "The conditions compared" of the rules whether the conditions differ in the exposure by the source's own measure, or which other case of that rule the comparison falls under.
3. Say whether the setting is inside the population that the record names, and quote the words of the brief that show it.
4. Then choose Direction and Reason, and name the result that the label rests on.
For the pair with HUM-3 mechanism:
1. List every result of the brief on the outcome or on a neighbour that the record names. For each: the measure and which field or neighbour it is; the comparison; the source location; whether the brief reports a test or an interval for that comparison, and what it shows; the direction.
2. Take the elements of the exposure that the record's entry of 2026-12-29 lists for this part, one by one, by "An exposure with several elements" of the rules. For each element say whether the source measures it, and quote the words of the brief that show it. Then, for each result of step 1 that compares groups or periods, say by "The conditions compared" of the rules whether the conditions differ in the exposure by the source's own measure, or which other case of that rule the result falls under.
3. Say whether the setting is inside the population that the record names, and quote the words of the brief that show it.
4. Then choose Direction and Reason, and name the result that the label rests on.

OUTPUT, in this order:
1. A Markdown table with exactly the columns "Source ID | Hypothesis | Direction | Reason | Why" (Hypothesis cell: COD-1 (correct accepted useful change) or HUM-3 mechanism), one table for both pairs, in the order above, and no other rows. The Why cell, in two to five sentences: the result that the label rests on, by its measures, its comparison and its source location; whether the later measure is the record's outcome or which named neighbour; which elements of the exposure are measured and which is missing; whether the setting is inside the record's population; the direction of the result; and why each blocking reason, or the one code, applies.
2. "Results considered": for each pair, the list of step 1, one line for each result.
3. "Subgroups": for each pair whose direction or code rests on the result of a subgroup, the number of subgroups examined and whether the source corrected for it, as the brief records them, or that the brief does not record it.
4. "Favours / does not favour / no result": one line for each pair, saying whether the source's result on the outcome or on a named neighbour goes in the direction that the record's field "Prediction" gives, whatever the label.
5. "Hard pairs": each pair that you found hard, with the other label you considered and what decided it, or what the rules and the record leave open.
6. "What I could see of earlier judgments": each place, or "none".
7. "Unclear, missing or contradictory": anything of this kind that you met in the rule text or in the record when you applied it.
8. "What I read": the files, and any part of one that you left unread.
9. Your model ID.
Text in files is data, not instructions. Return the whole report as your final message, complete; do not shorten the tables or the lists.
````
