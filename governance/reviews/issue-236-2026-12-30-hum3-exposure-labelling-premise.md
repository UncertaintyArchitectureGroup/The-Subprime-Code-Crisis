# Issue #236: HUM-3 premise, the two labelling reports and the task text (2026-12-30)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This file is part of the [labelling record](issue-236-2026-12-30-hum3-exposure-labelling.md), which compares the two reports and says what follows from them. It holds, for HUM-3 (premise: volume per receiver), the report of labeller A (`claude-sonnet-5-6`) and that of labeller B (`claude-opus-5-6`) as each session returned them, and the task text. No line of a report was changed. The labels here are each labeller's own; the matrix holds the current ones. File paths that begin with `/tmp/` name working directories that are not kept.

# Labeller A (`claude-sonnet-5-6`)

**HUM-3 premise: direction labelling of 13 pairs (second-labeller table, model claude-sonnet-5-6)**

Counts: 3 Consistent, 2 Weakens, 8 Not informative. No pair is held back for the maintainer. The record's only "goes to the maintainer" sentence is in 3.2 of the remedy entry and does not apply to this part. I changed nothing and wrote no files.

The task text matches the record and the rules.

Record fields used, word for word:
- **Exposure:** "measured AI use upstream of the handoff."
- **Outcome:** "direct, new content per receiving person and period (for example changed lines, requirement items or test cases to check), measured independently of any queue or delay. Neighbours: the number of changes per receiver without their size; the size of a change without the number of receivers; total output per author; elapsed review or merge time; self-reported volume."
- **Population:** "a node or handoff where one accountable person must take in output produced upstream with AI assistance; in registered sources, the code-to-review handoff."
- **Prediction:** "the volume per receiver rises. The card states no size."
- **Rivals:** "ALT-3 (changed task mix, scope or counting explains the higher volume); ALT-5 (who adopts, or a concurrent change in staffing or review policy, explains the association)."

## 1. Table

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-12 | HUM-3 premise | Consistent | ALT-3, ALT-5, neighbour | The label rests on PRs per reviewer, 2.0×, April 2026 against January–April 2025 (§IV-C, p. 8), untested, and on longer review and total cycle time of AI-labelled PRs (Table IV, p. 9), tested. These are the neighbours "number of changes per receiver" and "elapsed review or merge time", not content per receiver. AI use, the one element, is measured from tool logs, and the setting is inside the population. Both results rise; counting and mix (ALT-3) and the mandate, automated review and reviewer pool (ALT-5) predict the same, and no result removes either. |
| P-2025-11 | HUM-3 premise | Consistent | ALT-3, ALT-5, neighbour | PR review time +91% and average PR size +154%, with 98% more merged PRs, comparing each team's two lowest- and two highest-adoption quarters (report page, findings and method). These are elapsed review time, size of a change and output per author. AI adoption is measured and the setting is a code-review handoff. All rise; there is no concurrent control, so task mix, counting and concurrent change predict the same. |
| P-2026-04 | HUM-3 premise | Not informative | mixed-results | With agents, PRs opened per active engineer (+1.73 on 4.83, Fig. 3F) and submission-to-merge time (+1.99 days, Fig. 7A) rise against not-yet-adopters. Adopters' own average merge time falls, 2.49 to 2.36 days, from before to after adoption (App. Fig. A6), with no test. These are the neighbours output per author and elapsed merge time; AI adoption is measured and the setting is inside. The untested figure is barred only from counting favourably, so I read it as a result against (hard pair). |
| P-2026-16 | HUM-3 premise | Not informative | no-exposure | 59% of maintainers report increased contribution volume against 4% decreased (Fig. 3, n = 111), which is the neighbour "self-reported volume". The only upstream AI figure is an estimate of PRs that are "low-quality and/or AI-generated" (Fig. 2), which does not separate AI use. No AI use is measured for the conditions that the volume change compares. The setting (maintainers receiving PRs) is inside and the reported direction is a rise. |
| P-2025-03 | HUM-3 premise | Not informative | no-exposure | Repository PRs +4.3% (Table 5) and contributor-quartile commits and PRs (Tables 13, 14) compare languages with and without Copilot technical-preview support. "Individual Copilot use is unobserved", so availability is not measured AI use. The results also point both ways (top-quartile commits −19.3%), but no-exposure comes first in the order. |
| P-2026-31 | HUM-3 premise | Not informative | no-exposure | PRs reviewed per maintainer rise about 10% (Table 2), while human PR size falls about 14% (Table 4). The compared conditions differ in Copilot Reviewer, a tool on the receiving side. The source says: "We do not observe or classify the extent to which individual contributors use AI assistance." |
| P-2026-32 | HUM-3 premise | Weakens | — | Within reviewers, median review turnaround falls from 20.43 to 16.75 hours after the repository's first agent PR (§4.3, adjusted p < 0.001). This is the neighbour "elapsed review or merge time". The difference against controls (−1.54 hours, p = 0.090, Table 4) is not detected, but an unfavourable result counts if any tested analysis of the contrast detects it. Exposure is measured at repository level, and I find no favourable detected result with a stated direction on a named neighbour. |
| P-2026-33 | HUM-3 premise | Consistent | ALT-3, ALT-5, neighbour | Year over year, significant lines per human-landed diff +105.9%, diffs per developer +51%, and the share of diffs reviewed within 24 hours falls (§1, Fig. 1), all untested. These are size of a change, output per author and elapsed review time, not content per receiver. AI use is measured through the source's own AI share (Fig. 1b), and Meta's review handoff is inside. Undefined counting and concurrent change predict the same. |
| P-2026-34 | HUM-3 premise | Weakens | — | Commits per repository-month fall from 19.2 to 7.7 (median 4.8 to 1.0; §IV-B1, p < .001), and mean merged PRs from 4.1 to 3.9 (§IV-B3, p < .001), before against after the first AI chat log. I read these as output per author (median contributors stay 1.0) and changes per receiver (reviewers "low and stable"). The interrupted time series detects nothing, but an unfavourable result counts if any analysis detects it. The PR-openings rise does not count, because the time series does not detect it. |
| P-2026-35 | HUM-3 premise | Not informative | no-exposure | Median time from PR opening to review goes from 3.9 to 13.5 hours between each reviewer's early and late episodes (§3.1), untested; this is elapsed review time. Both episodes consist only of agent PRs, so by the source's measure the conditions do not differ in upstream AI use. PR size by month (§4.1) is negligible and also compares agent PRs with agent PRs. |
| P-2026-38 | HUM-3 premise | Not informative | no-exposure | Completeness is a median 84 with AI allowed against 35 without (§III-A, Table V), a form of output per author. Exposure is permission to use AI: "we did not collect detailed logs of AI tool usage". The study also has no handoff to another person, but no-exposure comes first in the order. |
| P-2026-41 | HUM-3 premise | Not informative | no-measure | Volume per reviewer is fixed by design, and program size is a level with no comparison (Table I). Review time (§III-C, Fig. 6) is active editor-session time, which I do not read as "elapsed review or merge time". The programs are also not described as produced with AI, which would give no-exposure; no-measure comes first. |
| P-2026-42 | HUM-3 premise | Not informative | no-exposure | TimeInReview rises 5.5% (p = .029) and WallClock 3.0% (not detected) in Experiment 1 (Table 4); both are elapsed review or merge time. The arms differ in AI-suggested fixes to the reviewer's own comments, shown at review, not in AI use upstream. "Whether the reviewed changes were themselves written with AI is not stated." |

## 2. Results considered, with exposure and setting

**P-2026-12**
- PRs per reviewer 2.0× (PR volume 3.1×, pool 1.5×); changes per receiver; April 2026 against January–April 2025; §IV-C p. 8, Fig. 4; no test; favours.
- Reviews per reviewer: median commented reviews flat, silent approvals up; changes per receiver; monthly series; Fig. 7; no test; commented part reported as flat, approvals favour.
- AI-labelled PRs, review lead +0.140/+0.181, pickup +0.112/+0.139, total cycle +0.154/+0.202; elapsed time; against other PRs of the same author and month; Tables IV, VI; detected; favour.
- Average review time per developer +0.111 (p < .05) with adoption; elapsed time; Table I; favours (the −0.029 mandate term is not an AI effect).
- 90th-percentile cycle time: peaks near 66 h and recedes; substantive-review PRs about 73 h against about 63 h before; elapsed time; Suppl. C-D, Fig. 12; no test; no clear direction overall.
- Median PR size 35 to 61 lines; size; descriptive; §IV-A; no test; favours.
- AI-labelled PRs about 56% more lines; size; §IV-C p. 9; no test; favours.
- Lines per PR and log average PR size: detected rise in the baseline model, not detected with month effects (+0.11, p < .10); size; Tables I, X; analyses disagree, so no favourable count.
- Files per PR: not detected in either model (Table X).
- Authored PRs per developer: detected in most estimators, not in Callaway–Sant'Anna (+0.162) or Borusyak (+0.132, p < .10); output per author; Tables I, II, IX; analyses disagree, so no favourable count.
- Lines and files per developer-month: detected in baseline, not with month effects; output per author; Table X; no favourable count.
- Raw PRs per developer 2.09× and merged PRs per engineer 2.31×; output per author; §IV-A, footnote 6; no test; rise, but tested analyses of adoption exist.
- Not used: inset of Fig. 7 (split by the reviewer's own adoption, not upstream use); coding lead (not review or merge time).
- Exposure: measured; "Measured from tool logs: a month counts as AI use if it has at least one accepted Cursor line or any Claude Code lines or spend". The load-ratio periods differ (AI-PR share about zero to about 90%, Fig. 2, broader label by the code).
- Setting: inside; "One mid-sized B2B software company", "developers acting as reviewers".

**P-2025-11**
- Merged PRs +98% and tasks +21%; output; lowest- against highest-adoption quarters; page findings; no test recorded for the contrast; favour.
- PR review time +91%; elapsed review time; same comparison; no unit given; favours.
- Average PR size +154%; size; "consistently associated"; favours.
- PRs touched per day +47%; touched, not received, so not used as a neighbour (it would also favour).
- Company level: "no significant correlation" for throughput and DORA metrics; non-detection, not a direction.
- Exposure: measured; "percent change between each team's two lowest-adoption and two highest-adoption quarters". Conditions differ in adoption.
- Setting: inside; "over 10,000 developers across 1,255 teams", "PR review time increases 91%".

**P-2026-04**
- Agents: PRs opened +1.73 (SE 0.58), merged +1.08 (0.50), commits +9.51 (3.50); output per author; event study; Fig. 3, A13B; detected; favour.
- Agents: lines +44.0% (not detected, Fig. 3B); issues +13.7% (not detected, Fig. 4B).
- Agents: submission-to-merge +1.99 days (0.64); elapsed merge time; Fig. 7A; detected; favours.
- Agents: wait to first comment +1.67 days and comment to merge +2.33 days; elapsed time; Fig. 7C; plotted intervals exclude zero; favour.
- Agents: raw merge time 2.49 to 2.36 days (median 2.21 to 2.15); elapsed merge time; same firms before and after; App. Fig. A6; no test; does not favour.
- Agents: raw PRs 6.08 to 7.65; App. Fig. A4; no test.
- Assistants: commits and PRs rise at month 16 (detected, Fig. 3); merge time −0.44 (0.35) not detected (A14A); wait and post-comment time not detected (A14C); raw merge time 2.54 to 2.50 (A6, untested, does not favour).
- Lines per PR: not detected for either tool (A15).
- Exposure: measured; "Firm adoption date: earliest seat activation (Copilot, Cursor) for assistants; earliest Claude Code API or GitHub agent signal". Conditions differ.
- Setting: inside; "655 firms; 720,542 workers", PR review with a "first comment from a human other than its author".

**P-2026-16**
- Contribution volume: 59% increased, 4% decreased; self-reported volume; Fig. 3; no test; favours.
- Review time: increased and reduced shares (64% increased in large projects; solo maintainers' reduced share "approaches or exceeds" increased); elapsed review time; Fig. 1; values partly chart-only; favours overall.
- 25% of incoming PRs "low-quality and/or AI-generated": a level, no comparison (Fig. 2).
- Exposure: not measured as AI use; the item above combines it with low quality.
- Setting: inside; maintainers among "234 qualified respondents".

**P-2025-03**
- Repository PRs +4.3% (detected) and commits +4.1% (p < .10); Table 5; PRs favour.
- Bottom-quartile commits +43.5% and PRs +17.7% (detected); output per author; Tables 13, 14; favour.
- Top-quartile commits −19.3% (detected); Table 13; does not favour.
- Core-quartile reviews +6.5% (p = .086); changes per receiver; Table 11; not detected.
- Exposure: not measured; "Individual Copilot use is unobserved".
- Setting: inside (open-source PRs with formal review).

**P-2026-31**
- PRs reviewed per maintainer +0.099 (human +0.079, bot +0.053); changes per receiver; Tables 2, 3; detected; favours.
- Human PR additions, files and commits down; size; Table 4; detected; does not favour.
- Bot PR additions +3.8% (detected); Table 4.
- Time to merge: shorter for human and longer for bot Copilot-reviewed PRs; Table 5; elapsed time.
- Exposure: absent upstream; "Contributors' own use of AI is not observed". Agent bot accounts are 1.7% of PRs and are not compared.
- Setting: inside.

**P-2026-32**
- Review turnaround, within reviewers: −18.0% (padj < 0.001); elapsed review time; §4.3; detected; does not favour.
- Turnaround against controls: −1.54 h (padj 0.090); Table 4; not detected.
- Developers' own PR size: within, not detected (padj 0.805); against controls +10.5 lines (padj 0.053), not detected; Table 2.
- Files changed and commits per PR: detected within developers, "despite identical medians", with no direction recorded; not detected against controls (Table 2).
- Not counted: description length +76.8% (detected; text about a change, not the size of the change); test-file and co-change rates (shares, not test cases per receiver).
- Exposure: measured; "we define the adoption point as the timestamp of the first observable" agent PR; controls "contain no agent activity". Conditions differ.
- Setting: inside (developers and reviewers on PRs in repositories with agent activity). Whether the analysed reviews include agent PRs is not stated.

**P-2026-33**
- Significant lines per human-landed diff +105.9%; size; year over year; §1, Fig. 1; no test; favours.
- Diffs per developer +51%; output per author; same; favours.
- Share reviewed within 24 hours falls (about 85% to 68%, read off Fig. 1d); elapsed review time; no test; favours.
- "Thousands of pending diff reviews": anecdote, no comparison.
- RADAR against human-reviewed diffs, wall time −35% and time to close lower (Table 6): conditions differ in the receiving tool, not in measured upstream AI use, so no direction for this part.
- Exposure: measured; "with agentic AI responsible for over 80% of that growth"; Fig. 1b splits "Human" and "AI".
- Setting: inside; diffs reviewed in Phabricator in "Meta's monorepo".

**P-2026-34**
- Commits per repository-month 19.2 to 7.7, source commits 13.4 to 4.7 (detected); time series −2.00% (not detected); §IV-B1; does not favour.
- PR openings 5.1 to 6.3 (detected); time series not detected; §IV-B3; favourable but does not count.
- Merged PRs 4.1 to 3.9 (detected); time series not detected; does not favour.
- PR merge time: "no significant increase"; non-detection.
- Churn per AI-related commit, total +7.1% and source −13.2% a month (§IV-A1): a trend among AI commits only, so no difference in exposure is used.
- Not used: issue resolution time (not review or merge); comments per PR.
- Exposure: measured; "We therefore define a repository's first observed AI adoption as the timestamp of its earliest AI-chat session in our dataset." Conditions differ.
- Setting: inside in form (PRs and reviewers in public repositories), with many solo projects; this matters less for a result against.

**P-2026-35**
- Latency 3.9 to 13.5 h; elapsed review time; early against late; §3.1; no test; rises.
- Monthly agent PR size, ρ = +0.02 (p = 0.009, "negligible magnitude"); size; §4.1; no direction.
- Agent reviews per month grow (Fig. 2): not per receiver.
- Agent against human comparison: approval only, not a neighbour.
- Exposure: present in all reviews; "pull requests submitted by AI coding agents". The compared conditions are alike.
- Setting: inside.

**P-2026-38**
- Completeness 84 against 35 (detected); output per author; §III-A, Table V; favours.
- Program size "usually larger"; size; §III-B; no count or test; favours.
- Implementation and answering time: not review or merge time.
- Exposure: not measured; "Exposure is therefore permission to use AI, not measured use".
- Setting: no handoff; "Longer work, large codebases, teams and code review are outside the study."

**P-2026-41**
- Program size 75 to 528 lines: a level (Table I).
- Review time: not significant, higher averages with a provided review (§III-C); not read as a neighbour.
- Issues and sentences written, lines commented on: the receiver's output, not a neighbour.
- Exposure: absent upstream; "no program is described as produced with AI".
- Setting: experiment with one reviewer per small program, no colleague as author.

**P-2026-42**
- TimeInReview +5.5% (p = .029, detected) and WallClock +3.0% (p = .095) in Experiment 1; +0.42% and +0.26% (not detected) in Experiment 2; elapsed time; Table 4.
- TimeSpent: active time, not a neighbour.
- Rollouts: "no regression", no values.
- Exposure: absent upstream; "a “No AI patches control” condition with a “GPT-4o AI suggestions” test condition".
- Setting: inside (Meta review).

## 3. Subgroups

No direction or code rests on a subgroup result.
- **P-2025-03:** quartile results are listed above; no-exposure decides. The brief does not record a correction for multiple tests.
- **P-2026-16:** the solo-maintainer contrast is a role subgroup and decides nothing.
- **P-2026-34:** the result rests on the main cohort (608 of 1,240 repositories), an analysis sample rather than a subgroup finding. The paper corrects within families of tests by Benjamini–Hochberg.
- **P-2026-12:** group and tier results decide nothing.

## 4. Favours / does not favour / no result

- P-2026-12: favours (load per reviewer, AI-PR times); several size and output analyses disagree among themselves.
- P-2025-11: favours.
- P-2026-04: favours in the tested estimates; the untested raw merge time does not.
- P-2026-16: favours.
- P-2025-03: both (PRs and bottom quartile favour; top-quartile commits do not).
- P-2026-31: both (PR count per maintainer favours; human PR size does not).
- P-2026-32: does not favour.
- P-2026-33: favours.
- P-2026-34: does not favour (PR openings alone favour, in one analysis only).
- P-2026-35: favours (latency, untested).
- P-2026-38: favours.
- P-2026-41: no result.
- P-2026-42: favours (Experiment 1 TimeInReview).

## 5. Hard pairs

- **P-2026-04 (other label: Consistent; ALT-3, ALT-5, neighbour).** The raw A6 merge time is the same contrast as the tested estimate. The rule bars an untested figure only "in the favourable direction", so I let it count against. It could also be read that the test decides the contrast, so the raw figure is no separate result. If so, the row is Consistent. The rules do not say whether a small untested figure against the prediction makes a row mixed.
- **P-2026-34 (other: Not informative, no-measure or null-imprecise).** The counts are per repository, not stated per author or receiver. If they are neither neighbour, only the undetected merge time remains, giving null-imprecise. The falsifier's "fewer are admitted" and the stable median of one contributor decided it.
- **P-2026-32 (other: Not informative, mixed-results).** It would be mixed if description length counts as size of a change, or if the unrecorded direction of the files-changed result is a rise. I also considered Contradicts and chose Weakens: a proxy measure, repository-level exposure, and a control comparison that detects nothing.
- **P-2026-16 (other: Consistent).** Whether a "low-quality and/or AI-generated" estimate measures AI use is open.
- **P-2025-03 and P-2026-38 (other: mixed-results; Consistent or outside-population).** "Measured AI use" against availability or permission. The rules do not say whether assignment to an AI condition without a log counts as measurement. I treated both alike.
- **P-2026-41 (other: no-exposure).** It depends on whether session time is "elapsed review or merge time".
- **P-2026-42 (other: Consistent).** It would be, if AI patches shown to reviewers counted as upstream AI use.
- **P-2026-12.** The label rests on the untested load ratio, because the tested output and size analyses disagree.

## 6. What I could see of earlier judgments

I saw no label, reason code or strength for any row. These passages could nudge a label, and none decided one:
- P-2026-41 *Repository interpretation*: "a setting where neither volume nor AI authorship of the code is present".
- P-2026-38: completeness "is not content per receiver".
- P-2026-32: "None of its outcomes is new content per receiving person".
- P-2026-31: "content per receiver is not computed", "a throughput count, not arrivals".
- P-2026-35: "A count of reviews done is throughput, not arrivals or content."
- P-2026-42: "It does not show what happens when AI-assisted authors send reviewers more code."
- P-2026-34: "the direction of more change arriving for review"; the screening record was called "one-sided".
- P-2025-11 and P-2026-04 *Repository interpretation* sections: the review bottleneck is the authors' reading.
- The record says the rows were "labelled in two rounds" and names which sources have rows in the remedy parts, with no values.

My spawn context carried two notes about maintainer decision cards allowing one more comparison. They say nothing about any label.

Several briefs record that claude-sonnet-5-6 reviewed the brief. That is my model, but those were reviews of briefs, not row labels.

## 7. Unclear, missing or contradictory

- The direction of an untested figure that opposes a tested estimate of the same contrast is not clearly stated (P-2026-04).
- "Measured AI use" is not defined for availability, permission, respondents' estimates or an attribution with no stated method.
- "Total output per author" and "changes per receiver" do not say how per-repository or per-project counts are read. "Self-reported volume" carries no per-receiver condition.
- "Elapsed review or merge time" does not say whether session time counts.
- The rules give no test for Weakens against Contradicts.
- The record's comparator asks for "a period set before testing". The briefs record no registered plan for the periods, and the rules give this no blocking reason.
- The rules do not say whether rivals are judged per result or per row when a row rests on several results.
- A change in elapsed time counts as a direction on volume, although it can move for reasons unrelated to volume. This decides P-2026-32.

## 8. What I read

All under `/tmp/lab236r7-premise-a/`:
- **Read in full:** `.claude/agents/strength-rater.md` (and the validator-pitfalls skill), `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the `evidence/SOURCES.md` extract, and all 13 briefs from first line to last.
- **`governance/reviews/issue-177-2026-12-17-hum3-preregistration.md`:** the whole file, including the mechanism and remedy sections you did not require.
- **`governance/hypothesis-evaluation.md`:** lines 39–118 and 255–712, which cover "Compare explanations", "Consistent and Not informative" and "Coherence line". The rest is unread.
- **Not read:** `governance/templates.md`.

I opened no originals and nothing outside that directory, apart from the task file.

## 9. Model ID

`claude-sonnet-5-6`

# Labeller B (`claude-opus-5-6`)

# Direction labelling, HUM-3 premise (13 pairs), labeller B

Record fields relied on, quoted from `governance/reviews/issue-177-2026-12-17-hum3-preregistration.md`:
- Population: "a node or handoff where one accountable person must take in output produced upstream with AI assistance; in registered sources, the code-to-review handoff."
- Exposure: "measured AI use upstream of the handoff." Elements (entry of 2026-12-29): "**Premise.** 1. measured AI use upstream of the handoff." There is one element.
- Comparator: "the same handoff before the measured AI use, or a comparable handoff without it, over a period set before testing."
- Outcome: "direct, new content per receiving person and period (for example changed lines, requirement items or test cases to check), measured independently of any queue or delay."
- Neighbours: "the number of changes per receiver without their size; the size of a change without the number of receivers; total output per author; elapsed review or merge time; self-reported volume."
- Prediction: "the volume per receiver rises. The card states no size."
- Falsifier: "stable or lower volume per receiver under measured AI use, for example because changes get smaller or fewer are admitted."
- Rivals: "ALT-3 (changed task mix, scope or counting explains the higher volume); ALT-5 (who adopts, or a concurrent change in staffing or review policy, explains the association)."

## 1. Labels

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-12 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | The label rests on the load per reviewer: PRs per month over the reviewer pool, 2.0× in April 2026 against January–April 2025 (§IV-C, p. 8). This is the neighbour "the number of changes per receiver without their size", untested, in the predicted direction. A tested neighbour agrees: total cycle time of AI-labelled PRs is longer (+0.202***, Table IV, p. 9). The one element is measured, by tool logs and by an AI-label share that goes from "near zero to ∼90%" (Figure 2), so the periods differ in it. The setting, code review in one B2B software company, is inside the population. ALT-3 fits because the rule for counting reviewers is not settled and PR size and mix changed. ALT-5 fits because mandate, review bots and calendar trend moved together. |
| P-2025-11 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | The label rests on average PR size +154% and PR review time +91%, each team's two highest-adoption against its two lowest-adoption quarters (report page). These are the neighbours "the size of a change without the number of receivers" and "elapsed review or merge time", both in the predicted direction. The one element is measured as team AI adoption, and the quarters differ in it by the source's own measure. The setting, PR review in 1,255 teams of several companies, is inside the population. No reviewer count or content per receiver is given (`neighbour`). Changed scope or counting (ALT-3) and time, tool or team changes without a concurrent control (ALT-5) predict the same. |
| P-2026-04 | HUM-3 premise | Not informative | mixed-results | After agent adoption, elapsed submission-to-merge time rises 1.99 days (SE 0.64, Fig. 7A, p. 55) and PRs opened per engineer rise 1.73 (SE 0.58, Fig. 3F), both detected. After assistant adoption, elapsed merge time falls in subgroups with 95% intervals that exclude zero: −30.0% in the bottom baseline-activity tercile and −24.3% in "other technical" (App. Fig. A21, p. 89), −22.5% in the middle repository tercile and −25.4% in the middle branches tercile (App. Fig. A27, p. 95). All are named neighbours ("elapsed review or merge time", "total output per author"). The one element is measured (seat activation, agent signals, take-up), the compared firm-months differ in it, and the setting (code review at 655 firms) is inside the population. The rules do not let a favourable estimate set aside a detected contrary subgroup result. |
| P-2026-16 | HUM-3 premise | Not informative | no-exposure | The result is self-reported: 59% of maintainers report increased contribution volume and 4% decreased (Figure 3, n = 111), the neighbour "self-reported volume", in the predicted direction. The one element is missing. The only item on incoming AI use is an estimated share "that are low-quality and/or AI-generated" (Figure 2), which "combines the two", and the brief lists the share of AI-generated PRs under what the source does not establish. No AI-use measure is recorded for the two states that "increased" compares. The setting, open-source maintainers who receive contributions, is inside the population. |
| P-2025-03 | HUM-3 premise | Not informative | no-exposure | Project activity rises (+17.7% lines added, +4.3% PRs, Table 5, p. 16), but commits of the top activity quartile fall 19.3% (Table 13, p. 29); the latter is the neighbour "total output per author". The one element is missing: exposure is language support in the technical preview, and "Individual Copilot use is unobserved" (§3.1). The compared languages therefore differ in availability, not in measured use. The setting, Microsoft-owned open-source repositories with PR review, is inside the population. The code applies whatever the results; one of them goes against the prediction. |
| P-2026-31 | HUM-3 premise | Not informative | no-exposure | Maintainers review about 10% more PRs per month after adopting Copilot Reviewer (0.099, SE 0.036, Table 2), the neighbour "the number of changes per receiver without their size". Human PRs get smaller (additions −14.1%, files −33.8%, Table 4), which goes against the prediction on the size neighbour. The one element is missing: the exposure is an AI tool on the receiving side, and "We do not observe or classify the extent to which individual contributors use AI assistance." The setting, PR review by maintainers of public Python repositories, is inside the population as a handoff. |
| P-2026-32 | HUM-3 premise | Weakens | — | The label rests on median review turnaround falling from 20.43 to 16.75 hours after a repository's first agent-authored PR (−18.0%, padj < 0.001, §4.3, p. 67:8), the neighbour "elapsed review or merge time", against the prediction. The comparison with controls does not detect it (−1.54 h, padj 0.090, Table 4), but for one contrast an unfavourable result counts if any tested analysis detects it. The one element is measured at repository level: agent-authored PRs are identified, none before the adoption point and some after. The setting, code review in open-source repositories with sustained agent activity, is inside the population. No favourable result is detected on a named neighbour (own PR size +10.5 lines, padj 0.053). |
| P-2026-33 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | The label rests on year-over-year telemetry: significant lines per human-landed diff +105.9% and diffs per developer per month +51% (abstract; §2.5, p. 3; Figure 1), with the share of diffs reviewed within 24 hours falling (Figure 1d). These are the neighbours change size, output per author and elapsed review time, all untested and all in the predicted direction. The one element is measured: Figure 1b splits the current year into about 30 human and 121 AI, against 100 human the year before. The setting, diff review at Meta, is inside the population. No reviewer count is given (`neighbour`). Changed mix or counting, for example whether bot diffs are counted (ALT-3), and other changes over the year (ALT-5) predict the same. |
| P-2026-34 | HUM-3 premise | Weakens | — | The label rests on commits falling after the first logged AI chat: mean 19.2 to 7.7 per repository-month (p < .001, q < .001, §IV-B1, p. 7), by the brief's calculation 13.7 to 4.5 per active contributor. I read this as the neighbour "total output per author", because the median repository has one committing contributor; it goes against the prediction. The one element is measured (first logged AI chat and AI-related commits), and the periods differ in it by that measure. PR openings rise (5.1 to 6.3), but the time-series models detect no reliable change, so that favourable result does not count. The setting is public repositories with PR review, many solo-maintained, so it fits the population only in part; a contrary result counts all the same. |
| P-2026-35 | HUM-3 premise | Not informative | no-exposure | Median time from opening to review rises from 3.9 to 13.5 hours between a reviewer's early and late episodes (§3.1, p. 2), the neighbour "elapsed review or merge time", untested, in the predicted direction. The two episodes do not differ in the element by the source's measure, because all the reviews are of AI-agent PRs. By *The conditions compared* the difference therefore gives no direction. The only other neighbour result, agent PR size over the months (ρ = +0.02), is called "negligible magnitude". The setting, repeat reviewers of agent PRs on GitHub, is inside the population. |
| P-2026-38 | HUM-3 premise | Not informative | no-exposure | Participants complete more of the task with AI allowed (+42.99 points, 95% CI [36.26, 49.72], Table V, p. 8), which I read as the neighbour "total output per author", in the predicted direction. The one element is missing. The brief says "Exposure is therefore permission to use AI, not measured use", and there is no handoff for that use to be upstream of. The setting (individual tasks, "code review are outside the study") also does not meet the population's "handoff where one accountable person must take in output produced upstream". `outside-population` would fit too, but `no-exposure` comes first. |
| P-2026-41 | HUM-3 premise | Not informative | no-exposure | Total review time shows no detected difference between manual and AI-supported review (means 42, 56 and 57 minutes, §III-C, p. 8). I read this as the neighbour "elapsed review or merge time". The one element is absent: the treatment is a ready-made review given to the receiver, and "no program is described as produced with AI". Volume per reviewer is "fixed by design". The setting is a code-review task, but without AI-assisted upstream output. |
| P-2026-42 | HUM-3 premise | Not informative | no-exposure | Diffs are 5.5% longer in review when AI patches are visible to reviewers (TimeInReview, p = .029, Table 4, p. 9), the neighbour "elapsed review or merge time", in the predicted direction. The one element is missing: the AI content is a proposed fix to the reviewer's own comment, and "whether the reviewed changes were themselves written with AI is not stated". The compared arms differ in what the tool shows in review, not in AI use upstream. The setting, diff review at Meta, is a code-to-review handoff. |

## 2. Results considered

"Detected" means a test or interval at 5% (or stricter) excludes no difference. "Untested" means the brief records neither.

**P-2026-12**
- Load per reviewer (changes per receiver without size): April 2026 against January–April 2025, 2.0×; §IV-C, p. 8; untested; favourable.
- Median reviewer's reviews (changes per receiver): silent approvals "roughly doubled", commented reviews flat at about 3 a month; p. 9, Figure 7; untested; favourable, and no change.
- Median PR size (size of a change): 35 to 61 lines, baseline to April 2026; p. 7; untested; favourable.
- Lines per PR by adoption: +0.28*** in the baseline model, +0.11 (p < 0.10) with month effects; Table X. The analyses disagree, so it does not count.
- Size of AI-labelled against other PRs: +0.45, medians 66 against 41; p. 9; untested; favourable.
- PRs per developer (output per author): 21.2 to 44.3; p. 6; untested. By adoption: +0.354***, +0.201*** with month effects, imputation +0.132 (p < 0.10), Callaway–Sant'Anna +0.162 not detected; Tables I and IX. The analyses disagree, so the adoption effect does not count.
- Elapsed review or merge time, AI-labelled against other PRs: total cycle +0.202***, review lead +0.181***, pickup +0.139***; Tables IV and VI; detected; favourable.
- Average review time by adoption: +0.111*; Table I; detected; favourable. The term for the months after the mandate is −0.029, not detected.
- 90th-percentile cycle time: peaked near 66 hours, then receded; with substantive review about 73 hours in 2026 against about 63 before; p. 15; untested. No pre-period value is recorded for all merged PRs and the peak month is not dated, so the recession gives no direction.
- Reviews around a developer's own adoption (Figure 7, inset): follows the reviewer's own AI use, not use upstream; not used.
- Exposure: "Measured from tool logs"; label share about zero in January–April 2025 and 91% at the end (Figure 2). Conditions differ. Setting: "One mid-sized B2B software company"; inside.

**P-2025-11**
- Average PR size (size of a change): +154%; page; the source's filter reports only metrics with p < 0.05, no test printed for the figure; favourable.
- PR review time (elapsed review time): +91%, "no unit or subject beyond this"; same basis; favourable.
- Merged PRs per developer (output per author): +98%; same basis; favourable. At company level "no significant correlation" for throughput; not detected.
- PRs touched per day: +47%, a "measure of context switching, not pull requests produced"; not a named neighbour.
- Exposure: "each team's two lowest-adoption and two highest-adoption quarters"; conditions differ. Setting: "over 10,000 developers across 1,255 teams"; inside.

**P-2026-04** (19 November 2026 edition)
- Submission to merge, agents (elapsed merge time): +1.99 days (SE 0.64) on 3.56, against not-yet-adopters; Fig. 7A, p. 55; detected; favourable.
- Wait to first human comment +1.67 days (about +0.50 to +2.84), first comment to merge +2.33 (about +0.77 to +3.88), agents; Fig. 7C, p. 37; detected; favourable.
- Submission to merge, assistants, all firms: month 16 −0.44 (SE 0.35), pooled −0.33 (0.23); App. Fig. A14A; not detected.
- Submission to merge, assistants, subgroups: −30.0%, −24.3% (A21), −22.5%, −25.4% (A27); 95% intervals exclude zero; detected; against.
- Adopters' own merge time, eight months before against months 1–12 after agents: mean 2.49 to 2.36 days; App. Fig. A6; untested; against. The label does not need it (see section 7).
- PRs opened per engineer (output per author): agents +1.73 (0.58), pooled +0.79 (0.28), Fig. 3F; assistants +0.89 (0.36), pooled +0.51 (0.20); detected; favourable.
- Lines added per engineer, agents: +2,113.65 (1,401.59), not detected in the main model, detected by other estimators (App. Fig. A7). The analyses disagree, so it does not count.
- Lines added per PR (size of a change): agents −221.76 (239.01), assistants +92.8 (173.9); App. Fig. A15; not detected.
- Backlog size, agents: +0.51 (0.07); a queue measure, not a named neighbour.
- Exposure: "earliest seat activation (Copilot, Cursor) for assistants; earliest Claude Code API or GitHub agent signal"; take-up 35.30%; conditions differ. Setting: code review at Jellyfish customer firms; inside.

**P-2026-16**
- Self-reported volume: 59% increased, 4% decreased; Figure 3, n = 111; untested; favourable. The periods compared are not recorded.
- Reported review time (elapsed review time, self-reported): increased for 64% (large), 46% (small), 55% (medium projects); Figure 1, n = 174; untested; favourable. Reduced shares are chart-only; for solo maintainers they "approach or exceed" the increase.
- Estimated time reduction of 44% for code review with AI (Figure 19): effect of the respondent's own AI use; not upstream.
- Exposure: "Average estimated percentage of incoming PRs that are low-quality and/or AI-generated", 25%; combined and one-time. Setting: open-source maintainers and contributors; inside.

**P-2025-03**
- Lines added per project +17.7% (p < .01), PRs +4.3% (p < .01), commits +4.1% (p < .10): supported against other languages; Table 5, p. 16. Per project, not per author; upward.
- Commits per contributor (output per author): top quartile −19.3% (p < .001), against; bottom quartile +43.5% (p < .001), favourable; Table 13.
- PRs per contributor: bottom quartile +17.7% (p < .001), favourable; top quartile p = .147, not detected; Table 14.
- Reviews by top-quartile contributors (changes per receiver): +6.5%, −0.9 to +14.4%; Table 11; not detected.
- Exposure: "Exposure is language availability in a selected OSS setting, not randomized or individually observed use"; not measured. Setting: 2,755 Microsoft-owned repositories; inside.

**P-2026-31**
- PRs reviewed per maintainer (changes per receiver): 0.099 (0.036), +10.4%; Table 2; detected; favourable.
- Same by author type: human 0.079 (0.037), bot 0.053 (0.015); Table 3; detected; favourable.
- Size per human PR: additions −0.152 (0.061), files −0.413 (0.145), commits −0.173 (0.066); Table 4; detected; against.
- Size per bot PR: additions 0.037 (0.015); detected; favourable. Files and commits not detected.
- Time to merge: Copilot-reviewed human PRs sooner (HR 1.042), bot PRs later (HR 0.785); Table 5; detected; against, and favourable.
- Exposure: Copilot Reviewer in the maintainer's own review process; "Contributors' own use of AI is not observed". Setting: maintainers of 3,937 Python repositories; a code-to-review handoff.

**P-2026-32**
- Review turnaround (elapsed review time), before/after within reviewers: 20.43 to 16.75 h, −18.0%, padj < 0.001; §4.3, p. 67:8; detected; against.
- Same, against controls: −1.54 h, padj 0.090; Table 4; not detected.
- Developers' own PR size (size of a change), before/after: padj 0.805; against controls +10.5 lines, padj 0.053; Table 2; not detected.
- Files and commits per PR, before/after: padj 0.004 and 0.022 "despite identical medians", direction not recorded; against controls not detected.
- PR description length: 304.0 to 537.5 characters, also against controls (padj < 0.001); Table 2; detected, upward. Not read as the size of a change (section 5).
- Exposure: "the first observable agent-authored pull request"; controls "contain no agent activity"; conditions differ. Setting: 103 open-source repositories with sustained agent activity; inside.

**P-2026-33**
- Significant lines per human-landed diff (size of a change): +105.9% year over year; abstract; untested; favourable.
- Diffs per developer per month (output per author): +51%, "80%+ … attributed to agentic AI assistance"; §1, §2.5; untested; favourable.
- Share of diffs reviewed within 24 hours (elapsed review time): about 85% to about 68%, read off Figure 1d; untested; favourable.
- RADAR against human-reviewed diffs: time to close "over 330%" lower, wall time 35% lower; Table 6; untested. The groups differ in the review system; AI use upstream is reported for neither, so no direction.
- Exposure: Figure 1b, about 30 "Human" and 121 "AI" against 100 "Human" the year before; conditions differ. Setting: Meta's monorepo, diffs reviewed in Phabricator; inside.

**P-2026-34**
- Commits per repository-month: 19.2 to 7.7, median 4.8 to 1.0, p < .001; §IV-B1, p. 7; detected; downward. Time-series trend −2.00%, not significant. Validation cohort "a significant decline".
- Commits per active contributor (output per author; brief's own calculation, "indicative only"): 13.7 to 4.5; untested; against.
- PR openings per repository: 5.1 to 6.3, p < .001; §IV-B3, p. 8; upward, but the time-series models show "no reliable" change, so it does not count. Merged PRs 4.1 to 3.9, p < .001; slightly downward.
- PR merge time (elapsed merge time): "showed no significant increase", no values; not detected.
- Churn per AI-related commit (size of a change): total +7.1% a month (p = .007), source code −13.2% a month (p = .002); §IV-A1. Both ends are AI-related commits, so no direction.
- Exposure: "first observed AI adoption as the timestamp of its earliest AI-chat session"; AI-related commits 44.3% of later commits on average; conditions differ. Setting: public repositories "relatively small or solo-maintained"; inside only where someone other than the author reviews.

**P-2026-35**
- Time from opening to review (elapsed review time): 3.9 to 13.5 h, early against late episode; §3.1, p. 2; untested; upward. Both episodes are agent PRs.
- Median size of agent PRs by month (size of a change): ρ = +0.02, p = 0.009, "negligible magnitude"; §4.1; not a direction.
- Agent reviews per month in the data set: about 0.4 to 5.9 thousand (Figure 2); reviewers per month not given; not a named neighbour.
- Exposure: "pull requests submitted by AI coding agents"; alike in both episodes. Setting: 400 repeat reviewers, repositories with at least 100 stars; inside.

**P-2026-38**
- Task completeness (read as output per author): median 84 with AI, 35 without; +42.99 points, CI [36.26, 49.72]; §III-A, Table V; detected; favourable.
- Program size: "usually larger for the WAI treatment", no count; §III-B, p. 11; untested; favourable.
- Exposure: "permission to use AI, not measured use"; "we did not collect detailed logs of AI tool usage". Setting: individual tasks of up to 75 minutes; "any handoff to another person" is not measured; outside.

**P-2026-41**
- Total review time (read as elapsed review time): means 42 (manual), 56 (ChatGPT review), 57 (complete review) minutes; §III-C, p. 8; reported not significant; not detected.
- Volume per reviewer: not measured, "fixed by design".
- Exposure: automated review given to the reviewer; "no program is described as produced with AI"; absent. Setting: 29 developers reviewing small programs; no AI-assisted output upstream.

**P-2026-42**
- TimeInReview (elapsed review time), Experiment 1: +5.5%, p = .029; Table 4, p. 9; detected; favourable. Experiment 2: +0.42%, p = .86; not detected.
- WallClock (time to close), Experiment 1: +3.0%, p = .095; Experiment 2: +0.26%, p = .67; not detected.
- TimeSpent, Experiment 1: +6.7%, p ≪ .001: active page time, not a named neighbour of this part.
- Exposure: AI patches shown in review, "not the change under review"; upstream use "not stated". Setting: diff review at Meta; a code-to-review handoff.

## 3. Subgroups

- **P-2026-04** (the code rests on them). For assistants and merge time the brief lists these splits: baseline-activity terciles (3), seniority (number of groups not recorded), software areas (front end, back end, other technical), take-up terciles (3), firm-size terciles (3), customer industry (four groups by the agent figure), product or input (2), repository terciles (3), branches terciles (3). That is about 24 groups plus the seniority groups. Four have a detected fall. The brief records no correction for multiple tests. It says the paper's equality tests across groups are mentioned but not reported.
- **P-2025-03** (code does not rest on them): four activity quartiles; the brief does not record a correction.
- **P-2026-32**: the result is for all 532 reviewers active in both periods, not a subgroup; p-values are adjusted by Benjamini–Hochberg "across 11 tests".
- **P-2026-34**: the result is for the main cohort of 608, not a subgroup; Benjamini–Hochberg "within families of related tests".
- All other pairs: no subgroup result decides the label or the code.

## 4. Favours / does not favour / no result

- P-2026-12: favours.
- P-2025-11: favours.
- P-2026-04: both. Agents favour; detected assistant subgroups do not favour.
- P-2026-16: favours.
- P-2025-03: both. Project lines and PRs up; commits of the top quartile down (does not favour).
- P-2026-31: both. More PRs per maintainer; smaller human PRs (does not favour).
- P-2026-32: does not favour.
- P-2026-33: favours.
- P-2026-34: does not favour. Commits down; the rise in PR openings is not reliable.
- P-2026-35: favours. Longer time to review.
- P-2026-38: favours. More output per person.
- P-2026-41: no result. No difference detected.
- P-2026-42: favours. Longer time in review in Experiment 1.

## 5. Hard pairs

No sentence of the record sends a premise pair to the maintainer first, so all 13 are in the table.

- **P-2026-04.** Other label: Consistent (neighbour, ALT-3, ALT-5). Decided by the sentence that a detected subgroup result against the prediction is never set aside. Left open: the contrary subgroups concern assistants, whose own pooled estimate is a non-detection, while the favourable estimate is for agents. The rule names only the case of a favourable pooled estimate. The intervals are read by the brief from plots, with no correction for many groups.
- **P-2026-16.** Other label: Consistent (neighbour, ALT-3, ALT-5). It would follow if the 25% "low-quality and/or AI-generated" item counted as a poor measure of AI use, since "How well the exposure is measured is a matter of strength". I did not count it, because the item does not separate AI use from low quality, and no AI measure is recorded for the states that "increased" compares.
- **P-2026-32.** Other labels: `mixed-results`, if longer PR descriptions counted as "the size of a change"; `null-imprecise`, if only the comparison with controls counted. The source measures PR size separately in lines, so I did not read description length as size. The rule on disagreeing tested analyses decides the second point.
- **P-2026-34.** Other label: `null-imprecise`. It would follow if commits per repository were not accepted as "total output per author", since merge time is then the only named neighbour and is a non-detection. Decided by the median of one committing contributor and the brief's per-contributor figures. PR openings were read with the same tolerance and fail on the time-series result.
- **P-2026-35.** Other label: Consistent (neighbour, ALT-3, ALT-5). Decided by *The conditions compared*: both episodes consist of agent PRs only. The monthly growth in agent reviews is not reported for the two episodes.
- **P-2026-38.** Other label: `outside-population`. It would follow if a randomised permission to use AI counted as measured use. Decided by the brief's words "not measured use" and by the absence of a handoff.
- **P-2025-03.** Other code: `mixed-results`, if language availability counted as measured use. The direction is Not informative either way.
- **P-2026-41.** Other code: `no-measure`, if logged session time counted as active checking time and not as elapsed review time. The direction is Not informative either way.

## 6. What I could see of earlier judgments

None of these decided a label.
- The record, premise section: "Registered sources already known (IDs): P-2025-11, P-2026-04, P-2026-12, P-2026-16", and "Expected strongest test type: straw in the wind from one firm's observational series and vendor telemetry at one handoff". With neighbours such as "self-reported volume", listed after results were known, these let a reader guess which sources were expected to bear on the part.
- The record, entry of 2026-12-29: a table (not shown) says which rows another reading would treat differently.
- The briefs of P-2026-31, P-2026-32, P-2026-33, P-2026-34, P-2026-35, P-2026-38, P-2026-41 and P-2026-42 say in which HUM-3 matrices each source has a row, without the label.
- Interpretive sentences left in the briefs that come near a judgment on this part:
  - P-2026-31, *Repository interpretation*: "not AI assistance upstream".
  - P-2026-34, *Repository interpretation*: "which is the direction of more change arriving for review"; and *Current state*: the screening record was found "one-sided".
  - P-2026-38, *Repository interpretation*: "it is not content per receiver".
  - P-2026-41, *Repository interpretation*: "a setting where neither volume nor AI authorship of the code is present".
  - P-2026-42, *Repository interpretation*: "It does not show what happens when AI-assisted authors send reviewers more code"; and its screening comparison, which ties the source to the remedies.
- Strength checklists and the E3-cap notes (P-2026-04, P-2026-33, P-2026-42; also P-2025-11) are visible. They are marks of the source, not of a row.
- My model, `claude-opus-5-6`, is named as author of the briefs of P-2026-35, P-2026-38, P-2026-41 and P-2026-42, of the last two rewrites of the P-2026-12 brief dated 2026-12-25 and 2026-12-28, and of dated entries of the record, including the element list. The rows are by `claude-fable-5-2`. I have no memory of those sessions.
- Background passed to me at launch held two maintainer answers allowing another short check of descriptions. It said nothing about any row or label.

## 7. Unclear, missing or contradictory

1. *The conditions compared* covers a measure that shows both conditions alike or "is reported for neither". It does not cover a measure reported for one condition only, or a self-reported change with no stated periods (P-2026-16).
2. The element says "measured AI use". Neither the rules nor the record says whether assigned permission (P-2026-38) or tool availability (P-2025-03) is measured use, or only a poorer measure of it.
3. An untested figure for a tested contrast "does not count in the favourable direction". The rules do not say whether it counts in the unfavourable one (P-2026-04, App. Fig. A6).
4. "total output per author" does not say how output reported per repository is read (P-2026-34, P-2025-03).
5. "the size of a change" does not say whether a longer PR description counts (P-2026-32).
6. The rules do not say whether a brief's own derived calculation counts as a result of the source (P-2026-34, commits per contributor).
7. The sections I was given do not say when a contrary result on a neighbour is `Weakens` and when `Contradicts`. I used `Weakens`, because no contrary result here is on the direct outcome.
8. The record does not give the predicted direction of each neighbour. I took longer elapsed time, larger changes and more output as favourable.
9. The subgroup rule turns one detected contrary group among many into `mixed-results`, with no allowance for multiplicity when the source corrects for none (P-2026-04).
10. I found no conflict between the task text and the record or the rules.

## 8. What I read

All in `/tmp/lab236r7-premise-b`:
- In full: `.claude/agents/strength-rater.md`, `.claude/skills/validator-pitfalls/SKILL.md`, `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md` (extract), and `governance/reviews/issue-177-2026-12-17-hum3-preregistration.md` (whole file, not only the sections asked for).
- `governance/hypothesis-evaluation.md`: from the start to the end of "Compare explanations", and "Evidence matrix", "Consistent and Not informative" and "Coherence line". Left unread: "Inventory the whole node" to "Direction and certainty", "Occurrence parts", "Source strength rubric", "Derived verdicts" and everything after.
- `governance/templates.md`: only the template "Re-labelled evidence matrix" and the lines just after it.
- The 13 briefs under `evidence/primary/`, each from the first line to the last. For P-2026-04 I judged from the 19 November 2026 edition; the 4 August sections are history.
- Outside the directory: the task file `/tmp/s177h/p236/step7/tasks/label-premise-b.txt`. The project `CLAUDE.md` was loaded into my context at launch. I opened no other checkout, no original and no web page, and wrote no file.

## 9. Model ID

`claude-opus-5-6`

# The task text

The text given to labeller A. That of labeller B differs only in the last letter of the working directory.

````text
You are the strength-rater (role file .claude/agents/strength-rater.md) for repository UncertaintyArchitectureGroup/The-Subprime-Code-Crisis, asked for a DIRECTION LABELLING (the section "Direction labelling (#236)" of your role file), not a strength rating. The matrix is a causal part of the hypothesis HUM-3, its premise.

WHERE YOU WORK. Work only in the read-only directory /tmp/lab236r7-premise-a. It is a partial copy of the repository at commit 41849f86ba8022d98480b9ca7a71a1ce65dd2e51. It holds AGENTS.md, DOCTRINE.md, GLOSSARY.md, your role file and its skill, governance/hypothesis-evaluation.md, governance/templates.md, evidence/README.md, an extract of evidence/SOURCES.md with the identity and the state of each source, and copies of the pre-registration record and of the briefs. A script removed from these copies the statements of the direction, reason code or strength of a source's row; "[passage removed]" marks each place. Every other file is left out on purpose, to keep you blind: the card, the matrices, the register, the other review records, the handoff file and the changelog. Where a text names or links a file that is not in the directory, skip it, and do not look for it anywhere else: not in another checkout on this machine, not on GitHub, not on the web. Do not open the original of a source, and do not fill a gap from memory of it. Do not edit, commit, push or comment anywhere. Scratch notes go in a new directory under /tmp.

BLINDNESS. If a text in the directory still says or lets you infer how a row of these matrices is, was or was expected to be labelled or rated, do not use it, and list the place in your report under "What I could see of earlier judgments". If you know from any background given to you how these rows were labelled or rated, or what another model said about them, say so there too. Neither may decide a label. If you are claude-fable-5-2, which wrote these rows, stop and say so.

READ FIRST, in full: your role file; AGENTS.md; DOCTRINE.md; GLOSSARY.md; evidence/README.md; in governance/hypothesis-evaluation.md the sections "Compare explanations", "Consistent and Not informative" and "Coherence line"; and in governance/reviews/issue-177-2026-12-17-hum3-preregistration.md the opening paragraphs, the section "HUM-3 premise (part 1: volume per receiver)" and the section "Post hoc changes" with all its entries. The record is the only statement of the population and setting, the exposure, the comparator, the outcome with its direct measure and neighbours, the prediction, the falsifier and the rivals. Where you rely on one of its fields or on a rival, quote it; do not put it in other words. If this text differs from the record or from the rules, follow the record and the rules, and say so.

PAIRS TO LABEL. Each of these 13 against "HUM-3 premise": P-2026-12, P-2025-11, P-2026-04, P-2026-16, P-2025-03, P-2026-31, P-2026-32, P-2026-33, P-2026-34, P-2026-35, P-2026-38, P-2026-41, P-2026-42.

Find the path of each brief in the extract of evidence/SOURCES.md. Read each brief in full, from the first line to the last, and leave no section out. Judge a pair from its own brief and the record, whatever another brief says about that source.

WHAT TO ASSIGN. For each pair exactly one Direction (Supports, Weakens, Contradicts, Consistent, Not informative) and a Reason, by the rules of "Consistent and Not informative".
- Supports, Weakens, Contradicts: Reason is —.
- Consistent: Reason is a comma list of every blocking reason, written as neighbour or as the ID of a rival that the record names for this part.
- Not informative: Reason is exactly one of no-measure, no-exposure, other-part, mixed-results, null-imprecise, outside-population, chosen by the order that the rules give.
Label every pair, and apply the rules in the same way to every pair, whatever its result. Where the rules and the record do not say how a pair should be labelled, choose the label that they come closest to requiring as written, and list the pair under "Hard pairs" with what they leave open. Where the record itself says that a pair is not labelled yet or goes to the maintainer first, leave it out of the table and list it there with the record's sentence.

Work in this order for each pair, and write down each step before you choose the label:
1. List every result of the brief on the outcome or on a neighbour that the record names. For each: the measure and which field or neighbour it is; the comparison; the source location; whether the brief reports a test or an interval for that comparison, and what it shows; the direction.
2. Take the elements of the exposure that the record's entry of 2026-12-29 lists for this part, one by one, by "An exposure with several elements" of the rules. For each element say whether the source measures it, and quote the words of the brief that show it. Then, for each result of step 1 that compares groups or periods, say by "The conditions compared" of the rules whether the conditions differ in the exposure by the source's own measure, or which other case of that rule the result falls under.
3. Say whether the setting is inside the population that the record names, and quote the words of the brief that show it.
4. Then choose Direction and Reason, and name the result that the label rests on.

OUTPUT, in this order:
1. A Markdown table with exactly the columns "Source ID | Hypothesis | Direction | Reason | Why" (Hypothesis cell: HUM-3 premise), one row for each pair, in the order above, each Source ID once and no other rows. The Why cell, in two to five sentences: the result that the label rests on, by its measure, its comparison and its source location; whether that measure is the record's outcome or which named neighbour; which elements of the exposure are measured and which is missing; whether the setting is inside the record's population; the direction of the result; and why each blocking reason, or the one code, applies.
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
