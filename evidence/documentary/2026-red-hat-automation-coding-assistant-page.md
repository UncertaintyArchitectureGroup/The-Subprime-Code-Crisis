+++
source_ids = ["D-2026-10"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-17"
independent_review = "Confirmed"
verification_id = "issue-208-2026-12-17-vendor-pages-review"
current_use = ["REFERENCES.md", "evidence/primary/2026-linux-foundation-oss-genai-survey.md"]
+++

# Red Hat: the product page for its automation coding assistant

## Current state — 2026-12-17, #208

Registered and briefed under Flow A in [#208](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/208),
following the maintainer decision of 2026-12-17 "Register before re-rating"
([PR #209 record](../../governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md),
section *Automated review and maintainer approvals*). Evidence review is
**Reviewed brief**; integration audit is proposed as **Verified / 2026-12-17**.
As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the
proposed date, `verification_id` and `independent_review = "Confirmed"` in the
front matter. **No independent review has taken place yet**: these values are a
proposal for the review to be recorded at
`governance/reviews/issue-208-2026-12-17-vendor-pages-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-12-17;
any other outcome or date changes the state or date in a new commit and the
review is repeated. See the
[implementation record](../../governance/reviews/issue-208-2026-12-17-vendor-pages-implementation.md).

## Citation, version and access

Red Hat, *Red Hat Automation coding assistant* (page title),
<https://www.redhat.com/en/technologies/management/ansible/automation-coding-assistant>
(canonical link in the page is the same URL). No displayed date (footer
"© 2026 Red Hat"; no publication or modification date in the HTML); as read on
2026-12-17. No archived copy was made, so the live content can differ later.

**D-2026-10; primary documentary source.** A first-party vendor product page.
Read on 2026-12-17 from a direct download (`curl -sL`, HTTP 200, final URL as
above, fetched 2026-12-17T12:13:09Z, 479,723 bytes, SHA-256
`11d1fadc3a65b4ffbe92ef76fd6685ff667811163923d03ccb88155d6b6a4a39`). Served bytes differ between fetches (same size, different SHA-256); the visible text did not differ across the fetches compared on 2026-12-17. The hash identifies one fetch. The quoted
text is in the served HTML; nothing had to be taken from scripts.

## Documentary purpose and scope

Red Hat's own description of the automation coding assistant, a feature of Red
Hat Ansible Automation Platform, and of how it is paid for. It is used here for
one fact: that Red Hat sells a generative-AI coding assistant as part of a paid
subscription, as of the read date.

## Documented content (verbatim checks)

- Page heading "Automation coding assistant", section "Go from prompt to
  playbook": "The automation coding assistant, formerly Red Hat Ansible
  Lightspeed, is a rich generative AI service that uses natural language
  prompts to generate trusted, reliable YAML code."
- Section "Features and benefits": the assistant is "accessed using the
  Ansible VS Code extension"; section "Choose your model provider": it can be
  connected with "IBM watsonx Code Assistant, Google Gemini (Vertex), or Red Hat
  AI".
- Section "Frequently asked questions", question "Is there a cost for the
  automation coding assistant?": "The coding assistant service is included with
  your Ansible Automation Platform subscription. Standard usage charges from
  your chosen connected model provider apply separately."
- The page closes with "Start using Red Hat Ansible Automation Platform" and the
  buttons "Try It", "Buy It" and "Talk to a Red Hatter".

## Derived findings

None.

## Source-author interpretation

None used. Statements such as "production-ready automation code" are vendor
marketing and are not adopted.

## Repository interpretation

The page documents that Red Hat offers a generative-AI coding assistant for
Ansible code and that it is included in the Ansible Automation Platform
subscription, which the page offers to buy. In the conflict-of-interest item of
[P-2026-16](../primary/2026-linux-foundation-oss-genai-survey.md), this is the
basis for the statement that the report's sponsor sells a generative-AI coding
assistant; whether that is a tool of the kind the survey asks about is the
judgment recorded in that item.

## What the source does not establish

- That Red Hat sold the assistant when the P-2026-16 survey was fielded or
  published: the page is undated and read only on 2026-12-17.
- The price of the subscription or of the assistant; the page states only that
  the service is included in the subscription and that model-provider charges
  apply separately.
- Use, market share or effectiveness of the assistant.
- Anything about how P-2026-16 was conducted or any influence of its sponsor.

## Limitations, conflicts and external validity

The page is Red Hat's own marketing of its product (documented commercial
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
    page is on Red Hat's own domain and states how its own product is
    licensed.
  - Method stated: Not applicable. The page reports no data, sample or
    analysis; the fact used is a statement of what the subscription includes.
  - Objectivity and conflict of interest: Major concern. The producer sells
    the product the page promotes. For the one fact used, that the product is
    offered within a subscription, this interest does not cut against the
    statement; claims of benefit are promotion and are not adopted. Funding
    not stated (not applicable to a product page).
  - Date and currency: Minor concern. No displayed date, no archived copy;
    read on 2026-12-17. It shows the offer on the read date, not at an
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

- `evidence/primary/2026-linux-foundation-oss-genai-survey.md`, `## Source
  strength`, item "Conflict of interest" (added in #208): the sentence that Red
  Hat sells a generative-AI coding assistant included in its Ansible Automation
  Platform subscription, with the quoted FAQ sentence.
- `REFERENCES.md`: bibliography entry added in #208.

## Repository integration audit

- Source ID and exact version: D-2026-10, live page with no displayed date,
  read 2026-12-17 (SHA-256 above).
- Audit owner: #208 implementer (source-reviewer role).
- Search on 2026-12-17 across all tracked files: the ID, `redhat.com`, "Red
  Hat", "Ansible", "Lightspeed", "automation coding assistant", "Red Hat
  sells". The only use is the P-2026-16 checklist item; earlier #208 review
  records name the URL as history, and a #145 query record lists an unrelated
  Red Hat blog URL.
- Trace: [implementation record](../../governance/reviews/issue-208-2026-12-17-vendor-pages-implementation.md),
  claim T208V-3. No numeric use. The quoted sentence in the item matches the
  page.
- Report, README, map and diagram implications: none; no report, README, map or
  protocol uses the source.
- Protocol outcome: **No protocol change**.
- Corrections required: none.
- Synchronization completed: registry row, documentary index, `REFERENCES.md`,
  this brief.
- Integration status: proposed **Verified**, Last verified 2026-12-17, pending
  the independent review named in *Current state*; not yet confirmed.
- Verification ID: `issue-208-2026-12-17-vendor-pages-review` (proposed).

## Independent review

- Primary agent: #208 implementer (Claude Opus 5.5, source-reviewer role).
- Independent reviewer: to be arranged; a different model in a clean session
  without the author's notes, opening the original page.
- Proposed outcome under review: `Confirmed` on 2026-12-17 for the head that
  carries this brief, the value the front matter carries. This is a proposal
  pending that review, not a review result.
- Review record: to be added at
  `governance/reviews/issue-208-2026-12-17-vendor-pages-review.md`.
- Review date: — (pending).
