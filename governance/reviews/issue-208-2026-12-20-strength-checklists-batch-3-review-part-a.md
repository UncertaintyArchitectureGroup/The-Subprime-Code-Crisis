# Issue #208 AC-5 (strength checklists, batch 3): independent review, part A

- Reviewer model ID: claude-sonnet-5-5 (not claude-opus-5-5, who drafted the checklists, and not claude-fable-5-2, who wrote the records). Date: 2026-12-20.
- Reviewed head: af6cb88 (branch issue-208-checklists-batch-3). Base: main 125754c. The worktree /tmp/rvb3 was read-only. `git status --short` was clean after my runs.
- Author's notes: I had none. What the maintainer decided comes only from the rubric text, the author's record and the brief's task text. I could not verify it.

## Start-of-work declaration
- Role: independent-reviewer, working under the role-scoped reading rule in AGENTS.md.
- Issue: #208, AC-5, batch 3. The approval of #208 is recorded in the work record as a maintainer statement. I could not check it, and it is the author's unverified statement.
- Master plan: #143, not opened (no network access to it).
- Flow: independent review of a mechanical addition under the "Source strength checklist" paragraph of `governance/status-model.md`. This is not a source Flow A–E.
- Scope: four briefs, P-2023-02, P-2024-01, P-2025-07 and P-2025-09. The content synchronization assessment is not required of me.
- Independent reviewer available: yes (me). Substantive-change discussion triggered: no.

## Read in full, first line to last
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`.
- `governance/independent-review.md`, `governance/status-model.md`.
- `governance/hypothesis-evaluation.md`, section *Source strength rubric* (lines 454–599, heading to the next `## `).
- `governance/templates.md`, section *Source strength checklist* (lines 88–112).
- The implementation record `governance/reviews/issue-208-2026-12-20-strength-checklists-batch-3-implementation.md` and the work record `governance/work-records/2026-12-20-issue-208-strength-checklists-batch-3.toml`.
- Each of the four briefs, every line.
- The registry rows of my four sources, and of P-2024-02, M-1984-01 and S-2025-01 (`grep` of `evidence/SOURCES.md`). I did not read the whole registry file.
- Also read: the diff of `CHANGELOG.md` and `governance/memory.md`, and the batch-2 checklists of P-2025-dora and Faros, as precedent for the same rubric.

## Commands, scripts and originals used
- `git diff 125754c af6cb88` and `--name-only`.
- `/tmp/chk_rvA.py`, which compares each brief with `git show 125754c:<path>` using difflib.
- `/tmp/qchk_rvA.py`, which checks that every quoted string in each new section occurs in the rest of the brief.
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- RI `verify`: "Repository Intelligence context is fresh." I did not run the Repository Gate.
- `curl -sL`, once per URL, with the default User-Agent. All five URLs were refused by the proxy with HTTP 403 and no file was downloaded: www.mckinsey.com, survey.stackoverflow.co/2024/ai, survey.stackoverflow.co/2024/methodology, www.cloudzero.com and www.deloitte.com. I did not try to get around the refusals.
- `tools/claim_check.py`: not checked, because no original text was available.
- SHA-256 of the four briefs at the head:
  - P-2023-02: `7397488d…932a30c`
  - P-2024-01: `265a9e1b…1516`
  - P-2025-07: `16241fbb…6343a5`
  - P-2025-09: `c1bd1661…ddd5`

## Per-brief table

| Source ID | Original opened | Design class (mine) | My marks (Sel / Conf / Meas / Prec / COI / Transp) | Majors | Matches the record's marks and count? | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| P-2023-02 | No (proxy refusal) | quasi-experimental, as the nearest class (see F5) | M / M / m / M / m / M | 4 | Yes | Wording corrections F1, F3 |
| P-2024-01 | No (proxy refusal) | descriptive (survey) | M / n/a / m / M / m / m | 2 | Yes | Accepted, with F4 and F5 |
| P-2025-07 | No (proxy refusal) | descriptive (survey) | M / n/a / M / M / m / M | 4 | Yes | Wording correction F2 |
| P-2025-09 | No (proxy refusal) | descriptive (survey) | M / n/a / m / M / m / m | 2 | Yes | Accepted, with F4 and F5 |

None of the four originals was opened, so no marked fact was confirmed against an original. Every fact in the four sections was checked against the rest of its brief. Every quoted string except the rubric phrase "of the kind" occurs verbatim in the brief, and every cited locator heading exists. Facts the sections take "from the original" are only the statements "original not opened", which my own run confirms for all four hosts.

## Checks 1–6 and the additional points
1. **Diff.** The script shows exactly one pure insertion in each of the four files, and no deletion or replacement. The inserted block starts with `## Source strength`. The ten template items are present, in order, with allowed values. The section sits after the findings and before the limits or interpretation headings. That placement matches the batch-2 briefs, which put it before the "What the source does not establish" and "Limits" sections.
2. **Sentence check.** Every number and quote matches the brief. The examples are 28,142 and 36,328, 65,437 and 185 countries, 2,773 and 14 countries, the 45% against 43% discrepancy, and 500 respondents. "Not stated" always names the place looked (the brief, and "original not opened on 2026-12-20"). Nothing asserts that there is no funding, no conflict or no difference. The two exceptions are F1 and F2.
3. **Mark re-derivation.**
   - Conflict of interest: I agree with `Minor concern` for all four. For each, a vendor link is visible but no registered source shows a product "of the kind" the study evaluates. This is a sensitivity, not a disagreement: a different reading of "of the kind" would raise a count by one. For CloudZero, a Major reading is available because the vendor sells AI-spend tooling and the report concludes there is a need for cost visibility. For McKinsey, a Major reading is available because the article recommends services McKinsey sells. I did not use these readings, because the maintainer's wording is "tools of the kind studied" and no tool is studied. The drafter already flagged both as open points.
   - Precision: all four are `Major concern`. The brief records no measure, or records that none is available.
   - Selection, transparency and measurement: I agree with each mark.
   - No differences in any count or class.
4. **Several results.** Not triggered. Each brief has one relied-on result type, and the last bullet gives one class and one count.
5. **Product claims.**
   - P-2023-02: "sells implementation advice" is in its own brief, with no locator in the article. I could not check it against the article.
   - P-2024-01: "commercial AI/community products" is in its own brief (Interpretation and placement).
   - P-2025-07: "publisher sells cloud-cost tooling and markets it alongside the report" is in its own brief.
   - P-2025-09: "Consulting interests" is in its own brief.
   - No other registered source is cited for any of them, and the registry has no D- page for McKinsey, Stack Overflow, CloudZero or Deloitte.
   - Two extensions go beyond the brief (F1, F2).
6. **No strength or cap.** The four sections state no `Strong`, `Moderate` or `Weak` for any hypothesis and decide no E3 cap.
- **(a) `Not applicable` for confounding.** The template and rubric allow the value for every study item, but neither says when it applies. The rubric's "Other items" bullet says that where the source does not say "what else changed" the item is `Major concern`. A strict reading therefore gives `Major concern` and raises each count by one: P-2024-01 to 3, P-2025-07 to 5 and P-2025-09 to 3. The record's open point 4 states this correctly. I accept `Not applicable` for single-time shares with no effect claim. Earlier briefs that used `Major concern` for confounding (DORA 2025 cross-sectional associations, Li's interviews, Cihan's before/after) report effects or associations. The shares here do not. A survey without a comparison derives `Weak` under rule 3 either way, so no derived strength changes. The maintainer should settle the gap in the rubric. This is not a finding against the author.
- **(b)** Both registry rows are as the record says. P-2024-02 is `Brief in progress` / `Not started` / `—`, and M-1984-01 is `Needs re-review` / `Needs re-verification` / `—`. Neither file is in `git diff --name-only`.
- **(c)** None of my four sections cites a registered company page, so there is no `Current use` to check.

## Implementation record, CHANGELOG and memory
- The table rows for my four sources match the briefs: the marks, the counts of 4, 2, 4 and 2, and "original not opened (refused)", which I reproduced.
- The CHANGELOG entry is accurate for my four briefs. "Nothing else in the briefs changes" and "no matrix, strength or verdict changes" both hold; the diff has no `report/` or register file.
- The memory line is accurate for my four briefs. Its statement that P-2024-02 and M-1984-01 "get no checklist under #208" goes beyond the record, which says only that the status-model paragraph does not cover them. This is minor and outside my four briefs.
- Record open points 2 and 3 have the imprecisions in F4.

## Findings

**F1 (material: a statement the brief does not support).**
- Location: `evidence/primary/2023-mckinsey-developer-task-study.md`, the conflict-of-interest bullet.
- Text: "Whether advice on implementing AI coding tools counts as a service "of the kind" is open for the maintainer."
- Problem: the brief records only "implementation advice". It does not say that the advice is for AI coding tools.
- Exact fix: replace with "Whether implementation advice, of which the brief does not say what it implements, counts as a service "of the kind" the study evaluates is open for the maintainer."

**F2 (material: a statement the brief does not support).**
- Location: `evidence/primary/2025-cloudzero-ai-budget-intentions.md`, the conflict-of-interest bullet.
- Text: "The source-author interpretation, a "need for cost visibility/optimization", is what such tooling offers; whether that counts as "of the kind" is open for the maintainer."
- Problem: the brief records no function of the tooling beyond "cloud-cost tooling".
- Exact fix: replace with "The brief records the source-author interpretation "need for cost visibility/optimization" and does not record what the tooling does; whether the tooling is "of the kind" the study evaluates is open for the maintainer."

**F3 (non-material).**
- Location: `evidence/primary/2023-mckinsey-developer-task-study.md`, the same bullet.
- Text: "so the product question is open and the mark is the one for an unstated conflict statement".
- Problem: it says a link is visible, then gives the no-statement rule as the reason for the mark. The reason is that no link of the Major kind is shown.
- Exact fix: replace with "so the product question is open and no link of the Major kind is shown; the mark is `Minor concern`, the rubric's mark where a funding or conflict statement is not stated and no such link is visible."

**F4 (non-material).**
- Location: `governance/reviews/issue-208-2026-12-20-strength-checklists-batch-3-implementation.md`, open points 2 and 3.
- Text 1: open point 2 says that for P-2023-02 "no registered source says what the company sells".
- Fix 1: replace with "no registered source other than P-2023-02's own brief says what the company sells (the brief says 'implementation advice')".
- Text 2: open point 3 says "McKinsey advises on implementing the tools it studied (P-2023-02)".
- Fix 2: replace with "McKinsey sells implementation advice (P-2023-02's brief; the brief does not say of what) and the article recommends training, coaching and baselining".

**F5 (non-material, no change needed).**
- Brief and location: P-2023-02, the Design line, with the record's open point 6.
- Comment: "quasi-experimental" is the nearest rubric class to a recorded assisted-versus-unassisted comparison whose assignment is not recorded. It is not supported by a recorded identification strategy.
- Consequence: classing it "descriptive" would change nothing, because 4 majors derive `Weak` under either class.
- Request: the maintainer should confirm the class when the cluster next rates this source.

No finding changes a count or a class on my marks. F1 and F2 are material only under the rule that a statement the brief does not support is material.

## Outcome
**Corrections required** (F1 and F2 are material; F3, F4 and F5 are non-material). After the fixes, a repeat review needs to check only the two edited bullets and the record text.
