# Issue #208 (vendor product pages D-2026-08 to D-2026-10): third independent review

- Reviewer model ID: claude-sonnet-5-5 (Sonnet 5.5). It is neither claude-opus-5-5 (intake author) nor claude-fable-5-2 (checklist sentence, records, corrections). It is the same model as the first and second reviewers, in a new session. I read no author notes.
- Review date: 2026-12-17.
- Reviewed head: 462e5ee (branch issue-208-vendor-pages, base main db5548f), detached worktree /tmp/rvvp4, read-only. Scope: the delta `git diff fa57d34 462e5ee`, outside the second-review report and the generated `governance/repository-intelligence/` files. The delta is four files: the D-2026-09 brief, the implementation record, the work record and the second-review report (which I read in full as a mandatory item).

## What I read in full (first line to last, no partial reads)
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `governance/independent-review.md`
- `governance/status-model.md`
- `governance/evidence-review.md`
- `governance/reviews/issue-208-2026-12-17-vendor-pages-review-1.md`
- `governance/reviews/issue-208-2026-12-17-vendor-pages-review-2.md`
- `evidence/documentary/2026-tencent-cloud-codebuddy-page.md`
- `governance/reviews/issue-208-2026-12-17-vendor-pages-implementation.md`
- `governance/work-records/2026-12-17-issue-208-vendor-pages.toml`
- The whole delta in (a), as `git diff` output.

I did not re-read `AGENTS.md`, `DOCTRINE.md` or `GLOSSARY.md`: this task's list did not name them. I also read the P-2026-07 conflict-of-interest sentence (`evidence/primary/2026-du-llm-static-false-positives.md`, lines 200-212) and the three registry rows in `evidence/SOURCES.md`. I read the front matter of the D-2026-08 and D-2026-10 briefs.

## How I read the PDF
- `/tmp/tcu/in/tencent.pdf`: `sha256sum` gives `4807925540642d61aa1e1750980290080c23c7b1072f1103b6f8788b3afb2e7e`, which matches. `pdfinfo` gives 7 pages, 5,041,810 bytes, created 2026-12-17 12:33:40 UTC by Safari, and the title equals the brief's page title.
- Extraction: `pdftotext -layout` and plain `pdftotext` into /tmp/rvz/out, then Unicode NFKC. For exact-substring search I stripped whitespace and all non-word characters from both the strings and the text. Scripts are /tmp/rvz/chk.py, c2.py and c3.py, run as `python3 -I`. I read page 2 as an image (110 dpi) and page 1 at 90 dpi, and did not execute anything from the PDF.
- I did not fetch the Tencent URL and did not use WebFetch.

## Commands run (worktree /tmp/rvvp4)
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base db5548f --head HEAD`: exactly one failure, "Verified transition introduced for D-2026-08, D-2026-09, D-2026-10 requires work record independent_review = "Confirmed"". That is the expected failure; I found no other.
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "Repository Intelligence context is fresh."
- `git diff fa57d34 HEAD --name-only` outside the RI files: the four files named above only. The D-2026-08 and D-2026-10 briefs, the three primary briefs and `evidence/SOURCES.md` are not in the delta (`git diff fa57d34 HEAD -- evidence/SOURCES.md` is empty).
- E7: `python3 tools/claim_check.py evidence/documentary/2026-tencent-cloud-codebuddy-page.md --source /tmp/rvz/out/src.txt`. `src.txt` is the NFKC layout text, SHA-256 `a91465af3b832ee3f5293012e3198b5cea62541ba6fcf3830d50cf5cfa0f9d7b`, the same as the second review's.
  - Quotes: 0 found, 2 not found. Numbers: 1 found, 2 not found.
  - The header block (brief line 71) is not found only because the PDF wraps the Chinese text. By hand it is found, in the plain `pdftotext` output.
  - "限时 · 双倍 Credits" (line 80) is genuinely not in the PDF, which reads "限时 · 双…". It is labelled "HTML fetch only" at this head.
  - "12" and "17" are the read date 2026-12-17.
- I did not rerun the unit tests or `hypothesis_register.py check`. The delta touches no code, register or test file.

## Checks

### 1. Second-review finding 1: the five items are labelled and the brief is accurate
Each item is labelled at this head:
- **"限时 · 双倍 Credits":** lines 80-81, "HTML fetch only: the PDF shows the title clipped as '限时 · 双…'". Correct: the PDF text layer reads "限时 · 双…".
- **"订阅时长":** lines 84-85, "HTML fetch only … which the PDF clips". Correct: the NFKC text contains "按账号数与订阅时…" and no "订阅时长". The labelling is exact, and "活动期间新购/续费/扩容" and "赠送等量积分" are marked "in both copies". All three are found in the PDF text, wrapped across lines.
- **The two link targets:** lines 76-78 (`buy.cloud.tencent.com/…`) and 87-89 (`workbuddy-enterprise`), each marked "HTML fetch only: the link target". Correct: neither string appears in the PDF, which has no link annotations.
- **The meta description:** line 96, "HTML fetch only; a print does not carry it". Correct: "基于混元代码大模型" is not in the PDF.
- **The site-wide "定价" menu link:** lines 90-91, "HTML fetch only; the PDF does not show the menu". Correct: "定价" occurs once, inside "产品定价".
- **Audit bullet (lines 204-209):** "in the HTML fetch the card links to a different product page (the link target is not visible in the maintainer's PDF)". Accurate.
- **Everything marked "in both copies", and every unlabelled quote in *Documented content*, is visible in the PDF.** I confirmed each by exact substring on the normalised text, and page 2 by image:
  - the header block, including 代码补全, 智能评审, 知识库, 工程理解 and MCP Server;
  - "立即选购", "立即下载" and "企业版登录";
  - "产品定价", whose only occurrence is as the card's action label, next to the tag "限时钜惠";
  - "产品形态" with CodeBuddy IDE, CodeBuddy 插件 and CodeBuddy Code（CLI）;
  - "腾讯混元模型" and "基于腾讯混元代码模型";
  - "腾讯内部超过50%的研发都在使用的代码助手", which reads whole in the image and is split across the layout columns;
  - no price: zero hits for ¥, ￥, 元/, 价格, 套餐 and 计费.
- ***Citation, version and access* (lines 47-60)** says accurately what each copy reaches. It states that the PDF shows no link targets, meta description or header menu, that the card title and second line are cut by ellipses (confirmed), and that five items are "HTML fetch only". It also says "No independent reviewer has opened that HTML original." That is true: the first review used the author-team's saved copy, which it called corroboration only, and the second and this review used the PDF.
- Nothing labelled "both copies" is untrue, and nothing in the PDF contradicts the brief.

### 2. Reliance of the use on "HTML fetch only" items
- The "sells" fact and the registry `Can support` "offers and sells (purchase button, promotion for new purchases, renewals and expansions)" rest on the visible label "立即选购" and the visible text "活动期间新购/续费/扩容". They need no link target. The statements "no prices" and "code completion and review among listed capabilities" are also visible in the PDF.
- The P-2026-07 sentence uses only visible items, plus the "LLM-based" judgment (see finding 1).
- None of the five labelled items is relied on by the registry row, *Repository interpretation* or the P-2026-07 sentence. The one partial overlap is the word "large" (finding 1).

### 3. Records
- The implementation record's "Second independent review" section matches the second-review report: head, model, PDF only and no fetch, outcome `Corrections required` (the first), the five items, the fix applied as the first option, finding 2 covered by the labels and the audit bullet, and finding 3 needing no change.
- The work record comments are accurate: head fa57d34, "Corrections required", the five items, and "that fix is not yet reviewed". Its `independent_review` value is set after this review and is not a finding.

### 4. States
- All three briefs carry `Reviewed brief / Verified / 2026-12-17`, `verification_id = "issue-208-2026-12-17-vendor-pages-review"`, front-matter `independent_review = "Confirmed"` and the proposal wording. The registry rows agree (Verified, 2026-12-17).
- The delta changed nothing in D-2026-08, D-2026-10 or the three primary briefs.
- The evidence-state check passes.

## Findings
All are non-material. None is a fact or quote presented as checked against the independent original that the PDF does not show, and none is a use that relies on an unconfirmed item.

1. **Non-material. The "large model" wording rests partly on the HTML-only meta description.**
   - Location: `evidence/documentary/2026-tencent-cloud-codebuddy-page.md`, lines 65-66 ("built on a large model"), lines 115-116 ("its own large code model"), and lines 56-57 ("The one fact this source is used for does not rely on any of the five"). The same wording is in the registry `Can support`.
   - Problem: in the PDF the body says "基于腾讯混元代码模型" (Hunyuan code model). The only "大模型" in the PDF is the unrelated top-menu entry "大模型". The meta description "混元代码大模型" is HTML only. So "large" and "LLM-based" rest on the body wording plus a translation judgment, and on the meta description. The statement at lines 56-57 is therefore slightly too absolute. Line 140 flags only the judgment.
   - Exact fix (optional): at line 140, after the translation-judgment sentence, add "In the maintainer's PDF the page says only "腾讯混元代码模型" (Hunyuan code model); "大模型" occurs there only as a site-menu entry, so "large" and "LLM-based" rest on the HTML-only meta description and on this judgment." At lines 56-57, replace "does not rely on any of the five" with "does not rely on any of the five except for the word "large" (see Limitations)".
   - I do not treat it as material: the second review already judged "LLM-based" to rest on the body's "混元代码模型", and the brief and the P-2026-07 item already flag it as a translation judgment.

2. **Non-material. The canonical-link and no-date statements are HTML-only and not labelled.**
   - Location: brief lines 39-42, "canonical link in the page is the same URL" and "no publication or modification date in the HTML".
   - Problem: the PDF shows the URL in its footer and no date, but it cannot show the canonical link or the absence of a date field.
   - Exact fix (optional): add "(HTML fetch only)" after each, in the same way as for the five items.

3. **Non-material. Stale "no independent review yet" wording.**
   - Location: brief lines 27-28 and 226-233 ("No independent review has taken place yet", "to be arranged", "Review date: — (pending)"), and implementation record line 196.
   - Problem: two earlier reviews exist. The wording is the proposal pattern the first review found in the merged D-2025-11 brief, and `governance/status-model.md` says the head carries a proposal. The record-only commit cannot edit the brief.
   - Fix: none required. Optionally, once the review record exists, a later PR could update the wording.

4. **Non-material. Pre-review trace row in the implementation record.**
   - Location: `governance/reviews/issue-208-2026-12-17-vendor-pages-implementation.md`, line 155 (claim T208V-2), "立即选购 … to the purchase site" and "linking to another product page".
   - Problem: it is not labelled "HTML fetch only". The record's later sections (lines 284-300) state the limits, and the row is the author's pre-review trace.
   - Fix: none required.

5. **Non-material. Work record comment on the first review.**
   - Location: `governance/work-records/2026-12-17-issue-208-vendor-pages.toml`, lines 9-10, "Its non-material fixes are applied and not yet reviewed".
   - Problem: the second review's delta check reviewed them. This stays accurate if read as dated at the first review, and it is not misleading.
   - Fix: none required.

Any wording fix for findings 1 or 2 would change the head. Under `governance/status-model.md`, condition 2, that would require a repeat review, so I recommend recording these as accepted limits and not editing.

## Limits
- **Items no independent reviewer has opened.** The five items of D-2026-09 have not been opened in any independent original: the card title "限时 · 双倍 Credits" and the words "订阅时长", the two link targets, the meta description, and the site-wide "定价" menu link. They are labelled "(HTML fetch only)" in the brief. Also unopened by an independent reviewer: the HTML canonical link and the HTML absence of a date field (finding 2), and the word "large" and "LLM-based" beyond the body text "混元代码模型" (finding 1). These were checked only on the author's fetch and the author-team's saved copy. None is relied on by the registry row or the P-2026-07 sentence, apart from the partial reliance in finding 1.
- The PDF is a print of the maintainer's browser, 36 minutes after the author's fetch. It is not byte-identical to the served HTML.
- Conditions 3 and 4 of the same-PR rule remain with the caller. I could not check whether `origin/main` has moved since db5548f. The record-only commit must contain only the review record, the work-record value and regenerated RI, checked with `git diff --name-only <462e5ee> HEAD`. The merge must be a merge commit.
- For D-2026-08 and D-2026-10 I did not reopen the pages. I rely on the first review (head 506f7c8) and checked that the delta since then touches neither brief.

## Outcome: Confirmed
This follows from `governance/independent-review.md`, "`Confirmed` — no material discrepancy found": the second review's one material finding is fixed as specified, the remaining findings are non-material, and the validator, evidence-state check and RI pass.

This report confirms this exact head, 462e5ee, and the proposed `Verified / 2026-12-17` state of D-2026-08, D-2026-09 and D-2026-10, with verification_id `issue-208-2026-12-17-vendor-pages-review`. It relies on the first review for D-2026-08 and D-2026-10, and on the second review and this one for D-2026-09, with the limits above. It does not confirm any later head, and it does not confirm conditions 3 and 4 of the same-PR rule.
