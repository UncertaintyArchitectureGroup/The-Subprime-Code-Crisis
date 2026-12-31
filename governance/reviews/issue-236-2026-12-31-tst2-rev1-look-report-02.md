# Issue #236: what the briefs of P-2026-04, P-2025-11 left out for REV-1 and TST-2, report 2 of 8 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the look at the originals that the rule *What a brief leaves out* of `governance/hypothesis-evaluation.md` asks for before a matrix is labelled, here for the rows of TST-2 and of the two parts of REV-1. A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-tst2-rev1-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-tst2-rev1-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# What the briefs leave out: P-2026-04 and P-2025-11 (REV-1, both parts)

Parts: "process" = REV-1, part "review-process component"; "capacity" = REV-1, part "demand/capacity mechanism and quality/ownership consequences". Both records: `governance/reviews/issue-236-2026-12-31-rev1-preregistration.md`. No row is labelled and no direction is judged here.

# P-2026-04

## 1. What was opened and searched

- Original: `/mnt/project-files/source-originals/P-2026-04-chen-stratton-2026-11-19.pdf`, 122 pages. Brief read before it.
- Text (`pdftotext -layout`): title, abstract, sections 1-7 (pp.1-48), Appendix C interviews (pp.65-68), Tables 1-6 and A1-A2, Appendix F (in part: the signal tables were skimmed), Appendix G (pp.103-113). Footnotes read with their pages.
- Images at 100 dpi: Figures 2-10 and 1; Appendix Figures A1-A9, A10-A28.
- Not read: the reference list (pp.114-122) except a search for links. Figure values that the brief gives from vector coordinates were spot-checked by eye only, not re-measured.
- Links extracted with `pdfinfo -url`.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Capacity: element 3 (demand against capacity); rival ALT-1; (a) waiting | With the estimates, a balanced split would be coding 0.506 / review 0.494; the estimates imply 0.508 / 0.492, "so the firm has only a small amount of reallocation left to do". Balanced output would be 2.91 issues per worker-month, 14.1% above the pre-period, against 13.7% measured: "further internal reallocation adds little to output". Model-derived. | §6.3.1, p.43 | Gives the labor shift (-22.7%, +43.4%, 14.9 points) but not that the model puts the firm close to balanced capacity. |
| Capacity: element 3; capacity to review | Review ceiling (largest share of labor that can go to review) "L̄R = 0.823" (model input; against the implied review share of 0.492). §3.5 defines it as the share of engineers who are senior divided by the share of code that requires senior review. Model-derived; the two inputs are not printed. | App. G.3.3, p.113; §3.5, p.26 | No value of the ceiling. It mentions "a senior-only review share that caps review labor". |
| Capacity: mechanism (demand/capacity) | Of the gap between the coding-productivity and final-output changes, "62.4% can be explained by the production bottleneck — labor withdrawn from coding, together with the code that accumulates in the backlog rather than being merged — and 37.6% by the residual fragmentation term". Pass-through 0.233 in log points. Model-derived. | §6.2, p.42 | Not recorded. |
| Process: wait for a first comment; capacity: (a) | Model moment table: wait slope, "Days from opening to first human comment", 0.005 (the backlog slope beside it is 0.043). | App. G.2, p.109 | Records the backlog slope 0.043 and the comment shares, not the wait slope. |
| Process: N1/N2 descriptions; capacity: (a), capacity of reviewers | Interview (junior software engineer): only one senior engineer could approve, and "He was so bandwidth constrained that he could only review my code once a week". Another (senior): "review and QA" were among the real bottlenecks; features "still need to be validated and approved by humans". No tool arm is compared. | §1, p.5 and App. C, p.67 (first); App. C, p.67 (second) | Quotes the "new rules requiring senior engineer approval" sentence of the same passage, and other interview quotes; not the once-a-week wait or the second quote. |
| Capacity: (c) ownership function | Interview (senior): "It's typically our senior engineers who do reviews. It's about having ownership over the code and the impacts of shipping buggy code." A description of practice; no AI comparison. | App. C, p.68 | Not recorded. The brief says the source has no ownership measure, which stays true. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| none | | | |

## 4. Data or code that the source links

- No link to data or code, and no data or code availability statement found. The one link annotation is "Current version here", https://fion.ac/jellyfish.pdf (the paper itself). Not opened.
- The brief says "Data and code were not obtained" and that the records are proprietary. Its strength section says that whether a data or code availability statement exists is not recorded; none was found in this edition. Nothing linked would show more on the outcome, a neighbour or the exposure.

# P-2025-11

## 1. What was opened and searched

- `/mnt/project-files/source-originals/P-2025-11-faros-report-page.html`: full visible text extracted with a script (headline, four findings, four adoption patterns, recommendations, methodology note), meta tags, the JSON-LD block, image alt texts, link targets, and a search of the raw HTML for review/median/queue.
- `/mnt/project-files/source-originals/P-2025-11-faros-charts.zip`: all three charts viewed as images; `urls.txt` matches the three chart images of the page. The page has no table or appendix.
- Not opened: the full report (linked, not supplied), the survey link, the later reports the page promotes.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Process: time (test or interval); capacity: (a), (b) | Error bars (one standard error of the mean), read by eye: median review time +91.1% about 74 to 111; bugs per developer +9.1% about 5 to 15. For demand: PR size +154.7% about 140 to 163; also tasks +21.4% about 16 to 26, PR contexts +46.9% about 42 to 53, task contexts +9.0% about 1 to 18. | Charts 1-3 | Says error bars exist, that their length is not printed, and gives only the merge-rate bar (about 52% to 142%). |
| Process and capacity: what test stands behind each figure | No correlation coefficient, p-value or test is printed for any metric or for any team percentage. The methodology note states only the filter ("p-value < 0.05") on Spearman correlations. | Methodology Note; charts | States the p < 0.05 filter and that only the summary method is inspectable; does not say that no coefficient, p-value or test of a percentage is printed. |
| Capacity: exposure ("without sufficient adaptation"); rival ALT-1 | "AI usage is still driven by bottom-up experimentation with no structure, training, overarching strategy, instrumentation, or best practice sharing." "The rare companies that are seeing performance gains employ specific strategies". No measure is given. | "What should engineering leaders do next?" | Not recorded. |
| Process: N2 (waiting changes); capacity: (a) | Heading "Individual throughput soars, review queues balloon"; "revealing a critical bottleneck: human approval"; chart 1 title "human review becomes the bottleneck". No number of waiting PRs or share reviewed within a time is given anywhere. | Finding #1; chart 1 | Records the bottleneck explanation as the authors'; does not record the queue claim or that no queue measure backs it. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| Both parts: comparator | The comparison is between "the two quarters with the lowest AI adoption and the two quarters with the highest". The history is analysed "as teams increased AI adoption"; it is not stated that the low quarters come first. | Methodology Note | "within-team before/after on adoption quarters" (Repository interpretation, Source strength). The brief's own *Further results* says the page does not state the order, so the two passages disagree. |

## 4. Data or code that the source links

- No data or code link.
- Full report, http://faros.ai/ai-productivity-paradox: the brief says it was not read (landing page shows a cover and summary; the onward page could not be fetched). Not opened here. It would probably show what the page does not: company count, definitions of review time and the other metrics, adoption levels of the low and high quarters, coefficients, and further metrics. This is an expectation, not something seen.

# 5. What I could not decide

- Whether model-derived values and interview quotes count as "results or descriptions" for these parts. I listed those that touch a field and marked them as model-derived or as interview; model simulations of future years I did not list.
- The review ceiling 0.823: the paper says in §3.5 that it measures the ceiling, but does not print the senior share or the share of code needing senior review, or how either was measured.
- P-2025-11, version identity (outside the three fields): the page's JSON-LD gives "dateModified": "2026-09-23T20:05:46.052Z". The brief says "no update date shown", which is true of the visible page. I cannot tell whether the report text changed on that date.

# 6. What I could see of earlier judgments

No label (direction, reason code or strength of a row) of either source for either part was seen, and none is known to me from background. Places that come near:

- Pre-registration record: "which have a row" (both sources are listed as having rows in both parts); "[passage removed]" marks; its reading rules.
- P-2026-04 brief: figure inventory "Relevance" column (rows A6, A14, A24, Fig. 7, Table 5) names REV-1 process uses, the register's wording and ALT-5; "Qualifies REV-1 process uses"; the "COD-1 on 2026-12-31" paragraph mentions a "first label" of COD-1 (another hypothesis, value removed); "Source strength" gives the checklist and "five major concerns".
- P-2025-11 brief: "It does not identify a review-capacity mechanism" in Repository interpretation, next to a "[passage removed]" mark; COD-1 and HUM-3 paragraphs with the labels removed; checklist marks and "two major concerns".
- Session background: a short note in another language recorded by the coordinator session; it names no source, row or label.

Model ID: claude-sonnet-5-6
