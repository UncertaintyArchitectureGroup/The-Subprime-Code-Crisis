+++
source_ids = ["P-2026-14"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-31"
verification_id = "issue-236-2026-12-31-brief-corrections-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Balepur et al.: a code-editing agent versus a restricted chatbot, and code comprehension

## Final verification proposal — 2026-12-31, #236 (step 6): the group means of Figure 4

This section supersedes the state sentences of the dated sections below.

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
read from the vector drawing of page 5 of the v1 PDF. **Not read:** the Figure 9 panel (a) standardized coefficients
(not legible in the conversion); the number-of-functions column of Tables 5 and 6
and the entropy row of Table 6 (missing from the conversion). Table 3 is garbled in
the PDF conversion and was read from the HTML.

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
condition. §5 (verbatim): "Our sample size (n=27) matches Shen and Tamkin (2026) but
is still moderate, so all analyses are exploratory." §5 studies the agent workflow
("We study steps of our agent workflow", partial quote), so n = 27 is the sample of
the §5 interaction analyses (by implication the agent group; not stated
explicitly), and "all analyses are exploratory" refers to §5, not to the main
comparison.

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
is 0.40 with the chatbot and 1.00 with the agent.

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
  for 3/4 question types (all but change questions)."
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
  effect is small and not significant; the group means are in Figure 4, above.
- **Code produced (Appendix A, Tables 5–6, JavaScript file, as extracted).** Initial
  task: lines 124.89 ± 3.61 (agent) versus 83.08 ± 5.27 (chatbot); volume 3929.71
  versus 2786.78; entropy 5.40 versus 5.21; comment-line proportion 0.13 versus
  0.07. Extension task: lines 144.79 versus 103.56; volume 4870.47 versus 3765.15;
  comment-line proportion 0.12 versus 0.07.
- **Interaction patterns (exploratory, Tables 1–2, as extracted).** Mean
  comprehension 0.654 for users who copied the criteria into the prompt (n = 25)
  versus 0.743 for users who turned criteria into code-level instructions (n = 9);
  0.615 for users who auto-accepted edits (n = 6) versus 0.777 for those accepting
  file by file (n = 7). §5 (verbatim): "so all analyses are exploratory." (partial
  quote).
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
  comprehension against measured comprehension: adjusted R² 0.327, p < .001;
  perceived modifiability against extension accuracy: adjusted R² 0.203,
  p < .001.

## Derived calculations

59 − 5 = 54. Figure 4 gives no standard deviation, so no main-outcome effect size can
be recomputed; the Figure 1 caption's "d > 0.80" is a bound, not a value. From the
means read from Figure 4 (0.548 and 0.951; 0.454 and 0.534): accuracy agent over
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

## Source-author interpretation

Task completion alone neglects understanding; agents should discourage low-effort
prompting, encourage active review of edits and produce readable code.

## Repository interpretation

A randomized, short, single-task study with CS students: the editing agent raised
initial task success and lowered comprehension of the resulting code by a large
margin on three of four question types (change questions: Δ −0.009, p = 0.916); over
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
| COD-1 | Context | In the initial task rubric-scored accuracy is higher with the agent (0.95 against 0.55), and the whole JavaScript file, starter code included (§3.2; its length is not given), has 1.50 times as many lines; no reviewer or recipient decides whether to accept the submitted work, and both groups used AI. The extension comparison is a different task done with a different tool (the restricted chatbot for both groups), where accuracy was similar (total effect 0.038, p = .712). That is not a comparison of candidate activity with correct, accepted change. |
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
  §3.5). The source identifies who was dropped (users who failed the checks)
  but does not state the condition of those five or the number assigned to each
  condition before they were dropped; the figure legends give n=27 for each of
  the two groups (Figure 1 legend; Figure 4 legend), that is 54 after dropping
  (read in the original on 2026-12-17, §3.5, Figures 1, 2 and 4; not recorded
  elsewhere in this brief). Attrition by condition cannot be checked, which
  limits but does not remove the comparison; marked `Minor concern`, not `Major
  concern`, because the dropped users are identified and are 5 of 59.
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
  standard error (read on 2026-12-31). Minor concern
  for the extension result: the path model gives a standard error (total effect
  0.038, SE 0.103), wide relative to the estimate.
- Conflict of interest: No concern. Public funding: "This material is based
  upon work supported by the National Science Foundation" (partial quote);
  university affiliations; no conflict statement was seen (Acknowledgements).
- Transparency of data, method or code: No concern. The paper links a
  repository (https://github.com/nbalepur/impaired-programming, footnote 1)
  and states that the authors "release data where users are associated with a
  randomized ID" (read in the original on 2026-12-17, v1 HTML, footnote 1 and
  Appendix A.1; not recorded elsewhere in this brief). The repository was not
  opened.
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
correct accepted useful change, `Not informative` (`no-measure`) / `Moderate`. The
matrices hold the current labels, and what this brief says elsewhere of its COD-1 rows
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
