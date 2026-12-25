# Issue #177 (HUM-3): blind double rating of the rows added by the matrix update (2026-12-25)

Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177), AC-6. Rule: `governance/hypothesis-evaluation.md`, *Derived verdicts*, E6, with the *Source strength rubric* and the E3 caps. This record covers the 29 (Source ID, part) pairs proposed as new rows of the three HUM-3 matrices: 9 for the premise, 14 for the mechanism and 6 for the remedy. The rows already in the matrices are not rated again; their rating of record is the [record of 2026-12-17](issue-177-2026-12-17-hum3-strength-rating.md).

The rows' author is claude-fable-5-2. Fable is the `strength-rater` role's alternate model, so, as `research/models.yaml` prescribes, `opus` took its place: rater A is the role's default model (claude-sonnet-5-6) and rater B is claude-opus-5-6. Neither authored the rows.

## Materials and blindness

- Each rater worked in a clean detached checkout of `main` at `5253ad9` (after PR #226), which has the HUM-3 matrices without any of the 29 rows. The raters were told not to open `research/hypotheses/`, `report/`, `governance/reviews/`, `governance/memory.md`, `CHANGELOG.md` or `governance/repository-intelligence/`.
- The criteria were given as a copy of the three parts of the [pre-registration record of 2026-12-17](issue-177-2026-12-17-hum3-preregistration.md), without its lists of sources and with a note that the lists of neighbouring measures and the expected test type were written after the results of the sources then registered were known.
- The raters read the briefs themselves at `5253ad9`, whole, not sanitized copies. Every one of the 15 briefs has a `## Source strength` checklist.
- The raters were told to take every concern mark from the checklist as written, to count a blank item as `Major concern`, to apply the rubric's *Concerns* rules to what a source does not state, and, where a checklist gives a class, marks or a count per named result, to use those of the result named for the pair.
- For P-2026-33 and P-2026-42 the raters were told to give the strength without an E3 cap for Meta and to say whether a cap would change the value, because the maintainer's decision was pending when the sessions started (see *Caps* below).
- Three sessions per rater, the same partition for both: group 1, P-2026-31 to P-2026-34; group 2, P-2026-35 to P-2026-38; group 3, P-2026-39, P-2026-41, P-2026-42, P-2025-03, P-2023-03, P-2026-10 and P-2026-11. The tables below join the three sessions of each rater, verbatim, followed by each session's statements, verbatim. From each statement the session's table and a repeated model-ID line after it are left out, because the table is joined above.

**Results named for the pairs** (the author's statement of which result of the source each row relies on):

- `P-2026-31 | HUM-3 premise`: pull requests reviewed per maintainer and pull-request size after a maintainer adopts an AI reviewer (the staggered difference-in-differences estimates). `HUM-3 mechanism`: time to merge (hazard ratios) and comments per pull request per maintainer after adoption of an AI reviewer. `HUM-3 remedy`: the same estimates read as a test of an AI tool for the receiving role: time to merge and receiving-side counts with and without the AI reviewer.
- `P-2026-32 | HUM-3 premise`: median size of developers' own merged pull requests after agent adoption, within developers and against controls. `HUM-3 mechanism`: the four review metrics of reviewers after agent adoption (turnaround, inline comments, changes requested, approval), within reviewers and against controls.
- `P-2026-33 | HUM-3 premise`: the firm-level series of lines per landed diff and diffs per developer (Figure 1a to 1c). `HUM-3 mechanism`: the firm-level share of diffs reviewed within 24 hours (Figure 1d) and the hand-off of low-risk diffs to automated review. `HUM-3 remedy`: revert and production-incident rates and elapsed times of RADAR-landed diffs against other diffs (Tables 4 and 6).
- `P-2026-34 | HUM-3 premise`: pull-request openings and commits per repository before and after the first logged AI chat. `HUM-3 mechanism`: issue resolution time, pull-request merge time and review comments per pull request before and after.
- `P-2026-35 | HUM-3 premise`: monthly counts of agent and human reviews and monthly median pull-request size. `HUM-3 mechanism`: time to review, inline comments and words per review, and approval rate across reviewers' experience deciles of agent pull requests.
- `P-2026-36 | HUM-3 mechanism`: fixation time per segment and saccade length for code labelled AI-generated against code labelled human-written (the Bayesian model estimates).
- `P-2026-37 | HUM-3 mechanism`: time to merge, time to first response and back-and-forth time of pull requests with a disclosed ChatGPT conversation against matched pull requests without one. `HUM-3 remedy`: the same comparison read as a test of an AI tool in the review conversation.
- `P-2026-38 | HUM-3 premise`: completeness of the program with and without AI within the same time limit. `HUM-3 mechanism`: correct answers on comprehension questions about one's own program with and without AI (the mixed-model estimate over all participants and by category).
- `P-2026-39 | HUM-3 mechanism`: gaze time on the generated code with anchored explanations against a chat explainer. `HUM-3 remedy`: comprehension quiz score and reported task load with anchored explanations against a chat explainer.
- `P-2026-41 | HUM-3 premise`: length of the written review with an automated review as starting point against manual review. `HUM-3 mechanism`: lines commented on and injected issues found, with and without an automated review as starting point. `HUM-3 remedy`: review time, injected issues found and issues reported, with an automated review (ChatGPT or the complete one) against manual review.
- `P-2026-42 | HUM-3 premise`: experiment 1: AI-written patches added to what the reviewer sees (no count per reviewer). `HUM-3 mechanism`: experiment 1: reviewers' page time and time in review with AI-written patches shown, against control. `HUM-3 remedy`: experiments 1 and 2: time to close a change and reviewers' time with AI-assisted fixes against control.
- `P-2025-03 | HUM-3 premise`: reviews per core contributor and repositories reviewed per core contributor after Copilot became available.
- `P-2023-03 | HUM-3 mechanism`: the later unaided test results after learning with and without the AI code generator.
- `P-2026-10 | HUM-3 mechanism`: the later unaided test results after working with and without AI assistance.
- `P-2026-11 | HUM-3 mechanism`: the later unaided test results across the hint-writing conditions.

## Limits

- The briefs of the eleven sources registered by the HUM-3 intake carry their own provisional direction judgments for HUM-3 (for example `Cannot distinguish`), and some paraphrase the card. The raters read the briefs whole, so they saw these. No brief gives a strength for a HUM-3 pair.
- The briefs of P-2025-03, P-2023-03, P-2026-10 and P-2026-11 contain strength words for other hypotheses. Both raters of group 3 report seeing them and not using them.
- Rater B runs on claude-opus-5-6, the model that wrote the briefs of P-2026-35 to P-2026-39, P-2026-41 and P-2026-42 at intake (other sessions). It did not write the rows. Rater B's group 2 session discloses this.
- Both raters read `governance/hypothesis-evaluation.md` only in the sections named, and `evidence/SOURCES.md` only for the in-scope rows; some row cuts let part of the `Can support` or `Current use` text show (stated by the sessions below).
- The named results for P-2023-03, P-2026-10 and P-2026-11 are stated generally ("the later unaided test results").
- Both raters are Claude-family models.
- Note added after review: the brief says GPT, not ChatGPT (named results for P-2026-37).

## Rater A (`strength-rater`, claude-sonnet-5-6)

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-31 | HUM-3 premise | Weak | Quasi-experimental (staggered DiD, counts and sizes); 4 major concerns (selection, confounding, measurement validity, transparency); neighbour fit (receiver-side tool as exposure, PR count and PR size, no content per receiver); rule 3; E3 cap condition does not appear met and would not change the value. |
| P-2026-31 | HUM-3 mechanism | Weak | Time to merge is observational with controls (Cox) and comments per PR is quasi-experimental (DiD); each has 4 major concerns (selection, confounding, measurement validity, transparency); neighbour fit (elapsed time and comment counts, no active checking time, understanding or detection); rule 3; no cap changes it. |
| P-2026-31 | HUM-3 remedy | Weak | Same two designs (quasi-experimental counts, observational-with-controls time to merge); 4 major concerns each (selection, confounding, measurement validity, transparency); neighbour fit (no intake time with later understanding or detection, comparator is not the unchanged AI-assisted workflow); rule 3; no cap changes it. |
| P-2026-32 | HUM-3 premise | Weak | Descriptive within-developer before/after (R1) and quasi-experimental DiD (R2); 3 major concerns each (selection, confounding, measurement validity); neighbour fit (size of developers' own PRs, not content per receiver); rule 3; no cap applies on the brief's facts. |
| P-2026-32 | HUM-3 mechanism | Weak | Descriptive within-reviewer before/after (R1) and quasi-experimental DiD (R2); 3 major concerns each (selection, confounding, measurement validity); neighbour fit (elapsed turnaround and review proxies, exposure is not volume per receiver); rule 3; no cap applies. |
| P-2026-33 | HUM-3 premise | Weak | Descriptive year-over-year series, no comparison; 5 major concerns (selection, confounding, measurement validity, precision, transparency); neighbour fit (output per diff and per developer, not per receiver); rule 3; given without the undecided cap, which would not change the value (already Weak). |
| P-2026-33 | HUM-3 mechanism | Weak | Descriptive: the 24-hour review share is a motivation figure, and the brief classes the RQ1 operational measurement of the hand-off as descriptive; 5 major concerns on the motivation figures (selection, confounding, measurement validity, precision, transparency); neighbour fit (elapsed timeliness and an observed hand-off, not scaled to content per receiver); rule 3; given without the undecided cap, which would not change the value. |
| P-2026-33 | HUM-3 remedy | Weak | Observational comparisons: Table 4 without controls has 4 major concerns (selection, confounding, measurement validity, transparency); Table 6, of unspecified design, has 5 (those four plus precision); neighbour fit (revert and incident rates and elapsed times, no intake time with later understanding or detection); rule 3; given without the undecided cap, which would not change the value. |
| P-2026-34 | HUM-3 premise | Weak | Descriptive before/after, no comparison group; 3 major concerns (selection, confounding, measurement validity); neighbour fit (PR openings and commits per repository, not content per receiver); rule 3; the brief says the cap does not apply on its facts. |
| P-2026-34 | HUM-3 mechanism | Weak | Descriptive before/after, no comparison group; 3 major concerns (selection, confounding, measurement validity); neighbour fit (elapsed resolution and merge time and comment counts, no volume per receiver or checking time); rule 3; no cap applies. |
| P-2026-35 | HUM-3 premise | Weak | Descriptive (monthly series); 3 major concerns (selection, confounding, measurement validity), as marked for monthly PR size; the monthly review counts are not a named result in the checklist and would not rate higher; neighbour fit (review and PR-size totals, not content per receiver); rule 3; no E3 cap. |
| P-2026-35 | HUM-3 mechanism | Weak | Descriptive (experience deciles and latency); 4 major concerns (selection, confounding, measurement validity, precision); neighbour fit (elapsed time, comments and approval, with no volume measure or active time); rule 3; no E3 cap. |
| P-2026-36 | HUM-3 mechanism | Weak | Quasi-experimental (overall fixation and saccade estimates); 1 major concern (measurement validity); neighbour fit (label manipulation at fixed volume, so gaze time is not scaled to volume); rule 2 is not met (no direct fit, and the major concern rules out "would be Strong"), so rule 3; no E3 cap. It would be Moderate if the fit were judged direct. |
| P-2026-37 | HUM-3 mechanism | Weak | Observational with controls; 3 major concerns for adjusted time to merge (selection, confounding, measurement validity) and 4 for the medians and phase times (the same plus precision); neighbour fit (elapsed times without active time or volume); rule 3; no E3 cap. |
| P-2026-37 | HUM-3 remedy | Weak | Observational with controls; 3 major concerns for adjusted time to merge (selection, confounding, measurement validity) and 4 for the medians and phase times (the same plus precision); neighbour fit (closure and elapsed time, with no intake time plus understanding or detection, and no total effort); rule 3; no E3 cap. |
| P-2026-38 | HUM-3 premise | Moderate | Randomised crossover, result (a) completeness; 0 major concerns; 95% CI reported; neighbour fit (output per author, not content per receiver); rule 2, "would be Strong but with indirect fit"; no E3 cap. |
| P-2026-38 | HUM-3 mechanism | Moderate | Randomised crossover, result (b) correct answers for all participants; 0 major concerns; 95% CI reported; neighbour fit (immediate understanding with no volume measure); rule 2, "would be Strong but with indirect fit"; no E3 cap. The by-category results alone would be Weak: (c) professionals and researchers has 1 major concern (precision), and (e) the other category and D4 contrasts is descriptive with 2 (confounding, precision). |
| P-2026-39 | HUM-3 mechanism | Weak | Quasi-experimental (gaze time); one major concern (measurement validity); indirect fit (two explainers, no volume contrast); rule 3, because the p-value without interval or SE and the major concern bar rule 2's indirect-fit clause; no cap. |
| P-2026-39 | HUM-3 remedy | Weak | Quasi-experimental (quiz score, task load); one major concern (measurement validity); indirect fit (in-session quiz and self-report, against another AI explainer, not the unchanged workflow with later understanding or detection); rule 3 (p-values only, so no indirect-fit clause); no cap. |
| P-2026-41 | HUM-3 premise | Weak | Quasi-experimental (result b, review length); two major concerns (confounding, measurement validity); indirect fit (content per review at the next handoff, not volume per receiver and period); rule 3; no cap. |
| P-2026-41 | HUM-3 mechanism | Weak | Quasi-experimental (results a and b); two major concerns (confounding, measurement validity); indirect fit (no volume contrast); rule 3; no cap. |
| P-2026-41 | HUM-3 remedy | Weak | Quasi-experimental (a, b: confounding, measurement validity; c, review time: those two and precision); two or three major concerns; indirect fit (laboratory task, no later understanding or detection, unaided comparator); rule 3; no cap. |
| P-2026-42 | HUM-3 premise | Weak | Randomised trial (result a); two major concerns (selection, transparency); indirect fit (patches are the treatment, with no count per reviewer); rule 3; a Meta cap would not change the value. |
| P-2026-42 | HUM-3 mechanism | Weak | Randomised (result a, experiment 1); two major concerns (selection, transparency); indirect fit (page time and time in review, no volume measure or time per unit of content); rule 3; a Meta cap would not change the value. |
| P-2026-42 | HUM-3 remedy | Weak | Randomised (result a, experiments 1 and 2, each against its own control); two major concerns (selection, transparency); indirect fit (time only, no later understanding or detection); rule 3; a Meta cap would not change the value. |
| P-2025-03 | HUM-3 premise | Weak | Quasi-experimental (difference-in-differences); two major concerns (measurement validity, transparency); indirect fit (review and repository counts without size, AI use not observed); rule 3; no cap. |
| P-2023-03 | HUM-3 mechanism | Weak | Randomised; no major concerns; indirect fit (understanding after AI-assisted work, no volume measure); rule 3, because the between-condition difference has t and p but no interval or SE, so rule 2's indirect-fit clause is not met; no cap. This is a judgement call, see note below. |
| P-2026-10 | HUM-3 mechanism | Moderate | Quasi-experimental (counterbalanced within-subjects); no major concerns; 95% intervals reported; indirect fit (no volume measure, comparator is a human pair); rule 2 (would be Strong but for fit); no cap. |
| P-2026-11 | HUM-3 mechanism | Weak | Randomised; one major concern (selection); indirect fit (no volume measure); rule 3 (the major concern and p-values only bar rule 2's indirect-fit clause); no cap. |

Statements of rater A's three sessions, verbatim.

Group 1:

> **Model ID:** `claude-sonnet-5-6`. This is not the rows' author model (`claude-fable-5-2`), so I proceeded. I worked read-only in `/tmp/rt177m1`, at HEAD `5253ad904eb7fc44108fa47d6ff1ba15a181815b`.
>
> **Read in full, from disk:**
> - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`
> - `.claude/agents/strength-rater.md`, `.claude/skills/validator-pitfalls/SKILL.md`, `evidence/README.md`
> - `/tmp/s177m/prereg.md`
> - The four briefs, including their source strength checklists:
>   - `evidence/primary/2026-ai-reviewer-maintenance-burden.md`
>   - `evidence/primary/2026-working-with-ai-agents-code-test-review.md`
>   - `evidence/primary/2026-meta-radar-low-risk-code-review.md`
>   - `evidence/primary/2026-fang-conversation-to-contribution.md`
>
> **Read in part:**
> - `governance/hypothesis-evaluation.md`: lines 450–714 only. These cover the source strength rubric and derived verdicts, including E1–E8.
> - `evidence/SOURCES.md`: only the four rows, trimmed to identity and state, plus the table header lines. I did not use `Current use`.
>
> **Could not read:** nothing I needed. I did not open the original papers, and I took every mark from the briefs as written.
>
> **Blindness:** I opened none of the excluded paths. The four briefs contain their own intake judgments of direction and fit for HUM-3, so I saw those. They give no strength values for these pairs, and I judged fit against the pre-registration copy.

Group 2:

> **Model ID:** `claude-sonnet-5-6`. This is not the rows' author model (`claude-fable-5-2`), so I proceeded.
>
> **Judgment calls that could make the two raters differ**
> - **P-2026-36:** the value turns on fit. Fixation time per segment is close to "active checking time per unit of content", but the pre-registration scales that outcome to volume, and volume did not vary.
> - **P-2026-38 premise:** I treated completeness as the listed neighbour "total output per author". The brief notes that it is a score for working sub-tasks, not a count of content.
> - **P-2026-38 mechanism:** the pair names both the overall and the by-category estimates. I rated the row on the overall estimate (b).
>
> **What I read**
> - **In full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `.claude/agents/strength-rater.md`, `.claude/skills/validator-pitfalls/SKILL.md`, `evidence/README.md`, `/tmp/s177m/prereg.md`, and the four briefs for P-2026-35 to P-2026-38 including their source strength checklists.
> - **`governance/hypothesis-evaluation.md`:** lines 450–714 only, which cover the source strength rubric (concerns, several results, caps) and derived verdicts E1–E8.
> - **`evidence/SOURCES.md`:** only the four in-scope rows (identity and state columns) and the table header lines. I did not print the `Current use` column.
> - **Briefs:** reading them whole showed me their provisional "Direction" tables. These are not matrix rows or strength values.
> - **Not read:** I opened none of the paths excluded for blindness, including `governance/memory.md`, so the handoff step of the start-of-work gate was skipped. Nothing I was asked to read was unavailable. I did not open the original papers.
>
> The checkout `/tmp/rt177m1` was at `5253ad9`. I made no edits, commits, pushes or comments.

Group 3:

> **Model ID:** `claude-sonnet-5-6`. This is not the rows' author model (`claude-fable-5-2`).
>
> Role: `strength-rater`, read-only, on `/tmp/rt177m1` (detached, clean, `5253ad9`).
>
> **Note on P-2023-03.** The brief says the paper reports 95% confidence intervals for each condition, but no interval for the difference. I read "the result the brief relies on" as the difference between conditions. If per-condition intervals count as reported uncertainty, rule 2 applies and the value is `Moderate`.
>
> **Read in full:**
> - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md` and `evidence/README.md`
> - `.claude/agents/strength-rater.md` and `.claude/skills/validator-pitfalls/SKILL.md`
> - `governance/hypothesis-evaluation.md`, from *Source strength rubric* through the end of E8, which covers *Concerns*, *Several results*, *Caps* and E3 and E6
> - `/tmp/s177m/prereg.md`
> - the seven briefs, whole
>
> **Partly read:** in `evidence/SOURCES.md` I read only the seven in-scope rows, with `Current use` filtered out. The output included their `Can support` text.
>
> **Not opened:** the paths excluded under E6, and the original papers. Nothing I needed was unreadable.
>
> **Blindness:** the briefs, read whole as instructed, contain their own HUM-3 direction judgements. Some older ones mention matrix strengths or strength words for other hypotheses, and some front matter and history mention the register. I did not use any of these, and took the marks from the source strength checklists.

## Rater B (`strength-rater`, claude-opus-5-6)

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-31 | HUM-3 premise | Weak | Counts and sizes: quasi-experimental (staggered difference-in-differences, self-selected adoption); 4 major concerns (selection, confounding, measurement validity, transparency), standard errors reported; indirect fit: pull requests per maintainer and size per pull request are listed neighbours, content per receiver is not computed, and the exposure is a receiving-side tool, not measured upstream AI use; rule 1 fails on major concerns and fit, rule 2 fails on both, rule 3 applies; no E3 cap (not vendor-run, public GitHub data). |
| P-2026-31 | HUM-3 mechanism | Weak | Time to merge: observational with controls (stratified Cox models), 4 major concerns (selection, confounding, measurement validity, transparency); comments per pull request: quasi-experimental, the same 4 major concerns; indirect fit: elapsed merge time is a listed neighbour, comments are a proxy that may include the tool's own, and there is no active checking time, no volume-per-receiver exposure and no later understanding or detection; rule 3; no E3 cap. |
| P-2026-31 | HUM-3 remedy | Weak | Time to merge: observational with controls, 4 major concerns; receiving-side counts: quasi-experimental, 4 major concerns (both: selection, confounding, measurement validity, transparency); indirect fit: the specified remedy (AI tool for the receiving role) is studied, but on elapsed time and counts, without active intake time, later understanding or detection, or total effort, and against pull requests or maintainers without the tool rather than a measured unchanged AI-assisted workflow; rule 3; no E3 cap. |
| P-2026-32 | HUM-3 premise | Weak | Within-developer result (R1): descriptive before/after, 3 major concerns (selection, confounding, measurement validity); against controls (R2): quasi-experimental difference-in-differences, the same 3 major concerns, adjusted p-values only (no interval or standard error); indirect fit: median size of developers' own pull requests is size without the number of receivers, a listed neighbour; rule 3 for both results; no E3 cap (no vendor runs the study or supplies the data). |
| P-2026-32 | HUM-3 mechanism | Weak | Within-reviewer result (R1): descriptive before/after, 3 major concerns (selection, confounding, measurement validity); against controls (R2): quasi-experimental difference-in-differences, the same 3 major concerns, adjusted p-values only; indirect fit: elapsed turnaround, comment counts, change requests and approval rates are neighbours or proxies, and the exposure is a repository's first agent pull request, not volume per receiver against checking time; rule 3 for both results; no E3 cap. |
| P-2026-33 | HUM-3 premise | Weak | Motivation figures: descriptive year-over-year telemetry without a comparison group; 5 major concerns (selection, confounding, measurement validity, precision, transparency); indirect fit: lines per landed diff and diffs per developer are author-side neighbours, with no receiver count; rule 3; E3 cap not applied here (maintainer decision pending) and it would not change the value, which is already Weak. |
| P-2026-33 | HUM-3 mechanism | Weak | Share reviewed within 24 hours (Figure 1d): descriptive year-over-year telemetry without a comparison group; 5 major concerns (selection, confounding, measurement validity, precision, transparency); the hand-off to automated review has no separate class or count in the checklist and is descriptive in the brief's design text (RQ1), with no comparison relating it to volume; indirect fit: elapsed waiting not scaled to content per receiver, no active checking time, no later understanding; rule 3; E3 cap not applied here and it would not change the value, which is already Weak. |
| P-2026-33 | HUM-3 remedy | Weak | Table 4 (reverts, incidents): observational comparison of selected against unselected diffs without controls, 4 major concerns (selection, confounding, measurement validity, transparency), p-values only; Table 6 (elapsed times): observational comparison of unspecified design, 5 major concerns (those 4 plus precision); indirect fit: revert and incident proxies and elapsed times, without active intake time, later understanding or total effort, and not for comparable diffs under the unchanged workflow; rule 3 for both results; E3 cap not applied here and it would not change the value, which is already Weak. |
| P-2026-34 | HUM-3 premise | Weak | Before/after comparison: descriptive without a comparison group, 3 major concerns (selection, confounding, measurement validity), p- and q-values only; the interrupted time series for the same outcomes: observational with controls, 4 major concerns (those 3 plus precision); indirect fit: pull-request openings and commits per repository are counts, not content per receiving person, and the exposure is the first logged chat; rule 3 for both results; no E3 cap (university authors, public data). |
| P-2026-34 | HUM-3 mechanism | Weak | Before/after comparison: descriptive without a comparison group, 3 major concerns (selection, confounding, measurement validity), p- and q-values at most (no p-value printed for review comments, no values printed for merge time); indirect fit: elapsed issue-resolution and merge time and comments per pull request are neighbours, not scaled to volume per receiver, with no active checking time, understanding or detection; rule 3; no E3 cap. |
| P-2026-35 | HUM-3 premise | Weak | Descriptive. Pull-request size by month has three major concerns (selection, confounding, measurement validity). The monthly review counts have no class of their own in the checklist; they come from the descriptive month-by-month figure and carry no better marks. Fit indirect: number of reviews done and size of a change without the number of receivers are listed neighbours of volume per receiver. Rule 3. No E3 cap (no vendor link on the brief's facts). |
| P-2026-35 | HUM-3 mechanism | Weak | Descriptive. Experience deciles and latency have four major concerns each (selection, confounding, measurement validity, precision); the early-against-late tests of comments and approval have three (the same without precision). Fit indirect: elapsed time, comment counts and approval rates are neighbours, related to accumulated experience and not to volume per receiver. Rule 3. No E3 cap. |
| P-2026-36 | HUM-3 mechanism | Weak | Quasi-experimental (assigned label, counterbalanced crossover; random assignment not stated), 95% intervals reported, one major concern (measurement validity) for both the fixation and the saccade effect. Fit indirect: fixation time is close to active checking time per unit of content, but the exposure is a label and volume per receiver is fixed by design, so the result is outside the part's scope. Rule 2 fails: its first clause needs direct fit, and its indirect-fit clause needs no major concern. Rule 3. No E3 cap. |
| P-2026-37 | HUM-3 mechanism | Weak | Observational with controls. Adjusted time to merge has three major concerns (selection, confounding, measurement validity); median time to merge and the phase medians (first response, back-and-forth) have four (the same and precision). Fit indirect: elapsed merge and response time without active time is a listed neighbour, and volume per receiver is not measured. Rule 3. No E3 cap. |
| P-2026-37 | HUM-3 remedy | Weak | Observational with controls, with the same three major concerns (adjusted time to merge) or four (medians). Fit indirect: elapsed time is not intake time, later understanding, detection and total effort are not measured, use by reviewers is pooled with use by contributors, and the comparator is not an unchanged AI-assisted workflow. Rule 3. No E3 cap. |
| P-2026-38 | HUM-3 premise | Moderate | Randomised within-subject crossover, result (a) completeness: no major concerns, 95% interval reported. Fit indirect: total output per author is a listed neighbour; it is a functional score and not content per receiver. Rule 2, clause "would be `Strong` but with indirect fit". No E3 cap (brief: no qualifying vendor link established). |
| P-2026-38 | HUM-3 mechanism | Moderate | Randomised within-subject crossover, result (b) correct answers over all participants (mixed model): no major concerns, 95% interval reported. Fit indirect: understanding after AI-assisted work without a volume measure is a listed neighbour, and it is immediate with the code in view, not later understanding. Rule 2, clause "would be `Strong` but with indirect fit". The value rests on (b) only: the category contrasts (e) are descriptive with two major concerns (confounding, precision), and the professionals-and-researchers subgroup (c) has one (precision); either alone would be `Weak`. No E3 cap. |
| P-2026-39 | HUM-3 mechanism | Weak | Gaze time: quasi-experimental; one major concern (measurement validity); test statistic and p-value only; neighbour fit (two explanation tools contrasted, volume per receiver not varied, no later understanding or detection); not a rule 1 design, so the indirect-fit clause of rule 2 fails; rule 3; no cap. |
| P-2026-39 | HUM-3 remedy | Weak | Quiz score and task load: quasi-experimental; one major concern (measurement validity); test statistic and/or p-value only; neighbour fit (immediate quiz, no intake time or later understanding, comparator is another AI explainer and not the unchanged workflow); rule 2 fails; rule 3; no cap. |
| P-2026-41 | HUM-3 premise | Weak | Review length, result (b): quasi-experimental; two major concerns (confounding, measurement validity); neighbour fit (length of a review, no volume per receiver and period, AI use upstream of the code handoff not the exposure); rule 3; no cap. |
| P-2026-41 | HUM-3 mechanism | Weak | Lines commented on (b) and injected issues found (a): quasi-experimental; two major concerns each (confounding, measurement validity); neighbour fit (volume fixed by design, seeded issues, no later understanding or escaped defects); rule 3; no cap. |
| P-2026-41 | HUM-3 remedy | Weak | Injected issues found (a) and issues reported (b): quasi-experimental, two major concerns each (confounding, measurement validity); review time (c): three (also precision); neighbour fit (seeded issues in small programs, comparator is manual review and not the unchanged AI-assisted workflow, no later outcome); rule 3; no cap. |
| P-2026-42 | HUM-3 premise | Weak | Experiment 1, result (a): randomised; two major concerns (selection, transparency); p-values only; neighbour fit (added patches are the treatment, no count of content per reviewer, upstream AI use not stated); rule 3; E3 cap undecided and not applied, and it would not change the value (already Weak). |
| P-2026-42 | HUM-3 mechanism | Weak | Experiment 1 page time and time in review, result (a): randomised; two major concerns (selection, transparency); p-values only; at best partial fit (page time is near active checking time, but volume against available time, time per unit of content and later outcomes are not measured); two major concerns exclude rules 1 and 2 even with direct fit; rule 3; E3 cap undecided and not applied, and it would not change the value (already Weak). |
| P-2026-42 | HUM-3 remedy | Weak | Experiments 1 and 2 times against control, result (a): randomised; two major concerns (selection, transparency); p-values only; neighbour fit (closure and reviewer time without later understanding, detection or total effort; comparator is no AI patches); rule 3; E3 cap undecided and not applied, and it would not change the value (already Weak). |
| P-2025-03 | HUM-3 premise | Weak | Reviews and repositories reviewed per core contributor: quasi-experimental (difference-in-differences); two major concerns (measurement validity, transparency); standard errors reported; neighbour fit (counts per receiver without their size); rule 3; no cap. |
| P-2023-03 | HUM-3 mechanism | Weak | Later unaided tests: randomised; no major concerns; t and p only, no interval or standard error for the difference recorded; neighbour fit (later understanding after AI-assisted work without a volume measure); the stricter sentence on rule 2 excludes the indirect-fit clause without reported uncertainty; rule 3; no cap. |
| P-2026-10 | HUM-3 mechanism | Moderate | One-week unaided retest: quasi-experimental (within-subjects, counterbalanced); no major concerns; 95% intervals reported; neighbour fit (later performance after AI-assisted work without a volume measure, comparator is a human pair partner); meets every condition of rule 1 except fit, so rule 2, indirect-fit clause; no cap. |
| P-2026-11 | HUM-3 mechanism | Weak | Post-test across hint-writing conditions: randomised; one major concern (selection: 35 of 97 post-tests missing); p-value only for the learning result; neighbour fit (later understanding without a volume measure); a major concern and no reported uncertainty exclude the indirect-fit clause of rule 2; rule 3; no cap. |

Statements of rater B's three sessions, verbatim.

Group 1:

> Model ID: `claude-opus-5-6`. This is not the rows' author model (`claude-fable-5-2`), so I proceeded.
>
> **Read in full, from disk** (checkout `/tmp/rt177m1` at `5253ad9`):
> - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `.claude/agents/strength-rater.md`, `.claude/skills/validator-pitfalls/SKILL.md` and `evidence/README.md`.
> - In `governance/hypothesis-evaluation.md`, the whole *Source strength rubric* section (with *Concerns*, *Several results* and *Caps*) and the whole *Derived verdicts* section (E1 to E8). I did not read the rest of that file, apart from a listing of its headings.
> - `/tmp/s177m/rate1.txt` and `/tmp/s177m/prereg.md`.
> - The four briefs, whole, including each `## Source strength` checklist: `evidence/primary/2026-ai-reviewer-maintenance-burden.md`, `evidence/primary/2026-working-with-ai-agents-code-test-review.md`, `evidence/primary/2026-meta-radar-low-risk-code-review.md` and `evidence/primary/2026-fang-conversation-to-contribution.md`.
>
> **Read in part:** in `evidence/SOURCES.md`, only the rows for P-2026-31 to P-2026-34, limited to ID, source, review state, audit state and date. The `Can support` and `Current use` columns were not printed. I also saw the table header lines.
>
> **Could not read:** nothing on the list was unavailable.
>
> **Blindness:**
> - I opened none of the excluded files and saw no matrix value, no rating record and no other rater's table.
> - All four briefs contain their own provisional HUM-3 direction judgments, mostly `Cannot distinguish` and `indirect`, and some quote or paraphrase the HUM-3 card. Reading the briefs whole made these visible. They give no strength values. I judged fit from `/tmp/s177m/prereg.md` and took design classes and concern marks from the checklists.
> - The project instructions (`CLAUDE.md`) and two background notes about the coordinating session were in my context. None of them carries a rating.
>
> **Read-only:** I did not edit, commit, push or comment on anything.

Group 2:

> Model ID: `claude-opus-5-6`. This is not the rows' author model (`claude-fable-5-2`), so I proceeded.
>
> Disclosure: the briefs of all four sources name `claude-opus-5-6` as the primary agent that wrote them at intake (#177 AC-6 batch 2). Those were other sessions and I have no memory of them. The model that rates here is therefore the model that wrote the briefs and their checklists, though not the matrix rows. I took every mark as written.
>
> **Judgment that could change a value**
> - P-2026-36 is the only pair where the fit judgment decides the value. If fit were read as direct because of the outcome alone, rule 2's first clause would give `Moderate`. I read the rubric's "this hypothesis's outcome in this hypothesis's scope" as requiring the volume exposure in the pre-registration, so I give `Weak`.
> - The two pending cap cases (P-2026-33, P-2026-42) are not in this list. No cap changes any value above.
>
> **Read in full, from disk** (checkout `/tmp/rt177m1`, HEAD 5253ad9)
> - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `.claude/agents/strength-rater.md`, `.claude/skills/validator-pitfalls/SKILL.md` and `evidence/README.md`.
> - `governance/hypothesis-evaluation.md`: the whole sections *Source strength rubric* and *Derived verdicts* (lines 454 to 710), plus the section headings and the first lines of the file.
> - `/tmp/s177m/rate2.txt` and `/tmp/s177m/prereg.md`.
> - The four briefs, whole, including their checklists: `2026-yu-habituation-at-the-gate.md`, `2026-khojah-same-scrutiny-more-time.md`, `2025-collante-llms-code-review-process.md` and `2026-martin-lopez-more-code-less-understanding.md`, all under `evidence/primary/`.
>
> **Read in part**
> - `evidence/SOURCES.md`: only the four rows in scope, for identity and state. A first listing, cut at 600 characters per row, also showed the opening words of the finding summary. No `Current use` content was displayed.
>
> **Not opened**
> - None of the files the task forbids: `research/hypotheses/`, `report/`, `governance/reviews/`, `governance/memory.md`, `CHANGELOG.md` and `governance/repository-intelligence/`.
> - I have not seen a matrix value, a card rationale or the other rater's table. The briefs do contain their own provisional direction judgments for HUM-3 (such as "Cannot distinguish"). I saw them because whole briefs were required, and did not use them for strength.
>
> There was nothing I was asked to read that I could not read. I edited, committed, pushed and commented on nothing.

Group 3:

> Model ID: `claude-opus-5-6`. The rows' author is `claude-fable-5-2`, which is not my model, so I proceeded.
>
> **What I read in full, from disk** (checkout `/tmp/rt177m1` at `5253ad904eb7fc44108fa47d6ff1ba15a181815b`):
> - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `.claude/agents/strength-rater.md`, `.claude/skills/validator-pitfalls/SKILL.md` and `evidence/README.md`.
> - `/tmp/s177m/rate3.txt` and `/tmp/s177m/prereg.md`.
> - In `governance/hypothesis-evaluation.md`, the whole sections *Source strength rubric* and *Derived verdicts* (lines 454 to 710). Of the rest of that file I saw only the headings.
> - All seven briefs, whole, including each `## Source strength` checklist.
>
> There was nothing on the reading list that I could not read.
>
> **In `evidence/SOURCES.md`** I read only the rows of the seven sources, cut to their first part, and the table header lines. The cut let the `Current use` paths show for P-2025-03, P-2023-03, P-2026-10 and P-2026-11, and part of the `Can support` text for all seven. I used neither.
>
> **Blindness.** I opened none of the files the task excludes, and I saw no HUM-3 matrix value, no HUM-3 rating and no other rater's table. Some briefs show the following, none of which I used:
> - Strength words for other hypotheses: P-2025-03, P-2023-03 and P-2026-10 name `Weak` rows for COD-1 (and REV-1 for P-2025-03), and P-2023-03, P-2026-10 and P-2026-11 carry "Strength if used" remarks tied to HUM-1.
> - Provisional HUM-3 direction judgments: P-2026-39, P-2026-41 and P-2026-42. They give no strengths.
>
> **Judgment points:**
> - **P-2026-42, premise.** The checklist has no named result for "patches added to what the reviewer sees", so I used result (a), the randomised trials. The other named results are descriptive or uncontrolled and have three or more major concerns, so the value would be `Weak` with any of them.
> - **P-2023-03.** The brief says the paper reports intervals for each condition, but that an interval for the difference is not stated. I treated the difference as the result relied on, so uncertainty counts as not reported. If the per-condition intervals were accepted as reported uncertainty, the value would be `Moderate`.
>
> I edited, committed, pushed and commented on nothing.

## Agreement

`python3 tools/rating_compare.py` on the two tables: rated by both 29; agreed 29 (100.0%); Cohen's kappa 1.000. There is no disagreement to resolve.

Twenty-six pairs are `Weak` from both raters. Three are `Moderate` from both: `P-2026-38 | HUM-3 premise`, `P-2026-38 | HUM-3 mechanism` and `P-2026-10 | HUM-3 mechanism`, each by rule 2's indirect-fit clause (a design and marks that would give `Strong`, with a neighbouring outcome).

Judgment points the raters named, which did not make them differ:

- `P-2026-36 | HUM-3 mechanism`: both give `Weak` because volume is fixed by design, so the fit is indirect; both say the value would be `Moderate` if the fit were judged direct.
- `P-2023-03 | HUM-3 mechanism`: both give `Weak` because the brief records no interval or standard error for the difference between conditions; both say the value would be `Moderate` if the per-condition intervals counted as reported uncertainty.
- `P-2026-38 | HUM-3 mechanism`: both rate the overall estimate; both say the by-category results alone would be `Weak`.

## Caps (E3)

On 2026-12-25, after the rating sessions had started, the maintainer decided on a decision card in the project thread that the E3 cap covers P-2026-33 and P-2026-42 ("Cap both at Weak"). All six pairs of these two sources are `Weak` from both raters without the cap, and every session says a cap would not change the value. The matrix value is `Weak` by derivation and by the cap.
