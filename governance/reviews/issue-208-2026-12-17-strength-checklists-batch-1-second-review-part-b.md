# Issue #208 (strength checklists, batch 1): second independent review, part B

- Reviewer model ID: claude-sonnet-5-5. The author's record names claude-fable-5-2 (rule text, records, corrections) and claude-opus-5-5 (checklists). I am neither.
- Date: 2026-12-17
- Reviewed head: 1823e64 (base 95895fb; first review at 7f79422)
- Part B briefs: P-2025-02 (METR), P-2026-05 (Shen–Tamkin), P-2026-12 (He), P-2026-07 (Du), P-2026-08 (Crupi), P-2025-03 (Xu)

## What I read

Full, first line to last:
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md` (and the validator-pitfalls skill, as loaded)
- `AGENTS.md`
- `governance/independent-review.md`
- `governance/status-model.md`
- `governance/hypothesis-evaluation.md`, *Source strength rubric*, lines 454–577, to the next heading
- `governance/templates.md`, *Source strength checklist*, lines 88–112
- the author's record `governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md`
- the first-review part B report
- the complete `## Source strength` section of each of the six briefs, plus `git diff 7f79422 1823e64` for each brief
- `governance/work-records/2026-12-17-issue-208-strength-checklists-batch-1.toml`

Read only in part:
- The rest of each brief. I read the lines that the delta touches or that supply a fact it uses. For P-2025-02 these were the v4 findings, funding and internal-PR sections. For P-2026-05 they were the COI lines. For P-2026-07 they were the Tencent and LLM4PFA lines. For P-2026-08 they were lines 133–135 and 189 (the 42.8% derivation). For P-2026-12 they were lines 115 and 262–352.
- `governance/hypothesis-evaluation.md` and `governance/templates.md` outside the named sections.
- The 7f79422→1823e64 diffs of `status-model.md`, `templates.md` and `memory.md`.

Not read, and not required by the task: `DOCTRINE.md`, `GLOSSARY.md`, `evidence/SOURCES.md` and the other 10 briefs.

Not done:
- I cannot see the maintainer's decision card. I checked only that the rule text, the author's record and the work record agree with each other (below).
- The P-2026-08 replication repository (`github.com/crupig/human-vs-dl-CR_RP`) was not opened. The checklist itself says "repository not opened".
- I tried to open the Tencent Cloud CodeCC product page. The proxy refused `cloud.tencent.com`, so whether Tencent sells such a product stays unresolved (finding 1).

## Originals and commands

All six originals were opened as PDFs from arxiv.org, in a new empty directory, and run through `pdftotext`.

| Source | Version | PDF SHA-256 (prefix) |
| --- | --- | --- |
| P-2025-02 | v4 | `29216eb3…11f7` (same as the brief) |
| P-2025-03 | v3 | `446bd915…594e` (same as the brief) |
| P-2026-05 | v2 | `769399c2…` |
| P-2026-08 | v1 | `991bc789…` |
| P-2026-07 | v1 | `5ee37a85…` |
| P-2026-12 | v3 | `93ce175a…` |

Commands:
- `python3 -m tools.repository_validator` returned "Repository contract passed."
- `python3 -m tools.evidence_state_check` returned "Evidence-state integrity passed."
- `git diff --numstat 95895fb 1823e64` on each brief. Results are in the table under "Items 1–3".
- `python3 tools/claim_check.py <brief> --source <raw pdftotext>` for each brief. Results are in the table under "E7 (claim_check)".
- Greps over the original text for each sentence the delta added or changed.
- A script that checks that each `## Source strength` section has the ten labels in template order, one allowed mark per item, and that the last bullet's counts equal the Major marks.
- Not run: the unit tests, RI build or verify, and the Repository Gate. They were not in the part checks.

### E7 (claim_check)

Source text: `pdftotext` raw output, SHA-256 prefix shown. The counts cover the whole brief, including the `Source strength` section.

| Brief | Source text SHA-256 (prefix) | Quotes found / not found | Numbers found / not found |
| --- | --- | --- | --- |
| P-2025-02 | `2a4a7ad4…` | 2/0 | 41/6 |
| P-2025-03 | `154cde44…` | not shown in the output tail | 58/11 |
| P-2026-05 | `cac6bc5d…` | 0/0 | 48/2 |
| P-2026-08 | `cbf7209b…` | 9/0 | 61/3 |
| P-2026-07 | `34345d80…` | 7/0 | 74/0 |
| P-2026-12 | `a4b5951d…` | 25/7 | 127/0 |

Every miss lies outside the delta, or is a derived number or an issue or date token. By hand I checked these:
- P-2025-02: 158 is an issue number. 5.2, 149, 133, 212 and 171 are v1 or derived values in the changes table and other prose outside the checklist.
- P-2025-03: all 11 misses are derived 95% intervals or rounded values outside the checklist. The "−0.9 to +14.4%" interval is the brief's own derivation.
- P-2026-05: 48 is outside the checklist. 403 is an HTTP status.
- P-2026-08: 42.8% is derived as 115/269 = 42.75%. The 269 and 86 misses are in brief line 113, outside the checklist.
- P-2026-12: the 7 quote misses are `$…$` and `*…*` markup, or tildes, in brief lines 125–186, outside the checklist.

## Items 1–3 (delta, labels, counts)

| Brief | Insertion-only diff vs base | Ten labels in order | Marks allowed | Count of Major marks |
| --- | --- | --- | --- | --- |
| P-2025-02 | +46/−0 | yes | yes | 1 for the doubling time (Selection); 2 for the internal-PR scoring result (Selection, Precision). Matches the last bullet. |
| P-2026-05 | +40/−0 | yes | yes | 1 (COI). Matches. |
| P-2026-12 | +54/−0 | yes | yes | 0 for Table I and Table IV; 2 for the review series (Confounding, Precision). Matches. |
| P-2026-07 | +39/−0 | yes | yes | 3 (Selection, Precision, COI). Matches. |
| P-2026-08 | +35/−0 | yes | yes | 1 (Precision). Matches. |
| P-2025-03 | +42/−0 | yes | yes | 2 (Measurement, Transparency). Matches. |

## Status of each first-review finding

Material findings:

| First-review finding | Status |
| --- | --- |
| 1. P-2026-08 design class | Resolved. The design bullet and the last bullet carry the reviewer's exact text. §6 does say "we plan to run controlled experiments…". The quote is about future human–DL cooperation studies, not control of this study. The checklist's use of it is accurate as written. |
| 2. P-2026-12 confounding and design class by result | Resolved, with exact texts in the design bullet, Confounding and the last bullet. Table I and Table IV give 0 major concerns. The review series give 2, and the work record and author's table say "0 or 2". The first review wrote "0 or 1" because its own text had counted only Precision. |
| 3. P-2025-02 precision by result | Resolved, with exact texts. I confirmed the 8 and 3.5 minutes to score, and that the original gives no SD, range or interval (App. C.2). I also confirmed the doubling time of 207 days, 95% CI 166–240, from 10,000 samples. |
| 4. P-2026-05 transparency | Resolved, with exact text. The original's App. B.2 "Data Availability" offers the annotated transcripts only. |

Non-material findings:

| Finding | Status |
| --- | --- |
| N-1 (P-2026-12 COI and Transparency) | Applied. The arXiv v3 text has no funding or acknowledgements statement, and its Data Availability statement says data are proprietary and the analysis code is public. |
| N-2 | The "reported without" wording is applied. The v1 locator is left as it was, which is faithful to the brief. The contractors-and-maintainers scoring gap is listed in the record's "further gaps". |
| N-3 | Applied, but with a locator problem (new finding 3). The Selection remark was optional. |
| N-4 and N-8 | Listed in the record as not applied. This is acceptable. |
| N-5 | The Acknowledgment locator is applied. |
| N-6 | No action was needed. |
| N-7 | Applied as a proposed reading in the rule text, and applied the same way to P-2025-02 and P-2026-12. |

## Rule text, record and work record agree on the second card

All three quote the same maintainer words: "Major only if the company sells tools of the kind studied. Needs a judgment per source." (The rule text gives the first sentence only.)

- The rule text marks that reading as decided. It marks the post-work-affiliation reading and the funding-without-conflict-statement reading as the author's proposals.
- The record's A1 says the same, and so does the work record's `human_decision`.
- One inconsistency remains. The `governance/memory.md` line still says "major only with a visible vendor or sponsor link (maintainer decision)" and does not mention the narrowing (finding 5, non-material).

## Item 2: facts checked against the originals

The following agree with the originals:
- **P-2025-02:** the Anthropic and Ohm Chip footnotes ("Work done at METR"); no funding source in the acknowledgments or in App. J (an author-contributions section); App. I, "Code and data … some of the core figures … supplementary"; and the C.2 scoring text.
- **P-2026-05:** the 58 invited and the 26 per arm. Appendix A.1 describes review by "internal reviewers at Anthropic". The Acknowledgments name the "Anthropic Safety Fellows Program". Footnote ∗ says "Work done as a part of the Anthropic Fellows Program", and the second author's address is Anthropic. The Figure 6 caption says the error bars are 95% CIs, and the Data Availability statement is as quoted.
- **P-2026-07:** the unspecified number of excluded records, with "higher than 90%" against 76% (§3.1 and §4.2). There are four Tencent affiliates and four Fudan authors. §1 says the dataset cannot be released and the "methods and detailed results" are in a replication package. Three runs and a majority vote are stated.
- **P-2026-08:** 46 repositories; 739 sampled, 292 discarded, 447 valid from 179 PRs; 99 disagreements (22%). The "99% … 95%±5%" statements are sampling designs. "All the data and code … publicly available [12]" is quoted correctly. The SNSF PARSED sentence is in "Acknowledgment". All authors are at USI.
- **P-2025-03:** Tilburg affiliation; the GitHub API sentence on p. 11; no data, code or funding statement anywhere in the v3 PDF; 2,755/1,660/1,095 and 1,699.
- **P-2026-12:** footnote 1; "Hao He is now at Microsoft; work done while at Carnegie Mellon"; Table I "standard errors clustered by developer"; Table IV "author-clustered SEs"; the Eq. 4 controls; and the Data Availability statement.

No "no effect" or "no difference" wording is used for a non-significant result in any of the six sections. Absences are written "not stated", or "reported without", or carry a search record.

## Item 4: conflict-of-interest marks under the rule as it now stands

| Brief | Mark in the brief | My mark | Comment |
| --- | --- | --- | --- |
| P-2025-02 | Minor | Minor | No funding is stated. The Anthropic and Ohm Chip footnotes are post-work affiliations ("Work done at METR"), so they do not count. The free-token disclosure comes from METR's organisational pages, is not in the paper, and is not backdated. |
| P-2026-05 | Major | Major, with a wording defect | See finding 2. |
| P-2026-12 | Minor | Minor | Footnote 1 says the company only shared data and no company employee is an author. The paper says the company "offers a software-as-a-service platform … its products include AI features" and "provides commercial AI coding tools" (§III-A). Read in context, it provides AI coding tools to its engineers; it does not sell them. The post-work Microsoft affiliation does not count. The checklist does not record this fact (finding 4). |
| P-2026-07 | Major | I differ on the recorded reasons | See finding 1. |
| P-2026-08 | No concern | No concern | Public funding with no vendor link; a funding statement without a conflict statement and no visible link is `No concern` under the proposed third reading. |
| P-2025-03 | Minor | Minor | The authors' interviews with Microsoft employees are a source of information, not funding, affiliation or supplied data. Microsoft sells the kind of tool studied, but no link that "could gain" is visible. |

## New findings

### 1. MATERIAL: P-2026-07, the recorded reasons for the Major COI mark do not meet the rule's test

File: `evidence/primary/2026-du-llm-static-false-positives.md`, the Conflict of interest item of `## Source strength` (about lines 199–202), and the count in the last bullet.

The item says: "Four authors are Tencent employees and the data are Tencent's; four authors (Du, Zou, Peng, Lou) wrote LLM4PFA, the best technique evaluated."

Under the rule as it now stands, a link counts only when the vendor or sponsor sells a product or service of the kind evaluated.
- The item records no sale by Tencent.
- The paper says Tencent covers "social media, digital entertainment, and cloud computing" (§1). It says BkCheck is "a proprietary static analysis tool developed by Tencent's CodeCC platform" and is used in Tencent's own products (§3.1). It does not say that Tencent sells static-analysis or LLM tools.
- The four LLM4PFA authors are Fudan authors (affiliation 1), not Tencent employees. Authorship of the technique evaluated is not the rule's test.
- A mark is taken from what the brief records, and a rater may not fill the gap from memory. As recorded, the mark follows neither the decided reading nor the unproposed alternatives. If the sale is not recorded, the mark is `Minor`. The count then falls from 3 to 2, which is material.

I could not open any page that shows whether Tencent sells such a product. This stays unresolved by me. The author should decide with a recorded source, not memory.

Fix (a), if the author can cite and open a page that shows Tencent selling static-analysis or LLM tools: replace the item with:

"Conflict of interest: Major concern. Four authors are Tencent employees (affiliation 2) and the data are Tencent's. The paper describes Tencent as covering 'social media, digital entertainment, and cloud computing' (§1) and BkCheck as developed by 'Tencent's CodeCC platform' (§3.1, read in the original on 2026-12-17; not recorded elsewhere in this brief); it does not say that Tencent sells static-analysis or LLM tools. Tencent's sale of such a tool: <product, page, date opened — to be filled by the author from an opened page>. Four authors (Du, Zou, Peng, Lou, Fudan University) wrote LLM4PFA, the best technique evaluated. Funding not stated: no funding or acknowledgements statement appears in the paper (read in the original on 2026-12-17)."

Fix (b), if no such page is found: replace the item with the same text up to "does not say that Tencent sells static-analysis or LLM tools", then continue: "Mark: Minor concern, because no vendor link of the kind the rule counts is recorded. Four authors (Du, Zou, Peng, Lou, Fudan University) wrote LLM4PFA, the best technique evaluated; this is recorded as a limitation, not marked as a concern. Funding not stated: no funding or acknowledgements statement appears in the paper (read in the original on 2026-12-17)." Then change the last bullet to "…descriptive (industrial evaluation on one dataset); two major concerns." Also change the author's record table (`P-2026-07 … Major … 3`) to COI Minor and 2.

### 2. Non-material: P-2026-05, the COI item does not record the sale that the rule requires

File: `evidence/primary/2026-ai-impacts-skill-formation.md`, Conflict of interest item.

I agree with the `Major` mark: the link is concurrent, and the intervention studied is AI coding assistance. But the item says only "Anthropic makes AI models". The rule's test is that the company sells a tool of the kind evaluated.

Fix: replace the sentence "Anthropic makes AI models, and AI assistance is the intervention studied; the tested assistant was GPT-4o, not an Anthropic model." with "Anthropic sells AI models and AI coding assistants, the kind of tool studied (the sale is not recorded elsewhere in this brief and was not read in the original; the author adds the page and date opened); the tested assistant was GPT-4o, not an Anthropic model, and the rule does not require it to be."

### 3. Non-material: P-2025-03, the locator for the interviews and the punctuation

File: `evidence/primary/2025-xu-copilot-oss-activity.md`, the Conflict of interest item.

- The interviews sentence is in footnote 10 on PDF p. 10 and in the body text of §3.1 on p. 11. Footnote 13 is a "Dog Fooding" definition on p. 11.
- The item also has "; The" after a semicolon.

Fix: replace "; The authors report interviews with Microsoft employees (§3.1, footnote 13; read in the original on 2026-12-17); no funding or supplied data from the vendor is visible." with ". The authors report interviews with Microsoft employees (§3.1, p. 11 body text and footnote 10, p. 10; read in the original on 2026-12-17); no funding or supplied data from the vendor is visible."

### 4. Non-material: P-2026-12, the COI item does not record what the data company sells

File: `evidence/primary/2026-he-enterprise-2x-mandate.md`, the Conflict of interest item.

The mark is `Minor`, but a rater would need the fact that the company does not sell AI coding tools.

Fix: after "No company employee is an author." insert "The company offers a software-as-a-service platform whose products include AI features and provides commercial AI coding tools to its engineers; the paper does not say that it sells AI coding tools (§III-A, read in the original on 2026-12-17; not recorded elsewhere in this brief)."

### 5. Non-material: `governance/memory.md`, the handoff line is behind the second decision

Fix: after "(maintainer decision)" add "; on a second card the maintainer limited this to links where the company sells tools of the kind studied".

## Unchanged judgments I checked

- P-2026-08 Transparency `No concern`, with the repository not opened, rests on the paper's own statement. This is acceptable because the item says so.
- The P-2026-12 Precision `Minor` for Table I and Table IV, where only stars are printed, follows the proposed rule. Under the proposed derivation sub-rule such a source derives at most `Moderate`; that matters for the owning cluster, not for this checklist.
- The `independent_review = "Corrections required"` line in the work record and its comment "not yet reviewed" will be stale after this review; the author updates it.

## Outcome

**Corrections required.**

Finding 1 is material: the P-2026-07 COI mark changes a count of major concerns if the sale is not recorded. Findings 2–5 are non-material. All mandatory reading was completed. The Tencent sale question and the P-2026-08 repository stay unresolved by me. I could not see the maintainer's decision card.
