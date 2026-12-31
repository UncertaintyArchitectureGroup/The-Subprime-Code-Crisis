# Issue #236: what the briefs of P-2026-36, P-2026-37, P-2026-41, P-2026-42 left out, report 5 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-36

## 1. What was opened and searched

- Original: /mnt/project-files/source-originals/P-2026-36-arxiv-2606.26505v2.pdf, 13 pages. All text read (`pdftotext -layout`), through the references.
- Seen as images: pages 3 to 10 (Figures 1 to 10, Tables II to IV); Figures 7 to 10 again as enlarged crops. Table I was read as text. Pages 1, 2 and 11 to 13 were read as text only. The paper has no appendix.
- Not opened: the replication package.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 mechanism: exposure (checking time); outcome (review time) | Gaze timelines show how long single reviews lasted (read by eye, approximate seconds). Test manager: unlabelled storage.py about 190, labelled utils.py about 430. Developer with 2 years: unlabelled storage.py about 520, labelled utils.py about 590. Labelled temperature.py: about 600 (10-year engineer) and about 550 (security engineer). These are single people and different files, with no test. | pp. 8 to 10, Figures 7 to 10 | "no values, and the files differ" for the test manager; only that two reviews run close to the limit |
| HUM-3 mechanism: active checking time per unit of content | One developer "spent around two minutes reviewing the first labelled code segment (gaze spanning between seconds 80–200)" and revisited the second later. | p. 9, text on Figure 8 | Not recorded |
| HUM-3 mechanism: active checking time per unit of content | Of the higher-trust participants: "a similar reviewing flow across labelled and unlabelled files ... but with more time spent on LLM-labelled segments", called their "general tendency". No count. | p. 8, VI-B | Records the shift of criteria and the test manager, not this group tendency in time |
| HUM-3 mechanism: depth of checking (neighbour: self-reported) | "some participants reported reviewing PRs from known or more senior colleagues less thoroughly". No count. | p. 10, VII-a | Not recorded |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 mechanism: exposure (time limit) | The limit is 10 minutes. Three figures show a review at about 550 to 600 seconds: Figure 8 (labelled file; its unlabelled file is about 520), Figure 9 and Figure 10. | pp. 9 and 10 | "In Figures 8 and 9 two reviews run close to the 10-minute limit" |

## 4. Data or code that the source links

- Replication package, doi 10.5281/zenodo.21180198 (reference [7]). The brief says it was refused and not opened. It would probably show the model scripts, the reference level behind the main effect of 0.33, per-segment contrasts with intervals and the sequence effect. The paper says raw data and transcripts are not shared (p. 11), so per-person times are probably not in it.
- The source projects of the reviewed code (github.com/psf/requests, github.com/home-assistant/core) are material, not study data. The brief does not say they were opened.

# P-2026-37

## 1. What was opened and searched

- Original: P-2026-37-arxiv-2508.11034v2.pdf, 29 pages. All text read, including Tables 1 to 4, A.5 to A.7 and the references.
- Seen as images: pages 7, 10, 12, 15 to 20 and 29 (Figures 1 to 3, Tables 1 to 4, A.5 to A.7).
- Not opened: the repository and the linked example pull requests.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 mechanism and remedy: elapsed times (neighbour), which PRs were analysed | "only pull requests with sequential timestamps were included in the analysis"; also "excluding anomalous data". No counts. | p. 12, 3.3.2; p. 22, 6.1 | Records the bot-only exclusion and the missing phase counts, not these two filters |
| HUM-3 remedy: exposure (how AI use was identified) | Accuracy by rule H1 to H4: Round 1 82, 98, 96, 66%; Round 3 98, 100, 97, 97%. | p. 29, Table A.6 | "refined ... until we obtained an accuracy of 95%"; no per-rule values |

## 3. Wrong or imprecise in the brief

none

## 4. Data or code that the source links

- https://github.com/acollant/GPT-Assistance-PR ("scripts and dataset"). The brief says it could not be opened (HTTP 403). It would probably show the number of PRs per phase and of merged controls, the p-values, match distances and reuse of controls, PR dates, and when in a PR's life GPT was used relative to the first response.

# P-2026-41

## 1. What was opened and searched

- Original: P-2026-41-arxiv-2411.11401v3.pdf, 13 pages. All text read, including Tables I to VI and the references.
- Seen as images: pages 3 and 6 to 10 (Table I, Tables III to V, Figures 2 to 6); Figures 2, 5 and 6 again as enlarged crops. Table II and pages 1, 2, 4, 5 and 11 to 13 were read as text.
- Not opened: the replication package.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 mechanism and remedy: detection of injected issues (neighbour of detection) | Number of injected issues found, medians read off the figure: manual (MCR) about 1.5, ChatGPT review (ACR) 1, complete review (CCR) 4. The percentage boxes span about 23 to 81% (MCR) and 17 to 81% (ACR), both with median 50%. No test on the counts. | p. 7, Figure 5 | Gives the 50% medians and the two CCR outliers; no counts or spread |
| HUM-3 mechanism: share of content covered by human checks | Lines commented on, as a fraction of the program (axis says "(%)" but runs 0 to 1), medians read off: overall about 0.08, 0.10, 0.08 (MCR, ACR, CCR); code about 0.14, 0.14, 0.16; documentation about 0.01, 0.03, 0.03. | p. 7, Figure 2 | Gives the line-count coefficients and pooled distinct lines; no level of the share covered |
| HUM-3 mechanism: active checking time; remedy: intake time | "Time reviewing" is time on the code "excluding the time spent writing the review, or running the program". | pp. 5 and 6, Table II and II-D | Names "total time, time reviewing and time writing"; calls it "Time on the code"; does not record that running the program is excluded |
| HUM-3 mechanism: exposure (checking time available) | Authors list among other possible influences "possible time constraints that participants had while performing the review task". | p. 10, IV | Its list of authors' limitations leaves this out |
| HUM-3 remedy: exposure (the tool's output); intake time | Provided ChatGPT reviews ranged from no issues (stopwatch, Python) to 14 (maze-generator, Java). The authors presume this length and reviewers' trust explain the wider spread of times. | p. 9, III-C | Records the mean 8.8 and the higher variability, not the range or the zero-issue review |
| HUM-3 remedy: detection | With issue severity added to the logistic model, no "impact of it nor changes in the significant variables". | p. 8, III-B | Not recorded |
| HUM-3 remedy: detection | The paper says "We only observed a significant difference in the number of low-severity issues in the code (in favor of the treatment adopting the ChatGPT-based review)". No such test is printed. | p. 2, finding 3 | Says the number of low-severity issues is not reported; does not record that the paper claims a significant difference |
| HUM-3 remedy: detection (breadth of checking) | Automated reviews "result in a lower variability in the types of issues identified by different reviewers for the same program". No number or test. | p. 7, III-A; p. 9, III-E | Records the narrowing of lines, not of issue types |
| HUM-3 mechanism: detection against program (programs are 75 to 528 lines) | Program word-utils: coefficient -2.029 (SE 0.706, p < 0.01) on identifying an injected issue, against the reference program. Program size itself is not modelled. | p. 8, Table IV | Names program as a control; no coefficient |
| HUM-3 remedy: reliability of the outcome count | The two inspectors "disagreed only on three reviews" of 72, on the number of reported and of injected issues. | p. 5, II-D | "inspected by two authors"; no disagreement count |

## 3. Wrong or imprecise in the brief

none

## 4. Data or code that the source links

- https://github.com/CodeReviewExperiment/ (reference [25], printed as "code review controlled experiment" across a line break). The brief says it was refused and not opened. It would probably show the time models with estimates and p-values, per-review times and which 13 were removed, the order and allocation of treatments, the injected issues, the provided reviews, the model with severity and a causal diagram.

# P-2026-42

## 1. What was opened and searched

- Original: P-2026-42-arxiv-2507.13499v1.pdf, 14 pages. All text read, including Tables 1 to 5 and the references.
- Seen as images: pages 3 and 6 to 11 (Figures 1 to 7, Tables 1 to 5). Pages 1, 2, 4, 5 and 12 to 14 were read as text. No appendix.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 remedy: what followed the trial | "Given these regressions MetaMateCR was rolled back and a detailed investigation ... was conducted." | p. 9, 7.1 | Not recorded |
| HUM-3 remedy and mechanism: exposure (what the reviewer is shown) | "Minor edits are visible in their entirety, while more significant changes are abbreviated and can be expanded into a modal dialog." | p. 9, 6.2 | "The patch appears under the reviewer's comment"; abbreviation not recorded |
| HUM-3 mechanism: share of content covered by human checks | "At Meta, code review cannot be skipped and engineers still must review and comment on diffs". | p. 12, 9 | Not recorded |
| HUM-3 mechanism: elapsed review time (neighbour), background | Cited from the authors' earlier work [9], not measured here: reviews often finish a few hours after publishing (median 2.5 hours), about 75% in under 24 hours. | p. 12, 9 | Not recorded |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 mechanism and remedy: outcome TimeSpent (active checking time) | "TimeSpent is the amount of time that the reviewers spend actively looking at the review in Phabricator, i.e. eyeball time." Also "reviewers did not spend more time actively examining diffs". Table 2 has the looser "time spent on the review page". | p. 7, 4.2.2; p. 2, 1.4; p. 8, Table 2 | Quotes only Table 2; "How idle time on the page is handled is not stated"; screening item 10: "It is time on the review page, with idle time not addressed". The method for idle time is indeed not given, but the source's "actively" definition is missing. |
| HUM-3 remedy: reviewers' reports | "a detailed investigation of the data and qualitative feedback groups was conducted"; then "Qualitative feedback from engineers suggests ..." | pp. 9 and 10, 7.1 | "(stated, no count or method)". No count is given, but feedback groups are named. |

## 4. Data or code that the source links

- none. The benchmark and data set are stated as not releasable (pp. 2 and 4). The footnote links (a podcast page, the Phabricator site) are not study data or code. The brief records that the benchmark is not released.

# 5. What I could not decide

- Values read off figures (P-2026-36 Figures 7 to 10; P-2026-41 Figures 2 and 5) were read by eye and are approximate.
- P-2026-36, p. 10: participants "were torn about" whether the author or the reviewer is responsible for verifying LLM code. I did not count it, since no HUM-3 mechanism field names responsibility. The same for the paper's remark that developers "planned their time" by perceived complexity, which is an interpretation.
- P-2026-36, senior colleagues less thoroughly: it is near the field "self-reported review burden" but is not burden. I listed it.
- P-2026-42: whether the cited baseline review time (not measured in this study) belongs in the brief. Whether "actively looking" means idle time was removed: the paper does not say.
- P-2026-41: whether the word-utils coefficient tells anything about content volume; the paper does not model size.

# 6. What I could see of earlier judgments

I used none of these to decide what to list.

- All four briefs, "Repository locations using the source": which HUM-3 matrices have a row for the source (labels removed).
- All four briefs, "Repository interpretation": the brief author's reading of what each result does and does not show (for example P-2026-36: "Neither shows shallower checking of labelled code on average"; P-2026-41: "The detection result is imprecise").
- All four briefs, "Screening record ... compared with the original": screening claims (P-2026-36 items 1 to 4 and 9; P-2026-42 item 1, which quotes the record on which remedies the source bears on and in what direction).
- P-2026-42 brief, "Facts for the E3 cap": "Decided by the maintainer on 2026-12-25 (#177): the cap applies to both sources". This is a statement bearing on row strength that survived removal. The same paragraph calls trial 1 unfavourable to the tool as first designed and the later results favourable.
- All four briefs, "Source strength": concern marks and counts of major concerns per result (not labels).
- HUM-3 preregistration record, 3.6: P-2026-37, -41 and -42 are placed in the part for AI tools for the receiving role; P-2026-37 "stays a row of the first part"; the briefs of P-2026-41 and -42 give an indirect judgment for a second remedy.
- HUM-3 occurrence record, "Sibling measures" and "Search": no count of changes per reviewer in P-2026-36, -37, -41 or -42.
- Background given to me: nothing on how a row of these sources was labelled.

Model ID: claude-sonnet-5-6
