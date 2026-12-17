# Issue #208 (vendor product pages D-2026-08 to D-2026-10): second independent review

- Reviewer model ID: claude-sonnet-5-5 (Sonnet 5.5). It is neither claude-opus-5-5 (intake author) nor claude-fable-5-2 (checklist sentence, records, corrections). It is the same model as the first reviewer, in a new session. I read no author notes.
- Review date: 2026-12-17.
- Reviewed head: fa57d34 (branch issue-208-vendor-pages, base main db5548f), clean read-only worktree /tmp/rvvp3. Scope: D-2026-09 and its P-2026-07 sentence, and the delta `506f7c8..fa57d34`.

## What I read in full
From line 1 to the last line, with no partial reads:
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `governance/independent-review.md`
- `governance/status-model.md`
- `governance/evidence-review.md`
- `governance/reviews/issue-208-2026-12-17-vendor-pages-review-1.md`
- `evidence/documentary/2026-tencent-cloud-codebuddy-page.md`
- `governance/reviews/issue-208-2026-12-17-vendor-pages-implementation.md`
- `governance/work-records/2026-12-17-issue-208-vendor-pages.toml`
- The whole delta `git diff 506f7c8 fa57d34`, outside the first-review report and the generated RI files: 3 briefs, the documentary README, the implementation record and the work record. The RI files and the first-review report I excluded as the task allowed.
- The `## Source strength` section of `evidence/primary/2026-du-llm-static-false-positives.md` (lines 174-225).

I did not re-read `AGENTS.md`, `DOCTRINE.md` or `GLOSSARY.md` in this session. The task's mandatory list did not include them.

## How I read the Tencent original
- It is a PDF print supplied by the maintainer, not by the author. I did not fetch the Tencent URL and did not use WebFetch.
- Checks on the file `/tmp/tcu/in/tencent.pdf`:

| Item | Brief and implementation record | `sha256sum` and `pdfinfo` |
| --- | --- | --- |
| SHA-256 | `4807925540…b2e7e` | `4807925540642d61aa1e1750980290080c23c7b1072f1103b6f8788b3afb2e7e` |
| Size | 5,041,810 bytes | 5,041,810 bytes |
| Pages | 7 | 7 |
| Created | 2026-12-17T12:33:40Z, Safari | Thu Dec 17 12:33:40 2026 UTC, Creator Safari |

- Every field matches. The footer of each page reads "17.12.2026, 1:33 PM", and the title in the PDF metadata equals the brief's page title.
- Extraction: `pdftotext -layout` into /tmp/rvy, then Unicode NFKC. The Kangxi radical U+2F74 for 立 is present, as the brief says. NFKC also turns full-width punctuation into ASCII. For exact search I removed all whitespace and all non-word characters from both the strings and the text. The script is /tmp/rvy/s/n2.py, run with `python3 -I`. I also read pages 1 and 2 as images.
- **Link targets are not readable.** The PDF has no `/URI` entries and no Link annotations (0 and 0). `pdftohtml -xml` gives no hrefs. Safari's print dropped them.
- **The print does not show everything on the live page.** Three kinds of item are missing from the text layer or the image:
  - The promotion card is clipped by the page's own ellipsis. The text layer reads "限时 · 双…", "活动期间新购/续费/扩容，按账号数与订阅时…", then "赠送等量积分". "订阅时长" does not appear.
  - The meta description is not in a print.
  - The header menu "定价" is not in the print: "定价" occurs once, inside "产品定价". The "免费活动" and "限时钜惠" tags are there.

## What the maintainer's PDF confirms (D-2026-09)
Every item below was found by exact substring on the NFKC, whitespace- and punctuation-stripped text. I also saw page 1 as an image.
- **Header block.** "Tencent CodeBuddy（简称 CodeBuddy），提供 Craft 开发智能体、AI 对话、代码补全、单元测试、智能评审…知识库、工程理解、MCP Server". "智能评审" and "代码补全" are both present.
- **Buttons.** "立即选购", "立即下载" and "企业版登录".
- **Promotion card.** "活动期间新购/续费/扩" and "容…" are present, so 新购/续费/扩容 reads in full. "赠送等量积分" is present. The action label "产品定价" is present once, as the card's action label, under the card whose tag is "限时钜惠".
- **Product forms.** "产品形态" lists CodeBuddy IDE, CodeBuddy 插件 and CodeBuddy Code（CLI）.
- **Features.** "产品特性" has "腾讯混元模型" and "基于腾讯混元代码模型…腾讯内部超过50%的研发都在使用的代码助手". The string is split across columns in the layout text and reads whole in the image.
- **No price.** There is no ¥, ￥, 元/, 价格, 套餐 or 计费 anywhere in the 7 pages. The only "元" hits are in "单元". The page shows no prices.

**The corrected P-2026-07 sentence is accurate to the print.** The sentence is: "with a purchase button and a promotion for new purchases, renewals and expansions; the page shows no prices". The rest of the item also holds: it sells CodeBuddy, with code completion and code review among the listed capabilities. "LLM-based" rests on "混元代码模型" in the body. The brief and the item both flag it as a translation judgment.

## Commands and tools run
- `sha256sum`, `pdfinfo`, `pdftotext -layout`, `pdftotext` (plain), `pdftoppm -r 80` on pages 1-2, `pdfimages -list`.
- `python3 -I` for my own scripts and a binary scan for `/URI` and Link annotations.
- `python3 tools/claim_check.py evidence/documentary/2026-tencent-cloud-codebuddy-page.md --source /tmp/rvy/src.txt` (E7). `src.txt` is the NFKC layout text, SHA-256 `a91465af3b832ee3f5293012e3198b5cea62541ba6fcf3830d50cf5cfa0f9d7b`.
  - Quotes: 0 found, 2 not found, 0 not checked.
  - Numbers: 1 found ("50"), 2 not found ("12" and "17", the read date, checked by hand).
  - The 1st quote, the header block, is not found only because the PDF wraps Chinese text across lines. By hand it is found, as shown above.
  - The 2nd quote, "限时 · 双倍 Credits", is genuinely not found in the PDF, where it reads "限时 · 双…".
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base db5548f --head HEAD`: exactly 1 issue, "Verified transition introduced for D-2026-08, D-2026-09, D-2026-10 requires work record independent_review = "Confirmed"". This is the expected failure, and I found no other.
- I did not rerun the unit tests, `hypothesis_register.py check` or RI `verify`: the delta touches none of the files they cover, apart from the regenerated RI files, which I did not re-verify. Local `main` is an ancestor of HEAD. I did not check `origin/main`.

## Delta check
- **Finding 1 of the first review (hash identifies one fetch)** is applied accurately in all three briefs. Wording versus the first review:
  - The Anthropic and Red Hat sentences say "same size, different SHA-256; the visible text did not differ across the fetches compared". That matches the first review.
  - The Tencent sentence is consistent with the record's t4.html comparison.
- **Finding 3 (智能评审 as a translation judgment)** is applied with the exact fix text (Tencent brief lines 124-126).
- **Finding 4 ("定价" navigation link)** is added to the documented content with the suggested wording. I cannot confirm it in the PDF (see finding 1 below).
- **Finding 5 (README)** is applied exactly: "(D-2026-08 also: that it sells model access through its API)".
- **The "First independent review" section** of the implementation record matches the first-review report: outcome, ten attempts, findings 1, 3, 4 and 5 applied, finding 2 needing no change. The maintainer's choice and the PDF hash, size, pages and date match what I measured.
- **Work record comments** are accurate against the report. I have not checked these three statements, which depend on the author's own logs and the maintainer's decision card:
  - the "content-length: 73169" header;
  - the caller's three later requests;
  - the quoted decision-card choice "I will upload the page".
- **No changed mark or count.**
- **States.** The three briefs still carry `Reviewed brief`, `Verified`, `2026-12-17`, `verification_id = "issue-208-2026-12-17-vendor-pages-review"`, `independent_review = "Confirmed"` and the proposal wording. The registry rows agree: Verified, 2026-12-17, `Can support` no wider than the briefs.
- The work record's `independent_review = "Unresolved disagreement"` is not a finding.

## Findings

1. **MATERIAL.** `evidence/documentary/2026-tencent-cloud-codebuddy-page.md`, lines 63-78 and 83-85, plus line 48. The brief gives the following as verbatim page content, but they are not visible in the independent original, the maintainer's print:
   - the quote "限时 · 双倍 Credits" (line 71), and the gloss "by number of accounts and subscription length", i.e. "订阅时长" (lines 72-74);
   - the purchase-site link `buy.cloud.tencent.com/aipay?operation_type=new_buy` (lines 68-70) and the card link `cloud.tencent.com/product/workbuddy-enterprise` (lines 75-76);
   - the meta description quote (lines 83-85);
   - the new sentence "The site-wide navigation menu has a "定价" (*pricing*) link" (lines 77-78);
   - line 48, "The quoted text is in the served HTML and its meta description".

   Why this matters: the first review checked these items only against the author-team's saved copy, which it said was corroboration, not an independent original. The print I was given does not contain them. A quote that is not on the page as I read it is material under the task's definition. The checklist sentence for P-2026-07 does not depend on any of them, so this does not affect the P-2026-07 text.

   Exact fix: in the D-2026-09 brief, state in *Citation, version and access* and beside each item that these five items were read in the served HTML of the 12:13:07Z fetch only, and were not visible in the maintainer's PDF, in which the card text is clipped by ellipses and the links, meta description and header menu are not shown. Alternatively, delete the items. Do not leave them as "verbatim checks" for an independent original. The repeat review then confirms the labelled limit, or confirms their removal. Keep "新购/续费/扩容" and "产品定价" as they are: both are in the print.

2. **Non-material.** `evidence/documentary/2026-tencent-cloud-codebuddy-page.md`, lines 75-76 and 103-104. "The card's link goes to another product page" and the "purchase button" both rest on link targets that the print does not carry. The checklist sentence uses only the label "立即选购" and "产品定价" as a label, and both are present. If finding 1 is fixed as labelled, the fix covers this too.

3. **Non-material, no fix needed.** E7: the tool's "quote not found" for the header block is a line-wrapping artefact of the PDF. I checked it by hand and it is found.

## Judgment on the maintainer's PDF
It is enough to confirm what the sentence and the registry row rely on: the sale facts, the no-price statement, the capabilities and the model reference. It is not enough to confirm items 1-5 in finding 1. Under `governance/independent-review.md` ("an original that cannot be opened stays unresolved; it is not validated") and `governance/evidence-review.md` (the brief's verbatim quotes must be checkable against the original), those items stay unconfirmed until they are labelled or removed.

D-2026-08 and D-2026-10: not reopened. I relied on the first review. The delta touches only one added sentence in each brief, which I checked as above.

## Outcome: Corrections required
This follows from `governance/independent-review.md`, "Corrections required — specific defects or omissions found": the Tencent brief states as verbatim page content several items that the independent original does not show, and the fix is specified and bounded. This is the first `Corrections required` on this change. After the fix, the repeat review needs only to check the edited Tencent lines against the print.

This report does not confirm the head fa57d34 or the proposed `Verified / 2026-12-17` state of D-2026-08, D-2026-09 or D-2026-10 with `verification_id` `issue-208-2026-12-17-vendor-pages-review`. If the Tencent lines are corrected as above, I see no other obstacle for D-2026-09. D-2026-08 and D-2026-10 stand as confirmed by the first review, subject to a repeat review on the new head.

Limit: I could not check whether `origin/main` has moved, and I have not checked conditions 3 and 4 of the same-PR rule (the record-only commit and the merge commit), which remain with the caller.
