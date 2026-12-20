+++
source_ids = ["S-2025-07"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-29"
independent_review = "Confirmed"
current_use = ["TERMINOLOGY_AND_ATTRIBUTION.md", "REFERENCES.md"]
+++

# Patzak / AWS: measure the delivery system, not coding speed

## Current state — 2026-11-29, #153

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(R0 candidate C18 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145)).
Evidence review is **Reviewed brief**; integration audit is proposed as **Verified / 2026-11-29** in this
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

Matthias Patzak (AWS Executive in Residence),
[*Measuring the impact of AI assistants on software development*](https://aws.amazon.com/blogs/enterprise-strategy/measuring-the-impact-of-ai-assistants-on-software-development),
AWS Enterprise Strategy blog, displayed **29 October 2025**; page metadata shows a
modification on **5 November 2025** (R0 recorded only the October timestamp).
What changed on 5 November is unknown; the text reviewed is the current page.

**S-2025-07; secondary evidence (practitioner analysis and measurement
proposal).** Not peer reviewed. Read on 2026-11-29 through WebFetch (helper-model
text conversion; quotes confirmed by exact-string prompts; direct download refused
by the egress proxy). A later Patzak post of 2026-01-07 (R0 C19, context only)
is not registered.

## Purpose, scope and method

An executive essay proposing how to measure AI assistants' impact: a cost metric
and outcome metrics, with A/B comparison of similar teams over two to three
release cycles recommended. It presents no study data.

## Documented statements (verbatim checks)

- "When you use AI assistants to speed up coding, bottlenecks shift elsewhere in
  the value stream", with "pull request review queues" given as an example.
- "we must look beyond individual developer productivity".
- Cost to Serve Software (CTS-SW), total delivery cost divided by delivery units,
  "measures the entire delivery system's performance".
- Organizations should "measure and optimize their entire value delivery system,
  not just their coding speed".
- Proposed metrics also include delivered business value (conversion, revenue,
  fewer service calls), customer cycle time, throughput, quality and reliability,
  and team satisfaction.
- The only number, a 15.9% year-over-year cost reduction using CTS-SW in 2024,
  refers to a linked AWS post about developer experience at Amazon, not to AI
  assistants; it is not reviewed or adopted.

## Derived findings

None.

## Source-author interpretation

Local coding speed-ups move the constraint downstream; executives should measure
cost and value across the whole delivery system and test AI tools by comparing teams.

## Repository interpretation

A dated vendor-executive statement of the thesis, the mechanism and a business
value endpoint (R0: E1, E2, E6 Yes). Its proposed measures resemble the register's
separation of activity, delivery and value. It supplies no evidence that the
bottleneck shift occurs or that the metrics improve decisions.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| H0-B | Context | States the bottleneck shift as an argument. |
| MKT-1 | Context | Warns executives against judging AI by coding speed; the opposite of the extrapolation MKT-1 describes, stated by a vendor. |
| ECO-1 / ECO-2 | Context | Proposes a delivery-cost metric and business-value measures; no measurement reported. |
| BAL-1 | Context | Recommends optimizing the whole value stream; untested. |

**Source hypothesis comparison.** Not applicable: no observation. Strength if
used in a matrix: weak context.

## Source strength

- Source kind: grey or vendor literature. An executive essay on a vendor's
  blog proposing a measurement approach; it presents no study data, and its
  only number refers to a linked AWS post about developer experience at
  Amazon, not to AI assistants, which is not reviewed here (Purpose, scope
  and method; Documented statements).
- Design (studies): Not applicable. A measurement proposal without a study
  of its own; see the grey-literature items.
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
  - Producer authority and track record: Minor concern. Matthias Patzak, AWS
    Executive in Residence, on the AWS Enterprise Strategy blog; not peer
    reviewed (Citation, version and access). Track record is not stated in
    the brief.
  - Method stated: Major concern. The essay recommends a cost metric, outcome
    metrics and A/B comparison of similar teams over two to three release
    cycles, but applies none of them and presents no study data (Purpose,
    scope and method); customer observations are anecdotal (Limitations,
    conflicts and external validity).
  - Objectivity and conflict of interest: Major concern. AWS sells AI coding
    tools and the essay promotes Kiro, AWS's specification-driven IDE; "No
    funding statement beyond authorship by an AWS employee" (Limitations,
    conflicts and external validity). Product: Kiro; judgment: a vendor's own
    post promoting its own AI development tool, of the kind the essay
    discusses (AI assistants in software development), as the brief records,
    so `Major concern`.
  - Date and currency: Minor concern. Displayed 29 October 2025, page
    metadata modified 5 November 2025; what changed is unknown and the text
    reviewed is the current page (Citation, version and access).
  - Cites own sources: Minor concern. The 15.9% figure is cited to a linked
    AWS post, which concerns developer experience at Amazon rather than AI
    assistants and is not reviewed or adopted (Documented statements); the
    customer observations are anecdotal (Limitations, conflicts and external
    validity), and the brief records no other cited source.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature
  without a stated method; two major concerns (method stated, objectivity).

## What the source does not establish

That bottlenecks shift in any measured population; that CTS-SW tracks value;
that AWS products help; any effect size.

## Limitations, conflicts and external validity

AWS sells AI coding tools; the essay promotes Kiro, AWS's specification-driven IDE
(documented commercial interest, not alleged misconduct). Customer observations are
anecdotal. No funding statement beyond authorship by an AWS employee.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153.
- `TERMINOLOGY_AND_ATTRIBUTION.md`, "Prior statements of the thesis and
  mechanism": names AWS among organizations whose statements the R0 search
  located, citing the R0 record. Organization-level mention only; it also covers
  the later Patzak post (C19), which is not registered.
  Since F-3 (as corrected in correction round 1) the same sentence also names
  S-2025-07 among the five sources with reviewed evidence briefs, with a link to the
  Source Registry; the path and the `Current use` set are unchanged.

## Repository integration audit

- Source ID and exact version: S-2025-07, current page (displayed 2025-10-29,
  modified 2025-11-05), read 2026-11-29.
- Search on 2026-11-29: ID, "Patzak", "AWS", "Cost to Serve", "CTS-SW", "15.9%"
  across `report/`, `README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`. No report, README, map or protocol use.
- Trace: [implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).
- Protocol outcome: **No protocol change**.
- Integration status: proposed **Verified**, Last verified
  2026-11-29, pending the independent review below; not yet confirmed.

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
