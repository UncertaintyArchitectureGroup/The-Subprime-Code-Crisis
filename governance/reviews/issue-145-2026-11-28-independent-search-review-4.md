# Issue #145 R0 — Fourth Independent Search Review (Flow E, section 14), limited to correction round 3

Owner: [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145). Review date: 2026-11-28. Branch reviewed: `issue-145-r0-prior-art` at `40c618f`. This record follows the first review, [`issue-145-2026-11-28-independent-search-review.md`](issue-145-2026-11-28-independent-search-review.md), the repeat review, [`issue-145-2026-11-28-independent-search-rereview.md`](issue-145-2026-11-28-independent-search-rereview.md), the third review, [`issue-145-2026-11-28-independent-search-review-3.md`](issue-145-2026-11-28-independent-search-review-3.md), and correction round 3 logged in section 8 of the [`discovery report`](issue-145-2026-11-28-discovery-report.md).

## Independent review

- Primary agent or reviewer: Claude agent session (Opus 5.5), primary searcher for issue #145 R0 and author of the three correction rounds.
- Independent reviewer: Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not run the search, apply corrections or write earlier reviews.
- Flow reviewed: Flow E (evidence discovery), correction round 3 only: [`discovery report`](issue-145-2026-11-28-discovery-report.md), [`candidates`](issue-145-2026-11-28-candidates.json) (C01–C60) and [`candidates continuation`](issue-145-2026-11-28-candidates-continuation.json) (R01–R13).
- Materials independently checked: see section 1.
- Applicable rival selection, predictions/results and diagnostic conclusions checked: the E4 row of report section 3, the PR-1 paragraph of section 5 and wordings W1–W3 of section 7; see section 5.
- Outcome: **Confirmed**
- Discrepancies found: none material. All three corrections of the third review are present in the files and agree with the originals. Four small observations that do not block are in section 6.
- Corrections completed: none by this reviewer. No reviewed file was edited.
- Human decision required: yes. The maintainer's AC-4 wording decision remains open. The maintainer should also note the boundary below: this confirmation covers round 3, and rests on the three earlier reviews for everything else.
- Review date: 2026-11-28

**Boundary of this review.** The scope set for this review is round 3. I ran no new omission searches and did not re-rate records that round 3 left unchanged. For those, the outcome relies on the first three reviews, whose discrepancies the later reviews recorded as resolved. Originals were opened with WebFetch, whose extracts are produced by a helper model that returns short quotations; no PDF was read as raw text. Quotations need a word-for-word check in Flow A. The C53 v1 extract covered the first 100,000 of 113,164 characters, the same limit the report states.

**Disclosed holds, not counted against the outcome.** The DORA 2025 VSM chapter is unread, and R01's talk day is unknown; both are owned by the phase 1 Flow A intake under plan #143. Quotes await verbatim checks in Flow A. `queries.json` does not log the round-3 fetches; section 8 of the report lists them.

## 1. What was independently checked

- **Read:** `evidence-discovery.md` section 14, `independent-review.md`, the independent review record template, the third review record in full, and the discovery report in full, including the three correction logs.
- **Extent of round 3.** Commit `40c618f` changes only the three files named in the report's round-3 log. The strategy, `queries.json` and the three earlier review records are unchanged. The strategy's SHA-256 is still `d6974dc1cf115d37d1f219d724a52c05fb2fa8544dfad9599c5f616f5589e5fc`. I read the whole diff; it contains no change outside the three corrections, the optional A3 wording and the status fields.
- **Registers, mechanically.** All 73 records were parsed and compared with the section 2 table (section 4 below).
- **Stale wording.** I searched the report and both registers for the superseded statements ("none states E4", "two research questions", "RQ1, RQ2", "100 developers", "Not checked", "to verify", "may be industry-affiliated", unqualified "human-written"). Each remaining occurrence is either the corrected wording, a quotation of the v1 abstract page, or a log entry that describes the change.
- **Originals opened (5 fetches):** C52 v3 PDF; C53 v1 PDF; R12 v1 PDF; R13 v1 abstract page; R13 v1 PDF.

## 2. The three corrections, checked in the files

| # | Verdict | What the files show |
| --- | --- | --- |
| 1 E4 rule applied to the bodies | Done | `candidates.json`: C52 E4 is Partial, with a locator to H1–H5 (Section IV-B) and the results (Section VI). C53 E4 is Partial, with a locator to section 4.2.1 and H01–H04. C23 stays No; its locator quotes the v1 usage expectation and the post-cutoff v3 technical-debt expectation, and calls the latter borderline. C54 stays No; its locator gives the one research question from the v2 body. `access_depth` is updated for all four. Report section 1: the E4 rule names C52 and C53 among the Partial examples and lists C23, C54 and R12 under No. Section 2: C52 and C53 show P for E4. Section 3: four pre-cutoff partials (C52, C02, C53, C03); the no-hypothesis list is C01, R12, C05, C23 and C54; C01 and C05 are marked as rated on the blog and landing page only. Section 5: "none rates Yes on E4". Section 8: row 2 of the round-2 log carries a dated correction note. |
| 2 R12 funding and conflicts | Done | Continuation register: research entity is Bilkent University and Beko, four authors each. Funding states that the v1 PDF has no funding or acknowledgement statement. Conflicts records four co-authors employed by Beko, where the tool was deployed, one in a managerial position. The E4 locator, the diagnostic assessment and `common_boundaries` give four research questions. `hypothesis_comparison` and `external_validity` say the paper does not state who or what wrote the reviewed code, and that the human-written reading is the searcher's inference. Report sections 1 (R12 applied case), 3 (E5 row) and 5 (contrary evidence) carry the same wording. Ratings and routing are unchanged. |
| 3 R13 sample figures | Done | Continuation register: the diagnostic assessment and external validity give 92 developers at four companies from the v1 body and note that the v1 abstract page says 100 developers and five companies. Funding (KKS Foundation, SERT Project, grant 2018/010), affiliations and the industry-affiliation position are recorded. Ratings and routing are unchanged. |

The optional item is also done: rule A3 now says it covers each earliest-located entry named in the "Yes" column of section 3, with its qualifier.

## 3. Spot-checks at the originals

| Item | Register | What the original shows | Verdict |
| --- | --- | --- | --- |
| C52 E4, v3 PDF | Partial; H1–H5 in Section IV-B; results in Section VI as supported, partially supported, partially supported, rejected | Section IV-B, "Theoretical framework, variables and hypotheses", states H1 to H5. H1: "Participants randomly assigned to the AI condition will spend less time on task (main effect)". H3–H5 are interaction hypotheses on daily coding hours, seniority and frequency of AI use. Section VI reports "Hypothesis 1: Supported", "Hypothesis 2: Partially Supported", "Hypothesis 3: Partially supported", "Hypothesis 4 and 5: Rejected". | Confirmed. The hypotheses concern task time, so Partial and not Yes is right. |
| C53 E4, v1 PDF | Partial; section 4.2.1; H01–H04; preregistered | First page stamped "arXiv:2507.00788v1 [cs.SE] 1 Jul 2025". Section 4.2.1, "Frequentist Hypotheses": "we hypothesize that the use of AI assistants will have a positive impact on the dependent variables in the Phase 2 RCT." H01 completion time, H02 CodeHealth, H03 test coverage, H04 perceived productivity. Introduction: "We conduct a preregistered two-phase controlled experiment"; section 4.4 refers to "the registered report". | Confirmed. Partial and not Yes is right: the hypotheses do not decompose the delivery-system thesis. |
| R12 entity, v1 PDF | Bilkent University and Beko, four authors each | Cihan, Haratian, İçöz and Tüzün at Bilkent University, Ankara; Gül, Devran, Bayendur and Uçar at Beko, Istanbul. | Confirmed. |
| R12 funding | No funding or acknowledgement statement | None found in the extract. | Confirmed. |
| R12 conflicts | Co-authors at Beko; one in a managerial position | "Some authors of this paper are part of Beko's software development organization." and "one of the authors is in a managerial position in the organization." The paper adds that results and discussion were written by the non-practitioner authors. | Confirmed. |
| R12 research questions | Four, RQ1–RQ4 | Four: usefulness; "the pace of the pull request closure process"; "the volume of human code review activities"; developers' perception. No hypothesis is stated. | Confirmed. E4 No stands. |
| R12 inference wording | The paper does not say who or what wrote the reviewed code | The extract finds no statement on whether the reviewed code was written by people or with AI assistants. | Confirmed. Wording it as the searcher's inference is accurate. |
| R13 abstract page, v1 | 100 developers, five companies | The v1 abstract page (v1, 9 August 2025) gives 100 developers from five software-driven companies. | Confirmed. |
| R13 body, v1 PDF | 92 developers, four companies: SAP, Ericsson, an anonymous bank, JetBrains | "a survey of 92 professional software developers from four large software-driven companies"; sidebar: "Our sample includes 92 developers". Table 1 gives SAP 32, Ericsson 24, the bank 25, JetBrains 11, which sum to 92. The abstract printed in the PDF gives no figure. | Confirmed. The register's "abstract page differs" is the accurate form. |
| R13 funding and affiliations | KKS Foundation, SERT Project, grant 2018/010; co-authors at fortiss, Ericsson, JetBrains Research and SAP | Funding sentence and all nine affiliations as recorded. | Confirmed. |

## 4. Section 2 table against both registers

All 73 rows were compared with the JSON records on ID, work label, date, pre-cutoff flag, E1–E6 and routing.

- **Ratings, dates, flags and routing:** no mismatch in any of the 73 rows. C03 shows P/U, P/U and N/U where the JSON has Partial, Partial and No with a missing-measurement note in the locator; that is the X/U legend of section 1, not a mismatch.
- **Work labels:** each row is the register's author and title, cut short. R11 drops the job title, and R12 and R13 shorten the author list to "et al.". These are abbreviations.
- **Counts:** Accept for Flow A 10 IDs (C01, C03, C04, C05, C18, C29, C54, R02, R11, R12; 9 objects with C03 and C04 as one), Hold 15, Context only 46, Reject 2. They match the routing line. Inclusion values are 34 Included, 24 Excluded and 15 Held. No record that is not pre-cutoff is Included.
- **E4 across the registers:** the Partial ratings are C02, C03, C52 and C53. C08, C10 and C42 are Not read. Every other record is No. That matches the E4 row of section 3.

## 5. Section 3 E4 row, PR-1 and W1–W3

- **E4 row of section 3.** Follows from the record. "None located" for Yes holds: no record rates Yes. The four partials are listed in date order with their records. The five works listed as No are all No in the register, and all five report statistical estimates, so "these five would be Partial under the round-1 wording" is consistent. The access limits on C01 and C05 are stated in the cell and match `access_depth`. The statement that the four works "state and test hypotheses of their own, but none decomposes the delivery-system thesis or states weakening observations for it" agrees with the C52 and C53 originals opened here.
- **PR-1, section 5.** Follows from the record. "No located pre-cutoff work combines E1–E6, and none rates Yes on E4" matches the registers. The E5 sequence (R10 as general theory, R12 on 2024-12-24 as background, R11 on 2025-07-14 as the earliest located application to AI-assisted development, R13 on 2025-08-09, C14 on the cutoff day) matches the records and their dates. The paragraph does not overstate R12.
- **W1.** Follows from the record: 73 candidates; 69 recorded queries (57 primary, 8 reviewer, 1 in round 1, 3 in round 2), which `queries.json` still shows. No record has all six elements. The wording disclaims priority.
- **W2.** Follows from the record. Its claim is that no earlier located work adds separately testable hypotheses for each delivery function with stated weakening observations. With four E4 partials and no E4 Yes, the claim holds, and it is now made over an accurate E4 row. C52 and C53 test hypotheses about single task-level effects, not about delivery functions.
- **W3.** Follows from the record, with the report's caution that DORA 2025 is not the only or earliest lineage.
- **Overreach.** None found in either direction. The round-3 changes move two ratings against the project's interest (two more E4 partials, one of them the register's main contrary work) and leave the wordings no stronger than before.

## 6. Observations that do not block

1. **C52 version.** The E4 row of section 3 dates C52 at 2024-10-16, the v1 date, while the hypotheses were read in v3 (2024-11-11). Both are before the cutoff, and no ordering in the row depends on which is used. Flow A or any later use should confirm the hypotheses in v1 or cite the v3 date.
2. **C53 entity and funding.** C53's funding is "Not inspected". It is Context only and owned by the #111 register, so section 14's requirement for accepted candidates does not apply.
3. **C06 in the third review.** The third review says C06 has E4 "Not applicable". The register and the section 2 table both have No. The files agree with each other; the slip is in the review record, which is not edited.
4. **R12 neutrality statement.** The paper says the results and discussion were written by the non-practitioner authors. The conflicts field could add this for balance when Flow A opens the record.

## 7. Conclusion

The three corrections required by the third review are complete in the files, agree with the originals opened here, and are carried consistently through sections 1, 2, 3, 5 and 8 of the report and both registers. The section 2 table matches the registers on all 73 rows. The E4 row, PR-1 and W1–W3 follow from the record. Within the scope set for this review, no material discrepancy was found.

This record does not accept any candidate as evidence, does not change a source status, and does not decide the AC-4 wording. Accepted candidates still enter Flow A, where the disclosed holds must close.
