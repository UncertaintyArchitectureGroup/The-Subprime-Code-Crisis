+++
source_ids = ["S-2023-01"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-29"
independent_review = "Confirmed"
current_use = ["TERMINOLOGY_AND_ATTRIBUTION.md", "REFERENCES.md"]
+++

# Böckeler: a 2023 practitioner statement of the delivery-system argument

## Current state — 2026-11-29, #153

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(phase 1, Batch A; R0 candidate R02 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145)).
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

Birgitta Böckeler / Thoughtworks,
[*Three things GenAI will not change about software delivery*](https://www.thoughtworks.com/insights/blog/generative-ai/three-things-GenAI-will-not-change-about-software-delivery),
Thoughtworks Insights blog, displayed date **29 November 2023**. No update date is
shown; the footer copyright year is not a revision date. No author role is shown
on the page.

**S-2023-01; secondary evidence (practitioner analysis).** Not peer reviewed. The
current live page was read on 2026-11-29 through WebFetch, which converts the page
to text and answers through a helper model. Every quote below was confirmed by an
exact-string prompt against that conversion. A direct download was refused by
the egress proxy, so no byte-level copy or historical snapshot was checked; the
2023 wording is established only by the current page carrying the 2023 date.

## Purpose, scope and method

An essay arguing that three features of software delivery remain in place with
generative AI coding assistants. Its sections are headed "Software delivery is
not a code factory", "Effective teams are systems of collaboration" and
"Measuring delivery performance and success". It presents no new data. Its one
number, that developers spend a little over 30% of their time on coding, is
attributed to a 2023 GitHub survey linked from the page (a GitHub blog post
dated 2023-06-13); that survey is not reviewed here.

## Documented content (verbatim checks)

- The collaboration section carries the sub-heading
  "Pitfall: Creating bottlenecks by boosting individual parts".
- It asks whether faster coding lets teams "fill the backlog faster", warns that
  more code means "more maintenance and technical debt", and asks whether teams
  can monitor "the value of all of those features".
- "The focus, therefore, always has to be on the team and the collaborative
  system as a whole" (the sentence continues with individuals and tasks).
- The measurement section says "Measure outcomes over outputs" and proposes DORA
  metrics and feedback loops as indicators.
- The 30% figure appears as developers "spend only a little more than 30% of
  their time on coding", attributed to the GitHub survey.
- The essay also argues for pair programming as a team practice alongside AI
  assistants and warns that assistants amplify the quality of what they are
  applied to.

## Derived findings

None. No calculation is made from this source.

## Source-author interpretation

Coding speed-ups do not translate one-for-one into delivery capacity, because
coding is a minority of the work and speeding one part of a collaborative system
can create bottlenecks elsewhere; measure team outcomes rather than individual
output.

## Repository interpretation

A dated, attributable 2023 statement of a whole-system argument and of the
bottleneck-shift mechanism for generative-AI-assisted delivery. It is prior art
for the attribution record (R0 rated it E1 Yes, E2 Yes). It is **not empirical
evidence** for any hypothesis: it states the argument, it does not test it.

## Hypothesis cards this source bears on (AC-2)

Cards are in [the hypothesis register](../../report/appendices/mechanism-hypotheses.md).
These are inputs for the evidence matrices owned by the cluster issues
C1–C4 (#146–#149); no matrix or verdict is set here.

| Card | Direction | Why |
| --- | --- | --- |
| H0-B | Context | States the attenuation mechanism (bottlenecks from boosting one part) as an argument; no observation of a capacity shortfall or attenuated outcome. |
| MKT-1 | Context | Argues against extrapolating a coding speed-up to proportional staffing or delivery gains ("not a code factory"); no measured decision link. |
| BAL-1 | Context | Recommends optimizing the team system and measuring outcomes over outputs; no test of that remedy. |
| HUM-1 | Context | Argues for pairing as a knowledge practice alongside assistants; no learning or ownership measure. |

**Source hypothesis comparison.** No rival (ALT-1 to ALT-6) can be discriminated:
the essay reports no observation. It is compatible with all of them. Matrix
strength, if a cluster includes it, should be recorded as weak context, not support.

## Source strength

- Source kind: grey or vendor literature. A practitioner essay on a
  consultancy's blog that presents no new data; its one number is attributed
  to a 2023 GitHub survey, which is not reviewed here (Purpose, scope and
  method). It reports no study of its own.
- Design (studies): Not applicable. An argument essay without a research
  design; see the grey-literature items.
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
  - Producer authority and track record: Minor concern. Birgitta Böckeler /
    Thoughtworks, on the Thoughtworks Insights blog; not peer reviewed; no
    author role is shown on the page (Citation, version and access). Track
    record is not stated in the brief.
  - Method stated: Major concern. The essay presents no new data; no sample,
    period, metric or analysis is stated for its argument, which the brief
    records as the author's interpretation (Purpose, scope and method;
    Source-author interpretation).
  - Objectivity and conflict of interest: Major concern. The essay is
    practitioner opinion from a consultancy that sells software-delivery and
    AI services, published on that consultancy's blog; "No funding statement
    is given" (Limitations, conflicts and external validity; Citation,
    version and access). Product: Thoughtworks software-delivery and AI
    services, as the brief names them; judgment: a visible link to a producer
    that sells services of the kind the essay discusses (software delivery
    with generative AI coding assistants), so `Major concern`. The brief
    records this as commercial context and does not record that the essay
    promotes a named offering.
  - Date and currency: Minor concern. Displayed date 29 November 2023, no
    update date shown; the 2023 wording rests only on the current page
    carrying the 2023 date; the tool generation is 2023 assistants, and agents
    and later tools are outside its scope (Citation, version and access;
    Limitations, conflicts and external validity).
  - Cites own sources: Minor concern. Its one number, that developers "spend
    only a little more than 30% of their time on coding", is attributed to a
    linked GitHub blog post dated 2023-06-13, a second-hand vendor survey
    number not reviewed here; the brief records no other cited source
    (Purpose, scope and method; Documented content; Limitations, conflicts
    and external validity).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature
  without a stated method; two major concerns (method stated, objectivity).

## What the source does not establish

Any measured effect of AI tools; the size or prevalence of downstream
bottlenecks; that the 30% figure applies to a given team; that pairing or the
proposed metrics improve outcomes; first statement of the argument.

## Limitations, conflicts and external validity

Practitioner opinion from a consultancy that sells software-delivery and AI
services (commercial context, not alleged misconduct). The 30% figure is a
second-hand vendor survey number. Tool generation is 2023 assistants; agents and
later tools are outside its scope. No funding statement is given.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153.
- `TERMINOLOGY_AND_ATTRIBUTION.md`, "Prior statements of the thesis and
  mechanism": names Thoughtworks among organizations whose public statements the
  R0 search located, and cites the R0 record. Organization-level mention only; no
  finding or number from this source is attributed.
  Since F-3 (as corrected in correction round 1) the same sentence also names
  S-2023-01 among the five sources with reviewed evidence briefs, with a link to the
  Source Registry; the path and the `Current use` set are unchanged.

## Repository integration audit

- Source ID and exact version: S-2023-01, live page dated 2023-11-29, read 2026-11-29.
- Audit owner: #153 implementer; repository-wide search on 2026-11-29 for the ID,
  author, organization, title fragments, the 30% figure and quoted phrases.
- Locations inspected: `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/SOURCES.md`, evidence indexes, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`.
- Claim-to-source trace: in the [implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).
  No report, README, map or protocol use. The only reader use is the
  organization-level mention above, which matches the source.
- Numeric checks: none used.
- Protocol outcome: **No protocol change**.
- Corrections required: none found by the author. Integration status: proposed **Verified**, Last verified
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
