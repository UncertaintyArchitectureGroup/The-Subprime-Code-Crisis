+++
source_ids = ["P-2026-04"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["README.md", "report/01_the_illusion.md", "report/02_broken_mechanics.md", "report/appendices/mechanism-hypotheses.md", "REFERENCES.md"]
+++

# Chen–Stratton: AI adoption and firm software production

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and one passage that was wrong, imprecise
or out of date is corrected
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

## Final verification proposal — 2026-12-31, #236 (step 6): pull requests merged after assistant adoption

This section supersedes the state sentences of the dated sections below. The
review of the source is the section of 2026-11-29 that follows.

- **Trigger.** The source is unchanged: the 19 November 2026 edition, read in the
  two maintainer-supplied copies named under *Object read, provenance and limits*.
  `fion.ac` is refused by the egress proxy, so whether a later edition is
  served was not checked. What changed is this brief. It gave the estimates of
  pull requests merged after agent adoption and left out those after assistant
  adoption: it had the month-16 coefficient of App. Figure A13A, without its
  baseline mean, and not the sentence of §4.3 on assistants. A labeller of the
  COD-1 rows asked for that baseline. A change to a brief that repository text
  relies on, with the source unchanged, is Flow D.
- **Added.** The sentence of §4.3 (p.31) and the printed values of App. Figure
  A13A (p.81), in *Assistants* under *Published estimates and reproduced
  calculations* and in the row A13 of the figure inventory.
- **Not changed.** Every other finding, quotation, number and locator; the
  strength checklist, whose marks cover the event-study estimates of both tools.
- **Uses.** `README.md`, Chapters 1 and 2 and `REFERENCES.md` name no estimate of
  merged pull requests and state the coding and completion estimates for agent
  adoption; nothing in them changes. The two entries of the hypothesis register on
  this source (*E-CHEN-STRATTON* and comparison *C2*) said that merged pull
  requests rise less than pull requests opened; both now say that this is after
  agent adoption and give the assistant values. The claim-to-source trace and the
  protocol outcome (**No protocol change**) are in the implementation record,
  *Integration audit trace*.
- **States.** Evidence review stays **Reviewed brief**. Integration audit is
  proposed as **Verified** with `Last verified` 2026-12-31, in the same pull
  request as the change
  ([same-PR final verification](../../governance/status-model.md#same-pr-final-verification);
  [implementation record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling-implementation.md)).
  It stands only if an independent review confirms the head that carries it.

## Flow C re-review against the 19 November 2026 edition — 2026-11-29, #158 (part 2)

**Current state.** This section is the current review of P-2026-04. It
supersedes the dated sections below, which are history. The registry citation
names the 19 November 2026 edition (changed in PR #161, #158 part 2, which kept
the source at Needs re-review / Needs re-verification / — as the evidence-state
transition gate requires for a changed identity). On 2026-11-30 (#158,
Chen–Stratton final verification) the maintainer supplied the PDF itself; its
text matches the extract this re-review was written from, and its event-study
plots were inspected (see *Pre-period evidence* below). With the plots read and
every use re-checked, this change proposes **Evidence review = Reviewed brief /
Integration audit = Verified / Last verified = 2026-11-30** under the same-PR
final verification rule (`governance/status-model.md`); the state stands only
if independent review confirms this head. The front-matter
`independent_review = "Confirmed"` is set on the head under review, as that
rule requires; until the review is recorded it is the author's proposal, not a
review outcome. Also on 2026-11-30, at the maintainer's request, every other
figure and table of the PDF was read; see the
[figure and table inventory](#figure-and-table-inventory-19-november-2026-edition-pdf-read-2026-11-30), three of whose readings qualify current uses (corrected
in the same change) and lists follow-ups for cards that do not use the source's other
figures.

### Object read, provenance and limits

- **Object.** Fiona Chen and James Stratton, *Artificial Intelligence in the
  Firm: Bottlenecks in Software Production*, Job Market Paper. Title page:
  "Current: November 19, 2026", "First: January 7, 2026". Both authors list
  Harvard. This is the edition the canonical URL serves (see the #146 and #158
  part 1 notes below).
- **Provenance.** Two maintainer-supplied copies. (1) The **byte-level copy**:
  a PDF uploaded by the maintainer in a zip archive on 2026-11-30 ("Бери
  архів"), file `jellyfish.pdf`, SHA256
  `56cdeb6df4f0da8777bdbd13cbdc1489ff0c3143fb3926b89c0afb1bed3c6bb9`, 122
  pages, producer pdfTeX, CreationDate 2026-11-20 02:00 UTC, title page
  "Current: November 19, 2026". `fion.ac` is still refused by the egress proxy,
  so the copy is identified by content, not compared with the server's file.
  (2) The **text extract** supplied on 2026-11-29, from which the re-review was
  written: SHA256
  `dbd7eea48b51c6f2b89612e0459b3c7013ad024110c2a06d4f43318b7e0fb32e`, 5,646
  lines. A `pdftotext -layout` extraction of the PDF was compared with it: the
  same 50 printed event-study coefficient lines ("Baseline mean …, β12/β16 …,
  Pooled β …") in identical wording, the same counts of the key strings
  (title-page dates, 720,542 workers, 655 firms, 445M work events, "1.99 days,
  or 56.1%", "1.67 days, or 59.9%", "displayed in the results", 79.1%, 23.3%,
  30.7%, "−15.6% to 10.5%", 0.552, 2.91), and the same numbers; the remaining
  differences are layout and the rendering of mathematical notation. The
  extract is therefore a text rendering of this PDF. Both also match what #146
  and #158 part 1 recorded from pages 1–32 of the served edition. No original
  is redistributed.
- **Locators** are the printed page numbers of the PDF, the same as in the extract (pp.1–122; main text
  pp.1–48, figures pp.49–58, tables pp.59–64, appendices C–G pp.65–112,
  references pp.113–122).
- **Plots.** The text extract has no plots; the PDF does. The event-study
  figures the repository relies on (Figures 3, 4, 5 and 7, pp.51–53 and 55;
  App. Figures A12, A13, A14 and A16, pp.80–82 and 84) are vector graphics.
  Their pre-period coefficients and 95% intervals were read from the plotted
  coordinates (rendered with `pdftocairo -svg`, scaled to each panel's axis
  ticks) and checked visually on 200–600 dpi renders. Each panel's plotted
  end-of-window coefficient and interval reproduce the printed β12 or β16 and
  ±1.96 × its printed SE (for example Figure 7A: plotted 1.99, interval 0.73 to
  3.26; printed 1.99, SE 0.64), so the readings are accurate to about ±0.01 of
  the axis unit. Every other figure and table, including the heterogeneity
  figures (A21–A28) and Figure A7, is read in the
  [figure and table inventory](#figure-and-table-inventory-19-november-2026-edition-pdf-read-2026-11-30) (2026-11-30). Mathematical notation is
  rendered in Unicode italics.
- **Funding and relationships.** Unchanged in kind: Stripe Economics of AI
  Fellowship; Harvard Kennedy School's Stone Program; Schmidt Sciences AI at
  Work; Jellyfish data partnership. "The manuscript was reviewed by the data
  partner solely to verify that it does not disclose proprietary information"
  and was "not reviewed for its scientific content" (title page). Working paper;
  journal acceptance or completed peer review not established. No misconduct is
  implied.
- Data and code were not obtained; arithmetic below uses printed values.

### What changed from the 4 August edition

| Item | 4 August 2026 (reviewed 22 October 2026) | 19 November 2026 (this review) |
| --- | --- | --- |
| Length and structure | 78 pages; model in §5 and App. G; review results Figures 11–13 | 122 pages; model §3; effects §4; review bottleneck §5; model estimation and simulations §6 |
| Sample | 718 firms; 725,938 workers; January 2021–March 2026 | **655 firms; 720,542 workers; January 2021–August 2026** (§2.1.1, p.9; Table 1, p.59). Firms must have both Jira and GitHub data (§2.2, p.12) |
| Activity records | 200.9M commits; 49.1M PRs; 68.3M Jira issues; 21.3M calendar events | 297.6M commits; 54.1M PRs; 73.1M issues; 20.3M calendar events (192 firms, 29.3%) (Table 1) |
| Roles | 55.2% software engineering among 372,912 workers with a role | 76.6% software engineering, from HR titles or LinkedIn (Table 3, p.61) |
| Statistic in the text | Pooled post-period coefficients (this brief's table) | **Month-12 coefficients** for agents (and, per the text, for assistants): "For comparability across the two tools, the estimates we report in the text are the coefficients twelve months after adoption." (§4.2, p.29). Figures print the end-of-window coefficient and the pooled coefficient with SEs |
| Agents, PR submission-to-merge | Pooled +3.45 days (SE 1.60) on 7.03 days, ≈ +49.1% | Month 12 **+1.99 days (SE 0.64) on 3.56 days, 56.1%**; pooled +1.09 (0.35), ≈ +30.6% (Figure 7A, p.55) |
| Waiting and active review | Not reported separately | **New:** time to first non-author human comment +1.67 days on 2.78 (59.9%); first comment to merge +2.33 days on 3.98 (58.5%) (§5.2, p.37; Figure 7C) |
| Formal change requests | Pooled +11.84 pp (1.01) on 13.00% | Month 12 +1.07 pp on **2.77%** (38.5%), "marginally insignificant" (§5.2, p.37) |
| Comments | Comments per PR pooled +0.58 (0.11) on 1.66 | Comments per PR month 12 +0.629 on 1.63 (38.6%); share of PRs with a comment +4.61 pp on 35.17% (13.1%), "marginally insignificant" (pp.37–38) |
| Reviewer participation | Workers reviewing ≥1 PR: +4.14 pp (1.28) on 29.42% | **Not reported** |
| Coding (agents) | Pooled lines +29.8%, commits +20.2%, PRs +22.8% | Month 12 lines +44.0% ("marginally insignificant"), commits +36.0%, PRs +35.7%; pooled ≈ +22.6%, +15.1%, +16.4% |
| Completion (agents) | Pooled issues +0.12 (0.17) on 3.67, ≈ +3.3% | Month 12 issues +0.35 (0.22) on 2.55, 13.7%, "marginally insignificant" (§4.5) and "borderline significant" (§1); pooled +0.16 (0.12), ≈ +6.3% |
| New outcomes | — | PRs merged (App. Fig. A13), Jira bug reports (A12), backlog size (Fig. 7B), calendar activity (A20), heterogeneity (§5.4, A21–A28), IV per adopter (A8) |
| Interviews | 17 (main text) versus 21 (appendix) | 21 in both (§2.1.3, p.11; App. C, p.65) |
| AI review tools | Near 80% of firms by March 2026 | 79.1% of firms by July 2026; 23.3% of comments and 10.8% of PRs AI (§5.3, p.39) |

The two editions differ in sample, period, statistic and, for merge time, a
baseline that halves (7.03 to 3.56 days) under the same outcome name. The text
does not explain the baseline change. The editions' figures are therefore not
interchangeable, and the 4 August figures stay below only as dated history.

### Research question, design and identification

The question is unchanged: how firm adoption of AI coding assistants and agents
relates to code output, final software output, employment and code review.

- **Design.** Firm-month staggered difference-in-differences event study with
  two-way fixed effects, time-varying controls for baseline firm size and months
  since onboarding to Jellyfish, firm-clustered standard errors, month −1 as
  reference, 8 pre-periods, 16 post-periods for assistants and 12 for agents,
  binned tails (§4.2, pp.28–29). The sample for each tool is the firms that adopt
  it in the window: not-yet-adopters are the comparison group.
- **Exposure.** Firm adoption date: earliest seat activation (Copilot, Cursor)
  for assistants; earliest Claude Code API or GitHub agent signal (bot accounts,
  commit and PR-body signatures) for agents (§2.4, pp.15–16; App. F.1). The
  agent estimate is an increment on top of assistants. Measured take-up 12
  months after agent adoption is 35.30% of baseline coders (Figure 2D, p.50); the
  authors call firm and worker take-up lower bounds.
- **Outcomes** are firm totals divided by engineers active in Jellyfish in that
  firm-month (Figure 3 notes, p.51), not per labor-hour. Merge-time outcomes are
  means over merged PRs (Figure A22 notes, p.90).
- **Identification.** "absent adoption, earlier- and later-adopting firms would
  have followed similar trajectories" (§1, p.3). Adoption is **not
  randomized**. Larger firms adopt earlier for both tools (Table 4, p.62); for
  agents, digital service operators adopt earlier and software-as-input firms
  and older firms later. The authors motivate timing by procurement length and
  argue that remaining confounders would bias estimates upward and similarly
  across outcomes (pp.29–30); the second point is an argument, not a test.

**Pre-period evidence.** The authors say they assess parallel trends "by
examining pre-period coefficients, displayed in the results" (p.30). The only
numeric or stated pre-trend checks are for **agent lines of code**: alternative
DiD estimators "all show flat pre-periods" (§4.4, p.32; App. Fig. A7A), and a
balanced panel with never-adopters gives 73.8% "with no evidence of pre-trends"
(p = 0.624; §4.4, p.32). Worker take-up is near zero before adoption (p.17). No
pre-trend test or statement is given in the text for completion, employment or
any review outcome; their event studies plot pre-period coefficients from month
−8, read here from the PDF (table below). Figure 7C–D shows only the month-12
coefficient, so time in backlog, active review time, change requests and
comments have **no pre-period information at all**.

*What the plotted pre-periods show (PDF, inspected 2026-11-30).* Coefficients
for months −8 to −2, relative to month −1 (= 0), with plotted 95% intervals;
"excl. 0" marks an interval that excludes zero. Values are read from the plot
coordinates, rounded.

| Figure (page) | Outcome, tool | Months −8, −7, −6, −5, −4, −3, −2 | Pattern |
| --- | --- | --- | --- |
| 7A (p.55) | Submission to merge, days; agents (baseline 3.56; β12 +1.99) | −0.42 [−1.22, 0.38]; −0.42 [−1.15, 0.31]; −0.47 [−1.11, 0.18]; −0.54 [−1.06, −0.02] excl. 0; −0.35 [−0.79, 0.08]; −0.35 [−0.64, −0.06] excl. 0; −0.15 [−0.31, 0.02] | **All seven negative, drifting upward toward adoption**: about −0.4 to −0.5 days at months −8 to −5, −0.35 at −4 and −3, −0.15 at −2; two of seven intervals (months −5 and −3) exclude zero. Month 0 is +0.19 [0.05, 0.34] |
| 7B (p.55) | Backlog size; agents (baseline 0.51; β12 +0.51) | −0.03, −0.02, −0.01, −0.02, −0.01, −0.01, −0.02; every interval includes zero (widest −0.09 to 0.04) | Flat near zero |
| 3B (p.51) | Added lines; agents | −257, +404, −21, −20, −122, −36, +27; every interval includes zero | Flat, noisy (no drift) |
| 3D (p.51) | Commits; agents (baseline 26.43; β12 +9.51) | −1.70, −0.89, −0.45, −1.31, −0.65, −0.57, −0.11; every interval includes zero | Negative, drifting upward (about +0.19 per month) |
| 3F (p.51) | PRs opened; agents (baseline 4.83; β12 +1.73) | −0.10, −0.03, +0.08, −0.12, +0.01, +0.01, +0.04; every interval includes zero | Flat |
| 4B (p.52) | Jira issues resolved; agents (baseline 2.55; β12 +0.35) | −0.15, −0.10, −0.06, −0.07, −0.04, +0.04, −0.03; every interval includes zero | Mostly negative, drifting upward (about +0.02 per month) |
| 5B (p.53) | Log engineering employment; agents | 0.00, −0.01, −0.02, −0.01, −0.01, −0.01, 0.00; every interval includes zero | Flat |
| A12B (p.80) | Jira bug reports; agents (baseline 1.09) | −0.07, −0.06, −0.07, −0.05, −0.02, −0.01, 0.00; every interval includes zero | Negative, drifting upward |
| A13B (p.81) | PRs merged; agents | −0.01, +0.03, +0.10, −0.07, +0.03, +0.04, +0.04; every interval includes zero | Flat |
| A16B (p.84) | Log LinkedIn employment; agents (β12 +0.04) | −0.021, −0.018, −0.015, −0.013, −0.011, −0.007, −0.004; every interval includes zero, upper bounds 0.000–0.005 | Steady upward drift that continues after adoption |
| 3C (p.51) | Commits; assistants (baseline 18.55) | −1.84, −2.29, −2.02, −1.46, −1.14, −1.29, −0.21; five of seven intervals (months −8, −7, −6, −5, −3) exclude zero | Clearly negative, then near zero at −2 |
| A14A (p.82) | Submission to merge, days; assistants (baseline 3.95; β16 −0.44) | +0.22, +0.42, −0.07, +0.33, +0.11, +0.23, +0.33; every interval includes zero | Mostly positive; post-period coefficients then turn negative |

Assistant lines, PRs, issues, epics, employment and bug reports (Figures 3A,
3E, 4A, 4C, 5A, A12A) and agent epics (4D) show no pre-period interval that
excludes zero and no marked drift (assistant PRs are slightly negative from month
−8 to −3, every interval including zero).

*What this means for the uses.* (1) **Merge time (7A).** The pre-period is not
flat: every coefficient is below the reference month and they rise toward it,
with two of seven intervals excluding zero. No joint pre-trend test is printed
for this outcome. If the pre-adoption drift simply continued (an unweighted
linear fit to the plotted pre-period points, this review's illustration only,
ignoring the coefficients' covariance), it would account for about 0.5 to 0.75
days of the 1.99-day month-12 estimate, roughly a quarter to two-fifths. The
post-adoption rise (about 0.15 days per month) is steeper than the pre-period
drift (about 0.04 to 0.06), so the plot does not reduce the estimate to a
trend; but part of the measured increase may continue a change already under
way, and a causal reading of the merge-time increase is weaker than the
month-12 coefficient alone suggests. The authors argue that remaining
confounders would bias estimates upward (p.30); this drift is in that
direction. (2) **Backlog size (7B)** has a flat pre-period. (3) **Coding and
completion.** Added lines and PRs opened are flat before adoption; commits and
resolved issues drift upward from below zero with every interval including
zero. For resolved issues, a linear continuation of the drift would reach about
+0.26 to +0.30 by month 12, close to the +0.35 estimate, so the completion
estimate is weaker still than its marginal significance suggests; the PR
estimate is not affected in this way. (4) **Bug reports** drift upward before a
null post-period; **engineering employment** is flat; **LinkedIn employment**
rises steadily before and after adoption, so its +0.04 month-12 coefficient
looks like a continuing trend. (5) The 4 August edition's plots also showed
agent pre-period estimates below zero rising toward the reference period; the
19 November edition shows the same for merge time, commits and issues, not for
PRs opened. (6) **Raw descriptives (added 2026-11-30, [inventory](#figure-and-table-inventory-19-november-2026-edition-pdf-read-2026-11-30)).** In
App. Figure A6, adopters' own average merge time is slightly lower in months
1–12 after agent adoption than in the eight months before (2.36 against 2.49
days; median 2.15 against 2.21), while comments per PR rise (1.48 to 2.16). The
+1.99-day estimate is therefore a contrast with not-yet-adopting firms, few of
which remain by mid-2026 (Figure 2B), not an observed rise in adopters' own
merge times. This does not refute the estimate, since raw before-and-after
means do not remove calendar-time changes, but it means the uses must call the
increase relative.

### Published estimates and reproduced calculations

Units: per active worker-month unless stated; days for review time. "Month 12"
(agents) and "month 16" (assistants) are the end-of-window coefficients printed
in the figures; "pooled" is the coefficient printed as "Pooled β" beside
them; the paper does not define it (read here as a pooled post-adoption
coefficient; see *Reporting ambiguities*). SEs are as printed. Percentages are `100 × coefficient / baseline`;
intervals are approximate normal 95% intervals from printed rounded values,
holding the baseline fixed. They are this review's derivations, except where
quoted.

| Outcome (agents) | Baseline | Month 12 (SE) | ≈ % (95% interval) | Pooled (SE) | ≈ % (95% interval) | Locator |
| --- | --- | --- | --- | --- | --- | --- |
| Lines of code added | 4,806.06 | +2,113.65 (1,401.59) | +44.0% (−13.2% to +101.1%) | +1,084.59 (715.68) | +22.6% (−6.6% to +51.8%) | Fig. 3B, p.51; §4.3 |
| Commits | 26.43 | +9.51 (3.50) | +36.0% (+10.0% to +61.9%) | +3.99 (1.79) | +15.1% (+1.8% to +28.4%) | Fig. 3D |
| PRs opened | 4.83 | +1.73 (0.58) | +35.7% (+12.3% to +59.4%) | +0.79 (0.28) | +16.4% (+5.0% to +27.7%) | Fig. 3F |
| PRs merged | 4.16 | +1.08 (0.50) | +26.0% (+2.4% to +49.5%) | +0.48 (0.24) | +11.5% (+0.2% to +22.8%) | App. Fig. A13B, p.81 |
| Jira issues resolved | 2.55 | +0.35 (0.22) | +13.7% (−3.2% to +30.6%) | +0.16 (0.12) | +6.3% (−2.9% to +15.5%) | Fig. 4B, p.52; §4.5 |
| Jira epics resolved | 0.14 | +0.02 (0.02) | text 18.0%, upper bound 41.5% | +0.01 (0.01) | coarsely rounded | Fig. 4D |
| PR submission to merge (days) | 3.56 | +1.99 (0.64) | +56.1% in text (+20.7% to +91.1%) | +1.09 (0.35) | +30.6% (+11.3% to +49.9%) | Fig. 7A, p.55; §5.2 |
| Backlog size | 0.51 | +0.51 (0.07) | ≈ +100% | +0.23 (0.04) | ≈ +45% | Fig. 7B |
| Jira bug reports created | 1.09 | −0.06 (0.15) | −5.5% (−32.5% to +21.5%) | −0.02 (0.08) | −1.8% | App. Fig. A12B, p.80 |
| Lines added per PR | 1,208.23 | −221.76 (239.01) | −18.4% (−57.1% to +20.4%) | −128.85 (142.34) | −10.7% | App. Fig. A15B, p.83 |

The authors' own bounds: issues "rule out increases larger than 30.7% on issues
and 41.5% on epics" (p.34). "only about 62.7% of the additional pull requests
opened following agent adoption are merged, well below the 86.1% of pull
requests merged at baseline." (p.31).

**Assistants.** The text gives month-12 values (lines +1,045.9, 30.4%,
"marginally insignificant"; commits +3.11, 16.8%; PRs +0.734, 20.9%; issues
−0.027, −1.5%; epics +0.003, 3.4%; pp.30–34), but the figures print month-16 and
pooled coefficients, so those month-12 values cannot be checked against them.
Printed: lines β16 +1,331.52 (764.52), pooled +929.79 (414.99) on 3,445.28;
commits β16 +4.73 (1.91), pooled +2.35 (1.01) on 18.55; PRs β16 +0.89 (0.36),
pooled +0.51 (0.20) on 3.52; issues β16 +0.04 (0.14), pooled 0.00 (0.08) on
1.80; PR submission to merge β16 −0.44 (0.35), pooled −0.33 (0.23) on 3.95
days (App. Fig. A14A, p.82). "For AI assistants, we do not observe significant
effects on any of these margins" (p.5).

**Pull requests merged, assistants** (added 2026-12-31). "For AI assistants, the
increase in merges is close to the increase in pull requests opened: 0.581
additional pull requests merged per worker-month, or 19.4% of the baseline mean
of 3.00, compared to 20.9% for pull requests opened — roughly 79.2% of the
additional pull requests opened are merged, in line with the baseline rate of
85.4%." (p.31; month 12). Printed (App. Fig. A13A, p.81): β16 +0.72 (0.31),
pooled +0.42 (0.17) on 3.00, that is +24.0% (+3.7% to +44.3%) and +14.0% (+2.9%
to +25.1%), beside +25.3% and +14.5% for PRs opened. The month-12 value of the
text is not printed in the figure. The paper gives no test of the difference.

Significant coding estimates beside a marginally insignificant completion
estimate are **not a test of their difference**. At month 12 the issue upper
bound (30.7%) lies inside the PR interval (+12.3% to +59.4%).

### Review-bottleneck results (§5, pp.36–40)

- **Time to merge.** "By contrast, AI agents significantly lengthen the review
  process, by 1.99 days, or 56.1% of the baseline mean of 3.56 days." (p.37).
  This is **elapsed** time from PR submission to merge, over merged PRs.
- **Waiting time to a reviewer and active review time.** Agents "lengthen both
  the amount of time that code is in a backlog, by 1.67 days, or 59.9% of the
  baseline mean of 2.78 days, and the amount of time in active review, by 2.33
  days, or 58.5% of the baseline mean of 3.98 days." (p.37). Definitions (Figure
  7 notes, p.55): backlog time is "the number of days from when a pull request is
  submitted to its first comment from a human other than its author"; active
  review is "the number of days from that first comment to merge". **Both are
  elapsed calendar time.** "Active review" is the authors' label for the period
  after the first comment, not reviewer labor or hours. Footnote 5: "these
  baseline means do not sum to the overall time to merge baseline mean, because
  they are computed over the subset of pull requests that have at least one
  comment". SEs for these two estimates are not printed; the plotted month-12 95%
  intervals in Figure 7C (read from the PDF, 2026-11-30) are about +0.50 to
  +2.84 days for the wait and +0.77 to +3.88 days for the post-comment time,
  both excluding zero.
- **Change requests.** "the share increases by 1.07 percentage points, or 38.5% of
  the baseline mean of 2.77%, though this estimate is marginally insignificant"
  (p.37). The abstract's "receives more requested changes" rests on a marginally
  insignificant estimate.
- **Comments.** Share of PRs with a non-author comment: "increases by 4.61
  percentage points, or 13.1% of the baseline mean of 35.17%, though this
  estimate is also marginally insignificant" (p.38). Comments per PR: "AI agents
  increase it by 0.629 comments per PR, or 38.6% of the baseline mean of 1.63."
  (p.38); its significance is not stated in the text, but the plotted 95%
  interval in Figure 7D is about +0.20 to +1.06, excluding zero (change
  requests: about −0.40 to +2.54 pp; share with a comment: about −1.38 to
  +10.60 pp, both including zero, matching "marginally insignificant"), and whether bot comments
  are excluded from the comments-per-PR count is not stated (the share measure
  counts comments "from someone other than the author").
- **Reviewer participation.** Not reported in this edition.
- **Backlog size.** Month 12 +0.51 (0.07) on 0.51; pooled +0.23 (0.04) (Figure 7B).
  Defined in the figure notes as "the number of PRs open at the firm when a new PR is
  added", but in §3.5 (p.26–27) as PRs "unreviewed (i.e., unmerged and have not received
  a comment)". App. G.2 (p. 109) calls it "Open unreviewed requests per worker-month".
  The definitions differ; the figure notes do not state the unit.
- **PR size.** No significant change (App. Fig. A15).
- **Calendar.** No noticeable change in meetings; review-related meetings +6.0%
  for agents, imprecise (plotted interval about −11.6% to +23.6%; App. Fig.
  A20, p.88; 192 firms with calendar data, no pre-period shown).
- **Review structure (descriptive).** 82.8% of reviews are in code bases the
  reviewer had worked in, against 17.2% under random assignment; senior
  engineers do 75.7% of reviewing of senior-authored PRs and 32.8% of
  junior-authored ones (Figure 6B–C, p.54). Time allocation pre-AI: Jellyfish
  imputation coding 40.8%, review 17.7%, management 41.5%; Prolific survey
  (100 engineers) 30.8%, 21.8%, 47.4% (Figure 6A). Descriptive proxies.
- **Heterogeneity.** In firms in the top tercile of repositories, "time to merge
  rises by 69.7% — against 25.4% in the bottom tercile — while pull requests per
  worker rise by 30.0%, against 64.3%" (p.40). The authors read this as
  consistent with the bottleneck. They say they report each group's last-month
  effect and "test whether it is equal across groups" (§5.4, pp.39–40); the
  test results are not given. In the plots (App. Fig. A28, read 2026-11-30) the
  bottom and top terciles' 95% intervals overlap for both merge time (about −4%
  to +54% against +26% to +114%) and PRs (+25% to +104% against +9% to +51%),
  so the contrast is a pattern, not a demonstrated difference. Merge time rises
  by similar amounts across take-up terciles, firm sizes, industries, seniority
  and software areas (A22, A24, A26); see the inventory.
- **AI in review.** "as of July 2026, 79.1% of firms had used AI tools in the code
  review process."; "only 23.3% of all review comments are generated by AI, and
  only 10.8% of pull requests receive at least one AI-generated comment." (p.39).
  Descriptive, not an evaluation of AI review. Figure 8B plots higher shares
  than the text states, about 24.7% of comments and 13.2% of PRs (read from the
  PDF, 2026-11-30); the paper does not reconcile the two.

### Output quality, task size and employment

- **Quality.** "We do not observe a significant change in quality after either
  tool's adoption." (p.34), measured by Jira bug reports per worker; point
  estimates are slightly negative. Bug reports are a coarse proxy; code content
  is not observed (p.10).
- **Task size.** "We find no evidence of an effect on the average predicted
  length of each issue." (p.4; App. Fig. A11, p.79). The LLM labels are on a 0–3
  scale (App. F.2, p.102), but Figure A11 shows baseline means of 5.08–5.11 for
  that measure; the transformation is not explained (as in the 4 August edition).
  Validation is against GPT-4o labels (MSE 0.4105, MAE 0.5019; Table A2, p.98).
  The label is compressed: in App. Fig. A10 it rises only from about 4.4 to 6.2
  (axis: hours) across 0 to 30 days of Jira completion time, so the null is weak
  evidence of no change in task size.
- **Employment.** "We cannot attribute significant employment changes to AI,
  though our estimates are noisy." (p.4). Engineering employment (active in
  Jellyfish), log points: agents β12 −0.03 (0.07), pooled −0.02 (0.03);
  assistants β16 0.03 (0.05), pooled 0.02 (0.03) (Figure 5, p.53). "we can only
  rule out effects outside of −4.7% to 10.7% for assistants, and −15.6% to 10.5%
  for agents." (p.34). Total LinkedIn employment: agents β12 0.04 (0.03),
  assistants β16 0.00 (0.03) (App. Fig. A16, p.84). No decline in hiring;
  assistants show a modest hiring increase; a marginally significant rise in
  senior separations after agents (p.35), whose pre-period coefficients are all
  negative, three of seven intervals excluding zero (App. Fig. A19D, read
  2026-11-30). The authors stress short-run, partial
  equilibrium estimates (p.35).

### Model: mechanism claims versus what is identified

The model (§3) has two perfectly complementary stages, coding and review, a
bug-detection probability π, a senior-only review share that caps review labor,
and a waiting time from Little's law. More coding productivity lengthens only
the wait; a higher bug rate lengthens both the wait and time in review (Lemmas
1–2, pp.21–22). The authors map the wait and active-review results onto these
channels: the latter "is consistent with a decline in review productivity, i.e.,
an increase in the review intensity" (p.5); "Code waits longer for review —
consistent with a capacity constraint — and spends longer in active review and
draws more comments — consistent with a decline in code quality." (p.47).

What is identified and what is not:

- **Observed:** reduced-form associations of agent adoption with longer elapsed
  waiting and post-first-comment time and more comments per PR, under the design
  limits above.
- **Model-derived, not observed:** coding productivity +73.7% (d ln = 0.552, SE
  0.132), review productivity −7.0% (−0.073, SE 0.051, not significant), coding
  labor −22.7%, review labor +43.4%, code per unit of output +17.3% (0.159, SE
  0.098, not significant) (Table 5, p.63), estimated by minimum distance from six
  moments measured as App. G.2 describes (percent changes from the last
  post-period of the event study, rates from the slope between the first and
  last post-periods, the bug-rate change in levels; p.108), with SEs that "assume the covariances between the moments are
  zero". The J test (2.91, p = 0.233) does not reject the queueing restrictions;
  that is not positive validation. The labor reallocation toward review is
  inferred, not measured, and the review share input (0.343) averages the
  Jellyfish imputation, the survey and an external Microsoft survey (App. G.2,
  p.109).
- **The "bug rate" is a comment share.** The model's π is measured as the "Share
  of requests drawing a comment 0.352 → 0.398" (App. G.2), an estimate the text
  calls marginally insignificant. The paper measures no code defects; its one
  quality outcome (Jira bug reports) shows no rise. The "decline in code quality"
  reading is therefore an interpretation of comments and elapsed time, not an
  identified quality effect.
- **Alternatives the source itself allows.** Stricter review standards: the model
  ties senior-only review to complex or consequential changes (p.19), and an
  interviewee reports "new rules requiring senior engineer approval for
  AI-generated code" after outages (p.5). Changed review policy, PR batching and
  coordination could lengthen waits without overloaded reviewers. Unmerged PRs
  are not in the merge-time means, which select on merging.
- **Simulations** (§6.3: output +16.1% and employment −13.2% at ε = 2.27;
  2031 paths +57.8% / −10.3% with fixed review productivity, +341.4% / −76.2% if
  it keeps pace) are scenario calculations under the model and a METR-based
  capability trend. The repository adopts none of them.

### Reporting ambiguities

1. Merge-time baseline 7.03 days (4 August) against 3.56 days (19 November) for
   the same outcome name; not explained.
2. Text month-12 values for assistants are not printed in the figures, which give
   month 16.
3. Agents' issue estimate: "borderline significant" (p.4) and "marginally
   insignificant" (p.34).
4. Abstract "receives more requested changes" against a marginally insignificant
   change-request estimate.
5. Backlog-size definition differs between §3.5 and Figure 7.
6. LLM-label scale (0–3) against Figure A11 baselines near 5. Figure A10's axis
   labels the measure in hours (about 4.4 to 6.2), which suggests a conversion
   to hours; the conversion is not described.
7. §2.4 (p.16) contains a broken sentence ("firms that adopted the tool prior to
   that In practice, …"); the meaning of the take-up caveat is incomplete.
8. Every event-study figure prints "Pooled β = …" beside the month-12 (or
   month-16) coefficient, but the paper never defines it; the only other uses
   are "the pooled specification" (p.33, IV test) and "the pooled estimates"
   (Figure A9 notes). The uses read it as a pooled post-adoption coefficient;
   whether it averages months 0–12 or includes the binned tail is not stated.
9. Merge-time baselines: Figure 7A's baseline mean is 3.56 days, but App. Figure
   A6's average of adopters' firm means over the eight pre-adoption months is
   2.49 days; the same holds in reverse for PRs (event-study baseline 4.83,
   raw 6.08; A4). The aggregation behind the event-study baselines is not
   stated. (Read 2026-11-30.)
10. AI-review shares: the text gives 23.3% of comments and 10.8% of PRs (p.39);
    Figure 8B plots about 24.7% and 13.2%.
11. Agent take-up at month 12: 35.30% in Figure 2D against 0.326 in App. Figure
    A8; the denominators (baseline GitHub-active workers; active workers) may
    explain it, but this is not stated.
12. App. Figure A7A plots a TWFE series reaching about +3,800 lines at month 12,
    against the main specification's +2,114 (Figure 3B); the panel's sample is
    not stated.

### Limitations

Selected consenting Jellyfish customers, mostly medium-to-large established firms
(p.12); incomplete adoption and take-up signals; firm, not individual, exposure;
nonrandom timing correlated with firm size; a pre-trend test result stated in
the text only for added lines (p = 0.624); in the plotted event studies, an
upward pre-adoption drift in merge time (Figure 7A: all seven pre-period
coefficients negative, two of seven intervals excluding zero) and smaller
upward drifts in commits, resolved issues and bug reports (every interval
including zero), against flat pre-periods for backlog size, added lines, PRs
opened and engineering employment; adopters' own average merge time not
rising in the raw before-and-after descriptives (App. Fig. A6: 2.49 to 2.36
days), so the merge-time estimate is a contrast with not-yet-adopters, few of
whom remain by mid-2026 (Figure 2B); robustness estimators reported only for
lines of code (App. Fig. A7); no pre-period for the Figure 7C–D
decomposition; month-12 coefficients rest on fewer
firms observed that long (the authors note estimates "become noisy past that
time", p.29); outcome-specific sample sizes not reported; endogenous active-worker
denominators; merge-time means over merged PRs only; elapsed times, not labor;
no code content, so no direct quality, security or maintainability measure; no
raw-data access. The interviews (21) motivate mechanisms; they are not prevalence
estimates.

### Model and source-author interpretation

The authors interpret the pattern as code review becoming the bottleneck, through
both a capacity constraint (longer waits) and lower code quality (longer active
review, more comments), and they project that the bottleneck limits long-run
output gains unless review productivity rises. This review keeps the measured
associations and treats both channels as the authors' model-based
interpretation: waiting and post-first-comment times are elapsed, the quality
channel is proxied by a marginally insignificant comment share, the one quality
outcome is null, and stricter review standards remain a source-native
alternative. The statement that AI review does not eliminate the bottleneck
rests on descriptive uptake data, not a causal test of AI review.

### Repository interpretation and hypothesis bearings (19 November edition)

- **COD-1 / H0-A** (activity gain exceeds accepted useful change): supports,
  moderate. Agents' PRs +35.7% and commits +36.0% at month 12 against resolved
  issues +13.7% (interval about −3% to +31%), with PRs merged rising less than
  PRs opened. Jira resolution remains a completion proxy, not correct useful
  change; no formal test of the difference. The plotted pre-periods (PDF,
  2026-11-30) are flat for PRs opened and drift upward from below zero for
  resolved issues, so a trend-adjusted reading would, if anything, shrink the
  completion estimate rather than the PR estimate; commits also drift upward.
  Row `Supports` / `Moderate` stays.
- **REV-1, review-process component:** supports, moderate. Longer elapsed time to
  merge, decomposed into a longer wait for a first human comment and a longer
  time from first comment to merge, plus more comments per PR, after agent
  adoption. The merge-time event study drifts upward before adoption (Figure
  7A; two of seven pre-period intervals exclude zero), which weakens a causal
  reading but leaves an association larger than a continued linear drift; the
  backlog event study is flat before adoption; the decomposition has no
  pre-period; assistants show no significant increase (their share of PRs with
  a comment falls 5.7 pp, an interval excluding zero; App. Fig. A14D). The row's
  scope is an association and `Moderate` already reflects the observational
  design, so row `Supports` / `Moderate` stays (reassessed 2026-11-30). The
  inventory adds that adopters' raw average merge time does not rise (App.
  Fig. A6), so the association is relative to not-yet-adopters, and that merge
  time rises about equally across take-up terciles (A24); whether these call
  for a weaker row is left to the follow-up named in the
  [record](../../governance/reviews/issue-158-2026-11-30-chen-stratton-final-implementation.md);
  no row changes here.
- **REV-1, demand/capacity mechanism and quality/ownership consequences:** cannot
  distinguish, moderate. The queue decomposition matches the model's predictions,
  but service demand and competent capacity are not measured independently of
  the queue, the labor shift is model-derived, the quality channel is a comment
  share, and no ownership measure exists. Row `Cannot distinguish` / `Moderate`
  stays.
- **REV-2** (AI assistance, risk-based review, smaller batches): cannot
  distinguish, weak. AI review uptake is descriptive; no remedy is evaluated. Row
  stays.
- **H0-B, ALT-3, ALT-5:** the reading of more change requests as more defects is
  weaker in this edition (change requests marginally insignificant; bug reports
  null), which keeps ALT-3 (changed standards or work) live; nonrandom timing,
  the upward pre-adoption drift in the merge-time event study (Figure 7A) and
  the decomposition's lack of a pre-period keep ALT-5 live, and the drift gives
  ALT-5 positive support for merge time rather than only an absence of a test.
  The raw descriptives (App. Fig. A6) and the near-complete agent adoption by
  mid-2026 (Figure 2B) add to ALT-5 for merge time.

The reassessment of COD-1 and REV-1 is in the register's Code and Review cards
("Assessment after #158 (part 2)") and the
[#158 part 2 record](../../governance/reviews/issue-158-2026-11-29-part-2-implementation.md).
No verdict changes in this change.

### What this source does not establish

Active human review hours or reviewer labor rising; code defects rising;
overloaded or saturated reviewers across firms; the model's labor reallocation;
ineffective AI review; lost understanding or ownership; burnout; technical debt;
negative ROI or user harm; any long-run output or employment path. Positive coding
estimates, the uncertain positive completion estimate, the null quality and
employment estimates and the assistant differences remain part of the finding.

### Comparison with NBER (P-2026-01)

The comparison table in the history section below was written for the 4 August
edition and the September NBER revision; its NBER column is unchanged. For the
Chen–Stratton column, the 19 November edition changes the data period (to August
2026), the statistic (month 12 in the text) and adds wait/active-review
decomposition and PRs merged; the design, the firm-month unit, the Jellyfish
data and the boundaries (no causal active-hours, capacity or ownership measure;
no user outcome) are unchanged. The edition still cites the May NBER edition,
"Retrieved 2026-06-19" (p.116), so it is not a comparison with September.

### Figure and table inventory (19 November 2026 edition, PDF read 2026-11-30)

Every figure and table of the PDF, read on 2026-11-30 for the maintainer's
request that all charts be analysed (#158). Method: vector figures were
converted with `pdftocairo -svg` and point estimates and 95% intervals taken
from the drawing coordinates, scaled to the axis ticks; each reading was
checked against the 150-dpi page render. Validation: where a figure prints a
coefficient, the plotted end point and interval reproduce it (for example
A28A: plotted +69.7% and +25.3% for the top and bottom repository terciles
against the text's 69.7% and 25.4%, and +30.0% and +64.2% PRs against 30.0%
and 64.3%; A15A: plotted interval −248 to +434 against 92.80 ± 1.96 × 173.85).
Readings are accurate to about ±1 percentage point (heterogeneity figures) or
±0.01 axis units (event studies). "Excl. 0" marks a 95% interval that excludes
zero. Pre-period values are months −8 to −2 relative to month −1. Rows already
covered above are referenced briefly and checked for consistency. **Descriptive**
= raw data summaries; **model** = derived from the authors' structural model
or a simulation, not observed. Relevance names the repository use or card;
"follow-up" means the figure bears on a card that does not use it, recorded
for a later change and not used here.

| No. | Page | What it shows | Key reading | Relevance |
| --- | --- | --- | --- | --- |
| Fig. 1 | 49 | Schematic of software production (Jira issue → commits → PR → review → merge → epic) and where each work signal is observed | Diagram, no data | Not used (supports the outcome definitions above) |
| Fig. 2 | 50 | A–B firm adoption of assistants and agents over calendar time; C–D worker take-up by months since firm adoption; E per-worker agent spend, July 2026 | **Descriptive.** A: about 48% of sample firms had adopted an assistant by mid-2024 (series ends there; assistant take-up is truncated at July 2024, App. F.1). B: agent adoption rises from about 10% in February 2025 to about 98% of sample firms by mid-2026, so few not-yet-adopters remain in the last calendar months (the notes to A7D say the same). C–D: take-up near zero before adoption; agents 35.30% (SE 1.97) at month 12, assistants 37.58% (1.73) at month 16. E: median $178 per worker-month; p99 $9,007; about 21% of developers in the top ($1,000+) bin | Exposure description above; the near-complete agent adoption bears on ALT-5 (the comparison group for late months is thin). Used in this change to qualify the merge-time uses (see the inventory addition in the record) |
| Fig. 3 | 51 | Event studies, code output (lines, commits, PRs opened), assistants and agents | Covered in *Pre-period evidence* and *Published estimates*; re-checked, consistent | COD-1 (uses above) |
| Fig. 4 | 52 | Event studies, Jira issues and epics resolved | Covered above; consistent | COD-1 |
| Fig. 5 | 53 | Event studies, log engineering employment (active in Jellyfish) | Covered above; consistent | Not used beyond the brief's employment summary |
| Fig. 6 | 54 | A pre-AI time allocation (Jellyfish imputation; Prolific survey of 100 engineers); B reviewer familiarity with the code reviewed; C reviewer seniority by author seniority | **Descriptive** (Jellyfish signals imputed as time since the prior signal, truncated at two hours; a survey). A: coding 40.8% / review 17.7% / management 41.5% (imputed) and 30.8% / 21.8% / 47.4% (survey). B: 82.8% of reviews in familiar code against 17.2% under random assignment. C: senior reviewers do 32.8% of reviews of junior-authored PRs and 75.7% of senior-authored ones (junior reviewers 67.2% and 24.3%) | Summarized above (*Review structure*); review share is a model input (Table 5). Follow-up: REV-1 mechanism and HUM (who reviews whom), C1 #146 / C4 #149 |
| Fig. 7 | 55 | Agents and review: A merge time, B backlog size (event studies); C–D month-12 decomposition and intensity | Covered above (pre-periods, plotted 7C–D intervals); consistent | REV-1 process (all uses), ALT-5 |
| Fig. 8 | 56 | A share of firms using AI code review over time; B share of review comments that are AI and share of PRs with at least one AI comment | **Descriptive.** A: from about 1% (October 2024) to 79.1% (July 2026), matching the text. B: the bars plot about **24.7%** of comments and **13.2%** of PRs (read from the drawing; the axis is in percent), against the text's 23.3% and 10.8% (p.39). The paper does not reconcile the two, and no period or denominator is given for B | REV-2 (register sentence uses the text's values; that use is qualified in this change). The difference does not alter the "low share" reading |
| Fig. 9 | 57 | Long-run percent changes in output, total, coding and review labor against the demand elasticity ε, at Table 5's estimates | **Model.** At ε = 2.3 (Table 6 mean 2.27): output about +16%, total labor about −13%, coding labor about −33%, review labor about +25%; total labor rises above ε = 3.68, coding labor above 6.83. Consistent with §6.3 (+16.1%, −13.2%) | Not used; scenario only (*Simulations* above) |
| Fig. 10 | 58 | A METR task-horizon trend and fitted coding productivity A_C, 2023–2031; B–C simulated output and employment with A_R fixed or growing with A_C | **Model/simulation.** A: METR dots and an extrapolated line (15,000× by 2028, 5,400,000× by 2031); A_C anchored at the measured 1.35× (assistants) and 2.3× (cumulative, agents), extrapolated to 8.9× (2028) and 41× (2031). B: output about +58%, employment about −10% by 2031. C: about +341% and −76%. Only the two dots are measured; everything else is projection | Not used; scenario only |
| Table 1 | 59 | Sample size and data coverage | 655 firms; 720,542 workers; 297.6M commits, 54.1M PRs, 73.1M issues; calendar for 29.3% of firms (20.3M events) | Sample description above |
| Table 2 | 60 | Firm characteristics | Mean 1,677 total workers (SD 5,538), 249 active engineers, age 19.4 years; SaaS 49.3%, digital service operators 29.5%, software as input 13.6%; customer industries by LLM classification | Population limits above |
| Table 3 | 61 | Worker roles | Software engineering 76.6%; product and design 7.9%; data science 5.8% | Population limits above |
| Table 4 | 62 | Balance: univariate regressions of early adoption on firm characteristics | Larger firms adopt both tools earlier (log engineers 0.069 and 0.089, both p < 0.01); for agents, digital service operators earlier (0.115***), software-as-input (−0.122**) and older firms (−0.055**) later; finance adopts assistants later (−0.119**) | ALT-5 (nonrandom timing, uses above) |
| Table 5 | 63 | Minimum-distance estimates of the two-task model | **Model.** d ln A_C 0.552 (0.132), d ln A_R −0.073 (0.051), d ln L_C −0.257 (0.078), d ln L_R 0.361 (0.080), d ln n 0.159 (0.098); J = 2.914, p = 0.233; 6 moments, 4 free parameters; SEs assume zero covariance between moments. The text's −22.7% and +43.4% labor changes are share changes of 14.9 points on baseline shares 0.657 and 0.343 (p.42), consistent with these log changes | REV-1 mechanism row (register cites +43.4% and −7.0% as model-derived; consistent) |
| Table 6 | 64 | Literature estimates of the price elasticity of software demand | Four estimates, 1.50 to 3.73, mean 2.27 (external; inputs to Fig. 9–10) | Not used |
| A1 | 69 | Example Jira board and issue | Screenshots, no data | Not used |
| A2 | 70 | Example GitHub commit and PR interfaces | Screenshots, no data | Not used |
| A3 | 71 | Example AI coding assistant (Copilot) and agent (Claude Code) interfaces | Illustrative mock-ups, no data | Not used |
| A4 | 72 | Raw firm-level distributions of code output, eight months before against months after adoption | **Descriptive** (average of firm means; no comparison group). Agents: lines 6,045 → 9,380, commits 33.62 → 40.26, PRs 6.08 → 7.65. Assistants: 5,087 → 7,055, 31.08 → 35.00, 5.70 → 6.39. The raw means differ from the event-study baseline means (for example agent PRs 6.08 against 4.83); the aggregation behind the baselines is not stated | COD-1 context only; not used |
| A5 | 73 | Raw firm-level distributions of Jira issues and epics resolved | **Descriptive.** Agents: issues 2.94 → 3.25, epics 0.15 → 0.17. Assistants: 2.77 → 2.99, 0.14 → 0.15 | COD-1 context only; not used |
| A6 | 74 | Raw firm-level distributions of days from PR open to merge and comments per PR | **Descriptive.** Agents: merge time **2.49 → 2.36 days** (median 2.21 → 2.15; p90 4.29 → 3.83); comments per PR 1.48 → 2.16. Assistants: 2.54 → 2.50 days; 1.76 → 1.74 comments. Adopters' own average merge time therefore does **not** rise after agent adoption; the +1.99-day estimate (Fig. 7A) is relative to not-yet-adopting firms. The pre-adoption mean of firm means (2.49) also differs from Fig. 7A's baseline mean (3.56), unexplained (see *Reporting ambiguities*) | **Qualifies REV-1 process uses** (README, chapter 1, register): corrected in this change |
| A7 | 75 | Agent lines of code under alternative specifications | A: the Borusyak et al., de Chaisemartin–D'Haultfœuille, Callaway–Sant'Anna and Sun–Abraham estimators have flat pre-periods and month-12 points of about +4,800 to +5,500, every interval excluding zero; the TWFE series plotted beside them reaches about +3,800 [+1,500, +6,200], not the main specification's +2,114 (1,402), and the panel's sample is not stated. B (never-adopters added): β12 +2,775 (1,221). C (no controls): +1,839 (1,391), interval includes zero. D (balanced panel): +3,668 (1,433) on 4,971 (73.8%). E (firm totals): +1.3M (0.45M) on 1.6M. All pre-periods flat. **Only lines of code** are re-estimated; no robustness check exists for merge time or any review outcome | COD-1 context; bears on the REV-1 revisit condition (no trend-robust merge-time estimate exists in the paper) |
| A8 | 76 | IV (2SLS) effect per adopting worker on lines added | Assistants θ16 +5,573 (3,112), pooled +5,297 (2,648); agents θ12 +8,271 (5,326), pooled +8,670 (5,804); most monthly intervals include zero. Take-up share at month 12 is 0.326 here against 35.30% in Fig. 2D (denominators differ; not explained) | Not used |
| A9 | 77 | Comparison of the paper's pooled commit and PR estimates with other studies | Paper: assistants about +12.7% commits, +14.5% PRs; agents about +15.1%, +16.4%. Others plotted: Cui et al., Hoffmann et al., Song et al., Sarkar, and Demirer et al. (2026), whose points are far higher (about +40% assistant commits; about +150% agent commits and +80% agent PRs). The axis labels give 2025 years where the notes cite 2024 | Not used (the NBER comparison above uses printed text) |
| A10 | 78 | Binned scatter: algorithm "length" label against Jira completion days | Label (axis: hours) rises concavely from about 4.4 for same-day tasks to about 6.2 at 30 days (printed β = 0.0523, SE 0.00007). A thirty-fold range of completion time maps to under two label hours, so the size measure is compressed. The axis in hours suggests the 0–3 labels are converted to hours (see ambiguity 6) | Qualifies the task-size null (A11) summarized above; follow-up for COD-1/COD-2 (task size), C1 #146 |
| A11 | 79 | Event studies of Jira issue size (LLM label; cycle-time label) | Month-end coefficients near zero (0.00 to 0.01; −0.06). Agents, LLM label: pre-period −0.04, −0.04, −0.07 (excl. 0), −0.05 (excl. 0), −0.02, −0.03, −0.01, an upward drift into a flat post-period; other panels flat | Task-size summary above; follow-up as A10 |
| A12 | 80 | Event studies, Jira bug reports | Covered above (A12B drifts upward from below zero; A12A flat); consistent | H0-B / quality null (uses above) |
| A13 | 81 | Event studies, PRs merged | A13B covered above (flat pre-period). A13A (assistants): pre-period −0.08, −0.18, −0.23 (excl. 0), −0.15, −0.07, −0.08, −0.01, an upward drift; β16 +0.72 (0.31), pooled +0.42 (0.17), baseline mean 3.00 (pooled value and baseline added 2026-12-31) | COD-1 (uses above) |
| A14 | 82 | Assistants and review: A merge time, B backlog (event studies), C–D month-16 decomposition and intensity | A covered above. B: pre-period −0.04 to 0.00, mildly rising (month −4 excl. 0); β16 +0.07 (0.06). C: wait +0.21 days [−0.66, 1.07] (+5.6%), post-comment time −0.20 [−1.11, 0.70] (−4.9%). D: change requests 0.0 pp [−0.9, 0.9]; **share of PRs with a comment −5.7 pp [−9.1, −2.3] (−15.6%), excl. 0**; comments per PR −0.18 [−0.46, 0.10] (−9.4%) | **Qualifies the register's "no significant change" for assistants** (corrected in this change); REV-1 process |
| A15 | 83 | Event studies, lines added per PR | Assistants: β16 +92.8 (173.9); pre-period all positive (+75 to +338; month −5 excl. 0). Agents: β12 −221.8 (239.0), pre-period −99 to +104, post-period drifting negative, every interval including zero | "No significant change" above; follow-up: COD-2 (batch size), C1 #146 |
| A16 | 84 | Revelio employment, hires, separations | A–B covered above (A16B continuing trend). A flat near zero. C: assistant hires β16 +0.13 (0.06); several post-period months from month 5 exclude zero. D: agent hires pre-period negative (month −6 excl. 0), post near zero, β12 +0.03. E: assistant separations flat-positive, β16 +0.07. F: agent separations pre-period all negative (month −2 excl. 0), rising to β12 +0.08 (0.07) | Employment summary above; follow-up: HUM, C4 #149 |
| A17 | 85 | Revelio employment by seniority (junior, senior) | Smooth trends through adoption, every interval including zero: assistants junior from +0.015 to −0.030 (β16 −0.03); agents junior −0.015 → +0.010; agents senior −0.026 → +0.050 (β12 +0.05, SE 0.04), a steady upward trend like A16B | Not used; follow-up: HUM (seniority), C4 #149 |
| A18 | 86 | Junior hires and separations | No clear change; assistant junior hires positive before and after adoption (month −8 excl. 0), β16 +0.09 (0.06); agents β12 0.00 for both | Not used; follow-up: HUM, C4 #149 |
| A19 | 87 | Senior hires and separations | Assistants: senior hires β16 +0.14 (0.06), several post months excl. 0. Agents: senior hires pre-period negative (month −6 excl. 0), β12 +0.05. **Agent senior separations:** pre-period all negative (−0.03 to −0.08; months −7, −4 and −2 excl. 0), post rising to β12 +0.13 (SE 0.07; plotted interval −0.001 to 0.26). The text's "marginally significant" rise (p.35) follows a pre-period that is itself below the reference month | Not used; follow-up: HUM (senior attrition), C4 #149 |
| A20 | 88 | Calendar activity, pooled DiD (months 0–12/16 against the eight pre-months), percent of baseline; 192 firms with calendar data | Agents: overall −0.6% [−4.0, 2.6]; management −1.1% [−4.8, 2.7]; code-review events +6.0% [−11.6, 23.6]; non-work +4.3% [1.0, 7.4], excl. 0. Assistants: +0.3%, +0.9%, +11.5% [−13, 36], +3.5% [−2, 9]. No pre-period shown | Calendar summary above; follow-up: REV-1 mechanism (no measured rise in review meetings) and HUM, C1 #146 / C4 #149 |
| A21 | 89 | Assistants, month-16 heterogeneity by worker baseline activity, seniority, software area (PRs, merge days, issues; % of group mean) | Baseline-activity terciles: PRs +61.5% (excl. 0), +20.5%, −6.3% (bottom interval does not overlap the top); merge time −30.0% (excl. 0), −4.5%, +4.8%. Seniority: no group differs (intervals overlap). Area: merge time falls in every area (other technical −24.3%, excl. 0). Issues: no group excludes zero | Not used; follow-up: REV-1 mechanism, C1 #146 |
| A22 | 90 | Agents, month-12 heterogeneity by worker characteristics | Activity terciles: PRs +40.8% [−0.7, 82.4], +4.0%, 0.0%; **merge time +10.7%, +13.5%, +22.5%, no tercile's interval excludes zero**; issues 18.3%, 10.4%, 8.7%, none excl. 0. Seniority: merge time junior IC +42.3% [0.8, 83.8], senior IC +57.0% [10.3, 103.8], both excl. 0, overlapping; PRs +10.8% and +15.3%, neither excl. 0; issues senior +22.3% (just excl. 0). Area: merge time front end +37.5%, back end +30.9%, other technical +45.1%, all excl. 0, overlapping; PRs none excl. 0 | Not used; follow-up: REV-1 mechanism and HUM (junior/senior), C1 #146 / C4 #149 |
| A23 | 91 | Assistants, month-16 heterogeneity by post-adoption take-up tercile | PRs +23.8%, +23.1%, +41.8% (top excl. 0); merge time −1.0%, −16.1%, −25.4%, none excl. 0; issues and employment none excl. 0. Take-up is measured after adoption (the notes call it dose-response, not a pre-determined split) | Not used; follow-up: REV-1 mechanism, C1 #146 |
| A24 | 92 | Agents, month-12 heterogeneity by take-up tercile | **PRs rise with take-up** (+21.4% [−2.8, 45.5], +41.9%, +67.0%; bottom and top intervals overlap only at 37–46%), but **merge time does not** (+54.1%, +71.3%, +60.1%, all excl. 0, overlapping); issues +11.8%, +20.2% (excl. 0), +15.6%; employment −4.2, −1.0, −1.9, none excl. 0 | Not used; bears on REV-1 mechanism (merge time rises as much where few engineers take up agents) and ALT-5; follow-up, C1 #146 |
| A25 | 93 | Assistants, heterogeneity by firm size, customer industry, software as product or input | Size: PRs +33.0% and +36.5% (bottom and top excl. 0), +12.4% middle; merge time none excl. 0; employment top tercile +15.1 (excl. 0). Industry: PRs horizontal +44.5% and finance +32.6% excl. 0; other outcomes none excl. 0. Product vs input: PRs +21.0% and +43.1%, both excl. 0, overlapping | Not used |
| A26 | 94 | Agents, heterogeneity by firm type | Size: PRs +50.2%, +26.2%, +37.5%; merge time +51.2%, +51.1%, +69.4%, all excl. 0, overlapping. Industry: merge time +52% to +67% in all four groups, excl. 0, overlapping; PRs horizontal +47.6% and other verticals +37.3% excl. 0. Product vs input: merge time +62.2% (excl. 0) and +37.7% [−4.2, 79.5]; issues +13.5% and +27.6% (excl. 0); employment none excl. 0 | Not used; follow-up: REV-1 mechanism, C1 #146 |
| A27 | 95 | Assistants, heterogeneity by codebase complexity (repositories; branches) | PRs +39.0%, +43.8% (excl. 0) and +6.8% in the top tercile (branches similar); merge time −8.8%, −22.5% (excl. 0), −0.9% (branches: −25.4% middle, excl. 0); issues none excl. 0 | Not used |
| A28 | 96 | Agents, heterogeneity by codebase complexity | Repositories: PRs +64.2% [24.5, 104.0], +46.6%, +30.0% [8.7, 51.3]; merge time +25.3% [−3.6, 54.3], +33.7% [−4.9, 72.3], +69.7% [26.0, 113.5]; issues +19.5%, +15.2%, +14.5%, none excl. 0. Branches similar (PRs +72.5%, +50.4%, +29.0%; merge time +26.4%, +35.3%, +68.1%). **The bottom and top terciles' intervals overlap** for both PRs and merge time; the equality tests mentioned on pp.39–40 are not reported, so the contrast the text cites (69.7% against 25.4%) is a pattern, not a demonstrated difference | Summarized above (*Heterogeneity*); not used in any repository claim; follow-up: REV-1 mechanism, C1 #146 |
| Table A1 | 97 | Example Jira issues with length labels | Four illustrative tasks, labels "Short (<4H)" or "Long (8-12H)" | Not used |
| Table A2 | 98 | Validation of the supervised length label against GPT labels | MSE 0.4105, MAE 0.5019 (labels as true values are themselves model output) | Task-size summary above |

**Consistency with the rows already in this brief.** The readings of Figures
3, 4, 5 and 7 and App. Figures A12, A13, A14 (panel A) and A16 (panels A–B)
agree with the pre-period table, the estimates table and the 7C–D intervals
above. Nothing in them changes.

**What the newly read figures change.** (1) App. Figure A6: adopters' own
average merge time does not rise after agent adoption (2.49 → 2.36 days),
while comments per PR do (1.48 → 2.16). The +1.99-day estimate is therefore a
contrast with not-yet-adopting firms, few of which remain by mid-2026 (Figure
2B), and its pre-period already drifts (Figure 7A). The association stands as
the paper estimates it, but the uses now say it is relative. (2) App. Figure
A14D: assistants significantly reduce the share of PRs with a comment
(−15.6%); "no significant change on these review margins" was too broad and is
corrected to "no significant increase". (3) Figure 8B plots higher AI-review
shares than the text states (about 24.7% and 13.2% against 23.3% and 10.8%);
the REV-2 sentence now names both. (4) App. Figures A21–A28: the heterogeneity
contrasts the text cites have overlapping intervals; merge time rises by
similar amounts across take-up terciles, firm sizes, industries, seniority and
software areas, while PRs rise with take-up. (5) App. Figure A19D: the
marginally significant rise in senior separations follows negative pre-period
coefficients. (6) App. Figure A10: the task-size label is compressed, so the
task-size null is weak evidence of no change. (7) App. Figure A7: the trend-robust
estimators exist only for lines of code. Items (4)–(7) bear on cards that do
not use them; they are follow-ups, listed in the record, and no row, verdict or
use is added here.

### Uses and protocol outcome

Every use in `Current use` (`README.md`, `report/01_the_illusion.md`,
`report/02_broken_mechanics.md`, `report/appendices/mechanism-hypotheses.md`,
`REFERENCES.md`) and the navigation entries (`evidence/primary/README.md`, the
Faros brief's comparison) was re-audited against this edition; the per-use trace
is in the [#158 part 2 record](../../governance/reviews/issue-158-2026-11-29-part-2-implementation.md).
On 2026-11-30 every use that carried the pre-period wording of that change was
re-checked against the PDF's plots and updated; the old → new trace is in the
[#158 Chen–Stratton final verification record](../../governance/reviews/issue-158-2026-11-30-chen-stratton-final-implementation.md).
After the figure and table inventory (2026-11-30), the merge-time uses also say
that the increase is relative to not-yet-adopting firms (App. Fig. A6), the
register's assistant sentences say "no significant increase" (App. Fig. A14D),
and the REV-2 sentence names both AI-review shares (Figure 8B); the old → new
trace is in that record's *Inventory addition (2026-11-30)*.

**Hypothesis register, HUM-3 matrices** (entry added on 2026-12-26 under #236;
the source has had rows there since 2026-12-17, under #177). State on
2026-12-28, after every row was labelled again and the remedy part was divided
(#236): premise: `Not informative` (`mixed-results`) / `Weak`, as the
independent reviewer resolved it (one of the two labellers gave `Consistent`);
mechanism: `Not informative` (`no-exposure`) / `Weak`; occurrence part (pull
requests per available reviewer; one firm): `Not informative` (`no-measure`) /
`Weak`. The matrices hold the current labels. The register is a non-resetting
`Current use` path, so no state or date changes.

**Protocol outcome: No protocol change.**

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-02.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Interview: size of pull requests and starting a review | Interview, senior software engineer: "Now, pull requests are getting bigger and harder to review. It is honestly becoming more anxiety inducing to even open the pull request and begin the review." | App. C, p.68 |
| Interviews: time spent reviewing and correcting AI output | "it gets stuff wrong a lot, and you end up spending more time in the review process." (senior engineer). "My work became less about writing code directly and more about reviewing and correcting what Claude produced." (junior engineer; the appendix version adds "But it still sped up my coding work substantially.") | §5.2, p.38; App. C, p.67 |
| Model assumption on reviewer time | The model assumes "each code change as reviewed by one reviewer from start to finish, so that the reviewer time it requires is also its elapsed time in review". This is a model assumption, not a measurement. | §3.1, pp.19-20 |
| What a missing comment means | "pull requests that do not receive a comment may still be reviewed". The share of pull requests with a comment (35.17%) is therefore not the share that was reviewed. | §5.2, footnote 5, p.37 |
| Who reviews | "Although firms do not hire completely separate code writers and reviewers, workers are not perfectly substitutable across these tasks." The source gives no reviewer count and no pull requests per reviewer. | §5.1, p.36; also §1, p.5 |
| Bugs created, assistant arm | Jira bugs created per worker-month, assistants: baseline 0.91; month 16 -0.12 (SE 0.08); pooled -0.06 (0.04). Repository calculation: about -13% (-30% to +4%) at month 16. The interval includes zero. | App. Fig. A12A, p.80 |
| Lines per pull request, assistant arm | Lines added per PR, assistants: baseline 1,192.51; month 16 +92.80 (173.85); pooled +111.49 (99.72). | App. Fig. A15A, p.83 |
| Backlog, assistant arm | Backlog size, assistants: baseline 0.42; month 16 +0.07 (0.06); pooled +0.01 (0.03). | App. Fig. A14B, p.82 |
| Lines added per adopting worker | Per adopting worker, lines added: assistants at month 12 4,812.1, "139.7% of the baseline mean"; agents at month 12 8,271.0, "172.1%", against 44.0% at firm level. "the true effect per user at month 12 lies between these two figures". | §4.4, p.33 |
| Share of workers using the tool, pooled over the period after adoption | Worker take-up, pooled post-period: assistants 31.39% (SE 1.20), agents 19.63% (SE 0.93). These are the take-up levels that match the "pooled" outcome estimates. | Figure 2C-D, p.50 |
| Take-up in the instrumental-variable figure, assistant arm | Assistant IV figure prints "Take-up share at k = 16 = 0.251", against 37.58% at month 16 in Figure 2C. The paper does not explain the gap. | App. Fig. A8A, p.76; Figure 2C, p.50 |
| The backlog measure in the model's moment table | The model moment table calls the backlog slope 0.043 "Open unreviewed requests per worker-month". 0.043 is about 0.51/12 (repository calculation). | App. G.2, p.109 |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-02.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| The model's split of labour between coding and review | With the estimates, a balanced split would be coding 0.506 / review 0.494; the estimates imply 0.508 / 0.492, "so the firm has only a small amount of reallocation left to do". Balanced output would be 2.91 issues per worker-month, 14.1% above the pre-period, against 13.7% measured: "further internal reallocation adds little to output". Model-derived. | §6.3.1, p.43 |
| The model's ceiling on the share of review | The largest share of labour that can go to review is 0.823 (a model input; the implied review share is 0.492). §3.5 defines it as the share of engineers who are senior divided by the share of code that requires senior review. Model-derived; the two inputs are not printed. | App. G.3.3, p.113; §3.5, p.26 |
| The model's account of the gap between coding and final output | Of the gap between the coding-productivity and final-output changes, "62.4% can be explained by the production bottleneck — labor withdrawn from coding, together with the code that accumulates in the backlog rather than being merged — and 37.6% by the residual fragmentation term". Pass-through 0.233 in log points. Model-derived. | §6.2, p.42 |
| Wait for a first comment in the model's moment table | Model moment table: wait slope, "Days from opening to first human comment", 0.005 (the backlog slope beside it is 0.043). | App. G.2, p.109 |
| Interviews: waiting for a senior engineer | Interview (junior software engineer): only one senior engineer could approve, and "He was so bandwidth constrained that he could only review my code once a week". Another (senior): "review and QA" were among the real bottlenecks; features "still need to be validated and approved by humans". No tool arm is compared. | §1, p.5 and App. C, p.67 (first); App. C, p.67 (second) |
| Interview: review and ownership | Interview (senior): "It's typically our senior engineers who do reviews. It's about having ownership over the code and the impacts of shipping buggy code." A description of practice; no AI comparison. | App. C, p.68 |

## Source strength

Appraises the 19 November 2026 edition reviewed in the current section above.

- Source kind: study (Job Market Paper; journal acceptance or completed peer
  review not established).
- Design (studies): quasi-experimental. Firm-month staggered
  difference-in-differences event study with two-way fixed effects,
  firm-clustered standard errors and not-yet-adopters as the comparison group
  (§4.2, pp.28–29). Adoption is not randomized.
- Selection: Major concern. Selected consenting Jellyfish customers, mostly
  medium-to-large established firms, that must have both Jira and GitHub data
  (§2.2, p.12). Larger firms adopt earlier for both tools; for agents, digital
  service operators adopt earlier and software-as-input and older firms later
  (Table 4, p.62). Agent adoption reaches about 98% of sample firms by
  mid-2026, so few not-yet-adopters remain in the last calendar months (Figure
  2B, p.50). Merge-time outcomes are means over merged PRs only (Figure A22
  notes, p.90).
- Confounding: Major concern. Adoption timing is nonrandom and correlated with
  firm size. The authors' argument that remaining confounders would bias
  estimates upward and similarly across outcomes is an argument, not a test
  (pp.29–30). A pre-trend test result is stated in the text only for added
  lines (p = 0.624; §4.4, p.32), and alternative estimators are reported only
  for lines of code (App. Fig. A7). The merge-time pre-period drifts upward:
  all seven coefficients are negative and two of seven intervals exclude zero
  (Figure 7A, p.55). The Figure 7C–D decomposition has no pre-period. Stricter
  review standards remain a source-native alternative (an interviewee reports
  "new rules requiring senior engineer approval for AI-generated code", p.5).
- Measurement validity: Major concern. Outcomes are firm totals divided by
  engineers active in Jellyfish in that firm-month, not per labor-hour, with
  endogenous active-worker denominators (Figure 3 notes, p.51). Merge, wait
  and "active review" times are elapsed calendar time, not reviewer labor
  (Figure 7 notes, p.55). Jira resolution is a completion proxy; code content
  is not observed (p.10); the one quality outcome, Jira bug reports, is a
  coarse proxy; the model's "bug rate" is a comment share (App. G.2). Adoption
  and take-up signals are incomplete, and the authors call take-up lower
  bounds (§2.4, pp.15–16). The task-size label is compressed (App. Fig. A10),
  and backlog size has two definitions (§3.5 against Figure 7).
- Precision and reported uncertainty: Minor concern. Event-study coefficients
  have firm-clustered standard errors, and the intervals are wide: merge time
  +1.99 days (SE 0.64) on 3.56 days, about +20.7% to +91.1% (Figure 7A, p.55);
  resolved issues +13.7%, about −3.2% to +30.6% (Figure 4B, p.52); both
  intervals are this brief's derivations. SEs for the wait and post-comment
  times are not printed; their intervals are read from the plot (Figure 7C).
  Outcome-specific sample sizes are not reported, and month-12 coefficients
  rest on fewer firms (estimates "become noisy past that time", p.29). The
  model's SEs "assume the covariances between the moments are zero" (Table 5,
  p.63).
- Conflict of interest: Major concern. The data are Jellyfish customer
  telemetry under a Jellyfish data partnership, and "The manuscript was
  reviewed by the data partner solely to verify that it does not disclose
  proprietary information" (title page). Stated funding: Stripe Economics of AI
  Fellowship; Harvard Kennedy School's Stone Program; Schmidt Sciences AI at
  Work. Both authors list Harvard. The rubric's E3 cap names this source
  (`governance/hypothesis-evaluation.md`, "Caps (#181, E3)", maintainer
  decision of 2026-12-16). Jellyfish sells engineering-analytics products,
  which the rubric's E3 cap treats as the vendor link of this study (maintainer
  decision of 2026-12-16); the link counts under the decided reading.
- Transparency of data, method or code: Major concern. The records are
  proprietary; data and code were not obtained, and there is "no raw-data
  access" (*Limitations*). Whether the paper has a data or code availability
  statement is not recorded in this brief; original not reopened on 2026-12-17
  (`fion.ac` refused by the egress proxy). Method gaps: outcome-specific sample
  sizes, the meaning of "Pooled β" and the aggregation behind the event-study
  baselines are not stated (*Reporting ambiguities* 8 and 9).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; five
  major concerns (selection, confounding, measurement validity, conflict of
  interest, transparency).

## Flow C re-review attempt — 2026-11-29, #158: blocked by access (history)

**Dated note, 2026-11-29.** [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158)
attempted the Flow C re-review of this source against the 19 November 2026
edition and **stopped**. The state stays **Evidence review = Needs re-review /
Integration audit = Needs re-verification / Last verified = —**; nothing in
this brief's reviewed content or in any repository use changes.

*Access.* `curl` to `fion.ac` was refused by the egress proxy (HTTP 403).
WebFetch's text conversion of `https://fion.ac/jellyfish.pdf` ends at about
94,700 characters, part-way through §4.4 (robustness, printed page 32). It
therefore does not reach §5 (the review-bottleneck results), the figures with
coefficients, standard errors and pre-period estimates, or the appendices.
Neither author page links another copy. The repository's uses rest mainly on
exactly those parts: the review-process estimates, their intervals and the
pre-period movement. A re-review from pages 1–32 alone would have to fill them
from the introduction's summary percentages, which the rule forbids.

*Observed on pages 1–32, to identify the change only (not reviewed, not used).*
Title page "Current: November 19, 2026", "First: January 7, 2026"; abstract
"for 720,542 workers at 655 firms", "covering 445M work events"; data "between
January 2021 and August 2026" (§2.1.1). The structure differs from the 4 August
edition: the model is now §3 and the effects §4. The reported estimand also
differs: §4.2 says "the estimates we report in the text are the coefficients
twelve months after adoption", not the pooled coefficients this brief records
(for example agents' PRs opened +1.73 per worker-month on a 4.83 baseline,
35.7%, §4.3). The introduction states agents' submission-to-merge time
"increases by 56.1%", but the baseline, coefficient and standard error behind
it are in §5, which was not reached. So the 4 August and 19 November figures
are not directly comparable without the full text.

*Next step.* Obtain the full 19 November PDF through a route that yields the
whole document (for example a maintainer-supplied copy, or a read-only
GitHub-hosted access check with a recorded SHA256, as #110 did for NBER), then
rerun this Flow C re-review. The
[#158 implementation record](../../governance/reviews/issue-158-2026-11-29-implementation.md)
records the attempt. This section supersedes the #146 section below only as the
latest dated note; the current state is unchanged.

## Flow C state — 2026-11-29, #146 (C1): newer edition not yet reviewed (history)

**Dated note, 2026-11-29.** The independent review of the #146 (C1) change
([record](../../governance/reviews/issue-146-2026-11-29-c1-independent-review.md),
finding 1) found that the canonical URL (`https://fion.ac/jellyfish.pdf`) now
serves a later edition: title page "Current: November 19, 2026", "First: January
7, 2026", "Job Market Paper". Its figures differ materially from the 4 August
2026 edition reviewed in this brief: 655 firms, 720,542 workers and data from
January 2021 to August 2026 (this brief: 718 firms, 725,938 workers, data to
March 2026); with agents, pull requests opened +35.7%, issues +13.7% (called
"borderline significant"), epics +18.0%, and time from review submission to
merge +56.1%. These figures come from the reviewer's helper-model text
conversion of pages 1–32 only; the new edition's review-process section,
coefficients, standard errors and pre-period plots were not reached. **The 19
November edition has not been reviewed.** Nothing in this brief or in the
repository is based on it, and its figures are recorded here only to identify
the change. The 4 August edition (SHA256 below) is no longer served at the URL.

This is a Flow C trigger (changed or superseded source). Under the
[status model](../../governance/status-model.md#flow-c--changed-or-superseded-source)
the source is set to **Evidence review = Needs re-review**, **Integration audit
= Needs re-verification**, **Last verified = —** here and in the
[Source Registry](../SOURCES.md). The `Verified` / 2026-11-29 proposal that the
#146 verification-proposal commit (F-1) made for this source is **withdrawn**.
The statement in that commit's section that "Source, version and findings are
unchanged" is **withdrawn**: the source version changed. The front-matter
`independent_review = "Confirmed"` records the earlier reviews of the 4 August
edition and its earlier uses; it is not a review of the 19 November edition or
of the #146 use.

Repository use while re-review is pending: the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) keeps
this source's #146 matrix rows (COD-1 `Supports` / `Moderate`; REV-1
(review-process component) `Supports` / `Moderate`; REV-1 (mechanism and
consequences) `Cannot distinguish` / `Moderate`; REV-2 `Cannot distinguish` /
`Weak`; all `jellyfish-firm-telemetry`). They describe the reviewed 4 August
edition, and the register marks its Chen–Stratton figures as from that edition,
superseded by the 19 November edition pending Flow C re-review. No verdict is
raised on this source, and no figure from the new edition is used. The other
uses in `Current use` (`README.md`, `report/01_the_illusion.md`,
`report/02_broken_mechanics.md`, `REFERENCES.md`) also fall under this Flow C
re-review. Follow-up: Flow C re-review of P-2026-04 against the 19 November
edition (new brief version, then a complete re-audit of every use), recorded in
the [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
The dated checkpoints below are history; this section supersedes them as the
current state.

## Final #124 changed-use integration checkpoint — 2026-10-24

The new two-chapter report use was accepted on **actual main** [PR #138](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/138), merge commit `1979e42536813f3ea8ead0511963109f6dc7a1df`, tree `5b24aab45f5b9aedef864ec27b47fc5af4b0c00a`, identical to the independently reviewed PR candidate tree. Exact-main [Main health #40126752751](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/actions/runs/40126752751) succeeded; [independent premerge substantive review](../../governance/reviews/issue-124-2026-10-24-independent-substantive-review.md) and [separately recorded actual-main review](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/124#issuecomment-6388770523) both reported `Confirmed` for their bounded content scope. The [#124 occurrence audit](../../governance/reviews/issue-124-2026-10-24-chapter-source-route-audit.md) checked the altered uses and surviving references, including alternative explanations.

This narrow Flow D finalization restores **Evidence review = Reviewed brief / Integration audit = Verified / Last verified = 2026-10-24** for the **unchanged accepted source object** and the now-reviewed chapter use; it does **not** validate raw data independently, change the source version or assert causal review-hour overload or enterprise-wide negative value. Existing `Current use`, numeric values, prior correction history and contrary findings are unchanged. This metadata step itself still requires a distinct governed PR review, checks, merge and actual-main acceptance before issue #124 may close.

## New chapter-opening changed use — 2026-10-24, #124 (pre-merge Flow D)

The approved Chapter 1 opening adds a new summary of the unchanged **4 August 2026** firm study: approximately **+29.8% added lines, +22.8% PRs**, an uncertain smaller positive tracked-issue completion estimate, and **3.45 more days of PR submission-to-merge elapsed time over a 7.03-day baseline** (approximately 49%). The units are per active worker-month for the coding and tracked-completion results where applicable; elapsed time **is not active reviewer effort**. Different outcome samples and absent between-outcome testing prohibit treating these as a single conversion funnel. Non-random adoption, material pre-adoption movements, selection, coordination, task mix and successful adaptation remain explicit limitations and alternatives. The corrected chapter additionally treats **changing review standards or beneficial scrutiny** as a source-native alternative to a lower-draft-quality or constrained-capacity explanation, following the accepted [source-author/model interpretation](#model-and-source-author-interpretation). It asks for direct comparison of active effort versus elapsed waiting, change size/risk, defects and actual reviewer competence. The study does not itself measure those causal alternatives, active reviewer hours or competent ownership; no overload, quality loss or net-value harm is asserted.

The prior verified #123 README use is historical. For this *new* relying chapter use, reset `Integration audit=Needs re-verification` and `Last verified=—`, retain the accepted `Reviewed brief`/source version/Current use and previous source-review confirmation; an independent review of these **changed #124 bytes** has not occurred. The dated occurrence audit, content PR, main acceptance and later final verification are still required. No other source or protocol is changed.

## Final accepted README use — 2026-10-24, #123

The changed README V2 use merged in [PR #134](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/134) on accepted main `91bce0729227f8a2c4239bbc0edbf700683588fd` (tree `d83d3ea72353d26ab71ce1609f9631874da948ef`); independent [actual-main acceptance](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/123#issuecomment-6386895191) returned `Confirmed` and exact-main CI passed. The [final Flow D record](../../governance/reviews/issue-123-2026-10-24-final-verification.md) and existing occurrence audit justify the proposed final integration status: **Reviewed brief / Verified / 2026-10-24**. It concerns the unchanged **4 August 2026** study; neither raw evidence nor the causal limitations, per-active-worker-month measures, elapsed review time, alternatives and Current use are modified. The pre-merge reset checkpoint below is dated history. Final metadata PR review, merge and actual-main acceptance remain to complete.

## README opening changed-use checkpoint — 2026-10-24, #123

The maintainer selected the exact corrected README V2 in
[#88 comments 6383504860 and 6383542436](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/88#issuecomment-6383542436).
This unchanged **4 August 2026** source supports a condensed opening use that
preserves positive coding-activity estimates, the smaller uncertain tracked-
completion estimate and the reported **3.45 additional elapsed days** over a
**7.03-day** baseline, approximately **49.1%**, after agent adoption.

Coding and tracked-completion outcomes are measured per active worker-month where
applicable. The 49.1% comparison is PR submission-to-merge **elapsed time**, not
active reviewer labor. Adoption is observational and non-random; material
pre-period movement limits causal interpretation. The source supplies no formal
between-outcome test, no proof of zero completion benefit and no universal review
saturation, defect, ownership or downstream-harm result.

The [#123 occurrence audit](../../governance/reviews/issue-123-2026-10-24-readme-route-audit.md)
checks the new README use and retained report/register/bibliography uses. Source
identity, findings, accepted version and `Current use` are unchanged. Flow D
retains **Evidence review = Reviewed brief** and resets integration to **Needs
re-verification / —** pending independent implemented-byte review, accepted merge,
required checks and actual-main acceptance. **Protocol outcome: No protocol
change.** Final verification is not inferred from this checkpoint.

## Final integration checkpoint — 2026-10-23, #110

Integration is **Verified / 2026-10-23** for accepted correction main
`6769de4ed9183f7c956e6980ba7fd0dce29126d8`, tree `7560a286f3e75a08a0a02a6a6affc0364e7b8876`,
merged through [PR #115](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/115). Research, faithful-recording and
[actual-main eligibility](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/115#issuecomment-6366534816)
reviews are **Confirmed**; required candidate and main checks passed.

The [final verification record](../../governance/reviews/issue-110-2026-10-23-final-verification.md) identifies the exact accepted
state and paired status/date completion. Findings, versions, limits and Current
use are unchanged. This verifies repository use, not a fresh reading of every
original, a stronger hypothesis verdict or efficacy of a proposed remedy.

This current checkpoint supersedes the dated history below. The final metadata
PR still has its own review/merge/checks; no future merge, issue closure or
next-issue authorization is asserted by this checkpoint.

## Comparison acceptance history — 2026-10-23, #110

The [independent acceptance report](../../governance/reviews/issue-110-2026-10-23-independent-acceptance.md)
confirms the comparison and integration correction at `22c4f589d7d9eb6adfa1b50138dc17e4471acd8f`.
It states which accepted original-source checks were reused and which fresh
access attempts were unavailable; it does not claim a fresh reading of every PDF.
The factual findings, accepted version, uncertainty and Current use are unchanged.

Evidence review remains **Reviewed brief**. Integration remains
**Needs re-verification / —** until the accepted content is merged and actual-main
checks pass. Independent review is **Confirmed** for the report’s stated content
scope, not for a future merge or a final Verified state. The dated notes below
are history and do not replace this current checkpoint.

## Comparative-use reset history — 2026-10-23, #110

The maintainer [approved T1–T4](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/110#issuecomment-6361681797) after the
[nine-source comparison and exact treatment proposal](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/110#issuecomment-6360324854).
The new [comparison C2](../../report/appendices/mechanism-hypotheses.md#comparison-c2)
uses this same accepted source object. Its findings, version and historical
reviews below are preserved. Flow D retains **Reviewed brief** and resets
integration to **Needs re-verification / —** for the changed use.

Independent review of this new comparison returned **Corrections required**.
The correction distinguishes total firm coverage from the unknown regression
firm counts and restores the per-active-worker-month denominator. Repeated
independent acceptance remains pending; earlier Confirmed reviews certify their
own accepted uses, not this candidate. The
[primary integration record](../../governance/reviews/issue-110-2026-10-23-integration.md) identifies the inspected
surfaces, exact locators and remaining acceptance. No final verification, merge
or confidence promotion is claimed. This checkpoint supersedes older current-
state wording only for the new use; it does not erase earlier acceptance.


## Final integration checkpoint — 2026-10-22, #87

Integration is **Verified / 2026-10-22** for accepted correction main
`72a0b83798df53199341c4c3e96a2313e36c9398`, tree
`32c435ae00593075be60bf26cb1e988656a08a06`, merged through PR #106.
Separate source/content, faithful-recording and actual-main eligibility reviews
are **Confirmed**; required head/main checks passed. The
[final verification record](../../governance/reviews/issue-87-2026-10-22-final-verification.md)
records the exact scope and evidence. Verification concerns the source's bounded
repository uses; it does not establish every hypothesis or proposed remedy.

The maintainer's [approval](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/87#issuecomment-6338461933)
included the README entry/navigation work. The
[impact report](../../governance/reviews/issue-87-2026-10-22-source-impact.md)
preserves the proposal, approval and original review history. This checkpoint
supersedes the pre-merge audit state below; the live issue records acceptance of
the subsequent verification-metadata PR.

## 4 August 2026 edition: identity, exact version and access (history)

**P-2026-04** — Fiona Chen and James Stratton, *Artificial Intelligence in the
Firm: Bottlenecks in Software Production*. Job Market Paper, **4 August 2026**;
first version dated 7 January 2026. Both authors list Harvard affiliations on the
cover. [Canonical PDF](https://fion.ac/jellyfish.pdf), linked from
[Chen's research page](https://fion.ac/) and
[Stratton's research page](https://stratton.scholars.harvard.edu/).

Retrieved 2026-10-22: **78 pages**, 3,509,397 bytes; SHA256
`27f8d1fe0a2c145e700ae8835c997533fb4483e21a11f9c2385186bdb9f7c096`.
Locators below use physical PDF pages, which match the printed page numbers after
the cover. The mutable URL's search cache also exposes an earlier January text;
its sample and numbers are not this edition. PDF metadata and HTTP modification
dates do not replace the edition date on the cover. No original PDF is redistributed.

The cover, author pages and current CV identify a working/job-market paper.
Journal acceptance or completed peer review was not established. Cover disclosures:
Stripe Economics of AI Fellowship, Harvard Kennedy School's Stone Program and
Schmidt Sciences AI at Work funding; Jellyfish data partnership. The partner's
manuscript check concerned proprietary information, not scientific validation.
These relationships are relevant context, not evidence of improper conduct.
The proprietary records and analysis code were not obtained; this review reproduces
published-value arithmetic, **not regressions or raw-data results**.

## Research question, data and population

The study asks how firm adoption of coding assistants and agents relates to coding
activity, tracked software completion, employment and the review process.

| Dimension | Original description and review boundary |
| --- | --- |
| Data period | January 2021–March 2026, Jellyfish customers consenting to research and present through the analysis window (§2.1, p7; selection in §2.2, p11) |
| Overall coverage | 718 firms; 725,938 workers, **not 725,938 software developers** (Table 1, p52) |
| Activity records | 200,945,700 commits; 49,050,030 PRs; 68,281,845 Jira issues; 21,270,247 calendar events (Table 1) |
| Unequal source coverage | Version control: 99.6% of firms; task management: 94.4%; calendars: 29.7%. These are coverage shares, not outcome-specific regression sample sizes |
| Roles | Role information for 372,912 workers; 55.2% classified as software engineering, with other roles including product, revenue and administration (Table 3, p54) |
| Firm composition | Selected software-intensive organizations; mean January 2023 total employment 1,652 (SD 6,015), active Jellyfish engineers 241 (SD 363); substantial heterogeneity (Table 2, p53) |
| Additional data | Revelio employment profiles and partial HR information; a 100-engineer Prolific time-allocation survey; qualitative interviews with an internally inconsistent reported count |

Jira resolution is the authors' output proxy: interview accounts and workflow
examples connect it with completed/deployed work. The study does not independently
verify deployment or useful functionality for every resolved item. An epic is a
larger tracked grouping; neither issue nor epic counts measure user benefit.
The researchers do not observe code contents (p10). Activity/PR metadata therefore
cannot directly establish semantic defects, security or maintainability.

## Exposure, comparator and identification

Firm adoption is the earliest observed signal for a tool category. Business-seat
activation APIs identify Copilot/Cursor assistants and Claude Code; bot accounts,
commit signatures and PR-body signatures identify agents and review tools
(§2.4, pp13–16; Appendix F.1, pp63–65). Personal accounts or unintegrated use can
be missed. Firm adoption does not mean every worker used the tool. Assistant
take-up is restricted to the earlier period to separate it from agents; plots
show up to 16 post-adoption months for assistants and 12 for agents. Agent
adoption is an increment in an environment where assistants may already be used,
not a common pure-AI-versus-no-AI experiment.

The main analysis is a **firm-month staggered-adoption event study**, using
two-way fixed effects, firm/month effects, time-varying controls for baseline firm
size and firm-clustered standard errors. Month −1 is the reference and event-time
tails are binned (§3, pp16–18). Coding and completion outcomes are firm totals
divided by active Jellyfish workers in that firm-month (Figures 6–7), not output
per active labor-hour. Outcome-specific sample sizes and covariance between
different outcome estimates are not reported alongside these figures.

Identification requires comparable untreated trajectories for earlier, later and
non-adopting firms. The authors motivate timing variation through procurement
processes; adoption is **not randomized**. Table 4 (p55) shows adoption timing
related to firm size and some other characteristics. Controls do not establish
that remaining differences are exogenous.

**Material visual diagnostic:** several agent plots have earlier pre-period
estimates below zero that rise toward the reference period, including commits/PRs
(Figure 6C/E), merge latency (11A), change requests (12A) and reviewer participation
(13C). This review does not estimate a joint pretrend test, and the manuscript
does not report one for these outcomes. The figures cannot be described as
demonstrating flat pre-trends or validated causality. Appendix Figure 1 (p56)
compares alternative DiD estimators for **agent lines of code only**; it does not
establish equivalent robustness for all review or completion outcomes.

## 4 August 2026 edition: published estimates and reproduced calculations (history)

These are **pooled coefficients**, not the larger month-12/month-16 endpoint
coefficients. Parentheses contain published standard errors in the same units.
The [calculation record](../../governance/reviews/issue-87-2026-10-22-numeric-checks.json)
retains inputs, formulas, locators and checks. Relative percentages below are
derived as `100 × coefficient / baseline mean`.

| Outcome | Agents: baseline; coefficient (SE) | Assistants: baseline; coefficient (SE) | Interpretation |
| --- | --- | --- | --- |
| Added lines per active worker-month, Fig 6A/B p39 | 5,016.57; +1,494.39 (582.83) | 3,498.08; +420.10 (370.59) | Approximately +29.8% / +12.0%; assistant interval includes zero |
| Commits per active worker-month, Fig 6C/D | 22.58; +4.57 (1.12) | 14.84; +1.40 (0.64) | Approximately +20.2% / +9.4%; positive estimates with intervals above zero |
| Created PRs per active worker-month, Fig 6E/F | 5.34; +1.22 (0.29) | 3.78; +0.19 (0.17) | Approximately +22.8% / +5.0%; assistant interval includes zero |
| Resolved issues per active worker-month, Fig 7A/B p40 | 3.67; +0.12 (0.17) | 2.70; +0.09 (0.10) | Approximately +3.3% for both, with intervals spanning zero |
| Resolved epics per active worker-month, Fig 7C/D | 0.16; +0.01 (0.01) | 0.11; 0.00 (0.01) | Uncertain, coarsely rounded estimates; do not derive precise relative bounds |
| PR submission-to-merge **elapsed days**, Fig 11 p44 | 7.03; +3.45 (1.60) | 9.34; −0.38 (0.97) | Approximately +49.1% / −4.1%; only the agent estimate excludes zero |
| Share of PRs with a formal change request, Fig 12A/B p45 | 13.00%; +11.84 pp (1.01 pp) | 14.23%; +0.94 pp (0.55 pp) | Agent relative change approximately +91.1%; **not a measured defect-rate increase** |
| Review comments per PR, Fig 12C/D | 1.66; +0.58 (0.11) | 1.98; +0.05 (0.07) | Approximately +34.9% / +2.5%; comments are not labor-hours |
| Workers reviewing at least one PR/month, Fig 13C/D p46 | 29.42%; +4.14 pp (1.28 pp) | 21.07%; +1.76 pp (0.61 pp) | Approximately +14.1% / +8.4% relative; extensive participation, not FTE reassignment |

For agents' issue completion, a normal approximation from printed numbers gives
`0.12 ± 1.96 × 0.17 = [−0.2132, 0.4532]` issues per active worker-month, or about
**−5.8% to +12.4%** of baseline. This preserves both the small positive point
estimate and uncertainty. It does not establish zero output benefit. The authors'
approximately 12% upper bound applies to this issue estimate, not every output
measure or epic estimate.

The corresponding approximate intervals are **+7.0% to +52.6%** for agent lines
of code and **+0.31 to +6.59 elapsed days** for merge latency (about +4.5% to +93.7%).
These transformations use rounded published coefficients and a normal critical
value, holding the printed baseline fixed; baseline uncertainty and covariance
are unavailable. Significant coding results plus nonsignificant completion
results are **not a statistical test of their difference**. Comparing the
completion upper bound with the coding point estimate does not test equality
against the full coding interval. No literal fraction of code lost in a common
delivery funnel is calculated.

### Other results that constrain the interpretation

- **Employment (Figures 8–9, pp41–42):** agents' overall log-employment coefficient
  is +0.01 (0.02), and active-engineer log employment −0.04 (0.05). Assistants'
  overall coefficient is 0.00 (0.01); their engineer estimate +0.07 (0.03) has
  differential pre-trends. Junior/senior splits do not establish a broad job-loss
  mechanism. The authors' 13.8% engineering-decline bound is a log-point
  approximation: −0.138 log points corresponds to about −12.9% under exponentiation.
  Short-run selected-firm evidence cannot settle later or economy-wide employment.
- **Coder participation (Figure 13A/B):** agent +1.03 pp (1.24), baseline 43.12%;
  assistant +0.69 pp (0.70), baseline 38.31%. These are uncertain participation
  changes. Coders and reviewers may be the same people; the categories are not
  exclusive departments.
- **PR size (Appendix Figure 5, p60):** agent −67.99 (126.91) lines, baseline
  1,167.97; assistant +66.07 (100.90), baseline 1,167.17. Nonsignificance does not
  prove identical scope, complexity or quality.
- **Task-size checks (Appendix Figure 4, p59):** figure-specific LLM-label
  coefficients are agent +0.02 (0.04), assistant 0.00 (0.03); predicted-cycle-time
  coefficients are −0.02 (0.04) and +0.02 (0.03). The reporting and scale
  ambiguities below limit a strong composition-adjustment claim.
- **Time allocation (Figure 10, p43):** telemetry-imputed shares are coding 42.0%,
  review 18.6%, management 39.5%; survey shares 30.8%, 21.8%, 47.4%.
  The imputation assigns elapsed time since the preceding work signal, capped at
  two hours, to each event, then averages worker shares. Jira resolution counts
  as coding; PR reviews/merges as review. The survey asks 100 Prolific engineers
  about a typical week. These are descriptive allocation proxies, **not adoption
  effects on instrumented active review hours**.
- **AI review tools (Figure 14, p47):** near-80% firm take-up by March 2026;
  23.3% of comments attributed to AI and 10.8% of PRs with at least one AI comment.
  These descriptive measures are not a controlled evaluation of AI-review
  effectiveness. The review-comment treatment outcome is not clearly documented
  as excluding bots; do not relabel every comment as human effort.

## Reporting ambiguities, limitations and search

The following are recorded rather than silently resolved:

1. Main §3.2 (p18) reports **17** interviewees; Appendix B (p48) reports **21**.
   Interview observations can motivate mechanisms but are not a quantified
   prevalence estimate or a controlled ownership test.
2. Main p20 assigns −0.02/+0.02 to the LLM-size measure; Appendix Figure 4 assigns
   these to predicted cycle time and +0.02/0.00 to the LLM measure. Use the
   panel-specific values when needed and preserve the discrepancy.
3. Appendix F.2 (pp66–67) describes labels clipped to 0–3, while the LLM panels
   show baseline means 5.08/5.11 and Appendix Figure 3 labels the prediction in
   hours. The transformation is not explained. Do not invent a conversion or
   treat this as demonstrated equivalence of task size. The model is trained
   against GPT labels, not measured expert task-hours; Table 6's MSE 0.4105 and
   MAE 0.5019 concern agreement with those labels.
4. Main prose rounds assistant reviewer participation to 10%; the precise
   figure values imply about 8.4%. Use the figure values for arithmetic.

Other material limits: selected consenting customers, incomplete adoption signals,
firm rather than individual exposure, changing tools and concurrent organizational
changes, outcome-specific coverage, pre-period movements, follow-up limits,
endogenous active-worker denominators and no accessible raw-data replication.
The handling of PRs that never merge, censoring and the exact bot exclusions in
review outcomes are not adequately specified to reconstruct those estimands.
Jira text-based size estimates and elapsed cycle-time predictions do not supply
ground-truth functionality, complexity, value or quality adjustment.

A bounded 2026-10-22 search checked the canonical PDF, author pages/CV, title and
author searches with correction/critique/replication terms, and author-linked
Jellyfish write-ups. No newer author-linked edition, formal erratum or accessible
independent replication of this exact August analysis was established. The
September 2025 and January 2026 partner write-ups concern earlier work; neither
they nor cached January search text count as independent corroboration. This
search is not a systematic review of all AI development research. The
[impact report](../../governance/reviews/issue-87-2026-10-22-source-impact.md)
preserves the existing positive, null and conflicting evidence packet.

## 4 August 2026 edition: model and source-author interpretation (history)

Sections 5 and Appendix G model code production and review with coding productivity,
an incoming bug probability, a review-detection function and firm optimization.
The model distinguishes more draft output from a change in draft quality. Under
its assumptions, fixed review labor can attenuate the output response; increased
bug probability can increase optimal review intensity. Reallocation or better
technology may relax the constraint. These are analytical comparative statics,
not an estimated full-SDLC production function, mediation analysis or tested remedy.

The authors interpret the activity/completion/review pattern as a review bottleneck
and the comment/change-request shifts as a bug-rate channel. Our review retains
the measured shifts without treating that channel as directly identified: the
paper also permits changing review standards, and it lacks direct code-quality
measurement. Its statement that the bottleneck persists despite AI review is
stronger than a causal effectiveness result supplied by the descriptive uptake
data. Continued human participation can coexist with effective assistance.

## Repository interpretation and comparison with NBER

**Approved treatment in #87, 2026-10-22:** this is material firm-level
evidence that larger coding-activity estimates can coexist with a much smaller,
uncertain tracked-completion estimate and a lengthening review path. It strengthens
the case for evaluating the SDLC as a coupled system. It does not measure a
universal loss of productivity or make every proposed downstream consequence true.

The comparison uses the already accepted **September 2026 P-2026-01 brief**,
[Writing Code vs. Shipping Code](2026-writing-code-vs-shipping-code.md), rather
than reopening #63 or using the uploaded May version as a second study.

| Comparison | Chen–Stratton, August | NBER P-2026-01, September |
| --- | --- | --- |
| Observation/exposure unit | Firm-month; first recorded firm tool adoption, with incomplete worker take-up | Selected individual public-GitHub tool-adopter cohorts; different subscription/telemetry/trace signals |
| Data/design | Jellyfish private organizational activity, January 2021–March 2026; staggered firm DiD | GitHub histories January 2020–May 2026 and Microsoft telemetry; matched historical controls, with async agent outcomes using interrupted time series |
| Normalization | Firm activity/completion divided by active workers | Weekly individual outcomes normalized to own pre-period means; outcome populations differ |
| Coding/output boundary | Added lines, commits, PRs versus resolved Jira issues/epics | Commits/repositories versus recently contributed-to repositories with a GitHub release |
| Main pattern | Agent coding gains, small positive uncertain completion estimates, increased review latency and process activity | Positive release gains alongside larger activity gains; no separate marginal async release estimate |
| Mechanism evidence | Direct review-process indicators; no causal active-hours/capacity or ownership measure | Complementarity model calibration, not measured review overload or ownership |
| User/economic boundary | No linked user outcome or lifecycle return | Separate marketplace series, including modest positive Android usage; no linked individual-to-user ROI chain |

The papers use different analytical data and designs; Jellyfish telemetry is not
presented as a reuse of NBER's panel. They still share parts of the tool/GitHub
ecosystem, and person/repository overlap cannot be quantified from the publications.
Do not add their participant counts or call them disjoint random samples. They
provide convergent bounded observations, not automatically a macro/micro proof
of the same causal mechanism. Chen–Stratton's own NBER citation (p74) is to May,
retrieved June 19; its Appendix Figure 2 is not a comparison to September.

The approved hypothesis treatment is H0-A/COD-1 **Provisional support** for the
observable activity/completion premise; H0-B gains review-process evidence while
its demand/capacity mechanism remains **Open**. REV-1 receives provisional support
for the agent-associated process pattern; its complete causal quality/ownership
proposition remains **Open**. REV-2 and INTG-1/2 remain **Open**. The full node
inventory and symmetric weakening/remedy tests appear in the impact report.

## What this source does not establish

It does not establish active human review hours increasing by 49%, code defects
nearly doubling, failed AI-review assistance, lost understanding/ownership,
industry-wide capacity saturation, burnout, persistent technical debt, higher
TCO, negative ROI or lost user benefit. It does not test the repository's proposed
controls. Those propositions need their own outcome evidence. Positive coding
effects, uncertain positive completion, assistant differences and the absence of
identified broad employment loss remain part of the finding.

## Known uses and repository integration audit

- **Accepted current uses:** `README.md`; `report/01_the_illusion.md`;
  `report/02_broken_mechanics.md`; `report/appendices/mechanism-hypotheses.md`;
  `REFERENCES.md`. The primary index is a navigation route. Actual-main acceptance
  of these uses is recorded in the final checkpoint above.
- **Audit owner:** primary agent `/root`; supporting analyst
  `/root/issue87_existing_evidence` inspected existing uses and all report/protocol
  layers; `/root/issue87_source_identity` assisted source acquisition and arithmetic.
- **Audit state:** Verified after completing/indexing the Reviewed brief, the
  In progress audit and accepted corrections. Original audit baseline was main
  `00d2b65c27d18b78d8f6cbe597a3a6dfe762409a`; accepted main is identified above.
- **Approval, original locators, interpretation limits and complete node outcomes:**
  [#87 impact report](../../governance/reviews/issue-87-2026-10-22-source-impact.md).
- **Occurrence trace and synchronization:**
  [#87 integration audit](../../governance/reviews/issue-87-2026-10-22-integration-audit.md).
- **Numbers:** figure transcription plus normal/relative transformations in the
  linked calculation record; no raw-data replication.
- **Protocol outcome:** No protocol change.
- **Last verified:** 2026-10-22. Report/register integration, all-use audit,
  synchronized state/current-use records, independent integration review and
  actual correction-main acceptance are complete. The newly material NBER
  comparison followed Flow D while retaining its September source/version and
  May/July history. Final metadata acceptance is recorded separately in the issue.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`mixed-results`) / `Weak`; activity
versus delivery output, `Consistent` (`ALT-3, ALT-5`) / `Weak`. The matrices hold the
current labels, and what this brief says elsewhere of its COD-1 rows is history. The
first label rests in part on the results on merged pull requests after assistant
adoption that were added to this brief on the same day. The register is a non-resetting
`Current use` path.

## Independent review

- Primary author: `/root`; source and context analysts named above are coauthors,
  not independent reviewers.
- Independent reviewer: `/root/issue87_independent_review`, who separately read the
  full pinned original, inspected key figures and recalculated core effects.
- Initial candidate assessment outcome: **Corrections required**, 2026-10-22.
  I87-01 identified imprecise deterioration/revision wording in the proposed report
  text; the proposal now names formal change requests/comments neutrally. The
  continuous-presence selection locator was also clarified to §2.2/p11.
- Corrected assessment/proposal: **Confirmed**, 2026-10-22, for brief SHA256
  `b15b7adf77560123a5d9b15a5c5fa6efc06f675fc804b4fc1153ba1e61e10a81`
  and the associated impact/numeric hashes recorded in the impact report. I87-01
  is resolved. This paragraph faithfully records that actual outcome; it does not
  expand its scope to substantive integration or maintainer approval.
- At that proposal checkpoint, source review was `Brief in progress` and
  integration was `Not started / —`. The approved implementation subsequently
  completed/indexed the brief and started the all-use integration audit.
- Independent integration outcome: **Confirmed**, 2026-10-22, by the same separate
  reviewer for commit `1bf92575b4804ef4834660fa24566a2e4692cfb8`, tree
  `82218a60766d19846aabac25c71fd7b1620bbea1`. The integration audit records its full
  scope, all-use trace and checks; no remaining material correction/disagreement.
  The Confirmed field records that actual review, not future merge, main acceptance
  or final verification.
