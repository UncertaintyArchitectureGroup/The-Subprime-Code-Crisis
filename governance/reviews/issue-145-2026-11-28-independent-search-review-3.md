# Issue #145 R0 — Third Independent Search Review (Flow E, section 14), limited to correction round 2

Owner: [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145). Review date: 2026-11-28. Branch reviewed: `issue-145-r0-prior-art`. This record follows the first review, [`issue-145-2026-11-28-independent-search-review.md`](issue-145-2026-11-28-independent-search-review.md), the repeat review, [`issue-145-2026-11-28-independent-search-rereview.md`](issue-145-2026-11-28-independent-search-rereview.md), and correction round 2 logged in section 8 of the [`discovery report`](issue-145-2026-11-28-discovery-report.md).

## Independent review

- Primary agent or reviewer: Claude agent session (Opus 5.5), primary searcher for issue #145 R0 and author of both correction rounds.
- Independent reviewer: Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not run the search, apply corrections or write earlier reviews.
- Flow reviewed: Flow E (evidence discovery), correction round 2 only: [`discovery report`](issue-145-2026-11-28-discovery-report.md), [`candidates`](issue-145-2026-11-28-candidates.json) (C01–C60), [`candidates continuation`](issue-145-2026-11-28-candidates-continuation.json) (R01–R13), [`queries`](issue-145-2026-11-28-queries.json). The [`strategy`](issue-145-2026-11-28-strategy.md) is frozen and was read, not reviewed again.
- Materials independently checked: see section 1.
- Applicable rival selection, predictions/results and diagnostic conclusions checked: PR-1 to PR-4, report sections 3 and 5 and wordings W1–W3, as changed by round 2; see section 5.
- Outcome: **Corrections required**
- Discrepancies found: three, listed in section 6. The one that decides the outcome is that the narrowed E4 rule is not applied evenly. Two pre-cutoff studies, C52 (Paradis et al.) and C53 (Borg et al.), state and test their own labelled hypotheses in the body, and are rated No on the strength of their abstracts. The report says they state none. The other two are smaller: R12 is accepted for Flow A with funding and conflicts not assessed, and R13's sample figures do not match the v1 text it is rated on.
- Corrections completed: none by this reviewer. No reviewed file was edited. Of the repeat review's five discrepancies, four are resolved in the files and one (the E4 rule) is resolved in part (section 2).
- Human decision required: yes. The maintainer's AC-4 wording decision remains open. After the corrections in section 6 the output needs one more independent review, which can be limited to those three items.
- Review date: 2026-11-28

**Boundary of this review.** Originals were opened with WebFetch, whose extracts are produced by a helper model that returns short quotations only. Direct downloads from arXiv were refused by the proxy (HTTP 403), so no PDF was read as raw text. Quotations below need a word-for-word check in Flow A. I ran no new omission searches: the scope set for this review is round 2. I did not open issue #145, so the must-screen list behind rule A4 was not checked.

## 1. What was independently checked

- **Read in full:** `evidence-discovery.md` section 14 (and sections 1–13), `independent-review.md`, the independent review record and Candidate Register templates, the frozen strategy, the repeat review record, and the discovery report including both correction logs.
- **Strategy freeze.** SHA-256 of the strategy file is `d6974dc1cf115d37d1f219d724a52c05fb2fa8544dfad9599c5f616f5589e5fc`, the value the report states. Unchanged.
- **Registers, mechanically.** All 73 records were parsed. Every E1–E6 rating, date, pre-cutoff flag and routing in the JSON files was compared with the report's coverage table: no mismatch in any of the 73 rows. Routing counts match the report (Accept 10 IDs and 9 objects, Hold 15, Context only 46, Reject 2). No record that is not pre-cutoff is marked Included.
- **All 73 E4 ratings and locators** were read against the narrowed rule. All E5 ratings other than No were read against the E5 rule. The routing of all 34 Included records was read against A1–A4.
- **Originals opened (16 fetches):** R11; R12 (abstract pages for v1 and current, v1 PDF); R13 (abstract pages for v1 and current, v1 PDF twice); C23 (v1 and v3 PDFs); C52 (abstract page, v3 PDF); C53 (abstract page, v1 PDF and current PDF); C54 (v2 PDF); C05 (landing page).

## 2. The five discrepancies of the repeat review, checked against the files

| # | Verdict | What the files show |
| --- | --- | --- |
| 1 Omitted E5 candidates | Resolved | The continuation register holds R11, R12 and R13 with every register field. The section 3 E5 row and the section 5 PR-1 paragraph no longer name C14 as earliest located and no longer use the "same day as the precursor" framing. C14's `hypothesis_comparison` is corrected. Header, routing line and W1 give 73 candidates and 69 recorded queries; 57 + 8 + 1 + 3 = 69 is correct. `queries.json` has CQ02–CQ04, CF03 and a note that the repeat reviewer's 8 searches are not counted. |
| 2 E4 rule | Resolved in part | The rule is narrowed and reworded, and section 3 lists the works affected. The narrowed rule is not applied evenly; see section 4. |
| 3 Rule disclosure | Resolved | The E4 rule, the E5 rule and the U and X/U legend each say in place that they were not in the frozen strategy and were written at the correction stage. The E4 rule also says it was narrowed in round 2. |
| 4 C14 inclusion value | Resolved | C14 `inclusion_result` is "Excluded", with a dated reason. All 18 post-cutoff records are now Excluded. Routing stays Context only. |
| 5 Owners for the holds | Resolved | Section 6 assigns both the DORA 2025 VSM chapter and R01's talk day to the phase 1 Flow A intake under plan #143, and says neither changes sections 3 to 5. As instructed, these two holds do not block. |

The two optional items are also done: R02's E5 locator mentions the pair-programming section, and the `screened_beyond_stop_rule` note no longer calls the title "the same sentence".

## 3. R11, R12 and R13 at the originals

| ID | Date check | Quote and rating check |
| --- | --- | --- |
| R11 Shwer, GitHub Blog | Displayed date July 14, 2025; metadata modified 2025-07-14T16:38:05+00:00. Confirmed. Author Elle Shwer, Senior Product Manager, confirmed. | Under "What a code review is (still) for" the list has four items; the register quotes two of them correctly ("Catches defects and security issues"; "Shares knowledge across the team and maintains consistency with your codebase's patterns and standards"). "PR threads are team classrooms.", "nothing ships until a person is willing to own it", "AI changes none of that; it only moves the bottlenecks." and "by roughly a third" confirmed. No delivery-value claim, no hypothesis, no economics. Ratings N, P, N, N, Y, N confirmed. |
| R12 Cihan et al. | v1 Tue, 24 Dec 2024, 16:24:45 UTC; v2 28 Dec 2024. Comments field names ICSE 2025, SEIP track. Confirmed. | First abstract sentence and the closure-time phrase confirmed. In the v1 PDF: "knowledge sharing, learning, defect identification, and code improvement", the workload sentence, the t-test with p < 0.001, the "From a business standpoint" sentence, the $0.48 figure, 238 practitioners, three projects analysed and 4,335 pull requests all confirmed. No hypothesis is stated. Ratings N, P, N, N, Y, P confirmed. Three points in the record need correcting; see below. |
| R13 Dorner et al. | The v1 abstract page shows "v1 2025-08-09". Confirmed. Current version v6, 2026-06-12, with DOI 10.1145/3816483.3816556. Confirmed. | All five quoted phrases confirmed in the v1 PDF, in the sections the register names. The v1 text also says review is "about reinforcing accountability, ownership, and responsibility". No hypothesis is stated. Ratings N, P, N, N, Y, N confirmed. The sample figures do not match; see below. |

**R12, three points.**

- The E4 locator says "Two research questions (RQ1, RQ2)". The extract of the v1 PDF lists four, RQ1 to RQ4. The rating is unaffected.
- The record and the report say the study concerns "AI reviewing human-written changes, not review of AI-written code". The extract found no statement in the paper on whether the reviewed code was written by people or with AI. The claim is the searcher's inference and should be worded as one.
- Funding is "Not checked" and conflicts are "Not established", and the research entity is "Bilkent University and an industrial partner (to verify)". Section 14 requires these to be assessed for accepted candidates, and the v1 PDF was read. The extract shows affiliations of Bilkent University and Beko, no funding or acknowledgement statement, and co-authors employed by the company where the tool was deployed.

**R13, sample figures.** The record is rated on v1 and gives "100 developers at five companies" in the diagnostic assessment and external validity. The abstract shown on the v1 abstract page says "100 developers across five software-driven companies". The v1 PDF body says "92 professional software developers from four large software-driven companies" and names SAP, Ericsson, an anonymous bank and JetBrains. The two sources for the same version disagree. The record should give the figure from the text it rates and note the difference. The v1 PDF also carries a funding statement (KKS Foundation, SERT project) and shows co-authors at Ericsson, JetBrains Research and SAP; the record has "Not checked" and "may be industry-affiliated". R13 is not an accepted candidate, so this does not block on its own.

**The two routings that differ from the repeat review's suggestions.**

- **R12, Accept for Flow A.** A1 fails (E1 No, E2 Partial). A2 fails. A4 does not apply. A3 as written is met: R12 is the earliest located dated Yes for E5 among Included records, and it is named first in the E5 cell of section 3. The inclusion criteria are met at screening level (AI-assisted development, E2 Partial). **Accept follows from the written rule.** The repeat review's "context only" was a suggestion made without applying A3. The record states plainly that R12's E5 statement is background on review's purpose, and leaves the weight to Flow A. The routing does not favour the project: it sends an earlier E5 statement forward. The `relevance` value "Contextual" sits oddly beside Accept, but it is accurate.
- **R13, Context only.** A1 and A2 fail (E1 No, E2 Partial). A3 fails: R12 and R11 are both earlier for E5. A4 does not apply. Hold is defined for a candidate whose date, attribution or access is not established; the v1 date is established and the v1 body was read. **Context only follows from the written rule.** The repeat review proposed Hold only because the body was then unread.
- **R11, Accept under A3.** R11 is not the earliest E5 Yes; R12 is. The report accepts it as "the earliest located that applies both functions to AI-assisted development", a qualified entry in the E5 cell of section 3. R02 is accepted the same way while the earlier R01 is held, so the reading is applied consistently, and the repeat review asked for it. Rule A3 would be clearer if it said that it covers each earliest-located entry named in the "Yes" column of section 3 with its stated qualifier. This is a wording suggestion, not a required correction.

I found no Included record among the 34 that meets A1–A4 and is routed to Context, apart from C23 and C53, which the rule exempts as registered or owned elsewhere. I found no accepted record that fails all four.

## 4. The narrowed E4 rule

**Disclosure.** Adequate. Section 1 states the rule in place as written at the correction stage and narrowed in round 2. Section 8 says the narrowing "runs slightly in the project's favour (fewer E4 partials)". Section 3 keeps the works affected visible.

**The choice to narrow.** Reasonable. The round-1 wording could not be applied evenly, as the log says: it would have made C05, the rule's own example of No, Partial. "Does the work itself state a hypothesis" can be checked in the text.

**Application across the 73 records. Not even.** The rule turns on whether "the work itself states a hypothesis, in its own words". For C03, the round-2 pass searched the body of the PDF and found hypotheses on p.38 and p.45, which keeps C03 at Partial. For the empirical studies rated No, the pass checked abstracts (C23, C53, C54) or relied on the abstract already read (C52). Abstracts rarely carry hypotheses. I opened the bodies:

| ID | Register | What the body shows | Rating under the narrowed rule |
| --- | --- | --- | --- |
| C52 Paradis et al., v3 2024-11-11 | No: "no hypothesis recorded in the abstract read" | The paper states five labelled hypotheses, for example "H1: Participants randomly assigned to the AI condition will spend less time on task", and reports each as supported, partially supported or rejected ("Hypothesis 4 and 5: Rejected"). | **Partial** |
| C53 Borg et al., v1 2025-07-01 | No: "no labelled hypothesis in the abstract … or the first portion read" | The v1 PDF, stamped "arXiv:2507.00788v1 [cs.SE] 1 Jul 2025", says "we hypothesize that the use of AI assistants will have a positive impact", defines "four null hypotheses (H01–H04)" (H01: "There is no difference in completion time.") and describes a preregistered study with a registered report. | **Partial** |
| C23 Xu et al., v1 | No | v1 has one expectation about usage ("we expect increased contributor engagement and more frequent usage of Copilot"). v3, which is post-cutoff, adds "we expect that GenAI may lead to a greater accumulation of technical debt". No labelled hypothesis in either. | No is defensible for v1. The v3 sentence is borderline and should be noted in the locator. |
| C54 He et al., v2 | No, "Body not read" | One research question ("RQ: How does the adoption of LLM agent assistants impact project-level development velocity and software quality?") and no hypothesis. | No confirmed. The locator's "no research question … named" holds for the abstract only. |
| C05 Faros | No | The landing page states no hypothesis; Spearman correlation is named. The report PDF is unread. | No confirmed for the page. |
| R12 Cihan et al. | No | Research questions only. | No confirmed. |

The rule's Partial does not require the hypothesis to concern E1 or E2: C03 is Partial partly on a hypothesis about developers' sense of meaning (p.45). So C52's task-speed hypotheses and C53's maintainability hypotheses meet it on the same footing.

**Direction of the error.** In the project's favour, and against a contrary work. Section 3 reports two E4 partials where the narrowed rule gives four. One of the two under-rated works, C53, is the register's main contrary evidence on code-level accumulation. Wording W2 presents separately testable hypotheses as the project's addition, so the E4 row is the row where an undercount matters most. I found no error in the other direction: no record is rated Partial or Yes on E4 without a stated hypothesis.

**What is not affected.** No E4 Yes. Neither C52 nor C53 decomposes the delivery-system thesis or states weakening observations for it; each tests effects at task or code level. "None located" for E4 Yes stands, and so does the precursor's E4 No.

**The list in section 3 of works that would be Partial under the round-1 wording.** It names C52, C01, R12, C53, C05, C23 and C54. For the Included and Held pre-cutoff records that report statistical estimates, I found none missing. Two things are wrong with it:

- It introduces these works as ones that "state no hypothesis of their own". That is false for C52 and C53. They belong in the Partial list under both wordings.
- It does not say that C01's No rests on the blog alone (the DORA 2024 PDF did not load) and C05's on the landing page alone. Those are limits of access, already stated in `access_depth`, and the E4 cell should not read as measured absence for the full reports.

C06 (Brynjolfsson et al.) is an econometric paper and is not in the list. It is Excluded as general theory, with E4 "Not applicable", so leaving it out is consistent.

## 5. Sections 3 and 5 and wordings W1–W3 after round 2

- **Section 3.** The E5 row follows from the record: four pre-cutoff Yes ratings (R10, R11, R12, R13) and seven pre-cutoff partials, each matching the register. The E2 and E6 additions for R12 match. The E1+E2 count of 13 entities is unchanged and right. The E4 row does not follow from the originals (section 4).
- **Section 4.** Unchanged by round 2 and still consistent with the rules.
- **Section 5.** The PR-1 paragraph now follows from the record: E5 is not new, R12 states both functions as background by 2024-12-24, R11 applies them to AI-assisted development on 2025-07-14, R13 follows, and C14 is not the earliest located. PR-3 correctly adds R11–R13 for E5. The contrary-evidence paragraph reports R12 fairly as mixed. One sentence needs care after correction: "none states E4" should read as "none rates Yes on E4", since four works will rate Partial.
- **W1.** Follows from the record. Counts are right. No located work combines the six elements.
- **W2.** Still the strongest supported wording. Its claim is that no earlier work adds separately testable hypotheses for each delivery function with stated weakening observations. C52 and C53 test hypotheses about single effects, not about delivery functions, so the claim holds. Because W2 rests on E4, the E4 row beneath it has to be accurate before the maintainer decides.
- **W3.** Follows from the record.
- **Overreach.** None found in the wordings in either direction. The only statement that goes past the originals is the E4 sentence in section 3, with the matching sentence in the E4 rule in section 1 and in row 2 of the round-2 log.

**Disclosed holds.** The DORA 2025 VSM chapter and R01's talk day are owned by the phase 1 Flow A intake and are not counted against this outcome.

## 6. Numbered discrepancies and corrections

1. **Narrowed E4 rule not applied evenly (decides the outcome).** Rate C52 and C53 Partial on E4, with locators to the stated hypotheses (C52: H1–H5 and the results section; C53 v1: section 4.2.1, H01–H04). Correct the E4 rule's example list in report section 1, which names C52 and C53 among studies with no stated hypothesis. Correct the E4 row of section 3: four pre-cutoff partials (C52, C02, C53, C03), and remove C52 and C53 from the "state no hypothesis of their own" list. Say in that row that C01 and C05 were rated on the blog and landing page only. Update the table rows for C52 and C53 in section 2, and row 2 of the round-2 log. Add the v3 expectation sentence to C23's locator, and correct C54's locator now that the body shows one research question. Reword "none states E4" in the PR-1 paragraph. Affected: `candidates.json`; report sections 1, 2, 3, 5 and 8.
2. **R12 is accepted with funding and conflicts not assessed.** Record the research entity (Bilkent University and Beko), the absence of a funding statement, and the conflict position (co-authors employed by the company where the tool was deployed), after re-opening the v1 PDF. Correct the E4 locator to four research questions. Word "AI reviewing human-written changes" as an inference, in the record and in report sections 1, 3 and 5. Affected: continuation register; report sections 1, 3 and 5.
3. **R13 sample figures.** The record gives 100 developers and five companies for a rating made on v1, whose body gives 92 developers and four companies. Give the figure from the v1 text and note that the abstract page differs. Record the funding statement and the industry affiliations while the record is open. Affected: continuation register.

Not required: state in rule A3 that it covers each earliest-located entry named in the "Yes" column of section 3 with its qualifier.

After these corrections the register goes through independent review again. The primary searcher cannot confirm its own corrections. No candidate is accepted until that review returns Confirmed.
