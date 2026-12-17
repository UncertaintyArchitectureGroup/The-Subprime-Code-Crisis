# Issue #208 (vendor product pages D-2026-08 to D-2026-10): independent review

- Reviewer model ID: claude-sonnet-5-5 (Sonnet 5.5). It is neither claude-opus-5-5 (intake author) nor claude-fable-5-2 (checklist sentence, work record, changelog).
- Review date: 2026-12-17.
- Reviewed head: 506f7c8 (base main db5548f, one commit ahead). Detached worktree /tmp/rvvp, read-only. Scope: `git diff db5548f 506f7c8` outside `governance/repository-intelligence/`.
- Author notes: I did not read any author notes. I read the committed implementation record, as the task required.

## Outcome: Unresolved disagreement

I could not open the Tencent page (D-2026-09) in its served form, so I cannot confirm D-2026-09. This is not a finding of error. The Anthropic and Red Hat pages I opened support every fact the briefs take from them. For the Tencent page I could only check a copy the author's team saved earlier, which corroborates the brief but is not an independent original. `Confirmed` would cover the head and all three proposed `Verified / 2026-12-17` states together, so I do not give it. I record no material defect in what I could check. The 5 findings below are non-material.

To resolve: someone with access to the served Tencent page repeats checks 1 and 2 for D-2026-09. I recorded my fetches below. A repeat review then checks only the Tencent items.

## What I read in full

- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `governance/independent-review.md`
- `governance/status-model.md`
- `governance/evidence-review.md`
- `governance/integration-audit.md`
- `governance/templates.md`, section *Source strength checklist* (lines 88-113)
- `governance/hypothesis-evaluation.md`, section *Source strength rubric* (lines 454-593)
- `AGENTS.md`, section `## Evidence and claim-type rules` (lines 125-254), which contains the "Every material factual claim must trace" sentence. I read that section, not the whole file.
- The three new briefs under `evidence/documentary/`
- `governance/reviews/issue-208-2026-12-17-vendor-pages-implementation.md`
- `governance/work-records/2026-12-17-issue-208-vendor-pages.toml`
- The whole delta, apart from the generated RI files
- The complete `## Source strength` sections of P-2026-05, P-2026-07 and P-2026-16

## Originals fetched

Each was fetched with `curl -sL`, TLS verified, into its own new empty directory under /tmp/rvx. My scripts are in /tmp/rvx/scripts, run with `python3 -I`. Nothing downloaded was executed.

| Source | URL | HTTP | Size | SHA-256 | Fetched (UTC) |
| --- | --- | --- | --- | --- | --- |
| D-2026-08 | https://claude.com/pricing | 200 | 1,482,430 | `1de62ede431e5380daccc55aa801253320c4f2d1eb19ce525025df7f80e968a8` | 2026-12-17T12:23:57Z |
| D-2026-08 (second fetch) | same | 200 | 1,482,430 | `da920bd121173c6c8dc84255d30c7382bb3db2197786efa02bd739e536990748` | later the same day |
| D-2026-09 | https://cloud.tencent.com/product/acc | 200 | 24,339 | `e789a51e899666bc6f8e6c23b677848c8a424305adababda507f309b799731b0` | 2026-12-17T12:23:58Z |
| D-2026-10 | https://www.redhat.com/en/technologies/management/ansible/automation-coding-assistant | 200 | 479,723 | `c901e6406caebe743258f502c1d1968886656499475294bd7903912068f89a58` | 2026-12-17T12:23:58Z |

- **D-2026-09 (Tencent) was not the page.** Every plain `curl` returned a JavaScript bot-challenge stub of 24,339 to 25,103 bytes, about 10 times. The stub contains no product text; `立即选购` is absent.
- **A browser User-Agent was blocked.** I tried one request with a browser User-Agent to get past the challenge. The Claude Code auto-mode permission classifier denied it as unauthorized access. I did not retry it or get the same result another way. If the maintainer wants that route, they must approve it.
- **Supplementary copy only.** The author's team had saved a Tencent copy at `/tmp/w208/pages2/t4.html` (73,169 bytes, SHA-256 `ece778d8efe15ebee9a0122f75f71c168133ca3970b88619d821f0cb84d8dda4`). The implementation record names it as a PR #209 copy. It is not my independent original. I used it only as corroboration, and I give no confirmation from it.
- **Hashes do not reproduce.** The briefs record SHA-256 `84013e7e…` (D-2026-08), `a2ed353e…` (D-2026-09) and `11d1fadc…` (D-2026-10). None of my fetches matches, and the author's version-of-record files are not on disk, so I cannot match them.
  - D-2026-08: the same size as the author's, with different bytes. My two fetches also differ from each other (2,751 byte positions), but the visible text from my two fetches is identical.
  - D-2026-10: my fetch equals the hash the implementation record gives for the PR #209 copy, `c901e640…`. It differs from the brief's recorded `11d1fadc…`.
  - This agrees with the author's statement that bytes change between fetches while visible text does not.

## Checks on the pages

### D-2026-08 (Anthropic): all facts confirmed

- **Citation details.**
  - The title is "Plans & pricing | Claude by Anthropic".
  - The canonical link is `https://claude.com/pricing`.
  - The footer reads "© 2026 Anthropic PBC".
  - There is no `datePublished` or `dateModified`, and no `Last-Modified` header.
  - The "subject to change at Anthropic's discretion" footnote is present.
- **Claude Code in the plans.**
  - The Pro card lists "Claude Code" under "Everything in Free, plus:".
  - The "Compare features across plans" table shows Claude Code as No, Yes, Yes, Yes for Free, Pro, Max, Ultra.
  - The Team card lists "Claude Code and Claude Duet§".
  - The Team table shows Yes for Team, Enterprise (self-serve) and Enterprise (sales-assisted).
- **FAQ and models.**
  - The FAQ "Is Claude Code included in my plan?" answer matches the brief verbatim.
  - The API section lists Fable 5.2, Opus 5.5 and Sonnet 5.5 with "/ MTok" prices.
  - "Claude Code" appears under the nav "Developers" and "Build with".
- **The brief's own admission is true.** The page does not use the words "coding assistant".
- **Tool run.** `python3 tools/claim_check.py` on my plain-text copy (SHA-256 `8c4e3a22ec267332a4d1b50a9ac858d5bb568093aab7bede0ec0d4a2144f67e5`): quotes 6 found, 1 not found, 0 not checked; numbers 5 found, 0 not found. The one miss is "Claude Code and Claude Duet§", a spacing artefact. In the HTML it reads `Claude Code and Claude Duet<sup>§</sup>`, and I checked it by hand (finding 2).

### D-2026-10 (Red Hat): all facts confirmed

- **Citation details.**
  - The canonical link matches the URL.
  - The footer reads "© 2026 Red Hat".
  - There is no date field and no `Last-Modified` header.
- **Quotes on the page.**
  - "rich generative AI service that uses natural language prompts to generate trusted, reliable YAML code" and "formerly Red Hat Ansible Lightspeed" are present, with a line wrap in the middle.
  - The "Features and benefits" wording "accessed using the Ansible VS Code extension" is present.
  - "Choose your model provider" lists IBM watsonx Code Assistant, Google Gemini (Vertex) and Red Hat AI.
  - The FAQ "Is there a cost for the automation coding assistant?" answer is verbatim: "The coding assistant service is included with your Ansible Automation Platform subscription. Standard usage charges from your chosen connected model provider apply separately."
  - The closing "Start using Red Hat Ansible Automation Platform" block has "Try It", "Buy It" and "Talk to a Red Hatter".
- **Tool run.** `claim_check.py` on my plain-text copy (SHA-256 `1c1d706181b44f04e28b686f7e7fde2926a9f96fb773c2e3e59f82650eb5f41a`): quotes 9 found, 0 not found; numbers 0 found, 2 not found. The two "numbers" are "12" and "17", the day of the read date 2026-12-17, checked by hand.

### D-2026-09 (Tencent): unresolved, corroboration only

I checked every quote and locator in the brief, on the HTML and on the extracted text of the author-team copy. All are present, including the Chinese strings without spaces, searched as exact substrings after whitespace removal. This is corroboration, not independent confirmation.

- **Header and buttons.**
  - The header block "Tencent CodeBuddy（简称 CodeBuddy），…提供 Craft 开发智能体、AI 对话、代码补全、单元测试、智能评审" is present, followed by 知识库, 工程理解 and MCP Server.
  - The buttons `立即选购` (to `buy.cloud.tencent.com/aipay?operation_type=new_buy`), `立即下载` and `企业版登录` are present.
- **Promotion card.** The card "限时 · 双倍 Credits" carries "活动期间新购/续费/扩容，按账号数与订阅时长赠送等量积分".
- **The `产品定价` label.**
  - It occurs only as the action label of that promotion card, in the HTML and in the page data (`btnText`).
  - The card links to `https://cloud.tencent.com/product/workbuddy-enterprise#…`.
  - There is no price on the page (no ¥, ￥, 元/, 价格, 套餐, 计费).
  - The corrected sentence "with a purchase button and a promotion for new purchases, renewals and expansions; the page shows no prices" is therefore accurate to this copy.
- **Other quotes.**
  - 产品形态 lists CodeBuddy IDE, CodeBuddy 插件 and CodeBuddy Code（CLI）.
  - 产品特性 and 腾讯混元模型 carry "基于腾讯混元代码模型".
  - The meta description "腾讯云代码助手，是一款辅助编码工具，基于混元代码大模型" is present.
  - The "腾讯内部超过50%的研发…" claim is present.
  - The page title and canonical link match, and there is no date field.
- **Glosses.** They are fair. "新购/续费/扩容" is new purchase, renewal and expansion, so "expansions" is the right word and "subscriptions" would not have been.
- **Tool run on the author-team copy.** `claim_check.py` on the extracted text (SHA-256 `0287dea5a49d243513e8b1211b9b4eb5d70c798c67fac42cd845bc4ddf8b89fb`): quotes 2 found, 0 not found; numbers 2 found, 1 not found ("17", the read date). I did not run it on a text I derived from my own fetch, because I have none.

## Findings (all non-material)

1. **Hash and size of record are not reproducible (non-material).** See "Originals fetched": the byte hash varies per fetch and only the visible text is stable. The three briefs, under "Citation, version and access", state a single SHA-256 as if it identified the version.
   - Fix: add to each brief one sentence, for example: "Served bytes differ between fetches (same size, different SHA-256); the visible text and meta description did not differ across the fetches compared. The hash identifies one fetch."
   - The implementation record already says this, but the briefs do not.
2. **E7 count differs from the record (non-material).** The implementation record says D-2026-08 gives 7 quotes found and 0 not found. On my text copy the tool gives 6 found and 1 not found, because my extraction put a space before "§". This is not a defect in the brief, and no fix is needed beyond noting that the tool result depends on how the text was extracted.
3. **"Code review" for 智能评审 is not flagged as a translation (non-material).** The brief glosses 智能评审 as "intelligent review". The P-2026-07 item and the registry row say "code review". The implementation record calls this a translation judgment, but the brief's *Limitations, conflicts and external validity* flags only 大模型.
   - Fix: in `evidence/documentary/2026-tencent-cloud-codebuddy-page.md`, line 124, change "the reading of "大模型" as a large language model is a translation judgment" to "the readings of "大模型" as a large language model and of "智能评审" (intelligent review) as code review are translation judgments".
4. **Site navigation has a pricing link (non-material, on the author-team copy only).** The page's global header navigation contains "定价" (pricing), and the install cards carry "免费活动" (free offer) tags. The brief's statements "no pricing section" and "the page shows no prices" remain true of the page content.
   - Fix (optional): in the D-2026-09 *Documented content*, add "The site-wide navigation menu has a "定价" (pricing) link; the page itself has no price." This makes the absence claim exact.
5. **README sentence is narrower than D-2026-08's registry cell (non-material).** `evidence/documentary/README.md` says each page "supports one fact: that the company sells a product of the named kind". The D-2026-08 registry cell and brief also allow "API access to its models", a step the implementation record admits goes beyond the one fact.
   - Fix: in the README sentence, add "(D-2026-08 also: that it sells model access through its API)".

## Review of the requested points

- **1. Facts and locators.** D-2026-08 and D-2026-10 match the page as fetched today, at the locators given. D-2026-09 matches the author-team copy and is unresolved for the served page. The corrected P-2026-07 sentence is accurate to that copy.
- **2. Briefs.**
  - Citation, no displayed date, read date, and the sections each brief reports: all accurate. The date and currency items are `Minor concern`.
  - The "what the source does not establish" lists are adequate for the bounded use.
  - The checklist follows the template form.
  - Marks are defensible and unchanged in count: producer authority `No concern`; method stated `Not applicable`; objectivity `Major concern` under the rubric's visible-vendor rule; date and currency `Minor concern`; cites own sources `Not applicable`; study items `Not applicable`.
  - Each brief's last bullet says "one major concern", which equals its one `Major concern` mark.
  - I would not change any mark. Changing "method stated" to `Major concern` would give a count of two. I judge `Not applicable` defensible for a bare statement of what is offered, so I raise no finding.
- **3. Registry, documentary README and `REFERENCES.md`.**
  - Registry rows, README entries and REFERENCES entries are consistent with the briefs, apart from finding 5.
  - `Can support` is no wider than the briefs.
  - `Current use` is complete. My `git grep` for the IDs, URLs, product names, "sells" and "Ansible Lightspeed" finds only the three checklist items, REFERENCES, the registry, the README, the changelog, memory.md and review records that name the URLs as history.
- **4. States.** The head carries all that it can before review:
  - `Reviewed brief`, `Verified`, `2026-12-17`, `verification_id` `issue-208-2026-12-17-vendor-pages-review` (the stem of the future review record) and front matter `independent_review = "Confirmed"`, in all three briefs.
  - Each brief and the implementation record say these are a proposal and not a review result.
  - The same pending wording remains in the merged `D-2025-11` brief, so this matches the repository's established pattern.
  - The work record has `independent_review = "Review unavailable"`, which is non-`Confirmed` as the rule requires.
  - The Repository Gate fails with exactly one issue, "Verified transition introduced for D-2026-08, D-2026-09, D-2026-10 requires work record independent_review = "Confirmed"". This is the one failure `governance/status-model.md` expects at this head, and I found no other.
  - I could not tell from the worktree whether `main` has moved beyond db5548f, so condition 3 (up to date with `main`) is not checked. The caller must recheck it, and the record-only commit and merge-commit conditions remain open.
- **5. The primary sources.**
  - The diff to the three primary briefs is only the three Source ID links plus the P-2026-07 sentence correction (6 insertions, 2 deletions).
  - Their registry rows, front matter, dates, `Current use`, marks and counts are unchanged. I confirmed the counts: P-2026-05 one major, P-2026-07 three (selection, precision, conflict of interest), P-2026-16 five.
  - The corrected sentence changes no finding, quote, number, locator, interpretation or state of the P-2026-07 brief. The only other "pricing" hits in the repository are unrelated, so this stays under the checklist rule and Flow D is not triggered.
- **6. Records.** The implementation record, work record, `CHANGELOG.md` and `governance/memory.md` entries are accurate against the diff. The maintainer quote "Register before re-rating" matches the PR #209 record. Apart from findings 1 and 2, I found no inaccuracy.

## Sample of other uses

The only uses of each source are the three checklist items, which I checked in full. I also checked:
- the `REFERENCES.md` entries,
- the registry rows,
- the documentary README entries,
- the CHANGELOG and `governance/memory.md` lines.

## Commands run (worktree /tmp/rvvp)

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base db5548f --head HEAD`: fails with 1 issue (the one above).
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests OK. An `[Errno 2] ... missing.md` line in the output comes from a test and is not a failure.
- `python3 tools/hypothesis_register.py check`: register matches `research/hypotheses/`.
- RI `verify`: "Repository Intelligence context is fresh."
- `tools/claim_check.py` on the three briefs, with the results above.
- `git grep` for uses, and `git diff` for the delta.
- My scripts: `/tmp/rvx/scripts/totext.py`, run as `python3 -I`, plus inline Python for the Chinese exact-substring checks.

## Confirmation statement

This report does not confirm the head or the proposed `Verified / 2026-12-17` states, with `verification_id` `issue-208-2026-12-17-vendor-pages-review`, for D-2026-08, D-2026-09 or D-2026-10. D-2026-08 and D-2026-10 passed every check, so a repeat review that opens the served Tencent page and finds no problem could confirm all three on one head. If the page cannot be opened, the author could drop D-2026-09 from this PR's verification and leave it at `Reviewed brief` with a non-`Verified` integration state. That choice is the maintainer's.
