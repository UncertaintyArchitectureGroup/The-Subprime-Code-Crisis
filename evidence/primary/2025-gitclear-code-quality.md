+++
source_ids = ["P-2025-04"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-10-20"
independent_review = "Confirmed"
current_use = ["README.md", "report/01_the_illusion.md", "report/02_broken_mechanics.md", "report/03_the_aftermath.md", "REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# GitClear: historical code-change and clone signals

## Citation, edition and access

William Harding, Lead Researcher/CEO, Alloy.dev Research / GitClear. *AI Copilot Code Quality: Evaluating 2024's Increased Defect Rate via Code Quality Metrics*. **P-2025-04; primary empirical research; self-published commercial report**, February 2025. Peer review is not established. Footer edition **v2025.2.5**; Updates (PDF p34) states publication on 4 February and no subsequent updates, so the footer is not silently converted into a publication date.

Full [34-page original PDF](https://gitclear-public.s3.us-west-2.amazonaws.com/GitClear-AI-Copilot-Code-Quality-2025.pdf) and [publisher landing page](https://www.gitclear.com/ai_assistant_code_quality_2025_research) inspected 2026-10-20, including appendices and rendered tables. PDF SHA-256: `5c5291d96a25dbba88b6c14993261c969406ee5ac459846f62b82687baf992a5`.

The landing page requests contact details and the older unprefixed PDF URL returns redirect HTML. The accessible original above is on the publisher's public bucket; no form, login, payment or private access was used. The earlier #53 access gap is dated history, resolved for this edition. No raw-database or analysis-code reanalysis was performed; the arithmetic below reproduces published aggregates only.

## Design, population and metric boundaries

Descriptive historical trends, **January 2020–December 2024**, in vendor-selected commercial and open-source repositories. The paper describes the data mix as roughly two-thirds opted-in private corporations and one-third OSS (A2, pp26–27). It does not identify actual AI exposure for each contributor, commit or line, randomize use, or provide an identified AI/no-AI counterfactual. Changing customers and project/task mix can affect year comparisons (A1, p24).

The main operation sample is approximately **211 million meaningful changed lines**; summing A1's 2020–24 denominators gives **211,087,305** (derived). This counts changes, not a stock of unique source lines, developers, or the productivity study's cohort. No-op and other excluded/generated-file changes are omitted (A0/A2, pp23,26). Six operation categories describe change composition; churn overlaps those categories rather than forming a seventh disjoint share.

| Measure | Definition and original locator |
| --- | --- |
| Moved lines | Content relocated to another file/function, allowing leading whitespace changes; a refactoring/reuse proxy, not all refactoring or modularity. A0 p23 |
| Copy/pasted lines | Matching non-keyword contents committed to multiple functions/files within a commit; distinct from commits containing a clone. A0 p23; explanation p11 |
| All-line churn | Authored/pushed code reverted or substantially revised within two weeks, overlapping operations. A0 pp23–24; not measured defects |
| Clone-containing commits | Scanned commits with at least one Type 1 repeated block of ≥5 contiguous nonblank/non-keyword lines. Table p12, A5/A8 pp28,31; not total blocks or all clone types |

## Findings and reproduced arithmetic

For operation shares below, **derived = 100 × A1 operation count / that year's changed-line denominator**, rounded to two decimals. The count table (p24) supplies an inspectable numerator and denominator; this choice does not adjudicate conflicting source versions.

| Metric / year | Numerator / denominator | Derived share |
| --- | --- | --- |
| Moved, 2021 | 9,275,559 / 37,635,351 | 24.65% |
| Moved, 2024 | 5,564,610 / 58,755,703 | 9.47% |
| Copy/pasted, 2020 | 2,431,654 / 27,433,911 | 8.86% |
| Copy/pasted, 2024 | 7,236,304 / 58,755,703 | 12.32% |
| All-line two-week churn, 2020 | 837,906 / 27,433,911 | 3.05% |
| All-line two-week churn, 2024 | 3,331,468 / 58,755,703 | 5.67% |
| Clone-containing commits, 2020 | 139 / 19,805 scanned commits | 0.70% |
| Clone-containing commits, 2024 | 3,764 / 56,495 scanned commits | 6.66% |

The last two fractions reproduce p12; **6.66% is 2024**, not 2025. The block table also counts 9,227/63,566 total detected blocks in those years; those are different numerators. A8 p31 backfilled the largest 1,000 commits by Diff Delta per repository across 2020–23, rather than establishing identical sampling in every year. Treat the contrast as descriptive in those scanned sets, not a representative causal industry effect. Confidence intervals are not reported for these aggregate comparisons.

The new-line revision analysis (pp19–20/A7 p31) uses a separate approximately 45-million-new-line subset and two-/four-week windows. It must not be substituted for the all-line churn series. The authors also acknowledge useful AI-assisted consistency work and that some early revision is beneficial (pp9,19,21); higher counts alone cannot establish waste.

## Source strength

- Source kind: grey or vendor literature. A self-published commercial report
  of descriptive historical trends in the vendor's own data, without
  identified AI exposure or a counterfactual (Citation, edition and access;
  Design, population and metric boundaries). The rubric keeps a comparison
  reported without a stated design, such as before/after vendor telemetry, as
  grey literature.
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
  - Producer authority and track record: Minor concern. William Harding, Lead
    Researcher/CEO, Alloy.dev Research / GitClear; self-published, peer review
    not established (Citation, edition and access). Track record is not stated
    in the brief.
  - Method stated: Minor concern. Period January 2020–December 2024, data mix
    of roughly two-thirds opted-in private corporations and one-third OSS (A2,
    pp26–27), about 211 million changed lines, and metric definitions (A0, A5,
    A8) are stated. Not handled: actual AI exposure, changing customers and
    project/task mix (A1, p24), and clone backfill that differs across years
    (A8, p31). Confidence intervals are not reported for the aggregate
    comparisons, and some main-table values differ from the A1 counts beyond
    rounding (Internal discrepancies and interpretations).
  - Objectivity and conflict of interest: Minor concern. The author is CEO of
    Alloy.dev Research (PDF cover) and the report is published as GitClear
    research; Appendix A3 (p. 27) shows that GitClear sells subscriptions to
    code analytics and a Pull Request Review tool (read in the original on
    2026-12-17, PDF, A3, p. 27; the brief elsewhere records only "the
    analytics/review products described in A3 (p27)", without naming them or
    saying they are sold by subscription). The
    data are opted-in private corporations' and OSS repositories analysed with
    a proprietary classification. Funding is not stated: the PDF text has no
    funding, sponsor or conflict statement (text search of the 34-page PDF on
    2026-12-17). Product: GitClear code analytics and Pull Request Review
    tool; judgment: a link is visible, but these are not tools of the kind the
    study evaluates (AI coding assistants), so the mark stays at `Minor
    concern`; whether code analytics count as "of the kind" is open for the
    maintainer.
  - Date and currency: Minor concern. Published 4 February 2025, edition
    v2025.2.5, observed data to December 2024; its 2025 rows are projections
    (Citation, edition and access; Internal discrepancies and
    interpretations).
  - Cites own sources: Minor concern. The yearly counts and denominators
    behind the shares are printed (A1, p24; p12), so the published aggregates
    can be checked; the raw data, classification and clone backfill are
    proprietary, and the cited DORA and clone studies are not reviewed here
    (Internal discrepancies and interpretations).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature
  with a stated method that includes a comparison; no major concerns.

## Internal discrepancies and interpretations

- The main p7 table reports moved 24.8% (2021)/9.5% (2024), and copy/paste 8.3% (2020)/12.3% (2024). Some main-table values differ from A1's counts/shares beyond rounding. Page 10 also uses 16.9%/44% for a decline whose main table has 15.8%/39.9%. Preserve these as source reporting discrepancies, not repaired data.
- The main text's eight-fold/approximately ten-fold clone language (pp5,12) does not consistently specify or reproduce the p12 endpoints; the report uses counts/shares instead. The current landing graphic has a different historical series and labels 6.66% as a 2025 estimate. No authoritative reconciliation was found; the pinned PDF table governs the explicitly identified PDF result, without treating the landing graphic as equivalent.
- A1's 2025 rows are projections in a February 2025 report, not observed full-year outcomes. They are excluded from the observed comparison.
- A6 pp29–31 is the author's rough historical Copilot-context estimate. It assumes file sizes and characters/token and admits no documented limit; “ten files” is not a measured general model capability. Its own 3,750 tokens/file and 8,000-token assumption yield about 2.13 files (derived), rather than its prose's roughly three. No current product specification is established here.

**Source-author interpretation:** these patterns threaten maintainability and may reflect growing AI use. **Repository interpretation:** they motivate local measurement of duplication/rework and review effort; they do not prove causation, universal loss of reuse, indexability decline, review-agent failure or lifecycle TCO. The paper's cited DORA/clone studies and generated literature synopsis are not independently reviewed empirical findings of this dataset and are not adopted as such.

Limitations include selection, unbalanced/changing samples, proprietary classification and clone backfill, no direct exposure or downstream outcome identification, no independent replication, and internal reporting differences. The author leads a company selling the analytics/review products described in A3 (p27), a documented commercial interest; no separate study-funding declaration was identified. This is a conflict to disclose, not evidence of misconduct.

## Repository use and placement

- `report/01_the_illusion.md`: Ch1 separate quality block/references and bounded relying interpretation; Ch4 source boundary.
- `report/02_broken_mechanics.md`: Ch6 context/reuse/agent scenario, with observed proxies separated from proposed mechanisms.
- `report/03_the_aftermath.md`: Ch8 dependent summary bounds the review-automation scenario without a measured net-burden claim.
- `README.md`: separate Evidence Map navigation; `REFERENCES.md`: pinned full citation/access.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): a `Cannot distinguish` / `Weak` row in the DES-1 matrix and one sentence in the Design node text, quoting the derived moved-line and clone-commit shares above. The register is a non-resetting `Current use` path.
- [Issue #59 trace](../../governance/reviews/issue-59-2026-10-20-gitclear-audit.md): every occurrence, numbers/units, interpretation and placement; protocol outcome **No protocol change**.

## Repository integration audit

- Integration audit: **Verified**; Last verified: **2026-10-20**. All-use corrections and independently Confirmed review metadata merged in PR #70. Checked default branch `69c8a1b20ce2404ab6b2e65f6315669f08975cf7`, tree `2d1b471f9d642283c1650644746c8659d4022329`, identical to Confirmed metadata; exact-main Main health39483238001 and local119tests/contract/state/RI passed. The dated #59 audit records every completion gate. This verifies bounded repository integration, not proprietary-data validity or causal AI effects.
- Protocol outcome: No protocol change — existing local diagnostic/proposed controls do not derive a validated threshold from this source.

## Independent review

- Primary agent: /root; flow B; date: 2026-10-20.
- Independent reviewer /root/review_issue59, 2026-10-20: **Confirmed** at local `f278d6f5be877bd2acb9d3ed91856ecc1f3db92d`, tree `08f98726e8773eba5131e5e99339875c0191831c` (remote PR #70 head `64797cc2182abfcf312f728f3653ef0fcffb0b42`, identical tree). Independently reopened both originals, checked all tables/arithmetic/occurrences/placement/protocols and structural/trusted-base checks. No material correction or additional decision found. Source discrepancies remain explicit limitations. PR #70 merged and checked-main acceptance passed at `69c8a1b`; final-state fields record that completed correction state. Final metadata review and resulting default-branch acceptance are recorded at the live issue/PR.
