# Issue #208 AC-6 (C2 checklists aligned with the rule): independent review, part B

- **Reviewer model ID:** claude-sonnet-5-5 (Sonnet 5.5). Author models, as stated in the brief: checklists drafted by claude-opus-5-5, records written by claude-fable-5-2. I am neither of them. I have seen no author notes.
- **Date:** 2026-12-17.
- **Reviewed head:** 64a1d30 (branch issue-208-c2-checklists), detached read-only worktree /tmp/rvac6b. **Base:** main 46e6dde.
- **Statements about the maintainer's decisions:** the decision cards quoted in the rule text, the implementation record and the work record are the author's unverified statements. I cannot see the project thread.

## Start-of-work declaration (role-scoped reading)
- **Role:** independent-reviewer.
- **Active issue:** #208 AC-6, part B (10 briefs). The scope approval is the author's unverified statement.
- **Primary flow:** none of Flow A–E. This is a review of an alignment of existing checklists under `governance/status-model.md` ("Source strength checklist"), not a source flow.
- **Files in scope:** the 10 briefs, their registry rows, the implementation record, the work record, the #208 CHANGELOG entry and the `governance/memory.md` line.
- **Source IDs in scope:** P-2026-17, -19, -21, -23, -24, -25, -26, -27, -28, -30.
- **Evidence review, integration audit, content synchronization:**
  - No evidence review or integration audit is required, because the change is a checklist alignment only.
  - A synchronization assessment is by the work record.
  - Substantive-change discussion is not triggered by me.
- **Independent reviewer:** I am the one.
- **Reviewer model:** differs from both author models.

## Read in full, first line to last
- **Governance and role files:**
  - `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
  - `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `governance/independent-review.md`.
  - `governance/status-model.md` (whole file, including the paragraph "**Source strength checklist.**").
- **Rules and templates:**
  - `governance/hypothesis-evaluation.md`, *Source strength rubric*, lines 454–600 (heading to the next `## `).
  - `governance/templates.md`, *Source strength checklist*, lines 80–159.
- **Records:** the implementation record, the work record, the CHANGELOG diff and the `governance/memory.md` diff.
- **Registry:** my 10 rows in `evidence/SOURCES.md`; the Xia row was re-read after a first display was truncated.
- **Briefs and diffs:** all 10 briefs, each from first line to last, and each diff via `git diff 46e6dde 64a1d30 -- <brief>`.
- **Nothing partial:** no mandatory item was read in part, so the outcome is not `Review unavailable`.
- **`.claude/skills/validator-pitfalls/SKILL.md`:** preloaded by the harness.

## Commands run
- **Section scope and label order** (script /tmp/ac6/chk_b.py, `python3 -I`): splits each brief at `## Source strength`, then compares the text before and after that section at base and head, and checks the ten labels and their order.
  - Result for all 10: outside-identical = True, 10 items in template order.
- `git diff -U0 46e6dde 64a1d30 -- <brief>` for each brief.
- **COI marks base to head across all 20 changed briefs** (awk on the Conflict of interest line): 9 move `No concern` to `Minor concern` (Krishna plus my 8, namely P-2026-17, -19, -21, -23, -24, -25, -26, -28). This matches the CHANGELOG and the implementation record.
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: fresh.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests OK.
- I did not run the Repository Gate.
- **Originals:** downloaded with curl and converted with `pdftotext -layout` and raw mode, into /tmp/rvb_orig (untrusted data, not run).
- **E7 `tools/claim_check.py`** per brief against the original text. The not-found items all lie in text the diff did not touch and are caused by two-column interleaving or by cross-paper numbers. I did not chase them.

| Source ID | SHA-256 prefix of text used | Quotes (found / not found) | Numbers (found / not found) |
|---|---|---|---|
| P-2026-17 | 993b5eb0a3862c52 | 11 / 0 | 33 / 0 |
| P-2026-30 | 5146b3a56d531f2f | 29 / 0 | 85 / 0 |
| P-2026-21 | 9a81c3b17ca0e924 | 22 / 0 | 77 / 0 |
| P-2026-23 | 9226c9aed779eb57 | 21 / 0 | 103 / 3 |
| P-2026-28 | 2984b61911fc1344 | 29 / 1 | 77 / 0 |
| P-2026-19 (raw mode) | not recorded; layout text e734d78c7ccf2641 | 8 / 0 | 61 / 0 |
| P-2026-24 (raw mode) | not recorded; layout text 872e5510742732db | 30 / 3 | 166 / 4 |
| P-2026-25 | 932ae5829e9bc8be | 49 / 3 | 230 / 0 |
| P-2026-27 (raw mode) | not recorded; layout text 3ea438a1d8565274 | 14 / 3 | 34 / 0 |
| P-2026-26 (raw mode) | not recorded; layout text fed01cbe5f4aad67 | 31 / 1 | 121 / 1 |

## Table of the 10 briefs

| Source ID / brief | Original opened | COI mark re-derived | Precision mark re-derived | Count and class check | Verdict |
|---|---|---|---|---|---|
| P-2026-17 Broccia | arXiv 2608.21298v1 PDF. Confirmed: no funding or competing-interest statement; affiliations as stated. | Minor (agree) | Major (agree; see finding 4) | 2 major, quasi-experimental: equal to marks | OK |
| P-2026-30 Ghimire | arXiv 2611.29916v1. Confirmed: "Funding. Not applicable.", "no competing interests", the interval figures, "Only 4 rules held when written and were broken later". | No concern (agree: a separate COI statement exists, no link) | Commit comparison Major; path claims No concern; rule status Major (agree) | Per-result trigger met (designs differ). 2 / 0 / 1 major with classes observational / descriptive / descriptive: equal to marks | OK |
| P-2026-21 Hill | Publisher PDF (drops.dagstuhl.de, 20 pages, sha256 prefix c28a29ded7936c57 as in the brief). Confirmed: no funding or COI statement; author "Independent Researcher, Germany"; Table 4 values. | Minor (agree) | Matched Minor (p-value only); within-author Minor (agree, see finding 4) | Trigger met (p-value only against intervals). 3 major for both: equal to marks | OK, with non-material finding 3 |
| P-2026-23 Kim | arXiv 2605.10291v1. Confirmed: no funding or COI statement, no acknowledgements, Table A2 (0.264, SE 0.040), Table A6 intervals. | Minor (agree; the data platform is not a vendor of tools of the kind studied) | Entry Minor; one-shot Minor; rank-tier Minor (agree) | Trigger met. 4 major per result, equal to marks; classes quasi-experimental and descriptive | Corrections: finding 2 |
| P-2026-28 Larsen | arXiv 2606.13298v1. Confirmed: no funding, COI or acknowledgements; SDU authors. | Minor (agree) | Minor (see finding 4) | 1 major, quasi-experimental: equal to marks | OK |
| P-2026-19 Onagh | arXiv 2611.20195v1. Confirmed: no funding, acknowledgement or COI text; York University. | Minor (agree) | Minor (agree) | 1 major, randomised: equal to marks | OK |
| P-2026-24 Rahman, fate | arXiv 2601.16809v3. Confirmed: the Acknowledgement concerns Claude and Grammarly for manuscript revision only; no funding or COI statement. | Minor (agree, with finding 5) | Minor (agree) | 2 major, observational with controls: equal to marks | OK, with non-material findings 4 and 5 |
| P-2026-25 Rahman, survival | arXiv 2611.21784v2. Confirmed: ACKNOWLEDGEMENT about AI tools only; no funding or COI statement. | Minor (agree) | Minor (agree) | 1 major, observational with controls: equal to marks | OK, with non-material finding 5 |
| P-2026-27 Sawada | arXiv 2605.06464v2. Confirmed: Acknowledgments name JSPS KAKENHI, JST PRESTO, ASPIRE and CREST grants; no COI statement; no vendor affiliation. The first greps missed this text because of line breaks. | No concern (agree: funding statement, no separate COI statement, no visible link) | Major (agree: no measure of uncertainty) | 4 major, descriptive: equal to marks | OK |
| P-2026-26 Xia | arXiv 2607.09902v1. Confirmed: no funding or COI statement. **Not confirmed:** "no vendor or sponsor link is visible" (reference [49]). | Minor stays, but the stated reason is wrong; see finding 1 | Minor (agree) | 2 major, observational with controls: equals marks as written; may become 3 | Corrections: finding 1 |

**Per-brief checks:**
1. The diff lies wholly inside `## Source strength` in all 10 briefs. The ten labels are present in the template's order, and every mark is an allowed value.
2. No hypothesis-evaluation product claim about a company is added in my 10 diffs (item 6). The claim "no vendor link" in Xia is the one unsupported statement (finding 1).
3. Wording of "not stated" and where the reader looked:
   - **Present** in all 8 briefs whose COI mark moved, and in Sawada.
   - **No text in the 10 briefs writes** "no funding" or "no conflict". "No funding statement" appears in the Limitations sections of Hill, Kim, Larsen, Onagh, Sawada and others; it describes the paper's text and is acceptable.
4. Funding-statement-only case (Sawada): `No concern` is correct under the third reading.

**Originals not opened: none.** The replication packages were not opened (the briefs say so too).

## Findings

### 1. MATERIAL. Xia (P-2026-26), `evidence/primary/2026-xia-post-merge-fate-of-agentic-code.md`, line 304–307, *Conflict of interest*: "no vendor or sponsor link is visible" is not supported by the original
- **Evidence:**
  - The paper's data source is the "Agents in the Wild" dataset. Reference [49] reads: "C. Mürtz and M. N. Müller, 'Agents in the wild - dashboard,' https://insights.logicstar.ai, 2025, interactive web dashboard. Code available at https://github.com/logic-star-ai/insights."
  - So the data source is hosted by a company. The rule names "the data source" as a place a link can be visible.
  - The paper does not say what that company sells. No registered source records it.
- **Consequence:** under the rule, `Major concern` needs a product claim that rests on the paper or a registered source, so the mark cannot be `Major` today. But the item must not assert that no link is visible. If the company turns out to sell tools or a service of the kind studied, the count moves from 2 to 3 major concerns, which is material, and the same logic as the five briefs the record holds back ("Register before re-rating") applies.
- **Fix, exact replacement of lines 304–307:**

```
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: the paper has no funding or conflict statement (none in the
  front matter or end matter of the v1 PDF; read in the original on
  2026-12-17; not recorded elsewhere in this brief). University authors. The
  data come from the "Agents in the Wild" dashboard (reference [49], by
  C. Mürtz and M. N. Müller, hosted at insights.logicstar.ai, code under the
  GitHub organisation logic-star-ai), so a company link is visible in the
  data source. Whether that company sells tools or a service of the kind the
  study evaluates is not stated in the paper and is not recorded in a
  registered source, so no product or judgment is recorded and the mark stays
  at the rule's default for an unstated item. If a registered page shows such
  a product, the mark becomes `Major concern` and the count of major
  concerns rises from two to three.
```

- **Matching corrections:**
  - In `governance/reviews/issue-208-2026-12-17-c2-checklists-alignment-implementation.md`, open point 2, add P-2026-26 (data host LogicStar) to the cases where the product question is open.
  - Say in the CHANGELOG entry and in the `governance/memory.md` line that six briefs wait for company pages, adding P-2026-26 to the list of five. If the author keeps the count at five instead, the "Open points" section must say why Xia is not held back.

### 2. MATERIAL (a statement the original does not support; no mark or count changes). Kim (P-2026-23), `evidence/primary/2026-kim-generative-ai-solo-entrepreneurship.md`, lines 285–288: "no interval or standard error" for the one-shot result
- **Evidence:**
  - Figure 4's notes (arXiv v1, p. 13) say: "Points show cohort-level one-shot shares with vertical whiskers denoting 95% confidence intervals computed using the Wilson method."
  - The coefficient b is printed with a p-value only.
  - Appendix B2 (S2) says standard errors are clustered at entry-quarter level.
  - The brief's sentence is therefore literally wrong for the figure. It is true only of the coefficient.
- **The mark** (`Minor`, p-value for the coefficient) and the four major concerns are unchanged.
- **Fix, exact replacement of the sentence:**

```
Minor concern for the one-shot result:
  Figure 4 prints a coefficient and p-value per group (b = 0.009, p < 0.001;
  b = 0.004, p < 0.05) and no interval or standard error for the coefficient
  (the quarterly shares plotted in Figure 4 carry 95% Wilson intervals, and
  Appendix B2 says standard errors are clustered by entry quarter but does not
  print them), and there is no estimate beyond those printed in Figure 4.
```

### 3. NON-MATERIAL. Hill (line 264–268), Kim (line 292–295) and Xia (line 304–307): "read in the original on 2026-12-17" is missing
- **Problem:** `governance/status-model.md` ("Source strength checklist") asks that a fact the checklist takes from the original, and that the brief did not record, be named as such, with its location and date. For Hill the brief says the text was read "from the abstract to the end of the conclusion", and for Kim and Xia it does not record reading the end matter. The "front matter or end matter" locations are therefore new. I verified all three statements are true in the originals. Onagh and Sawada carry the marker; Broccia (whole text read), Larsen and Rahman (end paragraphs read) record the reading.
- **Fix (Hill and Kim):** after "…of the proceedings PDF" (Hill) and "…of the v1 PDF" (Kim), insert "; read in the original on 2026-12-17; not recorded elsewhere in this brief". The Xia text is in the finding 1 replacement.

### 4. NON-MATERIAL (no mark changes). Precision marks: several results and width are not applied uniformly; no change required in this PR
- **Several results.**
  - **Rahman, fate (`evidence/primary/2026-rahman-fate-of-agent-authored-code.md`, line 310):** the item says "Intervals are reported throughout". The intent result (RQ2) is reported as chi-square, p and Cramér's V with no interval.
  - **Larsen:** the coupling metrics are reported as p-values with no estimate or interval.
  - **Xia:** the maintenance-mix result is a Rao-Scott chi-square.
  - The "uncertainty reporting differs" trigger could be argued as met in each. The mark is `Minor` both ways, so no count and no class changes, and I do not require a split.
  - For Rahman, I suggest replacing "Intervals are reported throughout;" with "Intervals are reported for the survival results (the intent comparison gives a chi-square statistic and Cramér's V without an interval);".
- **Width.** The rule says only that width "decides between `No concern` and a concern", not which concern.
  - Broccia (overlapping intervals, shown only in figures) and the Ghimire commit comparison (0.7 to 10.2) are `Major`.
  - Larsen (raw count −8.1% to +11.2%), Onagh (adjusted interval much wider than the ANOVA implies) and Xia (lower bounds near 1) are `Minor`.
  - I would not differ from any of these mark, since all of them are unchanged from 2026-12-16 and the record's open point 3 already names this. The inconsistency is a maintainer choice, not an error of this PR.
- **Hill within-author** ("narrow intervals", `Minor`) is stricter than "width decides"; it cannot change a count.

### 5. NON-MATERIAL. Rahman fate and Rahman survival: the product and the judgment are not recorded for the named Claude tool
- **Evidence:** the Acknowledgement of both papers names "Claude and Grammarly" for manuscript revision. D-2026-08 registers that Anthropic sells Claude Code, a tool of the kind studied (P-2026-24 includes 31 Claude Code PRs). The checklist counts no link, which I agree with: a writing aid is not funding or an affiliation. The "records the product and the judgment" duty is only implicit.
- **Fix, Rahman fate (replace the parenthetical):** "(its Acknowledgement says Claude and Grammarly assisted manuscript revision; Anthropic sells a coding tool of the kind studied, D-2026-08, but a writing aid is not funding, support or an affiliation, so no link is counted)".
- **Same sentence for Rahman survival, appended to its COI item.** I did not check the hosted language-model service named in P-2026-25's Transparency item.

## Statements about my 10 briefs in the records
- **Implementation record**
  - **Accurate:**
    - COI `No concern` to `Minor` for P-2026-17, -19, -21, -23, -24, -25, -26, -28.
    - Per-result marks for P-2026-23 (four major each), P-2026-30 (2 / 0 / 1) and P-2026-21 (three each, class unchanged).
    - P-2026-27 unchanged in mark, with wording aligned.
    - The statement that facts from the original are marked "read in the original on 2026-12-17": true for Onagh and Sawada; see finding 3 for Hill, Kim, Xia.
  - **Inaccurate or incomplete:**
    - Open point 2 and the held-back list omit the LogicStar data host for P-2026-26 (finding 1).
    - Open point 3 lists Hill, Rahman fate/survival-style cases as "precision kept at `Major concern` although uncertainty is reported" for P-2026-17 and P-2026-30. That is accurate. It says nothing wrong about my other briefs.
  - Open point 6 (P-2024-06/-07 not opened) concerns part A.
- **CHANGELOG entry (top of `CHANGELOG.md`)**
  - Accurate: nine briefs move to `Minor concern`; three briefs carry per-result marks; no finding, state, matrix row or verdict changes.
  - Needs the count correction in finding 1 if Xia is held back.
- **`governance/memory.md` line**
  - Accurate for "20 changed, 1 unchanged, 5 held back" as written.
  - Accurate on P-2026-23 and P-2026-30 rows needing a strength check.
  - Needs the same change as the CHANGELOG.

## Outcome
**Corrections required.** The corrections are findings 1 and 2, which are material, with the matching record and CHANGELOG/memory updates. Findings 3, 4 and 5 are non-material and may be applied or declined with a reason. A repeat review should check Xia's item (and the Kim sentence) together with the CHANGELOG, record and memory text, and the Repository Intelligence rebuild after the `governance/` files change.

**Not checked by me:** the Repository Gate, the replication packages, the 10 briefs' unchanged sections beyond the E7 numbers and quotes above, and what LogicStar sells (outside the paper and the registry).

**Model:** claude-sonnet-5-5. **Author models:** claude-opus-5-5 (checklists), claude-fable-5-2 (records), as stated in the brief.
