# Issue #208 (company pages): independent review, part A (six new documentary sources)

- Reviewer: `claude-sonnet-5-5` (independent-reviewer role). Date: 2026-12-20.
- Reviewed head `ab4284a`, base `f69fc2a`, in the detached worktree `/tmp/rvcpa`.
- Authors: the briefs and checklist changes were drafted by `claude-opus-5-5`. The work record, changelog and memory line were written by `claude-fable-5-2`. I am neither.
- Author notes: I had no access to them. The implementation record is the author's own written record, not private notes, and I read it.
- Statements about the maintainer's decisions ("Register before re-rating", "Так роби", the access change) are the author's unverified statements. I could not verify them.

**Outcome: Corrections required.** Two findings are material (F1, F2). Both are small text corrections. All six pages were opened and all their quotes are on the pages. The proposed `Verified` / 2026-12-20 state cannot stand until F1 and F2 are corrected and the review is repeated on the new head.

## Start-of-work declaration

- Active issue: #208, live plan #143. Scope approval is the author's unverified statement.
- Role: independent-reviewer, working read-only under role-scoped reading.
- Flow under review: Flow A, six objects.
- Source IDs in scope: D-2026-11 to D-2026-16.
- Both evidence review and integration audit are in scope.
- Content synchronization assessment: reviewed, not performed by me.
- Reviewer independence: a different model, in a clean session.
- Substantive-change discussion: not triggered by me.

## What I read in full, first line to last

- `/tmp/co/common.txt`.
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`. The independent-review and validator-pitfalls skills were supplied in the task text and I used them as given.
- `governance/independent-review.md`, `governance/status-model.md`, `governance/evidence-review.md`, `governance/integration-audit.md`.
- The whole *Source strength rubric* section of `governance/hypothesis-evaluation.md` (heading to next `## `).
- The *Source strength checklist* section of `governance/templates.md`.
- The implementation record (332 lines) and the work record `2026-12-20-issue-208-company-pages.toml`.
- The six new briefs (lines 1 to end each) and the precedent brief `2026-red-hat-automation-coding-assistant-page.md`.
- Of `evidence/SOURCES.md` I read only the six new rows, as the task allows, through the diff.
- I also read the diffs of `evidence/documentary/README.md`, `REFERENCES.md`, `CHANGELOG.md` and `governance/memory.md`.
- For cross-checking I read the nine conflict-of-interest passages in the citing briefs. I did not review them.

## Commands run

- `python3 -m tools.repository_validator`: passed ("Repository contract passed").
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: fresh.
- `curl -sL` of each page into its own directory under `/tmp/rvA/<name>/`, saving page and headers.
- `python3 -I /tmp/rvAs/txt.py` (my own tag-stripping converter, kept in a separate directory) for the plain-text copies.
- `python3 -I tools/claim_check.py <brief> --source /tmp/rvA/<name>/text.txt` per brief.
- `git grep` repository searches at `ab4284a` for each company name and host, "Google sells" and "Antigravity".
- `curl -sIL` for headers: KPMG Last-Modified, LogicStar Last-Modified, the Google redirect.
- Two extra fetches: `https://insights.logicstar.ai/` (context only), and arXiv `2606.24060v1` (to check the Strateegia footnote 1).

## Pages and originals opened

All six registered URLs returned HTTP 200 with the final URL equal to the requested URL. None carries a displayed or HTML date. The KPMG and LogicStar `Last-Modified` headers are as the briefs state.

| Source | My fetch (2026-12-20) | Match with author's table |
| --- | --- | --- |
| D-2026-11 Notion | 199,633 B, SHA `2000b847…` | Size differs by 15 B and hash differs. The page was re-served. The visible text matches, and all 13 quotes are found. |
| D-2026-12 KPMG | 189,574 B, SHA `477860aa…` | Size and SHA-256 identical to the author's. |
| D-2026-13 Strateegia | 72,901 B, SHA `e306f0c3…` | Size and SHA-256 identical. |
| D-2026-14 Fincons | 54,361 B, SHA `4ecb0efc…` | Size identical. Hash differs, so served bytes vary between fetches (the Red Hat brief records the same). Text matches. |
| D-2026-15 LogicStar | 256,638 B, SHA `638c110d…` | Size and SHA-256 identical. |
| D-2026-16 Google | 360,459 B, SHA `61b11be5…` | Size identical. Hash differs. Text matches. The `/products/gemini` request gave a 301 to `/gemini`, as the brief says. |

- The plain-text copy sizes cannot be compared. My converter differs from the author's.
- P-2026-22 footnote 1 does give `https://strateegia.digital/en`. The arXiv PDF is 1,950,344 B, equal to the author's.
- Not opened by me: nothing in my scope. The author's "Not opened" table (Crowdbotics, `codeassist.google`, the Google Code Assist page, Collov) is consistent with the briefs. I did not re-request those hosts because they are outside my part.
- I did not re-verify the author's "not opened" results. I only note that the briefs do not rely on them.

## Per-source table

E7 `claim_check` counts are quotes found / not found, numbers found / not found. Every number "not found" is a Source ID or the read date (18, 29, 22, 16, 26, 12, 20).

| Source | E7 on my plain-text copy (SHA-256 of copy) | Quotes, numbers and facts vs the page | "Sold or offered" and "supports only" boundary | Checklist marks re-derived |
| --- | --- | --- | --- | --- |
| D-2026-11 Notion | 13/0; numbers 0/3 (`ba69d8b9…`) | All correct. See F4 for a completeness point. Canonical link, title and "© 2026 Notion Labs, Inc." confirmed. | **F1:** the page never says "paid". | Agree. 1 major (objectivity). Date is Minor. |
| D-2026-12 KPMG | 7/0; numbers 0/4 (`c4bf72af…`) | All Korean strings are present verbatim and the glosses are correct (see below). `dateCreated`, `Last-Modified` and the `og:title` "Legal" are as the brief says. | Services firm with an RFP button and "Submit RFP", no prices. Brief and registry say "offers". Fine. | Agree. |
| D-2026-13 Strateegia | 6/1; numbers 0/5 (`dccc3d73…`) | The one miss is the `<h1>`: "the", "collaborative", "artificial intelligence" and "platform" sit in separate spans, so it is visible text. The meta description is present. No canonical link. The 60-countries line, the "plans", "login", "start now" and "plans and pricing" links, and the "© 2025 strateegia" footer are correct. No company named (no ltda, inc, CNPJ or CESAR). The script data does carry prices (e.g. R$ 399.99 and "free"), unused, as the brief says. | "Offered with plans and pricing" rests on the link text. The registry says "no price shown as text". Fine. | Agree. Producer authority is Minor because no operator is named. 1 major. |
| D-2026-14 Fincons | 13/0; numbers 1/3 (`f1e09db6…`) | All correct. No "requirement", "specification" or "user stor" on the page. The only "use cases" is in the Methodology phase "Assessment of existing source application". Footer "Fincons Group AG", canonical link and "over 40 years" are correct. | "Request a demo", "Contact us" and "Proprietary Solutions", no prices. The registry says "offers". The checklist says "sells" (see F7). | Agree. |
| D-2026-15 LogicStar | 19/1; numbers 3/4 (`8bb93af4…`) | The one miss is a `<br>` between "SDLC," and "with"; the meta description contains the exact text. Section names, the "Delivered for customers" tags, "$6M raised", the FAQ quotes and the NeurIPS/ICML/COLM line are correct. The dashboard and `insights.logicstar.ai` are not on the page (0 occurrences), as the brief says. `Last-Modified` 19 Dec 2026 05:09:29 is correct. | "Request an evaluation" and "Delivered for customers", no prices. The registry says "offers". The checklist says "sells" (F7). | Agree. |
| D-2026-16 Google | 21/0; numbers 7/1 (`63535365…`) | All correct. See F2 and F3. Plans and prices ($20, $100, $30, $0 seat fee), the Antigravity footnote, the FAQ model text (Gemini 4, Claude Opus 5.5 and Sonnet 5.5) and the API pricing sentence are verbatim. | Priced plans and a "Buy Team Premium" button: sold. Boundary matches. | Agree. |

Korean glosses in D-2026-12: I read the passages myself and found all correct. These are the "What we do" sentence, "고객의 원하는 최적의 솔루션", the Enterprise Application item, the "AI Total" item and "제안 요청하기". The judgment that "시스템 구축" and "구축" are translation choices is honest. The omission of the e-signature certification item in the "other listed services" sentence is trivial. The brief says the page names no coding-agent tool or service, and a search of the page text for 코딩, 소프트웨어, 개발, code, maintenance and agent found only the "AI Agent 플랫폼 (KAIgen)" menu label.

Best page chosen. I found nothing that misrepresents what any company offers. Notion's `/product/ai` is the right page. The author's note that the KPMG AI service pages show no coding agent is unverifiable by me. The Google brief's note that the Code Assist hosts were refused is consistent.

## Registration under Flow A

- Classification as primary documentary is correct, matching the D-2026-08 to D-2026-10 precedent.
- IDs: D-2026-11 to D-2026-16 are free (no earlier use at `f69fc2a`) and sequential after D-2026-10. The registry shows D-2026-04 to D-2026-16.
- The six registry rows are `Reviewed brief` / `Verified` / 2026-12-20. They match each brief's front matter. The `evidence_state_check` and the validator pass.
- The documentary index section and the `REFERENCES.md` entries are present and consistent, except for the "paid" wording (F1).
- Each brief's `current_use` front matter matches the registry's Current use paths.
- Grey-literature checklists: I re-derived each mark under the rubric.
  - Study items are Not applicable.
  - Objectivity is Major. This matches the Red Hat, Tencent and Anthropic precedent and the rubric's rule that a vendor link is visible.
  - Date and currency is Minor.
  - Method stated and Cites own sources are Not applicable for the fact used.
  - Producer authority is No concern (Minor for Strateegia, which names no operator).
  - Each brief has one major concern. All marks agree with mine. None changes a count of major concerns.
- Integration audit and trace: I searched for every company and product name.
  - The company and host mentions are as claimed: only the registry, documentary index, `REFERENCES.md`, the nine citing items, the changelog and memory line, and #147 and #208 records.
  - No report, README, protocol or hypothesis card cites any of the six pages. `Antigravity` appears only in the registry, `REFERENCES.md` and the four citing briefs. Protocol outcome "No protocol change" is right.
  - One defect, F2: the Google brief understates unsourced "Google sells" text.
- Same-PR final verification (`governance/status-model.md`):
  - Condition 2 is met on the head: the registry and briefs carry Verified, 2026-12-20, a new `verification_id` and `Confirmed`. The date is valid only if review confirms on 2026-12-20.
  - Condition 1 requires corrections in the head. F1 and F2 are open, so it is not yet met.
  - Conditions 3 and 4 remain with the caller. They are being up to date with `main` at confirmation, a record-only commit afterwards, and a merge commit.
  - The head is stacked on the unmerged PR #213 and PR #215 (`46e6dde` is an ancestor). I cannot see the live `main` or those PRs from here.
  - The work record's `independent_review = "Review unavailable"` is set after review and is not a finding.

## Statements in the implementation record, changelog and memory line

- The originals table's sizes and hashes match for KPMG, Strateegia and LogicStar. Notion differs by 15 bytes. Fincons and Google match in size and differ in hash. In all cases the text and quotes match.
- The E7 table's counts for D-2026-13 (7/0) and D-2026-15 (20/0) differ from mine (6/1, 19/1). The causes are my converter (a split `<h1>` and a `<br>`) and the author's. They are not defects.
- The "Not opened" section is consistent with the briefs.
- The claim "Google sells … P-2024-02, P-2026-15 and the COD cell without a source" in the record's trace matches the repository. See F2.
- The newest `CHANGELOG.md` entry says each page "supports only what the company offers or sells on the day it was read" and lists the nine marks correctly. The memory line is consistent. Neither makes a claim beyond the briefs.
- The work record is the only place with a count mismatch (F6).
- The "least-sure judgments" list in the record is honest. Three of its items (Notion, LogicStar "sells", Google's Antigravity) overlap with my F1, F7 and F3.

## Findings

**F1. Material. "Paid plans" for Notion AI is not on the page.**

- Where:
  - `evidence/documentary/2026-notion-ai-product-page.md` lines 91-93 ("Repository interpretation"): "sells a generative-AI product, Notion AI, inside its paid plans".
  - The same words in the `evidence/SOURCES.md` D-2026-11 row ("sells Notion AI in its paid plans").
  - The `REFERENCES.md` D-2026-11 entry ("Notion AI sold in paid plans").
  - The P-2025-18 item (`evidence/primary/2025-li-vibe-coding-product-teams.md` lines 274-275, part B) repeats it.
- What the page does show: a Free plan with a "Trial of Notion AI". A Business plan ("For growing businesses to streamline teamwork.", button "Get started") with per-seat monthly credits. "Business and Enterprise plans give each workspace member a set amount of Notion AI credits each month". Additional usage via "a separate, workspace-managed balance". "Contact sales", "Pricing" and "Request a demo" links, and no prices. The words "paid", "price" and "subscription" never occur as a statement about the plans. That the Business plan is paid is true in the wider world, but it is not shown on the registered page. The author read `notion.com/pricing`, but did not register it.
- Why it matters: the registry's "supports only" boundary and the P-2025-18 judgment both rest on "sells".
- Fix (brief lines 91-93): "The page documents that Notion Labs offers a generative-AI product, Notion AI, in a Free plan (trial) and in Business and Enterprise plans that give each member monthly Notion AI credits, with additional usage in a separate workspace-managed balance; the page shows no price, and it links to a pricing page and to sales contact. It also documents that the product works on pages, documents, tasks and databases in a Notion workspace."
- Fix (registry): "Only that Notion Labs, on the read date, offers Notion AI, a generative-AI product for pages, documents, tasks and databases in a Notion workspace, in a Free trial and in Business and Enterprise plans with monthly per-member credits (the page shows no price)…"; keep the remainder of the cell unchanged.
- Fix (`REFERENCES.md`): "Notion AI offered in Business and Enterprise plans with monthly credits (no price on the page) for work on pages, documents, tasks and databases…".
- Either replace "sells" and "paid plans" in the P-2025-18 item and the checklist wording ("sells the product", "that it is sold") likewise, or register `notion.com/pricing` as a seventh source and cite it. The first option is simpler.

**F2. Material. The Google brief's integration-audit search statement is incomplete.**

- Where: `evidence/documentary/2026-google-cloud-gemini-for-business-page.md` lines 197-202: "Two further texts state without a source that Google sells AI tools: the conflict-of-interest item of P-2026-15 … and a rating-table cell for P-2025-10 in the COD node text…".
- Problem: my search found more, as the implementation record's open point 3 also admits.
  - The P-2026-15 brief, `evidence/primary/2026-bergh-chatgpt-retention-ownership.md` lines 209 and 240.
  - The COD cell (`research/hypotheses/nodes/COD.md` line 272, generated into `report/appendices/mechanism-hypotheses.md` line 2033).
  - The P-2025-10 brief's Limitations (`evidence/primary/2025-dora-ai-assisted-development.md` line 266, "Google sells AI coding tools").
  - The P-2025-12 brief's Limitations (`evidence/primary/2025-he-cursor-velocity-quality.md` line 290, "Google sells AI…").
  - The P-2024-02 brief (`evidence/primary/2024-dora-accelerate-state-of-devops.md` line 86, "Google sells AI coding tools").
- Fix (replace those sentences): "Further texts state without a source that Google sells AI tools and do not cite this page: the conflict-of-interest item of P-2026-15 (`evidence/primary/2026-bergh-chatgpt-retention-ownership.md`, two places); the Limitations sections of P-2025-10 and P-2025-12; the P-2024-02 brief (`evidence/primary/2024-dora-accelerate-state-of-devops.md`); and a rating-table cell for P-2025-10 in `research/hypotheses/nodes/COD.md` (generated into the register). They are not changed here; see the implementation record, open points 1 to 3." (The implementation record's open point 3 mentions the Limitations sections and P-2024-02, so it is already accurate.)

**F3. Non-material. The Google brief attributes the Engineering-tab list to Antigravity.**

- Where: brief lines 103-107 ("an agentic development platform for software engineers (Google Antigravity) whose listed uses include turning requirements into technical specifications, reviewing pull requests…").
- Problem: on the page the list sits under the line "Gemini helps your team:". The lead sentence of the same tab is "Speed up release cycles with enterprise AI coding in Google Antigravity. Build and publish custom AI agents on Gemini". The list is therefore the page's description of what Gemini helps a team do, in a tab that names Antigravity first. The brief's "Documented content" bullet (lines 68-72) states it accurately; only the interpretation sentence is stronger.
- Fix: "…an agentic development platform for software engineers (Google Antigravity); in the same Engineering tab, a list headed "Gemini helps your team:" names turning requirements into technical specifications, reviewing pull requests, running background agents across repositories and writing and fixing tests."
- For part B: the P-2026-20 item (`evidence/primary/2026-agarwal-spec-driven-development-practice.md` lines 293-295) and P-2026-18 item (`evidence/primary/2026-tufano-spec-driven-test-generation.md` lines 221-222) say Antigravity's "listed uses include" these labels. This is the same inference.

**F4. Non-material. The Notion brief omits the page's "build" sentences.**

- Where: brief lines 75-78 and 9-11 of "Documented content" ("The only mention of code is…"; "does not say that Notion AI writes software code or builds applications or prototypes").
- Problem: the page says "Your Notion Agent can build, edit, and take action. Anything you can do in Notion, your Notion Agent can do for you." and, in the banner, "New: Agent can build forms." It also lists GitHub as a connected app. These are relevant to P-2025-18's "not of the kind" judgment, and the brief should show them.
- Fix: add a bullet after line 78: "- The page also says "Your Notion Agent can build, edit, and take action" and (banner) "Agent can build forms"; the object of "build" is not stated beyond forms, and the page does not describe building software." Change "The only mention of code" to "The only mention of writing code".

**F5. Non-material. The Notion registry row says "paid" and the "supports only" boundary does not say the page shows no price.** This is covered by F1. Listed separately only to say: the same issue does not arise for the other five rows. Google has prices, Strateegia has "plans and pricing" link text, and KPMG, Fincons and LogicStar say "offers".

**F6. Non-material. Work record changelog reason says "eight evidence briefs".**

- Where: `governance/work-records/2026-12-20-issue-208-company-pages.toml` line 11: "the conflict-of-interest marks of eight evidence briefs change".
- Problem: the same record's `primary_flow`, the implementation record and the CHANGELOG entry say nine (five rise, three fall, one aligned). The CHANGELOG entry itself is correct.
- Fix: "Six new documentary sources are registered and the conflict-of-interest marks of nine evidence briefs change." The `independent_review` value is untouched.

**F7. Non-material. "Sells" for LogicStar and Fincons is stronger than the page.**

- Where: `evidence/documentary/2026-logicstar-home-page.md` ("Objectivity and conflict of interest: … The producer sells the offer the page promotes") and the Fincons brief (same sentence).
- Problem: neither page shows a price or purchase. LogicStar shows customer engagements ("Delivered for customers"). Fincons shows "Request a demo". The registry rows and `REFERENCES.md` already say "offers", and the author flags the LogicStar point as least sure.
- Fix: "The producer offers to customers the service the page promotes."

No finding changes any checklist mark, any source state, or the count of major concerns. All E7 misses are explained above. I found no quote that is only in non-visible markup, except the Strateegia meta-description quote, which is also in the visible body text ("an innovative digital platform where people and intelligent assistants work together…"). The Fincons, LogicStar and Notion canonical link tags are present in the head. The Strateegia page has no canonical link, as the brief says.

## Sample and scope notes

- Every use in my part is load-bearing for a `Verified` source, so I checked all of them. I did not review the nine citing briefs (part B). The cross-checks above are only where a citing item contradicts or over-reads a new brief (F1, F3).
- I did not run the unit tests or the Repository Gate. The Repository Gate is expected to fail only on `independent_review` until this review is recorded.
- No originals were left unresolved. Nothing was inferred from a page I could not open.

## Files used

- `/tmp/rvcpa/evidence/documentary/2026-{notion-ai-product,kpmg-korea-consulting-services,strateegia-platform,fincons-genai-application-modernisation,logicstar-home,google-cloud-gemini-for-business}-page.md`
- `/tmp/rvcpa/evidence/SOURCES.md`, `/tmp/rvcpa/evidence/documentary/README.md`, `/tmp/rvcpa/REFERENCES.md`
- `/tmp/rvcpa/governance/reviews/issue-208-2026-12-20-company-pages-implementation.md`
- `/tmp/rvcpa/governance/work-records/2026-12-20-issue-208-company-pages.toml`
- My downloads and copies: `/tmp/rvA/{notion,kpmg,strat,fincons,logic,google,ins,arx}/`. My scripts: `/tmp/rvAs/txt.py`.
