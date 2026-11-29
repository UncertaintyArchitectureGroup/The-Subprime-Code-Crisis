+++
source_ids = ["S-2025-07"]
evidence_review = "Reviewed brief"
integration_audit = "In progress"
last_verified = "—"
independent_review = "Corrections required"
current_use = ["TERMINOLOGY_AND_ATTRIBUTION.md", "REFERENCES.md"]
+++

# Patzak / AWS: measure the delivery system, not coding speed

## Current state — 2026-11-29, #153

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(R0 candidate C18 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145)).
Evidence review is **Reviewed brief**; integration audit is **In progress / —**.
No independent review has taken place yet; the front-matter value
`Corrections required` is a schema placeholder that records no reviewer finding.
See the [implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).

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

## Repository integration audit

- Source ID and exact version: S-2025-07, current page (displayed 2025-10-29,
  modified 2025-11-05), read 2026-11-29.
- Search on 2026-11-29: ID, "Patzak", "AWS", "Cost to Serve", "CTS-SW", "15.9%"
  across `report/`, `README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`. No report, README, map or protocol use.
- Trace: [implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).
- Protocol outcome: **No protocol change**.
- Integration status: **In progress**, pending independent review. Last verified: —.

## Independent review

- Primary agent: #153 implementer (Claude, this session).
- Independent reviewer: not yet assigned. Outcome: none yet (schema placeholder).
- Review date: —.
