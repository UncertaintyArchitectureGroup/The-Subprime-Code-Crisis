# Issue #208 — Flow A registration of three vendor product pages (implementation record)

Date: 2026-12-17. Owning issue: [#208](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/208).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-208-vendor-pages`, cut from `main` `db5548f` (merge of PR #209).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #208; #143.
- Role: `source-reviewer` (`.claude/agents/source-reviewer.md`), skills
  `flow-a-intake` and `validator-pitfalls`.
- Maintainer approval of this scope: decision card of 2026-12-17, "Register
  before re-rating" ("PR 209 merges with the gap noted. Pages are registered in
  the next PR, before ratings are re-run."), recorded in the
  [PR #209 implementation record](issue-208-2026-12-17-strength-checklists-batch-1-implementation.md),
  section *Automated review and maintainer approvals*, item 2.
- Selected primary flow: **Flow A — Add source**, three objects.
- Files in scope: three new briefs under `evidence/documentary/`;
  `evidence/SOURCES.md`; `evidence/documentary/README.md`; `REFERENCES.md`; the
  conflict-of-interest item in `evidence/primary/2026-ai-impacts-skill-formation.md`,
  `evidence/primary/2026-du-llm-static-false-positives.md` and
  `evidence/primary/2026-linux-foundation-oss-genai-survey.md`; this record; RI
  output. The work record and `CHANGELOG.md` are written by the caller.
- Source IDs in scope: D-2026-08, D-2026-09, D-2026-10 (new); P-2026-05,
  P-2026-07, P-2026-16 (cite them; states unchanged).
- Evidence review required: Yes. Integration audit required: Yes
  (repository-wide).
- Content synchronization assessment required: Yes (registry, briefs, index,
  bibliography).
- Independent reviewer available: not in this session; to be arranged.
- Substantive-change discussion potentially required: Yes, if the audit found a
  defect in a use. One was found (T208V-2) and is put to the caller and
  maintainer below, not applied.
- Mandatory reading done: `AGENTS.md` in full, `DOCTRINE.md`, `GLOSSARY.md`,
  the role file and its two skills, `governance/status-model.md`,
  `governance/evidence-review.md`, `governance/integration-audit.md`,
  `governance/templates.md`, the source strength rubric in
  `governance/hypothesis-evaluation.md`, `evidence/README.md`,
  `evidence/SOURCES.md`, `evidence/documentary/README.md`, the model brief
  `evidence/documentary/2025-github-code-review-ownership.md`, the three citing
  briefs' checklist items, and the #153 implementation record for the same-PR
  pattern.

## What was done

1. **Duplicate check.** `evidence/SOURCES.md`, `REFERENCES.md` and every
   evidence index searched for "Claude Code", `claude.com`, "pricing",
   "Tencent", "CodeBuddy", "Red Hat", `redhat.com`, "Ansible", "Lightspeed". No
   registered object is any of the three pages. P-2026-06 (Anthropic,
   employment article) is a different object. The highest D-2026 number in use
   anywhere in the repository is D-2026-07, so D-2026-08 to D-2026-10 are free.
2. **Registration and classification.** Each page is a primary documentary
   source (a first-party product page, as `evidence/documentary/README.md` lists
   "product documentation"). The ID year is 2026, the year read: none of the
   pages displays a date.
3. **Reading the originals.** Each page fetched today with `curl -sL` into its
   own new, empty directory outside the repository (details below). Plain-text
   copies made with a tag-stripping script of the author's own, kept in a
   separate directory and run with `python3 -I`; the copy keeps visible text
   and the meta description and keywords, and drops scripts and styles. Nothing
   in the downloads was executed.
4. **Briefs.** Three short briefs on the model of D-2025-11, each with the
   source strength checklist in the grey-literature form.
5. **Integration audit.** Repository-wide search per source and a
   claim-to-source trace (below).
6. **Synchronization.** Registry rows, documentary index, `REFERENCES.md`.
7. **Checklist items.** In each of the three primary briefs, the Source ID is
   inserted as a link immediately before the bare URL. No other word changed.

## Originals read (per source)

All three fetched on 2026-12-17 from this session through the egress proxy,
TLS verified, no redirect (final URL equals the requested URL), HTTP 200. The
fetch time is the UTC time written immediately before each request.

| Source | Requested and final URL | Fetched (UTC) | Bytes | SHA-256 of the HTML | Plain-text copy: bytes, SHA-256 |
| --- | --- | --- | --- | --- | --- |
| D-2026-08 | `https://claude.com/pricing` | 2026-12-17T12:13:06Z | 1,482,430 | `84013e7e80e5b3557c929188c834a16607dd68374a085df8bf1d775d5fb9cd40` | 24,881; `79df12bb0291e56b779e7ed4edc13ffacaf0fa7d8832b13ab696ff293afa289e` |
| D-2026-09 | `https://cloud.tencent.com/product/acc` | 2026-12-17T12:13:07Z | 73,169 | `a2ed353e40b133932a1b3510f76434722c125c916e3695b7ab611298104acdb1` | 6,323; `c44e55dabf341c32c8e8eb16a820a7a9d298868a32aff83d1c245b2f3f4d456a` |
| D-2026-10 | `https://www.redhat.com/en/technologies/management/ansible/automation-coding-assistant` | 2026-12-17T12:13:09Z | 479,723 | `11d1fadc3a65b4ffbe92ef76fd6685ff667811163923d03ccb88155d6b6a4a39` | 11,061; `ce7683836f05e73e2fea836ebc862a20b5c760092703296e6bec5650ccb9c462` |

- Each page's `<link rel="canonical">` is the URL above. None carries a
  displayed date, a `datePublished` or `dateModified` field, or a
  `Last-Modified` header. The Anthropic and Red Hat footers read "© 2026".
- The needed text is in the served HTML in all three; nothing had to be read
  from scripts or embedded JSON. For D-2026-09 the meta description (in the
  HTML head) is quoted once and is in the plain-text copy.
- Comparison with the PR #209 author's copies of the same day
  (`/tmp/w208/pages/pr.html`, `/tmp/w208/pages2/t4.html`,
  `/tmp/w208/pages2/rh.html`): each has the same byte size and different bytes
  (SHA-256 `0fe70bfb…c075`, `ece778d8…dda4`, `c901e640…9a58`). The plain-text
  copies made by the same script are identical to today's, so the differences
  lie outside the visible text and meta description. Today's fetch is the
  version of record.
- English alternate for D-2026-09: `https://www.tencentcloud.com/products/acc`
  (and `/products/codebuddy`, `/product/acc`) returned HTTP 200 with a
  JavaScript bot challenge and no content. The script was not run. No alternate
  is recorded.

## Quotes and numbers check (E7)

`python3 tools/claim_check.py <brief> --source <plain-text copy>` on each new
brief. Sections read by the tool in all three: *Documentary purpose and scope*;
*Documented content (verbatim checks)*; *Source-author interpretation*;
*Limitations, conflicts and external validity*; *Source strength*. Sections
skipped by heading (citation and access, current state, repository sections,
review) are listed in the briefs as repository work.

| Brief | Quotes | Numbers | Items to check by hand |
| --- | --- | --- | --- |
| D-2026-08 | 7 found, 0 not found | 5 found, 0 not found | none |
| D-2026-09 | 2 found, 0 not found | 2 found, 1 not found | "17": the day of the read date 2026-12-17, a date the tool does not filter; checked by hand |
| D-2026-10 | 9 found, 0 not found | 0 found, 2 not found | "12" and "17": the read date 2026-12-17; checked by hand |

The tool skips quotes shorter than four words, and a Chinese string without
spaces counts as one word. A second script of the author's own (reusing the
tool's `normalise`) checked every double-quoted string of any length in the
same sections: every quote from a page is found, in Chinese as in English. Not
found are only cross-references inside the checklists ("method stated",
"objectivity", "cites own sources") and, in D-2026-08, the words "coding
assistant", which the brief says the page does not use. A first run on
D-2026-09 reported the English glosses as not found; they were translations in
double quotes and were changed to italics marked "gloss", so they are no
longer presented as quotes.

## Repository-wide search and claim-to-source trace

Search on 2026-12-17 (`git grep` over all tracked files, excluding the RI
projection) for: the three new IDs; `claude.com`, `cloud.tencent.com`,
`tencentcloud`, `redhat.com`, `automation-coding-assistant`; "Claude Code",
"CodeBuddy", "代码助手", "Tencent Cloud", "Ansible", "Lightspeed", "automation
coding assistant"; "Anthropic sells", "Tencent sells", "Red Hat sells",
"sells". Inspected: `report/` (all files), `README.md`, `protocols/`,
`REFERENCES.md`, `evidence/SOURCES.md`, every evidence index and brief,
`research/hypotheses/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`,
`DOCTRINE.md`.

Results: each page is used only in the one checklist item named below.
"Claude Code" appears elsewhere only as a tool named by the studies that other
briefs review (P-2026-03, P-2026-04, P-2026-12, P-2026-15, P-2026-24,
P-2026-25, P-2026-27, P-2026-28) and in agent instruction files; Tencent appears elsewhere only as
the setting of P-2026-07 (its matrix rows and the TST-2 card); Red Hat appears
elsewhere only as P-2026-16's sponsor in its brief and as an unrelated blog URL
in a #145 query record. The PR #209 review records name the three URLs as
history; they are records, not uses. No report chapter, README table, map,
protocol or hypothesis card states that any of the three companies sells such
a product.

| Claim ID | Repository text (the sentence that uses the page) | Location | Exact source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T208V-1 | "Anthropic sells AI models and AI coding assistants, the kind of tool studied (… the company's pricing page, D-2026-08, https://claude.com/pricing, opened on 2026-12-17, lists the coding assistant Claude Code in its paid plans)" | `evidence/primary/2026-ai-impacts-skill-formation.md`, `## Source strength`, "Conflict of interest" | D-2026-08: Pro card and both comparison tables list Claude Code for every paid plan; FAQ "Claude Code is included in all paid plans", tied to "your work in the terminal" and "heavy coding sessions"; API section lists per-token model prices | Direct (documented fact on the read date) | Keep. Wording fits; "coding assistant" is the item's characterization, not the page's words (see doubts) |
| T208V-2 | "Tencent Cloud sells CodeBuddy, an LLM-based code assistant whose listed capabilities include code completion and code review, with a pricing section and a purchase button (Tencent Cloud product page, D-2026-09, https://cloud.tencent.com/product/acc, in Chinese, opened on 2026-12-17; the author's reading of the page)" | `evidence/primary/2026-du-llm-static-false-positives.md`, `## Source strength`, "Conflict of interest" | D-2026-09: header lists "代码补全" (code completion) and "智能评审" (intelligent review); "基于腾讯混元代码模型", meta "基于混元代码大模型"; "立即选购" (buy now) to the purchase site; promotion for new purchases, renewals and subscriptions. **No pricing section and no prices**: "产品定价" (product pricing) is the action label of a promotion card linking to another product page | Direct for "sells", "code completion", "code review", "LLM-based" (translation judgment); **inaccurate detail** for "a pricing section" | **Qualify** (not applied; see below). The mark does not depend on the phrase |
| T208V-3 | "Red Hat sells a generative-AI coding assistant, included in its Ansible Automation Platform subscription (Red Hat product page "Automation coding assistant", formerly Red Hat Ansible Lightspeed, D-2026-10, https://…/automation-coding-assistant, opened on 2026-12-17: "The coding assistant service is included with your Ansible Automation Platform subscription")" | `evidence/primary/2026-linux-foundation-oss-genai-survey.md`, `## Source strength`, "Conflict of interest" | D-2026-10: "The automation coding assistant, formerly Red Hat Ansible Lightspeed, is a rich generative AI service …"; FAQ "The coding assistant service is included with your Ansible Automation Platform subscription."; "Buy It" for the platform | Direct; quote verified | Keep |
| T208V-4 | Bibliography entries | `REFERENCES.md` | Each brief | Direct | Added |

Numbers: no number from any page is used anywhere. Protocol outcome for all
three: **No protocol change**.

### T208V-2: correction applied by the caller

The source-reviewer session was allowed only to add the Source ID to each
item, so it reported the defect and held D-2026-09 at `Corrections required`.
The phrase "with a pricing section and a purchase button" described the page
inaccurately in one detail. The caller (claude-fable-5-2, the author of the
item in PR #209) checked the finding in the fetched HTML (the label "产品定价"
occurs only as the action label of a promotion card that links to
`/product/workbuddy-enterprise`) and replaced the phrase with:

> with a purchase button and a promotion for new purchases, renewals and
> expansions; the page shows no prices

The session had proposed "renewals and subscriptions"; the page's words are
"新购/续费/扩容" (new purchase, renewal, expansion), so "expansions" is used.
The mark `Major concern` and the count do not change: the sale rests on the
purchase button and the promotion, which the page shows. Under the approved
paragraph *Source strength checklist* in `governance/status-model.md`, this is
a checklist change that changes no finding, quote, number, locator,
interpretation or state in the P-2026-07 brief, so it does not trigger Flow D
for P-2026-07. With the correction applied, D-2026-09 takes the same proposed
state as the other two.

## States (proposal, not result)

| Source | Evidence review | Integration audit | Last verified | `verification_id` (front matter) | `independent_review` (front matter) |
| --- | --- | --- | --- | --- | --- |
| D-2026-08 | Reviewed brief | Verified (proposed) | 2026-12-17 (proposed) | `issue-208-2026-12-17-vendor-pages-review` | `Confirmed` (proposal) |
| D-2026-09 | Reviewed brief | Verified (proposed) | 2026-12-17 (proposed) | `issue-208-2026-12-17-vendor-pages-review` | `Confirmed` (proposal) |
| D-2026-10 | Reviewed brief | Verified (proposed) | 2026-12-17 (proposed) | `issue-208-2026-12-17-vendor-pages-review` | `Confirmed` (proposal) |

As the [same-PR final verification rule](../status-model.md#same-pr-final-verification)
requires, this head already carries, for all three sources, the proposed
`Verified` state, the proposed date 2026-12-17, a new `verification_id` and
`independent_review = "Confirmed"` in the brief front matter. **No independent
review has taken place**: these values are a proposal for the review to be
recorded at `governance/reviews/issue-208-2026-12-17-vendor-pages-review.md`
(the `verification_id` is that file's stem), not its result. They stand only
if that review confirms this exact head on 2026-12-17; any other outcome or
date changes the state or date in a new commit and the review is repeated. The
work record must keep a non-`Confirmed` value until the record-only commit, so
the Repository Gate is expected to fail on the head under review by design.
Conditions 3 and 4 of the rule (head up to date with `main` at review,
record-only commit after review with `git diff --name-only` recorded, merge
commit) remain to be met by the caller.

**Primary sources unchanged.** P-2026-05, P-2026-07 and P-2026-16 keep
`Reviewed brief / Verified` and their dates (2026-11-29, 2026-11-30,
2026-11-30); their registry rows, front matter and `Current use` are not
edited. Each brief changes by one inserted line in its checklist item (a link
to the new brief). The registry integration surface of each is its `Current
use` paths and brief link, neither of which changed, so the transition gate
sees no verification event for them. Under the approved paragraph *Source
strength checklist* (`governance/status-model.md`), the change is a checklist
change with no finding, quote, number, locator, interpretation or state
changed, so it does not trigger Flow D. The new link makes each primary brief
a `Current use` path of its new D source; that is a use of the D source, not
of the P source.

## Source strength marks (author's)

All three: source kind grey or vendor literature (no research design); study
items `Not applicable`; producer authority `No concern` for the fact used;
method stated `Not applicable`; objectivity and conflict of interest `Major
concern` (the producer sells the product the page promotes, the rubric's rule);
date and currency `Minor concern` (undated, no archive, read 2026-12-17); cites
own sources `Not applicable`. One major concern each.

## Content synchronization assessment

- Canonical change: register three documentary sources through Flow A and cite
  them in three existing checklist items (maintainer decision "Register before
  re-rating", 2026-12-17).
- Surfaces assessed: registry, briefs, documentary index, `REFERENCES.md`,
  report, README and maps, protocols, hypothesis register, attribution,
  doctrine and glossary, governance rules.
- Artifacts updated: three new briefs; `evidence/SOURCES.md`;
  `evidence/documentary/README.md`; `REFERENCES.md`; three checklist items;
  this record.
- Not applicable: report, README, maps and protocols (no use, no claim
  changed); hypothesis register (no matrix row or verdict uses these sources;
  the three marks were already `Major concern` and are unchanged); doctrine and
  glossary (no term or claim class changed); governance rules (none changed).
- Changelog: decided by the caller with the work record.
- Unresolved drift or maintainer decision: none (the T208V-2 correction is applied).
- Assessment record status: Completed for this pre-review head, except the
  changelog and work record, which the caller adds.

## What could not be established

- That any of the three products was sold at the time of the study whose
  checklist cites it (P-2026-05 v2 of 1 February 2026; P-2026-07 v1 of 26
  January 2026; P-2026-16 of October 2026). The pages are undated and read
  only on 2026-12-17. The rubric asks whether the producer sells tools of the
  kind studied; the items do not claim a date, and the briefs say this
  plainly.
- Any archived copy of the pages; none was made.
- An English page for Tencent CodeBuddy (script challenge, not run).
- Prices for CodeBuddy: the page shows none.

## Least-sure judgments

1. **D-2026-09 wording.** "A pricing section" was judged an inaccurate detail
   and corrected (T208V-2). Whether a purchase button and a purchase promotion
   are enough to say that the product is sold, with no price on the page, is a
   judgment.
2. **"Coding assistant" for Claude Code.** The pricing page never uses those
   words. The reading rests on the FAQ's terminal and coding-session wording
   and the navigation. The item's characterization is kept as is.
3. **"LLM-based" and "code review" for CodeBuddy.** "大模型" read as a large
   (language) model and "智能评审" as code review are translation judgments.
4. **D-2026-08 can support "API access to its models".** Added so that the
   item's words "AI models" also trace; it goes a step beyond the one fact
   named in the task (Claude Code in the paid plans).
5. **Objectivity marked `Major concern`.** The rubric's rule applied literally
   to a vendor's own product page; for the bounded fact (the product is
   offered) the interest does not cut against the statement, as each brief
   says. `Method stated` and `cites own sources` are `Not applicable` because
   the fact needs neither; a reviewer may prefer a concern mark.
6. **Classification and ID year.** Documentary (first-party product page) and
   2026 (year read, no displayed date).

## First independent review (2026-12-17, head `506f7c8`)

Reviewer: claude-sonnet-5-5, a new session, clean read-only worktree. Report, filed verbatim: [first review](issue-208-2026-12-17-vendor-pages-review-1.md). Outcome: `Unresolved disagreement`, with no material finding.

- D-2026-08 and D-2026-10: the reviewer fetched both pages and confirmed every fact, quote and locator.
- D-2026-09: the reviewer's plain requests to the Tencent page received only a script challenge page (about ten attempts), so it could not open the original. Every quote and locator matched the copy saved on 2026-12-17 for PR #209, which the reviewer counts as corroboration, not as an independent original. The caller repeated three plain requests after the review and also received the challenge page; no attempt was made to get past the challenge. The source-reviewer's fetch at 12:13:07Z is recorded with its response headers (`content-length: 73169`).
- Non-material findings 1, 3, 4 and 5 are applied: each brief now says that the hash identifies one fetch; the D-2026-09 brief flags "智能评审" as a translation judgment, names the site-wide "定价" navigation link (checked in the fetched HTML) and records the challenge page; the documentary index names the second fact D-2026-08 supports. Finding 2 needs no change.
- The caller's attempt to start a repeat review that would read the page through WebFetch was blocked by the session's automatic permission mode and was not retried. On a decision card on 2026-12-17 the maintainer chose "I will upload the page", against leaving D-2026-09 unverified and against allowing the web reading tool, and supplied a PDF print of the page made in a browser (7 pages, created 2026-12-17T12:33:40Z by Safari, 5,041,810 bytes, SHA-256 `4807925540642d61aa1e1750980290080c23c7b1072f1103b6f8788b3afb2e7e`). The PDF is kept outside the repository. The caller checked that its text carries the header block, the three buttons, the promotion card with the label "产品定价", the product forms and no price; `pdftotext` writes some characters as look-alike code points.
- Next: a repeat review of the D-2026-09 items against the maintainer's copy, and of these edits.

## Second independent review (2026-12-17, head `fa57d34`)

Reviewer: claude-sonnet-5-5, a new session, clean read-only worktree; it read the maintainer's PDF and did not fetch the Tencent URL. Report, filed verbatim: [second review](issue-208-2026-12-17-vendor-pages-review-2.md). Outcome: `Corrections required` (the first on this change).

- The PDF's hash, size, page count and creation time match the record. It confirms what the P-2026-07 sentence and the registry row rely on: the header block with the listed capabilities, the buttons "立即选购", "立即下载" and "企业版登录", the promotion text "新购/续费/扩容", the label "产品定价", the product forms, the model reference and that no price is shown. The corrected P-2026-07 sentence is accurate to the print.
- One material finding: the brief listed as verbatim page content five items that the print does not show (the promotion card's full title and the words "订阅时长", both clipped; the two link targets; the meta description; the site-wide "定价" menu link). Applied as the reviewer's first option: *Citation, version and access* now says what each copy reaches, and each of the five items is marked "(HTML fetch only)". None of the five is used by the checklist sentence or the registry row. Finding 2 (non-material) is covered by the same labels; the audit bullet on the card link is labelled too. Finding 3 needs no change.
- These edits are not yet reviewed; a third, short review of the edited D-2026-09 lines follows.

## Checks run on this head

Listed with results in the report to the caller. The validator's check for
exactly one new work record is expected to fail until the caller adds the work
record.
