+++
source_ids = ["D-2026-16"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-20"
independent_review = "Confirmed"
verification_id = "issue-208-2026-12-20-company-pages-review"
current_use = ["REFERENCES.md", "evidence/primary/2025-dora-ai-assisted-development.md", "evidence/primary/2025-he-cursor-velocity-quality.md", "evidence/primary/2026-agarwal-spec-driven-development-practice.md", "evidence/primary/2026-tufano-spec-driven-test-generation.md"]
+++

# Google Cloud: the "Gemini for business" page (agents, agentic coding, models and plans)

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

Google Cloud, *Gemini for business - Enterprise-ready agents, platform and APIs
| Google Cloud* (page title), <https://cloud.google.com/gemini> (canonical link
in the page is the same URL). No displayed date (no publication or
modification date in the HTML or the response headers); as read on 2026-12-20.
No archived copy was made, so the live content can differ later.

**D-2026-16; primary documentary source.** A first-party vendor product and
pricing page. Read on 2026-12-20 from a direct download (`curl -sL`, HTTP 200,
no redirect, fetched 2026-12-20T11:36:36Z, 360,459 bytes, SHA-256
`a1756475637f0d256c19defa746d2a9648141ae5b1239df71a896f3999158d56`). The hash
identifies one fetch. A request to `https://cloud.google.com/products/gemini`
at the same minute was redirected to this URL. The quoted text is in the served
HTML; nothing had to be taken from scripts. The download and its plain-text
copy are kept outside the repository; hashes are in the implementation record.

Two other Google product URLs were requested once on 2026-12-20 and not opened:
`https://codeassist.google/` and
`https://cloud.google.com/products/gemini/code-assist` redirected to pages on
`developers.google.com` and `docs.cloud.google.com`, hosts that this session's
network settings refuse. Nothing is inferred from those redirects.

## Documentary purpose and scope

Google Cloud's own statement of the Gemini agent, platform, models and coding
product it offers to businesses, and of its plans and prices. It is used here
for one fact: what AI tools for software development and what AI models Google
sells, as of the read date, so that the conflict-of-interest items of four
primary briefs can record the product and judge whether it is of the kind each
study evaluates.

## Documented content (verbatim checks)

- Section "Three ways Gemini works for you", item "Ship with agents": "Scale
  agentic coding with Google Antigravity, where model choice meets built-in
  budget and security guardrails."
- Section "An agent for every workflow", tab "Engineering": "Speed up release
  cycles with enterprise AI coding in Google Antigravity." The list under
  "Gemini helps your team:" reads "Turn requirements into technical specs",
  "Review pull requests and suggest fixes", "Run background agents across
  repositories" and "Write and fix tests before release".
- Plans, section "Gemini is enterprise ready, get started today": Team Standard
  "Starting at $20" ("USD per seat per month, billed annually"), Team Premium
  "Starting at $100" with the button "Buy Team Premium", Enterprise "Starting
  at $30" ("Contact sales"), and Pay-as-you-go with a "$0" seat fee. Team
  includes "Build apps with Google Antigravity": "Code and ship custom apps and
  websites with AI agents*", with the footnote "* Certain features such as
  Gemini agent, Antigravity, and third-party models are only available through
  online purchase of Team Standard and Premium plans." Enterprise adds "Pooled
  quota across users for coding and agentic tasks".
- FAQ "What’s the difference between the Gemini agent, Gemini platform and
  Antigravity?": "Google Antigravity is our agentic development platform built
  for software engineers."
- FAQ on models: "Today on Google Cloud, you can use Gemini 4 (including Gemini
  4 Neon), Anthropic Claude (Opus 5.5 and Sonnet 5.5), and OpenAI models via
  API."
- FAQ "How does Gemini for business pricing and billing work?": "Choose
  seat-based plans or pay-as-you-go." and "Platform API pricing is usage-based
  or available with reserved capacity (Provisioned Throughput)."

## Derived findings

None.

## Source-author interpretation

None used. Customer figures and statements of benefit on the page are vendor
marketing and are not adopted.

## Repository interpretation

The page documents that Google sells, through Google Cloud plans with listed
prices, an agentic development platform for software engineers (Google
Antigravity); in the same Engineering tab, a list headed "Gemini helps your
team:" names turning requirements into technical specifications, reviewing
pull requests, running background agents across repositories and writing and
fixing tests; and that it sells access to Gemini models through
an API. In the conflict-of-interest items of
[P-2025-10](../primary/2025-dora-ai-assisted-development.md),
[P-2025-12](../primary/2025-he-cursor-velocity-quality.md),
[P-2026-20](../primary/2026-agarwal-spec-driven-development-practice.md) and
[P-2026-18](../primary/2026-tufano-spec-driven-test-generation.md), this is the
basis for recording what Google sells; whether that is a tool of the kind each
study evaluates is the judgment recorded in each item.

## What the source does not establish

- What Google sold when each of those studies was run or written: the page is
  undated and read only on 2026-12-20. It names Gemini 4 models, not the
  models the studies used (for example Gemini 3 Flash in P-2026-18).
- That any studied tool (Cursor in P-2025-12; the spec-driven tools in
  P-2026-20) is a Google product.
- Use, market share or effectiveness of any Google product, or the customer
  figures on the page.
- Anything about how the four studies were conducted, funded or reviewed, or
  any influence on them.

## Limitations, conflicts and external validity

The page is Google's own marketing of its products (documented commercial
interest, not alleged misconduct). It is a live page without a displayed date
and without an archived copy, so its content and prices may change.

## Source strength

- Source kind: grey or vendor literature. A first-party product and pricing
  page; it reports no research design.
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
    page is on Google Cloud's own domain and states Google's own offer and
    prices.
  - Method stated: Not applicable for the fact used, a statement of what is
    sold. The customer figures on the page have no stated method and are not
    adopted.
  - Objectivity and conflict of interest: Major concern. The producer sells
    the products the page promotes. For the one fact used, that the products
    are offered and sold, this interest does not cut against the statement;
    claims of benefit are promotion and are not adopted. Funding not stated
    (not applicable to a product page).
  - Date and currency: Minor concern. No displayed date, no archived copy;
    read on 2026-12-20. It shows the offer on the read date, not at an
    earlier date.
  - Cites own sources: Not applicable for the fact used. The customer figures
    cite no source and are not adopted.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature, a
  first-party product page with no stated method; one major concern
  (objectivity).

## Hypothesis cards this source bears on

None. No hypothesis card, evidence matrix or verdict uses this source; it is
cited only in source strength checklist items. A source hypothesis comparison
does not apply.

## Repository locations using the source

- `evidence/primary/2025-dora-ai-assisted-development.md`, `## Source
  strength`, item "Conflict of interest" (updated in #208).
- `evidence/primary/2025-he-cursor-velocity-quality.md`, `## Source strength`,
  item "Conflict of interest" (updated in #208).
- `evidence/primary/2026-agarwal-spec-driven-development-practice.md`, `##
  Source strength`, item "Conflict of interest" (updated in #208).
- `evidence/primary/2026-tufano-spec-driven-test-generation.md`, `## Source
  strength`, item "Conflict of interest" (aligned in #208).
- `REFERENCES.md`: bibliography entry added in #208.

## Repository integration audit

- Source ID and exact version: D-2026-16, live page with no displayed date,
  read 2026-12-20 (SHA-256 above).
- Audit owner: #208 implementer (source-reviewer role).
- Search on 2026-12-20 across all tracked files: the ID, `cloud.google.com`,
  "Antigravity", "Gemini", "Google sells", "sells AI". Uses of this page: the
  four checklist items above. Further texts state without a source that
  Google sells AI tools and do not cite this page: the conflict-of-interest
  item of P-2026-15 (`evidence/primary/2026-bergh-chatgpt-retention-ownership.md`,
  two places); the Limitations sections of P-2025-10 and P-2025-12; the
  P-2024-02 brief (`evidence/primary/2024-dora-accelerate-state-of-devops.md`);
  and a rating-table cell for P-2025-10 in `research/hypotheses/nodes/COD.md`
  (generated into the register). They are not changed here; see the
  implementation record, open points 1 to 3. Other mentions of Gemini are models named by the studies the briefs
  review.
- Trace: [implementation record](../../governance/reviews/issue-208-2026-12-20-company-pages-implementation.md),
  claims T208C-6 to T208C-9. No numeric use.
- Report, README, map and diagram implications: none; no report, README, map or
  protocol uses the source.
- Protocol outcome: **No protocol change**.
- Corrections required: none in the uses of this page.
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
