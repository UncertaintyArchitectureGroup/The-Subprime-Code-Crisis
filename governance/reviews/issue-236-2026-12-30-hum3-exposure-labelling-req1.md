# Issue #236: REQ-1, P-2025-16, the two labelling reports and the task text (2026-12-30)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This file is part of the [labelling record](issue-236-2026-12-30-hum3-exposure-labelling.md), which compares the two reports and says what follows from them. It holds, for the row of P-2025-16 in REQ-1, the report of labeller A (`claude-sonnet-5-6`) and that of labeller B (`claude-opus-5-6`) as each session returned them, and the task text. No line of a report was changed. The labels here are each labeller's own; the matrix holds the current ones. File paths that begin with `/tmp/` name working directories that are not kept.

# Labeller A (`claude-sonnet-5-6`)

**Direction labelling: REQ-1, causal matrix, P-2025-16**

Role: `strength-rater`, direction labelling (#236), read-only. Scope: one pair; nothing edited. My model is `claude-sonnet-5-6`, not the author's `claude-fable-5-2`.

## 1. Table

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2025-16 | REQ-1 | Not informative | mixed-results | The label rests on the quality of AI drafts against the analysts' 19 stories (brief, "Directly observed findings": Table II and Table I), which is the named neighbour "rated quality of a draft", not the outcome. All three exposure elements are measured and none is missing, and I read the setting (one real feature in one company project) as inside the population. In the hypothesis's direction: rejection rate is higher for all three models, language clarity is lower for all three, and GPT-3.5 has more syntactically defective stories. Against it: GPT-4o is above the analysts on four of the five semantic criteria, and GPT-4o and Llama have fewer defective stories; none of these comparisons is tested, so the point estimates give the directions. These are results on one named neighbour pointing in different directions, and no earlier code in the order applies (there is a measure, the exposure is measured, and it is not another part). |

## 2. Results considered

The record's outcome is "direct, semantic errors or semantic rework in the implementation and generated tests per assigned change, from clarification through acceptance and a defined post-release window". The brief reports **no result on it**: "The comparison is of documents, not of what was later built from them."

The neighbours are "rated quality of a draft, perceived alignment, drafting time or cost, detection of ambiguity in a document, self-reported practice." "For" means in the hypothesis's predicted direction (AI drafts worse); "against" means AI drafts as good or better. Locations are in the brief.

| # | Measure and field | Comparison | Location | Test or interval | Direction |
| --- | --- | --- | --- | --- | --- |
| 1 | Coverage of analyst stories by manual mapping; some (three named) covered by no model. It is mainly the exposure (element 2), and at most draft completeness | Model stories against analyst stories | Findings, "Coverage" | None | No outcome direction taken; if read as draft quality, for |
| 2a | Share of stories with at least one syntactic defect (AQUSA); read as draft quality | GPT-3.5 53.85% (7/13) against analysts 37% (7/19) | Table I | None | For |
| 2b | Same | GPT-4o 10% (2/20) against 37% | Table I | None | Against |
| 2c | Same | Llama 7.14% (1/14) against 37% | Table I | None | Against |
| 3a | Rejection rate (share of stories scored 1 on any criterion); rated quality of a draft | GPT-3.5 23.08%, GPT-4o 20%, Llama 28.57% against analysts 15.79% | Table II | None | For, all three |
| 3b | Language clarity | 2.46, 2.4, 2.36 against 2.62 | Table II | None | For, all three |
| 3c | Feature specificity | GPT-3.5 2.31, Llama 2.21 against 2.38; GPT-4o 2.4 | Table II | None | For (GPT-3.5, Llama); against (GPT-4o, marginally) |
| 3d | Rationale clarity | GPT-4o 2.95 against 2.92 | Table II | None | Against (marginally); other models not recorded |
| 3e | Problem orientation | GPT-4o 2.9 against 2.85 | Table II | None | Against (marginally); other models not recorded |
| 3f | Internal consistency | GPT-4o 2.95, GPT-3.5 3 against 2.77 | Table II | None | Against; Llama's value is given only as its printed average, 2.86, which the brief says equals its consistency score |
| 3g | Mean of the five criteria (the brief's recomputation) | Analysts 2.71, GPT-4o 2.72, GPT-3.5 2.69, Llama 2.60 | Derived calculations | None | Level or against (GPT-4o); for (the other two) |
| 4 | Redundant, fragmented or less detailed documents; "outputs often require manual refinement to bridge gaps in completeness and usability" | Models described among themselves; no measured comparison with analysts | Findings, "Documents" (§V-A) | None | None (no comparison) |
| 5 | One analyst's assessment: stories lack specificity, the FDS (functional design specification) lacks technical depth, acceptance 3 or 4 of 5; draft quality or perceived alignment | Level only; no threshold in the record | Findings, "Analyst's assessment" | None | None taken. The criticism is where the source reads the drafts as short of direct use, but it has no comparison and no agreement threshold |
| 6 | Estimated drafting time saving of 10% to 15%; drafting time. No time was measured | One analyst's estimate against current practice | Same bullet | None | None taken; the record does not say which direction on drafting time is predicted |
| 7 | Model cost €3.60, €24.80, €11.80; drafting cost | Between models only; no analyst cost | Table IV | None | None (level without a comparison) |

### Exposure, element by element (entry of 2026-12-29)

1. **"requirements or specifications drafted quickly with AI assistance": measured.** The models "produced user stories, an Epic document and one functional design specification (FDS) per story". The entry says "A draft written by a model counts as drafted quickly".
2. **"intent or domain assumptions left unresolved": measured.** "Some analyst stories were covered by no model (the text names three). The authors attribute this to tacit analyst knowledge absent from the input documents". This fits the entry's reading of "A gap in a draft that the source itself reports as one and that is found by comparing it with an independent statement of what was wanted".
3. **"the mistaken assumptions identified independently, before downstream failures are scored": measured.** The reference is "The 19 user stories the company's analysts wrote for the same feature". No downstream failure is scored, and the entry says such a source "meets 'before'".

**Conditions compared (results 1 to 3).** The AI drafts have the exposure. The analysts' stories were not drafted with AI, so they lack element 1, and the rule allows the other condition to lack an element without measuring it there. The conditions therefore differ. This also matches "the actual requirements practice on comparable changes". Comparisons between models (results 4 and 7) are not a contrast in the exposure. Results 5 and 6 are a level or an estimate, not two measured conditions.

### Setting

The record's population is "assigned changes of similar domain and risk whose requirements or specifications are drafted quickly with AI assistance." The brief says "Fincons Group, an IT consultancy of about 2,000 staff; one project (AllRights, digital rights management) and one feature ('Availability'), chosen as of 'intermediate complexity'", with real elicitation inputs and analyst-written requirements for the same feature. I read this as inside. The brief does not use the words "assigned change", and the drafting was a study exercise rather than the team's delivery practice.

## 3. Subgroups

The code rests on results split by model and by criterion. There are three models and five semantic criteria, plus the rejection rate and the syntactic defect share. The brief records no correction for these multiple comparisons and no test or interval ("no intervals or tests"). It does not record the other two models' values on rationale clarity or problem orientation.

## 4. Favours / does not favour / no result

P-2025-16: **no result on the outcome; split on the neighbour**, so it falls wholly under neither "favours" nor "does not favour". The "Prediction" field reads "unresolved assumptions pass into implementation and generated tests and raise semantic rework. The card states no size." Nothing here measures implementation, tests or rework.

## 5. Hard pairs

**P-2025-16.** I considered two other labels.

- **Consistent (`neighbour`).** This would follow if the rejection rate, higher for all three models, were taken as the one summary of rated quality. I did not take it that way, because the record names no summary measure, and the criterion scores and defect counts are results on the same neighbour with their own comparisons.
- **Weakens.** This would follow if the setting were judged outside the population or not placed in it. The results for the hypothesis would then be `outside-population` on their own, would not count toward `mixed-results`, and the results against it (GPT-4o's scores, fewer defects) would stand. It would also follow if the small untested differences for the hypothesis were discounted, which the rules do not allow unless the source calls them negligible.

What the rules and the record leave open:
- which direction on each neighbour is the predicted one (the 2026-12-29 entry says so itself);
- whether a tool-counted syntactic defect is a "rated quality of a draft" (the label does not depend on this, since Table II splits without it);
- how to combine several criteria and several models within one neighbour;
- whether a study drafting requirements for an already specified feature counts as "assigned changes".

## 6. What I could see of earlier judgments

None of these states the row's direction, code or strength outright, and none decided the label. All are in the brief copy unless noted.

- The findings heading "**Semantic quality (Table II; mixed).**" still carries the word "mixed", which is close to my code.
- "Repository interpretation" says "better form ..., no better meaning ... and gaps wherever the needed knowledge was not written down", which leans toward a reading of direction.
- The "Source strength" section gives "descriptive; four major concerns (selection, confounding, precision, conflict of interest)", from which a strength could be derived. Its conflict item also says the mark applies "whatever the direction of the results".
- "Repository locations" says rows exist in the REQ-1 matrices, with the labels removed.
- The 2026-12-29 record entry says it was written with "the labels of the same day known" and that a linked table shows which rows another reading would treat differently. I did not follow the link.
- Background given to me at launch holds two notes of decision-card choices from the coordinator session, about allowing one more comparison of descriptions. They say nothing about how any row was labelled, and I have no other knowledge of that.

## 7. Unclear, missing or contradictory

- The record names rivals "improved examples, domain support, scope selection and better baseline checks" without an ID or a prediction. This does not affect a `Not informative` row.
- The record gives no direction for its neighbours and no meaningful size.
- The rules say how to read a neighbour that names two quantities, but not one neighbour measured by many criteria or across several treatment arms.
- The brief says both that the LLM made the input summary and that the raw input "had to be summarized manually".
- The brief says the printed "Avg" column is wrong for the three models, and that the analysts' criterion means fit 13 scored stories better than 19.
- The brief notes that the authors' "GPT4 performs better" claim conflicts with Table II on internal consistency.
- I found no point where the task text differs from the record or the rules.

## 8. What I read

All under `/tmp/lab236r7-req1-a`:
- **In full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `.claude/agents/strength-rater.md`, the `evidence/SOURCES.md` extract, and `evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md`.
- **Pre-registration record** (`governance/reviews/issue-147-2026-12-16-c2-preregistration.md`): the whole file came up in one read. I used only the opening paragraphs, "REQ-1" and "Post hoc changes".
- **`governance/hypothesis-evaluation.md`:** "Compare explanations", "Consistent and Not informative" and "Coherence line" in full; otherwise only the heading list.
- **`governance/templates.md`:** only the start-of-work declaration.
- **Skill:** `validator-pitfalls`, as supplied in my context.
- **Search:** I searched the rule files for the Source ID, the author's name and "REQ-1", with no hits.
- **Not opened:** nothing outside the directory, no linked files and no original source.

## 9. Model ID

`claude-sonnet-5-6`

# Labeller B (`claude-opus-5-6`)

# Direction labelling, REQ-1, pair P-2025-16

## Working steps, written before the label was chosen

**Step 1. Results.** Listed in full under section 2 below.

**Step 2. Exposure.** The record's field: "fast drafting that leaves intent or domain assumptions unresolved, with the mistaken assumptions identified independently before downstream failures are scored." The entry of 2026-12-29 (#236, after step 5) lists three elements, "all needed":

- **Element 1, "requirements or specifications drafted quickly with AI assistance": measured.** Brief: "GPT-3.5-turbo, GPT-4o and Llama-3-70B, temperature 0.2, were given a summary of the elicitation documents (two presentations and meeting minutes) and the company templates, and produced user stories, an Epic document and one functional design specification (FDS) per story." The entry says: "A draft written by a model counts as drafted quickly; its time need not be measured." So the brief's "No time was measured" does not remove this element.
- **Element 2, "intent or domain assumptions left unresolved": measured.** Brief: "Some analyst stories were covered by no model (the text names three). The authors attribute this to tacit analyst knowledge absent from the input documents: 'if the initial documents do not provide clear and sufficient information, none of the models can generate the corresponding user stories'." The entry says: "A gap in a draft that the source itself reports as one and that is found by comparing it with an independent statement of what was wanted counts as a mistaken assumption." The independent statement is "The 19 user stories the company's analysts wrote for the same feature."
- **Element 3, "the mistaken assumptions identified independently, before downstream failures are scored": measured.** The gaps were found by "Manual mapping of generated stories to analyst stories", and the analysts, not the models, wrote the reference. No downstream failure is scored: "The comparison is of documents, not of what was later built from them." The entry says: "A source that scores no downstream failure meets 'before'."

**The conditions compared.**
- The two conditions are the model drafts and the analysts' stories for the same feature. They differ in element 1, because the analysts' stories are not model drafts.
- By the rule, "Where the exposure has several elements, the conditions differ where they differ in at least one", and the condition with the exposure (the model drafts) has all three elements measured.
- The differences in Table I and Table II therefore give a direction.
- The analysts' stories also match the record's comparator: "the actual requirements practice on comparable changes."

**Step 3. Setting: inside the population.**
- The record: "assigned changes of similar domain and risk whose requirements or specifications are drafted quickly with AI assistance."
- The brief: "Fincons Group, an IT consultancy of about 2,000 staff; one project (AllRights, digital rights management) and one feature ('Availability'), chosen as of 'intermediate complexity'."
- Both conditions specify the same feature, so domain and risk are the same.

**Step 4. Choice.** `Not informative`, `mixed-results`.

## 1. Table

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2025-16 | REQ-1 | Not informative | mixed-results | The label rests on model drafts compared with the analysts' 19 stories for the same feature, on the neighbour "rated quality of a draft"; the source has no measure of the direct outcome (semantic errors or rework in the implementation and generated tests). In the predicted direction, the semantic rejection rate is higher for every model (Table II: analysts 15.79%, GPT-3.5 23.08%, GPT-4o 20%, Llama 28.57%). Against it, GPT-4o's criterion scores are at or above the analysts' on four of five criteria (Table II: rationale clarity 2.95 v 2.92, problem orientation 2.9 v 2.85, internal consistency 2.95 v 2.77, feature specificity 2.4 v 2.38), and two of three models have fewer stories with a syntactic defect (Table I: analysts 37%, GPT-4o 10%, Llama 7.14%). No test or interval is reported, so point estimates give the direction for either sign; all three exposure elements are measured and none is missing, and the setting (one real feature in an IT consultancy, same feature in both conditions) is inside the population. `no-measure`, `no-exposure` and `other-part` do not fit, and `mixed-results` comes before `null-imprecise` in the order, so it is the one code. |

## 2. Results considered

**P-2025-16**

1. **Semantic rejection rate** (share of stories scored 1 on any of five criteria).
   - Measure: neighbour "rated quality of a draft".
   - Comparison: each model against the analysts' stories, same feature. Location: Table II.
   - Result: analysts 15.79% (3 of 19), GPT-3.5 23.08% (3 of 13), GPT-4o 20% (4 of 20), Llama 28.57% (4 of 14).
   - Test or interval: none ("no intervals or tests").
   - Direction: all three models worse, so in the predicted direction. The brief notes that the rates "differ by one or two stories".
2. **Semantic criterion means, GPT-4o against the analysts.**
   - Measure: neighbour "rated quality of a draft". Location: Table II.
   - Result: rationale clarity 2.95 v 2.92, problem orientation 2.9 v 2.85, internal consistency 2.95 v 2.77, feature specificity 2.4 v 2.38; language clarity 2.4 v 2.62.
   - Test or interval: none.
   - Direction: four criteria against the prediction, by small amounts; language clarity in the predicted direction. The mean of the five, recomputed in the brief, is level (2.72 v 2.71).
3. **Semantic criterion means, GPT-3.5 and Llama against the analysts.**
   - Measure: neighbour "rated quality of a draft". Location: Table II.
   - Result: language clarity 2.46 and 2.36 v 2.62; feature specificity 2.31 and 2.21 v 2.38; GPT-3.5 internal consistency 3 v 2.77. Llama's internal consistency is not given as such; the brief says its printed average, 2.86, equals it. The other two criteria are not given for these models. The recomputed means are 2.69 and 2.60 v 2.71.
   - Test or interval: none.
   - Direction: mostly in the predicted direction; internal consistency against it.
4. **Stories with at least one syntactic defect** (AQUSA tool).
   - Measure: quality of a draft, scored by a tool. I read it as the neighbour "rated quality of a draft"; see *Hard pairs*.
   - Comparison: each model against the analysts. Location: Table I.
   - Result: analysts 7 of 19 (37%), GPT-3.5 7 of 13 (53.85%), GPT-4o 2 of 20 (10%), Llama 1 of 14 (7.14%).
   - Test or interval: none.
   - Direction: GPT-3.5 in the predicted direction; GPT-4o and Llama against it.
5. **Coverage of the analysts' stories.**
   - Comparison: manual mapping to the 19 analyst stories. Location: §V for the measure and Figures 3–5 for the mappings; the brief gives no finer locator.
   - Result: some analyst stories were covered by no model (three named); no rate is in the copy.
   - Test or interval: none.
   - I used this as the measure of exposure elements 2 and 3, not as an outcome. Counted as draft quality it would be in the predicted direction, and the label would not change.
6. **Description of the documents.**
   - GPT-3.5 redundant, GPT-4o sometimes fragmented one feature across stories, Llama less detailed; "their outputs often require manual refinement to bridge gaps in completeness and usability" (§V-A).
   - No comparison with the analysts' documents, so no direction.
7. **One analyst's assessment** (interview and acceptance questionnaire).
   - Generated stories lack "specificity on the concrete functionality to be implemented"; the FDS lacked technical depth for direct use; acceptance scores 3 or 4 of 5.
   - A level at one time, with no comparison group and no threshold in the record, so no direction.
8. **Drafting time.**
   - Measure: neighbour "drafting time or cost". One analyst's estimate that drafting "could result in time savings of 10% to 15%"; "No time was measured."
   - A forecast by one person, not a measured comparison. The record also does not say which direction of this neighbour is predicted. No direction taken.
9. **Model cost** (Table IV).
   - Measure: neighbour "drafting time or cost". €3.60 (GPT-3.5), €24.80 (GPT-4o), €11.80 (Llama).
   - No comparison with the analysts' cost, so no direction.
10. **Direct outcome** (semantic errors or rework in the implementation and generated tests).
    - Not measured. The brief lists "quality of software built from generated requirements" and "rework caused by generated requirements" under what the source does not establish.

## 3. Subgroups

**P-2025-16.** The code rests on results by model and by criterion.
- Three models were each compared with the analysts, on one tool-based defect measure, one rejection rate and five semantic criteria. The source gives no pooled estimate over the models.
- The brief records "no intervals or tests", so there was no test to correct. It does not say anything about a correction for multiple comparisons.
- The brief gives all five criteria against the analysts for GPT-4o only.

## 4. Favours / does not favour / no result

**P-2025-16: does not favour as a whole (mixed).** There is no result on the outcome itself. On the neighbour "rated quality of a draft", the rejection rate goes in the direction of the "Prediction" field for all three models. GPT-4o's scores on four of five criteria, and the syntactic defects of two of three models, go against it.

## 5. Hard pairs

**P-2025-16.**

- **Other label considered: `Consistent`, Reason `neighbour`.**
  - It would follow if the rejection rate were taken as the source's one overall semantic result. The authors do stress that the analysts' stories "obtained the smallest rejection rate".
  - What decided against it: `mixed-results` asks for "two results, each with its own comparison, that point in different directions", and Table II itself has such results against the prediction. With no test, "the point estimate gives the direction, for either sign".
  - The favourable result would not be `Not informative` on its own, so it does count towards `mixed-results`.
- **Other label considered: `Weakens`.** It would need the contrary results to stand without a favourable one. The rejection rate is favourable for every model, so they do not.
- **Other code considered: `null-imprecise`.** The differences are one or two stories, or a few hundredths of a point. But no test is reported, the brief records no statement by the source that they are negligible, and `mixed-results` comes first in the order.
- **What the rules leave open.**
  - The rejection rate and the criterion means are two summaries of the same ratings. The rule on disagreeing analyses of one contrast covers tested analyses only. It does not say what follows when two untested summaries of the same ratings disagree. I took the general `mixed-results` rule as the closest.
  - It is open whether a tool-based syntactic defect count is "rated quality of a draft". The label does not depend on it, because Table II alone is mixed.
- **Population.** If someone read the setting as not placed in the population, because the brief does not say the feature was an "assigned" change to be built from these drafts, the code would still be `mixed-results`, which comes before `outside-population`.

## 6. What I could see of earlier judgments

None of these decided the label.

- **Brief, *Directly observed findings*, third item:** the heading still reads "Semantic quality (Table II; mixed)." The word "mixed" may be the author's reading of the direction, and it matches my code. I did not use it; the label follows from the Table II figures.
- **Brief, same section:** "[passage removed]" marks in the headings of *Coverage* and *Syntactic defects* show that a direction word probably stood there, not which one.
- **Brief, end of *Repository interpretation* and *Repository locations using the source*:** two more removed passages, and the sentence that REQ-1 has rows and a dated assessment using this source. No label is visible.
- **Brief, *Repository interpretation*:** "better form (…), no better meaning (…) and gaps wherever the needed knowledge was not written down". This is a reading of the results, not a label.
- **Brief, *Source strength*:** the checklist marks and "four major concerns" are visible. No strength per hypothesis is shown, and I did not use them.
- **Record, entry of 2026-12-29 (after step 5):** it says that labels "of the same day" existed and that a table shows which rows another reading would treat differently. It names no row in the copy. One passage is removed at the end of "How they are read".
- **Background given to me:** it held no label or rating of this row and nothing another model said about it. It included two decision-card choices about allowing one more check of descriptions.
- **Task folder:** when I read the task file I also listed its folder and saw the names of the other task files (mechanism, premise, remedy, and the "a" version of this one). I opened none of them.
- **Same model as the entry's author:** the entry that lists the exposure elements says it was written by `claude-opus-5-6`, which is my model. I have no memory of that session. The rows were written by claude-fable-5-2, which I am not.

## 7. Unclear, missing or contradictory

- **No predicted direction for the neighbours.** The record says so itself: "The field names five and does not say for each which result is in the predicted direction." I read worse rated quality of the AI drafts than of the analysts' stories as the predicted direction. The basis is "Prediction" ("unresolved assumptions pass into implementation and generated tests and raise semantic rework") and "Falsifier" ("lower semantic-error or rework rates with clearer assisted specifications"). For "drafting time or cost" I could not derive a direction.
- **Overlap of exposure and neighbour.** Missing content in a draft is both the measure of element 2 and a possible sign of draft quality. The rules do not say that one result may not serve as both. I used it only as exposure.
- **Untested, disagreeing summaries of one set of ratings.** Not covered by the rules; see *Hard pairs*.
- **Removed passage in the entry on the elements.** It follows directly after "A source that scores no downstream failure meets 'before'." I cannot tell whether it held anything that affects how the elements are read.
- **Rivals without an ID.** "improved examples, domain support, scope selection and better baseline checks" have no stated prediction in the record. This did not matter here, because a `Not informative` row names no rival.
- **Oddities in the source that the brief records.**
  - The "Avg" column of Table II is wrong for the three models.
  - The authors' statement that GPT-4o is best on all criteria but language clarity conflicts with GPT-3.5's internal consistency score.
  - The analysts' means fit 13 scored stories better than 19.
  - The paper says both that the LLM made the input summary and that it "had to be summarized manually".
  - I relied on the separate criterion scores, not on the printed averages.
- **Task text against record and rules.** I found no difference.

## 8. What I read

All in `/tmp/lab236r7-req1-b`, apart from the task file.

**In full:**
- `/tmp/s177h/p236/step7/tasks/label-req1-b.txt`
- `.claude/agents/strength-rater.md`
- `.claude/skills/validator-pitfalls/SKILL.md` (its text was loaded with my task; in the directory I opened only the first lines)
- `AGENTS.md`
- `DOCTRINE.md`
- `GLOSSARY.md`
- `evidence/README.md`
- `evidence/SOURCES.md` (the extract)
- `evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md`, first line to last

**In part:**
- `governance/hypothesis-evaluation.md`: the opening, "Start with a thesis and a discriminating question", "Compare explanations", "Evidence matrix", "Consistent and Not informative" and "Coherence line" in full, and the first lines of "Occurrence parts". The rest is unread, apart from a text search for REQ-1 and this source, which found nothing there.
- `governance/reviews/issue-147-2026-12-16-c2-preregistration.md`: used the opening paragraphs, "REQ-1" and "Post hoc changes" with all entries. I printed the whole file, so the sections on the other hypotheses were on screen; I did not use them.

**Not opened:** `governance/templates.md`, though the same text search covered it.

I made no edits and wrote no scratch files.

## 9. Model ID

claude-opus-5-6

# The task text

The text given to labeller A. That of labeller B differs only in the last letter of the working directory.

````text
You are the strength-rater (role file .claude/agents/strength-rater.md) for repository UncertaintyArchitectureGroup/The-Subprime-Code-Crisis, asked for a DIRECTION LABELLING (the section "Direction labelling (#236)" of your role file), not a strength rating. The matrix is the causal matrix of the hypothesis REQ-1.

WHERE YOU WORK. Work only in the read-only directory /tmp/lab236r7-req1-a. It is a partial copy of the repository at commit 41849f86ba8022d98480b9ca7a71a1ce65dd2e51. It holds AGENTS.md, DOCTRINE.md, GLOSSARY.md, your role file and its skill, governance/hypothesis-evaluation.md, governance/templates.md, evidence/README.md, an extract of evidence/SOURCES.md with the identity and the state of each source, and copies of the pre-registration record and of the briefs. A script removed from these copies the statements of the direction, reason code or strength of a source's row; "[passage removed]" marks each place. Every other file is left out on purpose, to keep you blind: the card, the matrices, the register, the other review records, the handoff file and the changelog. Where a text names or links a file that is not in the directory, skip it, and do not look for it anywhere else: not in another checkout on this machine, not on GitHub, not on the web. Do not open the original of a source, and do not fill a gap from memory of it. Do not edit, commit, push or comment anywhere. Scratch notes go in a new directory under /tmp.

BLINDNESS. If a text in the directory still says or lets you infer how a row of these matrices is, was or was expected to be labelled or rated, do not use it, and list the place in your report under "What I could see of earlier judgments". If you know from any background given to you how these rows were labelled or rated, or what another model said about them, say so there too. Neither may decide a label. If you are claude-fable-5-2, which wrote these rows, stop and say so.

READ FIRST, in full: your role file; AGENTS.md; DOCTRINE.md; GLOSSARY.md; evidence/README.md; in governance/hypothesis-evaluation.md the sections "Compare explanations", "Consistent and Not informative" and "Coherence line"; and in governance/reviews/issue-147-2026-12-16-c2-preregistration.md the opening paragraphs, the section "REQ-1" and the section "Post hoc changes" with all its entries. The other sections of that record belong to other hypotheses; do not use them. The record is the only statement of the population and setting, the exposure, the comparator, the outcome with its direct measure and neighbours, the prediction, the falsifier and the rivals. Where you rely on one of its fields or on a rival, quote it; do not put it in other words. If this text differs from the record or from the rules, follow the record and the rules, and say so.

PAIRS TO LABEL. One pair against "REQ-1": P-2025-16. The other sources of this matrix are not labelled in this task.

Find the path of each brief in the extract of evidence/SOURCES.md. Read each brief in full, from the first line to the last, and leave no section out. Judge a pair from its own brief and the record, whatever another brief says about that source.

WHAT TO ASSIGN. For each pair exactly one Direction (Supports, Weakens, Contradicts, Consistent, Not informative) and a Reason, by the rules of "Consistent and Not informative".
- Supports, Weakens, Contradicts: Reason is —.
- Consistent: Reason is a comma list of every blocking reason, written as neighbour or as the ID of a rival that the record names, or, for a rival that has no ID, the words by which the record names it.
- Not informative: Reason is exactly one of no-measure, no-exposure, other-part, mixed-results, null-imprecise, outside-population, chosen by the order that the rules give.
Label every pair, and apply the rules in the same way to every pair, whatever its result. Where the rules and the record do not say how a pair should be labelled, choose the label that they come closest to requiring as written, and list the pair under "Hard pairs" with what they leave open. Where the record itself says that a pair is not labelled yet or goes to the maintainer first, leave it out of the table and list it there with the record's sentence.

Work in this order for each pair, and write down each step before you choose the label:
1. List every result of the brief on the outcome or on a neighbour that the record names. For each: the measure and which field or neighbour it is; the comparison; the source location; whether the brief reports a test or an interval for that comparison, and what it shows; the direction.
2. Take the elements of the exposure that the record's entry of 2026-12-29 lists for this part, one by one, by "An exposure with several elements" of the rules. For each element say whether the source measures it, and quote the words of the brief that show it. Then, for each result of step 1 that compares groups or periods, say by "The conditions compared" of the rules whether the conditions differ in the exposure by the source's own measure, or which other case of that rule the result falls under.
3. Say whether the setting is inside the population that the record names, and quote the words of the brief that show it.
4. Then choose Direction and Reason, and name the result that the label rests on.

OUTPUT, in this order:
1. A Markdown table with exactly the columns "Source ID | Hypothesis | Direction | Reason | Why" (Hypothesis cell: REQ-1), one row for each pair, in the order above, each Source ID once and no other rows. The Why cell, in two to five sentences: the result that the label rests on, by its measure, its comparison and its source location; whether that measure is the record's outcome or which named neighbour; which elements of the exposure are measured and which is missing; whether the setting is inside the record's population; the direction of the result; and why each blocking reason, or the one code, applies.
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
