+++
source_ids = ["P-2025-06"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-10-21"
independent_review = "Confirmed"
current_use = ["README.md", "report/01_the_illusion.md", "report/02_broken_mechanics.md", "report/03_the_aftermath.md", "report/appendices/cost-context.md", "evidence/secondary/2026-inference-cost-commentary.md", "REFERENCES.md"]
+++

# Menlo 2025: survey-informed market estimates, not maintenance costs

## Citation, version and access

Tim Tully, Joff Redfern, Deedy Das and Derek Xiao, Menlo Ventures. *2025: The State of Generative AI in the Enterprise*, **9 December 2025**. [Original HTML](https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/), [publisher-linked 18-page PDF](https://menlovc.com/wp-content/uploads/2025/12/menlo_ventures_enterprise_ai_report-2025-123125.pdf). Self-published original survey/model report; peer review not established. Accessed2026-10-20; relevant findings/methods checked in both versions; PDF p2 rendered. HTML SHA-256 `c4038546188db38efd1624ae91e1c3eec60c83351aec11208ca3a15348216264`; PDF `188beb79a303f028869f86725f60830d14cbcd31b175e94f03075a5bfcf28290`. The later filename suffix is not silently substituted for the cover publication date.

## Question, design, population and units

Enterprise generative-AI adoption/spending and market composition. Methods p18/HTML “Data Sources and Methodology”: survey of **495 U.S. enterprise AI decision-makers**, with a research firm, **7–25 November 2025**; companies actively using AI. Market sizing also uses public information, industry analysis and a bottom-up revenue model. The market-dollar estimates are not simply audited invoices from495 companies, an identified causal effect or the whole global cost of AI.

## Findings and derived result

PDF p2 / “Follow the Money” reports estimated generative-AI spending **$37B in 2025 versus $11.5B in 2024**. Footnote4 revises the historical baseline to exclude inference, previously included in older reports. Scope excludes chips, inference/model serving and embedded AI features; includes foundation models, training/AI infrastructure and applications. Do not equate this market boundary with total infrastructure budgets.

Derived from rounded reported estimates: `(37 / 11.5 − 1) × 100 = 221.739…%`; level ratio `37 / 11.5 = 3.21739…`. **321.739% of baseline is not a 321.739% increase.** Display +221.7% or about 3.2 times the baseline; do not adopt Markus’s +320% headline. These are not confidence intervals or precise raw-data totals. PDF p12/HTML infrastructure section separates foundation-model APIs $12.5B from total infrastructure $18B; the secondary commentary conflates these. The report itself interprets adoption as valuable growth, not evidence of maintenance waste.

## Source strength

- Source kind: study (self-published original survey/model report; peer
  review not established; Citation, version and access).
- Design (studies): descriptive, survey or case study. A survey of 495 U.S.
  enterprise AI decision-makers with a research firm, 7–25 November 2025, of
  companies actively using AI; market sizing also uses public information,
  industry analysis and a bottom-up revenue model (Question, design,
  population and units). The spending estimates relied on, $37B in 2025
  against $11.5B in 2024 (PDF p2), are model estimates (Findings and derived
  result).
- Selection: Major concern. U.S. enterprises actively using AI only;
  sampling frame and nonresponse are insufficient for independent
  reconstruction (Question, design, population and units; Interpretations
  and limitations).
- Confounding: Major concern. The spending comparison relied on, $37B in
  2025 against $11.5B in 2024, is a difference between two years' estimates;
  footnote 4 revises the 2024 baseline's boundary, and the brief records that
  "A spending rise can reflect useful adoption, new applications, scale, mix
  or prices" (Findings and derived result; Interpretations and limitations).
  How other changes between the two years were handled is not stated in the
  brief; original not opened on 2026-12-20 (the publisher host was refused by
  the proxy).
- Measurement validity: Minor concern. The boundary is stated: foundation
  models, training/AI infrastructure and applications are included; chips,
  inference/model serving and embedded AI features are excluded; footnote 4
  revises the 2024 baseline to exclude inference (Findings and derived
  result). Private-company revenues are estimates, and the totals are not
  audited invoices (Question, design, population and units; Interpretations
  and limitations).
- Precision and reported uncertainty: Major concern. Uncertainty intervals
  are insufficient for independent reconstruction (Interpretations and
  limitations), and no interval or standard error is recorded for the
  spending estimates (Findings and derived result).
- Conflict of interest: Minor concern. "Menlo invests in the ecosystem and
  identifies portfolio companies" (Interpretations and limitations). Product
  and judgment: the brief records that Menlo "invests in the ecosystem and
  identifies portfolio companies", not a product or service that Menlo sells; a financial link is visible, but the rule's
  condition, selling tools of the kind studied, is not shown, so the mark is
  the one for an unstated conflict statement. Whether an investor's
  portfolio interest counts is open for the maintainer. A funding or
  conflict-of-interest statement is not stated in the brief; original not
  opened on 2026-12-20 (the publisher host was refused by the proxy).
- Transparency of data, method or code: Major concern. Raw observations and
  detailed market weights are insufficient for independent reconstruction
  (Interpretations and limitations).
- Grey literature only: Not applicable (the source reports a survey design).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive (survey and market model); four major concerns (selection,
  confounding, precision, transparency).

## Interpretations and limitations

**Source-author interpretation:** broad adoption, returns and demand; optimistic boom narrative, plus Jevons-style interpretation/predictions. **Repository interpretation:** market context only. A spending rise can reflect useful adoption, new applications, scale, mix or prices; it does not establish code debt, falling net ROI or more required verification work. No matched quality/time/model price index identifies the proposed rebound mechanism.

Methods limit survey coverage to U.S. enterprises; private-company revenues are estimates as of December 2025. Sampling frame, nonresponse, raw observations, detailed market weights and uncertainty intervals are insufficient for independent reconstruction. Menlo invests in the ecosystem and identifies portfolio companies; its commercial interest is explicit, not proof of bias or misconduct. Predictions and other cited studies are not independently accepted by this review.

## Repository use and placement

Ch2 provides a short qualified market-context pointer. The appendix holds the exact comparison and revised boundary; README/REFERENCES identify the original. The Markus brief compares its retelling against this original. No market total calibrates the hypothetical cost model.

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
