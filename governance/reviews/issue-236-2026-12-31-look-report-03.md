# Issue #236: what the briefs of P-2026-31, P-2026-32, P-2026-33 left out, report 3 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-31

## 1. What was opened and searched
- Original: all 24 pages read as `pdftotext -layout` text, including footnotes 1 to 10, Tables 1 to 7, Figures 1 to 6 captions and notes, and the reference list. There is no appendix.
- Looked at as images: pp. 10 to 13 and 15 to 20 (Figures 2 to 6, Tables 1 to 7), with enlarged crops of Figures 2, 5 and 6. Figure 1 (p. 3) was not examined as an image beyond page rendering; its caption was read.
- Figure values are read by eye and are approximate.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 remedy, AI tools: exposure (what the receiver is given) | The screenshots show Copilot posting a "Pull Request Overview" (prose summary with bullets), a "Reviewed Changes" table of File and Description, "Copilot reviewed 3 out of 3 changed files and generated 1 comment", "Files not reviewed (1)" and "Comments suppressed due to low confidence (1)". The second screenshot is an open PR with "At least 1 approving review is required" | p. 10, Figure 2a and 2b | "Figures 1 and 2 ... were read for their captions only". §4.1 text is summarised ("comments on lines of code, gives summary feedback") |
| HUM-3 remedy, AI tools: exposure (how much of the review the tool covers) | "Not every PR in the tratement repo is reviewed by Copilot Reviewer." The section names "limited usage, where only a small portion of PRs are review by Copilot Reviewer" and "on-and-off switching". No share or count is printed | §7.1, p. 19 | Records the monthly penetration-rate estimator; does not say that treated maintainers' PRs are only partly reviewed by the tool |
| HUM-3 occurrence and premise: N1 over time; mechanism: volume | Under the switching estimator, "there is an respond spike by human-initiated PRs in the first month but dissipates quickly, falling below that of the control group; bot-initiated PRs exhibit a steady and sustained increase over time". No figure or coefficient is shown, and Table 7 prints only positive averages (0.216, 0.233) | §7.1, pp. 19 to 20 | Quotes only "the results remain consistent under the on and off switching identification" |
| HUM-3 remedy, AI tools: falsifier (effort); mechanism: size | An illustration, not a measurement: a maintainer's comment "after a very long PR review back and forth between a human author and Copilot Reviewer that led to an expansion of the PR's scope", asking for smaller PRs because it "currently does multiple unrelated things" | §8.2, p. 21, footnote 10 | Not recorded |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 remedy, AI tools: exposure (use by the receiving role, not separated from another role) | Treatment is assigned once "Copilot Reviewer" appears "in a maintainer's PR review process"; who requested it is not used. Figure 2b is labelled "A contributor requested an instant Copilot review". The tool gives feedback "prior to or alongside human review". §8.2 describes a human author going back and forth with it | §4.2, p. 11; Figure 2b and p. 10; p. 21 | "an AI tool on the receiving side of the code-review handoff, chosen by maintainers"; "Adoption is chosen by maintainers or repositories". It does not record that contributors can request the review |
| HUM-3 premise: neighbour "size of a change" (measurement) | Table 1: Additions [Bot] mean 2.182 (log), max 14.781; Bot PR Count mean 0.084 (log(1+x)). If months with no bot PR are zero, at most 0.084 / ln 2 = 12% of months are non-zero, so the additions mean cannot exceed about 1.79. Additions [Human] mean 4.478 with SD 0.375 and min 0 also does not fit a count series with SD above its mean. These are repository computations | p. 13, Table 1 | Notes only the identical SD 1.068. It says the size outcome is "an average with zero recorded for months without such pull requests"; the paper says only "A value of one is added prior to transformation to address zeros". How such months enter Table 4 is not stated |
| HUM-3 occurrence and premise: N1 over time | Human series: the bars for months 0 to 4 exclude zero (about +0.32, +0.18, +0.10, +0.11, +0.11); months 5 to 9 include zero. Bot series: the bars for months 0 to 3, 6 and 8 to 11 exclude zero; only 4, 5 and 7 include it | p. 16, Figure 5 | Gives the point values but not that human months 0 to 4 exclude zero. For bots says "several bars including zero", while nine of twelve exclude it. The brief does record that what the bars show is not stated |
| HUM-3 mechanism: neighbour "elapsed merge ... time" | The Copilot-reviewed bot curve lies above the other two (slower merging) from near the start, by roughly 0.05 to 0.08 between about 1 and 2.5 log-hours; its wide band only touches the other curve there | p. 17, Figure 6 | "overlap in the first part of the axis and separate later" |
| HUM-3 occurrence: N1 robustness | Table 7 has 31,092 observations, exactly half of 62,184. The paper does not explain this | p. 20, Table 7 | Prints "31,092 observations" without noting that it is half the panel |

## 4. Data or code that the source links
None. The links are GitHub documentation, one news page and one example PR (Nerogar/OneTrainer 1360, not opened). The brief says "No replication material is linked", which matches.

# P-2026-32

## 1. What was opened and searched
- All 13 pages read as text, including Tables 1 to 5, the data availability statement and the references. There are no footnotes of substance and no appendix.
- Figures 1 to 4 looked at as images at 350 dpi; pp. 4 to 8 and 10 as page images (Tables 1 to 5).
- The Zenodo package was not opened.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 mechanism: neighbours "elapsed review time", "approval ... rates"; premise: size | Table 5 column "Conf.": PR Size 0/4, Files Changed 1/4, Commits/PR 1/4, PR Description 4/4, Test File Ratio 3/4, Co-change 4/4, Prod. Co-change 3/4, Inline Comments 1/4, **Turnaround 2/4**, Changes Req'd 1/4, Approval Rate 1/4. The column is not defined. My reading is that it counts analyses (of four) that support the metric; if so, a second analysis besides the within-developer one supports the turnaround change, although DiD does not (p 0.090) | p. 67:10, Table 5 | Mentions that "the methods behind the 'Conf.' column" are only in the package; records none of its values |
| HUM-3 premise: neighbour "size of a change" (levels); description length | Median labels: PR size 57.0 lines before and 57.0 after; files 3.0 and 3.0; commits 2.0 and 2.0; **PR description 317.5 and 587.0** characters. The text gives 304.0 and 537.5 for the same before/after. The paper does not reconcile them | p. 67:6, Figure 2; text p. 67:5 | Records 304.0 to 537.5 only, and no level for PR size |
| HUM-3 mechanism: review behaviour | The Changes Requested Ratio median is 0.00 before and 0.00 after. The text gives "3.5% → 2.6%" for the proportion of reviews requesting changes, so those are not the plotted medians (the statistic is not said) | p. 67:8, Figure 4 | Records 3.5% to 2.6% only |
| HUM-3 premise: neighbour "size of a change" (direction) | For files and commits the within-developer differences "reflect compression in the upper tails": developers with broader multi-file PRs "narrow their scope". The text says the same pattern is seen in controls; Table 2 prints control +0.0 | p. 67:5 | Gives the p-values "despite identical medians", without the direction (narrower) |
| HUM-3 premise: comparator and exposure | "Earlier exposure to AI coding assistants may also attenuate observable changes in coding-related metrics, such as pull request size" | p. 67:10, §5 | Records that developers may have used assistants before adoption, not that this may mute the size result |
| HUM-3 premise: size over time | After adoption the treatment PR size stays at about 0.87 to 1.0 of its pre-period mean (months 1 to 6) and files changed stays flat at about 0.92; the control is below treatment in size in every post month (about 0.5 to 0.97), with wide bands | p. 67:5, Figure 1 | Reads only the pre-adoption part of Figure 1 |

## 3. Wrong or imprecise in the brief
none

## 4. Data or code that the source links
- Replication package, doi:10.5281/zenodo.20442228 ("processed datasets, analysis scripts, supplementary statistical tables, figure-generation materials"). The brief says it was not opened, and I did not open it.
- It would probably show: the fixed-effects and matching estimates and the definition of "Conf." (turnaround in particular); within-developer test details; the control reviewer count; which statistics the figure medians are; and whether agent-PR reviews are included. If the processed data hold review records by reviewer and period, reviews per reviewer per period (neighbour N2) could be calculated; the paper prints no split.
- The AIDev dataset is cited (arXiv 2602.09185); the brief names it and does not say it was opened.

# P-2026-33

## 1. What was opened and searched
- All 11 PDF pages read as text and, for pp. 4 to 11, mostly as images: Figures 1 to 4, Tables 1 to 6, footnotes 1 and 2, references. Figure 1 was enlarged at 300 dpi. There is no appendix.
- v1 was not read.

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 mechanism: effort per unit of content; remedy, AI tools: what is compared | ACR's risk signals, which disqualify a diff from auto-acceptance, include "high calculated review effort (complexity score of 4 or above)" and "substantial structural changes". So diffs scored as costly to review go to people, and the elapsed-time comparison with human-reviewed diffs is selected on review effort | §2.4, p. 3 | Lists the safe signals and the confidence threshold, not the risk signals. Says the subset is chosen by incident-risk model, author experience and scope |
| HUM-3 remedy, AI tools: exposure (receiving role or author role) | ACR serves two roles: "providing comprehensive review feedback (general and inline comments) for diff authors and reviewers", and accept or reject decisions. §5.4 says instead that, unlike general-purpose tools that give feedback to authors and reviewers, ACR "is designed for a binary decision" | §2.4, p. 3; §5.4, p. 9 | Describes ACR as deciding; does not record feedback to reviewers and authors |
| HUM-3 remedy, AI tools: exposure; selection | For human diffs "The author always retains full control: they can ship with RADAR Approval, wait for a human reviewer, or return the diff to 'Needs Review' status" | §2.9, p. 6 | Describes the two steps, not that the author chooses whether to use the outcome |
| HUM-3 mechanism: detection (escaped defects), description only | Some runbooks "have caused incidents" and are "permanently blocked from RADAR-landing"; there are controls to "pause automation for use cases that trigger safety incidents". No count | §2.7.2, p. 5; §2.6, p. 3 | Records the clean-track-record criteria, not that runbooks have caused incidents |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 occurrence: AI-use indicator; premise: author-side volume | Panel 1c shows about 20% "Human" and 80%+ "Agentic AI" as sources of the diff increase. Panel 1b shows the "Human" segment falling from 100 to about 30, so on 1b the human part cannot be a source of about 20% of an increase | p. 4, Figure 1b and 1c | Sets 1b against the text only; does not record that 1b and 1c are inconsistent with each other |

## 4. Data or code that the source links
None. §6.1 says diff-level data are not released, which the brief records. The only footnote link is phabricator.org.

# 5. What I could not decide
- P-2026-31, Table 6 against Table 5: the pooled Copilot hazard ratio at mean size (1.157) is above both the human (1.042) and bot (0.785) ratios. The models differ (size is added), and the paper does not reconcile them. The brief records all three numbers, so I did not count it.
- P-2026-31: whether the screenshot in Figure 2b is typical. It shows that a contributor can request the review, not how often.
- P-2026-32: the meaning of "Conf." and which figure or text medians are right.
- P-2026-32: the text also says 65.2% of reviewers decrease inline comments (p. 67:9), the exact complement of the 34.8% who increase, which leaves no reviewer unchanged. I did not treat it as a finding.
- P-2026-33: whether RACER Maintainer "assigning reviewers, managing the diff queue" (§2.2) matters to the premise. No count of diffs sent to reviewers is given.

# 6. What I could see of earlier judgments
- The HUM-3 record of 2026-12-17, entry 3.6 of 2026-12-28: it places P-2026-31 and P-2026-33 as rows of the AI-tools remedy part, says the card counts P-2026-33 as a combination of automated checks and an AI reviewer, and says the P-2026-31 brief gives an indirect judgment for a second remedy.
- The occurrence record: the post hoc size entry places the P-2026-31 result (0.099, ratio 1.10) "at this size". Its sibling-measures list gives the figures of all three sources, without labels.
- The P-2026-33 brief: the maintainer decided that the E3 cap applies to this source (a limit on strength).
- The briefs' "Repository interpretation" and "Source strength" sections give intake readings and checklist marks (for example "Two things move in opposite directions" in P-2026-31).
- `governance/hypothesis-evaluation.md`, occurrence rule 3, gives a form example with a verdict.
- I saw no direction, reason code or row strength for any of the three sources, and used none of the above. I did not open the other file in the report directory.
- The background given to me at the start mentioned an unrelated decision (three edits to texts about a 54-student experiment).

Model ID: claude-sonnet-5-6
