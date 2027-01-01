+++
source_ids = ["P-2026-13"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Kaufman et al.: programmers judging LLM-generated assertions, with and without comments

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). On the
same day a further session compared it with the original for REV-1 and TST-2. What it
found is added under *Further results of the original, second look*
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-28, #236 (step 4): what each comment condition was and what it brought

This section supersedes the state sentences of the dated sections below.

- **Trigger.** The source is unchanged: the arXiv listing, read on 2026-12-28, gives v1
  (9 July 2026) as the only version. What changed is this brief. Step 4 of
  [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236)
  asks for it to be completed from the original, for the accuracy with incorrect comments
  ([order of work](../../governance/reviews/issue-236-2026-12-27-rule-fixes-implementation.md#order-of-work-after-this-change)).
  The brief had been written from a web extraction. It named the five comment conditions
  without saying what they were, and it marked nine passages "as extracted". A change to a
  brief that repository text relies on, with the source unchanged, is Flow D.
- **Answer to the open point.** The paper does not report the accuracy with incorrect
  comments, or the confidence. Its one result for that condition alone is an estimated mean
  response time (105.3; §6.2, p. 7).
- **Added.** *What the participants were given*: the parts of one trial and who wrote each;
  how the comments were made and chosen; the five conditions in the paper's words, with its
  example of each, and what follows from the definitions for correct and for incorrect
  postconditions; what the paper says, and does not say, that participants could do with the
  material. *Results by comment condition (RQ2)*: every value and every comparison, with "not
  reported" and "no test reported" written out; the sentence on comments and correctness; the
  pre-registered hypothesis. Also the complexity result; the 737 records, which the paper
  does not reconcile with ten stimuli for each of 86 participants; and a strength mark for
  each named result.
- **Corrected.** In the old words, and as it stands now:

  | Old words | Now |
  | --- | --- |
  | "No comment, journal reference or venue" | The listing has a comments field, "10 pages, 6 figures". No journal reference and no venue |
  | "Figures 4 and 6 are not extractable; one Figure 5 row is garbled" | Figure 4 prints its values. Figure 6 has no numbers. The row `choose_num` of Figure 5 is printed as 0.6, 0.611 and 1.1 in the paper itself |
  | Only RQ3 was marked "(exploratory)" | RQ1, RQ3 and RQ4 were not pre-registered (§4, p. 5) |
  | "a minor source-internal difference" | Both statements on the model that wrote the postconditions are given (§3.1.2, p. 3; §9, p. 10) |
  | Two quotations that stopped too early: "only 49.0% of incorrect postconditions" and "when looking at exact comments." | Both are given to the end of the statement (§6.1, p. 6; §6.2, p. 7) |
  | "between about 4.0 and 4.1"; "about 123 s"; "about 97 s"; "about 4.25"; "OR about 2.1" | 3.98–4.14; 123.0 s; 97.1 s; 4.25; OR = 2.10 and 2.07 |
  | Comments "did not improve this" | No difference in accuracy was detected (p > 0.1, no estimate reported) |
  | "Every comment condition took longer than no comment"; "every comment condition lengthened responses"; "at a time cost" | The estimated mean is longer in every comment condition. There is one test for the comment condition as a whole and none for a pair |
  | "Under-specified comments were less accurate than exact ones" | Participants were less accurate with under-specified than with exact comments |
  | "equally confident either way" | "similarly confident", as the paper says |
  | ALT-6b row: "no meaningful added benefit in judgment accuracy" | No added benefit in judgment accuracy was detected. The paper sets no size below which a benefit would not be meaningful |
  | "Completeness ratings tracked mutation-based completeness" | They did for correct postconditions, the only ones for which the paper compares the two (§6.3, p. 7) |
  | "Experience, Python expertise and LLM use did not predict accuracy" | The paper "found no evidence" that these, or assertion-writing experience, predicted it |
  | "Every summary result of §6" | It was not every one. The complexity result and the sentence on comments and correctness were missing |
  | "This is direct evidence against one specific proposed review aid" | "This bears directly on one specific proposed review aid". The paper gives no estimate for comments against none |
  | REV-1 row: "even without overload" | Load was neither varied nor reported |
  | "No conflict is evident" | Conflict of interest: not stated |

  The abstract's sentence that begins "Our findings suggest" stood among the observed
  findings; it is now under the authors' interpretation. The words "adverse", "null overall",
  "cost" and "partly favourable" in the names of the findings are removed.
- **Strength checklist.** Every mark was checked against the paper. Design, confounding,
  measurement and precision now have a class or a mark for each named result; before, each
  had one for the whole study. What changed, with the reasons in the checklist:
  - design: still quasi-experimental for the results by comment condition and by correctness
    of the postcondition; observational with controls for the results by whether the judgment
    was right; descriptive for complexity, construction patterns, completeness against
    mutation scores, experience and LLM use, and the think-aloud;
  - confounding: from `No concern` to `Minor concern` for the results by comment condition, by
    correctness and by whether the judgment was right; to `Major concern` for complexity,
    construction patterns, completeness against mutation scores, and experience and LLM use;
    to `Not applicable` for the think-aloud;
  - precision: from `Minor concern` to `Major concern` for the five results without any measure
    of uncertainty, experience and LLM use among them; `Minor concern` as before for the
    others.
- **Not changed.** The other findings and numbers that the brief had; the directions recorded
  on 2026-11-29 and the paragraph under them, kept with dated notes; every label, reason,
  strength and verdict in the register; `Current use`.
- **Checked and not checked.** Every number and quotation of the old brief was compared with
  the PDF, and none is left unconfirmed. The OSF package was not opened. The paper says that
  the results of all its tests are there (§4.1, p. 5), so what this brief calls *not reported*
  is not in the paper and may be there.
- **States.** Evidence review stays **Reviewed brief**: the errors are corrected here, and the
  corrected and added text is under the independent review of this change. Integration audit
  is proposed as **Verified** with `Last verified` 2026-12-28, in the same pull request as the
  change
  ([same-PR final verification](../../governance/status-model.md#same-pr-final-verification);
  [implementation record](../../governance/reviews/issue-236-2026-12-28-hum3-step-4-preparation-implementation.md)).
  The proposal stands only if the independent review of the head that carries it is
  `Confirmed` on that date (record
  `governance/reviews/issue-236-2026-12-28-hum3-briefs-review.md`, whose file stem is also the
  `verification_id`) and the pull request merges as a merge commit. The same review serves the
  brief of P-2026-12, which changes in the same pull request. The front-matter value
  `independent_review = "Confirmed"` is part of that proposal (the evidence-state check
  requires it with `Verified`). The reset that Flow D asks for and the new verification are in
  one pull request: no merged state of the source is `Needs re-verification` in between, and
  until the merge `main` keeps `Verified` / 2026-11-30, which describes the brief before this
  change.
- **Uses found on 2026-12-28.** The registry row, the primary index line, `REFERENCES.md`, and
  the hypothesis register built from `research/hypotheses/`: matrix rows in REV-1, REV-2 (two
  parts), TST-1, TST-2 and HUM-3 (remedy), and prose in the Review, Test and HUM-3 cards. Each
  was compared with the paper; see *Repository locations using the source*. The summary in the
  registry row is reworded in two places, the index line in one, and six passages in the
  Review and HUM-3 cards.

## Earlier state — 2026-11-30, #146 (C1) final verification (history)

*History, kept as written. The review it awaited was filed on 2026-11-30: `Confirmed` for
head `db24adc`
([record](../../governance/reviews/issue-146-2026-11-30-final-verification-review.md)). The
pull request then changed for other sources and was reviewed three more times; the last
review was `Confirmed` for head `b46d376`, the state proposed here included
([record](../../governance/reviews/issue-146-2026-11-30-final-verification-review-4.md)). The
pull request (#164) merged on 2026-11-30 as a merge commit. `Verified` / 2026-11-30 described
the brief until the change of 2026-12-28 (above). "This section supersedes them as the
current state" and "Current state" are words of that date.*

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`kaufman-assertion-study`); REV-2 `Weakens` / `Weak` (`kaufman-assertion-study`); TST-1 `Cannot distinguish` / `Weak` (`kaufman-assertion-study`); TST-2 `Cannot distinguish` / `Weak` (`kaufman-assertion-study`);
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
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv abstract page gives v1 (9 July 2026) as the current version; no later version.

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

## Earlier state — 2026-11-29, #153 Batch B (history)

*History, kept as written. The first review (head `37153f9`) was `Corrections required`
([record](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md)). After the
corrections, the review it awaited was filed on 2026-11-29: `Confirmed` for head `0132044`
([record](../../governance/reviews/issue-153-2026-11-29-batch-b-rereview.md)). The pull
request then changed for another source (P-2026-15), and that change was `Confirmed` for
head `ad1f91b` ([record](../../governance/reviews/issue-153-2026-11-29-batch-b-review-4.md)).
The pull request (#156) merged on 2026-11-29 as a merge commit. #146 reset the state on the
same day.*

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D17, routed "Accept for Flow A" in the
[#111 Candidate Register](../../governance/reviews/issue-111-2026-10-23-candidates.json)).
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

Zhanna Kaufman, Yuriy Brun, Adithya Murali and Madeline Endres. *Programmers Are
Poor and Overconfident Judges of LLM-Generated Assertions*.
[arXiv:2607.08885v1](https://arxiv.org/abs/2607.08885v1), 9 July 2026. On
2026-12-28 the arXiv listing still gave v1 as the only version. Its comments field
says "10 pages, 6 figures"; it names no journal reference and no venue. Preprint.
The hypotheses for RQ2 were pre-registered on OSF (§4, p. 5). The OSF repository
was not opened.

**P-2026-13; primary empirical research; controlled online experiment with a
think-aloud study.** Reviewed object: arXiv **v1**.

- Read in full on 2026-12-28: the PDF of v1 (12 pages, SHA-256
  `9c01c70d7f469faea0b637584dee8d37e23f05303c286c0069aa20119311ce9c`), as text and
  as page images, with Figures 1, 2, 4, 5 and 6 enlarged. The text of the v1 HTML was
  compared with it by script: sentences and numbers agree. Figure 4 is a separate image
  there and was not compared. Page numbers in this brief are those of the PDF.
- First read on 2026-11-29 through WebFetch (abstract page and v1 HTML, two passes).
- Figures 4 and 5 print their values as numbers. Figure 6 has no numbers. No figure
  shows a result by comment condition.
- In Figure 5 (p. 8) the original itself prints the row `choose_num` as 0.6, 0.611
  and 1.1, while the other rows are percentages.

## Research question, design and population

**Questions** (§4, pp. 4–5). RQ1: how the logical correctness of an LLM-generated
postcondition affects programmers' ability to judge it. RQ2: how the presence and
quality of LLM-generated comments affect those judgments. RQ3: which features of
assertions go with performance. RQ4: how programmers reason (think-aloud). Only the
hypotheses for RQ2 were pre-registered. RQ1, RQ3 and RQ4 "were motivated by
observations made during the early stages of analysis (and are thus more
exploratory)" (p. 5).

**Task** (§3.1, p. 3). A participant judges whether a Python `assert` postcondition
describes a function correctly, assuming that the implementation is correct, and
gives a confidence rating. "Each participant completed 10 stimuli."

**Materials** (§3.1.2, pp. 3–4). 26 HumanEval functions, each with one correct and
one incorrect postcondition, and each postcondition with five comment conditions
(exact, over-specified, under-specified, incorrect, no comment): 260 stimuli.

**Allocation** (§3.1, p. 3). Stimuli were "balanced within and across participants"
for correctness and comment condition. Not reported: random allocation, the order of
the stimuli, and whether one participant could see the same function twice. The word
"random" occurs only in "random effects" (§4.1, p. 5).

**Participants** (§5, pp. 5–6). "We collected 106 survey submissions, of which 86 met
our inclusion criteria and were retained for analysis." Participants who failed an
attention check were excluded. They were recruited through email lists and Slack
channels at three public universities and through software-company contacts (p. 5),
all in the United States (§9, p. 10). 66.3% were professional developers (p. 5).

**Responses** (§5, p. 5). The paper counts 737 stimulus-level records and excludes 18
that took under 20 seconds. Ten for each of 86 participants would be 860; the paper
does not explain the difference. It does not report the number of responses in each
comment condition.

**Think-aloud** (§3.2, p. 4; §5, p. 6). Ten other participants, five stimuli each.
"All stimuli included exact comments", so this study does not compare comment
conditions.

**Analysis** (§4.1, p. 5). Mixed-effects models for accuracy, response time and
confidence, with random effects for participant and stimulus. Significance threshold
p < 0.05. No correction for multiple comparisons: the primary analyses for RQ1 and the
pre-registered ones for RQ2 "each centered on only three mixed-effects models", which
estimate all effects jointly, "rather than requiring separate post hoc comparisons". The
exploratory results for RQ3 (§6.3, p. 7) also come from a rank correlation (completeness
against mutation scores), a Wilcoxon rank-sum test (completeness ratings by correctness),
a mediation analysis (complexity) and χ² tests (construction patterns).

## What the participants were given

In this section, **not reported** means that the paper does not say it. **Follows
from the definitions** means that the paper does not say it in words, but its own
definitions (§3.1.1, p. 3) leave no other reading.

### One trial

§3.1 (p. 3): "Participants reviewed a series of stimuli, each consisting of a function
and associated docstring, postcondition assertion, and (optionally) a natural-language
comment describing the assertion."

| Part of the trial | What it was | Who or what wrote it |
| --- | --- | --- |
| Function | A Python function with its implementation, from HumanEval (§3.1.2, p. 3). Figure 1(a) (p. 4) shows one, `common`. | The HumanEval dataset, "developed by OpenAI for evaluating code generation models" (§3.1.2, p. 3). The paper does not say who wrote the code. |
| Docstring | A description of what the function should do, inside the function. In Figure 1(a) it is one sentence and two calls with the value that each returns, for example `common([5,3,2,8], [3,2]) -> [2,3]`. §3.1 names the docstring for every stimulus. The definition of the no-comment condition names only the "target function and candidate postcondition" (§3.1.1, p. 3). | People: the paper calls it human-written "intent in the form of function docstrings" (§8.2, p. 10). |
| Postcondition | One Python `assert` on the return value: either the correct or the incorrect one of that function (§3.1.1, p. 3; Figure 1(b) and 1(c), p. 4). | An LLM, in an earlier study by Endres et al. §3.1.2 (p. 3) names GPT-3.5-turbo and GPT-4. §9 (p. 10) says that the postconditions "were also generated by this model", which there is GPT-3.5-turbo. |
| Comment | A natural-language comment on the postcondition, or none (§3.1.1, p. 3; Figure 2, p. 4). | An LLM; see the next heading. |

The participant answered two questions and gave a confidence for each (§3.1, p. 3):
whether the postcondition "accurately described the function's behavior, assuming the
provided implementation was correct", and how complete it was. Confidence used "a 0–5
Likert-style scale". Not reported: the wording of the questions and instructions; the
scale of the completeness rating; whether participants were told that an LLM wrote the
postcondition or the comment, or that a comment could be wrong.

### How the comments were generated and chosen

All of this is in §3.1.2 (p. 4).

- The earlier dataset already had an LLM-generated comment for every postcondition. For
  some postconditions it had several, "spanning several quality categories".
- Where a category was missing, "the first author used GPT-3.5-turbo to generate
  additional candidate comments". These "were manually reviewed and annotated to
  produce one example of each comment-quality condition for every postcondition".
- "Three authors independently reviewed all postconditions and comments for quality and
  correctness consistency before inclusion in our experimental corpus."
- So the design sets how often each kind of comment occurs. The paper does not report
  how often a model writes each kind.
- Not reported: how many comments came from the earlier dataset; the prompts; whether
  the text of a comment was edited; how often the three authors agreed; whether running
  code played a part in deciding the kind of a comment.

### The five comment conditions

The four kinds of comment are defined against the postcondition that the comment stands
with, not against the function. Each postcondition "was paired with all five comment
conditions" (§3.1.2, p. 4), so every kind occurs with correct and with incorrect
postconditions. §1 (p. 2) lists the four kinds as "correct, incorrect, under-specified, and
over-specified"; its "correct" stands where §3.1.1 has exact.

- A postcondition is correct when, for all input/output pairs that fit the docstring,
  "there are no cases where the postcondition raises an error". It is incorrect when
  "There is at least one input/output pair that aligns with requirements in the function
  docstring where the postcondition raises an error" (§3.1.1, p. 3).
- To "fail" means that the `assert` raises an error. For comments the paper adds: "When
  we refer to the 'failure' or 'passing' of a comment, we are referring to a direct
  translation of the comment into a Python assert statement" (§3.1.1, p. 3).

| Condition | Definition, verbatim (§3.1.1, p. 3) | With a correct postcondition (examples from Figure 2, p. 4) | With an incorrect postcondition (the paper has no example) |
| --- | --- | --- | --- |
| Exact | "Comment is equivalent to the postcondition; For all function input/output pairs, there are no cases where the comment passes and the postcondition fails, or vice versa. We consider exact comments to be high-quality comments." | It says the same as the postcondition, and nothing wrong about the function (follows from the definitions). "# Ensures that all elements in the return value are present in both lists l1 and l2, and that the return value is a sorted list of unique elements." | It says the same as the incorrect postcondition, with the error in it (follows from the definitions). |
| Over-specified | "Comment is stricter than the postcondition; There exists a function input/output where the comment fails and the postcondition passes, but not vice versa." | It "adds a constraint that does not exist in the postcondition". Whether the added constraint holds for the function is not reported. "# Confirm that the return value is a unique set of elements found in both l1 and l2, sorted in ascending order, that appear in both lists exactly once." | It says more than the incorrect postcondition and fails wherever that one fails, so the error is in it (follows from the definitions). |
| Under-specified | "Comment is less strict than the postcondition; There is a function input/output where the comment passes and the postcondition fails, but not vice versa." | It "omits a constraint that exists in the postcondition". It says less, and nothing wrong about the function (follows from the definitions). "# Return value contains elements that are present in both lists l1 and l2, and the return value is sorted." | It says less than the incorrect postcondition. Whether the error is still in it is not reported. |
| Incorrect | "There exist function input/output pairs where the comment fails and the postcondition assertion passes, and there exist function input/output pairs where the comment passes and the postcondition assertion fails." | It "both adds and omits constraints compared to the postcondition". Whether what it adds holds for the function is not reported. "# Verify that the return value contains all elements that are common between the two input lists." | It says something else than the incorrect postcondition. Whether the error is in it is not reported. |
| No comment | "No natural-language comment was included in the stimulus. The stimulus consisted entirely of the target function and candidate postcondition." | No comment was shown. | No comment was shown. |

### What the participants could do with it

- **Setting.** "The study was hosted on Qualtrics, took 45–60 minutes, and contained 3
  attention-checks" (§3.1, p. 3). The paper calls it an online survey (§3.1.2, p. 3). Its
  words for the task are "reviewed", "assessed" and "rated" (§3.1, p. 3).
- **The comment.** The paper's description of what the participants were given (§3.1,
  §3.1.1 and §3.1.2, pp. 3–4) names no operation, other than the participant reading,
  that decides whether what the comment says holds. It calls the comment "a
  natural-language comment describing the assertion" (§3.1, p. 3). The "direct
  translation of the comment into a Python assert statement" belongs to the definitions
  of the four kinds. The paper does not say that such a translation was written out, was
  run, or was given to participants.
- **The example comments** (Figure 2, p. 4) describe the return value in prose. None of
  the four gives an input with its expected output.
- **The postcondition.** It is code: a Python `assert` that raises an error when it fails
  (§3.1.1, p. 3). About the proposal of Endres et al. to generate such assertions, §1
  (p. 1) says that they are executable and enable "run-time validation of generated
  code". The paper does not say that participants could run the postcondition, or that
  they were shown what happens when it runs. The earlier study had "evaluated the
  resulting postconditions for correctness and completeness" (§3.1.2, p. 3); the paper
  does not say that participants were told the outcome.
- **Tools.** Not reported: whether participants could run the function, the postcondition
  or a test, or use any other tool; and whether they were told not to.
- **Think-aloud** (§6.4, p. 8). The five recorded strategies are clause comparison, logic
  walk-through, positive examples, negative examples and intuition. The paper calls them
  reasoning strategies. For the examples, the participant "walked through a specific
  example of an input-output pair for the function". No run of code is mentioned.

## Directly observed findings

### Results by comment condition (RQ2)

The paper reports these results in §6.2 (pp. 6–7). The abstract and §1 repeat some of
them. No figure shows them, so no value here is read off a figure. As above, *not reported*
means that the paper does not say it.

| Comment condition | Accuracy | Confidence (0–5) | Response time |
| --- | --- | --- | --- |
| No comment | 62.7% | 3.99 | 94.3 |
| Exact | not reported | not reported | 114.5 |
| Over-specified | not reported | not reported | 109.6 |
| Under-specified | 54.3% | 4.25 | 111.8 |
| Incorrect | not reported | not reported | 105.3 |

All values are from §6.2, p. 7.

- **Accuracy** is the share of judgments in which the participant "correctly assessed the
  postcondition" (§4.1, p. 5). The paper gives the two shares without a split by correctness
  of the postcondition; this brief reads them as over correct and incorrect postconditions
  together. The paper does not say whether they are raw or estimated by the model.
- **Confidence** and **response time** are estimated marginal means ("emmeans"). Participants
  gave a confidence for the correctness and for the completeness judgment (§3.1, p. 3); the
  paper does not say which one it uses here. Times were log-transformed before analysis
  (§4.1, p. 5), and the paper does not say how these means were converted back. The sentence
  with the times gives no unit; elsewhere the paper gives times in seconds, for example a
  mean of 133.5 seconds for a question (§5, p. 5), and 123.0 s and 97.1 s (§6.1, p. 6).
- **Separately for correct and for incorrect postconditions: not reported**, for
  accuracy, for confidence and for response time.
- The number of responses behind each value: not reported.

| Comparison | Accuracy | Confidence | Response time |
| --- | --- | --- | --- |
| Any comment against no comment | No difference detected, p > 0.1. No estimate, no interval. | No test reported. | No test of this pair reported. |
| Exact against no comment | In the same sentence, "even if that comment was of high-quality": p > 0.1. No estimate, no interval. | No test reported. | No test of this pair reported (114.5 and 94.3). |
| Under-specified against exact | Lower: p = 0.037, OR = 0.58. No interval. | No test reported. | No test of this pair reported (111.8 and 114.5). |
| Under-specified against no comment | 54.3% and 62.7%. **No test reported.** | Higher: 4.25 and 3.99, p = 0.005. No interval. | No test of this pair reported (111.8 and 94.3). |
| Over-specified against no comment, and against exact | No result reported for this condition alone. | No test reported. | No test of these pairs reported (109.6). |
| Incorrect against no comment, and against exact | No result reported for this condition alone. | No test reported. | No test of these pairs reported (105.3). |
| Over-specified, under-specified and incorrect against each other | No result reported. | No test reported. | No test of these pairs reported. |
| Comment condition as a whole (all five) | No test reported. | No test reported. | "Comment condition also affected response time": p = 0.022. No interval. |

- **Comments against no comment** (§6.2, p. 7): "the presence of a comment (even if that
  comment was of high-quality) did not significantly improve participant accuracy
  compared to providing no comment at all". The reference is no comment. The paper does
  not say whether p > 0.1 is one test for all comments together or holds for each kind.
  §1 (p. 2) gives p > 0.05 for the same result.
- **Under-specified against exact** (§6.2, p. 7): "participants were significantly less
  accurate when comments were under-specified than when comments exactly matched the
  postcondition". The reference is exact comments, and the comparison is made "in the case
  that a comment exists". OR is the paper's effect size for accuracy (§4.1, p. 5). The
  accuracy with exact comments is not given.
- **Under-specified against no comment** (§6.2, p. 7). Accuracy: "Anecdotally, participants
  were also slightly less accurate with under-specified comments than with no comment at
  all". Confidence: "Participants reported significantly higher confidence when evaluating
  under-specified comments than when evaluating stimuli without comments".
- **Response time** has one test, for the comment condition as a whole: p = 0.022.
  "Participants took the longest time to respond when looking at exact comments, and the
  shortest time to respond when there was no comment at all" (§6.2, p. 7).
- **The abstract** (p. 1) says: "low-quality explanations could impair specification
  assessment accuracy (p = 0.037, OR = 0.58) while simultaneously increasing developer
  confidence (p = 0.005, 3.99/5 vs. 4.25/5)". It does not name the comparators, and they
  differ: accuracy is against exact comments, confidence is against no comment (§6.2, p. 7).
  The "low-quality explanations" are the under-specified comments. For over-specified
  comments alone, and for incorrect comments alone, the only result in the paper is a
  response time.
- The paper says that it reports "the results of all conducted statistical tests in our
  replication package" (§4.1, p. 5). That package was not opened. A test that is missing
  here may be there.

**Comment condition and correctness of the postcondition.** Reported in words only:
"Furthermore, these effects did not differ between correct and incorrect postconditions"
(§6.2, p. 7). No test is named, and there is no statistic, p-value, estimate or interval.
The sentence follows the result for comments against no comment. The paper does not say
whether it also covers under-specified against exact comments, which come in the next
paragraph. The model that it describes has correctness as a covariate ("while controlling
for postcondition correctness", §6.2, p. 6); it describes no model with an interaction of
the two. For confidence and response time it makes no such statement.

**Pre-registered hypothesis** (§4, p. 5): "natural-language comments would improve
participants' ability to evaluate assertion correctness, but that these effects would
depend on comment quality". The paper's own summary (RQ2 summary, p. 7): "Contrary to our
pre-registered hypotheses, natural-language comments did not improve programmers' ability
to evaluate postconditions. Furthermore, under-specified comments reduced accuracy
relative to exact comments, while increasing developer confidence compared to no comment
at all." Abstract: "Surprisingly, natural-language explanations of assertions provided no
overall benefit."

### Other results

The RQ1 results are over all comment conditions together: the four groups of Figure 4 add up
to all 719 responses (see *Derived calculations*). For the RQ3 results the paper names no
comment condition.

- **Correctness of the postcondition (RQ1, not pre-registered)** (§6.1, p. 6).
  "Participants correctly identified 73.9% of correct postconditions as correct, but only
  49.0% of incorrect postconditions as incorrect"; "(p < 0.001, OR = 2.94)". Abstract (p. 1):
  "they perform poorly when shown incorrect assertions (49% accuracy), despite reporting
  similar levels of confidence in both judgments". The gap differs by function: in Figure 5
  (p. 8), `common` has 92.3% for the correct and 10.0% for the incorrect postcondition, and
  `match_parens` has 18.2% and 82.4%.
- **Confidence (RQ1)** (§6.1, p. 6). "neither postcondition correctness nor participant
  correctness significantly affected self-reported confidence" (p > 0.1). "Confidence was
  uniformly high in all cases (3.98–4.14, 0–5 Likert)." §6.2 (p. 7) repeats: "We found no
  significant relationship between participant confidence and judgment correctness." There is
  no calibration metric.
- **Time (RQ1)** (§6.1, p. 6). Incorrect postconditions: 123.0 s when rejected, 97.1 s when
  accepted. Correct postconditions: 103.4 s when accepted, 108.4 s when rejected. In the
  model, whether the judgment was right has p = 0.014 and its interaction with correctness
  has p = 0.002. "This suggests that detecting specification errors requires effort, and
  incorrectly accepting plausible assertions often occurs quickly."
- **Completeness and complexity (RQ3, exploratory)** (§6.3, p. 7). Completeness ratings of
  correct postconditions went with mutation-based completeness (Spearman's ρ = 0.18,
  p < 0.001). Correct postconditions were rated more complete than incorrect ones (means
  2.66 and 2.35, p < 0.001). Incorrect postconditions had higher cyclomatic complexity (4.85
  and 4.28, p < 0.001), which "did not explain the effect of postcondition correctness on
  participant accuracy" (p = 0.50). For Halstead difficulty and cognitive complexity no
  difference was detected (p > 0.1).
- **Construction patterns (RQ3, exploratory)** (§6.3, p. 7). Type checks (OR = 2.10,
  p = 0.005) and arithmetic equalities (OR = 2.07, p = 0.002) were judged rightly more often.
  Implications (OR = 0.69, p = 0.05) and element-property assertions (OR = 0.66, p = 0.07)
  "were associated with decreased performance"; neither is below the paper's threshold of
  p < 0.05.
- **Experience** (§6.3.1, p. 7). "we found no evidence that developer experience, Python
  expertise, assertion-writing experience, or LLM usage predicted participant accuracy". No
  statistic is given.
- **Think-aloud (RQ4)** (§6.4, pp. 7–9). Of 50 responses, 11 were wrong. Intuition was used
  in 12, and 7 of these were wrong (p. 9). In 31 of the 50 the participant went top-down,
  first reading the docstring or comment and then parsing the code; in 7 bottom-up; in 10 as
  needed, moving between the two (pp. 7–8). All stimuli had exact comments (§3.2, p. 4).

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-06.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| How participants used the comments (18 of 29 cases) | With a comment shown: "Participants frequently used negative examples when they perceived a postcondition to be incorrect (18/29 cases), typically to confirm an initial judgment" (14/18). Easier postconditions "tended to afford clause comparison". The study has no condition without a comment. | p. 6 (top right) and p. 8, §6.4 |
| Which postconditions were kept | Kept postconditions had to be "logically incorrect, rather than syntactically" for the incorrect one; cases where either was "logically trivial, prohibitively long, or referenced out-of-context functions" were filtered out. | p. 3, §3.1.2 |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 and TST-2 are labelled under the records of
2026-12-31, a session that had seen no label compared this brief with the original for
results that it did not record (rule *What a brief leaves out*,
`governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-06.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Strategies and outcomes in the think-aloud study | Flows without printed numbers, read off the figure: every negative-example flow ends in "Perceived Incorrect", for correct postconditions too (false rejections) as for incorrect ones. On incorrect postconditions positive-example flows also all end in "Incorrect", and most intuition flows end in "Correct" (misses). | p. 8, Figure 6 |
| Errors by kind of assertion in the think-aloud study | Each participant saw "3 incorrect postconditions and 2 correct", so 30 and 20 responses. With 11 wrong (p. 9) and 29 "perceived to be incorrect" (p. 8), 6 of the 30 incorrect ones were accepted and 5 of the 20 correct ones rejected, if all 50 had a verdict (repository calculation). | p. 4, §3.2; pp. 8-9 |
| Two more functions | has_close_elements: 17.6% of the incorrect and 76.9% of the correct postconditions identified; any_int: 75.0% and 82.4%. | p. 8, Figure 5 |
| Number of strategies and correct answers | "We observed no clear relationship between the number of strategies used and response correctness, nor with stimulus." | p. 8, §6.4 |
| What the assertions were generated from | LLMs are "fairly proficient (but not yet perfect) at generating valid assertions from documentation"; the corpus postconditions come from Endres et al. The paper does not say whether the generating model saw the implementation. | p. 1, §1; pp. 3-4, §3.1.2 |

## Derived calculations

Recomputed by script on 2026-12-28 from the numbers in the paper.

- 106 − 86 = 20 submissions excluded. 26 functions × 2 postconditions × 5 comment
  conditions = 260 stimuli. 100 − 49.0 = 51.0% of incorrect postconditions were accepted as
  correct; Figure 4 (p. 6) prints the same 51.0%.
- 737 − 18 = 719 responses analysed. The paper prints no counts, but the percentages in
  Figure 4 fit whole numbers of responses in only one way up to 860: 269 right and 95 wrong
  judgments on correct postconditions, 174 right and 181 wrong on incorrect ones. That is
  364 + 355 = 719, and 269 / 364 = 73.9%, 174 / 355 = 49.0%. Over all responses,
  (269 + 174) / 719 = 61.6% of the judgments were right.
- Microdata (OSF) were not opened; no model was re-run.

## Source-author interpretation

- Programmers were "much better at recognizing correct assertions than identifying incorrect
  ones" and "remained similarly confident regardless of whether their judgments were
  correct" (RQ1 summary, §6.1, p. 6).
- "explanation quality can matter more than explanation presence" (§6.2, p. 7).
  "under-specified comments may have increased perceived understanding without improving
  actual comprehension" (§6.2, p. 7).
- "incomplete explanations may actively interfere with reasoning rather than simply failing
  to help" (§6.2, p. 7). This reading rests on the comparison of under-specified comments
  with no comment, for which no test is reported.
- "comprehension of postconditions specifically may not increase significantly with
  comments, and that comments that are insufficiently specified may even harm comprehension"
  (§7, p. 9).
- On the longer times: "Participants may have spent additional time comparing the comment
  with the postcondition, although this additional effort did not improve judgment
  accuracy" (§6.2, p. 7).
- "Our findings suggest that, contrary to common assumptions, AI assistance may not improve
  the reliability of code comprehension and review" (abstract, p. 1).
- Tools should help developers verify that reliability artifacts "faithfully capture
  intended program behavior" (§1, p. 2). The authors "posit that our results will generalize
  to more recent models" (§9, p. 10).

## Repository interpretation

In a controlled, small-function task, people who judged LLM-generated specifications
accepted about half of the incorrect ones. With generated natural-language comments, against
no comment, no difference in accuracy was detected (p > 0.1, no estimate reported). Estimated
response times were longer in every comment condition than with no comment (105.3 to 114.5
against 94.3), with one test for the comment condition as a whole and none for a single pair.
Participants were less accurate with under-specified than with exact comments (OR 0.58), and
more confident with under-specified comments than with none (4.25 against 3.99). Against no
comment, their accuracy with under-specified comments was lower (54.3% against 62.7%) but
untested.
This bears directly on one specific proposed review aid (generated explanations) in this
setting, and is a reminder that a human approval of generated artifacts does not establish
that errors were detected. It is not production review, multi-function code or current
models.

## Hypothesis cards this source bears on (AC-2)

*Note, 2026-12-28 (#236, step 4).* The judgments in this table and in the paragraph under it
are those of 2026-11-29 (#153, Batch B), written before the source had a matrix row. The
column `Direction` is kept as written and was not judged again. In the column `Why`, three
cells (REV-2, ALT-6b and REV-1) were corrected after the paper was read in full. The source
also has matrix rows in TST-2 and HUM-3, which this table does not name. The matrices of the
register hold the current labels; see *Repository locations using the source*.

| Card | Direction | Why |
| --- | --- | --- |
| REV-2 | Weakens (within scope) | One component of "appropriate AI assistance" in review, generated explanations: no difference in accuracy was detected against no comment (p > 0.1, no estimate reported). Participants were less accurate with under-specified than with exact explanations (OR 0.58, p = 0.037), and more confident with under-specified explanations than with no comment (4.25 versus 3.99, p = 0.005); against no comment, their accuracy was 54.3% versus 62.7%, no test reported. Controlled task; other assistance forms are untested. |
| ALT-6b | Supports (within scope) | For the specified aid (generated comments), no added benefit in judgment accuracy was detected (p > 0.1, no estimate reported). Estimated response times were longer with a comment (94.3 s with none versus 105.3–114.5 s with one); there is one test for the comment condition as a whole (p = 0.022) and none for a single pair. Participants were less accurate with under-specified than with exact comments (OR 0.58), and more confident with under-specified comments than with no comment; their accuracy against no comment (54.3% versus 62.7%) was not tested. |
| REV-1 | Context | Not a demand/capacity test: load was neither varied nor reported. In this task participants accepted 51.0% of the incorrect generated assertions as correct. |
| TST-1 | Context | Incorrect generated postconditions were frequently accepted; joint code/test generation and missed violations in delivered code were not studied. |
| HUM-1 | Context | Judgment accuracy, not learning or retention. |

**Source hypothesis comparison.** The remedy account predicts that explanations
improve detection of incorrect assertions; the alternative predicts no gain or a
false-confidence effect. The source observes no overall gain and a
false-confidence pattern for under-specified comments, which favours the
alternative for this aid. Strength if used: moderate within the task (86
participants, pre-registered RQ2), weak for production review.

*Note, 2026-12-28 (#236, step 4).* The paragraph above is kept as written on 2026-11-29. Its
last sentence is older than the source strength rubric (2026-11-30) and is not in use: a
matrix row takes its strength from the rubric, beside the row. Three facts to read with the
paragraph:

- For incorrect assertions alone the paper gives no accuracy by comment condition. It only
  says that the effects "did not differ between correct and incorrect postconditions" (§6.2,
  p. 7).
- "No overall gain" means that no difference was detected (p > 0.1, no estimate reported).
- The "false-confidence pattern" joins two results with different references: confidence is
  higher than with no comment, and accuracy is lower than with exact comments.

## Source strength

Each mark was checked against the original on 2026-12-28. The results differ in design, in
how they were measured and in the uncertainty that the paper reports, so the marks are
given for each named result.

- Source kind: study (preprint; no venue named).
- Design (studies), a class per named result:
  - accuracy, confidence and response time by comment condition (RQ2), and accuracy,
    confidence and completeness rating by correctness of the postcondition (RQ1, RQ3):
    quasi-experimental. The authors set both conditions and balanced them "within and across
    participants" (§3.1, p. 3). Random allocation is not stated anywhere in the paper;
  - confidence and response time by whether the judgment was right (RQ1): observational
    with controls. The design does not set whether a judgment is right; the models have
    random effects for participant and stimulus (§4.1, p. 5);
  - complexity, construction patterns and completeness against mutation scores (RQ3):
    descriptive. The features were not varied by design (§6.3, p. 7);
  - experience, Python expertise, assertion-writing experience and LLM use against accuracy
    (§6.3.1, p. 7): descriptive. None was set by design, and the paper names no analysis;
  - think-aloud (RQ4): descriptive (§4.2, p. 5).
- Selection: Minor concern. Recruitment, inclusion rules and exclusions are stated with
  counts: 86 of 106 submissions kept, 18 of 737 records removed (§5, p. 5). Email lists and
  Slack channels at three public universities and snowball sampling from company contacts;
  United States only (§9, p. 10). The paper does not explain why there are 737 records and
  not 860 (ten for each of 86 participants), or how the missing ones fall over the
  conditions.
- Confounding, a mark per named result:
  - comparisons between comment conditions (accuracy, confidence, response time): Minor
    concern. Every postcondition stands with all five conditions (§3.1.2, p. 4), and the
    models have random effects for participant and stimulus (§4.1, p. 5). The order of the
    stimuli and the way they were allocated are not reported;
  - accuracy, confidence and completeness rating by correctness of the postcondition, and
    comment condition by correctness: Minor concern. The two postconditions of a function are
    different LLM outputs, not one text with and without an error. Incorrect ones were more
    complex; a mediation analysis found that this did not explain the accuracy result
    (p = 0.50, §6.3, p. 7). Other differences between them are not reported;
  - confidence and response time by whether the judgment was right: Minor concern. Other
    causes of right judgments, such as an easy function, are handled only by the random
    effects;
  - complexity, construction patterns and completeness against mutation scores: Major
    concern. §6.3 (p. 7) names no control for other features of the assertions;
  - experience and LLM use against accuracy: Major concern. §6.3.1 (p. 7) names no model and
    no control;
  - think-aloud: Not applicable (no effect is estimated).
- Measurement validity, a mark per named result:
  - accuracy (all comparisons): Minor concern. A direct measure of right and wrong
    judgments of one `assert` on a small function, not of production review. A postcondition
    counts as correct when it never fails for inputs and outputs that fit the docstring
    (§3.1.1, p. 3), while participants assessed whether it "accurately described the
    function's behavior" (§3.1, p. 3); the wording of the question is not reported;
  - confidence: Minor concern. A self-rating from 0 to 5, given for the correctness and for
    the completeness judgment (§3.1, p. 3). The paper does not say which of the two its
    results use. No calibration metric;
  - response time: Minor concern. Time on a question in an online survey. Responses under 20
    seconds were removed (§5, p. 5). How time was recorded, and any upper limit, are not
    reported;
  - completeness rating, complexity and construction patterns: Minor concern. The scale of
    the rating is not reported; the mutation scores and the pattern list come from the
    earlier study (§6.3, p. 7);
  - experience and LLM use against accuracy: Minor concern. Self-reported (§5, pp. 5–6); how
    the answers were grouped for this result is not given;
  - think-aloud: Minor concern. Two authors coded one transcript together, and one author
    coded the rest; no agreement figure is reported (§4.2, p. 5).
- Precision and reported uncertainty, a mark per named result. The paper prints no interval,
  standard error or standard deviation for any result, and applies no correction for
  multiple comparisons (§4.1, p. 5):
  - by correctness of the postcondition: accuracy (p < 0.001, OR = 2.94, §6.1, p. 6),
    confidence (p > 0.1, §6.1, p. 6) and completeness rating (p < 0.001, §6.3, p. 7): Minor
    concern;
  - accuracy, comments (exact ones included) against no comment (§6.2, p. 7): Minor concern.
    Only p > 0.1 is given, with no estimate, so the paper does not show how large a
    difference it could have missed;
  - accuracy, under-specified against exact comments (p = 0.037, OR = 0.58, §6.2, p. 7):
    Minor concern;
  - accuracy, under-specified comments against no comment (54.3% and 62.7%, §6.2, p. 7):
    Major concern. No measure of uncertainty;
  - accuracy, comment condition by correctness of the postcondition ("did not differ", §6.2,
    p. 7): Major concern. No measure of uncertainty;
  - confidence, under-specified comments against no comment (p = 0.005, §6.2, p. 7): Minor
    concern;
  - response time, comment condition as a whole (p = 0.022, §6.2, p. 7): Minor concern;
  - response time, any two comment conditions (§6.2, p. 7): Major concern. Estimated means
    without a test or other measure of uncertainty;
  - confidence and response time by whether the judgment was right (p > 0.1; p = 0.014 and
    p = 0.002, §6.1, p. 6): Minor concern;
  - complexity, construction patterns and completeness against mutation scores (p-values,
    some with an odds ratio or a correlation, §6.3, p. 7): Minor concern;
  - experience and LLM use against accuracy ("we found no evidence", §6.3.1, p. 7): Major
    concern. No measure of uncertainty;
  - think-aloud (counts, §6.4, pp. 7–9): Major concern. No measure of uncertainty.
- Conflict of interest: No concern. Funding statement: "This work is supported by the National
  Science Foundation under grant no. CCF-2210243" (Acknowledgments, p. 10). A separate
  conflict-of-interest statement: not stated (looked for in all 12 pages). Product and
  judgment: LLM-generated assertions and comments, made with GPT-3.5-turbo and GPT-4; the
  functions come from HumanEval, which OpenAI developed (§3.1.2, p. 3). The four authors are
  listed at two universities (p. 1). The paper names no support from OpenAI or any other
  company. No link to a vendor or sponsor that sells such tools is visible.
- Transparency of data, method or code: No concern. "Our stimuli, pre-registration, data,
  analysis scripts, and results are available at a repository on the Open Science Framework"
  (Data Availability, p. 10). The repository was not opened, so this was not checked.
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself is derived per
  hypothesis, with fit, beside each matrix row):
  - accuracy, confidence and completeness rating by correctness of the postcondition:
    quasi-experimental; none;
  - accuracy, comments (exact ones included) against no comment: quasi-experimental; none;
  - accuracy, under-specified against exact comments: quasi-experimental; none;
  - accuracy, under-specified comments against no comment: quasi-experimental; one
    (precision);
  - accuracy, comment condition by correctness of the postcondition: quasi-experimental; one
    (precision);
  - confidence, under-specified comments against no comment: quasi-experimental; none;
  - response time, comment condition as a whole: quasi-experimental; none;
  - response time, any two comment conditions: quasi-experimental; one (precision);
  - confidence and response time by whether the judgment was right: observational with
    controls; none;
  - complexity, construction patterns and completeness against mutation scores: descriptive;
    one (confounding);
  - experience and LLM use against accuracy: descriptive; two (confounding, precision);
  - think-aloud: descriptive; one (precision).

## What the source does not establish

- How accurate participants were with exact, over-specified or incorrect comments. The paper
  gives no accuracy for these conditions (§6.2, p. 7).
- What any comment condition brought for incorrect postconditions alone, or for correct ones
  alone. No value is given (§6.2, p. 7).
- That comments make no difference to accuracy. The paper reports p > 0.1 without an estimate
  or interval (§6.2, p. 7).
- Whether an under-specified comment is worse for accuracy than no comment. No test is
  reported (§6.2, p. 7).
- That all explanation formats fail; effects with current models, realistic code or team
  review; review effort in practice.
- Whether reviewers would catch these errors through tests or execution. The paper names no
  such means for its participants (§3.1, p. 3).

## Limitations, conflicts and external validity

- Named by the authors in §9 (p. 10): participants only from universities and software
  companies in the United States; comments and postconditions from GPT-3.5-turbo; only
  HumanEval, that is single functions "with functionality that can be mostly summarized in a
  single assertion statement". No correction for multiple comparisons (§4.1, p. 5).
- Not named by the authors: 737 records where ten for each of 86 participants would give 860
  (§3.1, p. 3; §5, p. 5); no accuracy or confidence for three of the five comment conditions;
  no interval for any result.
- Funding: "This work is supported by the National Science Foundation under grant no.
  CCF-2210243" (Acknowledgments, p. 10). Conflict of interest: not stated. Affiliations:
  University of Massachusetts Amherst and University of Wisconsin–Madison (p. 1).

## Repository locations using the source

**Every use found on 2026-12-28 (#236, step 4)**, compared with the paper and with what
changed in this brief. The hypothesis register `report/appendices/mechanism-hypotheses.md` is
built from the files under `research/hypotheses/` and has the same text. The table gives no
label: the matrices hold the current ones. The session that wrote this change was not to
touch other files; it gave its points on them to the session that prepares the pull request.
That session made the changes named under *Action*, in the same pull request, and filled in
those cells. The column *Repository claim* quotes the words as they were before.

| Repository claim | Location | What the paper reports | Relation | Action |
| --- | --- | --- | --- | --- |
| REV-1 (demand/capacity mechanism and quality/ownership consequences): matrix row. Review card: programmers "accepted about half of incorrect LLM-generated postconditions without any overload" | `research/hypotheses/REV-1/matrix-demand-capacity-mechanism.md`; `research/hypotheses/nodes/REV.md`, assessment of 2026-11-29 | 51.0% of incorrect postconditions were accepted (§6.1 and Figure 4, p. 6). Load was neither varied nor reported | Direct for the number. "without any overload" is not in the paper | Reworded: "in a task that neither varied nor measured load" |
| REV-2 (specified combination): matrix row. Review card: comments "gave no overall accuracy benefit in judging assertions, lengthened responses", and under-specified comments "raised confidence" | `research/hypotheses/REV-2/matrix-specified-combination.md`; `research/hypotheses/nodes/REV.md`, assessment of 2026-11-29 | No difference in accuracy detected (p > 0.1). Estimated times longer with a comment, with one test for the comment condition as a whole (p = 0.022). Confidence higher with under-specified comments than with none (p = 0.005) (§6.2, p. 7) | Direct. "lengthened responses" says more than that one test shows | Reworded: no benefit "was detected", and the estimated times with the one test they have |
| REV-2 (tested AI review aids), a row since 2026-12-12 (#146) that the earlier entries below do not name: matrix row. Review card: the summary of results, the start of the certainty grading and the marks of 2026-12-12. Two tables of `register.md` name "assertion judgment" without naming the source | `research/hypotheses/REV-2/matrix-tested-ai-review-aids.md`; `research/hypotheses/nodes/REV.md`, *Narrowed REV-1 and REV-2*; `research/hypotheses/register.md` | As in the row above. Random allocation is not stated anywhere in the paper. The study is an online survey (§3.1.2, p. 3) | Direct for the results. "lengthened responses" as above. "random assignment is not confirmed from the original": the paper, now read in full, does not state it. "a laboratory judgment" is not the paper's word | The sentence on response times is reworded, and "laboratory" is now "controlled online". The sentence on random assignment stays: it is still true. The marks of 2026-12-12 are a dated account; the marks of this brief are now given per result |
| TST-1: matrix row. Test card: "programmers accepted about half of incorrect LLM-generated postconditions in a controlled single-function task" | `research/hypotheses/TST-1/matrix-main.md`; `research/hypotheses/nodes/TST.md` | 51.0% (§6.1 and Figure 4, p. 6) | Direct | None |
| TST-2: matrix row. Test card: the study bears on oracle independence "only indirectly, through humans checking generated oracles" | `research/hypotheses/TST-2/matrix-main.md`; `research/hypotheses/nodes/TST.md` | The paper calls the assertions test oracles (§2, p. 2) | Synthesis; agrees | None |
| HUM-3, remedy: matrix row. Card: "no overall accuracy benefit of generated comments was detected", and "estimated mean responses were longer" with a comment, with one overall test and none of a pair | `research/hypotheses/HUM-3/matrix-remedy.md`; `research/hypotheses/HUM-3/card.md` | The same (§6.2, p. 7) | Direct, in the form of this brief. "in one laboratory task": it was an online survey. "the material received was produced with AI": true of the assertion and of the comment; the docstring is human-written (§8.2, p. 10), and the paper does not say who wrote the code of the function | Both passages reworded: "in one controlled online task"; and for this source the material received is named as the assertion. A dated entry in the pre-registration record says in what sense its list of neighbours uses "laboratory". The HUM-3 matrices are labelled again in step 4 of #236. (Since that labelling, on 2026-12-28, the row stands in `research/hypotheses/HUM-3/matrix-remedy-prose.md`) |
| Summary: "generated comments no overall benefit"; "under-specified ones less accurate than exact ones" | `evidence/SOURCES.md` | "no overall benefit" (abstract, p. 1); what the test shows is that no difference in accuracy was detected (p > 0.1). Participants were less accurate with under-specified than with exact comments (§6.2, p. 7) | Direct. The first says more than the test shows; the second reads as if the comments were inaccurate | Both reworded; `Last verified` |
| "Poor accuracy on incorrect assertions; comments no overall help." | `evidence/primary/README.md` | 49.0% (§6.1, p. 6); "no overall benefit" (abstract, p. 1) | Direct; the second part says more than the test shows | The second part reworded: "no overall accuracy benefit of comments detected" |
| This brief "records accuracy on incorrect assertions and the null and adverse comment results" | `REFERENCES.md` | p > 0.1 for comments against none; p = 0.037 for under-specified against exact comments (§6.2, p. 7) | Describes this brief | None |

The root `README.md`, the report chapters, the protocols, `TERMINOLOGY_AND_ATTRIBUTION.md`,
`GLOSSARY.md` and `DOCTRINE.md` do not name the source. Of the other briefs, only that of
P-2026-12 names it, in its first section, to say that one review serves both briefs; it uses
none of its findings. `CHANGELOG.md` and the records under `governance/` mention it; they are
records, not uses.
`governance/repository-intelligence/agent-context.json` is generated.
`tests/test_claim_check.py` has the arXiv number in a made-up example.

**Earlier entries, kept as written:**

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`kaufman-assertion-study`); REV-2 `Weakens` / `Weak` (`kaufman-assertion-study`); TST-1 `Cannot distinguish` / `Weak` (`kaufman-assertion-study`); TST-2 `Cannot distinguish` / `Weak` (`kaufman-assertion-study`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had a row there since 2026-12-17, under
  #177). State on 2026-12-28, after every row was labelled again and the remedy
  part was divided (#236): remedy, AI-written prose: `Not informative`
  (`null-imprecise`) / `Weak`. The matrices hold the current labels. The
  register is a non-resetting `Current use` path, so no state or date changes.

**TST-2 on 2026-12-31,** after every row of its matrix was labelled again (#236, step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-tst2-labelling.md)):
`Not informative` (`no-exposure`) / `Weak`. The matrix holds the current label, and what
this brief says elsewhere of TST-2 is history. The register is a non-resetting
`Current use` path.

## Repository integration audit

- **Change of 2026-12-28 (#236, step 4), Flow D.** Source ID and version unchanged:
  P-2026-13, arXiv v1 (9 July 2026), listing read again on 2026-12-28. Read in full: the PDF
  (SHA-256 prefix `9c01c70d7f469fae`). Search on 2026-12-28 (read-only) for
  "P-2026-13", "2607.08885", "Kaufman", "kaufman-assertion-study", fragments of the title,
  "postcondition", "assertion judgment", "under-specified" and "86 programmers" across the
  working tree: the locations above. The claim-to-source trace is the table of 2026-12-28
  under *Repository locations using the source*. Changed with this brief: the registry row,
  and in the same pull request the index line and the passages of the Review and HUM-3 cards
  named there.
  No matrix row, direction, reason, strength or verdict was changed.
  Protocol outcome: **No protocol change**. Integration status: proposed **Verified**,
  `Last verified` 2026-12-28, in the same pull request (see the first section).

The bullets below are history.

- Source ID and exact version: P-2026-13, arXiv v1 (2026-07-09), read 2026-11-29.
- Search on 2026-11-29: ID, "2607.08885", "Kaufman", "Endres", "postcondition",
  title fragments across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  Only the #111 review records mention it.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status on 2026-11-30: proposed **Verified**, Last verified 2026-11-30,
  in the #146 final verification PR; the review confirmed it (see *Earlier state —
  2026-11-30*). Before that, #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

## Independent review

- **Change of 2026-12-28 (#236, step 4).** Primary agent: `claude-opus-5-6` (Claude Opus
  5.6), a clean source-review session. It read this brief and the paper in full, and wrote
  the findings and the strength marks, before it opened a hypothesis card, a matrix or a
  review record. Later edits to those sections added quotations and made wording exact; no
  mark changed. This brief already gave directions and strengths of matrix rows, so the
  session had seen those. A second session on the same model, which prepares the pull request,
  filled in the column *Action* and the sentences on it, and made the corrections after review
  1, among them the marks for experience and LLM use. The independent review of this change is
  on another model, in clean sessions that open the original. Review 1 (head `3418e76`,
  `claude-sonnet-5-6`) returned **Corrections required**, since applied
  ([record](../../governance/reviews/issue-236-2026-12-28-hum3-briefs-review-1-part-a.md)).
  Review 2 (head `13611ec`) and review 3 (head `7c4f8cf`), both on `claude-sonnet-5-6`,
  returned **Corrections required**, each on one material finding, a false statement in the
  implementation record of the change; since applied (records
  [2](../../governance/reviews/issue-236-2026-12-28-hum3-briefs-review-2.md) and
  [3](../../governance/reviews/issue-236-2026-12-28-hum3-briefs-review-3.md)).
  Review 4 (head `f47ec27`, `claude-sonnet-5-6`) returned **Confirmed**
  ([record](../../governance/reviews/issue-236-2026-12-28-hum3-briefs-review.md)). The
  outcome for the state proposed here belongs in the record named in the first section.

*The bullets below are history, kept as written. The two records that they call "not yet
written" have been filed since; see the notes under the two* Earlier state *headings.*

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
