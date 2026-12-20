# Issue #208 AC-5 (strength checklists, batch 3): second independent review (short check)

- Reviewer model ID: claude-sonnet-5-5. Date: 2026-12-20.
- Reviewed head: aa86733 (branch issue-208-checklists-batch-3). Previous reviewed head: af6cb88. Base: main 125754c.
- Model independence: the checklists were drafted by claude-opus-5-5 and the records and corrections written by claude-fable-5-2. I run on the first reviewers' model (claude-sonnet-5-5), in a separate session. Model diversity is therefore the same as in the first review.
- Statements about the maintainer's decisions come from the author's records and the rubric text. I could not verify them.
- I did not fetch any original and used no network. `tools/claim_check.py`: not checked, because no original text was in scope for this diff.
- I worked read-only in /tmp/rvb3b. Commands that could write ran on a copy, /tmp/rvb3b_copy. `git status --short` in /tmp/rvb3b is clean.

## Start-of-work declaration
- Role: independent-reviewer, working under the role-scoped reading rule in `AGENTS.md`.
- Issue: #208, AC-5, batch 3. The master plan is #143, not opened (no network). The scope approval is the author's unverified statement.
- Flow: repeat review of a mechanical addition under the status-model paragraph "Source strength checklist". No source Flow A–E is selected.
- Sources in scope: P-2023-02, P-2025-07, P-2025-08, P-2025-06, P-2026-06, P-2025-05 (the six briefs touched by the correction diff). P-2024-01 and P-2025-09 are untouched by this diff.
- Evidence review and integration audit: neither is re-run.
- Content synchronization: covered by the work record and the first review.
- Independent reviewer available: yes. Substantive-change discussion triggered: no.

## Read in full, first line to last
- `AGENTS.md` (511 lines, two pages), `DOCTRINE.md`, `GLOSSARY.md` (two pages), `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`, `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md`, the whole section *Source strength rubric* (lines 454–599).
- `governance/templates.md`, section *Source strength checklist* (lines 88–112).
- `governance/status-model.md`, the paragraph beginning "**Source strength checklist.**" (line 74), read in full.
- Part A and part B of the first review, whole.
- The implementation record and the work record, whole.
- The whole diff `git diff af6cb88 aa86733` for evidence, the implementation record and the work record. I also read the `CHANGELOG.md` and `governance/memory.md` diffs against 125754c.
- Each of the six touched briefs, every line: P-2023-02, P-2025-07 (CloudZero), P-2025-08, P-2025-06 (Menlo), P-2026-06, P-2025-05 (GitClear).
- I did not read the P-2024-01 and P-2025-09 briefs. The correction diff does not touch them, and I rely on the first review for them.
- Nothing mandatory was read in part.

## Commands and results
- `git diff af6cb88 aa86733` and `git diff --stat 125754c aa86733`.
- `/tmp/rvb3b_scripts2/ins.py`, run with `python3 -I`. For each of the 8 briefs it compares `git show 125754c:<path>` with head (difflib).
  - Each brief has exactly one pure insertion and 0 lines removed or changed.
  - Each insertion contains one `## Source strength` heading.
  - Line counts of the insertions: 53, 40, 44, 44, 64, 60, 51, 102.
- `/tmp/rvb3b_scripts2/fx.py`. After normalising whitespace, it checks the reviewers' exact replacement texts against the briefs and the record. All 19 checks returned OK.
- Run on the copy:
  - `python3 -m tools.repository_validator`: "Repository contract passed."
  - `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
  - `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "Repository Intelligence context is fresh."
  - `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 125754c --head aa86733`: "Repository Gate passed."
  - `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- SHA-256 prefixes of the six touched briefs at the head:
  - P-2023-02: `4b3de76c2a7a809c…`
  - P-2025-07: `46334d1878563cc5…`
  - P-2025-08: `8fc54f47cb536fc4…`
  - P-2025-06: `06a6465134f43f00…`
  - P-2026-06: `ea5eae1606b26323…`
  - P-2025-05: `060d2fbb93c8e479…`

## 1. Fixes of the first review
| Fix | Place | Status |
| --- | --- | --- |
| A-F1 (material) | P-2023-02 conflict of interest, last sentence | Applied exactly. |
| A-F2 (material) | P-2025-07 conflict of interest | Applied exactly. |
| A-F3 | P-2023-02 conflict of interest | Applied exactly. Line wrapping differs, and one line is long. |
| A-F4 | Record open points 2 and 3 | Applied exactly. |
| A-F5 | none | No change was asked for and none was made. |
| B-F1 (material) | P-2025-08 conflict of interest | Applied exactly. |
| B-F1, record part | Record open point 2 | Applied, with the wording of A-F4 added. P-2025-08 and P-2023-02 are removed from the list. |
| B-F2 (material) | P-2025-08 Source kind, Design, Confounding, Precision and last bullets | Applied exactly. |
| B-F2, record part | Record table row for P-2025-08 | Applied: Confounding "(a1) n/a; (a2) M; (b) M" and majors "(a1) 2; (a2) 3; (b) 3". |
| B-F2, open point 4 | Record open point 4 | Applied with a difference. The reviewer said to drop P-2025-08 (a). The record keeps "P-2025-08 (a1)", and the brief does mark (a1) `Not applicable`. This is accurate, and I accept it. |
| B-F3 (material) | P-2025-06 Confounding and last bullet | Applied exactly. |
| B-F3, record part | Record table row, open point 4 | Applied. The row reads "M … 4", and P-2025-06 is dropped from open point 4. |
| B-F4 | P-2025-06 conflict of interest | Applied exactly. |
| B-F5 | P-2026-06 precision (a) | Applied exactly. |
| B-F6 | Record | Applied. Table, open points and "(per the P-2025-04 brief)" are in. |
| B-F7 | P-2025-05 "Cites own sources" | Applied exactly. |

## 2. Added or changed sentences in the six briefs
- Every fact, number and quote matches the rest of its brief. The checked items:
  - 88%, 39% and about 6%, with their locators (p 3, p 10 and p 13).
  - 31 predictors (p 15), 1,993 respondents, 105 countries, and the fieldwork dates.
  - $37B against $11.5B, and footnote 4.
  - The Menlo quotes "A spending rise can reflect useful adoption, new applications, scale, mix or prices" (the brief's Interpretations and limitations) and "invests in the ecosystem and identifies portfolio companies".
  - The CloudZero phrase "need for cost visibility/optimization".
  - The P-2023-02 phrase "sells implementation advice" (Limits).
  - "Commercial consulting affiliations and recommendations" (P-2025-08).
  - The P-2026-06 sentence about Figure 1: the brief already records that the figure was not inspected in two places and keeps the section "Labor demand at the frontier" as the locator.
- The cited headings exist in each brief.
- No added sentence makes a claim about a company's product that the brief does not record.
  - P-2023-02 says the brief "does not say what it implements".
  - P-2025-07 says "does not record what the tooling does".
  - P-2025-08 says "this brief records no product or service".
- "Not stated" names the place looked ("not stated in the brief", and "original not opened on 2026-12-20", with the refusal reason where given).
- No sentence says "no effect" or "no difference" for a non-significant result. "No effect is estimated" in P-2025-08 (a1) describes a share at one time, not a test result.
- One point to carry: P-2023-02 says "a producer link is visible" and, in the same bullet, "no link of the Major kind is shown". This is the reviewer's exact text under the rubric reading. Both statements stay true if the maintainer later rules that implementation advice is "of the kind". In that case the mark becomes Major and the count 5. This is a non-material observation, not a finding.

## 3. Counts after the changes
I recomputed each count from the marks in each brief.
- P-2023-02: major marks are selection, confounding, precision and transparency, so 4. The last bullet says four, quasi-experimental. ✓
- P-2025-07: selection, measurement, precision and transparency, so 4. Last bullet: four. ✓ Confounding is `Not applicable`. ✓
- P-2025-08:
  - (a1): selection and precision, so 2. The last bullet says two. ✓
  - (a2): selection, confounding and precision, so 3. The last bullet says three. ✓
  - (b): selection, confounding and precision, so 3. The last bullet says three. ✓
  - A grep shows that "(a1)", "(a2)" and "(b)" are used consistently in every bullet that distinguishes results: Source kind, Design, Confounding, Precision and the last bullet. No bare "(a)" remains in the section.
- P-2025-06: selection, confounding, precision and transparency, so 4. The last bullet says four, descriptive. ✓
- P-2026-06: (a) 5, (b) 3, (c) 3. Unchanged and equal to the marks. ✓
- P-2025-05: grey literature, no major concerns. Unchanged. ✓
- No mark change alters a design class. Derived strength is not stated anywhere. A descriptive survey is `Weak` under rule 3 with either count.

## 4. Scope
- Each of the 8 briefs differs from `git show 125754c:<path>` only by one inserted `## Source strength` block (script output above).
- `git diff --name-only 125754c aa86733` has 15 paths:
  - the 8 briefs;
  - `CHANGELOG.md` and `governance/memory.md`, unchanged since af6cb88;
  - the regenerated `governance/repository-intelligence/agent-context.json`;
  - the implementation record and the work record;
  - the two first-review files.
- No other evidence file, registry row, matrix, report text or rule changed.
- Under `governance/reviews/`, the two review files were added in `af6cb88..aa86733`, and the only other change is the implementation record.

## 5. Records
- **Implementation record.**
  - Table rows match the briefs.
    - P-2023-02: 4.
    - P-2024-01: 2.
    - P-2025-07: 4.
    - P-2025-09: 2.
    - P-2025-05: 0.
    - P-2025-08: (a1) 2, (a2) 3, (b) 3.
    - P-2025-06: 4.
    - P-2026-06: 5, 3, 3.
  - Open points 1–8 are accurate after the corrections.
  - The new section *First independent review and corrections* lists every finding and its brief. It states A-F5 as unchanged and carries the maintainer questions.
  - The statement "They agree with every design class and with every mark except two" is correct: P-2025-08 (a2) confounding and P-2025-06 confounding.
  - Its "Checks run on this head" section says only that checks "Recorded in the work record and the PR after the final commit." That is a pending note. The checks I ran are above and all pass.
- **CHANGELOG.** The newest #208 entry ("Eight `Verified` briefs … Nothing else in the briefs changes, and no matrix, strength or verdict changes") is accurate after the corrections.
- **memory.md.** The newest line is accurate: seven originals are not opened, the P-2026-06 Flow D question is open, and 22 briefs lack a checklist. Carried from the first review, non-material: the phrase "get no checklist under #208" for P-2024-02 and M-1984-01 goes beyond the record. I did not ask for a change.
- **Work record.** `independent_review = "Review unavailable"` is a non-confirming placeholder. See N1 for a comment error.

## Findings

**N1 (non-material).**
- File: `governance/work-records/2026-12-20-issue-208-strength-checklists-batch-3.toml`, comment line 6.
- Text: "# Material: four sentences the briefs do not support (P-2023-02, P-2025-07, P-2025-08) and two".
- Problem: the first review had three material findings about sentences (A-F1 on P-2023-02, A-F2 on P-2025-07 and B-F1 on P-2025-08) and two about marks (B-F2 and B-F3). Five in total, not six.
- Exact fix: replace "four sentences the briefs do not support (P-2023-02, P-2025-07, P-2025-08)" with "three sentences the briefs do not support (P-2023-02, P-2025-07, P-2025-08)".
- This is a comment in the work record, so a record-only commit can carry it.

**N2 (non-material, optional).**
- File: `governance/reviews/issue-208-2026-12-20-strength-checklists-batch-3-implementation.md`, the paragraph "Not changed: A-F5 …".
- Problem: it does not carry two interpretive differences from part B *Observations*:
  - a literal reading of the rubric's "Other items" bullet would raise counts for P-2025-05 producer authority, P-2025-08 transparency, and P-2026-06 (b) and (c) confounding;
  - the "of the kind" reading for GitClear (P-2025-05) differs from the Faros mark.
- Open point 5 already covers transparency. No count or class changes.
- Exact fix, appended to that paragraph: "Also from part B, observations 1 and 2: a literal 'unstated is Major concern' reading of the rubric's Other items bullet would raise the count by one for P-2025-05 (producer authority), P-2025-08 (transparency) and P-2026-06 (b) and (c) (confounding); if code-measurement products count as 'of the kind', P-2025-05 goes from 0 to 1."

No finding changes a count, a class or a mark. No statement is unsupported by its brief.

## Limits that carry over
- Originals were not opened, except the P-2026-06 HTML page in the first review's part B. The briefs' facts for P-2023-02, P-2024-01, P-2025-07, P-2025-09, P-2025-05, P-2025-08 and P-2025-06 are checked against the briefs only. This review opened no original.
- The width of the Figure 4 intervals of P-2026-06 is not seen. If it proves wide, the counts for (b) and (c) become 4.
- This review relies on the first review for everything the `af6cb88..aa86733` diff does not touch. That covers the P-2024-01 and P-2025-09 briefs, the P-2026-06 facts except for the precision wording, and the P-2025-05 marks.
- One model family: first review and this check ran on claude-sonnet-5-5. The model-diversity check of `governance/independent-review.md` is not part of this change.
- Questions left to the maintainer:
  - when `Not applicable` fits confounding (a strict reading gives `Major concern` and one more major concern for P-2024-01, P-2025-07 and P-2025-09);
  - the P-2023-02 design class;
  - the rubric's "of the kind" for CloudZero, Menlo, McKinsey and GitClear;
  - whether the P-2026-06 brief's silence on Figure 4 is a Flow D incompleteness.

## Outcome
**Confirmed**

- This holds for head aa86733 exactly.
- It relies on the first review (af6cb88, parts A and B) for content that the last diff did not touch.
- N1 and N2 are non-material.
- After this, only a record-only commit may follow: this review's record, the work record's `independent_review` value and comments (including the N1 fix), and the regenerated Repository Intelligence context. Any other change needs a new review.

Reviewer: claude-sonnet-5-5. Author models: claude-opus-5-5 (checklists) and claude-fable-5-2 (records and corrections).

Paths:
- /tmp/rvb3b
- /tmp/rvb3b_scripts2/ins.py
- /tmp/rvb3b_scripts2/fx.py
- /tmp/rvb3b/governance/work-records/2026-12-20-issue-208-strength-checklists-batch-3.toml
