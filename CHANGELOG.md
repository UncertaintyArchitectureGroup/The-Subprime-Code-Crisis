# Changelog

## 2027-01-01 — #236 (step 6): TST-2 goes from `Provisional support` to `Open`; 44 briefs gain results that they had left out

- TST-2 is the hypothesis that independent and automated checks give more assurance for the same total effort. Its evidence matrix was labelled again under the current rules by two models that did not write the earlier rows, from copies of the briefs without the earlier labels, after the maintainer had approved what the hypothesis predicts and how a result is read. The two models agreed on every row. (`Open` means that the evidence does not settle the claim; a P- number names a registered source.)
- The earlier support rested on one study, P-2026-07, in which language models filtered the false alarms of a code analyser at Tencent. It measures false alarms and lost defects and not the effort of people, and 26 of its 28 variants keep fewer real defects than the 90% that the firm expects. What speaks for the filters is on the card too: of the alarms that the eight most precise variants keep, 63–93% are real defects, against 24% before.
- Three sources have a row for the first time. TST-2 is `Open`: of its six sources one, P-2026-33, reports results consistent with it, on a neighbouring measure and also predicted by the choice of low-risk changes (ALT-5); none is against it, one is null and four are not informative.
- Before the labelling, sessions that had seen no label compared the briefs of 44 sources with their originals, for four hypotheses (HUM-3, REQ-1, TST-2 and REV-1). They found 425 results that the briefs did not record, and these are now in the briefs; passages that were wrong or out of date are corrected. Fourteen sentences in which a brief read its source wrongly in our own words are changed, each approved by the maintainer. The 44 sources lose their `Last verified` date and are verified once at the end of #236. REV-1 is labelled next, and then the rows of HUM-3, REQ-1 and COD-1 that rest on changed briefs.
- The entry of 2026-12-31 on the experiment with 54 students describes HUM-3 as "a person takes in and checks output more slowly than AI produces it". In the words of the card, a person can take in and verify output that someone else, or an AI tool, produced only at a limited rate.
- No rule or protocol changes.

## 2026-12-31 — #236 (step 6): the experiment with 54 students gives no direction for COD-1; a rule on what a brief leaves out

- The previous change said that P-2026-14, an experiment with students, points against COD-1, the hypothesis that AI raises coding activity more than it raises correct, accepted useful change. That rested on the number of lines in a whole file, starter code included. The authors' released data, which we had not opened, show that the starter file very probably has 36 lines. On some counts of the code it grew more than the requirements met, on others less. The Code card now says that the comparison is read neither for nor against COD-1.
- The brief of P-2026-14 has every count that was tried, with the limits, and other results and corrections that it had left out. Among them: within the group with the AI agent, a longer file goes with lower comprehension by the point estimate, and the difference is not statistically detected.
- A rule is added to `governance/hypothesis-evaluation.md`, approved by the maintainer: before an evidence matrix is labelled, someone who has not seen its labels looks in the original of every source for results that our brief does not record, whichever way they point. A figure that we calculate from released data goes into the brief and decides no row. The same look will be made once for the sources of two hypotheses that were labelled before the rule: HUM-3 (a person takes in and checks output more slowly than AI produces it) and REQ-1 (fast drafting carries unresolved intent or mistaken assumptions into the code and the tests).
- Two models labelled the two rows of P-2026-14 in COD-1 and HUM-3 again, twice, and gave them the same direction as before. The strength of the COD-1 row goes from `Moderate` to `Weak` (the lowest of the three levels), because the row now rests on the first task, whose result is reported without an interval. No verdict changes: both parts of COD-1 stay `Open`, which means that the evidence does not settle them.
- P-2026-14 is proposed as `Verified` with the date 2026-12-31, with a trace of where it is used. No protocol change.

## 2026-12-31 — #236 (step 6): eight briefs corrected from their originals; the Code card names a result against COD-1 that is not counted

- The independent reviews of the COD-1 labelling had opened seven originals and listed where our briefs say less than the source or say it wrongly. Each point was checked against the original and corrected: P-2025-11, P-2026-03, P-2025-10, P-2026-01, P-2026-10, P-2023-03 and P-2026-15. The brief of an eighth source, P-2026-14, now has the group means of its main figure. No verdict, label or strength changes.
- In P-2026-14, an experiment with students, the accuracy of the finished task grew more, with an AI agent compared with a chatbot, than the number of lines (0.95 against 0.55, and about 1.5 times as many lines in a file that also holds starter code). That points against COD-1, the hypothesis that AI raises coding activity more than it raises correct, accepted useful change. It is not counted, because a language model scored the task and no reviewer decided whether to accept the result, and because both groups used AI. Two models labelled two of its rows again (in COD-1 and HUM-3) and changed nothing. Three questions, whether such a score counts as accepted change, whether an agent is more AI use than a chatbot and whether the lines of a whole file measure the coding activity, go to the maintainer with the other gaps in the rules.
- In P-2026-01 the gap between pull requests and releases also appears for Docker, a tool without AI that the study uses as a check. The card says that such a gap can therefore appear without AI. The study's authors find no attenuation in the two tools of this kind and say that Docker itself likely raises productivity.
- In P-2025-10 (DORA 2025) the uncertainty range of the higher delivery throughput includes zero, that is, no difference, although the text of the report says that throughput is higher. The brief, the registry and the card say so.
- The eight sources are proposed as `Verified` with the date 2026-12-31, each with a trace of where it is used. No protocol change.

## 2026-12-31 — #236 (step 6): COD-1 labelled again; both of its verdicts go from `Provisional support` to `Open`

- COD-1 is the hypothesis that AI raises coding activity more than it raises correct, accepted useful change; its narrowed part compares activity with releases and resolved issues and claims no cause. All rows of both evidence matrices were labelled again under the current rules by two models that did not write them, from copies of the briefs without the earlier labels, after the maintainer had approved what the hypothesis predicts and how a result is read. The two models agreed on the direction of every row. (`Open` means that the evidence does not settle the claim; `Weak` is the lowest strength a result can have; a P- number names a registered source.)
- The gap itself is still reported. In P-2026-01 and P-2026-04 activity grew more than releases or resolved issues. Under the present rules that is not support, because two other explanations predict the same gap and neither source removes them: changed scope, experiments or counting (ALT-3), and who adopts and when (ALT-5). No registered source measures correct, accepted useful change.
- First part, `Open`: of 19 sources 1 reports results consistent with it, on a neighbouring measure and also predicted by ALT-3 and ALT-5; 1 is against it (P-2026-12, `Weak`), none is null and 17 are not informative. Narrowed part, `Open`: of 5 sources 2 report results consistent with it, both also predicted by ALT-3 and ALT-5; none is against it, none is null and 3 are not informative. P-2024-07, whose brief had a judgment for COD-1, now has a row.
- Two briefs had left out a result of their source, and both now have it. In P-2026-04 merged pull requests rose almost as much as opened ones after the adoption of AI assistants (+19.4% against +20.9%), which goes against COD-1; after the adoption of agents they rose less. In P-2025-01 the amount of code rose by 47% with AI allowed, not statistically significant. Both sources are proposed as `Verified` with the date 2026-12-31.
- The summary table, the gap map and the system model no longer cite COD-1 as a supported hypothesis; the link from Code to the review queue is marked as inferred. H0-A and H0-B (two broader hypotheses: that gains in coding exceed gains elsewhere in delivery, and that other limits hold useful results back) rest partly on the same studies and were not assessed again; each card says so. No rule changes.

## 2026-12-30 — #236: HUM-3 labelled again under the rules on the exposure; two results no longer count for it

- HUM-3 is the hypothesis that people take in new content more slowly than AI-assisted work produces it. The 49 rows of its premise, its mechanism and its two remedy parts with sources were labelled again under the rules approved on 2026-12-29, by two models that did not write them, from copies of the briefs without the earlier labels. So was one row of REQ-1, P-2025-16. The models agreed on the direction of all 50. No verdict changes: every part of HUM-3 stays `Open`, and so does REQ-1. (`Open` means that the evidence does not settle the claim; the exposure is the cause that a hypothesis names; a P- number names a registered source.)
- Two rows that were consistent with HUM-3 no longer count. P-2026-35 (premise) compares early with late reviews of the same reviewers, and all of them are reviews of pull requests by AI agents, so the two do not differ in the use of AI upstream. P-2026-12 (mechanism) has pull requests per reviewer and not the checking time available to a reviewer, which the exposure also needs. Two raters gave both rows the strength `Weak`, as before.
- The premise is `Open`: of 13 sources, 3 report results consistent with it, each on a neighbouring measure and also predicted by two rivals (ALT-3, changed task mix or counting; ALT-5, selection or a concurrent change); 2 are against it, none is null and 8 are not informative. The mechanism is `Open`: none of its 23 sources records the checking time available to the person who receives the work, so they can neither support nor weaken it. The remedy parts keep their labels.
- The card lists every result that goes against HUM-3 in a source that does not measure the exposure, and says how many subgroups were examined where a row rests on one. The requirements card says what each source of REQ-1 whose row is set aside for lack of the exposure lacks. The gap maps name what a new source has to measure.
- No rule, source state or finding of a brief changes.

## 2026-12-29 — #236: when a source measures the cause a hypothesis names

- Two rules are added to `governance/hypothesis-evaluation.md`, approved by the maintainer. They answer the questions on the method that the labelling of HUM-3 and the trial on REQ-1 had raised. (The exposure is the cause that a hypothesis names; a P- number names a registered source.)
- *An exposure with several elements.* Before an evidence matrix is labelled, the pre-registration record lists the elements of the exposure, and the maintainer approves the list. A result counts for or against the hypothesis only where the source measures every element that the list needs. The card names what is missing.
- *The conditions compared.* A difference between two groups or periods gives a direction only where they differ in the exposure. A result read against a threshold, a reference on the same items or a level that the source requires needs the exposure only in what is evaluated. A dated entry of the pre-registration record that the maintainer approves before the matrix is labelled may say how a difference between conditions is read where the source's measure shows both alike in the exposure or is reported for neither; a new entry of this kind treats a difference for and against the hypothesis the same way. The comparison rule for AI-written prose in the HUM-3 record stays in force. Neither of the two new rules applies to an occurrence matrix.
- Where the direction or the code of a row rests on a subgroup result, the card gives the number of subgroups examined and whether the source corrected for it, or says that the brief does not record this.
- The rules also set aside results against a hypothesis, so one whose exposure no source measures whole stays `Open` and cannot be weakened by the registered sources. In REQ-1 three such results do not count (P-2025-15, P-2023-04, P-2026-22).
- The lists for HUM-3 and REQ-1 are entered in their records. No row, label, strength, verdict, brief or source state changes here. Four HUM-3 matrices and one row of REQ-1 are labelled again in the next change; the occurrence matrix of HUM-3 and the other ten rows of REQ-1 are not, because the maintainer agreed that no label can change there.

## 2026-12-29 — #236 (step 5): REQ-1 labelled again; its verdict goes from `Provisional support` to `Open`

- REQ-1 is the hypothesis that quickly drafted requirements carry unresolved assumptions into code and tests and so raise rework. All eleven rows of its evidence matrix were labelled again under the current rules by two models that did not write them, from copies of the briefs without the earlier labels. This was the trial of the method on a further matrix; a draft of the rules had discussed the row P-2026-19 and expected it to fall, and the labellers were not given that. (`Open` means that the evidence does not settle the claim; a P- number names a registered source.)
- Both models gave every row the same label, `Not informative`. No row supports REQ-1 and none is against it. The registered sources do not test the hypothesis; this does not say that quickly drafted requirements do no harm.
- The verdict had rested on one row, P-2026-19, an experiment in which code written without a written specification failed more hidden tests. Its participants wrote the specifications themselves, and its brief does not report that any was drafted with AI. The present rules ask whether a source measures the exposure that the hypothesis names, and the earlier ones did not. What the experiment observed stands. Two raters gave the row the strength `Weak`, as before.
- The requirements card lists the results that go against the prediction in sources without the exposure. The summary table of the requirements, intent and design hypotheses and the system model say `Open`, the gap map shows all eleven rows as `Not informative`, and REQ-1 now has no test from public evidence.
- The labelling record puts one more question on the method to the maintainer: how many parts of an exposure a source must measure. No rule, source state or finding of a brief changes.

## 2026-12-28 — #236 (step 4): HUM-3 labelled again, its remedy part divided into six

- HUM-3 is the hypothesis that people take in new content more slowly than AI-assisted work produces it. All 62 rows of its evidence matrices were labelled again under the current rules by two models that did not write them, from copies of the briefs without the earlier labels. The models agreed on the direction of 59 rows. No verdict changes: every part of the card stays `Open`. (`Open` means that the evidence does not settle the claim; `Weak`, below, is the lowest strength a result can have; a P- number names a registered source.)
- The remedy part, which had held five different remedies, is now six parts, as the maintainer approved on 2026-12-27. Two have evidence: AI tools for the person who receives the work, and AI-written explanations that cannot be checked against the work, for which the card predicts no benefit. Of the 10 rows on AI tools, a part that stays `Open`, 1 is consistent with it, on a neighbouring measure and also predicted by the rival that the remedy costs more than it gives (ALT-6b); 7 are against it, 1 found no clear difference and 1 is not informative. Of the 3 rows on explanations, also `Open`, none is consistent with the part, 2 are against it, 1 found no clear difference and none is not informative in another way. The other four have no registered source.
- Eight rows have another label or reason. Four now read against a part or are consistent with one where they had said nothing: P-2026-34 (premise), P-2026-12 and P-2026-31 (AI tools) read against, and P-2026-12 (mechanism) is consistent with the part but also predicted by three rival explanations (ALT-1, ALT-5 and REV-1). P-2026-13 no longer reads against. The study is the same, but in the divided remedy part a cost or a lack of gain from AI-written prose gives no direction, and no gain in accuracy was detected (no estimate is reported). P-2026-04 (premise) moves to mixed results on one labeller's reading, which the independent reviewer confirmed. Two rows change only their reason.
- All eleven rows that read against a part are `Weak`. Two raters rated sixteen rows for strength without seeing the labels or each other's ratings, and gave `Weak` to each.
- Beside the verdict on pull requests per reviewer the card now says how the use of AI was measured in that study, as the rule approved on 2026-12-28 asks. The gap map has a row for each remedy part. The system model lists what this change may have made out of date.
- The labelling record puts five questions on the method to the maintainer. No rule, source state or finding of a brief changes.

## 2026-12-28 — #236: four repairs of the rule wording before HUM-3 is labelled again

- Four passages of `governance/hypothesis-evaluation.md` that two careful readers could read differently are reworded, each approved by the maintainer. Three stem from the independent review of the five rule fixes of 2026-12-27, the fourth from the automated review of the same change.
- *Occurrence parts*, rule 6. How the indicator of AI use was measured does not lower the strength of an occurrence row. Where the row is not `Not informative`, the card is to state beside the verdict each limit on that measurement that the brief records; the HUM-3 card does so when its matrix is labelled again.
- *Occurrence parts*, rule 7. Where several rows share the highest start of certainty that any row that counts has, the row from which certainty starts is the strongest of them. The words "measured equally well", which could be read in two ways, are gone.
- *Measurement by result*. The strength raters are told which result a row relies on, without its direction or value; the labellers are not told, apart from fields of the pre-registration record that the task text quotes or names. Where a brief gives one mark for results that are measured differently, that mark is taken as it stands. Where the brief itself says that a result needs a stricter mark, or leaves it open, and gives none, the item counts as `Major concern`.
- *Occurrence parts*, rule 5. A new sentence says when the indicator of AI use is shown to have risen: the source reports it higher at the end of the period than at its start, does not call the rise undetected, no difference or negligible, and, where it tests the rise or gives an interval for it, detects it. Weak measurement of the indicator is not by itself a reason for `no-exposure`.
- The pre-registration record of the HUM-3 occurrence part has a dated entry on these texts. No matrix row, label, strength, verdict, brief or source state changes; HUM-3 is labelled again in full in a later change.

## 2026-12-28 — #236 (step 7): five small points of the validator

- A derived matrix with a `Weakens` or `Contradicts` row of strength `Moderate` or `Strong` and `certainty: Not assessed` is now reported (`derived-verdict-mismatch`). The rule is not new; the validator did not check it for a matrix without a `Supports` row. No matrix of the repository has this form.
- The search for causal wording about an occurrence part no longer passes a phrase with doubled white space before a mark that is dropped, and the check that reads whether a pre-registration record was written after its results counts a tab in columns.
- No rule text, matrix, row, verdict, brief or source state changes.

## 2026-12-28 — #236 (step 4): two briefs and both pre-registration records completed before HUM-3 is labelled again

- P-2026-12 (a software firm that asked its developers to double their output with AI). The brief now gives a measurement mark for each named result, as the rule approved on 2026-12-27 asks. The mark is `Major concern` for the load per reviewer (2.0×), which had been left open, and for the growth of the reviewer pool (1.5×); for review lead, pickup and average review time, each taken alone; for average review comments; for the series of AI-labelled pull requests read as the share of the one label `created-by-ai`; and for merge rate, revert rate and follow-up fixes read as measures of quality. The other results keep `Minor concern` for measurement. Every result that the brief reports now has a class and a mark in the other items too. Some of those marks become `Major concern`: precision, for values that the paper prints without any measure of uncertainty, and confounding, for the terms that hold every shift after the firm's target was set and for one estimate that leaves out the developers who never adopted AI. No strength in the register changes.
- The same brief records four passages of the paper that it had left out. One of them gives a figure that, by the HUM-3 card, the brief did not have, for reviews of every kind taken together: after a developer's own first use of an AI tool they rise, by about 0.66 on a logarithmic scale nine months or more later (read off the inset of Figure 7). It covers only developers who adopted AI and does not compare the two periods of the HUM-3 occurrence part. The card and that part's record now say so.
- One sentence of the same brief is corrected. In the authors' code, pull requests flagged as generated are left out not only of the analysis by type, as the code's own description says, but also of the check on title style and of the follow-up fixes.
- P-2026-13 (an experiment in which programmers judged AI-written assertions, with and without a comment). The brief had been written from a web extraction and is now completed from the original, by a session that did not write the rows of HUM-3. It says what each comment condition was and gives every result by condition. The paper does not report the accuracy with incorrect comments, or with exact or over-specified ones. It gives the accuracy with no comment (62.7%) and with under-specified comments (54.3%), with no test between the two. Strength marks are given for each named result. Sentences that said more than the paper shows are corrected: among them, that every comment condition "lengthened responses" (there is one test for the comment conditions together and none for a pair) and that the errors arose "even without overload" (load was neither varied nor reported). The registry summary, the line in the primary index, four passages of the Review card and two of the HUM-3 card follow.
- The pre-registration record of the HUM-3 causal parts has the entry that divides the remedy part into six parts, as the maintainer approved it on 2026-12-27. Two of the parts have rows; the other four have none and stay `Open`. Two more entries say what "laboratory" means in the record's list of neighbouring measures, and that the record names no size, threshold or level of the kinds the rules can use.
- The pre-registration record of the HUM-3 occurrence part now names a size of the change, one tenth, which the rules ask for before a row is labelled. It is named with the results known, so it can count only against the proposition; the maintainer approved it on the same day, before any row is labelled again. Three statements that rested on the earlier brief of P-2026-12 are corrected, and the record says which of its definitions give way to version 3 of the rules.
- No matrix row, direction, reason, strength or verdict changes. The HUM-3 matrices are labelled again in full in a later change.
- Both sources follow Flow D. They stay `Reviewed brief`, and `Verified` is proposed again with `Last verified` 2026-12-28 in the same pull request.

## 2026-12-28 — #242, Phase A: a role that reads the evidence as one delivery system, and the architecture document

- New agent role `system-analyst` (`.claude/agents/`). It reads every merged matrix, card and gap map together and maintains the register's system model: where work accumulates, whether there is a stable constraint, which loops close, who notices an imbalance and after what delay, and what is not known. It cannot change a verdict, certainty, strength or matrix row.
- New skill `control-loop` (control theory in words: goal, sensor, controller, actuator, delay, saturation). `constraint-first` now asks first whether a stable constraint exists, on what evidence and whether it is a resource or a policy; `systems-thinking` now covers delays and accepts "no closed loop" as a result. All are adapted from MIT-licensed skills pinned to a commit.
- `research/workflow.yaml` has a step `system-synthesis` under `whole_system`, outside the stages of a hypothesis, with the events that start a first, full, final or partial pass and those that do not.
- `governance/hypothesis-evaluation.md`, *System links*: the `system-analyst` updates the system model, where before each cluster did. A change that adds or re-labels a matrix, or moves a verdict the model names, keeps the verdict names current and lists what it may have made stale. The whole-thesis verdict is written after the pass that follows the C4 matrices, once that list is empty.
- `governance/templates.md`: the link table of the system model also records the sign, what accumulates, the delay, and the brief and location; a line lists the gaps. The register's own table changes in the first pass.
- `.claude/README.md` is now named as the architecture document of the agents. It describes the `system-analyst` and the `review-preparer`: purpose, skills with the reasons, when each is called, what it returns, and how the orchestration runs. Two outdated statements on E5 and E7 are corrected.
- No verdict, matrix row, system-model link or source state changes. No pass has been run yet.

## 2026-12-28 — #246: a role that prepares each request for the maintainer's approval

- New agent role `review-preparer` (`.claude/agents/`) with a new skill, `approval-request`. Every time something is shown to the maintainer to approve, choose, merge or review, the role writes the request: what needs approval, why it needs the maintainer, the context, the effect of each option on the study's results and on its artifacts, the options with a recommendation, and what a second model has and has not read. For a merge it returns `Not ready` while the last review is not `Confirmed` for the current head. When another final text has not been read by a second model, the request says so at the top.
- `research/workflow.yaml` names the role under `before_maintainer`, a step that any stage runs and that is not a stage of a hypothesis. The pull request template asks for the link to the request. `decision-digest` still lists what waits and now links the prepared requests. `CLAUDE.md` tells every session to use the role.
- `AGENTS.md` (*Agent roles and harness*) gains one sentence, approved by the maintainer on 2026-12-28: before an agent session shows the maintainer something to approve, choose, merge or review, the role prepares the request, and a session that cannot run it follows the skill and says so. No playbook, gate, source state, verdict or matrix row changes.

## 2026-12-27 — #236: five small rule fixes before HUM-3 is labelled again, and a script for the labellers' copies

- Five points of the labelling and rating rules (`governance/hypothesis-evaluation.md`), each approved by the maintainer. None changes a label, a mark, a strength or a verdict that stands today.
- An occurrence row whose only results are on a named neighbour from settings the label does not name takes `outside-population` where `mixed-results` or `null-imprecise` would also fit, so that such a result is not counted as a null result on the proposition. Where a source also has results from a setting the label names, those alone give the row its direction and code.
- The certainty of an occurrence part now has a start when no row reads `Supports`: it starts from the best row that counts under E1, which can be a `Weakens` or `Contradicts` row of strength `Moderate` or `Strong`. A new sentence says which row decides whether `imprecision` is named when several are measured equally well.
- Between a change of these rules and the next labelling, a re-labelled matrix keeps its labels and strengths, and its card and its pre-registration record need not yet meet the changed rules. The rules on certainty, on the derived verdict and on wording, and the validator, apply at once. A change made in that time that would move the matrix toward support, or that takes a row out of `Weakens` or `Contradicts`, labels the whole matrix again in the same change.
- Measurement marks by result. Where a source's results are measured differently, the brief gives a mark for each named result, and a matrix row takes the mark of the result it relies on. The session that calls the raters names that result for each row before they start. A mark that a brief leaves open is given in the brief by the change that adds or changes the row; the row is not left out and its rating is not put off.
- An occurrence row takes the marks of the result on the measure. How the indicator of AI use was measured is read under `no-exposure` and is not counted as a concern.
- New tool: `tools/labelling_copies.py` makes the copies of briefs and of a pre-registration record that the labellers of a re-labelled matrix read. It removes the sections and passages of a filed list, refuses one that reaches into a field of the record, and writes nothing while a direction value, a reason code, a strength word, or a cell under a column headed `Direction`, `Reason`, `Strength`, `Verdict`, `Certainty` or `Judgment` is left that the list does not account for (a label inside a field of the record is left and reported). Where the text of a pre-registration record does not plainly show where a field begins or ends, the tool names the line and stops without a copy. It lists the words of direction that are left in running text and does not check them. `.claude/README.md` and `research/workflow.yaml` point to it.
- The templates and the `strength-rater` role file follow the rules: one line and two pointers.
- No matrix, row, verdict, brief or source state changes. HUM-3 is the only re-labelled card; its matrices are labelled again in full in a later change.

## 2026-12-27 — #236 (step 2): the authors' code for P-2026-12 read, and two sentences of the brief corrected

- The statistical code that the authors of P-2026-12 link (`github.com/CMUSTRUDEL/2x-mandate`) was read in full. Nothing was run, and the code comes without data. The brief gains a section on it, *The statistical code linked by the authors*, with a locator for each statement.
- One sentence of the brief was wrong and is corrected in the brief: the pull-request volume in the review-load series (3.1×) is the company's, not that of the estimation sample. The review-coverage shares (89% to 68% and the others) are those of the estimation sample. The registry summary now names both frames, and so does one sentence of the REV card. A second sentence said that no rule for counting reviewers was found in the paper beyond the words "developers acting as reviewers"; it left out the paper's sentence on which review events are treated as automated, which the brief now quotes.
- On the load per reviewer the code holds two computations of the reviewer pool, which differ, and no counts. Only a check file that the authors removed sets the printed 3.1×, 1.5× and 2.0× beside the names of one of them, which is also the one that fits the paper's rule for automated review events (the paper does not say that the pool was counted by that rule), and on another row that file does not fit the code. In each computation the same statements count every month, using flags for automated accounts that the code takes as given. No number of reviewers is published for any month.
- Also recorded: by the code, the series of Figure 2 (about 90% of pull requests AI-labelled at the end of the window) counts any AI-attribution label, on the estimation sample, so the paper's about 90% cannot be confirmed as the share with the `created-by-ai` label, as its text uses it; the comment outcome of Table I includes automated comments; Figure 11 is computed apart from Table VI; and what the code shows about three discrepancies inside the paper. The brief now quotes the caption of Figure 2.
- No matrix row, direction, reason, strength, checklist mark or verdict changes. The HUM-3 card and the gap map say what was read. The row of P-2026-12 in the HUM-3 occurrence part keeps its label, consistent with the proposition and blocked by `denominator-undefined`, `definition-change`, `sample-change` and `selective-reporting`, until the four HUM-3 matrices are labelled again in full (step 4 of #236).
- P-2026-12 follows Flow D. It stays `Reviewed brief`, and `Verified` is proposed again with `Last verified` 2026-12-27 in the same pull request.

## 2026-12-27 — #236: version 3 of the labelling rules, written from the HUM-3 pilot

- The rules for labelling a matrix row (`governance/hypothesis-evaluation.md`, *Consistent and Not informative* and *Occurrence parts*) now decide the cases on which the HUM-3 pilot found them silent or saying two things. A `Not informative` row gets one of six reason codes, in a fixed order when more than one fits; the sixth, `outside-population`, is new. The text says how to read a level reported with nothing to compare it with, a source whose results point both ways, pooled and subgroup results, a result that the source's own test does not detect, and a size, threshold or level that a record names after the results are known: such a value counts only where it makes the reading less favourable to the hypothesis.
- A re-labelling covers every row of a matrix, including rows that already read `Supports`, `Weakens` or `Contradicts`. The labellers work from copies of the briefs and the pre-registration record from which earlier labels are removed by script, and the task text quotes the record word for word or names the field to quote. After a change to these rules every re-labelled matrix is labelled again, unless the maintainer agrees that no label can change. `AGENTS.md` gains one sentence, so that a labeller reads those copies in place of the briefs.
- Occurrence parts. The label names every setting in which a source reports the direct measure while the indicator of AI use rose, whatever the result. The record names the size of the change before any row is labelled. A measurement rival blocks a row that reports the stated change unless the brief records evidence that removes it, and the text says what removes each of the four. A result of no change, a named neighbour and the codes `no-exposure` and `outside-population` each have one reading. An undefined measure or denominator no longer sets a start of certainty (rule 7): rule 5 blocks a row that reports the stated change, and rule 6 still rates such a row `Weak`. A verdict override does not give an occurrence part `Supported within scope` (rule 8). The wording list gains "causes", "owing to" and "attributable to" (rule 9).
- Validator and tools: `outside-population` is an allowed code; the three words are checked; an occurrence part whose record file says that its results were already seen must write `record: retrospective`, and a record that the line names must be readable inside the repository; `tools/rating_compare.py --direction` reports a reason that is not a known code. Templates and the `strength-rater` role file follow the rules.
- Adoption changes no matrix, row, verdict or source state. HUM-3 is the only re-labelled card; it keeps the labels merged under version 2 until its four matrices are labelled again in full, which is a later change.

## 2026-12-26 — #236: an occurrence part for HUM-3, and the briefs aligned with the re-labelled matrices (pilot)

- HUM-3 gains an occurrence part: pull requests per available reviewer in one firm, April 2026 against January–April 2025, with the share of pull requests carrying the firm's AI label rising there over the same period. It grades a description and claims no cause. The part is `Open`, and the card's three causal parts (premise, mechanism and remedy) stay `Open`. Of 13 sources, 1 reports a result consistent with the proposition (P-2026-12, the source of the measure), and that row is blocked by `denominator-undefined`, `definition-change`, `sample-change` and `selective-reporting` (both labellers named the first, one named all four, and independent review 1 resolved the row as blocked by all four); none is against it, none is null and 12 are not informative (9 have no count per reviewer and no named neighbour of it; 3 report a named neighbour in a setting where the record's indicator of AI use is not measured). Every row is `Weak`.
- How it was run: the pre-registration record is retrospective and was committed before any row was labelled or rated. Two models that did not write the rows labelled all 13 rows separately and gave every row the same direction; two rated strength and gave every row `Weak`. All four reports are filed in full (`governance/reviews/issue-236-2026-12-26-hum3-occurrence-labelling.md`, `issue-236-2026-12-26-hum3-occurrence-strength-rating.md`), with the limits of the blinding. The labellers differed on one cell, the `Reason` of the P-2026-12 row, and independent review 1 resolved it as the longer list of four codes.
- What this half of the pilot found about the method: the labelling is reproducible, and the part is `Open` (the three causal parts are `Open` too) because the row of the one source with the measure is blocked, on both labellers' reading by its undefined count of available reviewers. The rules treat an undefined denominator in two ways (it blocks a row under rule 5 of *Occurrence parts*, and it lowers strength and the start of certainty under rules 6 and 7); they do not say whether a measurement rival blocks without a specific ground; a retrospective occurrence part cannot go above `Provisional support`, and a maintainer's verdict override does not lift this (rule 8 as the validator applies it); and `no-exposure` has no meaning of its own in an occurrence part. Five questions are put to the maintainer and not decided here.
- The briefs of the 29 sources with a row in a HUM-3 matrix now give, where they list the repository's uses of the source, the direction, reason and strength of each of those rows on 2026-12-26, and say that the matrices hold the current labels (a review comment on PR #240, checked and found correct). The judgments that a brief made at intake stay as written, with their dates; the brief of P-2026-12 gains a dated note under its table of judgments for this card. No finding, quotation, number, locator, interpretation or source state changes, and no original was read for it.
- The register gains a summary table under "Occurrence, not cause" and a paragraph in the HUM-3 gap map. Two wording points of the third review of the first half are applied (the P-2026-07 sentence in the card, and the validator bullet of the entry below), and its two points on the merged record of the first half are stated in the new labelling record.

## 2026-12-26 — #236: HUM-3 matrices re-labelled under the new method (pilot)

- The three HUM-3 matrices now have a `Reason` column and use `Consistent` and `Not informative` in place of `Cannot distinguish`, with a coherence line of counts under each. Two models that did not write the rows labelled all 49 rows separately. The remedy rows were labelled twice, because the author's first task text narrowed the exposure; the second round is the one used. Over the labellings used, the two gave the same direction to 42 of 49 rows (premise 11 of 13, mechanism 23 of 23, remedy 8 of 13). Every table and comparison is in `governance/reviews/issue-236-2026-12-26-hum3-relabelling.md`.
- All three parts stay `Open`, and no matrix has a `Supports` row. Premise: 5 rows consistent with it (each on a neighbouring measure and also predicted by ALT-3 and ALT-5), 1 against, none null, 7 not informative. Mechanism: all 23 not informative, because no source measures volume per receiver against the checking time available. Remedy: 1 consistent (on a neighbouring measure and also predicted by ALT-6b), 8 against, 1 null, 3 not informative. Five of the eight rows against the remedy rest on one labeller's reading; the contrary label stands for each until the independent reviewer or the maintainer resolves it. Independent review 1 resolved the two premise disagreements (P-2026-32 `Weakens`, P-2026-35 `Consistent`) and confirmed the four mechanism reason codes.
- Nine rows now count against a part: P-2026-32 for the premise and P-2026-13, P-2024-03, P-2026-08, P-2026-17, P-2026-07, P-2026-39, P-2026-42 and P-2026-40 for the remedy. All nine are `Weak` after a double strength rating (`governance/reviews/issue-236-2026-12-26-hum3-relabelling-strength-rating.md`), so no verdict and no assessment line changes.
- What the pilot found about the method: the premise can be labelled with good agreement; the mechanism as pre-registered cannot be tested with registered sources; the remedy part holds five remedies and two predictions and was not labelled reproducibly (8 of 13); the rule text leaves six points open; a paraphrase in a labelling task changed the result. Seven questions are put to the maintainer and not decided here, among them whether to split the remedy part, whether a result from outside the hypothesis's population should count, and the five remedy rows on which the labellers differed.
- Validator: a system-model link that names a hypothesis whose only matrices are occurrence parts is rejected in any citation form; a `Consistent` row cannot be blocked by a sub-hypothesis of its own hypothesis, nor by the base ID of a matrix labelled with a suffixed ID, while in the matrix of a suffixed part a sibling sub-hypothesis remains a rival; the wording check reads blockquotes.

## 2026-12-26 — #236: method — consistent evidence made visible, occurrence graded apart from cause

- An evidence matrix can be re-labelled: `Cannot distinguish` is replaced by `Consistent` (the result is what the hypothesis predicts, but a named rival predicts it too, or the measure is a neighbour) or `Not informative` (with a reason code), in a new `Reason` column. Both count for nothing in a verdict. A coherence line under the matrix counts supporting, consistent, contrary, null and uninformative rows and the reasons that block the consistent ones.
- A card can carry an occurrence part: a graded statement that a measure changed in named settings over a period in which AI use rose there, with no claim about cause. It passes no gate that asks for a hypothesis verdict (edition criterion in `AGENTS.md`, evidence-backed interventions, system-model links) and is listed in a separate table headed "Occurrence, not cause".
- Adopting the rules changes no matrix, row or verdict. HUM-3 is the pilot.

## 2026-12-26 — #177: HUM-3 premise lowered to `Open` after an outside check

- A reviewer outside the Claude family (the answer names GPT-6; run by the maintainer) answered five claims about the HUM-3 premise verdict with reasons and disagreed with three: the count behind the verdict is pull requests per available reviewer, includes pull requests that no human reviewed, and so does not show that people took in more content. The maintainer decided to follow the check.
- The He et al. row (P-2026-12) of the premise matrix goes from `Supports` to `Cannot distinguish` (strength `Weak` unchanged), and the premise goes from `Provisional support` at `Very low` certainty to `Open`. All three parts of HUM-3 are now `Open`. The observed figures stay in the card. No other hypothesis changes.

## 2026-12-26 — #177: model-diversity check of the HUM-3 premise

- The repository's Codex review, a model outside the Claude family, was asked about the HUM-3 premise verdict (`Provisional support`, `Very low` certainty) and its matrix. It answered that it found no "major issues" and gave no reasons. No row or verdict changes.

## 2026-12-25 — #177: final verification of P-2026-12

- P-2026-12 (He et al.), re-read from arXiv v4, moves to `Reviewed brief` and the proposed `Verified` / 2026-12-25. No finding, row, strength or verdict changes.

## 2026-12-25 — #177: P-2026-12 re-read from arXiv v4

- The brief of P-2026-12 (He et al.) is rewritten from arXiv v4 (1 December 2026), with v3 kept as history; the registry row, the index line and the `REFERENCES.md` entry now cite v4. The data, the review-load findings and the quality proxies are the same in both versions. In v4 the authors no longer report, in their main analysis, a gain growing to 2× at nine months and say the effect of AI on the company lies between about 1.5× and 2.09× and cannot be placed within that range.
- Three HUM-3 card sentences are updated. No row, strength or verdict changes in any hypothesis. The source stays `Needs re-review` / `Needs re-verification` / — until its separate final verification.

## 2026-12-25 — #177: corrections after the final review; P-2026-12 reset

- P-2026-12 (He et al.) is reset to `Needs re-review` / `Needs re-verification` / —: arXiv v4 of 1 December 2026 supersedes the v3 that the brief and every use describe. The Flow C re-review is still to do. The HUM-3 premise's only `Supports` row rests on this source.
- The HUM-3 card is corrected in eight places after the final review of #177 (three cells of the handoff table, the premise paragraph, the self-check sentence, two remedy sentences, *Next*). No row, strength or verdict changes.

## 2026-12-25 — #177: two HUM-3 matrix rows for P-2026-40

- After its final verification, P-2026-40 (Grandel et al.) enters the HUM-3 mechanism and remedy matrices, each row `Cannot distinguish` and `Weak` (blind double rating, both raters agreed). The matrices now have 13, 23 and 13 rows.
- No verdict changes: the premise stays `Provisional support` at `Very low` certainty; the mechanism and the remedy stay `Open`.

## 2026-12-25 — #177: final verification of P-2026-40

- P-2026-40 (Grandel et al., journal version) moves from `Needs re-review` / `Needs re-verification` to `Reviewed brief` and `Verified`, dated 2026-12-25, after its re-review against the journal version. With this, all twelve sources registered by the HUM-3 intake are `Verified`. The HUM-3 card's two status statements about P-2026-40 are updated.
- No finding, matrix row or verdict changes. Whether the source becomes a row of the HUM-3 remedy matrix is a later step.

## 2026-12-25 — #177: P-2026-40 re-read from its journal version (Flow C)

- P-2026-40 (Grandel et al.) is now cited by its journal version (ACM Transactions on Software Engineering and Methodology 35(3), Article 82, 13 February 2026), read from a copy the maintainer supplied; the arXiv preprint of 2024 is kept as the earlier version.
- The results differ from the preprint: 54 participants in two trials where the preprint had 30, a plain ChatGPT arm in the second trial, and differences now reported for code writing (85.9% against 67.2%, p < 0.001) and debugging (82.8% against 75.8%, p = 0.041) where the preprint detected none. For students alone no difference is detected in either, and none is detected in time.
- Because the cited version changed, the source's states are reset to `Needs re-review` and `Needs re-verification`. It is cited in no matrix and no verdict changes.
## 2026-12-25 — #177: HUM-3 card wording after the check against the originals

- Nine statements in the HUM-3 card (one each about P-2025-03, P-2026-11, P-2026-31, P-2026-33, P-2026-34, P-2026-35, P-2026-37 and P-2026-42, and one sentence about three experiments) are worded more exactly, following the non-material points of the review that checked the new rows against the originals. No row, strength or verdict changes.
- The card's handoff table no longer says the C2 candidates are not yet taken in: no measure of volume per receiver has been identified at the requirements handoff, P-2026-17 is named as a registered experiment with an AI tool for the receiver there, and the other C2 sources have not been screened systematically for such a measure.
- The per-node lines of HUM-3 were posted in the cluster issues #147, #148 and #149.

## 2026-12-25 — #177: HUM-3 matrices updated after the search and intake

- The three HUM-3 evidence matrices gain 29 rows from 15 `Verified` sources (the eleven sources of the #177 search and four earlier ones); every new row is `Cannot distinguish`, so no verdict changes: the premise stays `Provisional support` at `Very low` certainty and the mechanism and remedy stay `Open`.
- Strength was rated blind by two models, which agreed on all 29 rows (26 `Weak`, three `Moderate`).
- The E3 cap now names two more decided cases, P-2026-33 and P-2026-42 (studies by Meta staff of Meta's internal tools; maintainer decision of 2026-12-25).
- P-2026-40 is not a row; it is not `Verified`.

## 2026-12-25 — #177: final verification of the HUM-3 intake sources

- Eleven of the twelve sources registered by the HUM-3 intake (P-2026-31 to P-2026-39, P-2026-41 and P-2026-42) move from integration audit `In progress` to `Verified`, dated 2026-12-25, after a version check of each original and a search of every repository use; the proposal stands only with a `Confirmed` independent review of the head that carries it.
- P-2026-40 stays `In progress`: a later journal version of that work could not be opened.
- Four wording observations left open by the batch 1 review are applied (registry row and brief of P-2026-34, brief of P-2026-31, one index sentence). No finding, direction, strength mark, verdict, matrix row, report text or protocol changed.

## 2026-12-24 — #177: HUM-3 source intake, batch 3 (remedy)

- Register four works accepted by the HUM-3 search as P-2026-39 (Yan et al.), P-2026-40 (Grandel et al.), P-2026-41 (Tufano et al.) and P-2026-42 (Maddila et al., Meta) with evidence briefs, index entries and bibliography entries; each finding carries a locator and, where the text allows, a verbatim quote.
- All four test an AI aid at a point where code is read or reviewed: AI explanations beside just-generated code against a chat explainer (P-2026-39), comments written by an AI pipeline against the original human comments (P-2026-40), a ready-made ChatGPT review against unaided review (P-2026-41), and AI-generated fixes for review comments, shown to or collapsed for reviewers, each against no AI fixes (P-2026-42). None varies volume per receiver or measures later understanding; the full reads changed several screening readings (each brief lists the differences).
- `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.
- Independent review: two rounds of corrections (wording that counted non-significant or equal results for a rival, two omitted qualifications, one unsupported statement under source strength, and one sentence of the record), then a short check chosen by the maintainer returned `Confirmed`. Two direction cells changed, neither to `Supports` or `Weakens`.

## 2026-12-21 — #177: HUM-3 source intake, batch 2 (mechanism)

- Register four works accepted by the HUM-3 search as P-2026-35 (Yu et al.), P-2026-36 (Khojah et al.), P-2026-37 (Collante et al.) and P-2026-38 (Martin-Lopez et al.) with evidence briefs, index entries and bibliography entries; each finding carries a locator and, where the text allows, a verbatim quote.
- All four bear on how checking or understanding behaves where AI is in use or thought to be: reviewer behaviour on agent pull requests over experience (P-2026-35), gaze time on human-written code labelled as LLM-generated (P-2026-36), elapsed times of pull requests that record GPT assistance (P-2026-37), and understanding of one's own code written with and without AI assistants allowed (P-2026-38). None relates a response to volume per receiver; the full reads changed several screening readings (each brief lists the differences).
- `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.
- Independent review: two rounds of corrections (one conflict-of-interest mark changed from `Major concern` to `No concern`, wording of several findings, and the briefs' statements of their own review state), then a short check chosen by the maintainer returned `Confirmed`. No direction for HUM-3 or a rival changed in review.

## 2026-12-21 — #177: HUM-3 source intake, batch 1 (premise)

- Register four works accepted by the HUM-3 search as P-2026-31 (Xu, Medappa and Tunc), P-2026-32 (Hamza, Siemon and Awan), P-2026-33 (Adams et al., Meta) and P-2026-34 (Fang et al.) with evidence briefs, index entries and bibliography entries; each finding carries a locator and, where the text allows, a verbatim quote.
- All four bear on whether more content reaches each reviewer after AI adoption. None measures content per reviewer against checking time; the full reads changed several screening readings (each brief lists the differences).
- `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.
- Independent review: two rounds of corrections (rival-explanation directions softened to `Cannot distinguish`, two strength marks changed), then a short check chosen by the maintainer returned `Confirmed`.

## 2026-12-21 — #177: Flow E discovery search for HUM-3 (comprehension asymmetry)

- Flow E search for HUM-3 under a strategy frozen before the first query (`governance/reviews/issue-177-2026-12-21-hum3-strategy.md`): 121 logged queries in a primary arm, a separate disconfirmation arm and a correction round, a Candidate Register of 60 works and a discovery report. Provisional routing: 44 Accept for Flow A, 12 Context only, 3 Hold, 1 Reject. No source is registered and no matrix, strength or verdict changes.
- The Independent Search Review did not reach `Confirmed`: four rounds returned `Corrections required`, the maintainer decided to stop after a last check, and its nine open findings are listed as known limits in the discovery report (section 11).

## 2026-12-20 — #208: source strength checklists for 20 documentary and secondary briefs

- The 20 `Verified` briefs under `evidence/documentary/` and `evidence/secondary/` that had no `## Source strength` section gain one. Nothing else in the briefs changes, and no matrix, strength or verdict changes. Every `Verified` brief now carries a checklist; the four briefs still without one are not `Verified` (D-2025-05, S-2025-01, M-1984-01, P-2024-02).

## 2026-12-20 — #208: source strength checklists for 8 survey and report briefs

- Eight `Verified` briefs of surveys and reports by consultancies and vendors (P-2023-02, P-2024-01, P-2025-07, P-2025-09, P-2025-05, P-2025-08, P-2025-06, P-2026-06) gain a `## Source strength` section. Nothing else in the briefs changes, and no matrix, strength or verdict changes.

## 2026-12-20 — #208: C1 evidence matrices rated again, blind, from the checklists

- Three blind raters on different models rated all 69 rows of the nine Code, Review and Test matrices from the briefs' source strength checklists. The two on models that are not recorded as having written any of the rows agreed on 67 of 69 (the third rater's model, haiku, is not named for the role in `research/models.yaml`; the maintainer may reject it); the independent reviewer resolved the two rows on which they differ. Ten rows change strength: the NBER row (P-2026-01) is now `Weak` in both COD-1 matrices; five `Cannot distinguish` rows in COD-1 (correct accepted useful change) are now `Moderate` (P-2026-02, P-2025-01, P-2025-13, P-2026-10, P-2026-14); He et al. (P-2026-12) is `Weak` in REV-1 (demand/capacity mechanism); Crupi et al. (P-2026-08) is `Weak` in REV-2 (specified combination); Kaufman et al. (P-2026-13) is `Weak` in REV-2 (tested AI review aids).
- No verdict changes. Both REV-2 matrices stay `Open` and are now shown as `Not assessed`, because no material contrary row remains in either.

## 2026-12-20 — #208: six company pages registered; conflict-of-interest marks judged on them

- Six first-party company pages are registered as documentary sources: D-2026-11 (Notion AI), D-2026-12 (KPMG in Korea, consulting services), D-2026-13 (Strateegia), D-2026-14 (Fincons, GenAI for application modernisation), D-2026-15 (LogicStar) and D-2026-16 (Google Cloud, Gemini for business). Each supports only what the company offers or sells on the day it was read.
- The conflict-of-interest mark in the source strength checklist rises to `Major concern` for P-2025-16, P-2026-26, P-2025-12, P-2025-10 and P-2026-20, and falls to `Minor concern` for P-2025-18, P-2026-29 and P-2026-22, whose checklists are now aligned with the rule of 2026-12-17; P-2026-18 is aligned and stays `Major concern`. No finding, state, matrix row or verdict changes.
- P-2025-15 still waits: the Crowdbotics site could not be opened.

## 2026-12-17 — #208: strength checklists for 12 more briefs

- Twelve briefs that the C1 and C2 evidence matrices cite now carry a source strength checklist: P-2026-01, P-2025-10, P-2025-12, P-2026-02, P-2023-01, P-2025-01, P-2026-03, P-2025-14, P-2025-13, P-2026-09, D-2025-11 and P-2025-04. No finding, state, matrix row or verdict changes. For four of them (P-2026-01, P-2025-10, P-2026-03, D-2025-11) the original could not be opened, and the items that needed it say so.

## 2026-12-17 — #208: C2 strength checklists aligned with the rule for unstated items

- The source strength checklists of 20 briefs from the C2 intake now follow the rule of 2026-12-17: a source with no funding or conflict-of-interest statement is `Minor concern` (nine briefs move from `No concern`), the item says "not stated" and where the reader looked, and three briefs carry marks per result. No finding, state, matrix row or verdict changes.
- Five further briefs (P-2025-15, P-2025-18, P-2026-18, P-2026-22, P-2026-29) wait until the company pages their conflict-of-interest marks depend on are registered as sources.

## 2026-12-17 — #208: one clause of the source strength rule made explicit

- The source strength rubric now says what "a design that would be `Strong` but with indirect fit" requires: every condition of the first derivation rule except direct fit, including reported uncertainty. A result reported with a test statistic or p-value alone, measured on a neighbouring outcome, derives `Weak` unless another clause of the second rule applies. The maintainer approved the sentence on 2026-12-17. No HUM-3 strength changes. Matrices rated before their briefs had strength checklists are not rated again here; at least one row (Kaufman et al., P-2026-13, REV-2 tested AI review aids, `Moderate`) was derived on 2026-12-12 with a p-value and odds ratio counted as reported uncertainty, before the precision rule of 2026-12-17; under that rule and this sentence it would derive `Weak`, and it is due for a new blind rating.
- The HUM-3 card records that the one blind-rating difference (Balepur et al., P-2026-14, mechanism) was resolved at `Weak` by independent review, and says that the rating of record was made after each of the 13 briefs rated had a strength checklist.

## 2026-12-17 — #177: HUM-3 evidence matrices (comprehension asymmetry)

- The cross-cutting card HUM-3 gains an evidence matrix for each of its three parts (18 rows from 13 `Verified` sources, no new search), with method fields, a summary of findings and an evidence gap map.
- The premise (more new content per receiving person) moves from `Open` to `Provisional support` at `Very low` certainty, for one handoff in one firm: in He et al. (P-2026-12) pull requests per reviewer and pull-request size both rose. Content per reviewer is not measured as such and the series is not attributed to AI use. The mechanism (comprehension as the binding limit) and the remedy stay `Open`: no registered source measures them.
- Every row's strength was rated twice, blind, by two models other than the author's (17 of 18 agree in the rating made after each of the 13 briefs rated had a strength checklist; the one difference was resolved at the more cautious value by independent review; all rows are `Weak`). The pre-registration is retrospective.
- The gap map routes all three parts to primary data or a new study and names the measure each needs. No source changes state; no report chapter changes. One more source (P-2026-11) lists the register as a use.

## 2026-12-17 — #208: three company product pages registered as sources

- Three vendor product pages are registered as documentary sources: D-2026-08 (Anthropic pricing page), D-2026-09 (Tencent Cloud CodeBuddy page) and D-2026-10 (Red Hat automation coding assistant page). Each supports one fact only: that the company, on the day the page was read, offers or sells a tool of a given kind. The conflict-of-interest items of P-2026-05, P-2026-07 and P-2026-16 now cite them.
- One sentence in the P-2026-07 item is corrected: the Tencent page has a purchase button and a purchase promotion, not a pricing section. No mark, source state of a study, matrix row or verdict changes.

## 2026-12-17 — #208: strength rule for unstated items; checklists for 16 briefs

- The source strength rubric now says how to mark what a source leaves unstated. A source with no funding or conflict-of-interest statement is a `Minor concern`; it is a `Major concern` only where a vendor or sponsor link is visible and the company sells tools of the kind the study evaluates (maintainer decisions of 2026-12-17). A result with a p-value but no interval or standard error is a `Minor concern`, and a result with no measure of uncertainty a `Major concern` (approved by the maintainer on 2026-12-17).
- Sixteen briefs written before the checklist existed gain a source strength checklist (P-2023-03, P-2024-03, P-2025-02, P-2025-03, P-2025-11, P-2026-04, P-2026-05, P-2026-07, P-2026-08, P-2026-10 to P-2026-16). No finding, source state, matrix row or verdict changes.
- The status model says that adding the checklist to a `Verified` brief, with nothing else changed, does not reset the source (approved by the maintainer on 2026-12-17).

## 2026-12-16 — #147: wording follow-up to the C2 matrices

- Applies the non-material findings of the second independent review of the C2 matrices to the Intent, Requirements and Design text of the hypothesis register: qualifiers and figures are added (Cao and Bhatia's survival estimates with controls, the derivation of the GitClear and Pasquale figures, a pre-adoption coefficient in Agarwal et al., "early signal" for Ghimire and Damian) and four sentences are reworded. No row, direction, strength or verdict changes.
- The Requirements "Evidence boundary" sentence in the report says again that REQ-2 remains `Open`; it still points to the requirements card for REQ-1.
- Four briefs gain a dated note under their repository locations (P-2024-07, P-2026-18, P-2026-19, P-2026-23). No source changes state.

## 2026-12-16 — #147: C2 evidence matrices (Intent, Requirements, Design)

- The hypothesis register gains evidence matrices for INT-1, INT-2, REQ-1, REQ-2, DES-1 and DES-2 (42 rows from 30 `Verified` sources), with method fields, verdicts by function, detection metrics and intervention candidates for the three nodes, a C2 summary of findings, a C2 evidence gap map and the three nodes in the system model.
- REQ-1 moves from `Open` to `Provisional support` at `Very low` certainty, for one narrow part observed in one randomised task experiment (P-2026-19): code written without a written specification failed more hidden tests while its authors over-estimated its correctness, which is consistent with unresolved assumptions passing unnoticed into code. It is not tested in delivery settings. INT-1, INT-2, REQ-2, DES-1 and DES-2 stay `Open`; their rows cannot distinguish the hypotheses from their rivals.
- Every row's strength was rated twice, blind, by two models other than the author's (41 of 42 agree; the one difference was resolved to the more cautious value by independent review). The pre-registration is retrospective.
- The E3 strength cap now names Hoffmann et al. (P-2024-07), by maintainer decision. The 26 C2 sources and P-2025-04 list the register as a use; no source changes state. One report sentence on the Requirements verdicts now points to the requirements card instead of restating them.

## 2026-12-16 — #147: C2 source intake, final verification

- The 26 sources registered by the C2 intake (P-2023-04, P-2024-04 to P-2024-07, P-2025-15 to P-2025-21, P-2026-17 to P-2026-30) move from integration audit `In progress` to `Verified` / 2026-12-16, proposed for independent review. The audit rechecked each source's current version, searched every repository use, and ran the quotes-and-numbers check for the batches reviewed before that check existed.
- Two wording corrections from the last batch review: the briefs of P-2024-06 and P-2024-07 now state more fully how far each robustness check moves the estimates. No direction, verdict, matrix row, report text or protocol changed.

## 2026-12-16 — #147: C2 source intake, batch 14 (Intent)

- Register C2 candidates K48 as P-2024-06 (Asam and Heller) and K62 as P-2024-07 (Hoffmann, Boysel, Nagle, Peng and Xu) with evidence briefs, index entries and bibliography entries; each finding carries a locator and, where possible, a verbatim quote. Both files were supplied by the maintainer, because SSRN refuses automated access; each is identified by file hash.
- The first compares funded startups by business field around the release of GitHub Copilot: those tagged as software-developing reached a first funding round sooner afterwards and with fewer software developers; the estimate is about half as large without rounds after March 2023, and use of Copilot is not observed. The second compares open-source maintainers just above and below the rank threshold for free Copilot access: eligible maintainers show a higher share of coding and a lower share of project-management events; the estimates are for eligibility, vary more than twofold across the paper's own checks, and come from a study with two authors listed with Microsoft Corporation and GitHub Inc., on GitHub's data.
- `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-15 — #147: C2 source intake, batch 13 (Intent)

- Register C2 candidate K61 as P-2025-21 (Ye) with an evidence brief, index entry and bibliography entry; each finding carries a locator and a verbatim quote. The reviewed object is a working paper on the author's site, identified by file hash.
- The paper compares developers at US public firms by how well AI coding tools serve the languages they used: after GitHub Copilot's general release they do not start significantly more firm-owned public projects, and junior ones start fewer; projects they start receive more stars and a weakly higher market-based value. Use of AI tools is not observed, more exposed developers leave the sample at a higher rate, and the paper's claim of no prior trend does not match its own figure for the quantity of coding activity.
- `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-15 — #147: C2 source intake, batch 12 (Intent)

- Register C2 candidates K22 as P-2025-20 (Cao and Bhatia) and K49 as P-2024-05 (Yeverechyahu, Mayya and Oestreicher-Singer) with evidence briefs, index entries and bibliography entries; each finding carries a locator and a verbatim quote.
- The first compares product categories by their exposure to AI coding: more first-time venture launches after late 2022, lower one-year survival, and more financing among surviving ventures with a software-experienced founder; no venture's use of AI tools is observed. The second compares open-source packages by whether GitHub Copilot supported their language: more commits of every reported type, with a larger rise in counts for routine commits; the proportional shift is shown for Python against R by the function classification only, and use of Copilot is not observed.
- Both are `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-15 — #147: C2 source intake, batch 11 (Design)

- Register C2 candidate K01 as P-2025-19 (Borg et al., *Echoes of AI*) with an evidence brief, index entry and bibliography entry; each finding carries a locator and a verbatim quote. The reviewed object is arXiv v3; the published journal version could not be opened and was not read.
- The study hands code written with or without AI assistants to other developers, at random, and measures how long they need to extend it. It finds no significant difference, with a wide interval and enough participants to detect large effects only. Use of AI in the first phase was not randomised, and the system is a small application built for the study.
- `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-15 — #147: C2 source intake, batch 10 (Design)

- Register C2 candidate K68 as P-2026-30 (Ghimire and Damian) with an evidence brief, index entry and bibliography entry; each finding carries a locator and a verbatim quote.
- The paper checks what developers write for coding agents about their architecture against the code of 3,346 projects: locations are mostly accurate, while close to a fifth of dependency rules were already broken when written. Its comparison of agent-assisted and other commits is exploratory and does not show a significant difference.
- `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-15 — #147: C2 source intake, batch 9 (Design)

- Register C2 candidates K40 as P-2026-28 (Larsen and Moghaddam) and K64 as P-2026-29 (Eun et al.) with evidence briefs, index entries and bibliography entries; each finding carries a locator and a verbatim quote.
- The first compares 74 Java repositories that adopted agentic tools with 77 matched controls: code grows faster and architectural smell counts show no significant change over six months, with a wide interval and uneven loss of repositories. The second is a pilot by the authors of a method that tells a coding agent which files it may edit; the agent's patches pass the study's review more often with it. Neither measures later change or maintenance effort.
- Both are `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-15 — #147: C2 source intake, batch 8 (Design)

- Register C2 candidates K43 as P-2026-26 (Xia and Miller) and K44 as P-2026-27 (Sawada et al.) with evidence briefs, index entries and bibliography entries; each finding carries a locator and a verbatim quote.
- The first compares merged agentic and human code within 182 repositories: no significant difference in how often lines are changed overall, and more frequent change by commits classified as bug fixes. The second describes later commits to about a thousand new files in 100 repositories without a statistical test: fewer early commits to agent-created files and a different mix of commit types. Neither measures maintenance effort, and neither separates the design hypothesis from its alternatives.
- Both are `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-15 — #147: C2 source intake, batch 7 (Design)

- Register C2 candidates K41 as P-2026-24 and K42 as P-2026-25 (both Rahman, Begoug and Shihab) with evidence briefs, index entries and bibliography entries; each finding carries a locator and a verbatim quote.
- The first follows lines added by merged agent and human pull requests in 215 repositories and finds agent-attributed lines not modified sooner, and later for two agents when pull requests are weighted equally. The second re-measures the same cohort and shows that tracking, counting, clustering and the intent classifier change the verdict, most of all for Devin. The two share authors and data and count as one evidence family; neither measures later effort.
- Both are `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-15 — #147: C2 source intake, batch 6 (Intent)

- Register C2 candidates K23 as P-2026-23 (Kim, Kang and Song) and K24 as P-2025-18 (Li et al.) with evidence briefs, index entries and bibliography entries; each finding carries a locator and a verbatim quote.
- The first finds more product launches on one platform after the ChatGPT release date, mostly from single makers, slightly more not updated within 12 months, and teams holding a slightly larger share of the daily top ranks; AI use is not observed and neither value nor learning is measured. The second reports how 22 users of vibe coding tools describe their practice: fast prototypes, rare production use, and both early idea testing and acceptance of first-draft output.
- Both are `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-15 — #147: C2 source intake, batch 5 (Requirements and Intent)

- Register C2 candidates K53 as P-2026-22 (Salgado Neto et al.) and K25 as P-2025-17 (Ulloa et al., Microsoft) with evidence briefs, index entries and bibliography entries; each finding carries a locator and a verbatim quote.
- The first compares four requirements documents for one fictitious scenario, rated by two specialists: the model-written documents were rated above the manual one, with one document per condition and nothing observed afterwards. The second is a survey of product managers in one division of Microsoft: they report frequent use, say they keep accountability and hesitate to delegate specifications; it measures no outcome.
- Both are `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-15 — #147: C2 source intake, batch 4 (Requirements)

- Register C2 candidate K39 as P-2026-21 (Hill, ESEM 2026) with an evidence brief, index entry and bibliography entry; each finding carries a locator and a verbatim quote.
- The study detects no protective association that survives correction between specification artifacts in open-source pull requests (almost all issue or ticket references) and defects or rework; it does not test spec-driven tools and is not an equivalence result.
- `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-14 — #147: C2 source intake, batch 3 (Requirements)

- Register C2 candidate K19 as P-2026-20 (Agarwal, Singhal et al., spec-driven development as practised) with an evidence brief, index entry and bibliography entry. Each finding in the brief carries a locator and a verbatim quote, ahead of the method change approved in #181.
- The study is descriptive: practitioners report more reliable agent work that they cannot separate from model improvement, higher planning and reading cost, and divergence between specification and code; it measures no defect, rework or delivery outcome.
- `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed. Candidate K39 stays unregistered until its publisher's host can be reached.

## 2026-12-12 — #147: C2 source intake, batch 2 (Requirements)

- Register three more C2 candidates routed "Accept for Flow A", with evidence briefs, index entries and bibliography entries: P-2025-16 (Pasquale et al.), P-2026-18 (Tufano et al.) and P-2026-19 (Onagh and Nayebi).
- An industrial case found LLM-drafted requirements better formed but, on small counts, somewhat more often semantically rejected than analysts' and missing what was not written down. A randomised experiment found about half as many hidden-test failures when participants wrote out constraints and invariants before LLM coding, and over-confidence of about 23 points when they did not; it reports no time. A vendor study found higher bug detection when an agent first writes a contract for the code, at 1.38× tokens.
- All three are `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.
- The first independent review returned `Corrections required` (significance wording for P-2026-18; missing ALT-6b rows for P-2026-18 and P-2026-19; eleven smaller points); the repeat review returned `Confirmed`.

## 2026-12-12 — #147: C2 source intake, batch 1 (Requirements)

- Register four C2 candidates routed "Accept for Flow A" and add evidence briefs, index entries and bibliography entries: P-2023-04 (Ronanki et al.), P-2024-04 (Krishna et al.), P-2025-15 (Hymel and Johnson) and P-2026-17 (Broccia et al.). Each brief carries the source strength checklist.
- The three drafting comparisons show LLM requirement drafts rated close to or above constrained human drafts and produced far faster; none measures anything after the draft. The one controlled experiment found lower requirements-smell detection by students with ChatGPT (intervals overlap) and no credible time difference.
- All four are `Reviewed brief` with integration audit `In progress`; `Verified` is not proposed here. No verdict, matrix row, report text or protocol changed.

## 2026-12-16 — #181: system-model graph check

- Maintainer decision of 2026-12-16 (answer 3: schedule the deferred check). The repository validator checks the register's system model (`tools/repository_validator/system_model.py`). The Mermaid diagram and the link table must list the same links, no diagram node may be left without a link, no two nodes may share a label, every support cell must name a hypothesis ID or say `inferred`, and a citation `<ID> (<part>), <verdict>` (or with ` is `, ` has `, `: `) must name an existing matrix part and its current verdict. Other wordings and IDs without a matrix are not checked. A bidirectional link (`<-->`) needs a row for each direction, and a link table without a readable Mermaid diagram fails. The current C1 model passes unchanged. `governance/hypothesis-evaluation.md` (*System links*), the validator-pitfalls skill and `.claude/README.md` describe the check; `tests/test_system_model.py` covers it. The check cannot judge whether a link is causally right; review still does.

## 2026-12-16 — #181: E3 cap for Chen–Stratton; REV-2 grading re-checked

- Maintainer decision of 2026-12-16. The E3 cap in `governance/hypothesis-evaluation.md` now names Chen–Stratton (P-2026-04): the authors analyse Jellyfish customer telemetry under a data partnership with an engineering-analytics vendor. Other sources with vendor-supplied data need their own decision. Its three `Moderate` rows (COD-1 correct accepted useful change; REV-1 review-process component; REV-1 demand/capacity mechanism) become `Weak`. Two blind raters on different models (E6), in a second round from a copy of the brief with its earlier row values removed, both rated all three `Weak` (3 of 3 agreed); a first round was discarded because the raters could see those values. No derived verdict changes. Record: `governance/reviews/issue-181-2026-12-16-strength-rating.md`.
- At the maintainer's request, REV-2 (specified combination) was re-graded blind by two graders on different models. Both confirm certainty `Very low` and the derived `Open`; the assessment is unchanged.

## 2026-12-15 — #181: hypothesis register split into per-hypothesis cards

- Approved plan of 2026-12-14 on #181 (item 3). `report/appendices/mechanism-hypotheses.md` is now generated by `tools/hypothesis_register.py build` from `research/hypotheses/`: `register.md` (the skeleton), `nodes/<NODE>.md` (the eleven node sections) and one folder per hypothesis ID (38: H0-A to H0-R, ALT-1 to ALT-6, the 22 node hypotheses, MKT-1, HUM-1, HUM-2, DEBT-1, BAL-1) holding its statement or card, each evidence matrix as `matrix-<part>.md`, and `state.toml`.
- `state.toml` records the pipeline `stage`, `next_action`, `blocked_on` and, once recorded, `review_rounds`, plus kind, cluster and owning issue. The workflow fields start as `not-recorded` and empty: nothing is inferred. Verdicts stay in the matrix labels. `python3 tools/hypothesis_register.py status` lists every hypothesis with its matrices, verdicts and workflow fields.
- Text moved without change: the generated register equals the previous one apart from a generated-file comment under the title, so every anchor and link still resolves. The repository validator now fails when the register does not match its cards (`hypothesis-register-stale`); `tests/test_hypothesis_cards.py` covers the build, the include rules and the `state.toml` schema. The planned per-folder pre-registration file is not added: under E5 the records stay under `governance/reviews/` (or `retrospective`), and each matrix file carries the `Pre-registration` line that points to them; moving them would need a separate decision.
- `governance/hypothesis-evaluation.md`, `CLAUDE.md`, `research/workflow.yaml`, `.claude/README.md`, the hypothesis-steward and strength-rater roles and the validator-pitfalls skill say where to edit. No verdict, matrix, source state or report argument changes.

## 2026-12-15 — #181 phase 3: blind double rating (E6) and quotes and numbers checked by code (E7)

- Approved plan of 2026-12-14 on #181 (phase 3). `governance/hypothesis-evaluation.md` *Derived verdicts* gains E6: from this merge, the strength of every row added to or changed in a derived matrix is rated twice, blind, by the new `strength-rater` role on two different models, neither of them the author's (sonnet and fable by default); agreed values enter the matrix, and the independent reviewer or the maintainer resolves each disagreement, with the more cautious value applying until then. The rating record holds both tables and the agreement rate. `tools/rating_compare.py` computes agreement, Cohen's kappa and the disagreements.
- E7: `tools/claim_check.py` checks a brief's verbatim quotes and attributed numbers against a plain-text copy of the original kept outside the repository, after Unicode, quote, dash, spacing and hyphenation normalisation. A quote not found is a finding, a number not found is checked by hand, and no copy means `not checked`, never a pass. `governance/evidence-review.md` gains *Quotes and numbers check*; `governance/independent-review.md` asks the reviewer to run it and to check the E6 record. Tried on the Kaufman et al. brief against the arXiv HTML text: 15 of 15 quotes and 44 of 47 numbers found; the brief states the remaining three as approximate ("about 123 s" for 123.0 s, "about 97 s" for 97.1 s, "OR about 2.1"). A number does not match the start of a longer number (63 does not match 63.5), and single-digit counts are checked; only list markers are skipped. By default every brief section that reports the source is checked, whatever its heading, and the report names the sections; a brief with no such section is `not checked`.
- `research/workflow.yaml` adds the `rate` stage before `assess`; `research/models.yaml`, `.claude/README.md` and the `flow-a-intake` and `independent-review` skills name the new role and tools; `AGENTS.md` names E6 and E7 and adds one exception to role-scoped reading: the `strength-rater` does not read files that cite an in-scope source and uses `evidence/SOURCES.md` for identity and state only, so that its rating stays blind. New tests: `tests/test_claim_check.py`, `tests/test_rating_compare.py`. The system-model graph check is deferred.
- No matrix, strength, verdict or source state changes. Existing rows keep their strength until their matrix is next changed.

## 2026-12-15 — #181 pilot: C1 re-derived under derived verdicts

- The nine C1 matrices carry `derived: yes`, and each assessed matrix carries a retrospective pre-registration line. The two parts narrowed after their results were known (COD-1 activity versus delivery output, REV-2 tested AI review aids) name that under `post hoc` and carry `risk of bias`. REV-2 (specified combination) is graded `Very low` for very serious indirectness and stays `Open`. No row, strength or family changed.
- Seven verdicts are unchanged. Under the maintainer decision of 2026-12-15, two take the derived value:
  - REV-2 (tested AI review aids) moves from `Weakened / rejected within scope` to `Open`. It is graded at `Very low`, which is too low to reject it.
  - TST-2 moves from `Open` to `Provisional support` at `Very low` certainty, for lower false-alarm burden only.
- The cards, the summary of findings, the verdict-by-function tables, the intervention grades and the system-model links are updated to match.
- The pilot record `governance/reviews/issue-181-2026-12-15-c1-rederivation.md` holds the dry-run comparison and two questions for the maintainer: whether the `Very low` grading of REV-2 (specified combination) stands, and whether the E3 cap applies to Chen–Stratton.

## 2026-12-12 — #177: cross-cutting card HUM-3 (comprehension asymmetry)

- The maintainer proposed a cross-cutting hypothesis: at SDLC nodes and handoffs, AI output grows faster than a person can take it in and verify it. The register gains the card HUM-3 with three separately assessable parts (premise: volume per receiver; mechanism and consequences: comprehension as the binding limit, with at least one of four responses: waiting, shallower checking, automation or displaced checking time; remedy: verifiable compression, five remedies each needing its own comparison). Each part starts `Open`; no matrix is assessed and no verdict changes.
- The card records four predictions that separate it from REV-1 and, for two of them, from ALT-1 and HUM-1 before any matrix row is assessed, a table of handoffs for clusters C1–C4 to fill, and adjacent observations with their limits. No source state changes. Research plan: #177.

## 2026-12-12 — #146: narrowed C1 hypotheses (maintainer decision)

- The maintainer chose to narrow hypotheses to what the registered evidence can test. COD-1 gains a narrowed part, *activity versus delivery output* (coding activity grows more than releases or resolved tracked issues after adoption, with no claim about quality, usefulness or cause), assessed as `Provisional support` with certainty `Very low` (NBER and Chen–Stratton; risk of bias and imprecision). The triangulated verdict proposed in the first two rounds is not assigned: under the source strength rubric the Chen–Stratton row derives `Weak`, and the maintainer decided on 2026-12-12 that this keeps the part at `Provisional support`. REV-2 gains a narrowed part, *tested AI review aids* (defined after the results were known), proposed as `Weakened / rejected within scope` with certainty `Very low` (Crupi et al., Kaufman et al., Cihan et al.; favourable results kept visible).
- The original matrices are kept and labelled by part: COD-1 (correct accepted useful change) stays `Provisional support`, REV-2 (specified combination) stays `Open`. REV-1's review-process component is stated as an association only and keeps `Provisional support` and `Very low`: its pre-trend and inconsistency downgrades still hold. COD-2, the REV-1 mechanism, TST-1 and TST-2 stay `Open`, each with the measure it lacks named in its card.
- Summary of findings and gap map gain one row per new matrix; the assessment history, Code detection-metric lead-in, system model and primary-data list name the narrowed parts. Independent review rounds 1 and 2 returned `Corrections required` (eight findings, then findings A–F); the maintainer chose to correct and run a third review by a different model, and both sets of corrections are applied (`governance/reviews/issue-146-2026-12-12-narrowed-hypotheses-corrections-2.md`). Source strength marks for the rows of the two new matrices are recorded beside the rows. Review 3 (a different model) returned `Corrections required` with one blocking finding; the maintainer chose to correct and to keep the REV-2 (tested AI review aids) verdict with a recorded limit (it rests on one `Moderate` and two `Weak` rows, all indirect). `Model-diversity check unavailable` for C1 in this change; the maintainer decides before merge. No source state changes. The proposed verdicts stand only if independent review is `Confirmed`.
## 2026-12-14 — #181: agent harness files

- Seven agent roles in `.claude/agents/` (hypothesis-steward, evidence-scout, falsifier, source-reviewer, red-team, independent-reviewer, decision-digest), each with role-scoped reading, skills, output and hard rules under `AGENTS.md` *Agent roles and harness*.
- Ten skills in `.claude/skills/`: five adapted from MIT-licensed upstream skills pinned to a commit (competing-hypotheses, pre-mortem, red-team, systems-thinking, constraint-first) and five written for this repository (evidence-scout, preregister-hypothesis, flow-a-intake, independent-review, validator-pitfalls); sources and licenses in `.claude/skills/SOURCES.md`.
- `research/workflow.yaml` orders the existing work into eight stages with roles, playbooks, outputs and gates; `research/models.yaml` assigns a model per role, with a different model for roles that check work. `CLAUDE.md` is the Claude Code entry point. `tests/test_agent_harness.py` keeps them in step; the contract lists the new files.
- `.claude/README.md` describes how the harness works, with Mermaid diagrams: the layers, roles and their skills, the pipeline, the orchestration and the derived-verdict flow. It also lists open-source skills considered for each role, none of them installed, with their licenses as given in a public index. `CLAUDE.md` and `governance/README.md` link it, and a test keeps its role and skill tables in step.
- No verdict rule, source state, matrix or report text changes here. The preregister, discover and assess stages, the steward and falsifier roles and the pre-registration skill point to the derived verdicts (E1–E5, E8) merged in #184. E6 and E7 follow in phase 3.

## 2026-12-14 — #181: agent roles, role-scoped reading and record-only merges

- `AGENTS.md` gains *Agent roles and harness* under the start-of-work gate: roles in `.claude/agents/`, skills in `.claude/skills/`, the hypothesis pipeline in `research/workflow.yaml` and models per role in `research/models.yaml`, all subordinate to `AGENTS.md`. A session in a role reads the files its scope touches instead of every step 4 file, always including the registry and evidence index when a source is in scope; a role file may add reading but not remove it; a session without a role, or with an uncertain scope, reads step 4 in full. Review, strength-rating and red-team roles run on a model that did not author the work.
- *PR and implementation rules* gain record-only merges: a PR limited to review records, its work record, `CHANGELOG.md`, `governance/memory.md` and regenerated RI may be merged by GitHub auto-merge once `Repository Gate` and `Main health` pass and its work record says `independent_review = "Confirmed"`; any other path makes a PR not record-only.
- The changed-path classifier covers `CLAUDE.md`, `.claude/**`, `research/workflow.yaml` and `research/models.yaml` as governance and `research/hypotheses/**` as report, so the harness and the per-hypothesis cards can be added in later PRs. The start-of-work declaration names the role.
- Maintainer decision 2026-12-14 on #181. No method, source state, verdict or report text changed; the harness files and the E1–E8 method follow in later PRs.

## 2026-12-14 — #181 phase 2: derived verdicts and stricter triangulation (E1–E5, E8)

- Maintainer decision of 2026-12-14 on #181 (questions 1–4 approved). `governance/hypothesis-evaluation.md` gains *Derived verdicts*: a matrix whose assessment line carries `derived: yes` has its verdict computed from its rows and certainty (E1) instead of chosen. `Triangulated` needs at least two source families with `Supports` rows at `Moderate` strength or above, from different study designs, with no material row against, at certainty `Moderate` or above (E2). A matrix may claim `Supported` or `Triangulated` only after a recorded disconfirmation search of at least six queries (E4); the pre-registration record and any post hoc change are named on the card (E5); strong verbs such as "shows" or "proves" are not used for a hypothesis below `High` certainty (E8). A different verdict needs a named override with reason and decision.
- E3: strength caps in the rubric (vendor data about its own customers is at most `Weak`). The old "one macro plus one micro" reading is replaced by "different sources of bias".
- `governance/evidence-discovery.md` adds the disconfirmation search; `governance/templates.md` adds the pre-registration template and the derived record lines; `AGENTS.md` names derived verdicts.
- The validator computes the derived verdict and checks the record lines (`tools/repository_validator/derived_verdict.py`, 18 tests; overrides and a graded `Open` are handled in the assessment checks). The rules apply to new or changed matrices from 2026-12-14; existing matrices keep their verdicts until they are re-derived, C1 first. No verdict, matrix row or source state changed in this PR.

## 2026-12-01 — #147: Flow E discovery search for C2

- Flow E search for the C2 cluster (INT-1/2, REQ-1/2, DES-1/2) under a frozen strategy (`governance/reviews/issue-147-2026-12-01-c2-strategy.md`): 25 logged queries, a Candidate Register of 68 records and a discovery report. Routing: 26 Accept for Flow A, 1 Hold, 37 Context only, 4 Reject.
- The report records provisional discrimination and gaps: INT-2 is untested and INT-1's incentive condition unobserved; REQ propagation in delivery settings is unmeasured; later maintenance effort is measured only by one study, and DES-2 has no later-effort outcome. Deviations: the 50-candidate cap was exceeded and only standard search mode was used.
- Three Independent Search Reviews returned Corrections required (the third run at the maintainer's choice); all three correction rounds are applied and recorded, and round 3 was not reviewed again. No source registered, and no verdict, matrix row or report text changed.

## 2026-11-30 — #54: pilot design removed from the report

- The maintainer stated that the work prepares an analysis and a report, not a pilot. The *Pilot design for #54: modules P and B* subsection added by #172 is removed from the hypothesis register, and the routing lines in the C1 cards and the gap map no longer name a #54 pilot or a partner team; they name primary data or a new published study. The routing rule in `governance/hypothesis-evaluation.md` is reworded the same way, and the 2026-11-28 "#54 pilot after C1" default in `governance/memory.md` is marked superseded. The pre-existing *Proposed measurement handoff to #54* section is unchanged. The #172 work record and review records stay as history. No data, source or verdict changed.

## 2026-11-30 — #54: pilot design for modules P and B

- The hypothesis register records the #54 pilot design under *Proposed measurement handoff to #54*. No team or partner data are available, so the pilot uses only public data and open tasks: module P re-analyses public GitHub repositories for COD-1 (clean merges against opened PRs around a dated assistant-adoption signal, read as support or weakening only if opened PRs rise) and for the REV-1 review-time pre-trend; module B runs a controlled task experiment for TST-1 (tests written with the code against tests written from the specification, on EvalPlus tasks with extended tests not shown to the agent; narrower than TST-1, because both test sets come from the same model).
- The design is frozen on merge; later changes are dated deviations. Team-level modules for the REV-1 mechanism, COD-2 and REV-2 are deferred, and those hypotheses stay without a primary test. A methods review by a human or a non-Claude model is still required before collection. No data, source or verdict changed.

## 2026-11-30 — #163 Phase 3: C1 evidence gap map

- The hypothesis register gains an evidence gap map for C1 (Code, Review, Test) under *System model and summaries of findings*: for each matrix, the outcome the hypothesis needs, the counts of supporting, weakening and non-distinguishing rows, the strongest test public evidence gives, what it cannot tell apart, and the route.
- It lists the hypotheses that need primary data: COD-2, REV-1 (demand/capacity mechanism and quality/ownership consequences), REV-2 and TST-1, with COD-1 and TST-2 needing data for their direct tests. Only REV-1's review-process component has its needed outcome measured directly by registered public sources; its open pre-trend and selection question could be tested by a public study. These are the candidate questions for the #54 pilot design, which is a separate maintainer decision.
- No verdict, matrix row, assessment line or source state changed.

## 2026-11-30 — #163: certainty floor and Phase 2b review follow-ups

- Follow-ups from the Phase 2b independent review and the Codex note on #169. Certainty stops at `Very low`: reasons beyond the floor stay listed, so an assessment starting at `Low` may name two reasons and one starting at `Very low` may name any. The validator caps the required reduction at the levels available, with a test.
- `governance/hypothesis-evaluation.md` names three validator limits (a summary table inside a card, free text in `Test type`, `Supports` without a `Supports` row) and says "every other assessed verdict" for the triangulated flag.
- Register: two wording fixes in the C1 system model and COD-1's system links (PR size is descriptive, not covered by a verdict). No verdict, matrix row, assessment line or source state changed.

## 2026-11-30 — #163 Phase 2b: direction and certainty, summary of findings, C1 cards and the first system model

- Maintainer decision of 2026-11-30 on #163 (M1–M12 approved). This PR implements the rest of Phase 2. M5 is applied additively: the six verdicts stay the canonical label, and retiring them, or `Plausible — triangulated` as a verdict, awaits a maintainer decision.
- M5: `governance/hypothesis-evaluation.md` adds *Direction and certainty*, adapted from GRADE. Each verdict carries a direction (`Supports`, `Mixed`, `Against`, `Open`, derived from the verdict) and a certainty (`High`, `Moderate`, `Low`, `Very low`) that starts from the best design and is lowered one or two levels per named reason (risk of bias, inconsistency, indirectness, imprecision, publication bias); there are no upgrades. `Triangulated` is a flag. The six canonical verdicts stay the matrix label; an assessment line under each matrix carries the split. Certainty grades a verdict and never changes it.
- Summary of findings: each cluster keeps one table in the register with one row per matrix (template added). The validator checks the assessment line (form, vocabulary, direction against verdict, certainty against start and downgrades, `Supported within scope` at least `Moderate`, levels lowered against the number of reasons, the triangulated flag against the verdict and the two-family count) and that every matrix has exactly one matching summary row. Fourteen new tests.
- C1: the Code, Review and Test cards gain context–mechanism–outcome, test type, certainty and system links for each hypothesis, assessment lines under all seven matrices, and verdicts by function, detection metrics and intervention candidates. COD-1 and REV-1's review-process component are graded `Very low` certainty (start `Moderate`, two reasons each); the five `Open` matrices are `Not assessed`. The register gains the first system model (Code → Review → Test) and the C1 summary of findings. No verdict, matrix row or source state changed.
- The rubric states that a comparison reported without a stated design (for example, before/after vendor telemetry) stays grey literature, and that no method source is cited (so no Flow A intake was needed). `AGENTS.md` names the assessment line and summary row.

## 2026-11-30 — #163 Phase 2a: source strength, mechanism tests, node output, system model and review limits

- Maintainer decision of 2026-11-30 on #163 (M1–M12 approved). This PR implements the method texts of Phase 2: M4, M6, M7, M9, M11 and the M12 format. M5 (direction plus certainty verdicts, with validator support), the per-cluster Summary of Findings table, a Flow A check of any cited method source, and the migration of the C1 cards follow in Phase 2b.
- M6: `governance/hypothesis-evaluation.md` adds a source strength rubric (study risk-of-bias items, grey and vendor literature items adapted from multivocal review practice, and fit per hypothesis) with an exhaustive derivation (source kind follows design, not publisher), and a source strength checklist template. New or changed matrix rows derive `Strength` from it; existing rows keep theirs until their cluster reassesses them.
- M7 and M12: each hypothesis card states context–mechanism–outcome, the strongest test type the evidence gives (hoop, smoking gun, doubly decisive, straw in the wind, none available) and its system links. `None available` routes the hypothesis to primary data or a rewrite. The register keeps one system model (template added). Added beyond the issue text: the "straw in the wind" test type, and the M11 fields minimum window, preconditions and protocol layer, taken from the proposed playbook format in #165. Existing cards receive these sections through their owning cluster; nothing is reassessed by adoption.
- M11: every node card ends with verdicts by function, detection metrics and intervention candidates, for the per-node playbook (#165).
- M4 and M9: `governance/independent-review.md` sets a full check of load-bearing uses plus a sample of about one in five others, a review order (verdicts first, metadata last), a two-round limit after which the maintainer decides (an acceptance is not `Confirmed` and permits no `Verified` transition), delta-only repeat reviews as practised in #162, and a per-cluster check of verdicts by a human or a non-Claude model. `AGENTS.md` names the round limit and, under SDLC hypotheses, the new card sections and the rubric.
- Follow-ups from the Phase 1 review: the integration audit and independent review records gain `Verification ID` fields, and `governance/status-model.md` states the limit of the base-only reuse check.
- No source state, brief, report text, matrix row or verdict changed.

## 2026-11-30 — #163 Phase 1: verification events (M1) and a non-resetting hypothesis register (M2)

- Maintainer decision of 2026-11-30 on #163 (M1–M12 approved). This PR implements Phase 1 only.
- M1: `Last verified` is no longer used as a version number. A verification is identified by a new `verification_id` field in the brief front matter, preferably the file stem of the confirming review record. Every verification event (a new `Verified` state, a new date, or a changed integration surface on a source that stays `Verified`) must set a `verification_id` that differs from the one at the base. Two verifications may therefore share a date, so a second verification on the same day no longer has to wait a day. A `Verified` date may not move earlier. Every verification event also needs a `Confirmed` work record in the Repository Gate and is covered by the post-merge tree check. Existing `Verified` briefs need no change until their next verification.
- M2: the hypothesis register (`report/appendices/mechanism-hypotheses.md`) is a non-resetting `Current use` path, listed in `registry.non_resetting_current_use` of the repository contract. Adding a source to an evidence matrix there no longer resets it to `Needs re-verification`; the owning cluster's independent review checks those rows. The path stays recorded in `Current use`.
- Updated: `AGENTS.md` (canonical source state model, Repository Gate rule), `governance/status-model.md`, `governance/integration-audit.md`, the validator (`evidence_state.py`, `contract.py`), `repository_gate.py`, `merge_tree_check.py`, `evidence_transition_gate.py` and their tests, plus a new `tests/test_verification_events.py`. No source state, date, brief, report text or verdict changed.

## 2026-11-30 — #158: Chen–Stratton event-study plots inspected; final verification proposed

- P-2026-04 (Chen–Stratton, 19 November 2026 edition): the maintainer supplied the PDF (SHA256 recorded in the brief). Its text matches the extract the #158 part 2 re-review was written from, and its event-study plots are now read. In the merge-time event study (Figure 7A), every pre-adoption coefficient is negative and they drift upward toward adoption (about −0.4 to −0.5 days at months −8 to −5, −0.15 at month −2; two of seven 95% intervals exclude zero), so part of the measured increase may continue an existing trend. Backlog size, added lines and PRs opened are flat before adoption; commits, resolved issues and bug reports drift upward within their intervals.
- README, chapter 1, the register (E-CHEN-STRATTON, comparison C2's ALT-5 row, the Code and Review assessments), the registry scope note, `REFERENCES.md` and the primary index replace "the plots could not be inspected" with what the plots show.
- COD-1, REV-1 (both parts) and REV-2 keep their verdicts and matrix rows. The conditional proposal to move REV-1's review-process component to `Plausible — triangulated` is not advanced, because the merge-time plot shows pre-adoption movement. No protocol changed.
- Every other figure and table of the PDF is read into a figure and table inventory in the brief (46 rows; descriptive and model-derived results labelled). Three readings qualify existing uses, which are corrected: adopters' own average merge time does not rise in the raw descriptives (App. Figure A6), so README, chapter 1, the register and the registry scope note now call the merge-time increase relative to not-yet-adopting firms; assistants' review estimates show no significant increase rather than no change (App. Figure A14D); and the REV-2 sentence gives Figure 8B's AI-review shares beside the text's. Readings that bear on cards not using them (heterogeneity, PR size, task size, calendar, seniority) are follow-ups for #146 and #149; no row, use or verdict is added.
- P-2026-04 carries the proposed `Reviewed brief` / `Verified` / 2026-11-30 (same-PR final verification), pending independent review.

## 2026-11-30 — #146 final verification of seventeen register sources

- Source Registry and briefs: the seventeen sources that #146 (PR #159) added to the hypothesis register and reset to `Needs re-verification` (D-2025-11, P-2023-03, P-2024-03, P-2025-10, P-2025-11, P-2025-12, P-2025-13, P-2025-14, P-2026-07 to P-2026-10, P-2026-12 to P-2026-16) carry the proposed `Verified`, `Last verified` 2026-11-30, for independent review of this head; the state stands only if that review confirms it.
- The end audit is rerun against `main` after PRs #160 and #161: no matrix row, register sentence, `REFERENCES.md` line or brief for these sources changed after #159, and the one changed register line beside them (METR's version note next to the Kaufman et al. sentence) leaves the Kaufman sentence unchanged. Every source's live version was checked on 2026-11-30; none changed. The DORA 2025 brief now records DORA's errata page; the Faros brief notes later, separately titled Faros reports that are not reviewed here.
- Correction round 2, after the repeat independent review: three register sentences on Armesto and Kolb (COD-2, REV-1, TST-1), the registry support limit and the brief now name V1 (tool-centric agent use) and V2 (CLI-orchestrated pipelines) separately instead of calling both tool-centric; V2 also had longer validation and a higher issue load than the baseline. The Balepur et al. brief, which states a Chen et al. finding, is added to P-2025-13's `Current use` (as the DORA 2024 brief was for P-2025-10 in round 1).
- No verdict, matrix row, citation or protocol changed. Pending independent review.

## 2026-11-29 — #158 part 2: METR appendices read and final verification proposed; Chen–Stratton re-reviewed against the 19 November 2026 edition

- P-2025-02 (METR task horizon): Appendices H.7–J of arXiv v4 are read from a full PDF supplied by the maintainer (SHA256 recorded in the brief). They add a single-task file-name experiment, cross-model success correlations, code availability and author contributions; nothing changes the horizon definition, "about seven months" or the Appendix C.2 scoring result. The source is proposed `Reviewed brief` / `Verified` / 2026-11-29 under same-PR final verification, pending independent review.
- P-2026-04 (Chen–Stratton) is re-reviewed against the 19 November 2026 edition (655 firms, 720,542 workers, January 2021–August 2026), read from a maintainer-supplied text extract. The text now reports coefficients twelve months after adoption: with agents, PRs opened +35.7%, resolved issues +13.7% (marginally insignificant), PR submission-to-merge +1.99 days on a 3.56-day baseline (56.1%; pooled about 31%), with longer waits for a first reviewer comment and longer time after it; formal change requests rise by a marginally insignificant amount, reviewer participation is not reported and Jira bug reports do not rise. The 4 August figures are kept as history.
- README ("about 49% longer" becomes "about 56% longer … twelve months after agent adoption", with the pooled figure), chapters 1–2, the register (E-CHEN-STRATTON, comparison C2, the H0-B edition note, the Code and Review assessments), `REFERENCES.md`, the primary index and the registry citation now use the 19 November edition. Because the registry citation changes, P-2026-04 stays `Needs re-review` / `Needs re-verification` / — until a separate final verification PR.
- COD-1, REV-1 (both parts) and REV-2 keep their verdicts and matrix rows; a conditional proposal on REV-1's review-process component is recorded for the maintainer in the implementation record, not applied. No protocol changed.

## 2026-11-29 — Flow C re-review of P-2025-02 and attempted re-review of P-2026-04 (#158)

- P-2025-02 (METR task horizon) is re-reviewed against arXiv v4 (10 July 2026), now titled *Measuring AI Ability to Complete Long Software Tasks* and published at NeurIPS 2025. The brief records v1–v4 and what changed: title, publication status, an added author, section and appendix numbering, and the doubling estimate (212 days, 95% CI 171–249, in v1; 207 days, 166–240, in v4; still about seven months). The internal-PR scoring result the repository uses (3.5 and 8 minutes per run; all issues faster to score than to complete) is unchanged, now in Appendix C.2.
- Every use of P-2025-02 is re-audited. README, Chapter 2, the hypothesis register (E-METR-Horizon, comparison C8, the Review assessment and claim class D1), the primary index and `REFERENCES.md` now name v4 and its locators; no claim wording or strength changes.
- P-2025-02 keeps `Needs re-review` / `Needs re-verification` / — in this change: the registry now records the v4 identity, and the evidence-state transition gate accepts a changed source identity only with those states. `Reviewed brief` / `Verified` can follow in a separate final verification PR after this change is independently confirmed and merged.
- P-2026-04 (Chen–Stratton): the re-review against the 19 November 2026 edition stopped because the edition could not be read beyond page 32, which excludes the review-process results, coefficients, standard errors and pre-period plots. The source stays `Needs re-review` / `Needs re-verification` / —; the brief records the attempt; README, chapters 1–2, comparison C2, the register and `REFERENCES.md` keep their 4 August 2026 figures, which remain marked as superseded where #146 marked them.
- COD-1, COD-2, REV-1 (both parts) and REV-2 keep their verdicts and matrix rows; the Code and Review cards gain a dated assessment after #158 that says so and why. No protocol changed. Independent review `Confirmed` after two correction rounds; still outstanding are full access to the 19 November Chen–Stratton edition, v4 Appendices H.7–J, and the final verification PR for P-2025-02.

## 2026-11-29 — C1 evidence matrices and verdicts for Code, Review and Test (#146)

- The Code, Review and Test cards in the hypothesis register gain V4 evidence matrices (seven matrices, 60 rows, from 26 sources that were `Verified` when the matrices were written; their current states are listed below) and a dated assessment after #146.
- REV-1's review-process component keeps `Provisional support`: Chen–Stratton and He et al. (enterprise mandate) both show longer review elapsed time with AI or agent adoption, but elapsed time is the only measure the two share; per-reviewer load comes from He et al.'s descriptive organization-level series alone, Chen–Stratton measures the share of workers reviewing, and Chen–Stratton's plots show pre-period movement. Faros and the Linux Foundation survey agree weakly. REV-1's mechanism and consequences part stays `Open`.
- COD-1 keeps `Provisional support`; COD-2, REV-2, TST-1 and TST-2 stay `Open`, with favourable, null and contrary results listed, including component studies that weaken the tested AI review aids (Crupi et al., Kaufman et al., Cihan et al.).
- Cluster-end Flow D audit for the 26 matrix sources, with a claim-to-source trace in the implementation record. Four register sentences are corrected against the briefs (Armesto and Kolb backlog granularity, Chen–Stratton assistant estimates, the Linux Foundation survey population, and the dated `Verified` wording).
- Source Registry and briefs: `report/appendices/mechanism-hypotheses.md` is added to `Current use` for 17 sources, which move to `Needs re-verification` with `Last verified` — until a later final verification (their previous date is already 2026-11-29). Seven sources already used in the register (P-2023-01, P-2025-01, P-2025-03, P-2026-01, P-2026-02, P-2026-03, P-2026-05) carry the proposed final state `Verified`, `Last verified` 2026-11-29, for independent review of this head under the same-PR final verification rule; the state stands only if that review confirms it.
- P-2026-04 (Chen–Stratton): the canonical URL now serves a 19 November 2026 edition with a different sample and different headline estimates, not yet reviewed. Flow C: the source is `Needs re-review` / `Needs re-verification` / `Last verified` —, and its proposed `Verified` state is withdrawn. The register keeps its matrix rows, which describe the reviewed 4 August 2026 edition, and marks those figures as superseded pending re-review.
- P-2025-02 (METR task horizon): arXiv lists versions v2 (30 March 2025), v3 (25 February 2026) and v4 (10 July 2026) after the reviewed v1, which is still served at its own URL; the later versions are not yet reviewed. Flow C: the source is `Needs re-review` / `Needs re-verification` / `Last verified` —, and its proposed `Verified` state is withdrawn. The register keeps its two matrix rows and marks its uses as resting on v1, pending re-review.
- Correction round 1 after the first independent review (`Corrections required`): REV-1 upgrade withdrawn; He et al.'s load and coverage figures labelled as descriptive series; Kaufman et al. `Weak` for REV-2; GitHub's "roughly a third" claim worded as the post gives it; Linux Foundation survey denominators recorded in the brief.
- Correction round 2 after the repeat independent review (`Corrections required`): P-2025-02 reset under Flow C; one stale count in the implementation record corrected; the section locator of a He et al. quote corrected to §III-C.
- No chapter text or protocol changed. Pending independent review.

## 2026-11-29 — Phase 1 Flow A intake, Batch B (#153)

- Register 13 #111 candidates routed "Accept for Flow A" and add evidence briefs, index entries and bibliography entries: P-2023-03 (Kazemitabaar et al.), P-2025-13 (Chen et al.), P-2025-14 (Stray et al.), P-2026-07 (Du et al.), P-2026-08 (Crupi et al.), P-2026-09 (Armesto and Kolb), P-2026-10 (Gardella et al.), P-2026-11 (Singh et al.), P-2026-12 (He et al., enterprise mandate), P-2026-13 (Kaufman et al.), P-2026-14 (Balepur et al.), P-2026-15 (Bergh et al.) and P-2026-16 (Linux Foundation Research survey).
- Candidate D11 (Cihan et al.) is already registered as P-2024-03 and is not registered again; no other candidate duplicates or versions a registered object.
- Each brief records the version read and access route, re-checked quotes, the summary results the source states in text, captions and tables, favourable, null and adverse, with figure-only and chart-only values named as not read, recomputed numbers where possible, and the hypothesis cards it bears on with a direction, for the C1–C4 evidence matrices.
- The first independent review (two parts, `governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md` and `-part-2.md`) returned `Corrections required`; correction round 1 adds omitted results and fixes wording in nine briefs (outcome definition for P-2026-12; Appendix A for P-2026-14, whose COD-1 direction becomes `Context`), five registry rows' wording, one bibliography note and every brief's review-record pointer. A repeat review of the corrected head is pending.
- All 13 are `Reviewed brief` and carry the proposed final state `Verified`, `Last verified` 2026-11-29, for the repeat independent review of the corrected head under the same-PR final verification rule. The state stands only if that review confirms it.
- No report claim, hypothesis card, verdict, evidence matrix, protocol, map or attribution text changed.

## 2026-11-29 — Phase 1 Flow A intake, Batch A (#153)

- Register nine R0-accepted objects (#145) and add evidence briefs, index entries and bibliography entries: S-2023-01 (Böckeler/Thoughtworks), P-2024-02 (DORA 2024), P-2024-03 (Cihan et al.), D-2025-11 (GitHub on code review), P-2025-11 (Faros AI), S-2025-06 (Bain), P-2025-10 (DORA 2025 with the AI Capabilities Model post, one object), S-2025-07 (Patzak/AWS) and P-2025-12 (He et al.).
- Each brief records the version read, the access route and its limits, re-checked quotes, recomputed numbers where possible, and the hypothesis cards it bears on with a direction, for the C1–C4 evidence matrices.
- P-2024-02 stays `Brief in progress`: the DORA 2024 report could not be opened and only its announcement is recorded. P-2025-10 is reviewed for pages 1–51 and both posts; the value stream management chapter stays held.
- The eight `Reviewed brief` sources carry the proposed final state `Verified`, `Last verified` 2026-11-29, for independent review of this head under the same-PR final verification rule. The state stands only if that review confirms it; P-2024-02 stays `Brief in progress` / `Not started`.
- `TERMINOLOGY_AND_ATTRIBUTION.md`, prior statements: the clause saying the sources are cited from the R0 record "until they complete Flow A" is replaced by one naming the five sources registered in #153 with reviewed evidence briefs (S-2023-01, P-2025-11, S-2025-06, S-2025-07, P-2025-10), with a link to the Source Registry, and naming the DORA 2024 report (P-2024-02) as registered with its brief in progress. This synchronizes the approved wording (#145, W2) with the new registry state; the contribution wording is unchanged.
- No report claim, hypothesis card, verdict, evidence matrix, protocol or map changed.

## 2026-11-29 — Contribution wording after the prior-art search (#145)

- `TERMINOLOGY_AND_ATTRIBUTION.md` gains a section on prior statements of the thesis and mechanism, from the bounded R0 search (#145): public statements from at least 2023 that AI coding gains do not reach end-to-end delivery, and no located earlier work that decomposes the thesis into separately testable hypotheses per delivery function.
- The maintainer-approved contribution wording (W2) is recorded there; the contribution list now names the hypothesis decomposition and no longer implies that the whole-system thesis or mechanism is new.
- No source, evidence brief, report claim, hypothesis verdict or protocol changed.

## 2026-11-28 — Verification and review rules V1–V6 (#144)

- **V1:** allow the final `Verified` transition and its `Last verified` date in the content PR when the reviewed head tree becomes the merge tree; after review only a record-only commit may follow, with a recorded diff recheck. A new Main health job runs `tools/merge_tree_check.py` on push to `main`; it applies to every merge commit that introduces a `Verified` transition, including a separate final verification PR. A merge whose tree differs from its PR head fails, and the next PR reverts those states. Squash, rebase and fast-forward merges only warn; a same-PR transition carried by one does not stand and is reverted the same way. The transition gate accepts a changed verified surface that stays `Verified` only with a valid, strictly later verification date, and the trusted Repository Gate fails a PR that introduces a `Verified` transition unless its work record says `independent_review = "Confirmed"`. These are consistency checks, not proof of review.
- **V2:** a research cluster or edition issue may reset a source once at its start and verify it once at its end under Flow D.
- **V3:** the independent reviewer opens the originals, recomputes numbers by script where possible and records model ID and session. A different model in a clean session without the author's notes qualifies. The review-record template gains these fields.
- **V4:** every hypothesis card carries an evidence matrix (source, direction, strength, independence family). Existing cards receive theirs through their owning cluster issue (#146–#149); from adoption on, any assignment of, or change to, a verdict other than `Open` needs one in the same change, a change from another verdict to `Open` also needs one, and a `Plausible — triangulated` verdict without one is invalid. The validator checks every matrix present (registered and unrepeated Source IDs, allowed values, one matrix per hypothesis or split-verdict part, the two-family rule) and rejects any paragraph, list item or table row in a card that names `Plausible — triangulated` (em dash, en dash or hyphen) for a hypothesis ID without a triangulated matrix for that ID. A card is a section whose heading names a hypothesis ID in the register's forms (`H0`, `H1`–`H5`, `H0-A` to `H0-R`, IDs such as `COD-1`, and lower-case-suffix IDs such as `ALT-6a` within the `ALT-6` card); evidence entries such as `E-NBER` are not cards, and matrix labels use the same forms. Stated limits, pinned by a test: a negated mention in a card also fails; text outside a card (including a sub-heading inside one) and other wordings are not checked; a colon ends a sentence and a contrast ID takes the mention; it does not compare with the base. The register points to the format. No matrix is added to existing cards in this change.
- **V5:** checkpoints about 300 words or fewer, with detail in `governance/reviews/`; the live master plan stays within two screens.
- **V6:** every load-bearing claim in a released edition maps to a verdict of at least `Provisional support` or is labelled open.
- No source state, `Last verified` date, report claim, hypothesis verdict or protocol changed. The only report edits are a navigation paragraph in the hypothesis register pointing to the matrix format and its breadcrumb link to the live plan (separate item below). No existing `Verified` state is reset.
- **Separate item, not part of V1–V6:** live-plan references in `AGENTS.md`, `README.md`, `CONTRIBUTING.md`, `governance/README.md`, `governance/hypothesis-evaluation.md`, `governance/issue-workflow.md`, `governance/memory.md` and the breadcrumb of `report/appendices/mechanism-hypotheses.md` now name #143 and keep #84 as the historical record. This is exact synchronization of the maintainer's 2026-11-28 successor decision recorded on #143 and linked from #84.
- Remove committed Python bytecode and ignore it under `tools/` and `tests/`.

## 2026-10-24 — Design Chapter 5 and source-use audit (#133)

- Add a complete Chapter 5 on architectural alternatives, interfaces and invariants, reliability/security/operation trade-offs, shared system understanding, competent ownership, later changeability and justified cost within the existing Part 1 reader path.
- Retain the fictional recovery-policy invariant used in Intent and Requirements, without selecting a real security implementation. Clarify DES-1 and DES-2 remain **Open**, including positive AI substitutes, strong rival explanations and separate adverse/remedy falsifiers.
- Integrate the accepted Agarwal/He/Vasilescu **arXiv v2** repository-month activity/structure estimates with their positive AF activity, distinct exposure cohorts and pre-period/design limitations; reset **only P-2026-02** changed Design use to `Needs re-verification / —` pending independent accepted main and separate final Flow D verification.
- Preserve all reviewed historical report detail and old anchors, keep three canonical report routes, update Part 1 ToC and legacy notice. No other source statuses, protocol, methodology, hypothesis verdict or publisher deployment changed.

## 2026-10-24 — Intent and Requirements opening chapters (#125)

- Add complete report Chapters 3 (Intent) and 4 (Requirements) to the existing Part 1 reader path: selecting valuable problems, distinguishing experiments from production obligations, shared domain meaning and independently grounded acceptance examples.
- Trace the existing INT-1/INT-2 and REQ-1/REQ-2 **Open** hypotheses, beneficial alternatives and separate adverse/remedy falsifiers. Reuse a consistent explicitly hypothetical account-recovery policy across both chapters; do not promote unmeasured harm to empirical fact or introduce a universal release gate.
- Preserve the previously reviewed detailed sections and original anchors byte-identically; update the Part 1 ToC and temporary navigation notice. No added external source, new Flow D source-state change, publisher route or website deployment.

## 2026-10-24 — First two report chapters and their source-use reset (#124)

- Add a thesis-led Chapter 1 on the gap between coding activity and useful delivery, preserving positive NBER and Chen–Stratton findings and competing explanations.
- Add Chapter 2 on the complete SDLC/value chain and Review's distinct quality and competent-ownership functions; preserve every previously reviewed legacy section and anchor during staged migration.
- Reset only P-2026-01/P-2026-04 for new materially changed report uses; earlier source versions, findings and other source records remain unchanged. Synchronize source status only after independent review and accepted actual main.
- Resolve #124 self-review SR-1–SR-6: define SDLC imbalance as a conditional capacity mechanism rather than asserting organizational prevalence; add **changed Review standards / beneficial scrutiny** as a Chen–Stratton alternative; clarify the engineering planning loop, optional ownership check and retained legacy navigation without creating new controls.

## 2026-10-24 — Within-issue session reporting (#136)

- Require each meaningful subtask and deliberate session handoff to reconcile the **owning issue** with real progress, AC evidence and a full priority/dependency-ordered remaining plan.
- Require closing status reports to name the next task **inside the same issue**, completion blockers and the separately sourced #84 cross-issue sequence. Preserve existing approvals, reviews and source-state rules; no new workflow or gate.

## 2026-10-24 — Reader entry and route inventory (#123)

- Replace the public README opening with the approved V2 reader path: audience, bounded evidence, mechanism/alternatives, first action and three principal routes.
- Reset only P-2026-01 and P-2026-04 for changed-use re-verification while preserving source identities, findings, versions and positive/uncertain boundaries.
- Record the 17-chapter heading/anchor inventory and recommend retaining the three stable report routes; no chapter architecture, publisher change or deployment.

## 2026-10-24 — Management expectations and decisions (#100)

- Add seven bounded source assessments and the approved short Chapter 3 documentary comparison.
- Keep H0-C/MKT-1 Open; distinguish messaging, expectations, announced action and organizational observations from unestablished supplier influence and delivery harm.
- Preserve positive findings, human review, #61 corrections and source-family dependence; synchronize references, navigation and RI. No protocol or governance change.


This changelog records selected material changes to the repository's reader-facing argument, evidence model, protocols, content architecture, attribution, citation identity, and governance.

It is not a complete commit ledger. Git history and pull requests remain authoritative for implementation details. [`evidence/SOURCES.md`](evidence/SOURCES.md) remains canonical for source identity and status, and evidence briefs remain canonical for source-oriented review records.

## 2026-10-23 — #111 independent search-review corrections

- Preserved two omitted controlled-study leads, reconciled current candidate editions
  without transferring old results, and repaired question/owner mappings.
- Repaired the repeat-review D48 learning/control mapping and obsolete status labels.
- Recorded the actual whole-search Confirmed acceptance after correction; final merge/main checks are separate.
  No accepted source, report claim, protocol or governance rule changed.

## 2026-10-23 — #110 independent comparison acceptance

- Recorded the separate reviewer’s full acceptance and source-access boundaries.
- Synchronized current independent-review outcomes; retained source histories,
  unchanged findings and nonfinal integration states pending merge/main checks.

## 2026-10-23 — #110 current review-outcome correction

- Corrected seven current brief outcomes from Review unavailable to Corrections
  required after actual separate review; retained all dated source-review history.
- Recorded the reviewer's accepted-source reuse judgment and confirmation of the
  NBER/Chen corrections. Full correction acceptance and final verification remain
  pending; findings, source versions, hypothesis verdicts and protocols unchanged.

## Unreleased

### Added

- Corrected #111's search trace with 18 individually recorded reruns, an ordered
  return ledger and continuation D24–D51. Retained original search history,
  explicit unknowns, contrary/null candidates and the 24-object full-text cap.
  Independent Search Review is still required; accepted research is unchanged.

- Added the #111 bounded discovery packet: frozen questions/strategy, query
  provenance and limitations, 23 screened candidates and provisional routing.
  Independent search access is unavailable; no source status, report claim,
  hypothesis verdict or protocol is changed by the draft.

- Added the #110 comparison of nine accepted source versions against the main
  thesis and relevant alternatives, with a concise synthesis, unchanged scoped
  verdicts and three ranked follow-up questions. Preserved positive, null and
  contrary findings, evidence-family dependence and full-outcome gaps. Changed
  uses follow Flow D; independent acceptance and final verification are pending.

- Added six bounded competing-explanation families to the existing SDLC register,
  with separate net-value and incremental-remedy propositions. Added a shared
  source × hypothesis comparison method and record, including diagnostic evidence,
  non-measurement and uncertainty boundaries. Existing evidence assessments and
  source states are preserved; #110 owns the nine-entry application and #111 the
  finite diagnostic search.

- Added the pinned Shen–Tamkin skill-formation experiment and its source/access
  assessment. Chapter 5, the hypothesis register and README now distinguish lower
  immediate individual learning from favorable observed completion and uncertain
  mean time. HUM-1 receives provisional support only for the immediate-learning
  component; durable/shared capability, the proposed mediator and remedies stay
  open. The percentage discrepancy and exploratory-pattern limits remain visible.

- Added the pinned August 2026 Chen–Stratton firm-production brief, published-value
  calculations and bounded comparison with the accepted September NBER revision.
  Positive coding, uncertain completion, review-process changes, observational
  limits and unmeasured quality/ownership remain distinct.

- Added a bounded claim graph with assumptions, alternative outcomes, falsifiers and proposed #54 measurements; a pinned METR v1 source assessment and a non-load-bearing methodology record with unresolved original-book access.

- Added distinct original-survey briefs for McKinsey, Deloitte Q4 and Stack Overflow, a Microsoft FY25Q2 documentary record, separate personal Horn posts and bounded legacy/commentary/anecdote dispositions for #61.

- Added seven cost-source briefs, original market/budget sources, a historical accounting appendix and an explicitly hypothetical cash/capacity sensitivity model with reproducible inputs/results and boundary tests.

- Added separate GitClear quality/output briefs from the full original PDF and embedded report, with exact denominators, sampling/windows, access provenance and internal-reporting discrepancies.
- Added pinned Xu v3 and Agarwal v2 briefs with methods, exact table locators, positive/null findings, uncertainty, publication boundaries and an occurrence/placement trace for #58.
- Added separate source-oriented briefs for Peng's Copilot experiment, METR's early-2025 productivity experiment and its February 2026 follow-up, with exact versions, outcome definitions and uncertainty.
- Added this repository changelog and a dedicated content-synchronization playbook.
- Added a reviewed documentary project-provenance record covering the 2026-01-05 DOU precursor and discussion, the 2026-02-06 GitHub repository creation timestamp, and the 2026-02-10 explicit Subprime Code publication.

### Changed

- Rewrote the main reading path in plainer language: README, thesis and ALT
  explanations, report argument, evaluation guide, comparison template and key
  glossary definitions. The ALT overview now explains which questions challenge
  the proposed problem, which offer other explanations of data, and which test
  overall benefit or the value of a remedy. Scientific meanings, source results,
  verdicts, stable links and procedural requirements are preserved. This is the
  #88 language pass; its broader edition and the #110 comparison remain separate.

- Extended canonical AGENTS and applicable review, audit, discovery, independent
  review and intake procedures to compare relevant explanations consistently.
  Added concise reader/contributor routes and definitions without a new source
  flow, registry, status, approval layer or required favorable verdict.

- Made README a direct entry to the SDLC rebalancing thesis, full user-outcome and
  economics loop, Review quality/ownership functions and all main artifact families.
  Integrated the approved #87 firm evidence in Chapters 1/5/7 and the hypothesis
  register: retained H0-A/COD-1 and attenuation's provisional scope, added provisional
  support for REV-1's observed process component, and kept causal capacity,
  quality/ownership consequences and remedies open. Prior assessments are preserved;
  source verification follows separate accepted-main completion.

- Expanded the existing mechanism appendix into the canonical full-SDLC hypothesis
  register: explicit H0, eleven function/outcome inventories, separate adverse and
  remedy tests, user outcomes and lifecycle economics, and preserved H1–H5 history.
  Review includes quality and competent shared ownership. Existing evidence is
  mapped with scoped starting verdicts and unmeasured outcomes; changed uses follow
  Flow D reset and separate accepted-main verification. Added direct navigation and
  clarified the terms SDLC imbalance and rebalancing. The full readable rewrite and
  further source studies retain their own issues under the live plan.

- Reconciled the original C01–C33 audit against accepted corrections and retained
  explicit source-access gaps. Clarified that disposable code can have durable
  data/operational effects requiring the existing risk and ownership boundary;
  aligned the organizational diagram with admitted stage demand. Corrected README
  coverage descriptions and the omitted Markus README use; that affected source
  follows a separate integration reset, audit and merged-state verification.

- Replaced unsupported industry-collapse quantities, vendor motive/exoneration claims, biology analogies and legal verdicts with conditional scenarios and observable limits. Neutralized report headings and the Protocol4 display title, retained source findings and positive/mixed outcomes, and clarified proposed protocol benefits without changing controls. Sol implementation and final Astra analytical acceptance are recorded separately under #64.

- Astra's #64 review made debt-risk confidence explicitly conditional, separated recovery from demonstrated benefit and local triggers from predicted outcomes, and scoped the propagation and incentive tests. Disclosure examples now distinguish comparisons from causal claims; incident diagrams identify factors to investigate rather than presuming causes. Source findings and operational gates remain unchanged.

- Reconstructed the delivery mechanism as a conditional hypothesis using admitted work, effective capacity, variation and work/release policies. Consolidated the September NBER synthesis in Chapter 1, retained positive releases, exact cumulative/incremental limits, sample/specification sensitivity and historical May/July records, and reset changed source identities. Replaced the horizon/liability conflation, labeled the AI-review thought experiment and protocol templates, and corrected the throughput example. Astra corrections distinguish verification demand from net effort, independent exposure from queue accounting, absent triggers from disconfirmation, and useful adaptation from harm. README confidence/arrows, Protocol2/4 implications and uncalibrated Part3 scenario rankings are aligned; wider rhetoric remains #64. Exact review and final verification are recorded separately in #63.

- Refreshed terminology/project provenance with separately dated current access results and preserved historical observations. Replaced assumed independent convergence with unresolved development relationships; separated GitHub creation from historical public visibility and removed the unsupported citation release date. External titles and unresolved originals remain explicit.

- Corrected adoption/EBIT/high-performer definitions, selected-initiative ROI expectations, supplier run-rate scope and review-time attribution. Preserved positive/mixed survey outcomes, removed unsupported multipliers and bounded the dependent adoption-pressure/review scenarios and the protocol capacity diagram/conclusions. Astra review additionally aligned the concluding adoption/outcome measurement advice, bounded the disposable-prototype example and moved SoftwareSeni to discovery/correction records. Retired moving/derivative and decorative citations with an occurrence/orphan trace; source verification remains separate from issue disposition.

- Rebuilt the Chapter 2 cost argument around exact fiscal/accounting scope and conditional comparison; withdrew unsupported universal transformation ranges, platform budgets and timing. Addressed Astra's #60 findings by making the relying Chapter 3 argument and Part 2/3 cost reprises conditional, correcting the quality comparator and explicitly excluding avoided baseline cash from the optional model. Independent acceptance and final integration state are recorded in the #60 review history.

- Completed the two GitClear integration audits after independently Confirmed correction review and checked PR #70 default-branch integration; retained original-source discrepancies as explicit limits.

- Separated GitClear's historical operation/clone sample from developer-output cohorts; corrected clone year/units and composite arithmetic, retained positive output, and bounded the relying staffing, maintenance, context and review-automation conclusions. Source inconsistencies are disclosed rather than silently reconciled.
- Completed Xu/Agarwal integration verification after independently Confirmed corrections merged in PR #68 and the exact default branch passed acceptance; source-specific design, edition and reporting uncertainties remain explicit.
- Corrected Xu's OSS sample, activity-quartile and review/rework units; preserved positive project activity and the uncertain core review-count result. Separated Agarwal's AF/IF repository-month effects from per-feature debt, functional correctness and measured cognitive-load claims; replaced the relying cross-study chain with a conditional scenario.
- Completed the three bounded productivity-source integration audits after independent correction review and checked default-branch integration; each source retains its publication, selection, measurement and generalization limits.
- Rebuilt Chapter 1's task-time comparison around bounded positive and negative findings; corrected Peng's randomized/completer counts and time unit, retained METR's tool/date limits, separated the later unreliable magnitude estimate, and removed universal slowdown/seniority conclusions from the relying summaries. Broader source and tone audits remain separate work.
- Restructured the README around Quick Start, Key Takeaways, and a repository map; reduced duplicate navigation and artifact-flow explanation while preserving the Claim confidence map, Evidence Map, Crisis Map boundaries, operational control stack, and the bounded `P-2026-01` evidence summary.
- Expanded the Doctrine's map principles so reader summaries and visualizations preserve claim class, scope, uncertainty, attribution, and source boundaries.
- Corrected the terminology-provenance record for Richard Ewing to include a currently accessible 2025-11-12 Ewing-attributed syndication surface, the current April 2025 origin claim, the conflicting March 2026 publications-catalog date, and the previously recorded 2026-05-01 article; the April 2025 origin remains recorded as claimed but not independently verified.
- Separated phrase provenance from the public lineage of this repository's own analysis and exposed the bounded precursor → discussion → repository → publication chronology at the reader entry point without adding a coinage, copying, or legal-priority claim.

### Governance

- Added complete SDLC-node outcome assessment, including Review as both quality
  and ownership, actual baselines, functional substitutes, tradeoffs, symmetric
  hypothesis tests and scoped evidence verdicts. Existing source states remain
  distinct; adoption of the method does not assign new research verdicts.
- Adopted the maintainer's one-issue cycle: implement, independently review,
  validate, merge and verify main; then reread/revise master plan #84, show the
  next proposed issue/scope and wait for explicit approval before starting it.
  Synchronized contributor, source-review, issue/PR and handoff procedures in #85.

- Made the existing live issue/PR/main/CI/source-state handoff check explicit and discoverable through RI; local index freshness remains distinct from a dated live-status observation.
- Adapted selected author-site controls: stable acceptance IDs with exact-source evidence, bounded dated handoff, RI inventory/task-context routes and asset-byte freshness. Clarified occurrence-level source/number/placement review and neutral, falsifiable criticism; canonical source states and merge/verification gates remain unchanged.
- Kept RI tests independent of historical research-verification states; a source reset invalidates stale context and is reproduced on rebuild without changing canonical source state rules.

- Added canonical issue intent with focused clarification, PR/commit checks against it, reviewed research-impact reports, linked PR/issue completion records and cross-repository routing. Added a bounded deterministic Repository Intelligence navigation adapter with source/config/producer freshness; source states and verification rules are unchanged.

- Added a mandatory content-synchronization assessment and explicit changelog decision for substantive repository changes.
- Added a non-blocking executable repository contract, standard-library validator and tests, five-class Source Registry parser including the canonical dataset section, inactive-Markdown filtering, and diagnostic Main health workflow.
- Added the governed PR template, machine-readable work records, changed-path classification and synchronization matrix, critical-deletion protection, and trusted Repository Gate workflow.
- Added evidence-brief front matter, registry-to-brief synchronization, Current-use path validation, source-state transition checks, and executable Verified/Confirmed/date invariants.

## 2026-08-03

### Added

- Added the [Repository Scope](SCOPE.md) and [Repository Artifact Model](ARTIFACT_MODEL.md), with synchronized reader and contributor entry points ([PR #34](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/34)).
- Added the [Repository Doctrine](DOCTRINE.md) and canonical [Glossary](GLOSSARY.md), clarifying claim classes, evidence boundaries, protocol principles, and recurring terminology ([PR #33](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/33)).

### Changed

- Added bounded terminology-provenance records, clarified attribution boundaries, and corrected repository citation metadata ([PR #32](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/32)).

## 2026-07-27

### Evidence

- Established the Evidence Library taxonomy and evidence-brief standard, added the canonical Source Registry, and separated evidence review from repository-wide integration verification ([PR #5](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/5), [PR #15](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/15), [PR #16](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/16)).
- Added and integrated the *Writing Code vs. Shipping Code* evidence brief, then rebuilt and independently verified its bounded use in the Crisis Map and repository argument ([PR #6](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/6), [PR #7](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/7), [PR #28](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/28), [PR #30](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/30)).

### Added

- Reworked the four operational protocols into an engineer boundary, team control loop, public evidence and disclosure protocol, and organizational control model, then integrated them as one control stack ([PR #10](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/10) through [PR #14](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/14)).

### Changed

- Added and refined the Evidence Map, separating evidence classification from the Claim confidence map and from repository synthesis ([PR #8](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/8), [PR #9](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/9)).

### Governance

- Established explicit source workflows, independent review, human escalation, workflow evolution, evidence discovery, source-state governance, and the compact `AGENTS.md` router with mandatory playbooks ([PR #18](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/18), [PR #20](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/20) through [PR #25](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/25), and [PR #31](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/31)).

## Maintenance rule

Every substantive pull request must make an explicit changelog decision:

- **Updated** — when the change materially affects readers, contributors, evidence interpretation, major claims or maps, protocols, repository architecture, attribution, citation identity, or governance.
- **Not required — reason** — when the change is mechanical or does not materially alter repository behavior or reader understanding.

Do not add entries merely for spelling, formatting, final-newline fixes, broken-link repair, navigation-only maintenance, or internal refactoring with no material reader or contributor effect.

Use [`governance/content-synchronization.md`](governance/content-synchronization.md) for the complete assessment procedure.
