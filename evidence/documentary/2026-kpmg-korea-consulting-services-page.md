+++
source_ids = ["D-2026-12"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-20"
independent_review = "Confirmed"
verification_id = "issue-208-2026-12-20-company-pages-review"
current_use = ["REFERENCES.md", "evidence/primary/2026-eun-boundary-contracts-pilot.md"]
+++

# KPMG in Korea (Samjong KPMG): the consulting services page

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

삼정KPMG (Samjong KPMG; footer "© 2026 KPMG Samjong Accounting Corp., a Korea
Limited Liability Company and a member firm of the KPMG global organization"),
*Consulting Service* (page title), <https://kpmg.com/kr/ko/services/consulting.html>,
in Korean (canonical link in the page is the same URL). The people listed on
the page are each shown with "KPMG in Korea". No displayed date; the HTML
metadata carries a creation time (`dateCreated` 2026-10-19T03:58:14.788Z) and
the response a `Last-Modified` header of 20 December 2026, neither shown to the
reader; as read on 2026-12-20. The page's `og:title` and `og:description` meta
fields describe a legal-services page, not this page; they are not used. No
archived copy was made, so the live content can differ later.

**D-2026-12; primary documentary source.** A first-party page of a
professional services firm describing its services. Read on 2026-12-20 from a
direct download (`curl -sL`, HTTP 200, final URL as above, fetched
2026-12-20T11:38:24Z, 189,574 bytes, SHA-256
`477860aae2685dcf0cc487de07c3eaa22fac03981daa797d20503fe0d754a043`). The hash
identifies one fetch. The quoted text is in the served HTML; nothing had to be
taken from scripts. English glosses, in italics, are the author's
translations. The download and its plain-text copy are kept outside the
repository; hashes are in the implementation record.

## Documentary purpose and scope

KPMG in Korea's own description of the consulting services it offers to
clients. It is used here for one fact: what services of a kind related to
software and AI the authors' employer in P-2026-29 offers, as of the read date,
so that the conflict-of-interest item of P-2026-29 can record the product and
judge whether it is of the kind that study evaluates.

## Documented content (verbatim checks)

- Section "What we do": "삼정KPMG 컨설팅 서비스는 디지털, 리스크 컨설팅, 전략 및
  환경·사회·지배구조(ESG), 프로세스혁신(PI) 및 오퍼레이션 컨설팅과 시스템 구축 등
  기술 컨설팅 분야의 전문가들로 구성된 조직으로" (gloss: *Samjong KPMG
  consulting services is an organisation of experts in digital, risk
  consulting, strategy and ESG, process innovation (PI) and operations
  consulting, and technology consulting such as system building*), continuing
  that it provides "고객의 원하는 최적의 솔루션" (*the optimal solution the client
  wants*).
- Section "Our Services", item "Enterprise Application 설계 및 구축" (*enterprise
  application design and building*): "삼정KPMG는 End-to-End 서비스 제공과 AI 등
  신기술의 선제적 적용을 통해 기업의 가치 혁신과 성장을 지원합니다." (gloss: *Samjong
  KPMG supports companies' value innovation and growth by providing end-to-end
  services and by applying new technologies such as AI early*).
- Section "Our Services", item "AI 도입전략 및 구축" (*AI adoption strategy and
  building*): "AI 기반의 지속가능한 경영혁신 체계 구현을 목표로 AI Total 서비스를
  제공합니다" (gloss: *provides an "AI Total" service aimed at implementing a
  sustainable, AI-based management innovation system*).
- The other listed services are strategy consulting, operations strategy
  consulting, process innovation and performance improvement, global trade
  strategy, digital transformation, risk and compliance, and consulting for
  financial firms. The page offers "Submit RFP" and a "Request for Proposal"
  section with the button "제안 요청하기" (*request a proposal*); it shows no
  prices.
- The page does not mention coding agents, AI coding tools, software
  maintenance, or a method for bounding what a coding agent may edit. The
  site-wide menu lists AI service pages, among them "AI Agent 플랫폼 (KAIgen)"
  (*AI agent platform*), which this page names only as a menu label and does
  not describe.

## Derived findings

None.

## Source-author interpretation

None used. Statements of benefit on the page are marketing and are not
adopted.

## Repository interpretation

The page documents that KPMG in Korea offers clients consulting that includes
enterprise application design and building, applying new technologies such as
AI, and an AI adoption and building service. In the conflict-of-interest item
of [P-2026-29](../primary/2026-eun-boundary-contracts-pilot.md), this is the
basis for recording what the authors' employer offers; whether any of it is a
tool or service of the kind the study evaluates (a method that bounds a coding
agent's edits in software maintenance) is the judgment recorded in that item.
The page does not say that AI is applied as a coding tool in the
application-building service rather than inside the applications built; the
repository does not infer either.

## What the source does not establish

- What KPMG in Korea offered when the P-2026-29 pilot was run or written
  (before 31 October 2026): the page is undated and read only on 2026-12-20.
- That KPMG in Korea sells, or does not sell, Boundary Contracts, coding-agent
  tools or coding-agent maintenance services: the page names none of them, and
  it is one services page, not a full list of offers.
- Who owns the repository used in P-2026-29, or any influence on that study.
- Prices, sales or effectiveness of any service.

## Limitations, conflicts and external validity

The page is KPMG in Korea's own marketing of its services (documented
commercial interest, not alleged misconduct). It is a live page in Korean,
without a displayed date and without an archived copy; the English glosses are
translations, and "시스템 구축" as *system building* and "구축" as *building*
are translation judgments.

## Source strength

- Source kind: grey or vendor literature. A first-party services page; it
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
    page is on KPMG's own domain, in its Korean section, and describes the
    firm's own services.
  - Method stated: Not applicable. The page reports no data, sample or
    analysis; the fact used is a statement of what services are offered.
  - Objectivity and conflict of interest: Major concern. The producer offers
    the services the page promotes. For the one fact used, which services are
    offered, this interest does not cut against the statement; claims of
    benefit are promotion and are not adopted. Funding not stated (not
    applicable to a services page).
  - Date and currency: Minor concern. No displayed date, no archived copy;
    read on 2026-12-20. It shows the offer on the read date, not at an
    earlier date.
  - Cites own sources: Not applicable. A first-party statement of its own
    offer; it cites nothing and needs no source for that fact.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature, a
  first-party services page with no stated method; one major concern
  (objectivity).

## Hypothesis cards this source bears on

None. No hypothesis card, evidence matrix or verdict uses this source; it is
cited only in a source strength checklist item. A source hypothesis comparison
does not apply.

## Repository locations using the source

- `evidence/primary/2026-eun-boundary-contracts-pilot.md`, `## Source
  strength`, item "Conflict of interest" (aligned in #208): the services KPMG
  in Korea offers and the judgment that the page shows none of the kind the
  study evaluates.
- `REFERENCES.md`: bibliography entry added in #208.

## Repository integration audit

- Source ID and exact version: D-2026-12, live page with no displayed date,
  read 2026-12-20 (SHA-256 above).
- Audit owner: #208 implementer (source-reviewer role).
- Search on 2026-12-20 across all tracked files: the ID, `kpmg.com`, "KPMG",
  "Samjong", "삼정", "KAIgen", "professional services firm". The only use is
  the P-2026-29 checklist item; other mentions of KPMG are the author
  affiliations in the P-2026-29 brief, its registry row and records of #147
  and #208.
- Trace: [implementation record](../../governance/reviews/issue-208-2026-12-20-company-pages-implementation.md),
  claim T208C-2. No numeric use.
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
