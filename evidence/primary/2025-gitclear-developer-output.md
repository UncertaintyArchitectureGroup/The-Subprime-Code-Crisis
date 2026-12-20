+++
source_ids = ["P-2025-05"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-10-20"
independent_review = "Confirmed"
current_use = ["README.md", "report/01_the_illusion.md", "report/02_broken_mechanics.md", "report/03_the_aftermath.md", "REFERENCES.md"]
+++

# GitClear: separate developer-output measures

## Citation, version and access

Bill Harding, CEO/Programmer, GitClear. *How much more productive are AI-powered developers? Large sample productivity data*. **P-2025-05; primary empirical research; self-published commercial measurement report**, not established as peer reviewed. [Publisher](https://www.gitclear.com/research/ai_tool_impact_on_developer_productive_output_from_2022_to_2025) displays last updated **1 October 2025**. Its [full public embedded original](https://public.amplenote.com/embed/w32ZX4GJ7ZwJasUQ1K7kqLqE) also contains later update text; the page date does not establish an immutable historical version.

Full embedded report, original tables and figures inspected **2026-10-20**. Acquired embed URL also included publisher-host/style parameters; HTML snapshot SHA-256 `8e33c8bfbc3df94a47c1c9fc450d0baeeccb8f4959f49c4092b221a2e8bb19aa`. No raw GitHub/GitClear database, spreadsheet or analysis-code rerun; simple aggregate arithmetic is identified below. This is a different source/sample from GitClear's quality report.

## Research question, design and sample

Descriptive comparisons of output against 2022, concurrent with widespread AI adoption, **not** an individually observed AI-use treatment/control experiment. The original says actual AI use is not directly measured in this analysis. Popularity/adoption surveys cited by the author do not assign exposure to these records.

| Method / exact original section | Population, unit and window | Reported 2025 contrast versus 2022 |
| --- | --- | --- |
| Method 1: aggregate commit distribution | Same 17,341 GitHub contributors with ≥500 commits in each studied year, excluding usernames ending in “bot.” Annual counts; 2025 is trailing 365 days in September/October 2025, not completed calendar 2025 | Median 1,162→1,241: +6.8%. Mean has unresolved reporting discrepancy below |
| Method 2: individual baseline ratios | Same cohort; calculate each contributor's percent change against their own 2022 count, then summarize ratios | Median +6.1%; mean +49.5%. This is not the ratio of cohort medians/means |
| Method 3: proprietary Diff Delta | GitClear sample varies: 132 in 2022, 286 in 2025. Annual metric; method appendix excludes contributors without sufficient January activity; the trailing-window footnote specifically describes commit counts, not all four methods | Median 40,140→45,799: +14.1%; mean 49,319→52,318: +6.1% |
| Method 4: added-line output | Selected developer-month records: ≥50 commits/month and ≥10 added lines; monthly lines added grouped by year. Table labels sample size 655→3,162, but does not establish these as unique contributors; sample composition changes | Mean 1,314→3,037: +131.1%; median 921→1,624: +76.3% |

Methods 3/4 use opted-in commercial/OSS GitClear data, not Method 1/2's matched-person cohort. The report does not provide an equally precise 2025 endpoint for every measure; do not silently apply the commit-count 365-day window to all metrics. Its approximately 75,000 developer-years headline is not a count of independent developers; Methods 1/2 reuse the same people. The table values are reported descriptive contrasts; uncertainty intervals/causal identification are absent. Earlier Diff Delta results include a negative median contrast in 2023 (−12.6%), so the trajectory is not uniformly positive.

## Calculations and source reporting discrepancy

- **Derived reproduction of source's median composite:** `(6.8 + 6.1 + 14.1) / 3 = 9.0%`, using Methods 1–3. The repository's former two-input formula `(6.1 + 14.1) / 2 = 10.1%` could not yield 9.0%. Even the corrected composite mixes different estimands/cohorts and twice weights commit-based metrics from the same cohort. It is not net delivery productivity, an AI causal effect or a cost-adjusted outcome; the report presents the component measures separately instead.
- **Unresolved Method 1 mean:** its method table/text gives +34.1%, consistent with `(2062 / 1538 − 1) × 100 = 34.07%` from rounded printed means. The later average-output summary gives **+7.1%**. The source's displayed mean composite +20.9% uses `(7.1+49.5+6.1)/3`, rather than the method section's mean. No authoritative correction was located. Both locators remain documented; neither Method 1 mean nor the dependent mean composite is adopted as a headline estimate.
- Method 4's reported +131.1%/+76.3% reproduce, after rounding, the mean and median level ratios above. They are changes in selected monthly added-line output, not a measured doubling in every team's review intake or a throughput multiplier.

## Source strength

- Source kind: grey or vendor literature. A self-published commercial
  measurement report of descriptive comparisons of output against 2022,
  without directly measured AI use or a treatment/control comparison
  (Citation, version and access; Research question, design and sample). The
  rubric keeps a comparison reported without a stated design as grey
  literature.
- Design (studies): Not applicable. Year-over-year descriptive comparisons;
  see the grey-literature items.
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
  - Producer authority and track record: Minor concern. Bill Harding,
    CEO/Programmer, GitClear; self-published; peer review not established
    (Citation, version and access). Track record is not stated in the brief;
    original not opened on 2026-12-20 (the publisher and embed hosts were
    refused by the proxy).
  - Method stated: Minor concern. Four methods with population, unit and
    window are stated: 17,341 GitHub contributors with at least 500 commits
    in each studied year (Methods 1–2), Diff Delta samples of 132 in 2022 and
    286 in 2025 (Method 3), and selected developer-month records labelled
    655 and 3,162 (Method 4) (Research question, design and sample). Not
    handled: actual AI use, which is not measured; differing cohorts and
    windows; survival/high-activity selection, task/project and employment
    changes and time trends (Research question, design and sample;
    Interpretation, limits and conflicts). Uncertainty intervals are absent,
    and the Method 1 mean is reported as +34.1% and as +7.1% without an
    authoritative correction (Calculations and source reporting
    discrepancy).
  - Objectivity and conflict of interest: Minor concern. The brief records
    that "the author leads GitClear, whose product calculates the metric and supplies some of the
    data"; separate study-funding information was not identified
    (Interpretation, limits and conflicts). Product and judgment: GitClear's
    code-measurement product, which calculates Diff Delta; a link is visible,
    but the brief does not record that GitClear sells AI coding tools, the
    kind of tool whose spread the report discusses, so the mark stays at
    `Minor concern`; whether code-measurement products count as "of the
    kind" is open for the maintainer. A funding or conflict-of-interest
    statement is not stated in the brief; original not opened on
    2026-12-20.
  - Date and currency: Minor concern. The publisher displays last updated
    1 October 2025, and the page date does not establish an immutable
    historical version; the 2025 commit counts are a trailing 365 days in
    September/October 2025, not calendar 2025 (Citation, version and access;
    Research question, design and sample).
  - Cites own sources: Minor concern. Medians, means and sample sizes are
    printed, so the published contrasts can be checked; no raw GitHub/GitClear
    database, spreadsheet or analysis code was rerun, Diff Delta is
    proprietary, and the popularity/adoption surveys the author cites are not
    recorded in the brief (Citation, version and access; Research question, design
    and sample; Interpretation, limits and conflicts).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature
  with a stated method that includes a comparison; no major concerns.

## Interpretation, limits and conflicts

**Source-author interpretation:** increased output plausibly reflects AI's spread, with maintenance risks and concentrated gains among high-output developers. **Repository interpretation:** the positive activity changes are useful descriptive evidence, and their differing size shows why measurement choice matters. A larger code count does not itself establish more value, more defects or higher maintenance cost. There is no observed senior/junior conversion ratio or tested review-agent performance in this dataset.

Confounders include survival/high-activity selection, task/project and employment changes, time trends, unobserved exposure and differing cohorts/windows. Diff Delta is a proprietary weighted code-change measure, not literal lines or validated shipped value; code, commits and time are different units. Raw data/queries were not independently reproduced here. No downstream review-time, release, defect, total-cost or human cognitive-load outcome establishes net benefit/harm. Commercial interest is explicit: the author leads GitClear, whose product calculates the metric and supplies some of the data; separate study-funding information was not identified. No misconduct is inferred.

## Repository use and placement

- `report/01_the_illusion.md`: distinct Ch1 output comparison, arithmetic/boundary, relying hypothesis/references; Ch2/Ch4 remove universal volume extrapolation.
- `report/02_broken_mechanics.md`: Ch5 conditional review-intake scenario instead of a universal staffing multiplier.
- `report/03_the_aftermath.md`: Ch8 separates the conditional automation case from observed output metrics.
- `README.md`: Evidence Map brief navigation; `REFERENCES.md`: full source/edition/access citation.
- [Issue #59 trace](../../governance/reviews/issue-59-2026-10-20-gitclear-audit.md) records all-use, numerical and placement checks; **No protocol change**, since local diagnostic/proposed controls do not derive thresholds from these estimates.

## Repository integration audit

- Integration audit: **Verified**; Last verified: **2026-10-20**. All-use corrections and independently Confirmed review metadata merged in PR #70. Checked default branch `69c8a1b20ce2404ab6b2e65f6315669f08975cf7`, tree `2d1b471f9d642283c1650644746c8659d4022329`, identical to Confirmed metadata; exact-main Main health39483238001 and local119tests/contract/state/RI passed. The dated #59 audit records every completion gate. This verifies bounded repository integration, not proprietary-data validity or causal AI effects.
- Protocol outcome: No protocol change — existing local diagnostic/proposed controls do not derive a validated threshold from this source.

## Independent review

- Primary agent: /root; flow B; date: 2026-10-20.
- Independent reviewer /root/review_issue59, 2026-10-20: **Confirmed** at local `f278d6f5be877bd2acb9d3ed91856ecc1f3db92d`, tree `08f98726e8773eba5131e5e99339875c0191831c` (remote PR #70 head `64797cc2182abfcf312f728f3653ef0fcffb0b42`, identical tree). Independently reopened both originals, checked all tables/arithmetic/occurrences/placement/protocols and structural/trusted-base checks. No material correction or additional decision found. Source discrepancies remain explicit limitations. PR #70 merged and checked-main acceptance passed at `69c8a1b`; final-state fields record that completed correction state. Final metadata review and resulting default-branch acceptance are recorded at the live issue/PR.
