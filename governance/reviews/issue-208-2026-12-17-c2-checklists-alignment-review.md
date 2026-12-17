# Issue #208 AC-6 (C2 checklists aligned with the rule): second independent review

- **Reviewer model ID:** claude-sonnet-5-5 (Sonnet 5.5). I am neither claude-opus-5-5 (which drafted the checklist changes) nor claude-fable-5-2 (which wrote the corrections and records). I saw no author notes. I was also the model of the first review. That review was a separate session, and I did not see its notes either.
- **Date:** 2026-12-17
- **Reviewed head:** 650ca71 (branch `issue-208-c2-checklists`, detached read-only worktree `/tmp/rvac6c`)
- **Base:** main 46e6dde
- **Delta range:** `git diff 64a1d30 650ca71`
- **Delta contents:** 13 files. Eight briefs, the implementation record, the work record, the two filed first-review reports and the generated `governance/repository-intelligence/agent-context.json`. The reports and the RI file are outside my scope, as instructed.
- **Statements about the maintainer's decisions** (the "Register before re-rating" card, the approvals quoted in the rule text, the work record's `human_decision`) are the author's unverified statements. I cannot see the project thread.

## Start-of-work declaration
- **Role:** independent-reviewer, working under the role-scoped reading rule of `AGENTS.md`.
- **Issue:** #208 AC-6, second review, delta only. The master plan is #143. Scope approval is the author's unverified statement.
- **Primary flow:** none of Flow A–E. This is the alignment of existing source strength checklists with a changed rubric rule, under `governance/status-model.md` ("Source strength checklist").
- **Source IDs in scope:** P-2026-26, P-2026-23, P-2026-21, P-2026-24, P-2025-16, P-2026-20, P-2025-17, P-2025-21.
- **Evidence review and integration audit:** neither is required. No finding, quote, number, locator, interpretation or state is changed. I checked that condition by script (check 3 below).
- **Content synchronization assessment:** not run; I only review.
- **Independent reviewer:** I am it.
- **Substantive-change discussion:** none triggered by me.

## Read in full, first line to last
- `AGENTS.md` (511 lines, two pages), `DOCTRINE.md` (210), `GLOSSARY.md` (379), `evidence/README.md` (150).
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `governance/independent-review.md`. The validator-pitfalls skill came preloaded by the harness.
- `governance/hypothesis-evaluation.md`, the whole *Source strength rubric* (lines 454–599, heading to the next `## `).
- `governance/status-model.md`, the paragraph "**Source strength checklist.**" (line 74).
- Both first-review reports, whole (part A 140 lines, part B 180 lines).
- The whole delta: all 13 files' diffs. Full text of the implementation record and the work record.
- The whole `## Source strength` section, at this head, of each of the 8 briefs: Xia, Kim, Hill, Rahman fate, Pasquale, Agarwal, Ulloa, Ye.
- The 8 rows in `evidence/SOURCES.md`, and the D-2026-08 row.
- The #208 entry at the top of `CHANGELOG.md` (with the neighbouring #208 entries) and the #208 line of `governance/memory.md` (line 29).
- Nothing mandatory was read only in part. The outcome is therefore not `Review unavailable`.
- Not read: `CONTRIBUTING.md` (I open no PR), `report/`, and the rest of `SOURCES.md` and `memory.md`.

## Commands run and originals opened
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 46e6dde --head HEAD`: "Repository Gate passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "context is fresh."
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- `tomllib` parse of the work record: parses; `independent_review = "Corrections required"`. Set after this review, so not a finding.
- `/tmp/rvc_chk.py`, run with `python3 -I`. For each of the 8 briefs it checks the following.
  - The file outside `## Source strength` is identical at 46e6dde, 64a1d30 and 650ca71.
  - There are 10 bullets in the template's label order.
  - The count of `Major concern` among Selection through Transparency equals the count in the last bullet.
- A grep confirms every Selection–Transparency item carries an allowed mark.
- **Originals (curl, then `pdftotext`, in `/tmp/rvc_orig`, untrusted data, not executed):**
  - arXiv 2607.09902v1 (Xia). Layout-text SHA-256 `fed01cbe5f4aad678c992cb42a444cc52947c182d5e5061ae6089a730182c5e7`.
  - arXiv 2605.10291v1 (Kim). Layout-text SHA-256 `9226c9aed779eb572495281ce795f6208572e2e6d2014ce0ba6349279d1aa561`.
  - arXiv 2601.16809v3 (Rahman). Raw-text SHA-256 `f0781fb21f7efe352300a899d9f5922325112bef93562281cb51933744f8f417`.
  - I did not re-open the originals of Hill, Pasquale, Agarwal, Ulloa and Ye. Their delta changes are wording that was supplied by the first reviewers, who opened those originals. The only checkable facts are the "Erasmus Trustfonds" name, "M365 Copilot" and the Pasquale internship. I checked them against the brief's own text and the part A report, not against the PDFs. This is stated, not validated.
- `python3 tools/claim_check.py <brief> --source <text> --sections "Source strength"` (E7):

| Brief | Quotes | Numbers | Not found, all in lines the delta did not touch |
|---|---|---|---|
| Xia | 1 found, 0 not found | 8 found, 1 not found | 21.3% (line 298; a derived count, a brief-side figure) |
| Kim | 0 found, 0 not found | 22 found, 1 not found | 55% (line 263; derived from the Table A1 totals) |
| Rahman | 1 found, 0 not found | 10 found, 3 not found | 93.3%, 26,963 and 88.6% (lines 298–300; they come from P-2026-25, not this paper) |

- For Hill, Pasquale, Agarwal, Ulloa and Ye, E7 is `not checked`: I did not open their texts.
- `WebFetch` of `https://logicstar.ai`, for context on observation 3 only (see below).

## Status of the first-review findings

### Part B (Corrections required, two material findings)

| Finding | Status | Evidence |
|---|---|---|
| 1 (material): Xia, "no vendor or sponsor link is visible" | **Applied word for word** (Xia lines 304–316). | The text is identical to the reviewer's replacement, with line breaks only. The facts are confirmed in the original (see below). |
| 2 (material): Kim, "no interval or standard error" for the one-shot result | **Applied word for word** (Kim lines 285–291). | Facts confirmed (see below). |
| 3 (non-material): "read in the original" marker for Hill, Kim, Xia | **Applied** for all three, with the reviewer's insertion. | Hill line 266, Kim line 303, Xia item. |
| 4 (non-material): Rahman, intervals sentence | **Applied** with the reviewer's suggested text. The other parts of finding 4 (no split, no mark change) were declined. The reviewer said no change was required. | See Rahman below. |
| 5 (non-material): name Claude as a writing aid in the two Rahman items, cite D-2026-08 | **Not applied.** The record's reason is accurate and acceptable. | The D-2026-08 row in `SOURCES.md` lists exactly one brief in `Current use`, `evidence/primary/2026-ai-impacts-skill-formation.md`. Citing D-2026-08 in two more briefs would add machine-readable `Current use` paths to a `Verified` source. That changes its integration surface, which is a Flow D matter and belongs with the company-pages PR. |

**Facts confirmed in the originals:**
- **Xia, reference [49].** The original says "We use the Agents in the Wild dataset [49] which contains pull requests (PRs) made by AI-coding agents ... This yields an initial set of 2,860 projects". Reference [49] reads "C. Mürtz and M. N. Müller, 'Agents in the wild - dashboard,' https://insights.logicstar.ai, 2025, interactive web dashboard. Code available at https://github.com/logic-star-ai/insights." So the paper does use that dataset, and the host and GitHub organisation are as the item states. A grep of the text for acknowledg/fund/conflict/sponsor/grant finds no statement, only "competing risks" statistics. The "none in the front matter or end matter" claim holds.
- **Kim, Figure 4 note.** The original reads "Points show cohort-level one-shot shares with vertical whiskers denoting 95% confidence intervals computed using the Wilson method." The caption's first sentence says "Quarterly shares of one-shot entries". The sentence "the quarterly shares plotted in Figure 4 carry 95% Wilson intervals" is true.
- **Kim, Appendix B2 (S2).** The original says "Standard errors are clustered at the entry-quarter level" and prints no standard error. It prints the Figure 4 coefficient only through the caption and text.
- **Kim, funding.** The paper has no acknowledgement, funding or conflict statement (grep).
- **Rahman fate, intent comparison.** The original reads "We compare the intent distributions ... with a chi-square test of independence, report Cramér's V as the effect size" and prints "χ2 = 39.1, df = 4, p < 0.001, Cramér's V = 0.080" under Table 5, with standardized residuals and no interval. The applied sentence is true. Intervals do appear in the survival results (Cox HR with 95% CI, Wilson, bootstrap CI).

### Part A (Confirmed, non-material findings)

| Finding | Status | Evidence |
|---|---|---|
| 1: record count "eight" | **Applied** with the reviewer's text (the other ten, listed). | The list is correct against the script of the first review: P-2024-05, -06, -07, P-2025-16, -17, -19, -20, -21, P-2026-20, -27. |
| 2: reasoning sentences, Pasquale and Agarwal | **Applied word for word**, both. | The Pasquale text keeps the item's earlier unwrapped line, then the reviewer's sentences. Both marks stay `Minor concern`. The base marks were `Minor concern` for both, so "as on 2026-12-16" is true. |
| 3: Borg per-result split (optional, for the maintainer) | **Not applied.** The reason in the record ("marked optional and for the maintainer") is accurate. | The record gives no further place for the question (observation 2). |
| 4: "M365 Copilot" (Ulloa), "the Erasmus Trustfonds" (Ye) | **Applied** with the reviewer's texts. | Ulloa lines 258–259, Ye line 375. |

**Does the implementation record now say why P-2026-26 is not held back, and is the reason sound?**
- **Yes.** Open point 2 says P-2026-26 "is not held back, because this PR does not lower its mark: it moves from `No concern` to `Minor concern`, the rule's mark for an unstated item, and the item says that a registered page could raise it to `Major concern` (two to three major concerns)."
- **Why it is sound under the rule.** The rule marks `Major` only where a vendor or sponsor link is visible and the company sells tools of the kind studied. Here a link is visible (the data host) but the product is established nowhere. The rule's default for a source with no funding or conflict statement is `Minor concern`, so the mark follows the rule today.
- **Why it differs from the five.** The five held-back briefs carry `Major` marks that a registered page could lower. Re-rating them before registration would be a guess. Xia's mark moves up, from `No concern` to `Minor concern`, which the rule requires on the paper alone. Nothing about it needs to wait. Under the author's unverified account of the maintainer's "Register before re-rating" decision, this reading is consistent. I cannot confirm it from the thread.
- **Counts.** The CHANGELOG ("Five further briefs ... wait") and the memory line ("5 held back") remain accurate: Xia is not among them, and the explanation sits in the record. Both entries are unchanged by the delta.

## Check 3: each touched brief
- Result for all 8 briefs:
  - The diff against base 46e6dde lies wholly inside `## Source strength`. The text before and after is byte-identical at base, at 64a1d30 and at 650ca71. The delta alone (64a1d30 to 650ca71) also lies inside that section.
  - There are 10 labels in the template's order.
  - Every mark is an allowed value.
  - The count of `Major concern` equals the last bullet:

| Brief | Major concerns | Design class |
|---|---|---|
| Xia | 2 | observational with controls |
| Kim | 4, for each result | quasi-experimental and descriptive per result |
| Hill | 3 | observational with controls |
| Rahman fate | 2 | observational with controls |
| Pasquale | 3 | descriptive |
| Agarwal | 3 | descriptive |
| Ulloa | 5 | descriptive |
| Ye | 4 | quasi-experimental |

- No mark, class or count changes in the delta.

## Check 4: sentences added to the records
- **Implementation record, line 19** ("the other ten (...); P-2026-30 changes only through the split by result"): accurate.
- **Open point 2 addition** (P-2026-26): accurate against the Xia item and the original. The wording "(two to three major concerns)" matches the item.
- **"First independent review" section.**
  - Part A and part B outcomes are stated correctly.
  - The finding numbers applied match the reports.
  - The part A line "The originals of P-2024-06 and P-2024-07 were not opened by the reviewer either (SSRN refused)" matches the part A report.
  - "after the author checked the facts in the originals" is the author's statement. I checked the same facts myself and they hold.
  - "These corrections are not yet reviewed." was true at 650ca71 and is superseded by this report.
- **Work record.** It parses. The new comment lines are accurate except the closing sentence (non-material finding 1 below). `independent_review` is set after this review and is not a finding.

## Check 5: anything else in the delta
- Besides the eight briefs, the two records and the two filed reports, the delta changes only `governance/repository-intelligence/agent-context.json`. RI `verify` says "context is fresh".
- `CHANGELOG.md`, `governance/memory.md`, `evidence/SOURCES.md` and the matrices are not touched by the delta.
- Both reports are copies of the filed reviews and are not re-reviewed here.

## New findings

1. **Non-material. The work record comment overstates what was applied.**
   - **File and lines:** `governance/work-records/2026-12-17-issue-208-c2-checklists-alignment.toml`, comment lines 5–8, last sentence: `# interval sentence). Corrections applied with the reviewers' texts.`
   - **Problem:** Part B finding 5 and part A finding 3 were not applied, and part B finding 4 was applied in part. The implementation record says so; this comment does not.
   - **Exact fix (replacement of line 8):** `# interval sentence). Corrections applied with the reviewers' texts, except part A finding 3 and part B finding 5, which are not applied (see the implementation record); of part B finding 4 only the suggested Rahman sentence is applied.`
   - **Impact:** the TOML key values are unchanged, so no gate or tool is affected.

2. **Non-material, optional. Questions left open by the declined findings have no place in the record's open points.**
   - **File:** `governance/reviews/issue-208-2026-12-17-c2-checklists-alignment-implementation.md`, "Open points", after point 6.
   - **Problem:** Part A finding 3 (per-result split for P-2025-19, "for the maintainer") and the Rahman, Larsen and Xia precision-split questions of part B finding 4 are declined or not applied. Open points 3 and 4 do not carry them. A later reader can find the reasons only in the first-review reports.
   - **Exact fix (new point 7):** `7. **Declined first-review suggestions.** A per-result split for P-2025-19 (Borg: randomised Task 2, observational Phase 1; part A finding 3, optional) and per-result precision marks for P-2026-24 (intent comparison), P-2026-28 (coupling metrics) and P-2026-26 (maintenance-mix chi-square) (part B finding 4) are not applied: no count or class changes in the checklist as written, and the reviewers did not require them. They are for the maintainer's decision.`

## Observations (no change asked)
1. **Memory and CHANGELOG.** They are accurate. A reader of the memory line could take the P-2026-26 mark as final. If the author wants that explicit, the line "Open:" could add "P-2026-26 (Xia) is not held back; its mark rises to `Major concern` if a registered page shows its data host sells tools of the kind studied." This is optional and not a finding, because open point 2 of the record already says it.
2. **LogicStar is the open question for Xia.** I fetched `https://logicstar.ai` on 2026-12-17 only for context, not as a registered source. The page describes LogicStar AG as a company that "helps engineering teams adopt AI coding agents" and offers a platform to measure customers' code review agents. If a registered page records that, the Xia mark may become `Major concern` and the count would go from two to three, as the item says. The author's decision to wait for registration is consistent with the rule: the web page is not a registered source.
3. **Xia item wording.** The sentence "so a company link is visible in the data source" rests on the domain and GitHub organisation name alone, since the paper does not call LogicStar a company. The item's next sentence says what is and is not established, and the claim is bounded by it. I do not ask for a change.

## Outcome
**Confirmed**

Both part B material findings are applied word for word and are supported by the originals. The implementation record now says why P-2026-26 is not held back, and the reason is sound under the rule. Part A findings 1, 2 and 4 and part B findings 3 and 4 (applied parts) are applied with the reviewers' texts. The two declined findings are declined for accurate reasons. No change lies outside `## Source strength` in any brief, and the labels, marks and counts are consistent. Findings 1 and 2 above are non-material and the author may apply or decline them with a reason.

Unresolved on the side: the originals of Hill, Pasquale, Agarwal, Ulloa and Ye were not re-opened in this delta-only review, and E7 is `not checked` for them. The originals of P-2024-06 and P-2024-07 stay unopened, as in the first review. They are outside this delta.

**Model:** claude-sonnet-5-5. **Author models:** claude-opus-5-5 (checklists), claude-fable-5-2 (corrections and records), as stated in the brief.
