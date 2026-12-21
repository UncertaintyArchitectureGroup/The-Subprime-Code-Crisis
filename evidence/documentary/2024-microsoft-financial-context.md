+++
source_ids = ["D-2024-03"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-10-21"
independent_review = "Confirmed"
current_use = ["README.md", "report/01_the_illusion.md", "report/02_broken_mechanics.md", "report/03_the_aftermath.md", "report/appendices/cost-context.md", "REFERENCES.md"]
+++

# Microsoft FY2024: preserve the fiscal-year boundary

## Citation, version and documentary purpose

[Microsoft 2024 Annual Report / FY2024 financial statements](https://www.microsoft.com/investor/reports/ar24/index.html). Primary documentary source; issuer’s historical consolidated financial record, accessed **2026-10-20**. Publisher HTML and financial tables inspected through public retrieval; direct local download returned403. No local-byte hash or unavailable file access is claimed.

The review checks the listed original statement lines and adjacent definitions, not every claim in the annual report. The financial statements’ audit does not independently validate this repository’s AI interpretation.

## Scope, units and documented figures

Period: **FY2024 (1 July 2023–30 June 2024)**. All adopted input amounts are **USD millions**; display billions divide by1,000. Cash-flow parentheses denote outflows; the table shows positive spending magnitudes, not gains. The comparator is the specified issuer period, not an AI/no-AI counterfactual.

| Accounting line | Exact original locator | Reported USD millions | Converted USD billions |
| --- | --- | --- | --- |
| Research and development | Operating Expenses; Income Statements, year ended June 30 | 29,510 | $29.510B |
| Additions to property and equipment | Cash Flows Statements, investing activities, year ended June 30 | 44,477 | $44.477B |

## Reconciliation and removed uses

The amounts belong to FY2024 ending June 30, not the other companies’ CY2024. The cash-flow additions line is not a complete measure of all cash and noncash capital investment. The former ~$64B CY run-rate extrapolation and ~$80B 2025 plan are withdrawn from this comparison rather than presented as like-for-like actuals. R&D covers broad product engineering; cash PPE investment does not identify an AI-coding verification budget. Expense/cash-flow measures are not added into a TCO total.

## Interpretation, limitations and incentives

**Source-author position:** issuer-reported results and management’s discussion. **Repository interpretation:** contextual scale and an accounting caution; none of these totals enters the scenario model. The statements do not establish enterprise AI ROI, minimum transformation spend, causation, senior review needs or marginal customer costs. Different companies, fiscal periods, classifications, depreciation/leases and shared assets limit comparability. Public issuer reporting and management incentives remain distinct from independent AI-effects research; no misconduct is inferred.

## Source strength

- Source kind: grey or vendor literature. The issuer's 2024 Annual Report and
  FY2024 financial statements, a primary documentary financial record; it
  reports no research design, and "The comparator is the specified issuer
  period, not an AI/no-AI counterfactual" (Citation, version and documentary
  purpose; Scope, units and documented figures).
- Design (studies): Not applicable. No research design; see the
  grey-literature items.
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
  - Producer authority and track record: No concern for the figures used.
    Microsoft's own 2024 Annual Report / FY2024 financial statements,
    publisher HTML and financial tables inspected through public retrieval;
    direct local download returned 403 and no local-byte hash is claimed.
    The issuer is the first-hand record of its own consolidated accounts
    (Citation, version and documentary purpose).
  - Method stated: No concern for the figures used. Period FY2024 (1 July
    2023–30 June 2024), unit USD millions, sign convention and the statement
    and line of each figure are given (Operating Expenses and Income
    Statements; Cash Flows Statements), and the brief states that the
    cash-flow additions line is not a complete measure of all capital
    investment (Scope, units and documented figures; Reconciliation and
    removed uses). Cash PPE investment "does not identify an AI-coding
    verification budget"; that limits fit, which is judged beside each
    matrix row.
  - Objectivity and conflict of interest: Minor concern. The source is
    "issuer-reported results and management’s discussion", and "Public
    issuer reporting and management incentives remain distinct from
    independent AI-effects research; no misconduct is inferred"
    (Interpretation, limitations and incentives). A funding or conflict
    statement: not stated in the brief; a reviewer's search of the annual
    report page on 2026-12-20 for 'conflict of interest' found none. Product: the figures used are company-wide expense and cash
    lines that evaluate no tool, and the brief does not record what
    Microsoft sells; judgment: the issuer's interest in its own reporting is
    visible, but the condition for `Major concern` (a product of the kind a
    study evaluates) does not arise for these lines.
  - Date and currency: No concern. A published record for the closed fiscal
    year FY2024, accessed 2026-10-20; the figures are used only as FY2024
    actuals, and the former ~$64B run-rate extrapolation and ~$80B 2025 plan
    are withdrawn (Scope, units and documented figures; Reconciliation and
    removed uses).
  - Cites own sources: Not applicable. The figures are the issuer's own
    financial statements, the primary record; the brief refers to "The
    financial statements’ audit", which "does not independently validate
    this repository’s AI interpretation" (Citation, version and documentary
    purpose).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature,
  an issuer's annual report with stated period, units and lines; no major
  concerns.

## Repository use and placement

The exact table belongs in the **cost-context appendix**, not as a budget needed to reproduce an AI productivity result. Ch2 links that boundary. README/REFERENCES provide navigation. The hypothetical sensitivity model uses no corporate totals or allocation inferred from these statements.

## Repository integration audit

- Flow B for existing records; Flow A for the two explicitly registered original surveys/models. Sol checkpoint 2026-10-20 was In progress; the initial Astra review required corrections. Current audit owner /root, 2026-10-21: integration **Verified**, Last verified **2026-10-21**; the independently Confirmed correction is merged and its exact default-branch tree/checks verified below.
- [Occurrence/placement trace and Astra handoff](../../governance/reviews/issue-60-2026-10-20-cost-audit.md) record the Sol occurrence review, arithmetic, nearby conclusions, README and protocols; the subsequent Astra review below identifies an omitted dependent conclusion. Protocol outcome: **No protocol change**; no monetary threshold or validated ROI follows from this source.
- The bounded economic/model-choice/source-placement correction is independently Confirmed at the latest checkpoint below. The correction merged in PR72 and exact main99df797 was checked; final state verification is recorded below.

## Independent review

- Primary /root; independent /root/review_issue60_implementation, 2026-10-20: **Confirmed**, bounded Sol implementation/source/arithmetic review of `9c5e12039b6a3895ae78c48157dd053b231faade`, tree `dca2170547449cd11df55e590dcb9c88b431e6cc` (remote PR #72 commit `8898ee0a9430079ba9a2c55f7c32cd5bf382aca4`, identical tree). Initial findings R1 (unsupported Ch3 quantified adverse costs) and R2 (index placement) independently confirmed resolved. Original-source values, all 24 model outputs, 126 tests and repository/RI/trusted-base checks passed. Full correction history and review limits are in the audit; this outcome does not approve the economic model, merge, Verified or closure.
- Astra analytical review, 2026-10-21: **Corrections required**, primary /root; independent /root/astra_cost_economics and /root/astra_cost_sources. [Pinned review, original checks and Sol correction task](../../governance/reviews/issue-60-2026-10-21-astra-review.md): A60-01 requires a conditional Ch3 conclusion; A60-02 corrects the quality comparator; A60-03 is a nonblocking cash-boundary clarification. Retained source values/placement are supported, but the shared cost argument remains inconsistent. This is an integration defect, not a finding that this source is numerically wrong. Prior bounded Sol confirmation is preserved; no merge, Verified or closure.

## First Sol correction checkpoint — 2026-10-21

At candidate514d014, [the correction trace](../../governance/reviews/issue-60-2026-10-21-sol-corrections.md) addressed A60-01/02 and nonblocking A60-03; source findings, limitations and Current use were then unchanged. Independent re-review returned Corrections required for the omitted A60-04 downstream uses. That historical outcome remains intact; the added uses and later acceptance follow below.

A60-04 correction also covers the R2 sponsor-cost paragraph and R3 budget/resource reprises, now listed in Current use as **indirect synthesis of the shared Chapter2 cost comparison** (trace H15/H16). No new finding or corporate/market calibration is attributed to this source. Other R2/R3 claims remain outside this bounded acceptance.

## Correction re-review before merge — 2026-10-21

Primary /root (Sol); independent /root/astra_cost_economics and /root/astra_cost_sources: **Confirmed**, bounded economics/inference, source integration and placement, for local `59324326c2135860f332a820bf956eb7ec1f7e69`, tree `b844181d7db07e5b4a35d2d9f37caca2ce3a5e79`. A60-01/02/03/04 are resolved. [Actual findings, correction loop and checks](../../governance/reviews/issue-60-2026-10-21-sol-corrections.md) preserve the earlier Corrections required reviews. Broader #61/#63/#64 claims are not accepted. At that checkpoint integration remained In progress / — pending accepted merge and checked default-branch state; the later verification follows below.

## Final default-branch verification — 2026-10-21

[Final verification record](../../governance/reviews/issue-60-2026-10-21-final-verification.md) checks merged PR72 at default-branch `99df79758e29357a40cf862b77b6afe9c5407796`, tree `a67205adc909286f425e041d8dfc352c9293c517`, identical to the independently accepted content/recording. Exact-main Main health39511925110 succeeded. A60-01–04 are resolved; source findings, limits, use paths and protocol outcome are synchronized. Integration **Verified**, Last verified **2026-10-21**, independent_review **Confirmed**. The status-update candidate itself still requires independent recording review and checked integration before #60 closure; see live PR/issue evidence. This verifies this source's bounded uses, not every other assertion in its report files.
