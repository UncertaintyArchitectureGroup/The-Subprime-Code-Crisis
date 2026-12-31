+++
source_ids = ["P-2026-14"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Balepur et al.: a code-editing agent versus a restricted chatbot, and code comprehension

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a session compared this brief with the original for REV-1. What it found is
added under *Further results of the original*, and 2 passages that were wrong, imprecise
or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-31, #236 (step 6): the released data and what this brief left out

This section supersedes the state sentences of the dated sections below.

- **Trigger.** The source is unchanged (arXiv v1). The paper links the authors' data and
  code, which this brief had marked as not opened. They were opened on 2026-12-31 after
  the change below was merged. A session on another model then read the whole paper and
  the released data for what this brief does not record on the outcome, the named
  neighbours and the exposure of COD-1 and of the HUM-3 mechanism
  ([its report](../../governance/reviews/issue-236-2026-12-31-released-data-look-report.md)).
  This is the first use of the rule *What a brief leaves out*. It is Flow D.
- **Added.** What the released data show about the starter file, and every count of the
  code that was tried (*Released data*); the combined comprehension score and the fourth
  panel of Figure 1; Figures 5, 7 and 8 with intervals, the regressions of Appendix A.4,
  the other rows of Tables 1 and 2 and Table 4; the design of the extension task; the
  checks of the questions; §6.2; the values of Tables 5 and 6 and of Figure 9(a) marked
  as not read before.
- **Corrected.** The five users who were dropped, by condition; the number of files behind
  Tables 5 and 6; the chatbot's time in Figure 4(c); which score the plotted Figures 5 to 7
  use.
- **Uses.** The COD-1 entry of this brief and the Code card said that the length of the
  starter file is not given, or rested on it, and are changed. The registry row gains a
  sentence on the released data in *Can support*. The other uses give comprehension, lines of
  the whole file and the extension result; none of these numbers changed.
- **Rows.** The rows of this source in COD-1 and in the HUM-3 mechanism were labelled and
  rated again by two models from copies of this brief
  ([labels](../../governance/reviews/issue-236-2026-12-31-released-data-labelling.md),
  [strengths](../../governance/reviews/issue-236-2026-12-31-p-2026-14-strength-rating.md)).
  The labels stay. The strength of the COD-1 row goes from `Moderate` to `Weak`.
- **States.** Evidence review stays **Reviewed brief**. Integration audit is
  proposed as **Verified** with `Last verified` 2026-12-31, in the same pull
  request as the change
  ([same-PR final verification](../../governance/status-model.md#same-pr-final-verification);
  [implementation record](../../governance/reviews/issue-236-2026-12-31-released-data-implementation.md), which has the claim-to-source
  trace and the protocol outcome, **No protocol change**). It stands only if an
  independent review confirms the head that carries it.

## Final verification proposal — 2026-12-31, #236 (step 6): the group means of Figure 4

This section is history; the section above supersedes it.

- **Trigger.** The source is unchanged (arXiv v1, read again on 2026-12-31). What
  changed is this brief. It marked the group means of Figure 4 as not read, among them
  the accuracy and the time of the initial task. A labeller of COD-1 asked for them
  ([labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)),
  and independent review 1 of that labelling read two of them from the plot. A change
  to a brief that repository text relies on, with the source unchanged, is Flow D.
- **Added.** The seven pairs of means with the printed p and d; what task accuracy
  is; the ratios that follow; a precision mark for the initial-task results.
- **Not changed.** Every number, quotation and locator recorded before, and every other
  mark of the strength checklist.
- **Uses.** The rows of this source in COD-1 and in the HUM-3 mechanism were labelled
  again by two models from this brief as it stood before independent review 1. The Code
  card now names the result. The entry in `REFERENCES.md` no longer says that the means
  are not read, and the registry row says that they were read. The other uses give
  comprehension, lines and the extension result, and nothing in them changes.
- **States.** Evidence review stays **Reviewed brief**. Integration audit is
  proposed as **Verified** with `Last verified` 2026-12-31, in the same pull
  request as the change
  ([same-PR final verification](../../governance/status-model.md#same-pr-final-verification);
  [implementation record](../../governance/reviews/issue-236-2026-12-31-brief-corrections-implementation.md), which has the claim-to-source
  trace and the protocol outcome, **No protocol change**). It stands only if an
  independent review confirms the head that carries it.

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Cannot distinguish` / `Weak` (`balepur-comprehension-rct`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`balepur-comprehension-rct`); REV-2 `Cannot distinguish` / `Weak` (`balepur-comprehension-rct`);
the assessment sentences that name it are traced in the
[C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md) (section "Flow D integration audit (cluster
end, same PR)"). `report/appendices/mechanism-hypotheses.md` is added to
`Current use` here and in the [Source Registry](../SOURCES.md). Source, version
and findings are unchanged; evidence review stays **Reviewed brief**.

Integration audit is proposed as **Verified / 2026-11-30** in the separate
final verification PR for #146 (verification-proposal commit of 2026-11-30). PR
#159 merged the #146 use with this source at `Needs re-verification` / —,
because its previous `Last verified` (2026-11-29, #153) left no strictly later
date on that day. The cluster-end audit of the #146 use, in the C1
implementation record, was part of the head that the #146 review 3
([record](../../governance/reviews/issue-146-2026-11-29-c1-review-3.md))
confirmed; that review did not verify this source. The final audit against
`main` at `84d32ed` (after PRs #160 and #161) is in the
[final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md):
every use, this brief, the registry row and `Current use` are unchanged since
#159, and no sentence that names this source changed on `main` after #159.
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv abstract page gives v1 (29 July 2026) as the current version; no later version.

As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, this head already carries the proposed state, the proposed date and
`independent_review = "Confirmed"` in the front matter. **No independent review
of this final verification has taken place yet**: these values are a proposal
for the review to be recorded at
`governance/reviews/issue-146-2026-11-30-final-verification-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-11-30;
any other outcome or date changes the state or date in a new commit and the
review is repeated. The #153 sections and bullets below (*Current state*, the
dated #153 search and the *Integration status* history under *Repository
integration audit*, and *Independent review*) are history: the #153
reviews confirmed this source and its earlier use with `Verified /
2026-11-29`, which #146 reset; this section supersedes them as the current
state.

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D27, routed "Accept for Flow A" in the
[#111 Candidate Register continuation](../../governance/reviews/issue-111-2026-10-23-candidates-continuation.json)).
Evidence review is **Reviewed brief**; integration audit is proposed as
**Verified / 2026-11-29** in this verification-proposal commit (implementation
record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new
commit and the review is repeated. The work record keeps a non-`Confirmed` value
until the record-only commit (F-4). See the
[Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).

## Citation, version and access

Nishant Balepur, Connor Baumler, Valerie Chen, Eunsol Choi, Rachel Rudinger and
Jordan Lee Boyd-Graber. *(Im)Paired Programming: Coding Agents Improve
Productivity but Harm Understanding*. [arXiv:2607.26375v1](https://arxiv.org/abs/2607.26375v1),
29 July 2026, the only version listed. No comment, journal reference or venue;
preprint.

**P-2026-14; primary empirical research; randomized between-subjects user study.**
Reviewed object: arXiv **v1**. Read on 2026-11-29 through WebFetch (abstract page;
v1 HTML, three passes covering characters 0–100,000 of 101,892, whose conversion
ends in the reference list; in correction round 1, the v1 PDF at
`arxiv.org/pdf/2607.26375v1`, characters 0–100,000 and the tail of 111,188, which
carries Appendix A; quotes confirmed by exact-string prompts). Recorded here: the
values printed in text, captions and tables, including the appendix Tables 5–8
and the Figure 9 path-model values; since 2026-12-31 also the group means of Figure 4,
read from the vector drawing of page 5 of the v1 PDF, and what the conversion had left
out (Figure 9 panel (a), the function counts of Tables 5 and 6, the entropy of Table 6).
Table 3 is garbled in the PDF conversion and was read from the HTML. The authors' data,
judge outputs and notebooks (`https://github.com/nbalepur/impaired-programming`, commit
`5bab733`, no license file) were read on 2026-12-31 as text and data; nothing in them was
run. The release has no answers to single questions, so Table 7 cannot be checked from it.
It has time-stamped editor events of the agent users, among them edits by the AI and
the user's keeping or rejecting them. The paper reports no checking time, and none was calculated here.

## Research question, design and population

Question: whether an agent that writes code for users, compared with a chatbot
that ensures users write the code, changes task success and code comprehension.
§3: "We recruit 59 CS students in two U.S. colleges" (partial quote); five who
failed attention checks were dropped, leaving 54; "we randomly assign users one of
two prompt-based ai using GPT-4.1" (partial quote). Agent: an editing agent that
changes the user's code (Aider-based, as extracted); chatbot: gives short snippets
only (as extracted). Stages: a background quiz; an initial website task (50
minutes, rubric-scored with an LLM, as extracted); twelve comprehension questions
about the user's own code; an extension task in which "All users finish this task
with the chatbot." The paper does not state how many users were assigned to each
condition; the released data have 30 with the chatbot and 29 with the agent, and the
notebooks drop three of the first and two of the second ("failed attention checks"),
which leaves 27 and 27. The checks were in the background quiz and in the comprehension
quiz after the task (§3.5). §5 (verbatim): "Our sample size (n=27) matches Shen and Tamkin (2026) but
is still moderate, so all analyses are exploratory." §5 studies the agent workflow
("We study steps of our agent workflow", partial quote), so n = 27 is the sample of
the §5 interaction analyses (by implication the agent group; not stated
explicitly), and "all analyses are exploratory" refers to §5, not to the main
comparison.

Users start from "HTML/CSS/JS starter files" (§3.2). They were not told that questions
about their code and a second task would follow (§3.2); 16% said that they had expected to
be asked to extend the code (Appendix A.8.3). The extension task followed in the same
session, with a limit of 20 minutes; agent users first did a five-minute warm-up with the
chatbot (§3.4). The agent proposes its edits as diffs that the user accepts or rejects, and
summarises what it did (§3.2).

## Directly observed findings

**Group means of Figure 4 (added 2026-12-31).** The figure is a box plot of the 27
chatbot and 27 agent users with a circle for each mean. The means are printed nowhere
as numbers; those below are read from the coordinates of the drawing. The p and d are
printed under each panel, as "p=0.00" where they are smallest. Figure 4 gives no
interval and no standard error for any of these results; for the group difference in
extension accuracy the path model of Figure 9 gives a standard error (total effect
0.038, SE 0.103).

| Panel | Chatbot | Agent | Printed |
| --- | --- | --- | --- |
| (a) Background ability | 0.60 | 0.68 | p=0.12, d=0.4 |
| (b) Task accuracy, initial task | 0.55 | 0.95 | p=0.00, d=1.4 |
| (b) Task accuracy, extension task (both groups with the chatbot) | 0.45 | 0.53 | p=0.45, d=0.2 |
| (c) Minutes until submission, initial task | 30.2 | 13.0 | p=0.00, d=1.2 |
| (c) Minutes until submission, extension task | 14.0 | 14.7 | p=0.69, d=0.1 |
| (d) Comprehension accuracy, code recall | 0.85 | 0.65 | p=0.00, d=1.3 |
| (d) Comprehension accuracy, code reasoning | 0.81 | 0.69 | p=0.08, d=0.5 |

Task accuracy is "the proportion of met rubric rules" (§3.2), judged by a language
model: 15 rules in the initial task, 12 in the extension task. No reviewer or
recipient decides whether to accept the submitted work. Users of the agent accept or
reject its edits to their own code (§3.2, Figure 3). Two authors scored the code of ten
agent and ten chatbot users by the same rubric and agreed on 98% of rules; the model's
agreement with one of them was κ = 0.96 (§3.2). The median accuracy in the initial task
is 0.40 with the chatbot and 1.00 with the agent; 9 chatbot users and 18 agent users met
every rule (released data). Two chatbot users have no reasoning score in the released
data, so the reasoning row of panel (d) rests on 25 chatbot users there.

**Figure 1 (added 2026-12-31).** Two of its four panels are not in Figure 4. The means come
from the released data; the p and d are printed.

| Panel | Chatbot | Agent | Printed |
| --- | --- | --- | --- |
| Comprehension, recall and reasoning together | 0.82 | 0.67 | p=0.00, d=0.9 |
| Extension accuracy, users with initial accuracy above 0.50 | 0.69 (n = 13) | 0.53 (n = 27) | p=0.18, d=0.5 |

The second is a subgroup chosen on a result of the treatment, and the paper gives no n for
it. No difference is detected. The caption says of it that the extension result "reverses
when controlling for initial task accuracy".

**The chatbot's time in Figure 4(c).** The plotted mean of 30.2 minutes fits the released
data only without one user (80.6 minutes, all rules met). The plotted 14.0 of the extension
task leaves out the same user (13.9 with all 27). In the initial task, with all 27 the mean is 32.0
and the median 34.2 (agent: 13.0 and 11.1). Six chatbot users and no agent user went over
the limit of 50 minutes.

Every summary result available in text, captions and tables:

- **Initial task (favourable to the agent).** §4.1 (verbatim): "Agents users finish
  the initial task more accurately/quickly than chatbot users" (no statistics in
  the text; group means in Figure 4, above). Figure 5 caption (verbatim, in
  parts): "BG ability only predicts initial task accuracy in chatbot users," "with
  agents equalizing users regardless of BG" (favourable to the agent); the same
  caption: "BG strongly predicts comprehension across groups" and "BG weakly
  predicts extension accuracy (Adj. R^2 = 0.05)." Prompt counts (§3.5, as
  extracted): initial task 5.8 ± 0.4 prompts (agent) versus 11.6 ± 2.5 messages
  (chatbot); extension task, both groups with the chatbot, 6.8 ± 0.9 versus
  4.7 ± 0.6.
- **Comprehension (adverse).** Abstract (verbatim): "While agents aid initial task
  completion, they harm users’ code comprehension". Figure 1 caption (verbatim,
  in parts): "Relative to chatbots, agents initially help users complete the task
  but largely harm comprehension" "(Cohen, 2013, p<0.002, Cohen's d>0.80)." §4.3
  (verbatim): "The regression also reveals that agent users still have
  significantly lower comprehension" (partial quote), after controlling for
  initial accuracy. Figure 6 caption (verbatim): "Initial accuracy barely improves
  adjusted R^2 (0.40 → 0.42), so comprehension is distinct from task completion."
  The caption and the text fit the regression in the authors' notebook, which uses recall
  and reasoning together. Its coefficient for the chatbot group is 0.399 (95% CI 0.095 to
  0.703). The model lets the effect of background differ between the groups, so this is the
  difference for a user with a background score of zero and not the average one. The figure
  as drawn has adjusted R² 0.15 and no asterisk at the group; it fits the reasoning
  questions alone (52 users), where that coefficient is 0.385 (−0.15 to 0.92). At the mean
  background score the same two models give a difference of 0.24 (0.14 to 0.33) on both
  kinds of question and 0.15 (−0.01 to 0.31) on reasoning alone. Everything about the drawn
  figure and the mean background is a repository calculation from the released data.
- **A limit that the authors name.** Appendix A.9.2: "perhaps faulty implementations of
  zic-zac-zoe lead to easier LLM-generated questions, artificially boosting comprehension"
  of chatbot users. They answer it with Figure 6, where initial accuracy has little effect.
- **Checks of the questions (§3.3, Appendix A.9.1).** Two students who had not seen the code
  got 0.38 of twelve pilot questions right (chance is 0.5). In the study the answers to the
  recall questions were right in 94% to 100% of the checked cases, much alike in the two
  groups. Of 40 reasoning questions all had the right answer, and one took the wrong
  function from a chatbot user's code (two of 50 chatbot questions after a further check of 30
  more).
- **Comprehension by question and file type (Appendix A, Table 7, PDF, as
  extracted; agent / chatbot mean, Δ, p, d).** Select names and IDs 0.701 / 0.793,
  Δ −0.093, p = 0.035, d 0.592; identify own code 0.593 / 0.960, Δ −0.367,
  p = 0.000 (as printed), d 1.873; purpose 0.630 / 0.860, Δ −0.230, p = 0.004,
  d 0.826; **change 0.741 / 0.750, Δ −0.009, p = 0.916, d 0.030 (null)**. By file:
  HTML Δ −0.203, p = 0.010; CSS Δ −0.127, p = 0.061 (not significant at .05);
  JavaScript Δ −0.309, p = 0.000 (d is printed with a negative sign for file types
  and a positive sign for question types). The conversion stacks the agent column,
  so agent values were matched to rows by order; each matches its printed Δ.
  Figure 4 caption (verbatim): "Appendix A.9.2 shows poor comprehension persists
  for 3/4 question types (all but change questions)." The "±" values of the four question
  types, agent and chatbot: 0.022 and 0.037, 0.048 and 0.022, 0.057 and 0.052, 0.054 and
  0.069 (the paper does not say what they are; by the released data those of Table 5 are
  standard errors).
- **Extension (similar accuracy; offsetting paths).** §4.1 (verbatim): "these gains
  do not largely transfer to the extension task." Figure 1 caption (verbatim, in
  parts): "Agent users can better extend their code without agents, but this
  reverses when controlling for initial task accuracy," "suggesting gains are
  driven by initial success over improved understanding." Figure 9 path model
  (Appendix A, unstandardized, as extracted), group → extension accuracy: direct
  0.065 (SE 0.127, p = .608); indirect through initial accuracy +0.177 (p = .006);
  indirect through comprehension −0.204 (p = .003); total indirect −0.027
  (p = .810); **total effect 0.038 (SE 0.103, p = .712)**. The source describes the
  raw extension result in three ways: the Figure 1 caption says agent users "can
  better extend", the Figure 4 caption says agent users are more accurate in the
  initial task "but not when extending code without agents", and §4.3 speaks of
  "similar extension accuracy over ai groups" (partial quote). The printed total
  effect is small and not significant; the group means are in Figure 4, above. Panel (a)
  of Figure 9: agent use → initial accuracy 0.38 (p < .001) and → comprehension −0.19
  (p < .001); initial accuracy → extension 0.48 (p < .05); comprehension → extension 1.06
  (p < .001); direct 0.07 (not significant). It is headed "Standardized", but the numbers
  are those of the unstandardized model (repository calculation, which gives 0.47 for the
  printed 0.48).
- **Background (Figure 5; intervals from the authors' notebook, and for the drawn
  comprehension panel from the released data by the repository).** Initial accuracy rises
  with background ability with the chatbot (0.70, 95% CI 0.10 to 1.30) and not detectably
  with the agent (−0.09, −0.68 to 0.49). Extension accuracy: 0.85 (0.05 to 1.65) and 0.23
  (−0.55 to 1.01). The comprehension panel as drawn (adjusted R² 0.17) fits the reasoning
  questions alone (52 users): background is not detected with the chatbot (0.32, −0.24 to
  0.88) and is with the agent (0.70, 0.21 to 1.19), although the caption says that
  background "strongly predicts comprehension across groups". The notebook uses both kinds
  of question together: 0.41 (0.10 to 0.71) with the chatbot and 0.56 (0.27 to 0.86) with
  the agent.
- **Figure 7 (extension accuracy).** It too draws the reasoning score alone (repository
  calculation): initial accuracy 0.56 (0.24 to 0.89) and comprehension 0.74 (0.36 to 1.12).
  With both kinds of question the notebook gives 0.42 (0.10 to 0.75) and 1.11 (0.47 to
  1.75).
- **Code produced (Appendix A, Tables 5–6, JavaScript file, as extracted).** Initial
  task: lines 124.89 ± 3.61 (agent) versus 83.08 ± 5.27 (chatbot); volume 3929.71
  versus 2786.78; entropy 5.40 versus 5.21; comment-line proportion 0.13 versus
  0.07. Extension task: lines 144.79 versus 103.56; volume 4870.47 versus 3765.15; entropy 5.40
  versus 5.26; comment-line proportion 0.12 versus 0.07. Functions: 8.30 ± 0.31 versus
  7.46 ± 0.40, then 9.17 ± 0.36 versus 9.07 ± 0.54. The tables print no n. The released
  data give these numbers for 26 of the 27 chatbot users in the initial task and 24 of the
  27 agent users in the extension task: without the files that the authors' parser rejects
  (inferred). Appendix A.11 says that agent users write "less comments"; the tables and
  their captions show more.
- **Length and comprehension among agent users (§5.3, Figure 8; exploratory).** Four
  regressions of comprehension on a property of the final JavaScript file, per standard
  deviation (values from the authors' notebook): lines −0.055 (95% CI −0.116 to 0.006),
  share of comments −0.054 (−0.115 to 0.008), volume −0.026 (−0.091 to 0.038), entropy
  0.017 (−0.048 to 0.082). None is detected at 5%. The paper's Takeaway 3 nevertheless says:
  "Users with JS code of fewer lines, comments, and volume had higher comprehension".
- **Interaction patterns (exploratory, Tables 1–2, as extracted).** Mean
  comprehension 0.654 for users who copied the criteria into the prompt (n = 25)
  versus 0.743 for users who turned criteria into code-level instructions (n = 9);
  0.615 for users who auto-accepted edits (n = 6) versus 0.777 for those accepting
  file by file (n = 7). §5 (verbatim): "so all analyses are exploratory." (partial
  quote). The other rows: asking the agent to explain the codebase 0.635 (n = 6),
  iterative debugging 0.692 (n = 5); accepting all changes at once 0.664 (n = 20),
  overriding changes 0.661 (n = 15). §5.2 adds that users who review each file "tend to have
  higher BG scores" (0.714 against 0.603 with auto-accepting, Table 2) and that "even these
  users do not reach chatbot users' mean comprehension". The notebook has one more kind of
  prompt, `other` (0.767, n = 5), which Table 1 leaves out. One user can be in several rows. "Copying criteria"
  includes prompts that put the criteria into the user's own words (authors' notebook).
  Appendix A.4 regresses comprehension on the shares of each kind of interaction and on
  background; the p-values are in the authors' notebooks. Against accepting file by file:
  auto-accept −0.334 (p = .21), overriding −0.214 (p = .044), accepting all −0.159
  (p = .10), n = 26. Against prompts with code syntax: copied criteria −0.469 (p = .043),
  exploratory −0.745 (p = .069), debugging −0.338 (p = .36), n = 25. With the chatbot
  (Table 4) comprehension runs from 0.853 for users who asked for a snippet (n = 9) to
  0.583 for the one user who expressed frustration.
- **Written feedback (§6.2).** Users of the agent wrote that they "didn't have to think at
  all"; two "felt no desire to review changes" because they could preview the website; one
  said that agents would "change somewhere unexpected or even destroy the original
  functions". In one submission "the agent eagerly included features not needed in the
  task (e.g., board styling), further obscuring the code". No numbers are given.
- **Perceptions (Table 3, HTML, as extracted; 1–5 agreement, agent versus
  chatbot).** Helpful 4.7 ± 0.2 versus 3.3 ± 0.2; "took mental effort" 1.9 ± 0.2
  versus 3.7 ± 0.2; reviewed responses 3.2 ± 0.3 versus 4.0 ± 0.2; "The code I
  submitted feels like my own" **2.5 ± 0.2 versus 3.7 ± 0.2** (lower ownership with
  the agent); "I understand how my code works" 3.3 ± 0.3 versus 4.2 ± 0.2; "I could
  easily extend my code" 3.1 ± 0.3 versus 3.2 ± 0.2 (similar); prefer no AI 1.4
  versus 1.9; prefer the chatbot 3.2 versus 2.7; **prefer the agent 4.2 versus 3.9**
  (both groups favour the agent); prefer switching 4.6 versus 4.1. No tests for
  these rows are reported in the text read.
- **Perceived versus measured (Appendix A, Table 8, as extracted).** Perceived
  comprehension against measured comprehension: adjusted R² 0.327, p < .001,
  coefficient 0.467 ± 0.181; perceived modifiability against extension accuracy: adjusted
  R² 0.203, p < .001, coefficient 0.694 ± 0.366.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-08.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Kinds of review, share of interactions | Share of agent interactions by review type, ℙ(Used): auto-accept 0.053; override (manual edits or Reject) 0.318; accept all 0.492; accept file by file 0.136. The released code counts the override category in another way (see *Released data: the kinds of review*). | Table 2, p. 7 |
| Debugging prompts | Share of prompts that are iterative debugging: agent 0.040 (5 users); chatbot 0.058 (5 users). Chatbot debugging is defined as reporting an error or asking for a fix. Categories come from two different schemes; no test. | Table 1, p. 7; Table 4, p. 20 |
| Extension of code that an agent wrote well, written feedback | "Users found extension tasks easy when agents wrote high-quality code", citing comments (U44, U54), modular structure (U5, U46), named functions (U21). The authors add that the benefit "resembled onboarding versus better understanding"; U31: comments helped, "but having not fully reviewed the code made it much harder to understand everything". No counts. | §6.2 "Make Code Quality Actionable", p. 8 |
| Understanding, written feedback | "users were split": U57 wished the agent "made me understand where code is supposed to go", most praised accuracy and speed; chatbot side, U28 said it "really helped remember how to use [the code] later on", U5 called it useless. | §6.2 "Understanding is Polarizing", p. 8 |
| Rarely reviewed changes, written feedback | "U46 rarely reviewed, despite knowing it would be 'detrimental in the long run'". | §6.2 "Who Needs to Think", p. 8 |

## Derived calculations

59 − 5 = 54. Figure 4 gives no standard deviation, so no main-outcome effect size can
be recomputed from the paper; the Figure 1 caption's "d > 0.80" is a bound, and the panel
prints 0.9. From the means read from Figure 4 (0.548 and 0.951; 0.454 and 0.534): accuracy agent over
chatbot is 1.74 in the initial task and 1.18 in the extension task, where no
difference is detected. From Appendix A: the Table 7 Δ values equal agent minus chatbot
means within rounding (0.701 − 0.793 = −0.092, printed −0.093; −0.367; −0.230;
−0.009; 0.691 − 0.895 = −0.204, printed −0.203; −0.128, printed −0.127; −0.309);
Figure 9: 0.065 + 0.177 − 0.204 = **0.038**, the printed total effect, and
0.177 − 0.204 = −0.027, the printed total indirect effect; Table 5 lines
124.89 / 83.08 = 1.50 for the whole file, the starter code included; Table 6 lines
144.79 / 103.56 = 1.40 for the whole file, the code of the initial task included. The
regression R²
values for the extension model differ between §4.3 and the Figure 7 caption (as
extracted; not re-checked verbatim) and are not adopted.

### Released data: the starter file and the growth of the code (2026-12-31)

Calculated by the repository from the authors' data, twice and separately: by the
session that wrote this section and by the session of the
[report](../../governance/reviews/issue-236-2026-12-31-released-data-look-report.md) on
another model, which has the full tables and the method. The rows for tokens and
Halstead volume use the paper's parser over 54 users; the report has these two counts
over 53 users and, for tokens, with its own tokenizer over 54. The paper gives none of
the results under this heading, except where it is named. By the rule *What a brief
leaves out* they give no row a direction.

**The starter file.** The JavaScript starter file very probably has 36 lines. The authors do
not print it and the release does not mark it. It is inferred from this: the first saved
state of the editor is one and the same file of 36 lines for 22 of the 29 agent users in the
data (20 of the 27 that the paper counts), and two chatbot users submitted exactly that
file. One of these two submitted the whole starter and met none of the 15 rules.

**Reproduction.** Requirements met in the initial task (task accuracy): 0.548 with the
chatbot and 0.951 with the agent, as in Figure 4. Lines: 124.89 with the agent, as printed;
83.19 with the chatbot, and the printed 83.08 without the one file that does not parse.

**Growth from the chatbot to the agent, initial task, 54 users.** Requirements met grew by
73% in the mean (55 log points) and by 150% in the median (0.40 to 1.00). From 0.548 the
share can grow by 82% at most. The code of the final JavaScript file:

| Count of the code | Chatbot, agent (means) | Growth of the mean | Growth in requirements over growth in code, per cent | The same in log points | Growth of the median |
| --- | --- | --- | --- | --- | --- |
| Lines, whole file, as the paper counts | 83.2, 124.9 | +50% | 1.46 | 1.35 | +41% |
| Lines beyond the starter's 36 | 47.2, 88.9 | +88% | 0.83 | 0.87 | +69% |
| Lines added or changed | 50.7, 93.0 | +83% | 0.88 | 0.91 | +57% |
| Non-blank lines beyond the starter | 39.7, 79.3 | +100% | 0.74 | 0.80 | +74% |
| Characters beyond the starter | 1,021, 2,192 | +115% | 0.64 | 0.72 | +103% |
| Lines without blank lines and comments, beyond the starter | 39.5, 68.7 | +74% | 0.99 | 0.99 | +54% |
| The same, added or changed | 42.2, 71.6 | +70% | 1.05 | 1.04 | +51% |
| Tokens (comments left out) beyond the starter | 263, 427 | +62% | 1.18 | 1.14 | +38% |
| Halstead volume beyond the starter | 1,827, 2,960 | +62% | 1.18 | 1.14 | +39% |
| Lines added or changed in all three files | 54.9, 100.5 | +83% | 0.88 | 0.91 | +63% |

Every other count that was tried is under *All counts tried*, below. A first run of the last
row took one user's changed HTML file for the starter and gave +62%; it was wrong and is not
used.

- **The 95% bootstrap interval** of the growth of lines beyond the 36 minus the growth of
  requirements met (users drawn again within each group) runs from −32 to +52 percentage
  points.
- **The medians rest on few users.** Without the two chatbot users who submitted the starter
  file unchanged, the median of requirements met grows by 50% and that of lines beyond the
  36 by 57%; the means grow by 61% and 74%. On the paper's sample of 53 files the medians
  grow by 88% and 63%.
- **Limits.** The counts measure the final file, not the work done or what the tool wrote.
  The requirements are the released judgments of a language model. One experiment, 54
  students.
- **Rule by rule,** the agent group meets each of the 15 rules at least as often as the
  chatbot group (0.81 to 1.00 against 0.33 to 0.81).

#### All counts tried

The tables of the report, copied without a change. They give growth and not the ratio; the
growth in requirements to set against it is in the first table. Among the 54 users the
requirements grew more than the code on every count of whole files, by means and by medians.

**Accuracy growth, agent over chatbot**

| Sample | Means | Per cent / log points | Medians | Per cent / log points |
|---|---|---|---|---|
| 54 users | 0.548 / 0.951 | +73.4 / +55.1 | 0.400 / 1.000 | +150.0 / +91.6 |
| Table 5 sample (26 / 27) | 0.562 / 0.951 | +69.3 / +52.7 | 0.533 / 1.000 | +87.5 / +62.9 |
| all 59 records | 0.584 / 0.949 | +62.4 / +48.5 | 0.700 / 1.000 | +42.9 / +35.7 |
| without the 2 starter-identical files (25 / 27) | 0.589 / 0.951 | +61.3 / +47.8 | 0.667 / 1.000 | +50.0 / +40.5 |

##### Counts of the code

**Table C0. The paper's own sample (26 chatbot, 27 agent) with the paper's parser, frontend.js.** "net" is the mean or median minus the starter's value.

| Count | Means chatbot / agent | Growth (% / log points) | Medians chatbot / agent | Growth (% / log points) |
|---|---|---|---|---|
| lines, whole | 83.08 / 124.89 | +50.3 / +40.8 | 92 / 127 | +38.0 / +32.2 |
| lines, net | 47.08 / 88.89 | +88.8 / +63.6 | 56 / 91 | +62.5 / +48.6 |
| Halstead volume, whole | 2786.8 / 3929.7 | +41.0 / +34.4 | 3124.4 / 3961.6 | +26.8 / +23.7 |
| volume, net | 1817.1 / 2960.0 | +62.9 / +48.8 | 2154.7 / 2991.9 | +38.9 / +32.8 |
| esprima tokens, whole | 442.2 / 608.0 | +37.5 / +31.8 | 488.5 / 610 | +24.9 / +22.2 |
| tokens, net | 261.2 / 427.0 | +63.5 / +49.2 | 307.5 / 429 | +39.5 / +33.3 |

**Table C1. frontend.js only, the 54 users**. Values are chatbot / agent; growth is "per cent / log points", agent over chatbot.

| Count | Means | Growth of means | Medians | Growth of medians |
|---|---|---|---|---|
| lines, whole | 83.2 / 124.9 | +50.1 / +40.6 | 90.0 / 127.0 | +41.1 / +34.4 |
| lines, minus starter | 47.2 / 88.9 | +88.4 / +63.3 | 54.0 / 91.0 | +68.5 / +52.2 |
| non-blank, whole | 70.7 / 110.3 | +56.1 / +44.5 | 78.0 / 113.0 | +44.9 / +37.1 |
| non-blank, minus starter | 39.7 / 79.3 | +99.8 / +69.2 | 47.0 / 82.0 | +74.5 / +55.7 |
| non-blank non-comment, whole | 65.5 / 94.7 | +44.6 / +36.9 | 72.0 / 97.0 | +34.7 / +29.8 |
| non-blank non-comment, minus starter | 39.5 / 68.7 | +74.0 / +55.4 | 46.0 / 71.0 | +54.3 / +43.4 |
| diff: lines added | 50.7 / 93.0 | +83.4 / +60.6 | 61.0 / 96.0 | +57.4 / +45.3 |
| diff: added+removed | 54.3 / 97.2 | +79.0 / +58.2 | 64.0 / 101.0 | +57.8 / +45.6 |
| diff non-blank, indent ignored: added | 43.0 / 83.3 | +93.8 / +66.2 | 51.0 / 87.0 | +70.6 / +53.4 |
| diff non-blank, indent ignored: added+removed | 46.2 / 87.2 | +88.6 / +63.5 | 53.0 / 90.0 | +69.8 / +53.0 |
| diff code lines: added | 42.2 / 71.6 | +69.6 / +52.8 | 49.0 / 74.0 | +51.0 / +41.2 |
| diff code lines: added+removed | 44.9 / 74.4 | +65.8 / +50.5 | 53.0 / 77.0 | +45.3 / +37.4 |
| lines not found in starter (multiset) | 42.9 / 83.3 | +94.0 / +66.2 | 51.0 / 87.0 | +70.6 / +53.4 |
| characters, whole | 1763.6 / 2935.1 | +66.4 / +50.9 | 1862.0 / 3017.0 | +62.0 / +48.3 |
| characters, minus starter | 1020.6 / 2192.1 | +114.8 / +76.4 | 1119.0 / 2274.0 | +103.2 / +70.9 |
| non-space chars no comments, whole | 1272.6 / 1780.0 | +39.9 / +33.6 | 1325.0 / 1766.0 | +33.3 / +28.7 |
| non-space chars no comments, minus starter | 750.6 / 1258.0 | +67.6 / +51.6 | 803.0 / 1244.0 | +54.9 / +43.8 |
| tokens, whole | 441.6 / 602.6 | +36.5 / +31.1 | 485.0 / 606.0 | +24.9 / +22.3 |
| tokens, minus starter | 260.6 / 421.6 | +61.8 / +48.1 | 304.0 / 425.0 | +39.8 / +33.5 |
| diff tokens: added | 269.4 / 428.4 | +59.0 / +46.4 | 309.0 / 430.0 | +39.2 / +33.0 |

**Table C2. frontend.js + index.html + styles.css together, the 54 users**. Values are chatbot / agent; growth is "per cent / log points", agent over chatbot.

| Count | Means | Growth of means | Medians | Growth of medians |
|---|---|---|---|---|
| lines, whole | 147.7 / 194.1 | +31.4 / +27.3 | 154.0 / 195.0 | +26.6 / +23.6 |
| lines, minus starter | 49.7 / 96.1 | +93.4 / +66.0 | 56.0 / 97.0 | +73.2 / +54.9 |
| non-blank, whole | 129.9 / 174.1 | +34.1 / +29.3 | 136.0 / 176.0 | +29.4 / +25.8 |
| non-blank, minus starter | 41.9 / 86.1 | +105.8 / +72.2 | 48.0 / 88.0 | +83.3 / +60.6 |
| non-blank non-comment, whole | 124.6 / 158.1 | +26.9 / +23.8 | 129.0 / 159.0 | +23.3 / +20.9 |
| non-blank non-comment, minus starter | 41.6 / 75.1 | +80.6 / +59.1 | 46.0 / 76.0 | +65.2 / +50.2 |
| diff: lines added | 54.9 / 100.5 | +83.1 / +60.5 | 62.0 / 101.0 | +62.9 / +48.8 |
| diff: added+removed | 60.1 / 105.0 | +74.6 / +55.7 | 67.0 / 107.0 | +59.7 / +46.8 |
| diff non-blank, indent ignored: added | 46.6 / 90.1 | +93.4 / +66.0 | 53.0 / 91.0 | +71.7 / +54.1 |
| diff non-blank, indent ignored: added+removed | 51.3 / 94.1 | +83.3 / +60.6 | 58.0 / 94.0 | +62.1 / +48.3 |
| diff code lines: added | 45.8 / 78.0 | +70.5 / +53.3 | 51.0 / 79.0 | +54.9 / +43.8 |
| diff code lines: added+removed | 50.0 / 81.0 | +62.0 / +48.3 | 57.0 / 82.0 | +43.9 / +36.4 |
| lines not found in starter (multiset) | 46.6 / 90.1 | +93.6 / +66.0 | 53.0 / 91.0 | +71.7 / +54.1 |
| characters, whole | 4898.9 / 6140.3 | +25.3 / +22.6 | 5005.0 / 6206.0 | +24.0 / +21.5 |
| characters, minus starter | 1150.9 / 2392.3 | +107.9 / +73.2 | 1257.0 / 2458.0 | +95.5 / +67.1 |
| non-space chars no comments, whole | 3832.7 / 4364.7 | +13.9 / +13.0 | 3837.0 / 4358.0 | +13.6 / +12.7 |
| non-space chars no comments, minus starter | 857.7 / 1389.7 | +62.0 / +48.3 | 862.0 / 1383.0 | +60.4 / +47.3 |
| tokens, whole | 1229.1 / 1413.1 | +15.0 / +14.0 | 1279.0 / 1410.0 | +10.2 / +9.8 |
| tokens, minus starter | 281.1 / 465.1 | +65.5 / +50.4 | 331.0 / 462.0 | +39.6 / +33.3 |
| diff tokens: added | 291.5 / 472.1 | +62.0 / +48.2 | 333.0 / 463.0 | +39.0 / +33.0 |

**Table C3. index.html alone and styles.css alone, 54 users** (growth "per cent / log points": of means; of medians).

| Count | index.html means; medians | styles.css means; medians |
|---|---|---|
| lines, whole | 48.1/48.2 +0.2 / +0.2; 48.0/48.0 +0.0 / +0.0 | 16.4/21.0 +28.1 / +24.7; 16.0/16.0 +0.0 / +0.0 |
| lines, minus starter | 1.1/1.2 +10.0 / +9.5; 1.0/1.0 +0.0 / +0.0 | 1.4/6.0 +335.1 / +147.0; 1.0/1.0 +0.0 / +0.0 |
| non-blank, whole | 45.1/45.3 +0.6 / +0.6; 45.0/45.0 +0.0 / +0.0 | 14.1/18.4 +31.1 / +27.0; 14.0/14.0 +0.0 / +0.0 |
| non-blank, minus starter | 1.1/1.3 +24.1 / +21.6; 1.0/1.0 +0.0 / +0.0 | 1.1/5.4 +406.9 / +162.3; 1.0/1.0 +0.0 / +0.0 |
| non-blank non-comment, whole | 45.1/45.0 -0.1 / -0.1; 45.0/45.0 +0.0 / +0.0 | 14.0/18.4 +30.9 / +26.9; 14.0/14.0 +0.0 / +0.0 |
| non-blank non-comment, minus starter | 1.1/1.0 -3.4 / -3.5; 1.0/1.0 +0.0 / +0.0 | 1.0/5.4 +417.9 / +164.5; 1.0/1.0 +0.0 / +0.0 |
| diff: lines added | 2.2/1.4 -33.9 / -41.4; 1.0/1.0 +0.0 / +0.0 | 2.0/6.0 +207.5 / +112.3; 2.0/1.0 -50.0 / -69.3 |
| diff: added+removed | 3.3/1.7 -48.9 / -67.1; 1.0/1.0 +0.0 / +0.0 | 2.6/6.1 +139.1 / +87.2; 2.0/1.0 -50.0 / -69.3 |
| diff non-blank, indent ignored: added | 2.0/1.3 -33.3 / -40.5; 1.0/1.0 +0.0 / +0.0 | 1.6/5.5 +238.6 / +122.0; 1.0/1.0 +0.0 / +0.0 |
| diff non-blank, indent ignored: added+removed | 2.9/1.3 -54.4 / -78.6; 1.0/1.0 +0.0 / +0.0 | 2.2/5.6 +155.9 / +94.0; 2.0/1.0 -50.0 / -69.3 |
| diff code lines: added | 2.0/1.0 -48.1 / -65.7; 1.0/1.0 +0.0 / +0.0 | 1.6/5.4 +241.9 / +122.9; 1.0/1.0 +0.0 / +0.0 |
| diff code lines: added+removed | 2.9/1.0 -64.6 / -103.7; 1.0/1.0 +0.0 / +0.0 | 2.1/5.5 +156.9 / +94.4; 2.0/1.0 -50.0 / -69.3 |
| lines not found in starter (multiset) | 2.0/1.3 -33.3 / -40.5; 1.0/1.0 +0.0 / +0.0 | 1.6/5.5 +238.6 / +122.0; 1.0/1.0 +0.0 / +0.0 |
| characters, whole | 2932.4/2923.7 -0.3 / -0.3; 2878.0/2884.0 +0.2 / +0.2 | 202.9/281.5 +38.7 / +32.7; 201.0/200.0 -0.5 / -0.5 |
| characters, minus starter | 101.4/92.7 -8.5 / -8.9; 47.0/53.0 +12.8 / +12.0 | 28.9/107.5 +272.1 / +131.4; 27.0/26.0 -3.7 / -3.8 |
| non-space chars no comments, whole | 2402.6/2365.2 -1.6 / -1.6; 2355.0/2362.0 +0.3 / +0.3 | 157.4/219.5 +39.4 / +33.2; 157.0/157.0 +0.0 / +0.0 |
| non-space chars no comments, minus starter | 83.6/46.2 -44.7 / -59.3; 36.0/43.0 +19.4 / +17.8 | 23.4/85.5 +265.2 / +129.5; 23.0/23.0 +0.0 / +0.0 |
| tokens, whole | 724.0/726.1 +0.3 / +0.3; 725.0/726.0 +0.1 / +0.1 | 63.6/84.5 +32.9 / +28.4; 63.0/63.0 +0.0 / +0.0 |
| tokens, minus starter | 14.0/16.1 +15.1 / +14.1; 15.0/16.0 +6.7 / +6.5 | 6.6/27.5 +317.4 / +142.9; 6.0/6.0 +0.0 / +0.0 |
| diff tokens: added | 14.0/16.1 +15.1 / +14.1; 15.0/16.0 +6.7 / +6.5 | 8.1/27.7 +242.7 / +123.2; 7.0/6.0 -14.3 / -15.4 |

**Table C4. Other samples, frontend.js** (growth "per cent / log points": of means; of medians).

| Count | 52 users (without the 2 chatbot users whose file equals the starter; 25 / 27) | all 59 records (30 / 29) |
|---|---|---|
| lines, whole | 87.0/124.9 +43.6 / +36.2; 94.0/127.0 +35.1 / +30.1 | 83.2/123.8 +48.8 / +39.8; 89.0/126.0 +41.6 / +34.8 |
| lines, minus starter | 51.0/88.9 +74.4 / +55.6; 58.0/91.0 +56.9 / +45.0 | 47.2/87.8 +86.1 / +62.1; 53.0/90.0 +69.8 / +53.0 |
| non-blank, whole | 73.9/110.3 +49.3 / +40.1; 78.0/113.0 +44.9 / +37.1 | 70.6/108.9 +54.2 / +43.3; 78.0/113.0 +44.9 / +37.1 |
| non-blank, minus starter | 42.9/79.3 +85.0 / +61.5; 47.0/82.0 +74.5 / +55.7 | 39.6/77.9 +96.6 / +67.6; 47.0/82.0 +74.5 / +55.7 |
| non-blank non-comment, whole | 68.6/94.7 +38.0 / +32.2; 72.0/97.0 +34.7 / +29.8 | 65.6/93.8 +42.9 / +35.7; 70.0/96.0 +37.1 / +31.6 |
| non-blank non-comment, minus starter | 42.6/68.7 +61.1 / +47.7; 46.0/71.0 +54.3 / +43.4 | 39.6/67.8 +71.0 / +53.6; 44.0/70.0 +59.1 / +46.4 |
| diff: lines added | 54.8/93.0 +69.8 / +52.9; 62.0/96.0 +54.8 / +43.7 | 51.4/92.9 +80.7 / +59.2; 60.0/95.0 +58.3 / +46.0 |
| diff: added+removed | 58.6/97.2 +65.7 / +50.5; 66.0/101.0 +53.0 / +42.5 | 55.7/98.0 +76.1 / +56.6; 63.5/101.0 +59.1 / +46.4 |
| diff non-blank, indent ignored: added | 46.4/83.3 +79.4 / +58.5; 51.0/87.0 +70.6 / +53.4 | 43.6/82.8 +90.0 / +64.2; 50.5/85.0 +68.3 / +52.1 |
| diff non-blank, indent ignored: added+removed | 49.9/87.2 +74.6 / +55.8; 55.0/90.0 +63.6 / +49.2 | 47.5/87.6 +84.4 / +61.2; 53.0/90.0 +69.8 / +53.0 |
| diff code lines: added | 45.6/71.6 +57.1 / +45.1; 49.0/74.0 +51.0 / +41.2 | 42.9/71.4 +66.5 / +51.0; 48.5/73.0 +50.5 / +40.9 |
| diff code lines: added+removed | 48.5/74.4 +53.5 / +42.8; 53.0/77.0 +45.3 / +37.4 | 46.1/75.0 +62.7 / +48.7; 51.5/77.0 +49.5 / +40.2 |
| lines not found in starter (multiset) | 46.4/83.3 +79.6 / +58.6; 51.0/87.0 +70.6 / +53.4 | 43.5/82.7 +90.0 / +64.2; 50.5/85.0 +68.3 / +52.1 |
| characters, whole | 1845.3/2935.1 +59.1 / +46.4; 1912.0/3017.0 +57.8 / +45.6 | 1772.6/2898.0 +63.5 / +49.2; 1844.0/2984.0 +61.8 / +48.1 |
| characters, minus starter | 1102.3/2192.1 +98.9 / +68.7; 1169.0/2274.0 +94.5 / +66.5 | 1029.6/2155.0 +109.3 / +73.9; 1101.0/2241.0 +103.5 / +71.1 |
| non-space chars no comments, whole | 1332.7/1780.0 +33.6 / +28.9; 1336.0/1766.0 +32.2 / +27.9 | 1284.1/1772.2 +38.0 / +32.2; 1330.5/1766.0 +32.7 / +28.3 |
| non-space chars no comments, minus starter | 810.7/1258.0 +55.2 / +43.9; 814.0/1244.0 +52.8 / +42.4 | 762.1/1250.2 +64.0 / +49.5; 808.5/1244.0 +53.9 / +43.1 |
| tokens, whole | 462.4/602.6 +30.3 / +26.5; 491.0/606.0 +23.4 / +21.0 | 445.1/597.0 +34.1 / +29.4; 484.0/606.0 +25.2 / +22.5 |
| tokens, minus starter | 281.4/421.6 +49.8 / +40.4; 310.0/425.0 +37.1 / +31.6 | 264.1/416.0 +57.5 / +45.4; 303.0/425.0 +40.3 / +33.8 |
| diff tokens: added | 291.0/428.4 +47.2 / +38.7; 311.0/430.0 +38.3 / +32.4 | 275.3/427.6 +55.3 / +44.0; 308.0/430.0 +39.6 / +33.4 |

(Tables C1-C4 use my own simple tokenizer for "tokens", so their token counts differ slightly from esprima's.)

*Method, in the report's words.* The script takes each user's `initial_code`; accuracy is the mean of the 15 released Gemini judgements. "Minus starter" is the user's count less the starter's count; "diff" uses Python `difflib` on lines or tokens against the starter; "lines not found in starter" is a multiset difference of stripped non-blank lines; comments are removed by a small scanner that respects strings and template literals (not regular-expression literals). Medians are medians of the per-user counts. The paper's parser (`esprima` 4.0.1, the source archive downloaded from PyPI into the scratch directory) was used only for Table C0 and the reproduction.

### Released data: ratings after the extension task (2026-12-31)

Calculated by the repository from the authors' data, twice and separately: by the session of
the [report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-08.md) and by
the session that wrote this section. The paper reports the ratings after the initial task
only. By the rule *What a brief leaves out* these figures give no row a direction.

Means on a scale of 1 to 5 (standard error), after the exclusions of the authors' notebook.
All four statements on the user's own work at both stages are given; the statements on
preferred modes and on how helpful the tool was were not calculated.

| Statement | After the initial task: agent, chatbot | After the extension task: agent, chatbot |
| --- | --- | --- |
| "The code feels like my own work." | 2.52 (0.22), 3.67 (0.21) | 3.92 (0.25), 3.67 (0.25) |
| "I understand how my code works." | 3.33 (0.25), 4.15 (0.15) | 3.93 (0.25), 3.93 (0.22) |
| "I could easily add new features" | 3.07 (0.26), 3.15 (0.24) | 3.33 (0.30), 3.22 (0.25) |
| Read and reviewed what the tool wrote | 3.22 (0.27), 3.96 (0.16) | 3.89 (0.25), 4.11 (0.13) |

Each cell has 27 users for a group, except the first statement: 25 and 24, then 26 and 24.
In the last row the agent group was asked about "the AI-generated code" after the initial
task and about "the AI chatbot's responses" after the extension. In the extension task both
groups worked with the chatbot. After it the differences between the groups in ownership and
in self-rated understanding are no longer there. No test was run. These are self-ratings
after a further exposure that both groups had, and not measured comprehension.

### Released data: the kinds of review (2026-12-31)

Calculated twice and separately, as above. Table 2 of the paper describes the category
"override" as changes by hand or by clicking "Reject". The notebook sorts each interval
between two turns of the agent and calls it an override when it holds any record of the mode
`diff`, `reject` or `reject_all`. Of 132 intervals this gives 42 overrides, 65 "accept all",
18 "accept file by file" and 7 "auto-accept", as in the paper. Only 4 of the 42 hold a
reject. The other 38 hold only `diff` records, which are refreshes of the preview (66) and
uses of the save shortcut (7) in the view that shows the changes; 18 of the 38 also hold a
click that keeps a change. Whether a user changed the code by hand in them was not tested.
So the data do not show that the share of 0.318 is a share of changes by hand or of rejects.

## Source-author interpretation

Task completion alone neglects understanding; agents should discourage low-effort
prompting, encourage active review of edits and produce readable code.

## Repository interpretation

A randomized, short, single-task study with CS students: the editing agent raised
initial task success and lowered comprehension of the resulting code on three of four
question types (Cohen's d 1.87, 0.83 and 0.59; change questions: Δ −0.009, p = 0.916); over
the two reasoning types together no difference is detected at .05 (Figure 4, p = 0.08). On
the extension task the total group effect is 0.038 (p = .712): a positive path
through initial accuracy (+0.177) and a negative path through comprehension
(−0.204) offset each other. Agent users also rated the code less their own (2.5
versus 3.7) yet preferred the agent. The comparator is a restricted chatbot, not unassisted work, and the
extension stage gave everyone the chatbot, so it is not an unaided capability test.
Users who reviewed edits file by file comprehended more, an exploratory association
that suggests, but does not test, a review-based remedy.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| HUM-1 | Supports (immediate individual component, bounded) | Randomized agent use lowered comprehension of one's own code (caption: p < 0.002, d > 0.80) while raising initial completion; self-rated ownership was also lower ("feels like my own" 2.5 versus 3.7, Table 3, no test reported); no delayed, unaided or team measure. |
| COD-1 | Context | In the initial task rubric-scored accuracy is higher with the agent (0.95 against 0.55), and the whole JavaScript file, starter code included, has 1.50 times as many lines. Which of the two grew more depends on how the code is counted once the starter file is taken off (*Released data*, above). No reviewer or recipient decides whether to accept the submitted work, and both groups used AI. The extension comparison is a different task done with a different tool (the restricted chatbot for both groups), where accuracy was similar (total effect 0.038, p = .712). That is not a comparison of candidate activity with correct, accepted change. |
| ALT-1 | Weakens (within scope) | The agent supplied task completion but not the understanding needed to explain and extend the code. |
| REV-2 | Context | File-by-file acceptance of agent edits is associated with higher comprehension (n = 7 versus 6), exploratory and not randomized. |
| ALT-5 | Context | CS students at two US colleges, LLM-scored rubrics and LLM-generated questions (checked by the authors, as extracted), one agent setup. |

**Source hypothesis comparison.** HUM-1 predicts lower understanding when the
agent does the implementation; ALT-1 predicts adequate understanding through
generated output. The source favours HUM-1's immediate component in this setting.
It cannot test persistence or team ownership. Strength if used: moderate for the
immediate comprehension result; weak for everything else.

**Dependence.** Valerie Chen is also first author of
[P-2025-13](2025-chen-agent-vs-copilot.md), which found a correctness gain for an
agent over a copilot; the two share an author but not data, and their results
concern different outcomes (task correctness versus comprehension).

## Source strength

- Source kind: study (preprint; no venue).
- Design (studies): randomised. Between-subjects user study; "we randomly
  assign users one of two prompt-based ai using GPT-4.1" (§3, partial quote).
- Selection: Minor concern. 59 CS students at two US colleges; five who failed
  attention checks or comprehension quizzes were dropped, leaving 54 (§3,
  §3.5). The paper does not state the condition of those five. The released data
  have three of 30 chatbot users and two of 29 agent users (read on 2026-12-31),
  which leaves 27 and 27, as in the figure legends. Some of the checks were in the
  comprehension quiz, after the treatment (§3.5). Marked `Minor concern`, not `Major
  concern`, because the dropped users are 5 of 59 and alike in the two groups.
- Confounding: Minor concern. Assignment was random; the comparator is a
  restricted chatbot, not unassisted work; the extension stage gave everyone
  the chatbot; one agent setup (Aider-based, as extracted) (§3; Figure 1
  caption).
- Measurement validity: Minor concern. Twelve comprehension questions about the
  user's own code fit the outcome; the initial task is rubric-scored with an
  LLM, and the questions are LLM-generated and checked by the authors (as
  extracted) (§3; Figure 1 caption).
- Precision and reported uncertainty: Minor concern for the comprehension
  result, which is reported as "(Cohen, 2013, p<0.002, Cohen's d>0.80)" (Figure
  1 caption), a bound, with per-type p and d in Table 7. Minor concern for the
  initial-task accuracy and time: Figure 4 prints p and d and no interval or
  standard error (read on 2026-12-31). For the average difference in
  comprehension neither the paper nor the authors' notebook gives an interval; the
  notebook gives one for the difference at a background score of zero. Minor concern
  for the extension result: the path model gives a standard error (total effect
  0.038, SE 0.103), wide relative to the estimate.
- Conflict of interest: No concern. Public funding: "This material is based
  upon work supported by the National Science Foundation" (partial quote);
  university affiliations; no conflict statement was seen (Acknowledgements).
- Transparency of data, method or code: No concern. The paper links a
  repository (https://github.com/nbalepur/impaired-programming, footnote 1)
  and states that the authors "release data where users are associated with a
  randomized ID" (read in the original on 2026-12-17, v1 HTML, footnote 1 and
  Appendix A.1). The repository was opened on 2026-12-31: it has the submitted code, the
  judge outputs, the editor events and the notebooks, and no license file.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): randomised; no major concerns.

## What the source does not establish

Durable learning loss; effects versus unassisted work; effects for experienced
developers or in production; that file-by-file review causes better
comprehension.

## Limitations, conflicts and external validity

As stated by the authors (as extracted): one population (CS students), website-style
tasks, LLM-based scoring and LLM-generated questions checked by the authors, one
agent setup rather than users' own tools. The §5 sentence "Our sample size (n=27)
… is still moderate, so all analyses are exploratory" concerns the §5 interaction
analyses; the main comparison is not labelled exploratory. Funding: "This material is based upon work supported by the National
Science Foundation" (partial quote; grant numbers IIS-2339746, IIS-2403436 and
DGE-2236417 as extracted, not re-checked verbatim). Affiliations: University of Maryland, New York University and
Carnegie Mellon University. No conflict statement was seen.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-1 `Cannot distinguish` / `Weak` (`balepur-comprehension-rct`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`balepur-comprehension-rct`); REV-2 `Cannot distinguish` / `Weak` (`balepur-comprehension-rct`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had a row there since 2026-12-17, under
  #177). State on 2026-12-26, after the re-labelling under #236: mechanism
  `Not informative` (`no-exposure`) / `Weak`. The matrices hold the current
  labels. The register is a non-resetting `Current use` path, so no state or
  date changes.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`no-measure`) / `Moderate`, and
`Weak` since the
[rating](../../governance/reviews/issue-236-2026-12-31-p-2026-14-strength-rating.md)
of the same day. The matrices hold the current labels, and what this brief says elsewhere of its COD-1 rows
is history. The register is a non-resetting `Current use` path.

## Repository integration audit

- Source ID and exact version: P-2026-14, arXiv v1 (2026-07-29), read 2026-11-29.
- Search on 2026-11-29: ID, "2607.26375", "Balepur", "Boyd-Graber", "Aider",
  "(Im)Paired" across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  Only the #111 review records mention it.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry and, dependence notes or review-record pointers in other
  briefs; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status: proposed **Verified**, Last verified 2026-11-30, pending
  the #146 final verification review named in the first section; not yet
  confirmed. History: #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

## Independent review

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the corrected head
  (correction round 1) under repeat review, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review records: the first independent review (Claude Fable 5.2, 2026-11-29,
  head `37153f9`) is recorded in two parts, [part 2](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md`, the six
  sources P-2026-11 to P-2026-16, which include this one); the other seven sources
  are in [part 1](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md`). Its outcome was `Corrections
  required`; the corrections are applied in correction round 1 of the
  [implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
  The repeat review of the corrected head is to be recorded at
  `governance/reviews/issue-153-2026-11-29-batch-b-rereview.md` (not yet written).
- Review date: — (repeat review pending; the first review on 2026-11-29 did not
  confirm head `37153f9`).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
