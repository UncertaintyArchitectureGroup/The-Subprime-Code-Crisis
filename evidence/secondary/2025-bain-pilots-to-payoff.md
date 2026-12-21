+++
source_ids = ["S-2025-06"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-29"
independent_review = "Confirmed"
current_use = ["TERMINOLOGY_AND_ATTRIBUTION.md", "REFERENCES.md"]
+++

# Bain 2025: coding gains, whole-lifecycle argument and returns

## Current state — 2026-11-29, #153

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(R0 candidate C29 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145)).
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

Purna Doddapaneni, Bill Radzevych, Steven Breeden, Bharat Bansal and Tanvee Rao /
Bain & Company,
[*From Pilots to Payoff: Generative AI in Software Development*](https://www.bain.com/insights/from-pilots-to-payoff-generative-ai-in-software-development-technology-report-2025/),
a chapter of Bain's *Technology Report 2025*, published **23 September 2025**
(page metadata gives the same modified date).

**S-2025-06; secondary evidence (consultancy industry report).** Not peer
reviewed. R0 read a Mexican-Spanish locale copy; this review read the canonical
English URL on 2026-11-29 through WebFetch (helper-model text conversion; quotes
confirmed by exact-string prompts; figure images not readable; direct download
refused by the egress proxy). An earlier same-entity Bain piece of 2024-09-25
(R0 R03, context only) is not registered.

## Purpose, scope and method

Advice to technology executives on getting returns from generative AI in
software development. There is no methodology section. The only stated basis is
the Figure 1 note: "industry experience" from software-as-a-service developer-team
surveys, with teams of about 2,000 to 20,000 full-time equivalents; the number
of teams or companies is not stated. Figure 2 is marked illustrative.

## Documented statements (verbatim checks)

- "Teams using AI assistants see 10% to 15% productivity boosts, but often the
  time saved isn't redirected toward higher-value work." No basis is given for
  the 10–15% figure.
- "So even those modest gains don't translate into positive returns."
- Writing and testing code "only accounts for about 25% to 35% of the time from
  initial idea to product launch" (Figure 1 basis above).
- "If AI speeds up coding, then code review, integration, and release must speed
  up as well to avoid bottlenecks."
- "Real value comes from applying generative AI across the entire software
  development life cycle, not just coding".
- The goal is "ensuring that efficiency gains become business gains".
- Further unsourced claims: two in three software firms have rolled out
  generative AI tools; three in four say changing how people work is hardest;
  some report 25–30% gains with end-to-end process change.

## Derived findings

None. The figures have no stated denominators.

## Source-author interpretation

Gains confined to coding are small and do not reach returns unless review,
integration and release also speed up and freed time is redeployed; returns
need lifecycle-wide adoption and operating-model change.

## Repository interpretation

A dated statement of the whole-system thesis, the downstream-bottleneck mechanism
and a returns endpoint, covering the full lifecycle (R0: E1, E2, E3 and E6 Yes).
Its numbers are consultancy estimates with opaque basis and are **not adopted**
as findings. It is useful as prior art and as a statement of the remedy claim
that H0-R and ALT-6b test, not as evidence for either.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| H0-A | Context | Claims modest coding gains (10–15%) and coding as 25–35% of idea-to-launch time; basis not inspectable. |
| H0-B | Context | States that review, integration and release must keep pace; no observation. |
| ECO-1 | Context | Asserts that modest gains "don't translate into positive returns"; no returns data shown. |
| H0-R / BAL-1 | Context | Recommends lifecycle-wide adoption and process change, claiming 25–30% gains for some firms; untested, unsourced. |
| ALT-6b | Context | The remedy claim that ALT-6b would test; no comparator. |

**Source hypothesis comparison.** No rival can be discriminated: no inspectable
data. Strength if used in a matrix: weak context.

## Source strength

- Source kind: grey or vendor literature. A chapter of a consultancy's
  industry report with no methodology section; its only stated basis is
  "industry experience" from developer-team surveys whose number of teams or
  companies is not stated (Purpose, scope and method). It reports no study
  design of its own.
- Design (studies): Not applicable. Consultancy advice without a stated
  research design; see the grey-literature items.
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
  - Producer authority and track record: Minor concern. Five named authors,
    Bain & Company, in Bain's *Technology Report 2025*; not peer reviewed
    (Citation, version and access). Track record is not stated in the brief.
  - Method stated: Major concern. There is no methodology section; the
    Figure 1 note gives "industry experience" from software-as-a-service
    developer-team surveys with teams of about 2,000 to 20,000 full-time
    equivalents, but the number of teams or companies is not stated; Figure 2
    is marked illustrative; the figures have no stated denominators (Purpose,
    scope and method; Derived findings). The sample is undisclosed and claims
    mix client experience and forecasts (Limitations, conflicts and external
    validity).
  - Objectivity and conflict of interest: Major concern. Bain sells
    AI-transformation consulting, and the report advises buying that kind of
    change; a funding statement is not stated ("No funding or method
    statement"; Limitations, conflicts and external validity). Product: Bain's AI-transformation consulting;
    judgment: a service of the kind the report evaluates (lifecycle-wide
    generative-AI adoption and operating-model change in software
    development), promoted by the report itself, as the brief records, so
    `Major concern`.
  - Date and currency: Minor concern. Published 23 September 2025, with the
    same modified date in the page metadata; the canonical English page was
    read on 2026-11-29, figure images not readable (Citation, version and
    access).
  - Cites own sources: Major concern. "No basis is given for the 10–15%
    figure"; the shares of firms that rolled out tools or find changing work
    hardest, and the 25–30% gains, are further unsourced claims (Documented
    statements).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature
  without a stated method; three major concerns (method stated, objectivity,
  cites own sources).

## What the source does not establish

Any measured productivity or return; that review or integration is the
constraint; that lifecycle-wide adoption raises returns; population or sample.

## Limitations, conflicts and external validity

Bain sells AI-transformation consulting; the report advises buying that kind of
change (commercial context, not alleged misconduct). No funding or method
statement. Undisclosed sample; claims mix client experience and forecasts.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153.
- `TERMINOLOGY_AND_ATTRIBUTION.md`, "Prior statements of the thesis and
  mechanism": names Bain among organizations whose statements the R0 search
  located, citing the R0 record. Organization-level mention only; it also covers
  the 2024 Bain piece (R03), which is not registered.
  Since F-3 (as corrected in correction round 1) the same sentence also names
  S-2025-06 among the five sources with reviewed evidence briefs, with a link to the
  Source Registry; the path and the `Current use` set are unchanged.

## Repository integration audit

- Source ID and exact version: S-2025-06, English page of 2025-09-23, read 2026-11-29.
- Search on 2026-11-29: ID, "Bain", "Pilots to Payoff", "10% to 15%", "25% to 35%"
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
