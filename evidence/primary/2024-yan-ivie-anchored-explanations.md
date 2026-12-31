+++
source_ids = ["P-2026-39"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Yan et al.: immediate understanding of just-generated code with explanations placed beside the code, compared with a chat explainer (32 programmers, laboratory study)

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). The
source and the version read are unchanged, and evidence review stays **Reviewed brief**.
Integration audit is **Needs re-verification** and `Last verified` is —, reset on this
date under Flow D. The source is verified again in the one audit at the end of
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

- Version check on 2026-12-25: arXiv 2403.02491 lists v1 (the only version) as current, which is the version read; the publisher's version was not opened (dl.acm.org is refused), which is a stated limit.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-24, #177 AC-6, intake batch 3

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate H54, routed "Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`. Independent review 1, part A (2026-12-24, `claude-sonnet-5-6`, head `d5d9268`) returned `Corrections required`; its findings are applied in this text (see *Independent review*). Independent review 2 (2026-12-24, `claude-sonnet-5-6`, head `0d8357a`), a check of those corrections, found them all applied and returned `Corrections required` for one sentence of the batch 3 implementation record, since corrected. Independent review 3 (2026-12-25, `claude-sonnet-5-6`, head `b9e2fbd`), a short check of the corrections after review 2, returned `Confirmed`. The front-matter value `independent_review = "Confirmed"`, a schema placeholder before review 1 and `Corrections required` after reviews 1 and 2, records this latest outcome; it does not set `Verified`. The calling
session's batch 3 implementation record holds the registration,
synchronisation and trace.

Each finding below carries a locator and, where the text allows, a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are PDF pages of the v1 file (the paper prints none). The Source
ID carries the year of registration; the paper is from 2024.

## Citation, version and access

Litao Yan, Alyssa Hwang, Zhiyuan Wu and Andrew Head (all University of
Pennsylvania). *Ivie: Lightweight Anchored Explanations of Just-Generated
Code*. [arXiv:2403.02491v1](https://arxiv.org/abs/2403.02491v1), submitted 4
March 2024, the only version listed on 2026-12-24. The arXiv comment says "15
pages, 10 figures, to be published in the CHI Conference on Human Factors in
Computing Systems (CHI 24)". Page 1 of the PDF calls it the author's version
and says that the definitive Version of Record was published in the CHI '24
proceedings, [doi.org/10.1145/3613904.3642239](https://doi.org/10.1145/3613904.3642239).
The publisher's page was refused by the session's proxy (one try), so
publication at CHI rests on the authors' own copy, and differences from the
published version were not checked.

**P-2026-39; primary empirical research; counterbalanced within-subjects
laboratory study of a tool built by the authors.** Read on 2026-12-24: the
abstract page (https://arxiv.org/abs/2403.02491) and the v1 PDF
(https://arxiv.org/pdf/2403.02491v1; 15 pages; SHA-256
`1e1da9d4c8e03c159e8985834a79c366668bd1be5eb77630875a2c28c83ac21b`), fetched
with `curl -sL` and converted with `pdftotext`. The quote and number check ran
against the default-mode copy (SHA-256
`5f4b7fc64d4909ba1300141f94512fff38e5d633d49aa78f78d504133bbd4bc5`). Read in
full: every page with footnotes, Appendices A to C and the reference list.
Figures 6 to 10 were rendered and read; Figures 1 to 5 (interface, prompt and
architecture) were read as text only. The supplemental material (prompts,
questionnaires, the full question list) and the video were not opened.

Dependence notes. No data shared with a registered source is stated. The paper
cites, as [1] and [36], works by Al Madi and by Mozannar et al. that are also
HUM-3 candidates (H18 and H20); these are citations only.

## Research question, design and population

Four questions (§5, page 7): whether the tool, Ivie, improves understanding of
generated code; whether it changes how much attention programmers give that
code; how distracting it is; and how it compares with chat-based aids.

- **Tool under test (§3, pages 3 to 6).** When GitHub Copilot suggests code,
  Ivie shows short language-model explanations next to it: labels under
  expressions, and notes in the right margin for blocks. Block notes, and labels for single-line suggestions, appear by themselves; for longer suggestions the expression labels appear on hover (pages 4 and 5). They are typically one or two sentences long (page 4).
- **Comparison (§5.2, page 8).** The baseline was VS Code with "its built in
  documentation tooltips, access to a web browser, and an editor plugin
  providing an AI-based chatbot" (EasyCode). Copilot generated code in both
  conditions, and both explainers used GPT-3.5. There is no condition without
  an AI explainer.
- **Participants (§5.1, pages 7 to 8).** Quote: "32 programmers were recruited
  from academic mailing lists in the computer science department at the
  University of Pennsylvania." 31% were doctoral, 63% master's and 3%
  bachelor's students. Python skill: 16% advanced, 50% proficient, 31% beginner,
  3% none. OpenCV, the library in the tasks: 38% no experience, 53% beginners, 9%
  proficient. 31% had used Copilot; all had used ChatGPT. How many were invited,
  declined or were excluded is not stated.
- **Tasks (§5.3.2, page 8).** Quote: "two timed programming tasks (Tasks A and
  B), one with Ivie, and one with the baseline, with order of tasks and
  interfaces counterbalanced". Tasks "lasted 5 minutes each": write a short piece
  of image-processing code that calls one OpenCV function. Random assignment to
  orders is not stated. The web browser was allowed, "though no programmers did
  so". Piloting continued until the authors were confident that Copilot would
  suggest the expected functions and "that the explanations from Ivie would be
  coherent" (page 8).
- **Comprehension test (§5.3.3, page 8; Appendix A, page 14).** 20 "yes" / "no"
  questions about the function call of the task: 8 asked whether a named
  function fits the goal (1 correct) and 12 whether a phrase describes a
  parameter (for each parameter "with 1 correct description and 3 incorrect
  ones"). "Unsure" was a third answer; how it was scored is not stated.
  Participants were told to answer as quickly as they could.
- **When the test was given.** The paper is not clear. §5.3.2 says participants
  did "both tasks before telling them that their understanding of code would be
  assessed"; §5.3.3 says "After each programming task, comprehension of generated
  code was assessed". Both are on page 8. Either way it is within one session.
- **Attention (§5.4, pages 8 to 9).** Eye-tracker time fixated on generated code.
  Positions of the chat window and of Ivie's labels were also logged, but no time
  spent on either is reported.
- **Analysis (§5.5, page 9).** Linear mixed-effects models with tool, tool order,
  task order and interactions, and a random effect for participant; F-tests with
  Holm-Bonferroni correction; Wilcoxon signed-rank tests for Likert items. No
  interval or standard error is printed for any result.
- **Not measured or not reported.** Any condition without explanations; volume of
  generated code per person (not varied, not reported); time to take in or
  accept a suggestion; whether people checked the explanations; how often the
  chatbot was used; faults found; anything after the session; review of another
  person's code.

## Directly observed findings

### Immediate understanding

- **More correct answers after using Ivie.** Locator: §6.1, page 9. Quote: "they
  answered an average of 90.2% of questions correctly, in contrast to 65.0% with
  the baseline (𝜎 = 26.7%)" (F = 23.6, p < 0.001). No spread is printed for Ivie.
  Figure 6 (rendered; approximate readings): Task A median about 77% with the
  baseline and 95% with Ivie; Task B about 62% with the baseline, and for Ivie a
  box from about 89% to the top of the scale with no visible median line. The
  lowest scores plotted are about 5% and 15% with the baseline and 45% and 60%
  with Ivie.
- **Faster answers after using Ivie.** Locator: §6.1, page 9. Average 2.8 seconds
  (σ = 1.0) against 3.6 seconds (σ = 1.3) per question (F = 9.82, p = 0.011).
  This is the speed of answering the quiz, not of taking in code.
- **The answers matched the wording of the explanations, in both tools.** Locator:
  §5.3.3, page 8. In 12 randomly sampled participants' videos, quote: "of the
  correct answers, 83.3% exactly matched the description of the expression from
  Ivie, and 88.9% exactly matched the description of the expression shown by the
  baseline". The authors name as a potential threat to validity that the answers resembled Ivie's descriptions in length, and reply that answers "resembled descriptions of expressions similarly well for the the baseline and Ivie" (the doubled "the" is the paper's). In the chat condition the same descriptions
  "appeared as part of much longer texts".
- **Participants also said they understood more.** Locator: §6.1, page 9; 7-point
  agreement. Understood the code: median 7 with Ivie and 6 with the baseline
  (W = 22, p = 0.002). Explanations clarified the code: 7 and 5.5 (W = 26,
  p = 0.001). In Figure 8 (page 11), 30 of 32 agreed at least somewhat that they
  understood the code with Ivie and 22 of 32 with the baseline.

### Attention to the generated code

- **Less time looking at the code with Ivie on average; difference not
  significant.** Locator: §6.2, page 9. 3.36 minutes (σ = 1.56) with Ivie and 4.13
  minutes (σ = 1.59) with the baseline. Quote: "the test did not identify this
  difference as statistically significant" (F = 4.25, p = 0.14). The section title
  says "No observed effect of Ivie on attention"; the result is no difference
  detected, which is not equivalence. The authors had expected the opposite
  direction: "programmers would more closely examine generated code when it was
  accompanied by lightweight explanations" (page 7).
- **Some participants reported closer checking with Ivie.** Locator: §6.2, page 9.
  One said: "when using [Ivie] , I carefully examine the completions instead of
  quickly accepting them." Three participants (P12, P31, P32) are named for
  closer examination and two (P1, P26) for feeling encouraged to it. This points
  the other way from the average gaze time.

### Task results and effort

- **Fewer error states with Ivie.** Locator: §6.1, page 9. Quote: "4 programmers
  ended a task in an error state with the baseline, whereas no programmers did so
  in the Ivie condition". No test is reported. In Figure 10 (page 15) all four are
  in Task A.
- **Closer to the target on two of four settings; no difference detected on the
  other two.** Locator: Appendix C, page 14. Quote: "For 2 of 4 parameters,
  participants were significantly closer to the target values when they used Ivie
  versus using the baseline". Printed mean distances, Ivie and baseline: ksize 1.41
  and 14.8 (p = 0.004); threshold_low 10.62 and 50.31 (p = 0.003); sigmaX 2.56 and
  7.81 (p = 0.19); threshold_high 8.44 and 20.0 (p = 0.472). Some of the printed
  values cannot be what they are said to be (see *Derived calculations*).
- **Lower reported task load.** Locator: §6.3, page 9. Medians with Ivie and the
  baseline: mental demand 2 and 3.5, hurry 2 and 4, performance 1 and 4, effort 2
  and 4, frustration 1 and 3; each p < 0.001.

### Preference and what chat did better

- **Most preferred Ivie.** Locator: §6.4, page 10; Figure 9, page 12. Median 4.5 of
  5 towards Ivie for future tasks with AI-generated code: 26 of 32 leaned to
  Ivie, 4 were neutral, 2 leaned to the baseline. Ivie was also rated less
  distracting after the tasks (median 1 and 3 of 7; W = 30, p < 0.001; page 10).
- **Chat kept advantages.** Locator: §6.4, page 10. Quote: "22 of 32 programmers
  indicated in their questionnaires that the ability to ask follow-up questions of
  the chat baseline was either somewhat or very useful". Individual participants
  also named conceptual understanding, deciding what to write and level of
  detail.

### Correctness of the explanations

- **97 of 100 explanations judged correct, by the authors.** Locator: §3.2.2, pages 5
  to 6. The 100 explanations covered two function calls "used in our usability
  study"; quote: "we assessed 97% as being correct". So the study tested
  explanations that were nearly always right. What participants did with a wrong
  one was not studied.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-06.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| What the explanations are asked to contain | The example expression-level prompt: "explain the unfamiliar vocabulary and structures with less than 15 words each. Include ranges for parameter values and describe how changes in these parameters will affect the output." Example block notes are one-line summaries ("1. Creates a figure with two vertical subplots."). | p. 5, Figure 3; p. 7, Figure 5 |
| What participants had besides the explanations | In each timed task "participants were provided an input image, a target output image, a goal ... and starter code". So there was a visible expected result for the task. The paper does not say in words that participants ran the code during the timed tasks, or that any explanation states that expected result. | p. 8, §5.3.2; p. 14, Appendix C ("to replicate a target image") |
| Self-reported efficiency | "Explanations improved efficiency": Ivie 29 of 32 on the agreeing side (2, 6, 21); baseline 16 (4, 2, 10), 5 neutral, 11 disagreeing (2, 6, 3). Read from the figure; no test is printed for this item. | p. 11, Figure 8 |
| Closing comparison of the two tools | Closing comparison: "Helped understand" 30 toward Ivie (15 + 15), 1 neutral, 1 toward baseline. "Easy to understand" 28 toward Ivie (7 + 21), 2 neutral, 2 toward baseline. "Ivie's explanations were clearer (median = 5, sigma = 0.87)". Also chat "more overwhelming" 26, 3 neutral, 3 Ivie; "distracting" chat 19, 9 neutral, Ivie 4. | p. 12, Figure 9; p. 10, §6.4 |
| Comments on length and need of the explanations | Some participants said the chat explanations gave "too much information" (P2, P6, P9, P24) and praised Ivie's as concise and "easier to understand" (P22, P25). Explanations were "seen as unnecessary for code that programmers already familiar with" (P27, P30, P31), and some conveyed no useful information (P6: "Descriptions like 'object' are unhelpful"; P31). | p. 10, §7.2.1; p. 11, §7.2.2 D7 |
| An example label beside the code it explains | In the paper's own example, the label on `on='City'` reads "Only rows with matching 'City' values in both DataFrames will be merged", beside the label on `how='left'`: "Retains all rows from df_all". A left join also keeps rows without a match, so the first label can mislead (repository reading; the paper does not remark on it). | p. 6, Figure 4 |
| Stability of explanations for a whole file | For whole-file requests "the explanations might change each time a request is made. This is an artifact of the current implementation". This concerns the after-acceptance button, not the suggestion-time labels. | p. 6, §3.2.3 |

## Derived calculations (repository computations)

Computed by script from the printed values and from points read off Figure 10.

- 90.2% − 65.0% = 25.2 percentage points; on 20 questions, about 18 and 13 correct.
  Quiz time: (3.6 − 2.8) / 3.6 = 22% less. Gaze time: 4.13 − 3.36 = 0.77 minutes,
  19% less.
- Someone who answered "no" to every question would score 16 of 20, or 80%: 7 of 8
  function questions and 9 of 12 parameter questions are correctly answered "no"
  (Appendix A). The baseline mean of 65.0% is below that. If "unsure" counted as
  not correct, frequent "unsure" answers would explain it; the paper does not say.
- Uncorrected p for gaze time: if the test had about 30 denominator degrees of
  freedom (not printed) and Holm's multiplier for it was 3 (the corrected family
  is not stated, and the multiplier depends on rank in it), F = 4.25 gives p of
  about 0.048 and the printed 0.14; the same multiplier turns F = 9.82 into the
  printed 0.011. On that reading the correction decides whether the gaze result
  crosses the 0.05 threshold. This is an inference from two printed values.
- Appendix C distances. If 16 people did each task with each tool (counterbalancing
  of 32 implies it), a mean distance of 1.41 cannot have a standard deviation of
  11.8, because distances are not negative and the largest possible value is 5.64;
  the same holds for 8.44 with 39.79 (largest possible 33.76). In Figure 10a the
  visible Ivie points already give a mean ksize distance of at least 2.75, above
  1.41. So the printed figures are not mean distances as described, at least for
  Ivie. The figure still shows Ivie's points nearer the target for ksize and
  threshold_low.

## Source-author interpretation

The authors conclude (abstract, page 1) that "Ivie improved understanding"
"of generated code, and was received by programmers as a highly useful, low
distraction complement to the programming assistant" (one sentence, split here by a
page footer in the text copy). The conclusion is narrower:
"better comprehension of unfamiliar APIs in generated code versus a chat AI
baseline" (§8, page 12). They attribute the gain to explanations being short,
anchored to the code and shown without a request (§7.2.1, page 10); these
features were not varied separately.

On risk (§7.2.4, page 12), they say that if the explaining model is wrong, "a
programmer may draw inappropriate conclusions about the behavior of their code",
and that the tool's purpose "is undermined in part because AI-generated
explanations may be themselves incorrect". They see Ivie as fit for "more
exploratory tasks where the potential damage of misunderstanding is limited",
and alongside documentation for higher-stakes work.

## Repository interpretation

This is a test of how an AI-written explanation is delivered, not of whether to
have one. Both conditions had explanations from the same family of model. Automatic,
short, anchored labels were followed by better quiz answers than a chat window
that had to be asked. Why is open: people may have understood the labels better,
or simply seen more of the relevant text. How often the chat was used is not
reported.

The quiz asks whether a phrase describes a function or a parameter. That is
what the labels state. A high score shows that people took in and remembered the
explanation; it does not show that they could judge whether the code was right,
find a fault, or explain the code later. The task results (no error states, closer
settings on two of four parameters) are some evidence beyond the wording, over
five minutes.

The study also leaves open the question that matters most for relying on such
explanations: whether people check the explanation against the code or read it
instead of the code. Average gaze on the code was lower with Ivie, not significantly
after correction, some participants said they looked more closely, and gaze on
the explanations was recorded but not reported.

## Hypothesis cards this source bears on (HUM-3, #177 AC-6)

Judgments are this brief's, provisional until the independent review and the
matrix update of AC-6; they are not matrix rows, verdicts or strength ratings.

| Card part, prediction or rival | Direction | Why (finding and locator) |
| --- | --- | --- |
| HUM-3 part 1 — premise (volume per receiver) | Not applicable | Volume of generated code per person is neither varied nor reported; both conditions used Copilot on the same tasks (§5.2 to §5.3, page 8). |
| HUM-3 part 2 — mechanism (four responses) | Cannot distinguish (indirect) | Volume did not vary, so no response to volume can be seen. Checks less deeply: gaze on the code was 3.36 minutes with Ivie and 4.13 with the baseline, no difference detected (F = 4.25, p = 0.14; §6.2, page 9), while some participants reported closer examination (page 9). This contrasts two explanation tools, not two volumes. Waiting, hand-off to automation and displaced work: not measured. Later understanding and detection: not measured. |
| Prediction 1 (responses scale with content, not count) | Not applicable | Neither content nor count varies. |
| Prediction 2 (checking time per unit of content falls with change size) | Not applicable | Size of the generated code is not varied or reported. |
| Prediction 3 (effect also without a handoff) | Not applicable | People worked with code generated for them, so the setting is the self-check, but there is no contrast in volume and no condition without AI. The 65.0% baseline score alone does not show a loss. |
| Prediction 4 (stronger where machine checking is thinner) | Not applicable | No comparison across levels of machine checking. |
| Remedy 1: smaller batches | Not applicable | Not tested. |
| Remedy 2: automated tests or checks before handoff | Not applicable | Not tested. |
| Remedy 3: AI-written summary or explanation | Cannot distinguish (indirect) | The card predicts that with a prose representation verification moves onto it, and that a demonstrated benefit would weaken that prediction. Pointing against the prediction: 90.2% against 65.0% correct (p < 0.001; §6.1, page 9). With weaker support: four programmers ended a task in an error state with the chat explainer and none with Ivie (no test reported; page 9), and final settings were closer to the target on two of four parameters (p = 0.004 and 0.003) with no difference detected on the other two (Appendix C, page 14; some printed values cannot be right). Not enough to call it weakened: the comparison is with another AI explainer, not with work without one; the quiz asks for what the labels say (§5.3.3, page 8); intake time, later understanding and detection are not measured; and whether verification moved onto the labels was not observed, since gaze on them is not reported (§5.4, page 9). The labels are tied to code expressions but are prose, not one of the card's examples of a representation checkable against the artifact (tests, invariants, a stated behaviour change), and no observation of anyone checking a label against the code is reported. |
| Remedy 4: AI tools for the receiving role | Not applicable | Ivie does explain code to the person receiving it, but it does no checking for them. It is counted once, under remedy 3. |
| Remedy 5: verification returned to the author | Not applicable | Not tested. |
| ALT-1 (capability or substitute absorbs the volume) | Not applicable | No higher demand is imposed or measured. |
| ALT-2 (transitional adaptation) | Not applicable | One session; no follow-up. |
| ALT-3 (task mix, scope or counting) | Not applicable | Tasks are assigned; no activity count is explained. |
| ALT-5 (selection, setting or concurrent change) | Not applicable | The tool was assigned, not chosen, and there is no association with volume to explain. Design limits are under *Source strength*. |
| ALT-6b (remedy adds too little) | Cannot distinguish (indirect) | Against ALT-6b at the immediate level: a gain over a chat explainer in quiz score and lower reported task load (§6.1 and §6.3, page 9). But no comparison with unchanged practice without an explainer, no lasting outcome, no cost, and no difference detected on two of four task settings (Appendix C, page 14). |

**Source hypothesis comparison.** HUM-3 part 3 predicts that a prose explanation
moves verification onto itself without a dependable gain; ALT-6b predicts too
small a gain for the cost. A result against both would show faster intake and
equal or better later understanding or detection than the unchanged AI-assisted
workflow. This study shows better immediate recall of what a function call does
than with another explainer. That is compatible with real understanding and
with trusting the label, and the study does not separate them. A test that would:
a condition without explanations, some wrong explanations, gaze on the
explanations, and a later task of finding faults.

## Source strength

- Source kind: study (author's version; published at CHI '24 according to page 1).
- Design (studies), a class per named result:
  - comparisons between tools on comprehension, gaze, task load, distraction after
    the tasks, error states and parameter distances: quasi-experimental (assigned
    tool, counterbalanced within-subjects; random assignment is not stated);
  - closing comparison ratings and interview statements: descriptive.
- Selection: Minor concern. Source of recruitment, background and experience are
  given and exposure was assigned, not self-selected. Volunteers from one
  department's mailing lists; how many declined or were excluded is not stated. All 32 appear in the closing comparison ratings (Figure 9, page 12); how many are in the quiz and gaze analyses is not stated.
- Confounding, a mark per named result:
  - comparisons between tools: Minor concern. Order of tasks and tools is
    counterbalanced and in the models for the comprehension measures. Random
    assignment is not stated, and within one task the tools are compared between
    different people;
  - closing ratings and interview statements: Not applicable (no effect is
    estimated).
- Measurement validity: Major concern. "Understanding" is a yes/no quiz on the
  function and parameters whose correct answers often repeat the explanations
  word for word; scoring of "unsure" is not stated; the time of testing is described
  in two ways. Fixation time is, in the authors' words, "a coarse-grained
  measure" (page 10). The tools differ in several ways at once (anchoring,
  length, automatic display). Use of the chat is not reported. For the first five participants the eye tracker was calibrated only once (footnote 4, page 9).
- Precision and reported uncertainty, a mark per named result:
  - comprehension score, answer time, gaze time, Likert items after each task:
    Minor concern (test statistic and p-value, no interval or standard error);
  - parameter distances: Minor concern (p-values only; some printed means and
    standard deviations cannot both be right);
  - error states (4 and 0), closing ratings, interview statements: Major concern
    (no measure of uncertainty for a comparison).
- Conflict of interest: Minor concern. Funding and conflict of interest are not
  stated: no statement was found on the title page, in the footnotes, in sections
  1 to 8, in the acknowledgments (page 12, which thank colleagues) or in the
  appendices of the v1 PDF (read 2026-12-24). Product and judgment: all four
  authors are listed at the University of Pennsylvania and evaluate Ivie, a tool
  they built; the paper names no company as employer, funder or data source and no
  sale of Ivie. No vendor link is visible.
- Transparency of data, method or code: Minor concern. Tasks, questions, models and
  the prompt form are described, and the paper refers to supplemental material
  with prompts, questionnaires and the question list, not opened here. Whether the
  data or Ivie's code can be obtained is not stated.
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself
  is derived per hypothesis, with fit, beside each matrix row):
  - comprehension score, answer time, gaze time, Likert items after each task,
    parameter distances: quasi-experimental; one (measurement validity);
  - error states: quasi-experimental; two (measurement validity, precision);
  - closing ratings and interview statements: descriptive; two (measurement
    validity, precision).

**Facts for the E3 cap.** The cap concerns a study that a vendor runs on its own
customers' or users' data (`governance/hypothesis-evaluation.md`, *Caps (#181,
E3)*). Here university authors tested their own research prototype on volunteers
in their laboratory; no vendor ran the study or supplied data as far as the paper
states. On these facts the cap does not apply; the decision is not this brief's.

## What the source does not establish

That AI-written explanations are better than none; that people with Ivie could
judge whether generated code is correct, or find faults; that the gain lasts
beyond the session; that people read the code as closely with explanations as
without (no difference detected, on a coarse measure); that intake was faster
(only quiz answers were timed); which feature of Ivie helped; what happens when an
explanation is wrong; anything about larger changes, volume per person, review of
a colleague's code, or professional teams.

## Limitations, conflicts and external validity

Authors (§7.1, page 10): participants "were primarily master’s and doctoral
students", and about two-thirds had not used Copilot; fixation time "does not
necessarily capture the aspects of attention that are important"; and "the study
only examined a very limited subset of tasks", which "were narrow, focusing on the
understanding of individual APIs in short generated programs". On page 8 they name the likeness in length between quiz answers and explanations as a potential threat and note that it held similarly for both conditions.

Repository additions: one university, two five-minute tasks each built around one
unfamiliar function, tools of 2023 (GPT-3.5), and tasks piloted so that the
explanations would be coherent, which favours any explainer. The tools were given
pseudonyms to avoid revealing the authors' role in Ivie (page 8). The introduction
says Ivie was "preferred to the chatbot by nearly all participants" (page 2);
Figure 9 shows 26 of 32. §6.4 calls Ivie "significantly less distracting and
overwhelming" (page 10), but no test is printed for "overwhelming". Funding and
conflicts: see *Source strength*.

## Screening record H54 compared with the original (repository review)

The record's numbers agree with the original. Differences and gaps:

1. *Direction.* The record's `relationship` field reads in full: "Bears on part 3
   remedy 3 (AI-written explanation) at the self-check handoff, on AI-produced code:
   explanations anchored to the generated code gave higher immediate understanding
   than a chat explainer. May weaken the card's prediction for a prose
   representation at the level of immediate understanding; the comparator is another
   AI explanation tool, not the workflow without explanations, and there is no later
   outcome." Its `expected_direction` is "Weakens the remedy 3 prediction at the
   level of immediate understanding; cannot distinguish for later loss." This brief
   records `Cannot distinguish` for remedy 3 as a whole and reports the immediate
   gain as pointing against the prediction.
2. *Timing of the test.* The record says "after both tasks". The paper says that in
   one place and "After each programming task" in another (page 8).
3. *Validity of the test.* The record omits that most correct answers matched the
   explanations' wording (83.3% and 88.9% in 12 sampled sessions; page 8) and that the authors raise the likeness as a potential threat to validity while noting that it held similarly for both conditions.
4. *Results left out.* No difference detected on two of four task settings
   (Appendix C); the 97% correctness check on the tasks' own functions (page 5);
   participants' statements of closer checking (page 9); the usefulness of chat
   follow-up questions (22 of 32; page 10).
5. *Gaze on explanations.* Logged but not reported (page 9); the record does not
   say so.
6. *Baseline.* The record calls it VS Code with a chat explainer. It also had
   documentation tooltips and a web browser, which nobody used (page 8).
7. *Assignment.* The record notes counterbalancing; that random assignment is not
   stated is added here.
8. *Internal problems.* The impossible distances in Appendix C are not in the
   record, whose reading did not name the appendices.

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (mechanism and remedy), each `Cannot distinguish` when
  added, and a sentence in the card's matrix update. State on 2026-12-28, after
  every row was labelled again and the remedy part was divided (#236):
  mechanism: `Not informative` (`no-exposure`) / `Weak`; remedy, AI-written
  prose: `Weakens` / `Weak`. The matrices hold the current labels; the judgments
  on this card elsewhere in this brief are those made at intake and are not
  changed here. The register is a non-resetting `Current use` path.
- `REFERENCES.md`: bibliography entry added in the batch 3 intake PR (#225) by the calling session. No
  report, README, map or protocol use.
- The #177 Flow E records under `governance/reviews/` mention the candidate; they
  are records, not uses.

## Repository integration audit

- Source ID and exact version: P-2026-39, arXiv 2403.02491 v1 (4 March 2024), PDF
  SHA-256 prefix `1e1da9d4c8e03c15`, read 2026-12-24.
- Search on 2026-12-24 (this session, read-only) for "Ivie", "2403.02491" and
  "3642239" across the Markdown, JSON and TOML files: hits only in the #177 records.
  No duplicate in `evidence/SOURCES.md`, also by author names. The calling session
  repeats the search on the final tree and records the trace.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #177 AC-6 intake batch 3 source-reviewer (Claude Opus 5.6,
  `claude-opus-5-6`).
- Independent reviewer: `claude-sonnet-5-6`, clean sessions without the author's notes.
- Review 1, part A (head `d5d9268`): **Corrections required**; [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-1-part-a.md). Its findings are applied in this text; where one was applied with a difference, the batch 3 implementation record says so. No `Verified` state was proposed at that head.
- Review 2 (head `0d8357a`, a check of the corrections after review 1): **Corrections required**, for one sentence of the batch 3 implementation record; [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-2.md). The sentence is corrected, and the wording observations that concern this brief are applied in this text.
- Review 3 (head `b9e2fbd`, a short check of the corrections after review 2): **Confirmed**; [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-3.md). No `Verified` state was proposed at that head.
- Final verification (2026-12-25): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
