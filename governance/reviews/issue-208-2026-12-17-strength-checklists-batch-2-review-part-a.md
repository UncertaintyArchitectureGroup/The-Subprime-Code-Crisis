# Issue #208 AC-5 (strength checklists, batch 2): independent review, part A

- **Reviewer model ID:** claude-sonnet-5-5. I am not claude-opus-5-5 (drafter) or claude-fable-5-2 (records).
- **Date:** 2026-12-17
- **Reviewed head:** 49ec380, branch `issue-208-checklists-batch-2`. **Base:** 6c7cc2e, the head of PR #213 (based on main 46e6dde).
- **Worktree:** `/tmp/rvb2a`, read-only. Nothing was edited, committed, pushed or commented.
- **Statements about the maintainer's decisions** (decision-card quotes in the rubric, status-model and work record) are the author's unverified statements. I could not see the project thread.

## Start-of-work declaration

- **Role:** independent-reviewer, working under the role-scoped reading rule of `AGENTS.md`.
- **Active issue:** #208, AC-5, batch 2. The live master plan is #143. Scope approval is as stated in the work record, which I cannot verify.
- **Primary flow:** adding a `## Source strength` checklist to `Verified` briefs, under the `governance/status-model.md` paragraph "Source strength checklist". It does not trigger Flow D unless it shows a finding to be wrong.
- **Files in scope:** six briefs under `evidence/primary/`, Source IDs P-2026-01, P-2025-10, P-2025-12, P-2026-02, P-2023-01, P-2025-01.
- **Review type:** source-fit and mark review. No new evidence review or integration audit is required of this change. Content synchronization was assessed by the author; I checked the CHANGELOG, memory and work-record statements.
- **Independent reviewer available:** yes (this session).
- **Substantive-change discussion:** not triggered, unless a finding below shows a brief's existing finding to be wrong. None does.

## What I read in full, first line to last

- `AGENTS.md` (1–511).
- `DOCTRINE.md`.
- `GLOSSARY.md`.
- `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`.
- `.claude/skills/independent-review/SKILL.md`. The `validator-pitfalls` skill text was given in the task.
- `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md`, *Source strength rubric*, lines 454–599 (heading to the next `## `).
- `governance/templates.md`, *Source strength checklist*, lines 88–112.
- `governance/status-model.md`, the whole file, including the paragraph "**Source strength checklist.**".
- The six `evidence/SOURCES.md` rows of my sources (printed whole).
- The implementation record and the work record.
- The `CHANGELOG.md` and `governance/memory.md` diffs.
- Each of the six briefs from first to last line, including the historical blocks of P-2026-01: lines 1–634, with the `<details>` blocks.
- I also read the P-2026-03, P-2025-11, D-2025-11, P-2024-07 and P-2026-18 briefs and `research/hypotheses/nodes/COD.md` lines 262–276, only to check cross-references and consistency.
- `CONTRIBUTING.md` was not read, because no PR is opened by this session.

Nothing mandatory was read in part.

## Commands and originals

- `git diff 6c7cc2e 49ec380 --stat`, and a Python `difflib` comparison of each brief with `git show 6c7cc2e:<path>`.
  - Each of the six has 0 removed lines and exactly one contiguous insertion: +85, +48, +52, +45, +42, +36 lines.
  - `git diff --check` is clean.
- A script over each new section:
  - exactly one `## Source strength` heading per brief;
  - the template's ten items present and in order;
  - no `Strong`, `Moderate` or `Weak` word in any section;
  - every mark is one of the allowed values.
- `python3 -m tools.repository_validator` → "Repository contract passed."
- `python3 -m tools.evidence_state_check` → "Evidence-state integrity passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` → fresh.
- `python3 tools/claim_check.py <brief> --sections "Source strength" --source <pdftotext -layout text>` (E7), run only on the new section:

| Brief | Text SHA-256 (as printed by the tool) | Quotes | Numbers |
| --- | --- | --- | --- |
| P-2025-12 | `595a784bdce1e720879e9e7786ec0cf343b3428c763a5b409039877a8f2c700b` | 0 found | 28 found, 0 not found |
| P-2026-02 | `f6222aa2ef0467b2b4c120c39b268fa05cacb3f123fb6ba6da6add643269da3d` | 1 found | 11 found, 0 not found |
| P-2023-01 | `08c199888b2e44c92b8f54546711e88449d8786fbd3037ec3b20bcd41aabc5a1` | 0 found | 23 found, 2 not found |
| P-2025-01 | `c0e72494fed7ea27eb14697657d900a2c8645b70683e1f9066bb57ebc9b513b0` | 0 found | 15 found, 3 not found |

  - Not found, P-2023-01: `70` is the brief's derived 2×35; `−11` is printed in the paper as `[-0.11, 0.25]`.
  - Not found, P-2025-01: `0.013`, `0.394` and `0.188` are not in the paper. They are in the public GitHub README at the pinned commit `7ff2d76…`, which I opened. It prints `0.188`, HC3 `(0.013, 0.394)`, anonymised data and regression code.
  - Not checked: P-2026-01 and P-2025-10, because no original text was available.
- Originals opened by `curl` on 2026-12-17:
  - arXiv:2511.04427v3 PDF, SHA-256 `9ad060acc8f3321e883fcf63928bfeac4a58be3ea4dce7986d6f59464c334da9`.
  - arXiv:2601.13597v2 PDF, SHA-256 `b6a59f6989710c6ed67e4b0bf8c69eac1bed600aa481d246789a426d00c9819a`, which equals the SHA recorded in the brief.
  - arXiv:2302.06590v1 PDF, SHA-256 `60d9bbb58e67a3ba5c5df28926227994086baa9767c0b0f4bc61b11035c15a9c`. For Figure 6 I rendered page 17 and read the histogram bar heights.
  - arXiv:2507.09089v2 PDF, SHA-256 `e34c776c8fd1bf644a549f082f9b4e01190e5c22c9da2226fae6d1b5fb62d7ac`.
  - The two Google Cloud blog posts of P-2025-10 (HTML).
- Not opened (refused once, not circumvented):
  - `www.nber.org` (P-2026-01): HTTP 403 from the proxy.
  - `services.google.com` (P-2025-10 report PDF): HTTP 403.
  - `metr.org` (the P-2025-01 author report and FAQ): HTTP 403. The paper itself, on arXiv, was opened.

## Table of the six briefs

Marks are in the template's item order: Selection / Confounding / Measurement / Precision / Conflict of interest / Transparency. M = Major, m = Minor, N = No concern.

| Source ID | Original opened | My design class | My marks | Majors (mine; author's) | Verdict |
| --- | --- | --- | --- | --- | --- |
| P-2026-01 | No (nber.org 403) | (a) quasi-experimental; (b) quasi-experimental (interrupted time series); (c) descriptive | (a) M / m / m / N / M / m; (b) M / M / m / m / M / m; (c) M / M / m / M / M / m | (a) 2; (b) 3; (c) 4; same as the author | Finding 1 (material), Finding 5. Marks otherwise agreed. |
| P-2025-10 | Report PDF no (services.google.com 403); both Google Cloud blog posts yes | descriptive (survey) | M / M / M / m / m / M | 4; same | Agreed |
| P-2025-12 | arXiv v3, yes | (a) quasi-experimental; (b) observational with controls | m / (a) m (b) m / m / (a) N (b) N / m / N | (a) 0; (b) 0; same | Agreed |
| P-2026-02 | arXiv v2, yes | quasi-experimental | m / m / m / N (AF), m (IF) / m / N | 0; same | Agreed |
| P-2023-01 | arXiv v1, yes | randomised | m / N / m / m / M / M | 2; same | Agreed. Finding 4 is non-material. |
| P-2025-01 | arXiv v2 and the GitHub README, yes; metr.org no | randomised | m / N / m / m / **m** / N | 0; same count | Finding 2 (non-material mark difference) |

Where I differ from the author:
- **P-2025-01, conflict of interest:** `No concern` becomes `Minor concern`. This is Finding 2. It changes no count and no class.
- **P-2026-01, precision (b):** the mark `Minor` is unchanged, but the stated reason is wrong. This is Finding 1.
- Nothing else differs.

Per-result bullet (item 4):
- The trigger is met for P-2026-01 (three designs) and P-2025-12 (two designs). In both, the last bullet gives a class and a count per result, equal to the marks.
- For P-2026-02 the Precision item splits AF (`No concern`) from IF (`Minor concern`). The last bullet gives one class and "no major concerns", which equals both results' counts.
- The other three need no per-result marks beyond what they give.

Item 6: no section states a strength, and none decides an E3 cap. Item 5: see Findings 5 and 6.

## Confirmed facts, by brief

**P-2026-01 (original not opened).** Every quoted fact in the section traces to the brief:
- Table 6 standard errors, the derived intervals −0.8 to 18.8 and 14.1 to 25.5, and OA6 sample sizes.
- The sensitivity values 97.2% and 85.5%.
- Cover funding, the Microsoft disclosures, Microsoft-supplied tool-use information and the 134-page paper.

The mark in the section for "(c) interval not stated" and "(b)" rests on silence of the brief, with "original not opened" recorded. The rubric's *Major* for the unstated precision of (c) therefore follows.

Product claim: the P-2024-07 brief does record developers paying $10 a month after a trial (§2.2, *Treatment* bullet). The D-2025-11 brief does record "GitHub sells Copilot code review". The P-2024-07 brief also records that Copilot "was built collaboratively between OpenAI and Microsoft/GitHub" and lists "Microsoft Corporation and GitHub Inc." as the tool's vendor. So the Microsoft-to-seller link exists in a registered source (see Finding 5).

Marks I agree with and why:
- **(a) selection `Major`.** A judgment, not forced by the rubric. It is supported by the brief's own words "adoption/trace selection … remain material", the pre-period positive-outcome requirements, and the headline falling 153.2%→97.2% when the activity-span restriction is removed. It also matches the 2026-12-12 `M` for the same source in `research/hypotheses/nodes/COD.md`.
- **(a) transparency `Minor`.** This follows the standing convention stated in `COD.md` ("public inputs with code or labels not stated in the brief are `m`").
- **Class (a) and (b).** Both are judgment calls (matched event study; interrupted time series), flagged by the drafter. No class choice changes a derived value: (b) has three majors, so it is `Weak` under rule 2 either way.

Sensitivity for AC-7: (a) selection is outcome-determinative for COD-1. With it at `Minor`, (a) would have one major and could derive `Moderate`. I find `Major` supported, and the maintainer or the blind rating should still weigh it.

**P-2025-10.** The section's claims match the brief line by line. I opened the two blog posts. They contain "nearly 5,000", "over 100 hours of qualitative data" and the 90%/80%/30% figures, and they say nothing about what Google sells in coding tools. That supports the drafter's statement that no registered source records what Google sells, so `Minor` is the rule's mark. The brief's own line "Google sells AI coding tools" (Limitations) is unsourced, and the section says so.

**P-2025-12.** Confirmed in the original:
- Table 2 prints `0.2644 (0.0511)`, `0.3481 (0.0538)` and lines added `0.2514 (0.1063)`, `±13.7%`, under the head "Estimate (Std. Error)".
- Table 3 prints `−0.718 (0.098)` and `−0.588 (0.092)`, Sargan p 0.248/0.141/0.633/0.639 and AR(2) p 0.734/0.438/0.393/0.330.
- Acknowledgments on p. 11: NSF, research awards from Google and the Digital Infrastructure Fund for Vasilescu's and Agarwal's work, and Google Cloud credits.
- No conflict-of-interest statement.
- The Zenodo package in the Data Availability statement.
- All five authors at Carnegie Mellon.

Implementation-record point 5 is also true: Table 2 prints `***` on every row, including the two rows the text calls insignificant.

**P-2026-02.** Confirmed in the original:
- Table 2 coefficients, standard errors and significance stars as the section describes them.
- The paper has five pages and no acknowledgments or funding text.
- The replication package URL is in the abstract.
- Authors are at CMU.
- §3.1 and §3.3 content.

**P-2023-01.** Confirmed in the original:
- Affiliations: Microsoft Research and GitHub Inc.
- Microsoft Research Ethics Review Board approval.
- 55.8%, CI [21%, 89%] and success-rate CI [−0.11, 0.25].
- The willingness-to-pay question (Figure 8 paragraph).
- No acknowledgment, funding, conflict or availability statement anywhere in the text.
- Figure 6's bar heights fit about 35 per arm.

**P-2025-01.** Confirmed in the original:
- $150/hour.
- C.3.3: 7+6 unfinished and 24 dropped issues, with the 42%/21%/21% subset slowdowns.
- G.6: three developers excluded.
- C.3.4: 27 imputed issues.
- D.2: HC3 intervals by default.
- §5 Acknowledgments thank people only and name no funder.
- No conflict-of-interest statement and no data link in the paper.
- The public README at the pinned commit confirms the transparency mark.

## Findings

### 1. Material. P-2026-01, Source strength, Precision item (b): the brief does record standard errors for the pooled async row

**File and text** (`evidence/primary/2026-writing-code-vs-shipping-code.md`, lines 313–316 of the section):

> (b) Minor concern. Standard errors are clustered by developer (Section 5), but the agent-authored estimates and their standard errors are not stated in the brief; original not opened on 2026-12-17 (the publisher host was refused by the proxy).

**Problem:**
- The brief's own Table 6 (line 234) prints the pooled async row with standard errors (75.3, 3.5, 2.4, 3.4, 0.3).
- Line 236 says the missing async release estimate is missing because releases cannot be separated into agent and human authorship. That implies the other async cells are the agent-authored outcomes.
- "Not stated in the brief" is therefore unsupported and probably false.
- I cannot confirm from the brief alone that the async row is the interrupted-time-series estimate (b), and the original is not opened.
- The mark does not change (`Minor` stays, the count stays 3), but a false statement about the brief is a material error under the review rules.

**Exact fix:** replace the sentence with:

> (b) Minor concern. Standard errors are clustered by developer (Section 5). Table 6 prints standard errors beside the pooled async row, for example commits 60.7 (2.4) (PDF35), but the brief does not say that this row is the agent-authored interrupted-time-series estimate; original not opened on 2026-12-17 (the publisher host was refused by the proxy), so the mark stays at Minor concern.

### 2. Non-material. P-2025-01, Source strength, Conflict of interest: mark should be `Minor concern`

**File and text** (`evidence/primary/2025-metr-experienced-developer-productivity.md`, lines 175–180 of the file):

> - Conflict of interest: No concern. Funding: METR describes itself as a donation-funded nonprofit (author report FAQ); the paper's acknowledgments identify assistance, not a vendor grant. A conflict-of-interest statement is not stated: none appears in the paper … No vendor or sponsor link is visible.

**Problem:**
- The paper (v2) has no funding statement. Its §5 thanks participants, reviewers and staff and names no funder, which I confirmed.
- "Donation-funded nonprofit" is a self-description of the organisation, taken from a companion page. I could not open that page (metr.org 403). It is not a funding statement for this study.
- The rubric says no funding or conflict statement is `Minor concern`.
- The same producer's follow-up (P-2026-03) is marked `Minor` for the same absence, so the standard is not applied evenly.
- The count of majors (0) and the class (randomised) do not change.
- The implementation record table lists this cell as `N`.

**Exact fix:** replace the bullet with:

> - Conflict of interest: Minor concern. Funding and conflicts of interest are not stated for this study: the paper's §5 Acknowledgments thank participants, reviewers and staff and name no funder, and no conflict-of-interest statement appears in the paper (read in the original on 2026-12-17, v2 PDF, §5; not recorded elsewhere in this brief). The author report FAQ describes METR as a donation-funded nonprofit (author report FAQ, read 2026-10-20; not reopened on 2026-12-17, metr.org refused by the proxy); that describes the organisation and is not a funding statement for this study. No vendor or sponsor link is visible.

Also change the P-2025-01 row of the implementation record table: Conflict of interest `N` becomes `m`.

### 3. Non-material. Implementation record, Open points, point 1: inaccurate about the marks of P-2026-01

**File and text** (`governance/reviews/issue-208-2026-12-17-strength-checklists-batch-2-implementation.md`, point 1):

> Items that needed the original say "not stated in the brief; original not opened on 2026-12-17" and carry the rubric's mark for an unstated item. They can only fall when the original is read.

**Problem:**
- P-2026-01 transparency and its (b) precision say "not stated in the brief; original not opened" but are `Minor`, not the rubric's `Major` for an unstated item. They keep `Minor` because the brief records part of the item, and the standing `COD.md` convention gives `m` where public inputs are recorded but code or labels are not.
- P-2025-10's precision is also `Minor`, because intervals are reported with widths not recorded.
- Those marks could rise as well as fall when the original is read.
- The statements in the CHANGELOG and memory entries that three originals were not opened are accurate.

**Exact fix:** replace those two sentences with:

> Items that needed the original say "not stated in the brief; original not opened on 2026-12-17". Where nothing about the item is recorded they carry the rubric's mark for an unstated item (`Major concern`). Where the brief records part of the item (P-2026-01 transparency and (b) precision, and P-2025-10 precision) the mark is `Minor concern`. Reading the original can move any of these marks up or down.

### 4. Non-material. P-2023-01, Selection: locator for the five incomplete setups, and the "35 per arm" reading

**File and text** (`evidence/primary/2023-copilot-task-productivity.md`, lines 156–158):

> … and five assigned to treatment did not finish tool setup (Results, first paragraph); the time estimate conditions on completion.

**Problem:**
- The five who did not finish setup are in the *Study Design* paragraph of the paper, not in the first Results paragraph.
- The paper's sentence on completers reads "Thirty-five developers from both the treated and control groups completed the task and survey", which can be read as 35 in total.
- The brief's table (line 134) and the section both take it as 35 per arm (hence "70" and "10 of 45, 15 of 50"). The Figure 6 bar heights fit about 35 per arm. I recorded this as the reading that holds, not as a stated fact of the paper.

**Exact fix:** replace the clause with:

> … so 10 of 45 treated and 15 of 50 controls are not in that set (Results, first paragraph; the paper's sentence "Thirty-five developers from both the treated and control groups completed the task and survey" is read as 35 per arm, which the Figure 6 histogram heights fit), and five assigned to treatment did not finish tool setup (Study Design); the time estimate conditions on completion.

### 5. Non-material. P-2026-01, Conflict of interest: name the registered record that ties Microsoft to the Copilot vendor

**File and text** (`evidence/primary/2026-writing-code-vs-shipping-code.md`, the last sentence of the Conflict of interest bullet):

> Judgment: a vendor link through the data source and the authors' disclosed Microsoft roles, to a company that sells AI coding tools of the kind the study evaluates.

**Problem:**
- The two cited briefs establish that GitHub sells Copilot and Copilot code review. The data and disclosures are about Microsoft.
- The link between the two is recorded in the P-2024-07 brief, which says Copilot "was built collaboratively between OpenAI and Microsoft/GitHub" and lists "Microsoft Corporation and GitHub Inc." as the tool's vendor. The section does not cite that.
- The mark is right. Without the citation the chain from "Microsoft" to "sells" is implicit.

**Exact fix:** end the bullet with:

> Judgment: a vendor link through the data source and the authors' disclosed Microsoft roles, to Microsoft and GitHub, which the P-2024-07 brief records as the vendor of Copilot ("built collaboratively between OpenAI and Microsoft/GitHub"), a company that sells AI coding tools of the kind the study evaluates.

### 6. Non-material. P-2025-12 and P-2025-10, Conflict of interest: "the brief says Google sells AI coding tools"

**Problem:**
- Both sections correctly record that the brief says Google sells AI coding tools but no registered source does. I found no registered source that records it either, so `Minor concern` stands, in line with the P-2026-02 precedent in `2026-agarwal-spec-driven-development-practice.md`.
- This is not a defect of the sections. It is the open point the implementation record already lists (point 3).
- One consequence is worth a line: the brief's unsourced sentence in *Limitations* (P-2025-10 line 258; P-2025-12 line 282) is stronger than the section.

**Exact fix:** none required in this batch. To resolve it later, register a source on Google's products, or change the *Limitations* sentence in a separate Flow D change.

## Other checks

- **Outside the new section.** No change in any of the six briefs: pure insertion, verified by script.
- **Placement.** Each section sits where comparable briefs carry it: after the hypothesis cards, calculations or design section, and before "What the source does not establish" or "Limitations". In P-2026-01 it sits before the historical blocks.
- **Strength and E3.** No section states a strength or decides an E3 cap.
- **"Not stated" wording.** No section asserts that there is no funding or no conflict. P-2023-01 writes that the paper has no funding, acknowledgement or conflict statement and says where it looked, which I confirmed to be true.
- **CHANGELOG, newest #208 entry.** Accurate for my six briefs: "No finding, state, matrix row or verdict changes. For three of them the original could not be opened, and the items that needed it say so." P-2026-01 and P-2025-10 qualify.
- **`governance/memory.md`, newest line.**
  - "32 briefs still lack a checklist" is correct. My script counts 32 of 89 briefs under `evidence/` without the heading (28 `Verified`, 3 `Needs re-verification`, 1 `Not started`).
  - "P-2026-01 now has two major concerns for its GitHub estimates" is correct for (a).
  - "three originals not opened" is correct.
- **Implementation record table.** All six rows match the briefs, except the P-2025-01 conflict-of-interest cell (Finding 2).
- **Open points 2, 4, 5 and 6.** Accurate for my briefs. Point 2's claim that `COD.md` has P-2026-01 as "observational with controls, conflict of interest minor" is correct (lines 262–268). Point 3's Google rows are correct.
- **Work record.** `independent_review = "Review unavailable"` is a placeholder and is not a finding, as the task states. Surfaces and the changelog decision are consistent with the diff. I did not check the other six briefs (part B).
- **Registry.** Registry rows, states and dates are unchanged in the diff.

## Outcome

**Corrections required.** There is one material finding (Finding 1, a statement about the brief that its own table contradicts). The other five findings are non-material. Fix them in the same correction, or the maintainer may accept them as recorded limits.

After the corrections, a repeat review needs to check only these touched passages:
- the P-2026-01 Precision (b) and Conflict of interest text;
- the P-2025-01 Conflict of interest bullet and its row in the implementation record;
- the P-2023-01 Selection bullet;
- point 1 of the implementation record's open points.

Part B (the other six briefs) is outside this report.
