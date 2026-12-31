# Issue #236, COD-1 labelled again and two briefs corrected: independent review 5

**Outcome, for the rows of P-2025-11, P-2026-03 and P-2025-10: Confirmed.** Every direction, reason and strength of these rows matches the originals and the rules, and no different label is available that the rules would give. Separately, two material defects (M1, M2) are in the text of the P-2025-11 brief. They were there before this change, they alter no row, and **the outcome does not cover that brief's findings text**. P-2026-01 is not covered at all.

- Reviewer: independent-reviewer role, model `claude-sonnet-5-6`, a Claude-family model. Author of the change and its records: `claude-opus-5-6`.
- Date: 2026-12-31. Finished: 2026-12-31T12:07:30Z.
- Reviewed head: `ec37382f36bf207c67e71e1679d0cf17d005533d`. Base: `d21fec3a177834aeddb89648f3c9fd147927eb34`.

## Start-of-work declaration

Role: independent reviewer. Active issue: #236, step 6; pull request #256. Flow reviewed: re-labelling of the two COD-1 matrices and Flow D for two briefs; this review covers the rows of three sources only. Read-only. Scope approval is as the work record and the pre-registration record state it; I did not open the issue or pull request on GitHub, or the live plan #143.

Read in full: AGENTS.md; the role file; the independent-review skill; governance/independent-review.md; the pre-registration record; both COD-1 matrices; the labelling record; the three briefs; the diff of the Code node. Read in part: hypothesis-evaluation.md (*Consistent and Not informative*, *Source strength rubric*, *Derived verdicts*); the register, the labelling reports and the 2026-12-20 rating record (searched for the three sources); the rating record of 2026-12-31 (the output was cut, so its first part only). Not read: the labelling-implementation record. Not read although the role file lists them: DOCTRINE.md, GLOSSARY.md, evidence/README.md, and evidence/SOURCES.md beyond the three rows. No matrix label here depends on them.

## Limits of independence

I am of the same family as the author. Other sessions of my own model were reviewers 1 to 4, labeller A and strength rater A, so their agreement with me is weak evidence. This is not a model-diversity check.

## The three Faros charts (before step 2)

Looked at on 2026-12-31, after stage 1 and before opening anything of step 2 (UTC time taken right after viewing them: 2026-12-31T12:04:04Z). **They change no label of P-2025-11.**

- Chart 1: task throughput per developer +21.4% (n = 279 teams), PR merge rate per developer +97.8% (n = 643), median review time +91.1% (n = 451).
- Chart 2: daily task contexts +9.0% (n = 165), daily PR contexts +46.9% (n = 616).
- Chart 3: bugs per developer +9.1% (n = 172), PR size +154.7% (n = 488).
- All carry error bars of one standard error of the mean. None shows lines, commits, or pull requests opened or authored.

## Step 1: my labels, as written

The file of stage 1 follows unchanged (/tmp/s177h/p236/step9x/reports-own/review-5-step1.md). Its limit about the unfetched charts was closed afterwards, as above.

---

### Review 5 of PR #256, stage 1: my own labels

Reviewer: claude-sonnet-5-6, a Claude-family model (author: claude-opus-5-6). Written 2026-12-31T12:00:45Z, before opening any matrix, brief, Code node, register, labelling record or earlier review of this change.

Read for this stage: AGENTS.md; the role file; the independent-review skill; governance/independent-review.md; "Consistent and Not informative" and "Derived verdicts" of governance/hypothesis-evaluation.md; the pre-registration record without its entry of 2026-12-31; and the three originals. The task text itself told me that the P-2025-10 brief reports reading only pages 1 to 51.

Originals (copies in /tmp/rv256-6-scratch/orig, SHA-256):
- P-2025-11 faros.html 6cbd1ea42183b3146c38e0f091b928a01d5083ab8f5b0db350596ca08eb5c166
- P-2026-03 metr.html 7a5fd7d2847ede90720e1bb9d4cd719572f4859d5e36bad0fe5e1ceec92015ff
- P-2025-10 dora.pdf b403c537496ba97e6cf3fff14d5b172f69fd483b173450bd4b7186c7d56f53f8 (142 pages)

### Labels

| Source | COD-1 (correct accepted useful change) | COD-1 (activity versus delivery output) |
| --- | --- | --- |
| P-2025-11 | Not informative (no-measure) | Not informative (no-measure) |
| P-2026-03 | Not informative (no-measure) | no row needed |
| P-2025-10 | Not informative (no-measure) | would be Not informative (no-measure); see below |

### P-2025-11 (Faros report page, 23 July 2025)

Both parts: Not informative, no-measure. The outcome and its neighbour are a difference between two growths in one source (record, *How the outcome is read*, 1). The page gives no growth of candidate coding activity: no lines, commits, or PRs opened or authored.

Deciding passages:
- Section "#1 Individual throughput soars": "Developers on teams with high AI adoption complete 21% more tasks and merge 98% more pull requests, but PR review time increases 91%".
- Section "#2": "touch 9% more tasks and 47% more pull requests per day".
- Section "#3": "a 9% increase in bugs per developer and a 154% increase in average PR size"; "fewer code smells and higher test coverage from limited time series data".
- Section "#4": "no significant correlation between AI adoption and improvements at the company level. Across overall throughput, DORA metrics, and quality KPIs".
- Lead: "Developers using AI are writing more code and completing more tasks" (no figure for "more code").

Measures and sides:
- Activity: none counted. "Writing more code" is a statement without a size. PR size is per PR and on neither side; PRs touched are on neither side (reading 2). Activity may not be built from merged PRs times size (reading 4).
- Later side: merged PRs +98% (first part only; neither side in the narrowed part); tasks completed +21%; company throughput and DORA metrics, no significant correlation, with no activity figure at company level.
- Correctness: bugs per developer +9%; code smells and coverage. These are not set against a growth of activity.

Strongest alternative: a direction for attenuation from "98% more merged PRs against 21% more tasks" (Supports or Consistent). Rejected: in the first part merged PRs are on the later side by the record's own field, and in the narrowed part they are on neither side. Neither figure is coding activity. A second alternative, team-level gains against the company-level null, compares two levels and has no activity side.

Narrowed part: the record lists P-2025-11 there; no-measure.

### P-2026-03 (METR, 24 February 2026)

First part: Not informative, no-measure.

Deciding passages:
- Introduction: returning developers "speedup of -18% with a confidence interval between -38% and +9%"; new developers "-4%, with a confidence interval between -15% and +9%" (change in time per task; the figure shows the same two estimates and the 2025 one, +19%, +2% to +39%).
- Introduction: "our data is only very weak evidence for the size of this increase".
- Section "Wider adoption of AI...": "Some developers were less likely to complete tasks that they submitted if they were assigned to the AI-disallowed condition" (no figure); "the quality of the final work ... was different" (no direction or figure).

Measures and sides: no lines, commits or PRs of the study; no count of correct or accepted change; time per task only. "approximately 4% of GitHub commits are authored by Claude Code" (section "Other means...") is a level from elsewhere, with no comparison.

Strongest alternative: Not informative (null-imprecise), since both new intervals include zero. Rejected: time per task is neither the outcome nor a named neighbour, and no-measure comes first in the code order.

Narrowed part: no row needed; the record does not list it there, and it measures neither side.

### P-2025-10 (DORA 2025, all 142 pages searched as text; Figure 28 rendered)

First part: Not informative, no-measure.

Deciding passages:
- PDF p. 36: AI adoption is reliance, trust and reflexive use (survey).
- PDF p. 38, Figure 28 (89% credible intervals): individual effectiveness about 0.17, code quality about 0.07, software delivery throughput about 0.03, instability about 0.10, all standardized. Read from the image at 600 dpi, the lower end of the throughput interval is at or marginally below zero (about -0.001), although the text says throughput is higher.
- PDF pp. 37, 139: individual effectiveness and code quality are self-assessments.
- PDF p. 30: more than 80% perceive higher productivity; 59% perceive better code quality.

Measures and sides:
- Activity: the report gives no association of AI adoption with lines, commits or PRs. Commit frequency (p. 57) and lines per change (p. 58, part of batch size) enter only as moderators.
- Later side: software delivery throughput (deployment frequency, lead time, recovery time), self-reported; instability (change fail rate, rework rate); code quality, product and organizational performance.
- Second-hand case quotations in the foreword (PDF p. 10, from the book "Vibe Coding"): Adidas, "productivity gains of 20% to 30%, as measured by increases in commits, pull requests, and overall feature-delivery velocity", only in loosely coupled teams with fast feedback ("little or no AI benefits" elsewhere); Booking.com, "up to 30% increases in merge requests". The first pools both sides in one range and gives no two growths; neither is DORA's measurement. No direction. A brief that reports this source's results on either side should at least not say that there is none.
- Pages 52 to 142: moderation results (a clear AI stance amplifies AI's association with throughput, p. 52, "lesser degree of certainty"; AI-accessible data with code quality, pp. 55 to 56), the platform chapter (not about AI adoption), capability and metrics chapters, methodology (its worked example uses simulated data) and the survey questions (pp. 138 to 139). I found no AI-adoption result on candidate coding activity there and no new main result on either side.

Strongest alternative: Consistent (neighbour), reading the larger coefficient on individual effectiveness than on throughput as attenuation. Rejected: self-rated effectiveness is not a count of coding activity, and standardized regression coefficients of two different scales are not growths relative to a baseline (readings 1 and 4). A second alternative is a result from the Adidas quotation (proportional, so against): rejected for the reasons above.

Narrowed part: the record lists P-2025-10 among the known sources. It would be no-measure for the same reason. A row is not needed to reach any result, because a no-measure row counts for no rule. Whether its absence or presence is consistent with how the matrix treats other listed sources I judge in stage 2.

### Limits of this stage
- The three chart images of the Faros page could not be fetched (the proxy refused cdn.prod.website-files.com with 403; I did not try another route). I have their surrounding text only. The METR figure was fetched and read.
- The Faros page refers to a fuller report, which is not among the originals.
- P-2026-01 was not opened.

---

## Step 2: comparison and checks

### 2.1 My labels against the matrices

| Source, part | Mine | Matrix | Difference |
| --- | --- | --- | --- |
| P-2025-11, first | Not informative (no-measure) | same | none |
| P-2025-11, narrowed | Not informative (no-measure) | same | none |
| P-2026-03, first | Not informative (no-measure) | same | none |
| P-2026-03, narrowed | no row | no row | none |
| P-2025-10, first | Not informative (no-measure) | same | none |
| P-2025-10, narrowed | Not informative (no-measure) | row present, same | none |

These rows are confirmed. None is a row that *After a rule change* requires the reviewer to confirm (none moved to `Consistent` or `Supports`, none left `Weakens`). P-2025-11 left `Supports`, and that is right: merged pull requests and completed tasks are both on the later side, and in the narrowed part merged pull requests are on neither side.

### 2.2 Statements about each source

**P-2025-11.**
- Matrix rows, both parts: correct.
- Code node, dated paragraphs of 2026-12-31: "+98%" and "+21%", both later side, and no growth in lines, commits or opened pull requests. Correct, charts included. "P-2025-11 and P-2026-12 report merged pull requests, which this part counts on neither side" is correct.
- Code node, older text (+98% with no significant company-level correlation; the 2026-12-12 marks table): correct or marked as history.
- Labelling record, both rows: correct.
- Register: "larger PRs are a descriptive observation (Faros, He et al.)" agrees with chart 3.
- Brief, dated paragraph: agrees with the matrices.
- Brief, numbers on which the label rests (21, 98, 47 as PRs touched, 154, the comparison rule, sample and period): correct.
- Brief, other findings text: two defects, M1 and M2.
- Results on either side left out by the brief: none.

**P-2026-03.**
- Matrix row, the node ("reports task time"), the labelling record ("Task time only"), the register entries E-METR-Update and C5, and the dated paragraph of the brief: correct. The commit share of 4% is a level from elsewhere, not a result of the study.
- Brief: cohort sizes, 143 repositories, 800+ tasks, both estimates and their bounds, the pay rates and "problem 6" (the page's second list starts at 3) agree with the page and the figure. Points N1 and N2.
- Left out by the brief: the statements that some developers completed fewer tasks without AI and that final quality differed. Neither has a figure (N3).

**P-2025-10.**
- Matrix rows, the node ("self-reported throughput"; "has no measure of activity"), the labelling record and the dated paragraph of the brief: correct. See N5 on the throughput interval.
- Brief: ten outcomes, AI-adoption construct, the 90%, more than 80%, 30% and "a snapshot" statements, and the p. 42 reversal agree with the PDF.
- **Unread pages 52 to 142 (the brief's statement is about pp. 1 to 51):** no result of AI adoption on candidate coding activity, and no new main result on the later side. They hold moderation results (clear AI stance with throughput, p. 52; AI-accessible data with code quality, pp. 55 to 56), lines per change and commit frequency as moderators only (pp. 56 to 58), the platform, value stream and metrics chapters, a methodology chapter whose worked example uses simulated data, and the survey items (pp. 138 to 139). The survey items confirm that throughput, instability and code quality are self-reports.
- Left out by the brief, within the pages it did read: the foreword's two case quotations on p. 10 (N4). The labelling record says that the originals of these sources could not be opened when others were searched; that was true when written.

**Quote and number check** (`python3 tools/claim_check.py <brief> --source <text>`):

| Brief | Text, SHA-256 | Quotes found / not | Numbers found / not | Not found, checked by hand |
| --- | --- | --- | --- | --- |
| P-2025-11 | faros.txt `81b2555f33f299f07daf9cf6feadf239bb68ede27e55177e9305931ed64a5c93` | 11 / 1 | 17 / 4 | the quote differs only by a non-breaking hyphen; 12 and 17 are parts of dates |
| P-2026-03 | metr.txt `ea6f5f2dcfe2a5df0dccb637adc7f44acca757b35bc16fe72e4a1a25fd5d1c85` | 5 / 2 | 28 / 7 | N1, N2; 6 is list numbering; the rest are dates |
| P-2025-10 | raw.txt `b9582993b250c8cce4b1a78d53446674b9197f08989a33ec657665e44cd1138b` | 17 / 6 | 52 / 0 | five quotes are from the blogs and a Google page, which I did not open; one is the brief's paraphrase of p. 40, which agrees |

### 2.3 Strength against E6

All five rows are `Weak`, and that is what the rubric gives.
- P-2025-11: grey literature with two major concerns (objectivity, cites own sources), neighbour fit, and the E3 cap. The charts would not change this. Both raters of 2026-12-31 gave `Weak` for the first part, whose direction changed. The narrowed row goes from `Cannot distinguish` to `Not informative` and needs no new rating; it keeps the `Weak` of 2026-12-20.
- P-2026-03: randomised, two major concerns (selection, measurement), neighbour at most. `Weak`, as rated on 2026-12-20.
- P-2025-10: survey without a comparison of conditions, five major concerns. `Weak`, as rated on 2026-12-20.

### 2.4 Would another label change the coherence line or the verdict?

Not with any label that the rules allow here. For the record:
- `Consistent` for P-2025-11 or P-2025-10 would change the coherence counts, not the verdict.
- `Supports` for either would move that part to `Provisional support`; nothing in the originals allows it, because no activity growth is measured.
- `Weakens` at `Weak` (for example, reading the Adidas quotation as proportional) would add to the `against` count and leave the verdict `Open`, because a `Weak` contrary row is not material.
- `null-imprecise` for P-2026-03 would move one row to the `null` count; the code order excludes it.

## Step 3: commits after 84c4d052

One commit, `ec37382`: it adds the review 3 record, sets `independent_review = "Confirmed"` in the work record with a comment that names that review, and rebuilds RI. No claim, row, state, brief or CHANGELOG text changes. No newer head was named. I did not re-check the contents of review 3.

## Step 4: commands and results

Run in /tmp/rv256-6 with `PYTHONDONTWRITEBYTECODE=1`; the worktree was clean afterwards.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| RI `verify` | context is fresh |
| Repository Gate, base `d21fec3a` | passed |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |

## Material findings

Both are in `evidence/primary/2025-faros-ai-productivity-paradox.md`. Both predate this change, which only adds a dated paragraph to the brief. They came to light because the charts are now readable. No row, strength or verdict moves. Whether to correct them in this pull request or in a later change of the brief is for the author and the maintainer.

### M1. The brief says the page gives no unit for the 91% and no counts; the page's charts give both

Evidence: chart 1 labels the 91.1% "Median Review Time" (n = 451); all three charts print the number of teams and standard-error bars.

(a) Line 102. Present: `(the page gives no unit or subject beyond this).`
Replacement: `(the page's first chart, read on 2026-12-31, labels the measure "Median Review Time", change from low to high AI adoption, n = 451 teams).`

(b) Line 116. Present: `None. The page gives no counts behind the percentages, so none was recomputed.`
Replacement: `None. The page's three charts give, for each percentage, the number of teams and error bars of one standard error of the mean, but not the underlying values, so no percentage was recomputed.`

(c) Lines 182 to 187, under "Method stated". Present, from `Not stated: the` to `host not reachable).`:
`Not stated: the company count, the counts behind the percentages, and a unit or subject for "PR review time increases 91%". The team comparison has no concurrent control and is confounded with time, tool and team changes; no uncertainty measure is recorded in this brief beyond the p < 0.05 reporting filter (page not reopened on 2026-12-17; host not reachable).`
Replacement:
`Not stated: the company count. The page's charts (read on 2026-12-31) give the number of teams behind each percentage (165 to 643), error bars of one standard error of the mean and, for the 91%, the label "Median Review Time". The team comparison has no concurrent control and is confounded with time, tool and team changes.`
The mark `Minor concern`, the count of major concerns and every row strength stay.

### M2. The brief places a quality correlation at company level

Evidence: the "modest correlation" stands in the page's section "#3 Code structure improves, but quality worsens", not in "#4 No measurable organizational impact from AI".

Lines 109 to 112. Present:
`At company level (verbatim): "we observed no significant correlation between AI adoption and improvements at the company level", for throughput, DORA metrics or quality KPIs; only a "modest correlation" with fewer code smells and higher test coverage.`
Replacement:
`At company level (verbatim): "we observed no significant correlation between AI adoption and improvements at the company level", for throughput, DORA metrics or quality KPIs. Separately, in its section on code quality and not as a company-level result, the page reports "a modest correlation between AI usage and positive quality indicators (fewer code smells and higher test coverage from limited time series data)".`

## Non-material points

- **N1. Level of the METR intervals.** The page says "confidence interval" and gives no level. In `evidence/primary/2026-metr-productivity-design-update.md`, line 135, replace `95% CI −38 to +9%` with `CI −38 to +9% (level not stated on the page)`; line 167, replace `(95% CI −38 to +9%)` with `(CI −38 to +9%, level not stated on the page)`. In `research/hypotheses/register.md`, line 610, replace `(95% CI −38% to +9%)` with `(CI −38% to +9%)`, then rebuild the register and RI. I did not check the linked data repository, which may state the level; if it does, cite it instead. I rate this non-material because values and bounds are right and no label rests on the level; a strict reading of "unsupported" would rate it higher.
- **N2. A section name that the page does not have.** Same brief, lines 136 and 158: replace `“Wider adoption of AI tools…”` (straight quotes at line 158) with `“Wider adoption of AI has made it more difficult to measure task-level productivity”`.
- **N3. Unsized statements left out.** Same brief, after line 137, add the row: `| Completion and quality | Some developers report completing fewer of their tasks when AI is disallowed, and differences in final quality; no figure for either | “Wider adoption of AI has made it more difficult to measure task-level productivity” |`.
- **N4. Case quotations left out.** `evidence/primary/2025-dora-ai-assisted-development.md`, after line 128, add: `- p. 10 (foreword), second-hand case quotations from the book *Vibe Coding*, not DORA measurements: Adidas, "productivity gains of 20% to 30%, as measured by increases in commits, pull requests, and overall feature-delivery velocity" in loosely coupled teams with fast feedback; Booking.com, "up to 30% increases in merge requests". Neither compares a growth in activity with a growth in delivery; none is adopted.`
- **N5. The throughput interval reaches zero.** Figure 28 (p. 38), read from the page's vector drawing: the 89% interval for throughput runs from about −0.001 to 0.059, while the text says throughput is higher. In the same brief, line 128, replace `none is adopted.` with `none is adopted. A check on 2026-12-31 of Figure 28 found that the 89% interval for delivery throughput runs from about −0.001 to 0.059, so it includes zero although the text says throughput is higher.` In `governance/reviews/issue-236-2026-12-31-cod1-labelling.md`, line 45, replace `Self-reported throughput, higher with adoption;` with `Self-reported throughput, higher with adoption in the report's text;`. No COD-1 label rests on it.

## Matters for the maintainer

1. The P-2025-11 brief is `Verified`, and was written from a text conversion without the charts. M1 and M2 are defects of it, not of the re-labelling.
2. Two statements in the P-2025-10 brief lean on the positive throughput association (its H0-B row and its repository interpretation). Under the current rules a result whose interval includes no difference is a non-detection. This needs a look when those hypotheses are next assessed (N5).
3. The tree at this head holds review records 1 to 3. The task says a review 4 was made; its record and this one are not yet filed. The work record's `Confirmed` rests on review 3.

## Limits of this review

- P-2026-01 was not checked: its original has not come, and another session takes that row. P-2026-04 and the other sources are outside this review.
- Same model family as the author; sessions of my model labelled, rated and reviewed earlier.
- Faros: the fuller report that the page links to was not read. METR: the linked data and code were not opened. DORA: the blogs, errata page and Google Cloud page cited in the brief were not opened; figures other than Figure 28 and the foreword pages were read as text only.
- DORA: all pages were searched as text by keyword and the result chapters were read; some other pages were seen only in part or not at all (front matter, demographics, acknowledgements, parts of the value stream, metrics and methodology chapters).
- I did not check the pull request body, the issue, GitHub checks, or the verdicts' other rows.
- Reading-minimum gaps are listed under the declaration.

## Independent review record

## Independent review

- Primary agent or reviewer: `claude-opus-5-6` (calling session of #236)
- Independent reviewer: review 5, independent-reviewer role
- Reviewer model ID and session: `claude-sonnet-5-6`; a subagent session of the coordinator, no separate session ID available
- Access to the author's notes or session: None
- Flow reviewed: re-labelling of the COD-1 matrices and Flow D (#236, step 6), limited to the rows of P-2025-11, P-2026-03 and P-2025-10
- Materials independently checked: as listed under the declaration and step 2
- Originals opened by the reviewer (exact version and location; unopened originals): P-2025-11 report page of 23 July 2025 and its three charts (orig4/faros, orig4/faros-img); P-2026-03 post of 24 February 2026 (orig4/metr) and its figure from metr.org; P-2025-10 report v. 2025.2, 142 pages (orig4/dora). Downloads of 2026-12-31 under /tmp/s177h/p236/step9x. Page hashes are in the stage 1 text. Chart hashes: c1 `366f13eb90fdccf28235c565e4a63252e408c5b412731bf9d5d1a25ea114f021`, c2 `67e6fd06f1d4f532656f98472139d023b0af14ecb8cedded36ff55be82db5e93`, c3 `871fd1555496d9ebae675915cc21ea9a39eb24e77c3edf56145f36a02fa0e35c`. Unopened: P-2026-01
- Numbers recomputed (script or method; where not possible, why): no percentage can be recomputed from these sources (no underlying values); quotes and numbers checked with `tools/claim_check.py`; Figure 28 intervals read from the SVG export of p. 38 with a script (/tmp/rv256-6-scratch/scripts/svg.py)
- Applicable rival selection, predictions/results and diagnostic conclusions checked: no rival bears on a `no-measure` row
- Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location: the five rows of the three sources and the statements about them in the node, labelling record, register and dated brief paragraphs; no sample of other uses
- Review round (1, 2, or maintainer decision after two): an additional check of rows that reviews 1 to 4 had not verified against originals; the round limit was reached earlier and the maintainer's decisions on it are not mine to judge
- verification_id confirmed by this review, when it confirms a Verified state: none
- Model-diversity check for the cluster, when applicable: Model-diversity check unavailable
- Outcome: Confirmed (rows of the three sources only)
- Discrepancies found: M1, M2 (pre-existing, brief of P-2025-11); N1 to N5
- Corrections completed: none; the review is read-only
- Human decision required: none for the rows; where M1 and M2 are corrected
- Review date: 2026-12-31
