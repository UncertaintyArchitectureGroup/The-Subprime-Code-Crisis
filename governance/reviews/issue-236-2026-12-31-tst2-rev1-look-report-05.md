# Issue #236: what the briefs of P-2026-35, P-2026-37, P-2026-42 left out for REV-1 and TST-2, report 5 of 8 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the look at the originals that the rule *What a brief leaves out* of `governance/hypothesis-evaluation.md` asks for before a matrix is labelled, here for the rows of TST-2 and of the two parts of REV-1. A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-tst2-rev1-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-tst2-rev1-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-35

## 1. What was opened and searched

- Brief `evidence/primary/2026-yu-habituation-at-the-gate.md`, in full, before the original.
- Original: all 5 pages, as `pdftotext -layout` text and as page images at 110 dpi. Seen as images: Table 1, Figure 1, Table 2, Figure 2 (both panels), both footnotes, the reference list. The paper has no appendix.
- Not opened: the analysis scripts (footnote 2), the AIDev dataset, the cited works.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| none | | | |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| none | | | |

## 4. Data or code that the source links

- `https://anonymous.4open.science/r/reviewer-behavioral-shift-FE86` (footnote 2, p. 5), analysis scripts. The brief says they were not opened (proxy refused the host). They would probably show how latency was computed (per review or per pull request, how the "median per episode" was aggregated, how the episodes were split), and whether a test or spread for latency exists. The paper does not give these.
- AIDev, cited as reference [5] (arXiv:2507.15003), with no direct data link in this paper. The brief names the dataset and does not say that it was opened. It would probably allow time to first review and time to merge per pull request, and reviews per reviewer per month. The paper reports none of these.
- The crawled records for 6,618 human-authored pull requests: no link.

# P-2026-37

## 1. What was opened and searched

- Brief `evidence/primary/2025-collante-llms-code-review-process.md`, in full, before the original.
- Original: all 29 pages as `pdftotext -layout` text. Seen as images at 100 dpi: pages 7 (Figure 1), 12 (Figure 2, also enlarged at 250 dpi), 15 (Table 2), 16 (Figure 3), 17 (Table 3), 20 (Table 4), 29 (Tables A.5 to A.7). Table 1 and the footnotes were read as text.
- Not opened: the replication repository, the linked example pull requests, the cited works. Version v1 was not opened.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| REV-1 review-process component; outcome (where the time to merge starts) | RQ1 is "the total time required to resolve a PR, from its submission to completion". Figure 2 draws "(6) Resolution" from "First Commit" to "Merge", over "(1) At Submission" (first commit to before pull). The RQ1 approach cites a definition of resolution time as the time to be merged "after review". The variable `time_to_merge` itself is only "the latency of PR in hours". The paper does not say which start the regression and the 8.9 / 22.7 h medians use. | p. 3 (RQ1); p. 12, Figure 2; pp. 13 and 14 | "log1p(hours to merge)" and "Median time to merge". No start is stated for it, and the disagreement between the text and Figure 2 is not recorded. |
| REV-1 review-process component; exposure (when GPT use was found) | "We did not identify any events that indicate any GPT-assisted activity during the Submission and Waiting after Acceptance phases". Table 3 note: "There is no evidence of GPT assistance being used during the submission or waiting after acceptance phases". "At Submission" is first commit to opening of the pull request. | p. 12, 3.3.2; p. 17, Table 3 note and text | Says that both phases were excluded from analysis (p. 12) and that no significant differences were reported for them. It does not record the reason: no GPT-assisted event was found in them, including before the pull request was opened. |
| REV-1 review-process component; exposure (what marked a pull request as assisted) | Round 1 sample, matches labelled "Assistance" by filter: project name 4, PR title 6, modified files 23, PR body 1; total 34 (with overlaps), against 122 "Non Assistance". This is the first round, before the rules were refined. | p. 29, Table A.5 | Says that Tables A.5 to A.7 were read. Records Table A.6 and A.7 content, nothing from A.5. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| none | | | |

## 4. Data or code that the source links

- `https://github.com/acollant/GPT-Assistance-PR` (p. 4), "scripts and dataset". The brief says it could not be opened (HTTP 403). It would probably show the start event of `time_to_merge`, the number of merged controls and of pull requests in each phase, the Mann-Whitney p-values, the matched pairs, how often the first response came before the first GPT mention, and who used GPT.
- Example pull requests on GitHub (references [16], [30] to [33], [52] to [64]; footnote 1, p. 10). The brief does not say that any was opened. They would show single cases of how GPT was used (for example [16], where the paper says about 99% of the code was written by GPT-4), not a result on the outcome.

# P-2026-42

## 1. What was opened and searched

- Brief `evidence/primary/2025-maddila-ai-assisted-fixes-review-comments.md`, in full, before the original.
- Original: all 14 pages as `pdftotext -layout` text. Seen as images at 100 dpi: pages 3 (Figure 1), 6 (Table 1, Figure 2), 7, 8 (Tables 2 and 3, Figure 3), 9 (Table 4), 10 (Figures 4 and 5), 11 (Figures 6 and 7, Table 5). The paper has no appendix.
- Not opened: the cited works and the two footnote links. No data or code to open.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| REV-1 review-process component; outcome (what WallClock contains). Minor. | WallClock "includes both the TimeInReview and the time the authors spend making the fixes". | p. 7, 4.2.2 (also p. 9, 7.1: "total time in review that includes both reviewing and author fixes") | "WallClock: from publishing the diff until it is accepted or abandoned." That TimeInReview and the authors' fixing time are inside it is not stated. |
| REV-1 review-process component; exposure (acceptance of the AI fixes). Minor; a paper inconsistency missing from the brief's list. | SmallLSFT's production acceptance of 16.13% is "a 4 pp and 1.25 pp improvement over GPT-4o" (offline and production). Elsewhere the production gain is 5.6 pp (16.13 against 10.53). | p. 2, 1.2; against p. 2, 1.5 and p. 11 | The brief lists eight inconsistencies, among them 6.6 against 9.22 pp for LargeLSFT. The 1.25 against 5.6 pp for SmallLSFT is not among them. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| none | | | |

## 4. Data or code that the source links

- None for this study. The paper says "we cannot release the benchmark and data set" (p. 2; also p. 4). The two footnotes link a company podcast page and the Phabricator product page, neither of which is data or code of the study.

# 5. What I could not decide

- P-2026-37: from which event the time to merge is measured (submission, first commit or after review). The paper gives all three indications (see the first finding).
- P-2026-37: whether "no GPT-assisted activity during the Submission phase" means that none was looked for outside timeline events. The labelling rules also use project names, titles and file names (Table 1), which have no time.
- P-2026-35: whether the 3.9 and 13.5 hours are medians over reviews or medians of per-reviewer medians. The brief does not claim either, so I did not list it.
- Whether the two findings marked "Minor" for P-2026-42 are worth a change to the brief.

# 6. What I could see of earlier judgments

No row label for REV-1 or any other part was seen. These places say something near a judgment; none was used:

- All three briefs, "Repository locations using the source": say that the source has rows in HUM-3 matrices (labels removed, "[passage removed]"). P-2026-35 names premise and mechanism; P-2026-37 mechanism and remedy; P-2026-42 premise, mechanism and remedy.
- All three briefs, "Source strength": design class and marks of concern per result. These are not row strengths.
- P-2026-42 brief, "Facts for the E3 cap": the maintainer decided on 2026-12-25 that the E3 cap (at `Weak`) applies to this source. This bears on the strength of any row of it.
- P-2026-42 brief, "Facts for the E3 cap" and screening item 1: says which results are favourable or unfavourable to the tool, and quotes a screening record's relationship text for HUM-3.
- P-2026-35 brief, screening item 12: the screening record's routing and tier.
- P-2026-37 brief: "Direction. [passage removed]" in the screening comparison.
- The REV-1 record lists which sources have rows and that P-2026-35, P-2026-37 and P-2026-42 have none. It gives no label for them.
- The repository's `CLAUDE.md` and the background passed to this session contain no label.

Model ID: claude-sonnet-5-6
