+++
source_ids = ["P-2025-11"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["TERMINOLOGY_AND_ATTRIBUTION.md", "REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Faros AI: team telemetry gains that do not appear at company level

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). On the
same day a further session compared it with the original for REV-1. What it found is
added under *Further results of the original, second look*
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-31, #236 (step 6): the charts of the page

This section supersedes the state sentences of the dated sections below.

- **Trigger.** The source is unchanged (report page of 23 July 2025, read again on
  2026-12-31). What changed is this brief. It was written from a text conversion
  without the three charts, and it placed one result at company level that the page
  reports elsewhere. Independent review 5 of the COD-1 labelling found both
  ([record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling-review-5.md),
  M1 and M2). A change to a brief that repository text relies on, with the source
  unchanged, is Flow D.
- **Changed.** The unit of the 91% (median review time), the number of teams and
  the error bars behind each percentage, and the place of the correlation with
  code smells and test coverage.
- **Not changed.** Every percentage and quotation recorded before, and every mark of
  the strength checklist.
- **Uses.** The register's cards use +98%, +91%, +21%, +154% and +9% and the
  company-level result; none says that the page gives no unit or no counts, and none
  names the correlation.
- **States.** Evidence review stays **Reviewed brief**. Integration audit is
  proposed as **Verified** with `Last verified` 2026-12-31, in the same pull
  request as the change
  ([same-PR final verification](../../governance/status-model.md#same-pr-final-verification);
  [implementation record](../../governance/reviews/issue-236-2026-12-31-brief-corrections-implementation.md), which has the claim-to-source
  trace and the protocol outcome, **No protocol change**). It stands only if an
  independent review confirms the head that carries it.

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Supports` / `Weak` (`faros-vendor-telemetry`); COD-2 `Cannot distinguish` / `Weak` (`faros-vendor-telemetry`); REV-1 (review-process component) `Supports` / `Weak` (`faros-vendor-telemetry`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`faros-vendor-telemetry`);
the assessment sentences that name it are traced in the
[C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md) (section "Flow D integration audit (cluster
end, same PR)"). `report/appendices/mechanism-hypotheses.md` is added to
`Current use` here and in the [Source Registry](../SOURCES.md). Source, version
and findings are unchanged; evidence review stays **Reviewed brief**.

Integration audit is proposed as **Verified / 2026-11-30** in the separate
final verification PR for #146 (verification-proposal commit of 2026-11-30). PR
#159 merged the #146 use with this source at `Needs re-verification` / —,
because its previous `Last verified` (2026-11-29, #153) left no strictly later
date on that day. The cluster-end audit of the #146 use, in the C1
implementation record, was part of the head that the #146 review 3
([record](../../governance/reviews/issue-146-2026-11-29-c1-review-3.md))
confirmed; that review did not verify this source. The final audit against
`main` at `84d32ed` (after PRs #160 and #161) is in the
[final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md):
every use, this brief, the registry row and `Current use` are unchanged since
#159, and no sentence that names this source changed on `main` after #159.
Version check on 2026-11-30 (WebFetch, helper-model reading): the report page still shows 23 July 2025 with no update date, and the strings "merge 98% more pull requests", "PR review time increases 91%", "over 10,000 developers" and "1,255 teams" are present; the page now also promotes separately titled later Faros reports (*AI Engineering Report 2026: The Acceleration Whiplash* and *AI Engineering Report Q3 2026: The Speed Trap*), which it does not present as revisions of this report and which are separate evidence objects, not reviewed here (as DORA 2024 and 2025 are registered separately).

As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, this head already carries the proposed state, the proposed date and
`independent_review = "Confirmed"` in the front matter. **No independent review
of this final verification has taken place yet**: these values are a proposal
for the review to be recorded at
`governance/reviews/issue-146-2026-11-30-final-verification-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-11-30;
any other outcome or date changes the state or date in a new commit and the
review is repeated. The #153 sections and bullets below (*Current state*, the
dated #153 search and the *Integration status* history under *Repository
integration audit*, and *Independent review*) are history: the #153
reviews confirmed this source and its earlier use with `Verified /
2026-11-29`, which #146 reset; this section supersedes them as the current
state.

## Current state — 2026-11-29, #153

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(R0 candidate C05 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145)).
Evidence review is **Reviewed brief** for the published report page only (access
boundary below); integration audit is proposed as **Verified / 2026-11-29** in this
verification-proposal commit (implementation record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new commit
and the review is repeated. The work record keeps a non-`Confirmed` value until
the record-only commit (F-4). See the
[implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).

## Citation, version and access

Faros AI (byline "Faros Research"),
[*The AI Productivity Paradox Report 2025*](https://www.faros.ai/blog/ai-productivity-paradox-report-2025),
report page dated **23 July 2025**; no update date shown; the page says the
analysis reflects data as of June 2025.

**P-2025-11; primary empirical research (vendor telemetry analysis).** Not peer
reviewed. The reviewed object is the published report page, which carries the
findings and a methodology summary. The linked full report
(faros.ai/ai-productivity-paradox, which links on to a go.faros.ai page) was not
read: the landing page shows only a cover and summary, and the onward page could
not be fetched (robots.txt unreachable); no form was submitted. Read on
2026-11-29 through WebFetch (helper-model text conversion; quotes confirmed by
exact-string prompts; direct download refused by the egress proxy). Like
[GitClear](2025-gitclear-code-quality.md), this is a vendor analysing its own
customers' data; only the summary method is inspectable.

## Method as stated on the page

Telemetry and workflow data from **over 10,000 developers across 1,255 teams**
in several companies (company count not stated); sources include task
management, IDEs, static analysis, CI/CD, version control, incident management
and HR metadata; up to two years per company, aggregated by quarter. Spearman
rank correlations with metrics standardized per company; only metrics with data
from at least six companies and p < 0.05 are reported. Team comparison: percent
change between each team's two lowest-adoption and two highest-adoption quarters.
Outliers and metrics with insufficient history are excluded.

## Directly observed findings

In the page's own wording: "Developers on teams with high AI adoption complete
21% more tasks and merge 98% more pull requests"; "PR review time increases 91%"
(the page's first chart, read on 2026-12-31, labels the measure "Median Review
Time", change from low to high AI adoption, n = 451 teams). Under the heading "Engineers
juggle more workstreams per day": "Developers on teams with high AI adoption touch
9% more tasks and 47% more pull requests per day" — pull requests a developer
touches, a measure of context switching, not pull requests produced. The
comparison rule is from the method summary, not from these sentences: for each
team, the percent change between its two lowest-adoption and two highest-adoption
quarters. "AI adoption is consistently associated with a 9% increase in bugs per
developer and a 154% increase in average PR size." At company
level (verbatim): "we observed no significant correlation between AI adoption
and improvements at the company level", for throughput, DORA metrics or quality
KPIs. Separately, in its section on code quality and not as a company-level
result, the page reports "a modest correlation between AI usage and positive
quality indicators (fewer code smells and higher test coverage from limited time
series data)".

The page's three charts (read on 2026-12-31) print the average change from low to
high adoption with the number of teams and error bars of one standard error of the
mean: task throughput per developer +21.4% (n = 279), pull-request merge rate per
developer +97.8% (n = 643), median review time +91.1% (n = 451), daily task
contexts per developer +9.0% (n = 165), daily PR contexts per developer +46.9%
(n = 616), bugs per developer +9.1% (n = 172) and PR size +154.7% (n = 488). The
length of the bars is not printed. The widest is that of the merge rate, from
about 52% to about 142% (read from the chart). None of the charts shows lines,
commits, or pull requests opened or authored.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-02.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| What counts as AI adoption | "We define AI adoption in this report as the usage of developer-facing AI coding assistants—tools including GitHub Copilot, Cursor, Claude Code, Windsurf, and similar", including "agentic modes". The analysis covers history "as teams increased AI adoption". No level of adoption is given for the low or the high quarters. | Methodology Note, "Definitions" and "Background" |
| Which AI functions were used | "AI usage remains surface-level. Across the dataset, most developers use only autocomplete features. Advanced capabilities like chat, context-aware review, or agentic task execution remain largely untapped." | "Four AI adoption patterns" |
| Who used the tools | "Adoption skews toward less tenured engineers", with "lower adoption among senior engineers". "Usage remains uneven across teams". | "Four AI adoption patterns" |
| Amount of code written | "Developers using AI are writing more code and completing more tasks". No measure of code volume is given for "more code". | Opening summary bullets |
| What developers were doing, in the authors' words | "developers are not just writing code—they are initiating, unblocking, and validating AI-generated contributions across multiple workstreams". Author interpretation, not a measurement. | Finding #2 |
| Order of the compared quarters | The team comparison is between "the two quarters with the lowest AI adoption and the two quarters with the highest". The page does not say the low quarters come first in time; it says only that the history was analysed "as teams increased AI adoption". | Methodology Note |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-02.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Error bars of Charts 1 to 3 | Error bars (one standard error of the mean), read by eye: median review time +91.1% about 74 to 111; bugs per developer +9.1% about 5 to 15. For demand: PR size +154.7% about 140 to 163; also tasks +21.4% about 16 to 26, PR contexts +46.9% about 42 to 53, task contexts +9.0% about 1 to 18. | Charts 1-3 |
| Tests behind the figures | No correlation coefficient, p-value or test is printed for any metric or for any team percentage. The methodology note states only the filter ("p-value < 0.05") on Spearman correlations. | Methodology Note; charts |
| Conditions of AI use, in the authors' words | "AI usage is still driven by bottom-up experimentation with no structure, training, overarching strategy, instrumentation, or best practice sharing." "The rare companies that are seeing performance gains employ specific strategies". No measure is given. | "What should engineering leaders do next?" |
| Review queues | Heading "Individual throughput soars, review queues balloon"; "revealing a critical bottleneck: human approval"; chart 1 title "human review becomes the bottleneck". No number of waiting PRs or share reviewed within a time is given anywhere. | Finding #1; chart 1 |

## Derived findings

None. The page's three charts give, for each percentage, the number of teams and
error bars of one standard error of the mean, but not the underlying values, so no
percentage was recomputed.

## Source-author interpretation

Verbatim: "the gains observed in team behavior do not scale when aggregated", "a
system moves only as fast as its slowest link" (Amdahl's law), and coding gains
evaporate when review, testing and release pipelines cannot keep pace (quoted in
part: "AI-driven coding gains evaporate when review bottlenecks, brittle
testing,"). The page says companies "are not seeing measurable improvement in
delivery velocity or business outcomes".

## Repository interpretation

Within-team telemetry in one vendor's customer base shows more merged PRs, much larger
PRs and longer review time with higher adoption, while company-level outcomes show no
significant correlation. This is the pattern H0-B and REV-1 predict, observed
descriptively. It does not identify a review-capacity mechanism: the team comparison
sets each team's two highest-adoption quarters against its two lowest-adoption quarters,
without a concurrent control (the page does not say which came first), and "no
significant correlation" is not evidence of no effect. The bottleneck explanation is the
authors'.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| H0-A | Supports (bounded) | Team activity gains (+98% merged PRs) with no significant company-level improvement. |
| H0-B | Supports (descriptive) | Attenuation from team to company level, with review time rising; capacity not measured. |
| REV-1 | Supports (review-process component) | +91% review time and +154% PR size with adoption; active labour, quality and ownership not measured. |
| COD-1 | Supports (weak) | More merged PRs and +9% bugs per developer; correct useful change not measured. |
| ALT-5 | Cannot distinguish | Within-team quarter comparisons are confounded with time, tool and team changes; vendor customer selection. |
| ALT-3 | Cannot distinguish | Larger PRs and changed counting could explain part of the activity change. |
| ALT-2 | Context | Up to two years of data; adoption above 60% weekly active users only in the last two to three quarters, so later adaptation is outside the window. |

**Source hypothesis comparison.** Compared with [Chen–Stratton](2026-chen-stratton-firm-production.md)
(firm telemetry, also longer review elapsed time) and [NBER P-2026-01](2026-writing-code-vs-shipping-code.md),
the direction matches; data families differ (Faros customers versus Jellyfish
customers versus marketplace data), so the matrix may count it as a separate
family but only with weak strength given the inspectable method.

## Source strength

- Source kind: grey or vendor literature. A vendor's analysis of its own customers'
  telemetry, published as a report page and not peer reviewed; the team comparison sets
  each team's high-adoption quarters against its low-adoption quarters without a
  concurrent control. The rubric keeps a comparison reported without a stated design,
  such as before/after vendor telemetry, as grey literature.
- Design (studies): Not applicable. Correlational telemetry summary with a comparison of
  quarters within teams; see the grey-literature items.
- Selection: Not applicable (grey literature; see "method stated" below).
- Confounding: Not applicable (grey literature; see "method stated" below).
- Measurement validity: Not applicable (grey literature; see "method stated"
  below).
- Precision and reported uncertainty: Not applicable (grey literature; see
  "method stated" below).
- Conflict of interest: Not applicable (grey literature; see "objectivity"
  below).
- Transparency of data, method or code: Not applicable (grey literature; see
  "cites own sources" below).
- Grey literature only:
  - Producer authority and track record: Minor concern. Faros AI, byline
    "Faros Research", a vendor with access to customer telemetry; not peer
    reviewed. Track record not recorded in this brief; original not reopened
    on 2026-12-17 (host not reachable).
  - Method stated: Minor concern. The page states the sample ("over 10,000
    developers across 1,255 teams"), sources, period (up to two years per
    company, aggregated by quarter), Spearman rank correlations with metrics
    standardized per company, and the team comparison rule. Not stated: the
    company count. The page's charts (read on 2026-12-31) give the number of
    teams behind each percentage (165 to 643), error bars of one standard error
    of the mean and, for the 91%, the label "Median Review Time". The team
    comparison has no concurrent control and is confounded with time, tool and
    team changes.
  - Objectivity and conflict of interest: Major concern. Faros AI sells
    engineering-intelligence and AI-ROI analytics, the report promotes those
    products, and the data are its own customers'. Only metrics with p < 0.05
    and data from at least six companies are reported, which favours larger
    effects. Funding not stated. The rubric's E3 cap for a study that a vendor
    runs on its own customers' data applies to this kind of source.
  - Date and currency: Minor concern. Page dated 23 July 2025, data as of June
    2025; adoption above 60% weekly active users only in the last two to three
    quarters; later Faros reports exist as separate evidence objects.
  - Cites own sources: Major concern. The findings rest on the vendor's own
    customer telemetry, which cannot be inspected; the full report was not
    read, and only the summary method on the page is inspectable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature
  with a stated summary method that includes a comparison; two major concerns
  (objectivity, cites own sources).

## What the source does not establish

A causal effect of AI; that review is the binding constraint; absence of a
company-level effect; quality effects beyond the listed proxies; business value.

## Limitations, conflicts and external validity

Faros AI sells engineering-intelligence and AI-ROI analytics; the report promotes
those products (documented commercial interest, not alleged misconduct). Funding
not stated. One vendor's customers; selection rule reports only significant
metrics (p < 0.05, at least six companies), which favours larger effects; June
2025 tools; full report unread.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153.
- `TERMINOLOGY_AND_ATTRIBUTION.md`, "Prior statements of the thesis and
  mechanism": names Faros AI among organizations whose statements the R0 search
  located, citing the R0 record. Organization-level mention only; matches the source.
  Since F-3 (as corrected in correction round 1) the same sentence also names
  P-2025-11 among the five sources with reviewed evidence briefs, with a link to the
  Source Registry; the path and the `Current use` set are unchanged.
- Mentions without use (inspected, no change): the [SoftwareSeni brief](../secondary/2025-softwareseni-review-synthesis.md)
  and its `REFERENCES.md` note say no Faros result is adopted through that source;
  this remains true. That brief lists a 91% review-time example as the article's
  secondary claim; it matches this source's figure but is not adopted there.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-1 `Supports` / `Weak` (`faros-vendor-telemetry`); COD-2 `Cannot distinguish` / `Weak` (`faros-vendor-telemetry`); REV-1 (review-process component) `Supports` / `Weak` (`faros-vendor-telemetry`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`faros-vendor-telemetry`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had rows there since 2026-12-17, under
  #177). State on 2026-12-26, after the re-labelling under #236 and the addition
  of an occurrence part: premise `Consistent` (`neighbour, ALT-3, ALT-5`) /
  `Weak`; mechanism `Not informative` (`no-exposure`) / `Weak`; occurrence part
  (pull requests per available reviewer; one firm) `Not informative`
  (`no-measure`) / `Weak`. The matrices hold the current labels. The register is
  a non-resetting `Current use` path, so no state or date changes.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`no-measure`) / `Weak`; activity
versus delivery output, `Not informative` (`no-measure`) / `Weak`. The matrices hold the
current labels, and what this brief says elsewhere of its COD-1 rows is history. The
register is a non-resetting `Current use` path.

## Repository integration audit

- Source ID and exact version: P-2025-11, report page dated 2025-07-23, read 2026-11-29.
- Search on 2026-11-29: ID, "Faros", "Productivity Paradox", "1,255", "91%",
  "98%", "154%" across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`. No report,
  README, map or protocol use; no Faros number is used in report, README or protocol text.
- Trace: [implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status: proposed **Verified**, Last verified 2026-11-30, pending
  the #146 final verification review named in the first section; not yet
  confirmed. History: #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

## Independent review

- Primary agent: #153 implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the
  verification-proposal head, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review record: to be added at
  `governance/reviews/issue-153-2026-11-29-independent-review.md`.
- Review date: — (pending).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
