+++
source_ids = ["D-2026-09"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-17"
independent_review = "Confirmed"
verification_id = "issue-208-2026-12-17-vendor-pages-review"
current_use = ["REFERENCES.md", "evidence/primary/2026-du-llm-static-false-positives.md"]
+++

# Tencent Cloud: the product page for its AI code assistant CodeBuddy (腾讯云代码助手)

## Current state — 2026-12-17, #208

Registered and briefed under Flow A in [#208](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/208),
following the maintainer decision of 2026-12-17 "Register before re-rating"
([PR #209 record](../../governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md),
section *Automated review and maintainer approvals*). Evidence review is
**Reviewed brief**; integration audit is proposed as **Verified / 2026-12-17**.
The audit found that the one use described the page as having "a pricing
section", which the page does not have; the checklist item in
`evidence/primary/2026-du-llm-static-false-positives.md` was corrected in the
same change (see *Repository integration audit*).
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

Tencent Cloud (腾讯云), *腾讯云代码助手_代码智能补全_代码智能诊断- 腾讯云*
(page title; gloss: *Tencent Cloud code assistant, intelligent code
completion, intelligent code diagnosis*), <https://cloud.tencent.com/product/acc>, in
Chinese (canonical link in the page is the same URL). No displayed date (no
publication or modification date in the HTML); as read on 2026-12-17. No
archived copy was made, so the live content can differ later.

**D-2026-09; primary documentary source.** A first-party vendor product page.
Read on 2026-12-17 from a direct download (`curl -sL`, HTTP 200, final URL
`https://cloud.tencent.com/product/acc`, fetched 2026-12-17T12:13:07Z, 73,169
bytes, SHA-256 `a2ed353e40b133932a1b3510f76434722c125c916e3695b7ab611298104acdb1`). The hash identifies one fetch: an earlier fetch on the same day had the same size, the same visible text and a different SHA-256. Later on 2026-12-17 plain requests from the same environment received only a script challenge page of about 25,000 bytes without the product text, so the page cannot always be re-read by direct download. A second copy for independent review: the maintainer opened the page in a browser on 2026-12-17 and supplied a PDF print of it (7 pages, created 2026-12-17T12:33:40Z by Safari, 5,041,810 bytes, SHA-256 `4807925540642d61aa1e1750980290080c23c7b1072f1103b6f8788b3afb2e7e`), kept outside the repository. Its extracted text writes some characters as look-alike code points (for example "⽴" for "立"), so exact-string search on it needs normalisation.
The quoted text is in the served HTML of the 12:13:07Z fetch and its meta
description; nothing had to be taken from scripts. **Two copies, two reaches.**
The maintainer's PDF shows the page as printed: the header block, the buttons,
the promotion card with clipped text, the product forms and features. It does
not show link targets, the meta description or the site-wide header menu, and
the promotion card's title and second line are cut by ellipses. Five items
below were therefore read in the served HTML of the 12:13:07Z fetch only and
are not visible in the maintainer's PDF; each is marked "(HTML fetch only)".
No independent reviewer has opened that HTML original. The one fact this
source is used for does not rely on any of the five. English glosses, in italics, are the author's translations. An
English Tencent Cloud page for the same product (`www.tencentcloud.com/products/acc`)
returned only a script challenge, which was not run, so no alternate is
recorded.

## Documentary purpose and scope

Tencent Cloud's own description of its CodeBuddy code assistant, its product
forms and how to buy or install it. It is used here for one fact: that Tencent
Cloud offers and sells an AI code assistant built on a large model, as of the
read date.

## Documented content (verbatim checks)

- Page header block, product "CodeBuddy": "Tencent CodeBuddy（简称 CodeBuddy），
  提供 Craft 开发智能体、AI 对话、代码补全、单元测试、智能评审" (gloss:
  *Tencent CodeBuddy offers a Craft development agent, AI chat, code
  completion, unit tests, intelligent review*; the list continues with a
  knowledge base, project understanding and an MCP server).
- Header buttons: "立即选购" (gloss: *buy now*; the link goes to Tencent
  Cloud's purchase site, `buy.cloud.tencent.com/aipay?operation_type=new_buy`
  (HTML fetch only: the link target)),
  "立即下载" (*download now*) and "企业版登录" (*enterprise edition login*).
- Header promotion card "限时 · 双倍 Credits" (gloss: *limited time, double
  credits*; HTML fetch only: the PDF shows the title clipped as "限时 · 双…"):
  "活动期间新购/续费/扩容，按账号数与订阅时长赠送等量积分" (gloss:
  *during the promotion, new purchases, renewals and expansions receive bonus
  credits by number of accounts and subscription length*; HTML fetch only: the
  words "订阅时长", *subscription length*, which the PDF clips; "活动期间新购/续费/扩容"
  and "赠送等量积分" are in both copies). The card's action
  label is "产品定价" (*product pricing*, in both copies); its link goes to
  another product page (`cloud.tencent.com/product/workbuddy-enterprise`; HTML
  fetch only: the link target). The page shows no prices (both copies). The
  site-wide navigation menu has a "定价" (*pricing*) link (HTML fetch only;
  the PDF does not show the menu); the page itself has no price.
- Section "产品形态" (*product forms*): "CodeBuddy IDE", "CodeBuddy 插件"
  (*plug-in*) and "CodeBuddy Code（CLI）".
- Section "产品特性" (*product features*), "腾讯混元模型": "基于腾讯混元代码模型"
  (gloss: *based on the Tencent Hunyuan code model*).
- Meta description (HTML fetch only; a print does not carry it):
  "腾讯云代码助手，是一款辅助编码工具，基于混元代码大模型"
  (gloss: *Tencent Cloud code assistant is a coding aid based on the Hunyuan
  code large model*).
- The page also states that more than 50% of Tencent's internal R&D staff use
  the assistant ("腾讯内部超过50%的研发都在使用的代码助手"). No method or source
  is given; the claim is not adopted.

## Derived findings

None.

## Source-author interpretation

None used. User testimonials and efficiency statements on the page are vendor
marketing and are not adopted.

## Repository interpretation

The page documents that Tencent Cloud offers an AI code assistant based on its
own large code model, with code completion and review among its listed
capabilities, and sells it (purchase button; a promotion for new purchases,
renewals and expansions). In the conflict-of-interest item of
[P-2026-07](../primary/2026-du-llm-static-false-positives.md), this is the
basis for the statement that the employer of four of the authors sells an
LLM-based code tool; whether such a tool is "of the kind studied" (LLM-based
filtering of static-analysis alarms) is the P-2026-07 author's judgment,
recorded there, and is not established by this page.

## What the source does not establish

- That Tencent sold CodeBuddy, or any such tool, at the time of the P-2026-07
  study: the page is undated and read only on 2026-12-17.
- That Tencent sells static-analysis tools or the techniques that P-2026-07
  evaluates; the page does not mention static-analysis alarm triage.
- Prices, sales, use, market share or effectiveness of CodeBuddy.
- Anything about how P-2026-07 was conducted or any influence on it.

## Limitations, conflicts and external validity

The page is Tencent Cloud's own marketing of its product (documented commercial
interest, not alleged misconduct). It is a live page in Chinese, without a
displayed date and without an archived copy; the English glosses are
translations, and the readings of "大模型" as a large language model and of
"智能评审" (intelligent review) as code review are translation judgments.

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
    page is on Tencent Cloud's own domain and describes its own product.
  - Method stated: Not applicable for the fact used, a statement of what is
    offered. The internal-use percentage on the page has no stated method and
    is not adopted.
  - Objectivity and conflict of interest: Major concern. The producer sells
    the product the page promotes. For the one fact used, that the product is
    offered, this interest does not cut against the statement; claims of
    benefit are promotion and are not adopted. Funding not stated (not
    applicable to a product page).
  - Date and currency: Minor concern. No displayed date, no archived copy;
    read on 2026-12-17. It shows the offer on the read date, not at an
    earlier date.
  - Cites own sources: Not applicable for the fact used. The page cites no
    source for its usage and efficiency claims, which are not adopted.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature, a
  first-party product page with no stated method; one major concern
  (objectivity).

## Hypothesis cards this source bears on

None. No hypothesis card, evidence matrix or verdict uses this source; it is
cited only in a source strength checklist item. A source hypothesis comparison
does not apply.

## Repository locations using the source

- `evidence/primary/2026-du-llm-static-false-positives.md`, `## Source
  strength`, item "Conflict of interest" (added in #208): the sentence that
  Tencent Cloud sells CodeBuddy, an LLM-based code assistant.
- `REFERENCES.md`: bibliography entry added in #208.

## Repository integration audit

- Source ID and exact version: D-2026-09, live page with no displayed date,
  read 2026-12-17 (SHA-256 above).
- Audit owner: #208 implementer (source-reviewer role).
- Search on 2026-12-17 across all tracked files: the ID, `cloud.tencent.com`,
  `tencentcloud`, "Tencent Cloud", "CodeBuddy", "代码助手", "Tencent sells".
  The only use is the P-2026-07 checklist item; earlier #208 review records
  name the URL as history. Other mentions of Tencent concern the P-2026-07
  study itself (its matrix rows and the TST-2 card), not this page.
- Trace: [implementation record](../../governance/reviews/issue-208-2026-12-17-vendor-pages-implementation.md),
  claim T208V-2. No numeric use.
- Finding, corrected in the same change: the item said the page has "a
  pricing section and a purchase button". The purchase button is on the page.
  There is no pricing section and no price: "产品定价" (*product pricing*) is
  the action label of a promotion card; in the HTML fetch the card links to a
  different product page (the link target is not visible in the maintainer's
  PDF).
  The item now reads "with a purchase button and a promotion for new
  purchases, renewals and expansions; the page shows no prices". The mark
  (`Major concern`) and the count do not change.
- Report, README, map and diagram implications: none; no report, README, map or
  protocol uses the source.
- Protocol outcome: **No protocol change**.
- Corrections required: none remaining.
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
