+++
source_ids = ["P-2026-33"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Adams et al. (Meta): RADAR, automated review and landing of low-risk diffs at Meta, with the firm's own figures on code volume and review timeliness

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 2 passages that were wrong, imprecise
or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). On the
same day a further session compared it with the original for REV-1 and TST-2. What it
found is added under *Further results of the original, second look*, and one passage
that was wrong, imprecise or out of date is corrected
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-25, #177 (HUM-3)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-25 in
the final verification PR of the HUM-3 intake
([implementation record](../../governance/reviews/issue-177-2026-12-25-hum3-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-25: arXiv 2605.30208 lists v1 and v2; v2 is current and is the version read.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-21, #177 AC-6, intake batch 1

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3, acceptance criterion AC-6), from candidate H43, routed "Accept for Flow
A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json).
Evidence review is **Reviewed brief**: the original was read in full, the brief
is written and the calling session indexed it (as for the other briefs of this
batch and the #147 intake briefs). Integration audit is **In progress**: the
repository search for uses was run (see *Repository integration audit*); this
change does not propose `Verified`. The front-matter value `independent_review
= "Corrections required"` was a schema placeholder before review. Independent
review 1 (2026-12-21) returned `Corrections required`; its findings are applied
in this text, except those that the batch 1 implementation record lists as not
changed (see *Independent review*).

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Locators give the section and the PDF page (p. 1 to p. 11 of the v2 PDF); the
paper prints no page numbers.

## Citation, version and access

Chris Adams, Arjun Singh Banga, Parveen Bansal, Souvik Bhattacharya, Payal
Bhuptani, Rujin Cao, Pedro Canahuati, Nate Cook, Brian Ellis, Prabhakar Goyal,
Gurinder Grewal, Tianyu He, Matt Labunka, Alex Manners, David Molnar, Ging Cee
Ng, Vishal Parekh, Jiefu Pei, Frederic Sagnes, James Saindon, Will Shackleton,
Sid Sidhu, Gursharan Singh, Karthik Chengayan Sridhar, Matt Steiner, Pratibha
Udmalpet, Sean Xia, Stacey Yan, Audris Mockus, Peter Rigby and Nachiappan
Nagappan. The only affiliation printed is "Meta", "USA, UK, Canada" (p. 1).
*Automating Low-Risk Code Review at Meta: RADAR, Risk Calibration, and Review
Efficiency*. [arXiv:2605.30208v2](https://arxiv.org/abs/2605.30208v2) [cs.SE],
12 June 2026 (v1: 28 May 2026). Preprint; no venue, acceptance or peer review
is stated on the abstract page or in the PDF. No DOI other than arXiv's
DataCite DOI is listed.

Version read. On 2026-12-21 the abstract page lists v1 (Thu, 28 May 2026,
196 KB) and v2 (Fri, 12 June 2026, 196 KB); v2 is the current version and is
the version read. PDF fetched from `https://arxiv.org/pdf/2605.30208v2` with
`curl` on 2026-12-21: 11 PDF pages (pdfinfo; the `file` utility reports 9),
PDF creation date 16 June 2026, sha256
`d7f6d4efe25fbf53d2ce6da2f3d34947f2c4ce85ae2cd0013f4c25d9c7468153`, which
matches the prefix recorded at screening. Text extracted with `pdftotext` in
layout and raw modes, kept outside the repository. Read in full: abstract,
sections 1 to 7, Tables 1 to 6, footnotes 1 and 2, and the reference list.
Figures 1 to 4 were rendered and read; Figure 1 and Table 4 were also rendered
at 300 dpi, because the text extraction drops the fraction bars and exponents
in Tables 4 and 5. v1 was not read.

The abstract on the arXiv page and the abstract in the PDF differ slightly: the
page ends "without compromising production safety", the PDF "without
compromising production safety during incremental rollout"; the page says the
threshold change "increased the approve rate to 60.31%", the PDF that it
"resulted in the approve rate to 60.31%".

Dependence note. Reference [14] (Mockus, Rigby, ..., Bhuptani, ..., Steiner,
..., Nagappan, 2025) and references [20], [22] and [23] are earlier Meta papers
with authors in common; none is registered here. The screening record says the
paper shares authors and setting with candidates H44 and H46 of the same
search; that was not checked in this review. Reference [16] is P-2023-01
(Peng et al.), registered here, cited only as background. No registered source
shares data with this one as far as the text states.

**P-2026-33; primary empirical research; first-party deployment report by the
firm that built and operates the system, with descriptive telemetry, an
observational before-after comparison of a policy change and an unspecified
"difference in differences style" comparison.**

## Research question, design and population

Three research questions (§1, p. 1; §3, p. 7): "RQ1 (Feasibility): Can
risk-stratified automation operate at production scale, absorbing a meaningful
share of review volume across diverse organizational contexts?"; RQ2 asks how
adjusting the risk threshold affects "the trade-off between automation yield
and safety outcomes"; RQ3 asks to what extent automated review reduces
"end-to-end review latency for AI-generated code changes".

- **Setting (§2.1, p. 2; §6.1, p. 10).** Meta's monorepo; changes ("diffs")
  reviewed in Phabricator; "a large monorepo, standardized tooling, and high
  automation coverage for testing and rollout". Code review is described as "a
  primary coordination mechanism" at Meta (§2.5, p. 3).
- **Intervention: RADAR (§2.6 to §2.9, pp. 3 to 7; Figures 2 to 4; Table 1).**
  A funnel that classifies each diff by authorship (human or bot) and source,
  applies eligibility gates, static heuristics, a machine-learned Diff Risk
  Score (DRS) and an LLM review agent (ACR), then lands qualifying diffs.
  - DRS (§2.3, p. 2) predicts the chance that a diff causes a production
    incident (PI) and "is optimized for high recall at a given percentage of
    diffs flagged: for example, flagging 10% of diffs while catching 60% of
    PI-causing changes". Thresholds: P50 for allowlisted RACER runbooks, P20 for
    other bot sources, P5 by default for human diffs, "meaning only the
    lowest-risk 5% of diffs qualify". Each organisation can set its own; one
    organisation (OrgA) uses a relaxed bot threshold, "effectively bypassing DRS
    gating for bot diffs and relying on ACR directly" (§2.7.4, p. 5).
  - ACR (§2.4, p. 3): "ACR requires a confidence score of at least 8 out of 10,
    with all changes classified into safe categories." Safe signals include
    refactoring without behavioural change, dead-code removal, logging,
    formatting, documentation and test additions.
  - Bot diffs (ACE policy, §2.8, p. 5): deterministic codemods bypass per-diff
    review; AI codemods and onboarded RACER runbooks go through static
    heuristics, DRS and ACR. RACER runbooks need, over a 60-day lookback, "zero
    PIs, a low revert rate, a low human rejection rate" (§2.7.2, p. 5), daily
    caps up to 2,000 diffs, and runbooks with "test" in the name are excluded.
    "Approved bot diffs land after a configurable delay, during which a human
    reviewer can still reject the diff." (§2.8, p. 5; Figure 3 shows a 24-hour
    delay.)
  - Human diffs (§2.9, pp. 5 to 6; Figure 4): RADAR Verification lets a diff
    "safely land with a deferred post-land human review"; RADAR Approval then
    applies stricter criteria under which "no human review is required—not even
    deferred". Author eligibility includes an eligible role "or anyone who has
    committed more than 10 diffs in the past year", interns after 60 days, and
    an on-call rotation (p. 6).
- **RACER (§2.2, p. 2).** Meta's agent that generates diffs from runbooks;
  "RACER was landing approximately 3,000 diffs per week, with 59% of changes
  landing without human revisions." It is one of the main sources of bot diffs
  that enter RADAR.
- **Design (§3, pp. 6 to 7; Table 2, p. 8).** RQ1: descriptive operational
  measurement, unit the diff. RQ2: "an observational comparison across time" of
  the threshold change from p25 to p50. RQ3: "a large scale, difference in
  differences style comparison to estimate changes in time to close and diff
  review wall time for AI generated diffs as RADAR coverage increases." Quote
  (§3, p. 7): "Because the analysis is not based on random assignment and we do
  not provide the full specification of the underlying model, we report the
  measured deltas as observational estimates." Period: "we report time windows
  at the level of weeks and months" (p. 7); no dates are given, and §6.1 says
  the authors "cannot provide exact dates".
- **Metrics (Table 3, p. 8).** Time to close: "End to end time from diff
  publish to diff close (median)". Diff review wall time: "Wall time diffs spend
  waiting for and undergoing review (median)". RADAR approve rate: "Fraction of
  eligible diffs that are RADAR approved". Reverts: "Count of landed diffs that
  are reverted". PIs: "Count of safety incidents attributable to landed diffs".
  "L7", used in Table 5, is not defined.
- **Not measured.** Active review or checking time of any person; volume or
  content per reviewer; the number of reviewers; whether deferred post-land
  reviews took place; later understanding, knowledge transfer or ownership (a
  network analysis is mentioned in §5.5 with no method or result shown);
  defects other than reverts and PIs; cost of running RADAR; outcomes of
  comparable diffs with and without RADAR.

## Directly observed findings

The motivation figures come from Meta's own telemetry and are reported without
method, denominators or dates. They are reported here as the firm states them.

- **Code per landed human diff and diffs per developer rose; most of the rise is
  attributed to agentic AI (author side).** Locator: abstract (p. 1); §1 (p. 1); §2.5
  (p. 3); §4.1 (p. 7); Figure 1a to 1c (p. 4, rendered). Quote (abstract): "significant
  lines of code per human-landed diff grew by 105.9% year over year and per-developer
  diff volume rose 51%, with agentic AI responsible for over 80% of that growth." The
  body says "diffs per developer per month increased by 51% year over year, with 80%+ of
  that increase attributed to agentic AI assistance." "Significant" lines of code is not
  defined; how growth was attributed to agentic AI is not stated; whether the 51% counts
  bot-authored diffs is not stated. No uncertainty is reported. In the rendered Figure
  1b the current-year bar (index about 151) is split into about 30 "Human" and about 121
  "AI", against 100 "Human" in the prior year, so the figure shows about 80% of the
  whole current-year volume as AI, while the text says 80%+ of the increase; the paper
  does not reconcile the two. Figure 1c, which gives about 20% of the increase to
  "Human", does not agree with Figure 1b, where the "Human" part falls from 100 to about
  30. Values read off the figure are approximate.
- **The share of diffs reviewed within 24 hours fell (receiving side,
  timeliness).** Locator: §1 (p. 1); §2.5 (p. 3); Figure 1d (p. 4, rendered).
  Quote: "In parallel, the percentage of diffs reviewed within 24 hours is
  dropping." No number is printed. In the rendered Figure 1d, on an axis
  labelled "% of Diffs", the prior-year bar reads about 85% and the current-year
  bar about 68% (approximate; the figure looks schematic, and its subtitle reads
  "Code creation cost has decreased due to AI assistance, while human review
  capacity remains constrained."). This is elapsed time to a first review, not
  review effort, and it is not related in the paper to content per reviewer.
- **Backlogs in some groups (anecdotal).** Locator: §1 (p. 1). Quote: "In some
  large groups, we observed thousands of pending diff reviews, illustrating
  the problem of review backlogs." No count, group or date is given. The same
  section states the previous position: "Historically, at Meta, reviewer
  capacity and tooling improvements have been sufficient to keep review latency
  within acceptable bounds."
- **Scale of RADAR (RQ1).** Locator: Table 4 (p. 8); §4.1 (p. 7). RADAR reviewed diffs
  535,290; RADAR landed diffs 331,720. Quote (§4.1): "Daily throughput reached 25K diffs
  RADAR-reviewed." Table 3 defines the measure as "Peak daily diffs RADAR reviewed" (p.
  8). The introduction gives "25K+ diffs/day" (p. 1). The number of organisations
  covered, listed as an RQ1 metric in Table 3, is not reported. The split of landed
  diffs between bot diffs, human diffs landed with deferred review and human diffs
  landed with no human review is not reported.
- **Revert and PI rates of RADAR-reviewed diffs are lower than those of non-RADAR diffs
  (selected against unselected diffs).** Locator: Table 4 (p. 8, rendered at 300 dpi);
  §4.1 (p. 7); footnote 2 (p. 7). Table 4: "Reverts (out of RADAR reviewed diffs)" one
  third of "the rate of non-RADAR diffs", with a p-value printed as less than 1e with
  superscript 16 by Fisher's exact test; PIs one fiftieth of the rate of non-RADAR
  diffs, with a p-value printed as less than 1e with superscript 6 by Fisher's exact
  test (read from the rendered table; paraphrase, because the text extraction splits
  these cells). The exponents are printed as 16 and 6 with no minus sign; reading them
  as minus 16 and minus 6 is an interpretation. No absolute rates, counts of reverts or
  PIs, denominators for the non-RADAR group, period or intervals are given. Table 3
  defines reverts as a count of landed diffs, while Table 4 states the rate "out of
  RADAR reviewed diffs", of which 62% were landed (Derived calculations); which
  denominator the ratio uses is not stated. Footnote 2, attached to the PI row: "All PIs
  were manually reviewed by domain experts and none were deemed to have been detected by
  a human reviewer". Which PIs (RADAR, non-RADAR or both) and what "detected" means are
  not stated. Eligibility selects diffs by DRS, a model trained to predict PIs, and by
  author and scope, except for the two groups that skip the model (Table 1, §2.7.4); the
  comparison is between selected and unselected diffs, not between comparable diffs.
- **Approve and verification pass rates after the threshold change (RQ2).**
  Locator: Table 5 (p. 8); §4.2 (pp. 7 to 8). Table 5: DRS threshold policy
  change "p25 to p50"; "RADAR approve rate (L7, current)" 60.31%; "RADAR
  Verification pass rate (L7, current)" 26.31%. Caption: "We report aggregate
  values and do not report statistical tests." No value before the change is
  reported for either rate, so the size of any change is not shown. The safety
  rows of Table 5 repeat the cumulative ratios of Table 4 ("across 535K+ RADAR
  reviewed diffs"), not rates before and after the change. Quote (§4.2, p. 8):
  "While this is not a causal estimate, it is an important operational
  indicator that widening the approval envelope has not been associated with
  safety degradation at scale."
- **Shorter elapsed time for RADAR-handled diffs than for human-reviewed diffs
  (RQ3).** Locator: Table 6 (p. 10); §4.3 (p. 9); abstract (p. 1). Table 6:
  "Median time to close (RADAR vs. human-reviewed diffs)" "over 330%
  reduction"; "Median diff review wall time (RADAR vs. human-reviewed diffs)"
  "35% reduction"; scale "535K+ diffs RADAR reviewed". Quote (§4.3): "the
  median time to close is over 330% lower and the median diff review wall time
  is 35% lower than for human-reviewed diffs." A reduction of more than 100% of
  a positive time is not possible, so the 330% figure is not interpretable as
  stated (see Derived calculations). No medians, intervals, model, period or
  numbers of human-reviewed diffs are given. The comparator differs between
  places: §3 describes changes "for AI generated diffs as RADAR coverage
  increases"; Table 6 and the abstract compare RADAR with "human-reviewed
  diffs". Both are elapsed times; wall time includes waiting.
- **Knowledge transfer: a claim without a shown analysis.** Locator: §5.5
  (p. 10). Quote: "Our network analysis shows that this trade-off is currently
  favorable, as RADAR-reviewed diffs are qualitatively different from the
  typical human-reviewed diff, but this balance may shift as automation
  coverage expands." No method, data or result of the network analysis
  appears in the paper.
- **The paper describes its evidence in two ways.** Locator: end of §2.9
  (p. 6) against §3 (p. 7) and §6.3 (p. 10). §2.9: "we report on controlled
  experiments that measure both goal outcomes and guardrail outcomes of RADAR
  interventions." §6.3: "Because diffs are not randomly assigned to RADAR,
  unobserved confounding can influence observed changes." No controlled
  experiment is reported.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-03.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Which changes are kept from automatic acceptance | ACR's risk signals, which disqualify a diff from auto-acceptance, include "high calculated review effort (complexity score of 4 or above)" and "substantial structural changes". Diffs scored as costly to review therefore go to people, so the two groups whose elapsed times are compared differ in scored review effort. | §2.4, p. 3 |
| Who receives the output of the automated review | ACR serves two roles: "providing comprehensive review feedback (general and inline comments) for diff authors and reviewers", and accept or reject decisions. §5.4 says instead that, unlike general-purpose tools that give feedback to authors and reviewers, ACR "is designed for a binary decision" | §2.4, p. 3; §5.4, p. 9 |
| Choice of the author after approval | For human diffs "The author always retains full control: they can ship with RADAR Approval, wait for a human reviewer, or return the diff to 'Needs Review' status" | §2.9, p. 6 |
| Incidents after automatic landing | Some runbooks "have caused incidents" and are "permanently blocked from RADAR-landing"; there are controls to "pause automation for use cases that trigger safety incidents". No count. | §2.7.2, p. 5; §2.6, p. 3 |
| Figure 1b beside Figure 1c | Panel 1c shows about 20% "Human" and 80%+ "Agentic AI" as sources of the diff increase. Panel 1b shows the "Human" segment falling from 100 to about 30, so on 1b the human part cannot be a source of about 20% of an increase. | p. 4, Figure 1b and 1c |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 and TST-2 are labelled under the records of
2026-12-31, a session that had seen no label compared this brief with the original for
results that it did not record (rule *What a brief leaves out*,
`governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-04.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| The authors on automated review and static checks | ACR "enables RADAR to approve changes that static checks might flag as risky but are actually safe, such as large but trivial refactors or mechanical dead code cleanup, and to catch subtle risks that pattern matching cannot detect, such as logic errors or unintended behavioral changes." | p. 3, section 2.4 |
| Checks beside the automated review | Human diffs: "Continuous Integration (CI) signals must be in an allowed state" (no such condition is printed for bot diffs; RACER, one source of bot diffs, "runs verification steps" before it submits). The funnel includes "deterministic validation before landing"; before deploy a change "typically undergoes peer review, automated testing, and staged rollout" | pp. 1, 2, 5 and 6; abstract, sections 2.1, 2.2, 2.7.3, 2.9 |
| Deferred review, by organisation | Each organisation configures "whether deferred review is enabled, and which automation sources are permitted" | p. 5, section 2.7.4 |
| The authors on the wider threshold | "Widening the approval envelope from p25 to p50 was associated with higher automation yield and improved downstream validation, while safety outcomes remained stable"; also "reducing friction at validation stages". No values before the change. | pp. 8 and 10, sections 4.2 and 5.5 |
| The aim of saving review time and effort | RADAR "is intended to reduce time spent waiting for review and reduce review effort for eligible diffs"; reducing wall time "can prevent low risk diffs from competing with higher risk diffs for reviewer attention" | p. 9, section 4.3 |
| The authors on accountability and ownership | Automation combined with policy to scale review "without removing accountability"; author criteria ensure diffs come "from engineers who have established context and accountability"; higher risk diffs go to reviewers "with clear ownership" | pp. 2, 3 and 5; sections 2.1, 2.5, 2.7.3 |
| Code improvement as a share of changes | "code improvement activities including refactoring, dead code removal, and complexity reduction account for over 14% of diffs [14], and RACER automates many of these tasks" (figure from an earlier paper). "The scaling pressure is visible in product areas with high diff volume." | p. 9, section 5.3; p. 3, section 2.5 |
| Changes that skip the risk score | Deterministic codemods: "Per-diff AI review: No", "DRS gating: No"; they "bypass the ACE pipeline entirely". OrgA "effectively" bypasses DRS gating for bot diffs. | p. 6, Table 1 and Figure 3; p. 5, section 2.7.4 |
| Denominators of reverts and incidents | Table 4 states both reverts and PIs "out of RADAR reviewed diffs"; Table 3 defines both as counts over landed diffs. | p. 8, Tables 3 and 4 |

## Derived calculations

Repository computations from the paper's printed values; indicative only.

- Landed share: 331,720 / 535,290 = 62.0% of RADAR-reviewed diffs were landed by
  RADAR. This is a cumulative share; the 60.31% approve rate is a share of
  eligible diffs over an undefined recent window ("L7"), so the two are not the
  same quantity.
- Rate ratios: one third is a 67% lower revert rate and one fiftieth a 98% lower
  PI rate than non-RADAR diffs, on undisclosed denominators.
- "Over 330% reduction" in median time to close: if it means that the human
  median is 4.3 times the RADAR median (a 330% excess), the RADAR median is about
  1 / 4.3 = 23% of the human median, a reduction of about 77%. That reading is
  the repository's; the paper does not say which quantity it reports.
- "35% reduction" in median wall time: the RADAR median is 0.65 times the human
  median, if the reduction is relative to the human median.
- Combining the motivation figures: 2.059 × 1.51 = 3.11, so significant lines of
  code landed per developer per month would be about 3.1 times the prior year,
  if the "per human landed diff" and "per developer" populations were the same
  (the paper does not say). This is an author-side quantity, not content per
  reviewer.
- Figure 1b, read off the figure: about 121 / 151 = 80% of the current-year
  index is shown as AI, against the text's 80%+ of the increase (which would be
  about 0.8 × 51 = 41 index points).

## Source-author interpretation

Abstract conclusion (p. 1, PDF version): "Risk-aware layered automation can
materially reduce review bottlenecks created by AI-driven code growth without
compromising production safety during incremental rollout."

The authors read the motivation figures as a capacity gap: "These trends
indicate that code creation has accelerated, while review remains constrained
by human attention and calendar time." (§2.5, p. 3); the Figure 1 caption says
the fall in timely review is "indicating that review capacity is not keeping
pace with code creation" (p. 4). They read RQ1 as showing that "automation can
absorb a portion of routine diff volume without requiring a proportional
increase in human reviewer capacity" (§4.1, p. 7), RQ2 as showing that the
relation between threshold and safety "is not linear" (§5.5, p. 10), and RQ3
as suggesting "that automation removes a genuine bottleneck rather than merely
accelerating already-fast diffs" (§5.5, p. 10). The conclusion (§7, p. 11)
says the threshold relaxation "increased automation yield without degrading
safety". RADAR is framed as replacing, not supporting, human review for the
eligible subset: "it identifies diffs where human review can be safely
replaced by automated validation" (§5.1, p. 9). Future work: "Future work
should study longer-term effects on review backlogs, defect escape rates"
(§7, p. 11).

## Repository interpretation

At one firm, the firm's own telemetry shows more code per landed human diff and
more diffs per developer, mostly attributed to agentic AI, alongside a falling
share of diffs reviewed within a day. These are author-side output measures and
a receiving-side timeliness measure. The paper gives no count of reviewers and
no content per reviewer, so the volume each receiver must take in is not
observed, and the timeliness series is elapsed time, not checking effort.

RADAR hands checking to automation for a selected subset. Human diffs, AI codemods and
RACER runbooks are chosen by a model trained to predict production incidents and by
scope, human diffs also by author experience. Deterministic codemods with blanket
approval skip both that model and the automated review of each diff; they are vetted
once, as a kind of change (§2.7.2, Table 1, Figure 3). One organisation in effect skips
the model for bot diffs (§2.7.4, although §2.8 gives it thresholds). The paper gives no
numbers for these two groups. For the diffs that the model selects, lower revert and PI
rates are what the selection alone predicts, whether or not automated review checks as
well as a human reviewer would. The paper has no comparison of comparable diffs reviewed
by RADAR and by people. The elapsed-time results compare RADAR-handled diffs with
human-reviewed diffs, which differ in risk and kind, and the 330% figure cannot be read
as printed. The threshold change is reported only with values after the change. The
claims about safety at scale and knowledge transfer rest on undisclosed denominators and
on an analysis that is not shown.

The paper is therefore informative about what a firm did when it judged its
review capacity short, and less informative about whether the substitute
supplies the checking and ownership functions. Self-evaluation by the builders
and operators of the system, with no released data, limits all of it.

## Hypothesis cards this source bears on: HUM-3

Judgments against [the HUM-3 card](../../research/hypotheses/HUM-3/card.md);
provisional, for the matrix update of AC-6. No matrix row, verdict or strength
is set here.

| Part or rival | Direction | Finding and locator it rests on |
| --- | --- | --- |
| Part 1, premise (volume per receiver) | Cannot distinguish (indirect) | Author-side content and counts rise (significant lines of code per human landed diff +105.9%, diffs per developer per month +51%, 80%+ of the increase attributed to agentic AI; abstract, §1, Figure 1a to 1c). Both point in the direction the premise predicts, but neither is per receiver: no reviewer count is given, and "an output count per author is not content per receiver". RADAR then removes part of the volume from human receivers, by an unreported amount. This is the class of evidence the card treats as `Cannot distinguish` for Faros (P-2025-11). The attribution method and the definition of "significant" are not stated. |
| Part 2, mechanism: response "waits longer" | Cannot distinguish (indirect) | Share of diffs reviewed within 24 hours falls (Figure 1d, about 85% to about 68%, read off a figure with no printed number); thousands of pending reviews in some groups (§1, anecdotal). These are elapsed waiting measures, not scaled to content per receiver, with no active checking time. They do not fit the card's "fifth outcome" (volume absorbed without longer waiting) at firm level, but the timeliness series is not tied to any measure of volume per receiver, so it cannot show that comprehension is the limit. |
| Part 2, mechanism: response "hands checking to automation" | Cannot distinguish (indirect) | RADAR is such a hand-off: bot diffs land with no human review, human diffs land with deferred or no human review (§2.8, §2.9). The paper presents it as a response to the review gap (§1, §2.5). The card warns that classing an observed practice as one of the four responses after the fact is not a test, and the hand-off is not related to volume per receiver. |
| Part 2, responses "checks less deeply" and "displaced work" | Not applicable (not measured) | No depth of checking, active review time or hours are reported. Diff review wall time includes waiting. |
| Part 2, distinguishing prediction 1 (content, not count) | Not applicable (not measured) | Size and count both rise (Figure 1a, 1b); no response is related to either at equal levels of the other. |
| Part 2, distinguishing prediction 2 (active checking time per unit of content against size) | Not applicable (not measured) | No active checking time. |
| Part 2, distinguishing prediction 3 (self-check without a handoff) | Not applicable | The paper concerns review by others and by automation. |
| Part 2, distinguishing prediction 4 (stronger where machine checking is thinner) | Cannot distinguish | One setting with "high automation coverage for testing and rollout" (§6.1); no contrast across levels of machine checking. A decline in timely review there is compatible with the card but does not test the gradient. |
| Part 2, later understanding and detection | Not applicable (not measured) | Knowledge transfer is asserted in §5.5 without a shown analysis; no later understanding or detection measure. |
| Part 3, remedy 2 (automated tests or checks before handoff) and remedy 4 (AI tools for the receiving role) | Cannot distinguish (indirect) | RADAR combines both: deterministic validation and CI checks, and an LLM reviewer that accepts or rejects. Lower revert (one third) and PI (one fiftieth) rates than non-RADAR diffs (Table 4) and lower elapsed times than human-reviewed diffs (Table 6) are favourable to the remedy, but the comparison is between diffs selected by a PI-risk model, author experience and scope and all other diffs; denominators, periods and intervals are not given; the 330% figure cannot be read as printed; later understanding, ownership and total cost are not measured; the knowledge-transfer claim is unsupported by a shown result. The card's test, against the unchanged AI-assisted workflow on intake time with later understanding or detection, is not made. |
| Part 3, remedy 3 (AI-written summary) | Not applicable | ACR also gives comments to authors and reviewers (§2.4), but that use is not evaluated. |
| Part 3, remedies 1 (smaller batches) and 5 (verification returned to the author) | Not applicable | Not studied. Deferred review makes the author's own checks and on-call duty carry more weight (§2.7.3, §2.9), but this is a design statement, not an outcome. |
| ALT-1 (adequate capability or working substitute) | Cannot distinguish; results point both ways | Against ALT-1 at firm level: the authors state that capacity was adequate historically and is now short (§1), with falling timely review and backlogs. For ALT-1 within the eligible subset: a substitute that the firm runs at scale with lower revert and PI rates than other diffs. ALT-1 needs the substitute to be observed supplying the function, including understanding and ownership; the safety proxies come from selected diffs, and ownership is not measured. |
| ALT-2 (transitional adaptation) | Cannot distinguish (not measured) | RADAR is an adaptation, and the threshold was relaxed over time, but the paper does not report whether timely review or backlogs recovered after RADAR, nor over what period. |
| ALT-3 (task mix, counting) | Cannot distinguish | "Significant" lines of code is undefined, the attribution of the increase to agentic AI is unexplained, and whether diffs per developer include agent-generated diffs (RACER lands about 3,000 a week, §2.2) is not stated. Changed counting or task mix (many small agent diffs of dead-code removal and refactoring) could explain part of the rise. |
| ALT-5 (selection, concurrent change) | Cannot distinguish; ALT-5 predicts the safety result as well as remedy efficacy does | Eligibility selects lower-risk diffs by construction (DRS, author, scope), the authors state that diffs were not randomly assigned and that eligibility and composition changed during rollout (§6.3), and that onboarding, model behaviour or validation rules may have changed with the threshold (§6.3). No comparison of like diffs is given. The source neither shows the effect shrinking under a better comparison nor rules that out. |
| ALT-6b (insufficient incremental value of the remedy) | Cannot distinguish | Benefits are elapsed-time reductions and proxy safety rates on selected diffs; costs of building and running RADAR, deferred reviews, human rejections in the landing delay and any loss of understanding are not reported. §6.2: throughput metrics "do not quantify the marginal value of replaced reviews". |

**Source hypothesis comparison.** HUM-3 part 1 predicts more new content per
receiver under AI use; ALT-3 and ALT-5 predict that counting or concurrent
change explains the rise. The source shows author-side rises at one firm and a
falling share of timely reviews, which all three accommodate, and gives no
receiver count. For the remedy, HUM-3 part 3 predicts a benefit only for
checkable representations without loss of later understanding; ALT-5 predicts
lower incident rates among diffs selected as low-risk with no effect of the
review itself. The observed lower revert and PI rates for selected diffs fit
both, and the source has no comparison that separates them. ALT-1 gains
something within the eligible subset (a substitute operates at scale) and
loses something at firm level (the firm reports a capacity shortfall).

## Source strength

- Source kind: study (preprint; first-party deployment report; not peer
  reviewed as far as the text shows).
- Design (studies), per named result:
  - motivation figures (volume, size, timely review; §1, §2.5, Figure 1):
    descriptive, year over year, no comparison group;
  - RQ1 revert and PI rate ratios (Table 4): observational comparison of
    selected against unselected diffs, without controls;
  - RQ2 threshold change (Table 5): descriptive (values after the change only;
    the paper calls it an observational before-after comparison);
  - RQ3 elapsed times (Table 6): observational comparison, called a
    "difference in differences style comparison" with the model not specified;
    no design can be checked from the text.
- Selection: Major concern. Diffs enter RADAR through eligibility rules built
  to select low-risk diffs (DRS, author role and tenure, scope, track record of
  runbooks), and the outcome comparisons set them against all other diffs
  (§2.7, Table 4, Table 6). Which organisations, periods and diffs are in each
  denominator is not stated.
- Confounding: Major concern. No adjustment for diff risk, size, type or
  author is reported for Tables 4 or 6; the RQ3 model is "not" fully specified
  (§3); concurrent changes in onboarding, model behaviour and validation rules
  are acknowledged for RQ2 (§6.3); the motivation series are year-over-year
  descriptives with no control for other changes.
- Measurement validity: Major concern. Reverts and PIs are proxies the authors
  say "do not capture all forms of harm" (§6.2); the revert denominator is
  inconsistent between Tables 3 and 4; "over 330% reduction" is not a possible
  reduction; "significant lines of code" and "L7" are undefined; the
  attribution of growth to agentic AI is unexplained; elapsed times include
  waiting; the human/AI boundary is blurred, as §6.2 says; the knowledge-transfer
  claim has no shown measure.
- Precision and reported uncertainty, per named result: motivation figures,
  Major concern (no uncertainty); Table 4 rate ratios, Minor concern (Fisher's
  exact test p-values only, printed with exponents lacking a minus sign; no
  interval or counts); Table 5, Major concern ("do not report statistical
  tests"); Table 6, Major concern (no interval, standard error or test).
- Conflict of interest: Minor concern. Funding and conflict of interest are not
  stated: no funding, acknowledgement or conflict statement was found on the
  title page, in the author's-address note, in sections 1 to 7 or after the
  references of the v2 PDF (read 2026-12-21). A vendor or sponsor link of the
  rubric's kind is not established from the paper: all 31 authors give Meta as
  their only affiliation, and the system, its models and the telemetry are
  Meta's own (§6.1), but the paper names no product sold to customers and
  describes RADAR, ACR, DRS and RACER as internal. A press report found by web
  search on 2026-12-21 (Channel Insider, dated 6 August 2026,
  https://www.channelinsider.com/ai/news-meta-muse-code/) states that Meta
  released a terminal-based coding agent in beta; it dates from after v2,
  concerns a different kind of tool from a review and landing system, mentions
  no review feature, and was not opened by the independent reviewer (host
  refused), so it is not relied on for this mark. Meta's own product page was
  not opened. The builders and operators of the system evaluate it on their own
  telemetry; this is recorded under *Facts for the E3 cap*, not as a conflict
  mark.
- Transparency of data, method or code: Major concern. "we cannot provide exact
  dates and do not release underlying diff level data due to privacy and
  confidentiality constraints" (§6.1); the RQ3 model is not specified; the
  network analysis is not shown; counts behind the rate ratios are not given;
  thresholds of one organisation are anonymised (OrgA, OrgB).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row):
  - motivation figures: descriptive; five major concerns (selection,
    confounding, measurement, precision, transparency);
  - Table 4 rate ratios: observational comparison without controls; four major
    concerns (selection, confounding, measurement, transparency), precision a
    minor concern;
  - Table 5: descriptive; five major concerns;
  - Table 6: observational comparison of unspecified design; five major
    concerns.

**Facts for the E3 cap (decision for the maintainer).** The rubric
(`governance/hypothesis-evaluation.md`, "Caps (#181, E3)") says that a study a
vendor runs on its own customers' or users' data is at most `Weak` for any
hypothesis that the result could promote. The facts here: the study is run and
written by 31 authors whose only printed affiliation is Meta, on Meta's
internal telemetry of Meta engineers' diffs and of Meta's own AI agents' diffs;
it evaluates a system Meta built and operates; the data are not released. The
users whose data are analysed are the firm's own engineers, not external
customers. A press report (above; not opened by any independent reviewer)
says that Meta released a terminal-based coding agent in beta in August 2026;
whether it is sold, and on what terms, is not established here. The results
could promote readings favourable to automated review and to agentic code
production: ALT-1 (a working substitute), against the need for a remedy under
ALT-6b, and against part 2 of HUM-3. Whether the cap's wording (a vendor
running a study on its own customers' or users' data) covers a firm studying
its own internal tool on its own employees is not decided here.
Decided by the maintainer on 2026-12-25 (#177): the cap applies to this source
(rubric, *Caps*).

## What the source does not establish

That volume per reviewer, or content per reviewer, rose at Meta; that review
capacity, as opposed to timeliness, fell, or that comprehension limits review;
that RADAR checks diffs as well as human reviewers would, for comparable
diffs; that RADAR lowered reverts or incidents, as opposed to selecting diffs
with fewer of them; any size of change in approve or pass rates from the
threshold change; the size of the time-to-close reduction (the printed 330% is
not interpretable); any active review effort saved; that knowledge transfer or
ownership was preserved; total cost or net value of RADAR; results outside
Meta's monorepo, for diffs that are not eligible, or over a defined period.

## Limitations, conflicts and external validity

Authors (§6.1, p. 10): "Our results focus on low to medium complexity diffs
that are eligible for RADAR automation and are evaluated using Meta specific
workflows". "The selection criteria for eligible diffs may not match other
codebases or other domains, especially where changes are larger, testing is
less reliable, or release practices are less incremental."

Authors (§6.2, p. 10): "Several outcomes are proxies. Time to close and diff
review wall time capture responsiveness and queueing effects but do not
directly measure defect prevention or long-term maintainability." "regressions
may be fixed without a PI, and some reverts may be precautionary. Incident
attribution can also be imperfect when multiple changes land close in time."
"The boundary between AI-generated and human-authored diffs is another
construct threat", because AI assistance may be used in human-authored diffs
(paraphrase of the rest of the sentence).

Authors (§6.3, p. 10): "Rollout expands gradually, eligibility policies
evolve, and the composition of" eligible diffs may shift in complexity or test
coverage over time (paraphrase of the end of the sentence). For RQ3, estimates "depend on
parallel-trend assumptions and stable measurement; we do not provide the full
model specification." "as RADAR absorbs low-risk volume, queue dynamics for
remaining diffs may change, and some measured improvements may include these
second-order effects."

Further limits recorded by this review: inconsistent statements of design (§2.9 against
§3 and §6.3); the 330% figure; revert denominators; no pre-change values for RQ2; Figure
1b against the text and against Figure 1c; the RQ3 comparator stated two ways; the §4.1
summary box says RADAR "reviewed and landed thousands of diffs" where Table 4 gives
535,290 and 331,720. Funding: not stated. Conflicts: not stated; see *Source strength*.
Data: not released.

External validity: one very large firm with a monorepo, strong testing and
staged rollout, in 2025 to 2026 (dates not given), a firm-specific risk model
and LLM reviewer, and eligibility limited to low- and medium-complexity diffs.

## Differences found in review against the screening record (Candidate Register H43)

Recorded against the H43 record of
`governance/reviews/issue-177-2026-12-21-hum3-candidates.json`, read on
2026-12-21.

1. Page count: the record says "9 pages"; the PDF has 11 pages (pdfinfo; the
   `file` utility reports 9). The sha256 prefix matches.
2. p-values: the record gives "p < 1e-16 and p < 1e-6 as printed in Table 4";
   the printed exponents are 16 and 6 with no minus sign.
3. Figure 1d: the record says it "shows a normalised decline; no number is
   printed". No number is printed, but the axis is labelled "% of Diffs", not a
   normalised index; the bars read about 85% and 68%.
4. Figure 1b shows about 80% of the whole current-year volume as AI, while the
   text says 80%+ of the increase; the record does not note this.
5. Table 5 reports no values before the threshold change, and its safety rows
   repeat the cumulative ratios of Table 4; the record reports the 60.31% and
   26.31% as results of the relaxation without noting the missing baseline.
6. Denominators: Table 3 defines reverts over landed diffs, Table 4 "out of
   RADAR reviewed diffs"; no counts are given. Not noted in the record.
7. RQ3 comparator: §3 describes AI-generated diffs "as RADAR coverage
   increases"; Table 6 and the abstract compare with human-reviewed diffs. Not
   noted in the record.
8. §2.9 says the paper reports "controlled experiments"; §3 and §6.3 say diffs
   were not randomly assigned. Not noted in the record.
9. The record's expected direction for part 1 is "Supports ... per author (not
   per receiver)"; this brief judges part 1 `Cannot distinguish`, because the
   card treats per-author output without receiver counts that way (P-2025-11).
10. The record does not mention RACER's figures (about 3,000 diffs a week, 59%
    landing without human revisions), the DRS recall example, the author
    eligibility rule (more than 10 diffs in the past year), or that landed
    human diffs may still receive a deferred human review, so "landed by RADAR"
    is not "never reviewed by a person".
11. The abstract on the arXiv page and in the PDF differ ("during incremental
    rollout"; "increased" against "resulted in").
12. The record's statement that the paper shares authors and setting with H44
    and H46 was not checked here.

The other figures in the record (105.9%, 51%, 80%+, 535,290, 331,720, 25K,
one third, one fiftieth, 60.31%, 26.31%, "over 330%", 35%, footnote 2, §5.5)
match the original.

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (premise, mechanism and remedy), each `Cannot distinguish`
  when added, and a sentence in the card's matrix update. State on 2026-12-28,
  after every row was labelled again and the remedy part was divided (#236):
  premise: `Consistent` (`neighbour, ALT-3, ALT-5`) / `Weak`; mechanism:
  `Not informative` (`no-exposure`) / `Weak`; remedy, AI tools for the receiving
  role: `Consistent` (`neighbour, ALT-6b`) / `Weak`; occurrence part (pull
  requests per available reviewer; one firm): `Not informative` (`no-measure`) /
  `Weak`. The matrices hold the current labels; the judgments on this card
  elsewhere in this brief are those made at intake and are not changed here. The
  register is a non-resetting `Current use` path.
- `REFERENCES.md`: bibliography entry added in #177 intake batch 1 by the
  calling session. No report, README, map, protocol or attribution use.

**TST-2 on 2026-12-31,** after every row of its matrix was labelled again (#236, step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-tst2-labelling.md)):
`Consistent` (`neighbour, ALT-5`) / `Weak`. The row is new. The matrix holds the current
label, and what this brief says elsewhere of TST-2 is history. The register is a
non-resetting `Current use` path.

## Repository integration audit

- Source ID and exact version: P-2026-33, arXiv 2605.30208 v2 (12 June 2026),
  PDF sha256 prefix `d7f6d4efe25fbf53`, read 2026-12-21.
- Search on 2026-12-21 at base `80db487`: "2605.30208", "RADAR", "Risk Aware
  Diff", "Low-Risk Code Review", "Diff Risk Score", "Mockus", "Nagappan",
  "Canahuati", "P-2026-33" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `research/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
  `GLOSSARY.md` and `DOCTRINE.md`: no hits. The #177 search records under
  `governance/reviews/` mention candidate H43.
- Claim-to-source trace: no report, README, protocol or register claim uses the
  source; the material uses are the registry row, the primary index entry and
  the `REFERENCES.md` entry.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #177 AC-6 intake batch 1 source-reviewer (Claude Opus 5.5,
  `claude-opus-5-5`).
- Independent reviewer: a different model in a clean session without
  the author's notes, opening the original.
- Review 1 (Claude Sonnet 5.5, `claude-sonnet-5-5`, head `0a29fb6`):
  **Corrections required**; [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-1-part-b.md).
  Its findings are applied in this text, except those that the batch 1
  implementation record lists as not changed; where a fix was applied with a
  difference, the batch 1 implementation record says so.
- Review 2 (Claude Sonnet 5.5, head `101505d`): **Corrections required**; its
  findings are applied;
  [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-2-part-b.md).
- Review 3 (short check, Claude Sonnet 5.6, `claude-sonnet-5-6`, head
  `b707a3e`): **Confirmed**;
  [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-3.md).
  Review 3 listed no wording observation on this brief that was left unapplied.
- Final verification (2026-12-25): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
