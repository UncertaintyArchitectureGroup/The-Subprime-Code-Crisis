+++
source_ids = ["P-2026-38"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Martin-Lopez et al.: task completeness and answers to questions about one's own code, with and without AI assistants (69 students, researchers and professional developers)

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

- Version check on 2026-12-25: the file served at the author's address has the same SHA-256 (`2e228e9a…58207c85f`) as the copy read; the publisher's version was not opened (ieeexplore.ieee.org is refused), which is a stated limit.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-21, #177 AC-6, intake batch 2

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate H16, routed "Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this change does not propose `Verified`. The front-matter value `independent_review = "Corrections required"` was the pre-review placeholder used in these intakes. Independent review 1 (2026-12-21) returned `Corrections required`; its findings are applied in this text (see *Independent review*). Independent review 2 (2026-12-21) returned `Corrections required` for this state wording. Independent review 3 (2026-12-22, head `ba3efd1`), a check of those corrections, returned `Confirmed`; that is the recorded outcome. It does not set `Verified`.

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are those printed on the author's version, which equal the PDF
pages (1 to 14). The paper's labels are kept: WAI is the treatment with AI
support allowed, NAI the treatment without it.

## Citation, version and access

Alberto Martin-Lopez, Rosalia Tufano, Emanuela Guglielmi, Ana B. Sánchez, Ana
Lourdes Sanz, Simone Scalabrino, Rocco Oliveto, Sergio Segura and Gabriele
Bavota. *More Code, Less Understanding? On the Impact of AI Assistants on
Developers' Productivity and Code Ownership*. IEEE Transactions on Software
Engineering, 2026,
[doi.org/10.1109/TSE.2026.3679627](https://doi.org/10.1109/TSE.2026.3679627).

**The accepted author's version was read, not the publisher's version.** The
header of every page says the article "has been accepted for publication in
IEEE Transactions on Software Engineering" and that this version "has not been
fully edited and content may change prior to final publication". It carries no
volume, issue, page range or publication date. Peer review is inferred from
acceptance by the journal; the publisher's page was not seen. Licence printed
on the file: Creative Commons Attribution 4.0.

**P-2026-38; primary empirical research; randomised within-subject crossover
experiment with two sessions, run six times in three countries.** Read on
2026-12-21: https://sscalabrino.github.io/files/2026/TSE2026MoreCodeLess.pdf
(14 pages; 300,918 bytes; PDF created 26 March 2026 and modified 1 April 2026
according to its metadata; SHA-256
`2e228e9af3b2c04e78b1aea325c3e7efb24bd28424bb0cee8d7198f58207c85f`), fetched
once with `curl -sL` and converted with `pdftotext` in layout and default
modes. Read in full: every page, including Tables I to VIII, the footnotes,
the acknowledgements and the reference list. Figures 1, 2 and 3 were rendered
and read.

Not opened. The DOI redirects to ieeexplore.ieee.org, which the session's
proxy refused (HTTP 403, one try). The replication package
(https://github.com/seart-group/productivity-ownership-study, reference [11])
was refused as well (HTTP 403, one try), so the prompts, checklists,
questions, logs and data were not inspected.

Dependence notes. Rosalia Tufano and Gabriele Bavota are also authors of
[P-2026-08](2026-crupi-manual-vs-automated-review.md), a different study with
different data. HUM-3 candidate F07 shares authors with this paper, as the
search records note. The paper cites, without stated data sharing, P-2023-01
([4] and [25]), P-2023-03 ([33]) and P-2025-19 ([36]).

## Research question, design and population

- **Questions (§II, page 2).** RQ1: "To what extent does AI-based support
  impact the productivity of developers during coding tasks?" RQ2: "To what
  extent does the availability of AI-based support during code writing impact
  the developer's code ownership?"
- **What "code ownership" means here (§II, page 2).** Quote: "we
  operationalize it through participants' ability to answer questions about
  code they had just implemented, and therefore treat it as a short-term,
  comprehension-based proxy for code ownership." This brief calls the measure
  *correct answers about one's own code*.
- **Participants (§II-A, page 2; Table I; §II-D, page 7).** Convenience
  sample of 90 (42 BSc and 21 MSc students, 9 researchers, 18 professional
  developers). 21 were excluded: five did not complete the experiment, eight
  "did not manage to write enough code so that o1 could generate the required
  questions", three worked in a project outside the predefined one, three
  never opened the questions, and two used AI when it was not allowed. The
  paper does not say in which treatment the eight fell short. Analysed: 69
  (34 BSc, 13 MSc, 8 researchers, 14 professionals from four companies), in
  Italy, Spain and Switzerland. Time analyses use 53, because 16 students
  stopped the logging plugin.
- **Experience (Figure 1, page 3, rendered; approximate).** Median about 3 years of programming overall, 2 for BSc students, 3 for MSc students, 7.5 for researchers and 6
  for professionals. All participants had used AI tools before (§II-C, page 6).
- **Design (§II-B, page 4; Table III).** Each participant did one development
  and one evolution task, one with and one without AI, in two sessions;
  "participants were randomly assigned to one of the four groups" that
  counterbalance order and task type. Analysed groups: 18, 18, 17 and 16.
- **Tasks (Table II, page 4).** Eight tasks in Java or Python, matched to the
  participant category: D1 and E1 for researchers and professionals, D2 and E2
  for students at one university, D3 and E3 for BSc and D4 and E4 for MSc
  students at another. D4 and E4 concern test code. The authors chose "popular
  domains on which LLMs work reasonably well" (§II-A, page 4).
- **Exposure (§II-B, page 4; §IV, page 12).** With AI, GitHub Copilot was
  installed and participants could use "any AI-based tools they want"; without
  AI, other online resources stayed allowed. Quote: "we did not collect
  detailed logs of AI tool usage". Exposure is therefore permission to use AI,
  not measured use, and accepted generated content is not measured.
- **Procedure (§II-B, pages 5 and 6).** Up to 75 minutes per task, then up to
  20 minutes of written questions about the participant's own code. Quote:
  "they were only allowed to look back at the code they wrote to answer the
  questions, without any support". It is an immediate, open-code test, not a
  test of memory.
- **Questions (§II-B, page 5; §II-C, pages 6 and 7).** Written by the OpenAI
  o1 model from each participant's own code: nine per task (six closed, asking
  where something happens, and three open), or six open ones for D4 and E4.
  Two authors discarded 120 of 1,170 as trivial or not meaningful; an average
  of 7.6 per task remained (range 4 to 9).
- **Outcomes (§II-C, pages 6 and 7).** Completeness: a 0 to 100 checklist
  score that credits a sub-task only when it is "fully functional" (second
  rater, ICC 0.96). Correct answers: right or wrong, graded by one author and
  checked by another (7 disagreements). Secondary: implementation time and
  answering time from the logging plugin. Quote (§IV, page 11): "authors were
  not aware of the specific treatment linked to the code and answers they
  inspected".
- **Models (§II-C, pages 6 and 7).** Mixed-effects models with participant and
  run as random effects and education, position, experience, task and session
  as controls: linear for completeness, log-normal for times, logistic per
  question for correct answers. Period and carryover checks: a Treatment ×
  Session interaction, and an analysis of session 1 alone. A registered
  analysis plan is not mentioned.
- **Dates.** Not stated. The text says one group had studied Java in "the
  previous semester (Fall 2024)" (§II-A, page 4).
- **Not measured.** Lines or content accepted from AI, time spent checking the
  code before finishing, understanding at a later date or without the code in
  view, defects found, any handoff to another person, and any reduction of what
  a reader must read.

## Directly observed findings

### RQ1: output per person

- **More of the task completed with AI.** Locator: §III-A, page 8; Table V.
  Quote: "the median completeness achieved without AI support is 35, compared
  to the 84 reached when AI was used". Quote: "WAI increased completeness by
  42.99 points relative to NAI (95% CI [36.26, 49.72])"; Table V prints
  [36.12, 49.86], p < 0.001. The effect remains in the interaction model
  (39.1, 95% CI [28.5, 49.6]) and in session 1 alone (38.0, 95% CI [26.7,
  49.2]), both p < 0.001 (page 9), and for professionals and researchers alone
  (p < 0.001, no estimate printed; page 12).
- **Largest completeness in the test-writing task D4.** Locator: §III-A, pages
  8 and 9. With AI "a median completeness of 100 (average 90)", without AI "a
  median of 42.5 (average 46)". No interval or test is printed for this
  contrast.
- **Implementation time: shorter in the main model, not robust.** Locator:
  §III-A, pages 8 and 9; Table VI; 53 participants. Medians 43 minutes with AI
  and 63 without; log-scale estimate −0.44, 95% CI [−0.74, −0.15], p = 0.003.
  With the interaction term −0.23, 95% CI [−0.64, 0.18], p = 0.263; in session
  1 alone p = 0.719. Quote: "we refrain from drawing strong conclusions
  regarding the impact of AI assistance on implementation speed".
- **Program size: described, not reported.** Locator: §III-B, page 11. The
  size of the implemented program was "usually larger for the WAI treatment".
  No line count is printed.

### RQ2: correct answers about one's own code

- **Fewer correct answers with AI, over all participants.** Locator: §III-B,
  pages 9 and 10; Table VII. Median share correct 100% without AI and 87.5%
  with it. Logistic model: "(OR = 0.58, 95% CI [0.38, 0.91], p = 0.016)".
  Quote: "a 5.95 percentage-point decrease in the probability of answering
  ownership questions correctly when using AI assistance (95% CI [-10.8,
  -1.1])".
- **Checks for period and carryover keep the direction; one interval reaches
  1.** Locator: §III-B, page 10. With the Treatment × Session term (interaction
  p = 0.473) the treatment estimate is OR = 0.46, 95% CI [0.22, 1.00],
  p = 0.05, which the authors call "no longer significant". In session 1 alone
  OR = 0.39, 95% CI [0.16, 0.99], p = 0.047.
- **Open questions show it; for closed questions no difference is detected.**
  Locator: §III-B, page 10. Open: OR 0.45, 95% CI [0.23, 0.88], p = 0.02.
  Closed: OR 0.61, 95% CI [0.34, 1.08], p = 0.09. The two estimates point the
  same way, and no test of the difference between them is printed.
- **Professionals and researchers alone: no difference detected, imprecise.**
  Locator: §IV, page 12. "OR=0.55, 95% CI [0.17, 1.79]", on about 35% of the
  observations. The interval holds both a large loss and a gain.
- **BSc students, the largest category: almost no difference.** Locator:
  §III-B, page 9. Quote: "the difference in percentage of correct answers is
  minimal (median=87% in WAI and 88% in NAI, average=82% in WAI and 85% in
  NAI)". No interval or test is printed.
- **MSc students and task D4: the largest loss.** Locator: §III-B, page 10.
  MSc students: "(median=67% in WAI and 100% in NAI, average=62% in WAI and
  75% in NAI)". On D4 alone: "median=67% in WAI and 100% in NAI, average=55% in
  WAI and 93% in NAI". 12 of the 13 MSc students worked on D4 and E4, so each
  D4 average rests on part of 12 people. No interval or test is printed, and
  no figures are printed for E4.
- **Researchers and professionals in Figure 3 (page 10, rendered;
  approximate).** Professionals: median about 94% with AI and at 100% without.
  Researchers: no median line is visible inside either box, which fits a
  median of 100% in both; the lower quartile is about 86% with AI and 97%
  without. The text says the trend "is visible for all categories of
  participants, not only in terms of median" (page 9).
- **Lines of code: no association detected.** Locator: Table VII, page 10. In the model of correct answers the coefficient for lines of code is OR 1.00, 95% CI [1.00, 1.01], p = 0.529. The paper does not say whether the count covers the whole submission or only the code written in the task, and it is not a count of content accepted from AI. It is a main effect; no interaction of lines of code with treatment is reported.
- **Answering time: longer in the main model, not robust.** Locator: §III-B,
  pages 10 and 11; Table VIII; 53 participants. "(median=14 minutes in WAI vs.
  11 minutes in NAI)"; log-scale estimate 0.18, 95% CI [0.04, 0.31],
  p = 0.010. With the interaction term 0.03, 95% CI [−0.20, 0.26], p = 0.788;
  in session 1 alone p = 0.441. Quote: "the apparent effect of AI assistance on
  answering time is not robust to conservative period-based analyses".
- **More switching between editor views while answering.** Locator: §III-B,
  page 11. Mean 87 events with AI (median 44) and 34 without (median 26); per
  line of code 0.55 (median 0.25) and 0.37 (median 0.17). No test or interval
  is printed.
- **Question difficulty: similar in a blind sample.** Locator: §IV, page 12.
  Two authors rated 100 questions from 1 to 3 without knowing the treatment:
  1.34 with AI and 1.30 without (first author), 1.50 and 1.48 (second). The
  paper reports "no significant difference" and prints no test.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-04.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Lines of code in the models of time | Lines of Code shows no association with implementation time (estimate -0.00, CI [-0.00, 0.00], p = 0.633) or with answering time (0.00, [-0.00, 0.00], p = 0.189). Main effects, printed to two decimals; LOC is not defined as accepted AI content. | p. 9, Table VI; p. 11, Table VIII |
| Time spent answering, by category | "BSc students were the only ones for which we did not observe an increase in the response time ... For Researchers and Professional developers, the increase in answering time was instead quite noticeable." Figure 3 medians, minutes, WAI/NAI: BSc about 10/11; MSc 15.5/14.7; researchers 15.8/10.6; professionals 13.6/10.9. No test by category. | p. 10, Figure 3; p. 11 |
| Completeness, by category | Completeness medians by category, WAI/NAI, Figure 2: BSc about 80/38; MSc 80/10; researchers 86/54; professionals 85/37. "All of them experienced a significant increase in completeness and a reduction in the implementation time"; "professional developers benefited more ... as compared to BSc students". No test by category is printed. | p. 8, Figure 2 and text |
| Time to implement, by category | Implementation-time medians by category, WAI/NAI, Figure 2: BSc about 42/47; MSc 40/47; researchers 53/72; professionals 39/69 minutes. | p. 8, Figure 2 |
| Session effects and Treatment x Session | Treatment x Session: completeness p = 0.337, implementation time p = 0.142, answering time p = 0.124. Session 2 main effects: completeness +8.56 [1.78, 15.34], p = 0.014; answering time -0.18 [-0.29, -0.07], p = 0.002. | p. 9, text and Table V; p. 11, text and Table VIII |
| Number of questions per treatment | The replication package shows "no relevant differences in the number of questions for the WAI and NAI treatment" (valid questions). | p. 7 |
| Unit of the answering-time model | The model has "the number of valid questions included as an offset", "effectively modeling the average time per question". | p. 7 |
| Who had time logs | Logistic model of who had time logs: each further year of experience raised the odds (OR = 1.83); "treatment assignment was not associated with inclusion". | p. 12 |
| Control of the condition without AI | The setting of each participant was "double-checked ... by the experimenters present in the room, who also monitored the task execution" so that NAI participants did not use AI tools. | p. 4 (II-B) |
| Task D4 and the size of the gain | For D4: "this is the task for which we observed the strongest help given by AI". No completeness gain is printed for any other task; Table V's "Task: D4 22.50" is a main effect on the level across treatments, not a gain. The MSc category (tasks D4 and E4) shows a median gap of about 70 in Figure 2, above D4's 57.5 (100 against 42.5). Medians do not add, so this does not show that another task gained more. | p. 8-9; Figure 2; Table V |

## Derived calculations (repository computations)

Recomputed by script from the paper's numbers.

- Exclusions: 5 + 8 + 3 + 3 + 2 = 21; 21 / 90 = 23.3%. Retained by category:
  BSc 34 / 42 = 81%, MSc 13 / 21 = 62%, researchers 8 / 9 = 89%, professionals
  14 / 18 = 78%. Students are 47 / 69 = 68% of the analysed sample.
- Questions: 1,170 − 120 = 1,050; 1,050 / 138 = 7.6 per task, as printed.
- Completeness: 84 / 35 = 2.4 times the median.
- Implementation time: exp(−0.44) − 1 = −36% (−52% to −14%); with the
  interaction term −21% (−47% to +20%). Answering time: exp(0.18) − 1 = +20%
  (+4% to +36%); with the interaction term +3% (−18% to +30%).
- The abstract's loss of 12.5% is the difference between two medians, 100% and
  87.5%, in percentage points. The model's average effect is 5.95 points.
- The paper calls 1.96 × SE its minimum detectable effect (4.9 points for
  correct answers, §IV, page 12). That is the half-width of the 95% interval.
  The usual definition for 80% power is about 2.8 × SE, or 7.0 points with the
  printed standard error of 0.025, which is more than the estimate of 5.95.
- MSc students outside D4: the averages printed for all MSc students (62% and
  75%, a gap of 13 points) and for D4 (55% and 93%, a gap of 38) cannot both
  hold unless the other submissions, almost all E4, show a much smaller gap or
  one in the other direction. If 6 of the 12 did D4 with AI, the E4 averages
  imply a difference between about −7 and +26 points in favour of AI,
  depending on the thirteenth student. The split is not printed, so this is
  indicative only.

## Source-author interpretation

Abstract (page 1): the productivity gain "did not come for free", with "a loss
in code ownership when participants used AI". Answer to RQ2 (page 11):
productivity benefits "are associated with reduced code" ownership, "as
reflected in lower correctness on ownership questions, especially when AI
support is highly effective. The evidence for an effect on answering time is less robust."
On D4 (page 10): "the major helping hand coming from the AI resulted in a
severe loss of code ownership." The conclusion (page 13) generalises this:
"tasks on which AI assistance was most effective were also associated with the
greatest reduction in code ownership". This rests on comparing categories and
tasks; no model of the loss against the size of the gain is reported.

On BSc students (pages 9 and 10) the authors suggest that the constrained
Spring tasks left o1 less room for complex questions. On editor switches
(page 11): "possibly indicating a loss of code ownership". On professionals
(page 13): "stronger confirmation in professionally focused samples is needed
before drawing firm conclusions about real-world developer populations".

On consequences (page 13), as argument and not measurement: a contributor "may
be unable to argue for their implementation choices" in review, and time saved
"may be offset by increased effort in later stages of the software lifecycle".
They add the other possibility: if agents take over debugging and maintenance,
"reduced low-level code comprehension may not translate directly into reduced effectiveness". They add that even then they expect "human oversight, accountability, and collaboration" to remain central. Proposed and untested (page 14): "mechanisms for encouraging
active review of AI-generated output".

## Repository interpretation

In this experiment the same people completed far more of the assigned task in
the session where AI was allowed than in the session where it was not, and
answered questions about the resulting code correctly somewhat less often. The order and the task type were randomised, so who chose
to use AI does not explain the average difference. Its size is modest and
uncertain: about 6 percentage points, with an interval from about 1 to 11, and
one of two period checks has an interval that reaches no difference.

The result is uneven. It is large for MSc students on one test-writing task,
close to nothing for BSc students, who are about half of the sample, and
undetermined for professionals and researchers. Category, task and language go
together, so the study cannot say which of these matters.

For HUM-3 the main gap is volume. The study does not record how much generated content
people accepted, does not report how large the programs were, and does not measure how
long people spent checking them. One descriptive result bears on the idea that
understanding falls as the amount of content rises: the authors say that the tasks "on
which AI assistance was most effective were also associated with the greatest reduction
in code ownership" (§VI, p. 13). By task, the paper prints both figures for D4 only (up
to 12 people, confounded with task and student group), so this cannot be checked against
the other tasks. The lines-of-code coefficient is a main effect on correct answers, not
an interaction with treatment, so it neither supports nor counts against the idea.
Completeness is functional output per author; it is not content per receiver.

The answering-time and editor-switch results describe work done to answer the
questions after the task. They are not the time spent checking code before
accepting it, and the time result is not robust.

## Hypothesis cards this source bears on (HUM-3, #177 AC-6)

Judgments are this brief's, provisional until the independent review and the
matrix update of AC-6; they are not matrix rows, verdicts or strength ratings.

| Card part, prediction or rival | Direction | Why (finding and locator) |
| --- | --- | --- |
| HUM-3 part 1 — premise (volume per receiver) | Cannot distinguish (indirect) | At the self-check the author is the receiver. Toward the premise: completeness is 42.99 points higher with AI (95% CI [36.26, 49.72]; §III-A, page 8) within the same 75-minute limit, and programs were "usually larger" (§III-B, page 11). But completeness is a score for working sub-tasks and not content, no line count is printed, and accepted AI content was not logged (§IV, page 12). Output per author is not content per receiver, and no handoff is observed. |
| HUM-3 part 2 — mechanism (four responses, later understanding and detection) | Cannot distinguish (indirect) | Waiting, hand-off of checking to automation and displaced work are not measured. Checking depth is not measured: answering time (14 against 11 minutes; not robust) and editor switches (§III-B, page 11) concern the questions, not the checking of code before finishing. Understanding is measured, immediately and with the code in view: OR 0.58, 95% CI [0.38, 0.91] (Table VII, page 10). It is not related to volume or to depth of checking, and it is not later understanding. Detection is not measured. |
| Prediction 1 (responses scale with content, not count) | Not applicable | None of the four responses is measured, and content and number of changes are not contrasted. |
| Prediction 2 (checking time per unit of content falls with change size) | Not applicable | Active checking time is not measured. |
| Prediction 3 (effect also without a handoff; loss rises with volume accepted, at equal delegation) | Cannot distinguish (direct for the setting, indirect for volume) | First clause: a loss of understanding appears with no handoff (OR 0.58; −5.95 points, 95% CI [−10.8, −1.1]; page 10), with almost no difference for BSc students (page 9) and none detected for professionals and researchers alone (OR 0.55, 95% CI [0.17, 1.79]; page 12). Second clause, which separates the card from HUM-1: not tested. Toward it, the authors name D4 as the task where AI helped most, and correct answers there are 55% against 93% (descriptive; pages 8 to 10). The lines-of-code coefficient (OR 1.00, 95% CI [1.00, 1.01], p = 0.529; Table VII) is a main effect, not an interaction with treatment, and does not test this clause either way. Nothing isolates accepted content, and delegation was not logged. HUM-1 predicts the same average loss without a volume mechanism. |
| Prediction 4 (stronger where machine checking is thinner) | Not applicable | No outcome is compared across levels of machine checking. |
| HUM-3 part 3 — remedy (five remedies) | Not applicable | None of the five (smaller batches, automated checks before handoff, AI-written summary, AI tools for the receiver, verification returned to the author) is compared with an unchanged AI-assisted workflow. Active review of AI output and better explanations are untested proposals (§VI, page 14). |
| ALT-1 (capability or substitute absorbs the volume) | Cannot distinguish (indirect) | Compatible with it: much more working output, almost no difference in correct answers for BSc students, none detected for professionals and researchers. Not predicted by it: the average loss over all participants. No adequate level of understanding is defined, higher demand on the receiver is not measured, and a difference that is not detected is not equivalence. |
| ALT-2 (transitional adaptation) | Not applicable | Two sessions, one with AI per person; no adoption or learning period is followed. The Treatment × Session term (p = 0.473) is an order check, not adaptation. |
| ALT-3 (task mix, scope or counting) | Cannot distinguish (indirect) | Tasks were assigned and counterbalanced, and completeness credits only working sub-tasks, so chosen task mix does not produce the completeness difference. The card's use of ALT-3 concerns volume per receiver, which is not measured. |
| ALT-5 (selection, setting or concurrent change) | Cannot distinguish (indirect) | Selection of adopters does not explain the average loss, because the order of treatments was randomised (§II-B, page 4). The card's ALT-5 concerns the association between volume and response, which is not measured. The part of ALT-5 about settings stays open: the loss differs by category and task, which are entangled (§IV, page 12). |
| ALT-6b (remedy adds too little) | Not applicable | No remedy is compared with unchanged practice. |

**Source hypothesis comparison.** HUM-3 predicts that understanding of
AI-assisted work falls as the volume of content accepted per unit of time
rises, also without a handoff. HUM-1 predicts a loss from delegated practice,
whatever the volume. ALT-1 predicts adequate understanding at higher output.
The source finds higher completeness and a modest average loss of immediate,
open-code understanding, uneven across categories. The average loss is
predicted by both HUM-3 and HUM-1. To separate them it would have to vary or
record accepted content at equal delegation, and it does neither. It does not
settle ALT-1, because no adequate level is set and the professional subgroup is
imprecise. It tests no remedy.

## Source strength

Named results: (a) completeness; (b) correct answers, all participants; (c)
correct answers, professionals and researchers alone; (d) implementation and
answering time; (e) contrasts by category and for D4, and editor switches.

- Source kind: study (accepted journal article, author's version read).
- Design (studies): randomised for (a), (b) and (d), a within-subject crossover
  with random assignment to four sequences; (c) is a subgroup analysis of the
  same randomised comparison; (e) is descriptive (means and medians without a
  test).
- Selection: Minor concern. Convenience sample, 68% students. 21 of 90 (23.3%)
  were excluded after assignment, with reasons and counts given; eight were
  excluded for writing too little code, which depends on the outcome, and the
  treatment in which this happened is not stated. Each analysed person
  contributes to both treatments, and the four groups stay similar in size (18,
  18, 17, 16).
- Confounding: No concern for (a) and (b): order and task type are
  counterbalanced, task and session are modelled, and the direction holds in
  both period checks. Minor concern for (c): the same design on a small part of
  the sample. Minor concern for (d): the effects do not survive the period
  checks, and 16 of 69 people have no time data. Major concern for (e):
  category, task and language are entangled, as the authors state (§IV, page
  12).
- Measurement validity: Minor concern. Correct answers are a direct, blind and
  double-checked measure of immediate understanding, with a blind check of
  question difficulty. But each person answered different questions about
  different code, which "inherently reduces the strict comparability of
  ownership scores" (§IV, page 12); the questions were written by a language
  model; scores without AI often reach 100%; and AI use in the AI treatment was
  not logged. The measure does not cover later understanding, and "code
  ownership" is wider than what is measured.
- Precision and reported uncertainty: No concern for (a), 95% CI [36.26,
  49.72]. Minor concern for (b): 95% CI [0.38, 0.91], and an interval up to
  1.00 with the interaction term. Major concern for (c): 95% CI [0.17, 1.79]
  holds a large loss and a gain. Minor concern for (d): intervals are given for
  the main and interaction models, only p-values for session 1. Major concern
  for (e): no measure of uncertainty.
- Conflict of interest: No concern. Funding is stated (acknowledgements, page 14): project PID2024-156482NB-I00, "funded by MICIU/AEI/10.13039/501100011033 and by the ESF+", and the Swiss National Science Foundation (project 219294). A conflict-of-interest statement is not stated: none was found on the title page, in the footnotes, in sections I to VI or in the end matter. An industry affiliation is visible: page 1 says "Ana Lourdes Sanz is with Schneider Electric"; her role, and whether the company's staff took part, are not stated. The other eight authors are listed at universities. Product and judgment: the study evaluates AI coding assistants. Neither the paper nor any opened and registered page read for this brief shows that Schneider Electric sells a tool of that kind (a company blog page about a PLC code copilot, https://blog.se.com/digital-transformation/artificial-intelligence/2025/11/14/engineering-at-scale-how-ai-is-transforming-plc-coding/, was seen only as web-fetch extracts, and a direct request was refused), so no qualifying vendor link is established. Re-judge this item if such a page is opened and registered.
- Transparency of data, method or code: Minor concern. Method, tasks and models
  are described, and the paper says "Study material and data are publicly
  available" with an address (reference [11]); the package could not be opened
  in this session.
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself
  is derived per hypothesis, with fit, beside each matrix row):
  - (a) randomised; none;
  - (b) randomised; none;
  - (c) randomised, subgroup; one (precision);
  - (d) randomised; none;
  - (e) descriptive; two (confounding, precision).

**Facts for the E3 cap.** The rubric caps at `Weak` a study that a vendor runs
on its own customers' or users' data (`governance/hypothesis-evaluation.md`,
*Caps (#181, E3)*). Here eight of nine authors are at three universities and
one is listed with Schneider Electric; the four lead authors named in the
footnote on page 1 are university authors; participants were recruited by
convenience sampling, the professionals from four companies that are not named;
the funding is public. GitHub Copilot and OpenAI's o1 were used as tools, and
no support from their vendors is stated. On these facts the cap does not
appear to apply; the decision is not this brief's.

## What the source does not establish

That the loss of understanding grows with the amount of generated content
accepted, or that it does not; that understanding is lower days or weeks later,
or without the code in view; that professional developers lose understanding, or
that they do not; that BSc students lose none; that people checked AI-written
code less deeply or for less time; that review by another person is affected;
that the code was harder to maintain; that AI made work faster in these tasks,
or answering slower; effects of coding agents; effects of any remedy.

## Limitations, conflicts and external validity

Authors (§IV, pages 11 and 12): possible ceiling effects, since scores without
AI "frequently approached 100%" (the authors argue that a ceiling would bias the effect toward zero, so the −5.95 points are "conservative rather than inflated", page 11); no logs of AI use, which "limits our ability to
attribute observed effects to specific tools or usage patterns"; position
"partially entangled with task characteristics and programming language";
extent of prior AI use not collected; findings "may not generalize to newer
agent-based tools". Page 14: the loss is "in the very short-term (i.e., right
after the code has been implemented)".

Points in the text that do not agree with each other (repository reading):

- The interval for completeness is [36.26, 49.72] in the text and [36.12,
  49.86] in Table V. The text's interval equals the estimate ± 1.96 × 3.436.
- The text calls the RQ2 estimate with the interaction term "attenuated"
  (page 10), but 0.46 is further from 1 than 0.58. Its interval is wider.
- The conclusion (page 13) lists "reduced implementation time" and "the longer
  time spent answering questions" as results, although both sections on time say
  the effects are not robust.
- Page 8 says all categories had a significant rise in completeness and a
  reduction in time; page 13 says students "do not observe a significant
  reduction in the time taken". No tests by category are printed.
- Table VII includes lines of code, which the list of controls for that model
  (page 7) does not mention.

Conflicts and funding: see *Source strength*. Data: stated as public, not
opened. Population: mostly students, plus 22 researchers and professionals, on
small tasks of up to 75 minutes chosen to suit language models, at an unstated
date. Longer work, large codebases, teams and code review are outside
the study.

## Screening record H16 compared with the original (repository review)

The H16 record in the Candidate Register was written from a web-fetch summary.
Its main numbers match the original. Differences found:

1. *Direction.* The record says "May support part 2 prediction 3". It carries the professionals-and-researchers subgroup (OR 0.55, not significant) and says the answering time is not robust, but omits the almost equal scores of BSc students (87% and 88%),
   the closed questions (OR 0.61, 95% CI [0.34, 1.08]), the interaction model
   (OR 0.46, 95% CI [0.22, 1.00], p = 0.05) and the lines-of-code coefficient
   (OR 1.00, p = 0.529). On the other side it omits session 1 alone (OR 0.39,
   95% CI [0.16, 0.99]), open questions (OR 0.45) and the large loss on D4.
2. *Exposure.* The record says "with and without Copilot" and "Copilot only".
   Copilot was installed, but any AI tool was allowed, and use was not logged.
3. *Funding.* "Not stated on the abstract page read; unknown at screening
   depth". The paper states public funding from Spain, the ESF+ and the Swiss
   National Science Foundation.
4. *Affiliations.* "not shown on the page read". They are printed on page 1,
   including one author with Schneider Electric.
5. *Replication.* "Unavailable". No independent replication is reported, but a
   replication package with an address is.
6. *Exclusions.* The record does not mention that 21 of 90 participants were
   excluded, or that the time analyses use 53 people.
7. *Test format.* "immediate written questions without AI" omits that
   participants could look at their code.
8. *Completeness.* "more than 2× the median" is right (84 against 35); the
   record omits the model estimate of 42.99 points and the finding that the
   shorter implementation time is not robust.
9. *Discriminating question.* The record asks whether the loss scales with
   accepted code. The paper does not test this.
10. *Author name.* The record has "Ana B. Sanchez"; the paper prints "Ana B.
    Sánchez".

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (premise and mechanism), each `Cannot distinguish` when
  added, and a sentence in the card's matrix update. State on 2026-12-26, after
  the re-labelling under #236 and the addition of an occurrence part: premise
  `Not informative` (`no-exposure`) / `Moderate`; mechanism `Not informative`
  (`no-exposure`) / `Moderate`; occurrence part (pull requests per available
  reviewer; one firm) `Not informative` (`no-measure`) / `Weak`. The matrices
  hold the current labels; the judgments on this card elsewhere in this brief
  are those made at intake and are not changed here. The register is a
  non-resetting `Current use` path.
- `REFERENCES.md`: bibliography entry added in the batch 2 intake PR (#223). No report, README, map or protocol use.
- The #177 Flow E records (Candidate Register, search arms, discovery report,
  search reviews and the batch 1 implementation record under
  `governance/reviews/`) mention the candidate; they are records, not uses.

## Repository integration audit

- Source ID and exact version: P-2026-38, accepted author's version from the
  co-author's site, PDF SHA-256 prefix `2e228e9af3b2c04e`, read 2026-12-21.
- Search on 2026-12-21 (this session, read-only) for "3679627", "More Code,
  Less", "Martin-Lopez" and "P-2026-38" across the working tree: hits only in
  the #177 records named above. No earlier registration of this work or of
  another version was found in `evidence/SOURCES.md`. The calling session
  repeats the search on the final tree and records the trace in the batch 2
  implementation record.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #177 AC-6 intake batch 2 source-reviewer (Claude Opus 5.6,
  `claude-opus-5-6`).
- Independent reviewer: `claude-sonnet-5-6`, clean sessions without the author's notes.
- Review 1 (Claude Sonnet 5.6, `claude-sonnet-5-6`, head `fe6133f`): **Corrections required**; [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-1-part-b.md). Its findings are applied in this text; where one was applied with a difference, the batch 2 implementation record says so.
- Review 2 (Claude Sonnet 5.6, `claude-sonnet-5-6`, head `76812b6`): **Corrections required** (state wording); [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-2-part-b.md). Applied in this text.
- Review 3 (Claude Sonnet 5.6, `claude-sonnet-5-6`, head `ba3efd1`): **Confirmed** (check of the corrections after review 2); [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-3.md).
- Final verification (2026-12-25): independent review of the head that carries `Verified`, by a model that wrote neither this brief nor the change; record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
