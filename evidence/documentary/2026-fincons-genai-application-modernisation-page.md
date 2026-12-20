+++
source_ids = ["D-2026-14"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-20"
independent_review = "Confirmed"
verification_id = "issue-208-2026-12-20-company-pages-review"
current_use = ["REFERENCES.md", "evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md"]
+++

# Fincons Group: the product page for its GenAI application-modernisation engine

## Current state — 2026-12-20, #208

Registered and briefed under Flow A in [#208](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/208),
following the maintainer decision of 2026-12-17 "Register before re-rating"
([PR #209 record](../../governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md),
section *Automated review and maintainer approvals*). Evidence review is
**Reviewed brief**; integration audit is proposed as **Verified / 2026-12-20**.
As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the
proposed date, `verification_id` and `independent_review = "Confirmed"` in the
front matter. **No independent review has taken place yet**: these values are a
proposal for the review to be recorded at
`governance/reviews/issue-208-2026-12-20-company-pages-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-12-20;
any other outcome or date changes the state or date in a new commit and the
review is repeated. See the
[implementation record](../../governance/reviews/issue-208-2026-12-20-company-pages-implementation.md).

## Citation, version and access

Fincons Group, *The power of GenAI for application modernisation* (page
heading),
<https://www.finconsgroup.com/offering/proprietary-solutions/genai/the-power-of-genai-for-application-modernisation.kl>
(canonical link in the page is the same URL). The page sits under the site's
"Offering", "Proprietary Solutions" section; the footer reads "Fincons Group AG".
No displayed date (no publication or modification date in the HTML or the
response headers); as read on 2026-12-20. No archived copy was made, so the
live content can differ later.

**D-2026-14; primary documentary source.** A first-party vendor product page.
Read on 2026-12-20 from a direct download (`curl -sL`, HTTP 200, final URL as
above, fetched 2026-12-20T11:39:04Z, 54,361 bytes, SHA-256
`11a0081321c7168b82b65c89a4772a4a835bda8c4289c3ec1c4b34d1a63356eb`). The hash
identifies one fetch. The quoted text is in the served HTML; nothing had to be
taken from scripts. The download and its plain-text copy are kept outside the
repository; hashes are in the implementation record.

## Documentary purpose and scope

Fincons' own description of a generative-AI engine and method it offers for
modernising clients' legacy applications. It is used here for one fact: what
generative-AI product or service Fincons Group offers, as of the read date, so
that the conflict-of-interest item of P-2025-16 can record the product and
judge whether it is of the kind that study evaluates.

## Documented content (verbatim checks)

- Opening: "Still dealing with legacy systems?" and "Transform them with our
  GenAI-powered solution!", with the button "Request a demo".
- Section "The challenge": "Fincons has seized this opportunity by creating a
  migration engine that automates and accelerates both code and architecture
  transformation".
- Section "Fincons’ approach", list "Migration engine": "Automatic generation
  of readable code, technical documentation and test cases" and "Ability to use
  the client’s own frameworks, patterns and components"; list "Know-how":
  "GenAI tools and LLM models" and "Prompt engineering".
- Section "The engine for application modernisation": "The engine that
  industrialises and optimises the use and effectiveness of GenAI, capable of
  working with any LLM model." Its steps include "“As-is” application
  documentation", described as "Reverse engineering and production of the
  functional and technical documentation of the current state", and "Code
  conversion & generation", described as "Conversion of source code via GenAI
  APIs and generation of target code structure".
- Section "Methodology": "A structured plan to deliver successful projects",
  from "Objective definition" to "Migration", including a pilot "on a
  representative code base".
- Section "Why Fincons": "We are an international IT business consulting and
  system integration company that has been assisting clients for over 40
  years" and "With our dedicated Technology Innovation Hub, we have invested
  in the study and application of GenAI technologies, gaining considerable
  expertise and delivering successful projects."
- The page ends its sections with "Contact us" and "Request a demo"; it shows
  no prices.
- The page does not mention requirements, user stories or functional design
  specifications for new features; the functional documentation it names is
  documentation of an existing application's current state.

## Derived findings

None.

## Source-author interpretation

None used. Statements of benefit ("Significant reduction in effort, duration,
and cost of migration projects") are vendor marketing and are not adopted.

## Repository interpretation

The page documents that Fincons offers clients a generative-AI engine, with a
project method, that generates code, technical documentation, test cases and
functional documentation of existing applications. In the conflict-of-interest
item of
[P-2025-16](../primary/2025-pasquale-llm-requirements-specification-consulting.md),
this is the basis for recording what the company studied (where one author
interned) offers; whether that is a tool or service of the kind the study
evaluates (LLM-generated requirements specifications) is the judgment recorded
in that item.

## What the source does not establish

- That Fincons offered this engine when the P-2025-16 study was run (June to
  September 2024) or published (July 2025): the page is undated and read only
  on 2026-12-20.
- That Fincons sells LLM-based requirements specification as a product or
  service: the page does not say so.
- Prices, sales, use or effectiveness of the engine.
- Anything about how P-2025-16 was conducted or any influence on it.

## Limitations, conflicts and external validity

The page is Fincons' own marketing of its offer (documented commercial
interest, not alleged misconduct). It is a live page without a displayed date
and without an archived copy, so its content may change.

## Source strength

- Source kind: grey or vendor literature. A first-party product page; it
  reports no research design.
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
  - Producer authority and track record: No concern for the fact used. The
    page is on Fincons' own domain and describes its own offer.
  - Method stated: Not applicable. The page reports no data, sample or
    analysis; the fact used is a statement of what is offered.
  - Objectivity and conflict of interest: Major concern. The producer offers
    to customers the service the page promotes. For the one fact used, what is offered, this
    interest does not cut against the statement; claims of benefit are
    promotion and are not adopted. Funding not stated (not applicable to a
    product page).
  - Date and currency: Minor concern. No displayed date, no archived copy;
    read on 2026-12-20. It shows the offer on the read date, not at an
    earlier date.
  - Cites own sources: Not applicable. A first-party statement of its own
    offer; it cites nothing and needs no source for that fact.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature, a
  first-party product page with no stated method; one major concern
  (objectivity).

## Hypothesis cards this source bears on

None. No hypothesis card, evidence matrix or verdict uses this source; it is
cited only in a source strength checklist item. A source hypothesis comparison
does not apply.

## Repository locations using the source

- `evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md`,
  `## Source strength`, item "Conflict of interest" (updated in #208): the
  product Fincons offers and the judgment that it is of the kind the study
  evaluates.
- `REFERENCES.md`: bibliography entry added in #208.

## Repository integration audit

- Source ID and exact version: D-2026-14, live page with no displayed date,
  read 2026-12-20 (SHA-256 above).
- Audit owner: #208 implementer (source-reviewer role).
- Search on 2026-12-20 across all tracked files: the ID, `finconsgroup.com`,
  "Fincons", "application modernisation", "migration engine", "Fincons sells".
  The only use is the P-2025-16 checklist item; other mentions of Fincons
  describe the P-2025-16 study itself (its brief, registry row and records of
  #147 and #208), not this page.
- Trace: [implementation record](../../governance/reviews/issue-208-2026-12-20-company-pages-implementation.md),
  claim T208C-4. No numeric use.
- Report, README, map and diagram implications: none; no report, README, map or
  protocol uses the source.
- Protocol outcome: **No protocol change**.
- Corrections required: none.
- Synchronization completed: registry row, documentary index, `REFERENCES.md`,
  this brief.
- Integration status: proposed **Verified**, Last verified 2026-12-20, pending
  the independent review named in *Current state*; not yet confirmed.
- Verification ID: `issue-208-2026-12-20-company-pages-review` (proposed).

## Independent review

- Primary agent: #208 implementer (Claude Opus 5.5, `claude-opus-5-5`,
  source-reviewer role).
- Independent reviewer: to be arranged; a different model in a clean session
  without the author's notes, opening the original page.
- Proposed outcome under review: `Confirmed` on 2026-12-20 for the head that
  carries this brief, the value the front matter carries. This is a proposal
  pending that review, not a review result.
- Review record: to be added at
  `governance/reviews/issue-208-2026-12-20-company-pages-review.md`.
- Review date: — (pending).
