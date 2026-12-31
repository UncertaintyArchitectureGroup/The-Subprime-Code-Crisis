# Issue #236: what the briefs of P-2026-04, P-2025-11 left out, report 2 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-04

## 1. What was opened and searched

- Brief: `evidence/primary/2026-chen-stratton-firm-production.md`, read in full before the original.
- Original: the 122-page PDF. `pdftotext -layout` text read for pp.1-112: abstract and main text pp.1-48, figures pp.49-58, tables pp.59-64, Appendix C (interviews) pp.65-68, appendix figures pp.69-96, Appendix E tables pp.97-98, Appendix F pp.99-102, Appendix G pp.103-112. A few long stretches of derivations (part of pp.111-112) were only skimmed.
- Seen as page images (100 dpi): Figures 2, 3, 6, 7, 8 (pp.50, 51, 54-56) and App. Figures A4, A6, A14, A15, A20-A28 (pp.72, 74, 82, 83, 88-96).
- Read from text only, not as images: Figures 1, 4, 5, 9, 10 and App. Figures A1-A3, A5, A7-A13, A16-A19. Their plotted points were not re-read; printed coefficients and notes were. App. Figures A1 and A2 are screenshots.
- Not read: references pp.113-122, searched only for links.
- Searched the brief by string for each candidate finding.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Premise: neighbour, size of a change; mechanism: neighbour, self-reported review burden | Interview, senior software engineer: "Now, pull requests are getting bigger and harder to review. It is honestly becoming more anxiety inducing to even open the pull request and begin the review." It runs against the null on PR size in App. Fig. A15. | App. C, p.68 | Nothing. It records "No significant change (App. Fig. A15)" and treats the interviews as motivating mechanisms. |
| Mechanism: neighbour, self-reported review burden; response, checking time taken from other work | "it gets stuff wrong a lot, and you end up spending more time in the review process." (senior engineer). "My work became less about writing code directly and more about reviewing and correcting what Claude produced." (junior engineer; the appendix version adds "But it still sped up my coding work substantially.") | §5.2, p.38; App. C, p.67 | Nothing. The only review quote it keeps is the senior-approval rule (p.5). |
| Mechanism: active checking time per unit of content | The model assumes "each code change as reviewed by one reviewer from start to finish, so that the reviewer time it requires is also its elapsed time in review". This is a model assumption, not a measurement. | §3.1, pp.19-20 | Says active review is elapsed time and not reviewer labor. It does not record that the source's model equates the two. |
| Mechanism: share of content covered by checks | "pull requests that do not receive a comment may still be reviewed". So the 35.17% share with a comment is not a review-coverage share. | §5.2, footnote 5, p.37 | Quotes only the first part of footnote 5 (the baseline means do not sum). |
| Occurrence and premise: the receiving person (denominator) | "Although firms do not hire completely separate code writers and reviewers, workers are not perfectly substitutable across these tasks." The source gives no reviewer count and no pull requests per reviewer. | §5.1, p.36; also §1, p.5 | The 19 November review records familiarity and seniority of reviewers, not that writers and reviewers are not separate staff. Only the history section on the 4 August edition says they "may be the same people". |
| Mechanism: neighbour, detection (escaped defects), assistant arm | Jira bugs created per worker-month, assistants: baseline 0.91; month 16 -0.12 (SE 0.08); pooled -0.06 (0.04). Derived here: about -13% (-30% to +4%) at month 16. Not detected. | App. Fig. A12A, p.80 | Gives numbers for agents only. For assistants it says "A12A flat" (pre-period) and "no significant change in quality after either tool". |
| Premise: neighbour, size of a change, assistant arm | Lines added per PR, assistants: baseline 1,192.51; month 16 +92.80 (173.85); pooled +111.49 (99.72). | App. Fig. A15A, p.83 | Has +92.8 (173.9) and "all positive" pre-period. The baseline and the pooled estimate are absent. |
| Mechanism: neighbour, queue (elapsed waiting), assistant arm | Backlog size, assistants: baseline 0.42; month 16 +0.07 (0.06); pooled +0.01 (0.03). | App. Fig. A14B, p.82 | Has +0.07 (0.06). The baseline and the pooled estimate are absent. |
| Premise: neighbour, total output per author | Per adopting worker, lines added: assistants at month 12 4,812.1, "139.7% of the baseline mean"; agents at month 12 8,271.0, "172.1%", against 44.0% at firm level. "the true effect per user at month 12 lies between these two figures". | §4.4, p.33 | Gives the A8 coefficients at month 16 (assistants) and 12 (agents) and the pooled ones. The percentages, the assistant month-12 value and the bounding statement are absent. |
| All three: exposure (measured AI use) | Worker take-up, pooled post-period: assistants 31.39% (SE 1.20), agents 19.63% (SE 0.93). These are the take-up levels that match the "pooled" outcome estimates. | Figure 2C-D, p.50 | Records only the end points, 37.58% and 35.30%. |
| All three: exposure (measured AI use) | Assistant IV figure prints "Take-up share at k = 16 = 0.251", against 37.58% at month 16 in Figure 2C. The paper does not explain the gap. | App. Fig. A8A, p.76; Figure 2C, p.50 | Records the same kind of gap for agents only (ambiguity 11: 35.30% against 0.326). |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| Mechanism: neighbour, queue (elapsed waiting) | The model moment table calls the backlog slope 0.043 "Open unreviewed requests per worker-month". This is a third description of the backlog measure, and it names a unit (0.043 is about 0.51/12; that reading is mine). | App. G.2, p.109 | "The definitions differ; the unit is not stated." It names only the Figure 7 and §3.5 definitions. The statement needs this third wording beside it. |

## 4. Data or code that the source links

None. The PDF has no data-availability or code link: its only non-reference link is "Current version here" (fion.ac/jellyfish.pdf); the other links are cited literature. Nothing was opened. The brief says "Data and code were not obtained" and that it does not record whether there is an availability statement; in the text and link annotations searched here I found none.

# P-2025-11

## 1. What was opened and searched

- Brief: `evidence/primary/2025-faros-ai-productivity-paradox.md`, read in full before the original.
- Report page HTML: all visible text, meta tags, link targets and image references, extracted with Python's HTML parser from the first line to the last, including the methodology note.
- The zip: `urls.txt` and the three chart images, each viewed (bar values, n, error bars, titles, axis labels, legends).
- The page has no tables, footnotes or appendices. Not opened: the linked full report and the later Faros reports and blog teasers on the same page (separate objects).

## 2. Not in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| All three: exposure (definition of AI use) | "We define AI adoption in this report as the usage of developer-facing AI coding assistants—tools including GitHub Copilot, Cursor, Claude Code, Windsurf, and similar", including "agentic modes". The analysis covers history "as teams increased AI adoption". No level of adoption is given for the low or the high quarters. | Methodology Note, "Definitions" and "Background" | No definition of AI adoption and no tool list. It has ">60% weekly active users only in the last two to three quarters" (under strength). |
| Premise: exposure; mechanism: what is being checked | "AI usage remains surface-level. Across the dataset, most developers use only autocomplete features. Advanced capabilities like chat, context-aware review, or agentic task execution remain largely untapped." | "Four AI adoption patterns" | Nothing. |
| Exposure; who receives (rival ALT-5) | "Adoption skews toward less tenured engineers", with "lower adoption among senior engineers". "Usage remains uneven across teams". | "Four AI adoption patterns" | Nothing. |
| Premise: outcome, new content; neighbour, total output per author | "Developers using AI are writing more code and completing more tasks". No measure of code volume is given for "more code". | Opening summary bullets | Records that no chart shows lines, commits or PRs authored. It does not record that the page nevertheless states developers write more code. |
| Mechanism: response, checking work taken on | "developers are not just writing code—they are initiating, unblocking, and validating AI-generated contributions across multiple workstreams". Author interpretation, not a measurement. | Finding #2 | Records the 9% and 47% and calls them context switching. The "validating" description is absent. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| All three: comparator | The team comparison is between "the two quarters with the lowest AI adoption and the two quarters with the highest". The page does not say the low quarters come first in time; "as teams increased AI adoption" only suggests it. | Methodology Note | The method section states the rule correctly, but the repository interpretation and strength sections call it a "within-team before/after on adoption quarters". |

## 4. Data or code that the source links

- No link to study data or code.
- Full report: faros.ai/ai-productivity-paradox. The brief says it was not read. It was not opened here. It would probably show what the page omits: how adoption was measured and at what levels, the correlations per metric, further review metrics and the company-level measures.
- A footer link to github.com/faros-ai (an organisation page, not named as study material). Not opened; the brief does not mention it.
- A Stack Overflow survey link for the "75% of developers" figure (external background). Not opened.

# 5. What I could not decide

- Whether the interview quotes count as a "self-reported review burden" or size result under the records. They are single anecdotes from 21 interviews; I listed them because one runs against the measured null on PR size.
- Whether the omitted raw medians matter (App. Figures A4-A6: PRs 4.97 to 6.55, lines 3,679 to 6,482, comments 1.21 to 1.89 for agents). The brief has the means of the same distributions, so I did not list them.
- Whether issue-resolution subgroup results belong to any field. They are not in the three parts' neighbour lists, so I did not list them (for example, App. Fig. A22C shows the "Other Technical" interval for issues above zero).
- P-2025-11: whether "PR Merge Rate per Dev" counts authors' merged PRs only. The page does not define it. It is not a count per reviewer on its face.
- P-2025-11: the chart labels the y axis "Avg. % Change" and the measure "Median Review Time"; how the median and the average combine is not stated.
- P-2025-11: no correlation coefficient, p value or test of the low-to-high contrast is printed for any metric, only standard-error bars. The brief records the bars and the p < 0.05 reporting rule; I did not count this as a separate finding.

# 6. What I could see of earlier judgments

- `governance/reviews/issue-236-2026-12-26-hum3-occurrence-preregistration.md`, "Limit of the blinding": it says the rule text gives, as its example, this very occurrence part with the verdict `Provisional support`. It also says the briefs state judgments made at intake (those passages appear removed in my copies). I did not use it.
- The Chen-Stratton brief, "COD-1 on 2026-12-31" paragraph: says "the first label rests in part on the results on merged pull requests after assistant adoption". This concerns COD-1, not HUM-3, and does not state the label.
- The Chen-Stratton brief's inventory, "Relevance" column, and its "Uses" sections name cards that a figure may bear on (for example "follow-up: REV-1 mechanism and HUM"). No HUM-3 row label is stated.
- The briefs' own repository interpretations (for example that the firm study "strengthens the case for evaluating the SDLC as a coupled system").
- No HUM-3 row label, reason code or strength for either source was seen, and I have none from background. The background note about a decision on a study with 54 students does not concern these sources.

Model ID: claude-sonnet-5-6
