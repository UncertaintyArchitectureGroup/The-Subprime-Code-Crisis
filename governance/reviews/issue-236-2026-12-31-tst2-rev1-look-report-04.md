# Issue #236: what the briefs of P-2026-32, P-2026-33, P-2026-34 left out for REV-1 and TST-2, report 4 of 8 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the look at the originals that the rule *What a brief leaves out* of `governance/hypothesis-evaluation.md` asks for before a matrix is labelled, here for the rows of TST-2 and of the two parts of REV-1. A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-tst2-rev1-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-tst2-rev1-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

Look for results that the briefs leave out (look-4). Nothing is labelled and no result is read as for or against a hypothesis.
Parts: "RPC" = REV-1, part "review-process component"; "DCM" = REV-1, part "demand/capacity mechanism and quality/ownership consequences". N1 to N4 are the named neighbours of the part's record.

# P-2026-32

## 1. What was opened and searched
- All 13 pages: `pdftotext -layout` text read from first to last line (abstract, sections 1 to 6, data availability, reference list, funding, footer matter). There is no appendix.
- Pages 5 and 8 viewed as page images. Figures 1 to 4 extracted with `pdfimages` and viewed at their native resolution (Figure 4 turnaround panel also cropped). Tables 1 to 5 read in the text; Table 4 also on the page image.
- Brief read in full before the original.
- Not opened: the replication package, the AIDev paper and its data.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| RPC: outcome / N1 (turnaround), distribution | Box plot of turnaround, values read off the figure and approximate: upper quartile about 55 h before and 48 h after; upper whisker about 108 h and 101 h; longest value after about 510 h, before at or near the top of the 700 h axis (hidden in part by the median label) | p. 67:8, Figure 4 | Medians only (20.43 and 16.75 h), and the 720 h exclusion |
| RPC: rival explanations of the review measures, turnaround included | "These measures may also be influenced by factors such as pull request quality, team conventions, or increased use of automated quality assurance tools." | p. 67:11, section 5 | Has "increasing development velocity", automated tools and "collaboration norms"; pull request quality is not recorded as a factor the authors name, and neither is this sentence |
| RPC: outcome / N1, spread of responses (minor) | "developers differ substantially in both the magnitude and direction of behavioral change"; the authors suggest "repository norms, development practices, and developer roles". The paper's examples are description length and inline comments, not turnaround | p. 67:9, section 4.4 | Gives the 57.0% and other shares; not this statement |

## 3. Wrong or imprecise in the brief
none found on the outcome, a neighbour or the exposure.

## 4. Data or code that the source links
- https://doi.org/10.5281/zenodo.20442228 (replication package: "processed datasets, analysis scripts, supplementary statistical tables, figure-generation materials"). The brief says it was not opened. It would probably show, beyond the paper: the within-developer test table for turnaround, the fixed-effects and propensity-matched estimates for turnaround with standard errors, the number of control reviewers, how turnaround is computed (start and end), and possibly the exposure split for turnaround.
- The AIDev dataset is cited by its paper (arXiv:2602.09185), with no data link of its own in this source. The brief records the citation; it does not say that the paper or data were opened.

# P-2026-33

## 1. What was opened and searched
- All 11 pages: `pdftotext -layout` text (abstract, sections 1 to 7, footnotes 1 and 2, references). No appendix.
- Page images of pages 4 and 8, and Figure 1 rendered at 300 dpi; Figures 2 to 4 also read through their text labels and captions, Figure 2 on the page image; Tables 1 to 6 in the text, Tables 2 to 5 also on the page image. Link annotations listed from the PDF.
- Some long text ranges were cut in my tool output; pages 4 and 8 cover part of them by image. Pages 7 (second half), 9 and 10 were read in text.
- v1 and the cited papers were not opened.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| TST-2: detection and false alarms (N1, N2); element 2 (a kind of check the other lacks). A claim of the authors, with no measurement | ACR "enables RADAR to approve changes that static checks might flag as risky but are actually safe, such as large but trivial refactors or mechanical dead code cleanup, and to catch subtle risks that pattern matching cannot detect, such as logic errors or unintended behavioral changes." | p. 3, section 2.4 | Gives the confidence threshold and the safe signals; not this comparison with static checks |
| TST-2: exposure and comparator (what checks remain) | Human diffs: "Continuous Integration (CI) signals must be in an allowed state" (no such condition is printed for bot diffs; RACER, one source of bot diffs, "runs verification steps" before it submits). The funnel includes "deterministic validation before landing"; before deploy a change "typically undergoes peer review, automated testing, and staged rollout" | pp. 1, 2, 5 and 6; abstract, sections 2.1, 2.2, 2.7.3, 2.9 | "high automation coverage for testing and rollout" for the setting; CI state and deterministic validation are not named as part of what decides about a diff |
| DCM: N1 (share of human review) | Each organisation configures "whether deferred review is enabled, and which automation sources are permitted" | p. 5, section 2.7.4 | Records thresholds per organisation only; reads deferred review as part of RADAR Verification |
| TST-2: N1/N3/N4; authors' reading of the threshold change | "Widening the approval envelope from p25 to p50 was associated with higher automation yield and improved downstream validation, while safety outcomes remained stable"; also "reducing friction at validation stages". No values before the change | pp. 8 and 10, sections 4.2 and 5.5 | "not linear" and "increased automation yield without degrading safety"; not the improved downstream validation or reduced friction |
| DCM: N3 (review effort) and waiting. Intention or argument, not measured | RADAR "is intended to reduce time spent waiting for review and reduce review effort for eligible diffs"; reducing wall time "can prevent low risk diffs from competing with higher risk diffs for reviewer attention" | p. 9, section 4.3 | Records "removes a genuine bottleneck"; not the effort aim or the attention argument |
| DCM: ownership (c). Design statements, not results | Automation combined with policy to scale review "without removing accountability"; author criteria ensure diffs come "from engineers who have established context and accountability"; higher risk diffs go to reviewers "with clear ownership" | pp. 2, 3 and 5; sections 2.1, 2.5, 2.7.3 | Records the author eligibility rule and that ownership was not measured; not these statements |
| DCM: demand, mix of changes (ALT-3) | "code improvement activities including refactoring, dead code removal, and complexity reduction account for over 14% of diffs [14], and RACER automates many of these tasks" (figure from an earlier paper). "The scaling pressure is visible in product areas with high diff volume." | p. 9, section 5.3; p. 3, section 2.5 | Neither |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| TST-2: exposure and selection | Deterministic codemods: "Per-diff AI review: No", "DRS gating: No"; they "bypass the ACE pipeline entirely". OrgA "effectively" bypasses DRS gating for bot diffs | p. 6, Table 1 and Figure 3; p. 5, section 2.7.4 | Repository interpretation: "The subset is chosen by a model trained to predict production incidents, by author experience and by scope". This does not hold for blanket auto-accepted codemods (and in effect not for OrgA bot diffs). The intervention section says only that codemods bypass "per-diff review", not that they bypass the risk model too |
| TST-2: N4; DCM: N2 | Table 4 states both reverts and PIs "out of RADAR reviewed diffs"; Table 3 defines both as counts over landed diffs | p. 8, Tables 3 and 4 | Notes the denominator mismatch for reverts only |
| TST-2 / DCM: scale (minor) | Table 3: "Daily throughput: Peak daily diffs RADAR reviewed" | p. 8 | "Daily throughput reached 25K diffs RADAR-reviewed", without "peak" |

## 4. Data or code that the source links
No link to data or code. The only tool link is http://phabricator.org (footnote 1); the other links are cited papers, ORCID and the paper's own arXiv page. The paper says diff level data are not released (section 6.1), and the brief records this.

# P-2026-34

## 1. What was opened and searched
- All 12 pages: `pdftotext -layout` text (abstract, sections I to VII, footnotes, references). No appendix. Parts of pages 4 to 6 were cut in one tool output and read in other ranges or page images.
- Page images of pages 7, 8 and 9. Figures 1, 2 and 3 extracted and viewed (Figure 1 extracts as icons only; its labels were not all readable that way, and it is a pipeline drawing). Tables I and II. Link annotations listed with `pdfinfo -url`.
- Not opened: the replication package.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| RPC: outcome, direct measure (definition of merge time); DCM: waiting | "issue-resolution time measured creation to closure, and PR-merge time measured creation to merge"; for efficiency "issues and PRs were assigned by creation time"; "mean and median times per repository before and after adoption" | p. 5, section III-B3 (RQ2-3) | Records that merge time "showed no significant increase", with no values, and which repositories enter; does not say that it runs from creation to merge, or that PRs are assigned to a period by creation |
| DCM: ownership (c). Authors' argument, not measured | A commit "may show the final code change, but not whether AI was used..." and the purpose and reasoning "are usually not visible in the repository"; "important design reasoning and debugging context may become less accessible to maintainers and future contributors". Also "AI may help contributors work more independently by supporting code understanding, debugging, and implementation" | p. 10, sections VI-A and VI-B | Records the question of a shift to post-hoc review, documentation and accountability; not these statements |
| Both parts: exposure in the period after | AI assistance "was used most heavily right after adoption and progressively phased out as repositories matured" (authors' reading of the falling share) | p. 6, section IV-A1 | Gives the falling shares; not this reading |
| Both parts: robustness across cohorts | For the validation cohort "the main patterns held" (section V-1; Table II shows two exceptions) | p. 9 | Records the contributor disagreement; not the authors' general statement |
| DCM: capacity and demand context (minor) | 2,369 contributors and 25,418 issue or pull-request comments across the dataset (all repositories and periods) | p. 3, section III-A2 | Gives 9,510 pull requests and 6,902 reviews only. Contributors are not a count of reviewers |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| DCM: ownership (c) | "Respondents also generally believed that human contributors remain responsible for AI-assisted code, and that OSS communities need clearer disclosure guidelines (mean = 4.2, p < .001)." | p. 9, section IV-C | "responsibility and disclosure guidelines mean 4.2": the content of the belief (humans remain responsible for AI-assisted code) is lost. The printed mean stands after the whole sentence; which items it covers is not clear |
| Both parts: exposure; size of changes | "AI-related commits refers to all artifact-containing commits, while analyses of AI-related development activity focus on mixed AI-artifact development commits"; chat-history-only commits are a separate class; files and churn are computed "after excluding AI-artifact files" | p. 4, section III-B2 | Quotes the first half only. So the 44.3% share includes commits that hold only chat history (not said), and the churn and file counts are given without saying that chat files are excluded |

## 4. Data or code that the source links
- https://anonymous.4open.science/r/vibe_coding_oss-CFE4/ (replication package, "all scripts and materials"; hyperlink on p. 3). The brief says it was not opened. It would probably show, beyond the paper: PR merge time values and tests, how PR counts are normalised (count or rate), unique reviewer and commenter numbers, p-values for review comments per PR, ITS coefficients and errors, the validation cohort's filter rule, and, if data are included, pull requests and reviews per repository by period.
- https://specstory.com/ and https://www.qualtrics.com/ are links to tools, not to data of the study. No other data or code link.

# 5. What I could not decide
- Whether design statements and unmeasured arguments (P-2026-33 on accountability; P-2026-34 on reasoning being less accessible) count as "descriptions" on the ownership function. I listed them and marked them as not measured.
- P-2026-34: concentration of AI-related file changes (top file 10.7%, top module 62.2%, module HHI 0.52; p. 6) is not in the brief. I did not count it, since it does not clearly concern demand, waiting, quality or ownership. Someone who reads breadth of changes as size of demand may count it.
- P-2026-32: the quartiles and whiskers are read off a figure; the lower quartile could not be read (near zero).
- P-2026-33: "approve changes that static checks might flag as risky" describes design intent; whether it bears on false-alarm burden rests on the record's definition, which I did not interpret further.

# 6. What I could see of earlier judgments
- P-2026-32 brief: "[passage removed]" marks in "Repository interpretation", "Screening record review" (premise judgment) and "Repository locations", which says that rows exist in the HUM-3 matrices. Its "Repository interpretation" and "What the source does not establish" hold the brief's own reading of the results, and "Screening record review" reports candidate-record judgments (relationship field wording). No row label for REV-1 or TST-2 seen.
- P-2026-33 brief: it states that rows exist in the HUM-3 premise, mechanism and remedy matrices (labels removed); "Source strength" and "Facts for the E3 cap" carry strength marks and the maintainer's cap decision; the dated sections mention HUM-3.
- P-2026-34 brief: it states that rows exist in the HUM-3 premise and mechanism matrices (labels removed); "Screening record H55" has removed passages and "Routing and relevance. Accept for Flow A and Tier A".
- REV-1 record: lists which sources have rows and which have none, and names P-2026-32, -33 and -34 as without a row; no labels. TST-2 record: says P-2026-18's brief judges it "Supports (weak; detection only)" for TST-2 (a source outside this task), and that P-2026-33's brief gives no judgment.
- Background given to me held no label of a row of these sources.

Model: claude-sonnet-5-6
