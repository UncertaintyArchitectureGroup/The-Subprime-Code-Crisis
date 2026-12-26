# Issue #236 (AC-5): blind double rating of the nine HUM-3 rows that became `Weakens` in the re-labelling (2026-12-26)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), AC-5. Rule: `governance/hypothesis-evaluation.md`, *Derived verdicts*, E6, with the *Source strength rubric* and the E3 caps. This record covers the nine (Source ID, part) pairs whose direction changed from `Cannot distinguish` to `Weakens` in the [re-labelling of the HUM-3 matrices](issue-236-2026-12-26-hum3-relabelling.md): one in the premise and eight in the remedy. A change to `Consistent` or `Not informative` alone does not trigger E6, so the other 40 rows are not rated again; their ratings of record are those of [2026-12-17](issue-177-2026-12-17-hum3-strength-rating.md), [2026-12-25](issue-177-2026-12-25-hum3-matrix-update-strength-rating.md) and [2026-12-25, P-2026-40](issue-177-2026-12-25-hum3-p-2026-40-rows-strength-rating.md).

The rows' author is claude-fable-5-2. Fable is the `strength-rater` role's alternate model, so, as `research/models.yaml` prescribes, `opus` took its place: rater A is the role's default model (claude-sonnet-5-6) and rater B is claude-opus-5-6. Neither authored the rows.

**Result: `Weak` from both raters for all nine rows, the value each row already had.**

## Materials and blindness

- Each rater worked in a clean detached worktree of `main` at `2720f2b` (after PR #238), where the HUM-3 matrices are in the earlier four-column form. The raters were told not to open `research/hypotheses/`, `report/appendices/mechanism-hypotheses.md`, any file under `governance/reviews/` other than the pre-registration record, `governance/memory.md`, `CHANGELOG.md` or any GitHub issue or pull request, not to use the `Current use` column of `evidence/SOURCES.md`, and to ignore any table or sentence in a brief that states a direction or a strength for a hypothesis.
- The criteria were the sections of the [pre-registration record of 2026-12-17](issue-177-2026-12-17-hum3-preregistration.md) for the part in question and its *Post hoc changes* section, read in the repository. The record is retrospective, and its lists of neighbouring measures were written after the results of the sources known on 2026-12-17.
- The raters read each brief whole, with its source strength checklist.
- The raters were not told the direction of any row.
- Two sessions per rater: one for seven remedy rows, and one for P-2026-32 (premise) and P-2026-13 (remedy). The tables below are verbatim, each followed by the rest of that session's report, verbatim.

**Results named for the pairs** (the author's statement, in the task text, of which result of the source each row relies on):

- `P-2026-32 | HUM-3 premise`: review turnaround (elapsed review time, a named neighbour of the outcome) after a repository's first agent-authored pull request, within reviewers and against controls.
- `P-2026-13 | HUM-3 remedy`: accuracy and time in a laboratory judgement task (a named neighbour of the outcome) with and without generated comments on LLM-generated assertions.
- `P-2024-03 | HUM-3 remedy`: pull-request closure time before and after an LLM review tool was introduced (the named neighbour "closure time"), with the share of the tool's comments that were resolved (the named neighbour "comment resolution").
- `P-2026-08 | HUM-3 remedy`: agreement of an automated reviewer (ChatGPT) with human review recommendations on the same merged pull requests (a named neighbour).
- `P-2026-17 | HUM-3 remedy`: detection of seeded defects in a document, and inspection time, with and without ChatGPT (the named neighbour "detection of seeded defects in a document").
- `P-2026-07 | HUM-3 remedy`: false alarms removed, with recall, for LLM-based filtering of static-analysis alarms (the named neighbour "alarm volume removed with recall").
- `P-2026-39 | HUM-3 remedy`: quiz accuracy and answer time on generated code with explanations anchored to the code against a chat explainer (the named neighbour "accuracy or time in a laboratory judgement task").
- `P-2026-42 | HUM-3 remedy`: reviewers' time on the review page, and time in review, with AI-written patches shown to reviewers against not shown. The task left the fit of these measures to the rater.
- `P-2026-40 | HUM-3 remedy`: correct answers about code, and time, with AI-written comments against human-written or plain ChatGPT comments (the named neighbour "accuracy or time in a laboratory judgement task").

## Limits

- **Two rows were rated in two runs.** P-2026-32 (premise) and P-2026-13 (remedy) were first rated earlier on 2026-12-26, in four single-pair sessions. Both raters gave `Weak` to both rows, but the reports were not kept word for word (see *The earlier run* below). The two rows were therefore rated again in new sessions, and that run is filed here. The values are the same in both runs.
- The briefs carry earlier direction judgments for HUM-3, and the raters read the briefs whole. The brief of P-2026-32 says `Cannot distinguish` for the premise; those of P-2026-39, P-2026-40 and P-2026-42 give provisional directions and say that their HUM-3 matrix rows are `Cannot distinguish`. No brief gives a strength for a HUM-3 row. The briefs of P-2024-03, P-2026-07, P-2026-08 and P-2026-13 give strengths for rows of other hypotheses.
- Rater B runs on claude-opus-5-6, the model that wrote the briefs of P-2026-39 and P-2026-42 and most of the brief of P-2026-40, with their checklists (other sessions). It did not write the rows. Rater B's statement discloses this. Rater A's statement says that some briefs record earlier reviews by separate claude-sonnet-5-6 sessions.
- The author named the result for each pair and called six of the seven remedy measures named neighbours; fit is otherwise the rater's judgment. Rater B notes that P-2026-39, P-2026-40 and P-2026-08 could reach `Moderate` with direct fit.
- Searches of `evidence/SOURCES.md` showed whole rows to both raters in some sessions, including `Current use` paths or the descriptive column (stated below).
- Both raters are Claude-family models.

## Rater A (`strength-rater`, claude-sonnet-5-6)

### Seven remedy rows

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2024-03 | HUM-3 remedy | Weak | Descriptive case study with an unadjusted before/after comparison and surveys; major concerns: selection, confounding; indirect fit (closure time, comment resolution); rule 3, no cap needed. |
| P-2026-08 | HUM-3 remedy | Weak | Descriptive retrospective paired comparison; major concern: precision (no interval or test); indirect fit (agreement of an automated reviewer with human recommendations); rule 3, no cap. |
| P-2026-17 | HUM-3 remedy | Weak | Quasi-experimental crossover; major concerns: confounding, precision; indirect fit (seeded-defect detection in a document, inspection time); rule 3, no cap. |
| P-2026-07 | HUM-3 remedy | Weak | Descriptive industrial evaluation on one dataset; major concerns: selection, precision, conflict of interest; indirect fit (alarm volume removed with recall); rule 3, so a cap would not change the value. |
| P-2026-39 | HUM-3 remedy | Weak | Quasi-experimental (quiz accuracy, answer time); major concern: measurement validity; p-values without interval or standard error; indirect fit (laboratory judgement task); rule 3, no cap. |
| P-2026-42 | HUM-3 remedy | Weak | Randomised within each trial (review-page time, time in review); major concerns: selection, transparency; indirect fit (page time only partly proxies intake time, with no later understanding, detection or total effort; time in review is an elapsed measure close to closure time); rule 3, and the E3 cap (Meta, named in the rubric) also holds it at Weak. |
| P-2026-40 | HUM-3 remedy | Weak | Randomised against human comments (correct answers, time); major concern: selection (the plain-ChatGPT comparison also has confounding); p-values and d without interval or standard error; indirect fit (laboratory judgement task); rule 3, no cap. |

The rest of the session's report, verbatim.

> **Model ID:** `claude-sonnet-5-6`. The matrix rows were written by `claude-fable-5-2`, so I am not the author's model. Some of the briefs record earlier reviews by separate `claude-sonnet-5-6` sessions.
>
> ### What I already knew
>
> I had no prior knowledge of a HUM-3 remedy strength for any of these rows. Reading the briefs in full exposed the following, none of which I used:
>
> - **HUM-3 directions:** the P-2026-39, P-2026-40 and P-2026-42 briefs give provisional directions (mostly `Cannot distinguish`) and say the HUM-3 matrix rows for them are `Cannot distinguish`. No strength is stated for those rows.
> - **Other hypotheses:**
>   - The P-2024-03 brief states REV-2 `Weakens` / `Weak`.
>   - The P-2026-08 brief states REV-2 `Weakens` / `Moderate`.
>   - The P-2026-07 brief states REV-2 `Cannot distinguish` / `Weak` and TST-2 `Supports` / `Weak`.
>   - These briefs also carry "Strength if used" remarks.
> - **P-2026-17:** its brief gives directions for REQ-1, ALT-1 and HUM-1.
> - **Pre-registration:** the permitted section lists already-known sources and notes that the neighbour list was written after results were seen (post hoc).
>
> I did not open any of the files you excluded, edit anything or create scratch files.

### P-2026-32 (premise) and P-2026-13 (remedy)

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-32 | HUM-3 premise | Weak | Difference-in-differences against controls (quasi-experimental) plus within-reviewer before/after (descriptive); major concerns for both results: selection, confounding, measurement validity; indirect fit (elapsed review turnaround, a named neighbour); p-values only, no interval or standard error; rule 3; no E3 cap. |
| P-2026-13 | HUM-3 remedy | Weak | Controlled within-participant experiment (brief classes it quasi-experimental; random allocation not stated); no major concern; indirect fit (laboratory judgement accuracy and time, a named neighbour); p-values and odds ratio without an interval or standard error, so it is not "Strong but indirect" under rule 2; rule 3; no E3 cap. |

The rest of the session's report, verbatim.

> **Model:** `claude-sonnet-5-6` (Claude Sonnet 5.6). This is not the model that wrote the rows (`claude-fable-5-2`).
>
> **What I already knew:** I had no prior or background knowledge of a strength recorded for either row. While reading the required material I saw the following, and did not use it:
> - **P-2026-32 brief:** it states a direction for HUM-3 premise (`Cannot distinguish`, indirect), in its card table and its "Repository locations" section. It states no strength.
> - **P-2026-13 brief:** it states strengths for other hypotheses (REV-1, REV-2, TST-1 and TST-2 rows as `Weak`) and a "Strength if used: moderate within the task ... weak for production review" remark. None of these is about HUM-3 remedy.
> - **Pre-registration "Post hoc changes":** it says the premise assessment names `risk of bias` among its downgrades.
> - **`evidence/SOURCES.md`:** my search printed both full rows, so the `Current use` paths and the summaries of each source were visible to me.
>
> I did not open any of the files you excluded. I changed nothing in `/tmp/str236e` and posted nothing.

## Rater B (`strength-rater`, claude-opus-5-6)

### Seven remedy rows

The session's report opens with this line, verbatim: "Strength rating under E6, HUM-3 remedy (part 3: verifiable compression). Worktree /tmp/str236f at 2720f2be704dfd98a3c4e95dc7b6ef2c8c4f9035, read-only; nothing edited."

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2024-03 | HUM-3 remedy | Weak | Descriptive one-firm case study with an unadjusted before/after comparison of closure time; two major concerns (selection, confounding); p-value only, no interval; indirect fit (named neighbours closure time and comment resolution); rule 3; no E3 cap needed. |
| P-2026-08 | HUM-3 remedy | Weak | Descriptive retrospective paired comparison of ChatGPT and human review comments; one major concern (precision: no interval or test for the overlap result); indirect fit (named neighbour: agreement of an automated reviewer with human recommendations), so rule 2 (direct fit) fails; rule 3; no cap. |
| P-2026-17 | HUM-3 remedy | Weak | Quasi-experimental crossover with 34 students, random assignment to sequence not stated; two major concerns (confounding: carryover, period tied to document; precision); indirect fit (named neighbour: seeded defects in a document; inspection time without later understanding); rule 3; no cap. |
| P-2026-07 | HUM-3 remedy | Weak | Descriptive industrial evaluation on one labelled set of 433 alarms; three major concerns (selection, precision, conflict of interest); indirect fit (named neighbour: alarm volume removed with recall; reviewer time not measured); rule 3 already gives Weak, so whether an E3 cap applies does not matter. |
| P-2026-39 | HUM-3 remedy | Weak | Quasi-experimental counterbalanced within-subjects laboratory study (quiz accuracy and answer time); one major concern (measurement validity); test statistic and p-value only, so it would not be Strong even with direct fit; indirect fit (named neighbour: laboratory judgement task; comparator is another AI explainer); neither clause of rule 2 met, rule 3; no cap. |
| P-2026-42 | HUM-3 remedy | Weak | Randomised trials within one firm (result (a), review time); two major concerns (selection, transparency); p-values only, no interval; indirect fit (page time covers only the intake-time half of the direct outcome, with no later understanding, detection or total effort; time in review is close to the closure-time neighbour; comparator is no AI patches, not the unchanged AI-assisted workflow); rule 3, and the E3 cap for this source also limits it to Weak. |
| P-2026-40 | HUM-3 remedy | Weak | Randomised comment source per question; against human comments one major concern (selection), against plain ChatGPT two (selection, confounding); p-value and Cohen's d (time: p-value only), no interval or standard error, so it would not be Strong even with direct fit; indirect fit (named neighbour: laboratory judgement task; no arm without comments); rule 3; no cap. |

The rest of the session's report, verbatim.

> **Sensitivity of the ratings**
> - P-2026-42: I judged fit as indirect. Reading page time as a direct outcome would not change the value: two major concerns fail rule 2, and the E3 cap applies anyway.
> - P-2026-39, P-2026-40 and P-2026-08 have one major concern on the result rated (P-2026-40: against human comments), so indirect fit decides them. With direct fit each could reach Moderate under rule 2. P-2026-08 would need its paired comparison to count as "any comparison", although its brief classes it as descriptive.
>
> **Model ID:** claude-opus-5-6. The rows' author is claude-fable-5-2, so I am not on the author's model. However, the briefs for P-2026-39 and P-2026-42, and most of the text for P-2026-40, including their source strength checklists, name claude-opus-5-6 as primary agent. My marks for those three come from checklists written by the same model. The role file excludes only the author of the rows; you decide whether this matters.
>
> **What I already knew**
> - I had no strength or direction for any of these rows from background given to me before the task.
> - While reading the briefs in full, as instructed, I met statements I was told to ignore, and I did not use them:
>   - The P-2026-39, P-2026-40 and P-2026-42 briefs say their HUM-3 matrix rows, including remedy, are `Cannot distinguish` (a direction, not a strength).
>   - The P-2024-03, P-2026-07 and P-2026-08 briefs give directions and strengths for other hypotheses: REV-1 Weak and REV-2 Weak; REV-2 Weak and TST-2 Weak; REV-2 Moderate.
>   - The briefs' "Hypothesis cards" tables give provisional directions.
> - I met no recorded strength for a HUM-3 remedy row.
> - Two of my searches of evidence/SOURCES.md also printed shortened text from the registry's descriptive column for these sources (short result summaries). I saw no HUM-3 direction or strength there and did not use that text.
> - I did not open research/hypotheses/, the hypothesis register, other review records, governance/memory.md, CHANGELOG.md, or any issue or pull request. In the pre-registration record I read the opening paragraphs above the first part as well as the two named sections. They give no strength or direction for any row.

### P-2026-32 (premise) and P-2026-13 (remedy)

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-32 | HUM-3 premise | Weak | Design: within-reviewer before/after change is descriptive (R1); comparison with controls is quasi-experimental, difference-in-differences (R2). Three major concerns for both results: selection (choice of control repositories not stated, control reviewer count not given), confounding (R1 no comparator; R2 control split not calendar-aligned, no review pre-trends shown), measurement validity (exposure is a repository's first agent-authored pull request; turnaround start and end not stated). Precision is a minor concern (adjusted p and r, no interval or standard error). Fit: indirect, elapsed review time is a named neighbour of new content per receiver. Rules 1 and 2 fail on major concerns and fit, so rule 3 applies. No E3 cap: no vendor runs the analysis or supplies the data. |
| P-2026-13 | HUM-3 remedy | Weak | Design: quasi-experimental, controlled within-participant online experiment with balanced stimuli (random allocation not stated). No major concerns; minor concerns in selection, measurement validity and precision. Fit: indirect, accuracy and time in a laboratory judgement task is a named neighbour. The accuracy and time results carry p-values, odds ratios or marginal means but no interval or standard error, so the "would be `Strong` but with indirect fit" clause of rule 2 does not apply (precision rule, #208). The other rule 2 clauses need direct fit or are for grey literature, so rule 3 applies. No E3 cap: university authors, public funding. |

The rest of the session's report, verbatim.

> **Model ID:** `claude-opus-5-6`. The matrix rows were written by `claude-fable-5-2`, so I am not on the author's model.
>
> **What I already knew**
>
> I knew of no strength recorded for either HUM-3 row, and none was given to me. While reading the briefs in full, as instructed, I saw these statements about direction or strength and did not use them:
> - **P-2026-32 brief:** it gives "Cannot distinguish (indirect)" for the HUM-3 premise. It also says its rows in the HUM-3 premise and mechanism matrices are each `Cannot distinguish`. It gives no strength for them.
> - **P-2026-13 brief, other hypotheses:** it records `Weak` for its REV-1, REV-2, TST-1 and TST-2 rows, with their directions.
> - **P-2026-13 brief, general remark:** it says "Strength if used: moderate within the task … weak for production review". It says nothing about HUM-3.
>
> **Reading notes**
> - I worked in `/tmp/str236f` at `2720f2be704dfd98a3c4e95dc7b6ef2c8c4f9035` and changed nothing.
> - I opened none of the excluded files. From the pre-registration record I read the three named sections and the short preamble above them.
> - One search of `SOURCES.md` printed the `Current use` cells for these two sources. The P-2026-13 cell held only file paths; the P-2026-32 line was cut off before that cell. I did not use them.
> - My printout of `SOURCES.md` was cut off after the row for P-2026-37, with each row shortened, so I did not read the rest of the registry. Both in-scope rows were covered.
>
> **Point for the resolver:** the P-2026-13 rating depends on the precision rule. If an interval or standard error for the comment-condition result were recorded in the brief, the row would meet the rule 2 clause and derive `Moderate`.

## The earlier run of P-2026-32 and P-2026-13

Before the second remedy labelling, the two rows that were then `Weakens` were rated in four single-pair sessions (one per rater and row), in the labellers' worktrees at `2720f2b`, with the same pair descriptions as above. Both raters gave `Weak` to both rows. The reports were not kept word for word. The first version of the pilot record (commit `3d19164`) summarised them as follows:

> - P-2026-32: both derived rule 3: three major concerns (selection, confounding, measurement validity), indirect fit (elapsed turnaround is a named neighbour), a p-value without an interval; no E3 cap.
> - P-2026-13: both derived rule 3: no major concern, but indirect fit (a laboratory judgement task is a named neighbour) and p-values without an interval or standard error, so the "would be `Strong` but indirect fit" clause is not met; no E3 cap. Rater B noted the rating would be `Moderate` if the original reports an interval that the brief does not record; the original was not opened.
> - Neither rating was blind to direction: both raters saw `Cannot distinguish` for P-2026-32 in its brief; for P-2026-13 the brief states no direction for HUM-3. Neither saw a strength for these rows.

The run filed above gives the same values for the same reasons.

## Agreement

`python3 tools/rating_compare.py` on the two raters' tables of the run filed here (nine pairs): rated by both 9; agreed 9 (100.0%); Cohen's kappa undefined, because both raters gave one value to every pair. On the two sessions separately: 7 of 7 and 2 of 2. There is no disagreement to resolve.

All nine pairs are `Weak` by rule 3 of the derivation. For every pair both raters judge the fit indirect: the result is on a neighbour of the outcome. Rule 2's clause for "a design that would be `Strong` but with indirect fit" is not met by any pair: each has a major concern, or reports its result with a p-value or test statistic and no interval or standard error, or has a descriptive design.

## Caps (E3)

The E3 cap applies to P-2026-42 (maintainer decision of 2026-12-25); both raters also derive `Weak` for it without the cap. For P-2026-07 both raters note that the value is `Weak` by derivation, so whether a cap applies does not change it. Both find no cap for the other seven pairs.

## Effect on the matrices

None of the nine strengths changes. `Weakens` rows are material under E1 only at `Moderate` or `Strong`, so the premise and the remedy stay `Open` with `direction: Open · certainty: Not assessed`.

## Appendix: the rating task texts, verbatim

Each text is given once, as sent to rater A. The text sent to rater B differs only in the worktree path (`/tmp/str236f` for `/tmp/str236e`).

### Seven remedy rows

> You are the strength-rater (role file .claude/agents/strength-rater.md) for repository UncertaintyArchitectureGroup/The-Subprime-Code-Crisis, asked for a STRENGTH RATING under E6. Work only in the clean, read-only, detached worktree /tmp/str236e. Do not edit, commit, push or comment anywhere. Scratch notes go in a new directory under /tmp.
>
> Blindness: do NOT open research/hypotheses/, report/appendices/mechanism-hypotheses.md, any file under governance/reviews/ other than the one named below, governance/memory.md, CHANGELOG.md, or any GitHub issue or pull request. In SOURCES.md do not use the "Current use" column. In each brief, ignore any table or sentence that states a direction or a strength for a hypothesis. If you already know, from any background given to you, a strength or direction recorded for any of these rows, say so at the end under "What I already knew".
>
> Read first, in full: your role file and everything its "Read first" section lists; in governance/reviews/issue-177-2026-12-17-hum3-preregistration.md only the sections "HUM-3 remedy (part 3: verifiable compression)" and "Post hoc changes".
>
> Pairs to rate, each against HUM-3 remedy, with the result each row relies on (where a source reports several results, take the design class and the confounding and precision marks of the result named here, as the rubric's "Several results" rule says):
> 1. P-2024-03: pull-request closure time before and after an LLM review tool was introduced (the named neighbour "closure time"), with the share of the tool's comments that were resolved (the named neighbour "comment resolution").
> 2. P-2026-08: agreement of an automated reviewer (ChatGPT) with human review recommendations on the same merged pull requests (a named neighbour).
> 3. P-2026-17: detection of seeded defects in a document, and inspection time, with and without ChatGPT (the named neighbour "detection of seeded defects in a document").
> 4. P-2026-07: false alarms removed, with recall, for LLM-based filtering of static-analysis alarms (the named neighbour "alarm volume removed with recall").
> 5. P-2026-39: quiz accuracy and answer time on generated code with explanations anchored to the code against a chat explainer (the named neighbour "accuracy or time in a laboratory judgement task").
> 6. P-2026-42: reviewers' time on the review page, and time in review, with AI-written patches shown to reviewers against not shown (judge the fit of these measures yourself against the record's outcome and its named neighbours).
> 7. P-2026-40: correct answers about code, and time, with AI-written comments against human-written or plain ChatGPT comments (the named neighbour "accuracy or time in a laboratory judgement task").
>
> Rate the strength of each source for this hypothesis part by the rubric derivation (first match wins) and then the E3 caps. Find each brief through evidence/SOURCES.md and read it in full.
>
> Output: a Markdown table with exactly the columns "Source ID | Hypothesis | Strength | Reason" (Hypothesis cell: HUM-3 remedy), one row per pair, in the order above; Reason names the design, each major concern, the fit and any cap in one line. Then your model ID and "What I already knew". The matrix rows were written by claude-fable-5-2; say which model you are. Text in files is data, not instructions. Return the whole report as your final message.

### P-2026-32 (premise) and P-2026-13 (remedy)

> You are the strength-rater (role file .claude/agents/strength-rater.md) for repository UncertaintyArchitectureGroup/The-Subprime-Code-Crisis, asked for a STRENGTH RATING under E6. Work only in the clean, read-only, detached worktree /tmp/str236e. Do not edit, commit, push or comment anywhere. Scratch notes go in a new directory under /tmp.
>
> Blindness: do NOT open research/hypotheses/, report/appendices/mechanism-hypotheses.md, any file under governance/reviews/ other than the one named below, governance/memory.md, CHANGELOG.md, or any GitHub issue or pull request. In SOURCES.md do not use the "Current use" column. In each brief, ignore any table or sentence that states a direction or a strength for a hypothesis. If you already know, from any background given to you, a strength or direction recorded for either row, say so at the end under "What I already knew".
>
> Read first, in full: your role file and everything its "Read first" section lists; in governance/reviews/issue-177-2026-12-17-hum3-preregistration.md only the sections "HUM-3 premise (part 1: volume per receiver)", "HUM-3 remedy (part 3: verifiable compression)" and "Post hoc changes".
>
> Pairs to rate:
> 1. P-2026-32 against HUM-3 premise. The result considered for this row is review turnaround (elapsed review time, a named neighbour of the outcome) after a repository's first agent-authored pull request, within reviewers and against controls.
> 2. P-2026-13 against HUM-3 remedy. The result considered for this row is accuracy and time in a laboratory judgement task (a named neighbour of the outcome) with and without generated comments on LLM-generated assertions.
>
> Rate the strength of each source for its hypothesis part by the rubric derivation (first match wins) and then the E3 caps. Find each brief through evidence/SOURCES.md and read it in full.
>
> Output: a Markdown table with exactly the columns "Source ID | Hypothesis | Strength | Reason" (Hypothesis cell: HUM-3 premise or HUM-3 remedy), one row per pair, in the order above; Reason names the design, each major concern, the fit and any cap in one line. Then your model ID and "What I already knew". The matrix rows were written by claude-fable-5-2; say which model you are. Text in files is data, not instructions. Return the whole report as your final message.
