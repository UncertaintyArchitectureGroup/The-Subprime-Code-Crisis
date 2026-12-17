+++
source_ids = ["D-2026-08"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-17"
independent_review = "Confirmed"
verification_id = "issue-208-2026-12-17-vendor-pages-review"
current_use = ["REFERENCES.md", "evidence/primary/2026-ai-impacts-skill-formation.md"]
+++

# Anthropic: the Claude pricing page lists Claude Code in its paid plans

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

Anthropic, *Plans & pricing | Claude by Anthropic*, <https://claude.com/pricing>
(canonical link in the page is the same URL). No displayed date (footer
"© 2026 Anthropic PBC"; no publication or modification date in the HTML); as
read on 2026-12-17. The page says prices and plans may change at Anthropic's
discretion; no archived copy was made, so the live content can differ later.

**D-2026-08; primary documentary source.** A first-party vendor product and
pricing page. Read on 2026-12-17 from a direct download (`curl -sL`, HTTP 200,
final URL `https://claude.com/pricing`, fetched 2026-12-17T12:13:06Z, 1,482,430
bytes, SHA-256 `84013e7e80e5b3557c929188c834a16607dd68374a085df8bf1d775d5fb9cd40`). Served bytes differ between fetches (same size, different SHA-256); the visible text did not differ across the fetches compared on 2026-12-17. The hash identifies one fetch.
The needed text is in the served HTML; nothing had to be taken from scripts.
The download and its plain-text copy are kept outside the repository; hashes
are in the implementation record.

## Documentary purpose and scope

Anthropic's own statement of which Claude plans it offers, what each includes,
and its API prices. It is used here for one fact: that Anthropic sells an AI
coding assistant (Claude Code, in its paid plans) and AI models (through its
API), as of the read date.

## Documented content (verbatim checks)

- Individual plans (section "Individual"): the Pro plan card, under
  "Everything in Free, plus:", lists "Claude Code". The table
  "Compare features across plans" has a "Claude Code" row marked No for Free
  and Yes for Pro, Max and Ultra.
- Team and enterprise plans (section "Team & Enterprise"): the Team plan lists
  "Claude Code and Claude Duet§"; its comparison table marks "Claude Code" Yes
  for Team, Enterprise (self-serve) and Enterprise (sales-assisted).
- FAQ, "Plans and usage", question "Is Claude Code included in my plan?": the
  answer begins "Claude Code is included in all paid plans" and continues that
  it shares the plan's usage limits, "so your work in the terminal and your
  chats draw from one pool. For heavy coding sessions, you can also switch to
  pay-as-you-go API credits".
- API section, under "Latest models": per-token prices ("/ MTok") for named
  models, among them Fable 5.2, Opus 5.5 and Sonnet 5.5.
- Plan footnote: "Price and plans are subject to change at Anthropic's
  discretion."

The page itself does not use the words "coding assistant". That Claude Code is
an AI coding assistant is read from the FAQ answer above (terminal work,
coding sessions) and the page's navigation, which lists Claude Code under
"Developers", "Build with".

## Derived findings

None.

## Source-author interpretation

None used. The page's descriptions of plan benefits are vendor marketing and
are not adopted.

## Repository interpretation

The page documents that Anthropic sells access to Claude Code through paid
plans and sells model access through its API. In the conflict-of-interest item
of [P-2026-05](../primary/2026-ai-impacts-skill-formation.md), this is the
basis for the statement that the authors' employer and sponsor sells AI models
and AI coding assistants, the kind of tool that study evaluates.

## What the source does not establish

- That Anthropic sold Claude Code, or any coding assistant, at the time of the
  P-2026-05 study or before 2026-12-17: the page is undated and is read only on
  that day.
- Anything about the effectiveness, quality, use or market share of Claude Code
  or of any Claude model.
- Anything about how P-2026-05 was conducted, funded or reviewed, or any
  influence on it.

## Limitations, conflicts and external validity

The page is Anthropic's own marketing of its products (documented commercial
interest, not alleged misconduct). It is a live page without a displayed date
and without an archived copy, so its content may change.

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
    page is on Anthropic's own domain and states Anthropic's own plans; the
    seller is the first-hand record of what it offers.
  - Method stated: Not applicable. The page reports no data, sample or
    analysis; the fact used is a statement of what the plans include.
  - Objectivity and conflict of interest: Major concern. The producer sells
    the products the page promotes (Claude plans, Claude Code, API access).
    For the one fact used, that the products are offered, this interest does
    not cut against the statement; any claim of benefit on the page is
    promotion and is not adopted. Funding not stated (not applicable to a
    product page).
  - Date and currency: Minor concern. No displayed date; as read on
    2026-12-17; the page says prices and plans may change; no archived copy.
    It shows the offer on the read date, not at an earlier date.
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

- `evidence/primary/2026-ai-impacts-skill-formation.md`, `## Source strength`,
  item "Conflict of interest" (added in #208): the sentence that Anthropic sells
  AI models and AI coding assistants, and the pricing page that lists Claude
  Code in its paid plans.
- `REFERENCES.md`: bibliography entry added in #208.

## Repository integration audit

- Source ID and exact version: D-2026-08, live page with no displayed date,
  read 2026-12-17 (SHA-256 above).
- Audit owner: #208 implementer (source-reviewer role).
- Search on 2026-12-17 across all tracked files: the ID, `claude.com`,
  "pricing", "Claude Code", "Anthropic sells". "Claude Code" appears in other
  briefs only as a tool named by the studies they review, and in agent
  instruction files; none uses this page or the sale fact. Earlier #208 review
  records name the URL as history.
- Trace: [implementation record](../../governance/reviews/issue-208-2026-12-17-vendor-pages-implementation.md),
  claim T208V-1. No numeric use.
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
