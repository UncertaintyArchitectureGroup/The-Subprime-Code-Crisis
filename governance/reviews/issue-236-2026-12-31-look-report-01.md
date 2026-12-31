# Issue #236: what the briefs of P-2026-12 left out, report 1 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-12

## 1. What was opened and searched

- Original: `/mnt/project-files/source-originals/P-2026-12-arxiv-2607.01904v4.pdf`, 19 pages. SHA-256 `3a72cd95...a71a91`, the same as in the brief.
- Text: `pdftotext -layout`, all pages, including references and Supplements A to F.
- Images: pages 1 to 10 and 14 to 19, with sharper renders of pages 8, 14 and 15 and crops of Figures 1, 8, 9 and 12. These cover Figures 1 to 14 and Tables I to XIII. Pages 11 to 13 (end of conclusion, references) were read as text only.
- Code: the clone at commit `eb565755`, read as text (README in part, searches of the R scripts for review, approval and reviewer terms, a few passages). Nothing was run.
- Not opened: any other version of the paper, and anything on the network.
- Values marked "read off" come from figures and are approximate.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Occurrence, neighbour N2 (reviews performed per reviewer, every kind together). Mechanism, coverage or checking per receiver | Mean reviews per reviewer per month, read off. Silent approvals: January to April 2025 about 15.3, 14.3, 15.4, 16.0 (mean 15.3); April 2026 about 26 (March 27). Commented reviews: about 7.7, 9.2, 12.7, 14.0 (mean 10.9); April 2026 about 11.8. My sum, not printed: about 26 to about 38 (about 1.4 times). By the code the two kinds cover every review type and are averaged over the same accounts, so they can be added, unlike the medians of Figure 7. No test or interval. The March to April 2025 commented peak makes the ratio depend on the baseline (April 2025 sum about 30) | p. 14, Figure 9 | Names Figure 9 only for the "driven by a few" spikes and says which series the code averages. No values. The occurrence record also says the brief records none |
| Mechanism, neighbour (short-horizon revert rates; approval or merge rates). Remedy, loss in detection | "the share of PRs that are reverts declined slightly company-wide (Figure 8)"; caption: "Merge and revert rates stayed stable as review was automated." Read off: revert rate about 3.2% on average in January to April 2025 and about 1.7% in April 2026; merge rate about 90% and about 85%. No test | p. 9, text and Figure 8 (also p. 2: "Revert rates and post-merge fixes stayed flat") | The company-wide revert series and Figure 8 are absent. Reverts are recorded only by developer (Table I), by AI label (Table IV) and as revert PRs per developer. The merge drift from 91% to 85% is there (footnote 6) |
| Mechanism, coverage by human checks; neighbour elapsed time. Remedy, neighbour closure time | Among merged PRs, human-review coverage, read off: about 95% on average in January to April 2025 (97% in January), about 90% to 93% from May to December 2025, 76% in April 2026 (printed label). The 90th-percentile cycle time of all merged PRs, read off: about 38 hours on average in January to April 2025, about 66 at the peak in October and November 2025, about 41 in April 2026, so back near the baseline | p. 15, Figure 12 | Has the 66-hour peak and "receded in early 2026", and the substantive-review series. Not the end level of the all-PR series and not the any-human-review coverage among merged PRs (the 89% to 68% it records is over all PRs) |
| Mechanism, fourth response (checking time taken from other work or hours); the timestamps include reviews written | Active weekend days per developer-month 0.29 to 0.59 (adoption +0.47***, with month effects +0.27**). Daily span 4.7 to 5.6 hours (+0.63***, +0.34***; "about 40 minutes"). PRs per active day 1.4 to 2.5 (+0.23***, +0.08*). The measures "overstate any change in hours". This is activity time, not checking time, and among PR authors | p. 18 to 19, Suppl. E-C, Table XII | Active days (14.1 to 15.2) and off-hours share (7% to 11%) only |
| Premise, neighbour total output per author (a null result) | Event study by the imputation estimator at months 1, 3, 6, 9: +0.13*, +0.20**, +0.15 (no mark), +0.19 (no mark), against +0.24***, +0.28***, +0.24*, +0.34** with month effects. "from six months after adoption on they are not significant"; "the effect in the months after adoption is thus between about 1.2x and 1.4x" | p. 16, Table VII and text | Records the pooled imputation estimate of Table IX (+0.132) and the month-effects event study (1.32x, 1.27x, 1.41x). Not the imputation event study or the 1.2x to 1.4x range |
| Premise, exposure (measured AI use upstream). Occurrence, indicator of AI use | Developers using each tool per month, read off. Cursor: about 80 (February 2025), 99, 119, 142 (May), about 195 (January 2026), last point about 108 (February 2026). Claude Code: about 169 (July 2025) to about 439 (April 2026). "Other": near zero early 2025, about 110 at the end. Also: "In-house agents arrived near the end of our window" | p. 3, Figure 1 and §III-A | No count of users and no Figure 1. AI use is described by the rule for a usage month, by spend and by PR labels |
| Premise, neighbour size of a change | Share of PRs of 500 lines or more 0.10 to 0.14 (adoption +0.01, month effects -0.00, no marks). Commits per developer-month 79 to 150 (+0.32***, +0.13 no mark). log(1+commits/PR) 1.40 to 1.40 (+0.00, +0.01) | p. 18, Table X | Has the other rows of Table X, not these |
| Premise, neighbour total output per author | Per engineer, zero-output months included, authored PRs rose 2.42x (merged 2.31x) | p. 17, Suppl. D-D | Records 2.31x for merged PRs (footnote 6). No 2.42x |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Remedy, AI tools for the receiving role: exposure, and neighbour closure time (intake time) | "late in the window the company began routing PRs through AI review and auto-approval, which reduced human-review latency for many PRs. This bypass biases the measured effect toward zero". Also: "a review process rebuilt around AI review bots and auto-approval"; "the fast bypassed lanes pull the aggregate down even as the queue stays slow"; Figure 12 caption: "PRs increasingly bypass human review". No number, test or comparison is given for the latency reduction | p. 9, §IV-C b; p. 10, §V-A a; p. 15, Suppl. C-D and Figure 12 | Only: 'Late auto-approval "biases the measured effect toward zero"'. It drops that an AI review and auto-approval route was introduced and that the authors state it reduced human-review latency for many PRs. "What the source does not establish" ends with "or anything about a remedy" without saying that the source states this. The brief does record the routing around human review (p. 9 quotation) and the lower quality-gate reading |
| Mechanism, neighbour approval rates; coverage by human checks | The text says silent approvals "stayed at ∼50%" and Suppl. C-B "roughly flat". The figure it cites does not show a flat series. Read off: 62%, 52%, 44%, 42% in January to April 2025 (mean about 50%), 54% in May, then 55% to 60% from June 2025 to March 2026, and 47% in April 2026 (printed). No test | p. 14, Figure 10 | Repeats "silent approvals stayed at ∼50%" and reads only the substantive series off Figure 10 |

## 4. Data or code that the source links

- `https://github.com/CMUSTRUDEL/2x-mandate` (p. 11, Data Availability). The brief says it was opened (read in full on 2026-12-27). It holds no data and no output, only synthetic-data generation, so it would not show a number beyond the paper on any outcome, neighbour or exposure. It shows how series are built (which the brief records). My searches found no code for an auto-approval route or its effect.
- `https://arxiv.org/abs/2607.01904` (p. 11, "Supplementary Material ... in the extended version on arXiv"). This is the paper itself; the supplement is inside the PDF read here.
- No data are released: "The data analyzed in this study are proprietary and cannot be shared."

# 5. What I could not decide

- Whether the AI review and auto-approval route counts as a measured result for the remedy part. The paper states a reduction in human-review latency but prints no figure or comparison for it, and says nothing about understanding or detection under that route. It also does not say whether auto-approval is itself done by an AI.
- Whether the sum of the two mean series of Figure 9 may stand as N2. It rests on the published code, which the authors call a simplified rendering. It is my arithmetic on values read off a figure.
- Whether the revert series (share of PRs that are reverts) is the record's "short-horizon revert rates". It does not measure whether a PR was later reverted.
- Whether Table XII says anything on the mechanism's fourth response: it measures authors' activity timestamps, not the receiver's checking time.

# 6. What I could see of earlier judgments

- Occurrence record, *Limit of the blinding*: it says the rule text gives, as its example of a label, this very part "with the verdict `Provisional support`". That is a verdict on the part, not the label of a row. I did not use it.
- Occurrence record, *The part* and *Post hoc changes*: says P-2026-12's figures were quoted in #236 before the pilot, names it as the setting of the proposition, and says a size "counts only where it makes a reading less favourable". No row label is stated.
- Entry 3.6 of the causal pre-registration record: assigns P-2026-12 to the remedy part "AI tools for the receiving role". An assignment, not a label.
- The brief: passages marked "[passage removed]", and remarks that judgments were recorded for HUM-3. No direction, reason code or row strength for a HUM-3 row was visible to me. Its source checklist marks are visible and are not row labels.
- Background copied into this session (a maintainer's choice about edits to texts on an experiment with 54 students): nothing on a row of this source.
- The occurrence record names `claude-sonnet-5-6` as a labelling model for that matrix, and the brief names it as a reviewer of brief changes. I hold no memory of those sessions.

Model ID: claude-sonnet-5-6
