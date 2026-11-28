# Issue #145 R0 — Repeat Independent Search Review (Flow E, section 14)

Owner: [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145). Review date: 2026-11-28. Branch reviewed: `issue-145-r0-prior-art`. This record follows the first review, [`issue-145-2026-11-28-independent-search-review.md`](issue-145-2026-11-28-independent-search-review.md), and the correction pass logged in section 8 of the [`discovery report`](issue-145-2026-11-28-discovery-report.md).

## Independent review

- Primary agent or reviewer: Claude agent session (Opus 5.5), primary searcher for issue #145 R0 and author of the correction pass.
- Independent reviewer: Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not run the search, apply corrections or write the first review.
- Flow reviewed: Flow E (evidence discovery), complete corrected output: [`strategy`](issue-145-2026-11-28-strategy.md) (frozen), [`queries`](issue-145-2026-11-28-queries.json), [`candidates`](issue-145-2026-11-28-candidates.json) (C01–C60), [`candidates continuation`](issue-145-2026-11-28-candidates-continuation.json) (R01–R10), [`discovery report`](issue-145-2026-11-28-discovery-report.md).
- Materials independently checked: see section 1.
- Applicable rival selection, predictions/results and diagnostic conclusions checked: PR-1 to PR-4, sections 3 to 5 and wordings W1–W3; see section 6.
- Outcome: **Corrections required**
- Discrepancies found: five, listed in section 7. The material one is an omission. A dated pre-cutoff work on a channel the strategy names (the GitHub blog, 2025-07-14) states review as both a quality gate and a means of knowledge sharing, for AI-assisted development. The report says no such work exists before the cutoff, and its PR-1 paragraph rests on that. The others are smaller: the written E4 rule is not applied to two empirical candidates, the E4, E5 and "U" rules are not marked as written after the strategy was frozen, C14 is marked Included although it is not before the cutoff, and the two open holds have no named owner.
- Corrections completed: none by this reviewer. No reviewed file was edited. All 13 corrections from the first review were checked against the files and are applied (section 2).
- Human decision required: yes. The maintainer's AC-4 wording decision remains open. After the corrections in section 7 the output needs one more independent review; it can be limited to those five items.
- Review date: 2026-11-28

**Boundary of this review.** My checks used the general web index (US) and WebFetch page extracts. Quotations below are short phrases from extracts produced by a helper model and need a word-for-word check in Flow A. Ratings I give for newly found works are screening judgements on those extracts. I could not read the DORA 2025 report past p.51 either (section 5).

## 1. What was independently checked

- **Read in full:** the frozen strategy, section 14 of `evidence-discovery.md`, `independent-review.md`, the independent review record and Candidate Register templates, the first review record, and the corrected discovery report including its correction log.
- **Strategy freeze.** SHA-256 of the strategy file is `d6974dc1cf115d37d1f219d724a52c05fb2fa8544dfad9599c5f616f5589e5fc`, the value the report states. Unchanged.
- **Registers.** All 70 records were parsed. Ratings, dates and routing in the JSON files were compared mechanically with the report's coverage table: no mismatch in any of the 70 rows. Routing counts match the report (Accept 8 IDs and 7 objects, Hold 15, Context only 45, Reject 2). The counts of 18 post-cutoff and 5 undetermined-date records match. The 13 entities counted for E1+E2 match the register.
- **All E4 and E5 ratings and locators** for the 70 records were read against the written rules. C02, C03, C14, C23, C53, C54 and R01–R10 were read in full.
- **Originals re-opened (13 fetches):** R01, R02, R03, R05, R09, R10; the DORA 2025 PDF at two offsets and from a mirror; two pages bounding R01's date; C54's abstract page.
- **New omission searches:** 8 queries (4 extended), on E4 and E5 for AI-assisted delivery, with 7 further originals opened.

## 2. The 13 corrections, checked against the files

| # | Verdict | What the files show |
| --- | --- | --- |
| 1 | Applied | Continuation register holds R01–R10 with every register field. It lacks `deduplicated_records` on nine records, which is an optional field. Reviewer queries are logged as IRQ01–IRQ08. |
| 2 | Applied | `screened_beyond_stop_rule` entry rewritten and marked `moved_to_register: R09`. Its note calls the article title "the same sentence"; the R09 record states the opening sentence correctly. Cosmetic. |
| 3 | Applied | C02 has `publication_date` 2025-04-24, `pre_cutoff` true, the announcement as `date_established_by`, and a rewritten hold reason. Report sections 2 and 6 agree. |
| 4 | Applied | Section 3 starts E1, E2 and E1+E2 in 2023, names Faros as earliest located with company-level data, adds Bain 2024 and Zhang, and counts 13 entities. The count is right. The E5 row is affected by a new omission (section 4). |
| 5 | Applied | Section 4 has E4 No, the summary P, Y, P, N, P, Y, and the date and snapshot caveat. |
| 6 | Applied as far as possible | C03 `access_depth`, three locators and the diagnostic assessment state the p.51–52 limit. The table shows P/U, P/U, N/U. The VSM chapter is still unread, which the log discloses. |
| 7 | Applied | PR-3 paragraph cites R01, R02 and R10, and says Kersten does not name the Theory of Constraints. My fetch agrees: the phrase is absent from the transcript. |
| 8 | Applied | PR-2 and PR-4 paragraphs reworded as asked. |
| 9 | Applied | PR-1 paragraph has both additions. One of them is now contradicted by a new find (section 4). |
| 10 | Applied | W1 dates the statements from at least 2023. 66 recorded queries is 57 + 8 + 1 and is correct. The reviewer ran 24 searches, of which 8 are recorded; the report's header says so. |
| 11 | Applied | W2 uses "since at least 2023" and the narrower contribution sentence. |
| 12 | Applied | Accept-versus-Context rule A1–A4 written and applied; "8 candidate IDs, 7 objects"; C53 Included; E4 and E5 rules written. See section 5 for how consistently they are applied. |
| 13 | Applied | "Not read" is used for C08 (E2–E6), C10 and C42 in the JSON and "U" in the table; the binding cap and the blind spots are stated in the report and in `queries.json`. |

## 3. Sample of R01–R10 re-opened at the originals

| ID | Date check | Quote and rating check |
| --- | --- | --- |
| R01 Kersten | The page shows "Las Vegas 2023" and no day. A second source (an exhibitor's event page) gives the summit as 2023-10-03 to 2023-10-05. An IT Revolution write-up of Kersten's 2023 summit presentation is dated 2024-01-02. The transcript has no date words. Recorded date "2023 (day not established)" is accurate. | "only 8% of the end-to-end value delivery time", "So 10xing that won't help in these organizations", "stuck upstream and downstream of development teams", "not addressing the constraint" and "it's not enough to look at how much code was generated" all confirmed. Review is not mentioned. No hypotheses or disconfirming conditions. E1 Y, E2 Y, E4 N, E5 N confirmed. |
| R02 Böckeler | 2023-11-29 confirmed. | Heading "Pitfall: Creating bottlenecks by boosting individual parts", the 30% sentence, "the collaborative system as a whole", "Measure outcomes over outputs" and the technical-debt sentence confirmed. E5 No is defensible: the page has a pair-programming section that names knowledge exchange, and "shorter code review loops" appears only in an image caption. Review is not given a function. The locator should mention the pairing section. |
| R03 Bain 2024 | 2024-09-25 and five authors confirmed. | "save about 10% to 15% of total software engineering time", "about half their time writing and testing code", "fail to monetize even these gains" confirmed. "Bottleneck" is absent. All-Partial rating confirmed. |
| R05 IBS | "6 сен 2025 в 10:55" confirmed; not marked as a translation. | Both Russian quotes and the 91% sentence confirmed. Cites Faros, METR, Google and Atlassian, so "synthesis" is right. Review appears only as a bottleneck. Ratings confirmed. |
| R09 Logilica | 2025-12-09 confirmed. "Ralf Huuck, CEO" appears in an author block, as the register says. | Both quoted phrases confirmed. E5: see below. |
| R10 Bacchelli and Bird | ICSE 2013, 18–26 May 2013 confirmed. | Abstract confirms defects as main motivation plus knowledge transfer and team awareness. E5 Yes as general theory confirmed. |

**R09, E5 Partial against No.** The written rule gives Partial when review is treated as more than a capacity cost and the text states the quality or risk gate, "including human accountability for it". The original says "The merge button still requires a developer's approval because AI cannot make nuanced decisions" and "Preserve developer accountability for critical decisions". That states the gate function with accountability. It says nothing about understanding, knowledge or ownership. Under the written rule this is **Partial**, and the correction pass is right. The first review's No predates the rule. Partial is also the even-handed choice: the precursor and C49 get Partial on the same ground, so rating R09 No would have scored the project's own article more generously than a comparable outside one.

## 4. New omission searches

**E5. One clear omission and two smaller ones.**

- **GitHub Blog — Elle Shwer, "Code review in the age of AI: Why developers will always own the merge button", 2025-07-14** (https://github.blog/ai-and-ml/generative-ai/code-review-in-the-age-of-ai-why-developers-will-always-own-the-merge-button/). Metadata publication time 2025-07-14, no later update shown. Under the heading "What a code review is (still) for" it lists "Catches defects and security issues" and "Shares knowledge across the team and maintains consistency with your codebase's patterns and standards". It also says "PR threads are team classrooms" and "nothing ships until a person is willing to own it". On AI: "AI changes none of that; it only moves the bottlenecks." Screening ratings: E1 No, E2 Partial, E3 No, E4 No, **E5 Yes**, E6 No. This meets the written E5 Yes rule for AI-assisted development, almost six months before the cutoff. The GitHub blog is a channel named in the frozen strategy, and R09 cites this article as its reference 12. Conflicts: GitHub sells Copilot code review; the article promotes it.
- **Cihan et al., "Automated Code Review In Practice", arXiv 2412.18531, v1 2024-12-24.** An industrial study of an LLM-based review tool. The abstract calls review a practice "to improve software quality and transfer knowledge" and reports average pull request closure time rising "from five hours 52 minutes to eight hours 20 minutes". It concerns AI doing review of human-written changes, not review of AI-written code, and states no E1. It belongs in the register as context for E5 and as mixed evidence for E2.
- **Dorner et al., "Quo Vadis, Code Review?", arXiv 2508.06879, v1 2025-08-09.** The first review mentioned it but it was not registered. The v1 abstract names "emerging tensions concerning understanding, accountability, and trust in automation-mediated code review". That is at least E5 Partial under the written rule. The body is unread. It should be registered as Held.

Searched and found only after the cutoff: Swarmia (2026-05-22, four goals of review), DX, martinfowler.com, CIO.com, several 2026 arXiv papers. A New Stack article of 2025-06-11 states the gate function only and adds nothing to C24.

**E4. Nothing new.** No pre-cutoff work was found that decomposes the delivery-system thesis into separately testable hypotheses with stated weakening observations. The works located are post-cutoff (for example a 2026 mechanism simulation on arXiv) or are single empirical studies. "None located" for E4 Yes stands.

## 5. The new written rules across the 70 records

**Disclosure.** The Accept-versus-Context rule is marked in place as "not in the frozen strategy" and "written here at the correction stage, to state the rule the primary routing followed". That is an honest description of a rule fitted after the routing. The E4 rule, the E5 rule and the "U" legend carry no such sentence where they are stated; only the correction log (rows 12 and 13) shows they are new. They need the same sentence.

**Accept-versus-Context (A1–A4).** I applied the rule to all 32 Included records. I found no Included record routed to Context that meets A1–A4, apart from records the rule exempts as registered or owned elsewhere (C23 as P-2025-03, C53 under #111). I found no accepted record that fails all four. The rule is fitted to the existing routing, but it does not favour the project: it decides only which works go on to Flow A. I could not open issue #145 to check the must-screen list behind A4. Once the GitHub article is registered, A3 as written ("earliest located dated Yes for an element") would route it to Accept for Flow A; the correction pass should apply the rule or say why not.

**E4 rule.** The rule gives Partial to a work that "names a hypothesis or tests one statistically". C03 gets Partial on the second ground. Two Included empirical studies also test effects statistically, on the mechanism itself, and are rated No:

- C54 (He et al.): a difference-in-differences design and panel GMM estimation; my fetch of the abstract confirms both. Locator: "Not addressed in the inspected text."
- C23 (Xu et al.): the register's own diagnostic assessment reports estimated effects on review load, productivity and rework. Locator: "Not a decomposition."

C52 and C53 are controlled experiments and meet the same wording on a literal reading. Either these records are Partial, or the rule means something narrower than it says. The effect is small and runs in the project's favour: the "other partial statements" cell for E4 in section 3 lists two works where the rule as written gives at least four. No E4 Yes is affected, and the precursor's E4 No is right under either reading.

**E5 rule.** Yes and Partial ratings follow the rule in every record I read. The Partial-versus-No line is thin where a text advises review without describing it: C11 ("Review every line of generated code") is No, and C15 ("no longer able to review code with intent") is Partial. Both are defensible, and C15 is post-cutoff, so nothing in sections 3 to 5 turns on it. I did not re-open the No-rated originals to test the line further. No direction of bias was found.

**"U" for unread.** Applied to C08, C10 and C42, and as P/U and N/U for C03. Other records read in part ("first portion", "abstract page", "press release only") keep plain N with the limit stated in `access_depth`. That matches the stated rule. Note that C54 was read as an abstract page only, so its N cells are weaker than they look.

**C14.** `inclusion_result` is "Included" with `pre_cutoff` false. The strategy's inclusion criteria require publication before 2026-01-05, and the other 17 post-cutoff records are "Excluded". Routing (Context only) is right; the inclusion value is not.

## 6. Sections 3–5 and wordings W1–W3

- **Section 3** follows from the register except the E5 row. "None for AI-assisted development before the cutoff" is contradicted by the GitHub article of 2025-07-14. The row is also incomplete as a record of partials (Dorner et al.).
- **Section 4** follows from the record. The precursor's scores are applied on the same scale as outside works, and E5 Partial for the gate function alone now has an outside match in R09.
- **Section 5.** PR-2, PR-3 and PR-4 follow from the record. In the PR-1 paragraph, the sentence that the earliest located explicit AI-specific E5 statement is Osmani on 2026-01-05, "the cutoff day and the same day as the precursor", is no longer true. An explicit AI-specific statement is located in July 2025. The narrow form of PR-1 still holds: no located pre-cutoff work combines E1–E6, and none states E4. The contrary-evidence paragraph is fair and can add Cihan et al. as mixed evidence (review time rose with an AI review tool).
- **W1** follows from the record. The new finds do not combine the six elements. Its counts need updating after the correction.
- **W2** follows from the record and remains the strongest supported wording. It already declines to present the two functions of review as new, and the GitHub article is a further reason for that.
- **W3** follows from the record.
- **Overreach.** None found in the wordings, in either direction. The report infers no copying or influence and keeps "earliest located" bounded. The one statement that overreaches is the E5 "None" cell and the PR-1 sentence built on it, which give the project's E5 element a later prior-art date than the record supports.

**The two known open items do not block.** This is a bounded landscape task, and Flow E requires gaps to be visible and owned, not closed.

- **DORA 2025 VSM chapter.** I tried the publisher's PDF at a high offset and a mirror copy; both stop at p.51, and a direct download was refused by the proxy. The gap is disclosed in the register, the table (P/U) and section 6. Its only possible effect is to raise C03's E2 from Partial to Yes, which the same-object blog C04 already supplies, or to add an E5 partial. Neither changes sections 3 to 5. It can stay as a hold that must close before C03 enters Flow A.
- **R01's day.** The event is bounded to 2023-10-03 to 2023-10-05 by two third-party pages. Any day in that range is before R02 (2023-11-29) and before the cutoff, so no ordering in the report depends on it. It can stay as a hold for Flow A.

Neither hold names an owner beyond the file's header. Section 6 of the report should assign both to #145 (or to the Flow A registration of C03 and R01).

## 7. Numbered discrepancies and corrections

1. **Omitted E5 candidate (material).** Add the GitHub Blog article (Shwer, 2025-07-14) to the continuation register with full fields, after re-opening it. Correct the E5 row of section 3 and the PR-1 paragraph of section 5: an explicit AI-specific statement of both review functions is located before the cutoff, so C14 is not the earliest located and the "same day as the precursor" framing goes. Apply rule A3 to its routing. Register Cihan et al. (arXiv 2412.18531, v1 2024-12-24) as context for E5 and E2, and Dorner et al. (arXiv 2508.06879, v1 2025-08-09) as Held with E5 at least Partial. Update the record and query counts in the report header, the routing line and W1. Affected: continuation register, `queries.json`, report sections 2, 3, 5, 6 and 7.
2. **E4 rule not applied evenly.** Either rate C23 and C54 Partial (and decide C52 and C53 on the same ground), or reword the rule so that it says what was applied, for example that the statistical test must be of named hypotheses about the delivery-system thesis. Update the E4 partial cell in section 3 to match. Affected: `candidates.json`, report sections 1, 2 and 3.
3. **Rule disclosure.** State at the E4 rule, the E5 rule and the "U" legend that they were written at the correction stage and are not in the frozen strategy, as the Accept-versus-Context rule already does. Affected: report section 1.
4. **C14 inclusion value.** Change C14 from "Included" to "Excluded" (context only, not before the cutoff), or state the boundary-day exception in the record. Affected: `candidates.json`; Included and Excluded totals if cited.
5. **Owners for the two holds.** Name the owner for reading the DORA 2025 VSM chapter and for fixing R01's day. Affected: report section 6.

Not required, but worth doing in the same pass: mention the pair-programming section in R02's E5 locator; fix the "same sentence" wording in the `screened_beyond_stop_rule` note.

After these corrections the search and register go through independent review again. The primary searcher cannot confirm its own corrections. No candidate is accepted until that review returns Confirmed.
