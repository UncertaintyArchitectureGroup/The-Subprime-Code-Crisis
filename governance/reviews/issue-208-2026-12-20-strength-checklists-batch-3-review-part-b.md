# Issue #208 AC-5 (strength checklists, batch 3): independent review, part B

- Reviewer model: claude-sonnet-5-5 (Sonnet 5.5). I am not claude-opus-5-5 (drafter) or claude-fable-5-2 (record author).
- Date: 2026-12-20.
- Reviewed head: af6cb88 (branch issue-208-checklists-batch-3). Base: main 125754c.
- Worktree: /tmp/rvb3, read-only. Downloads and scripts are in /tmp/rvb3_dl_b and /tmp/rvb3_scripts_b. Commands that write ran on a copy, /tmp/rvb3_copy_b.
- Statements about the maintainer's decisions come from the author's brief and from the rubric text in the repository. I could not verify them independently.

## Start-of-work declaration
- Role: independent-reviewer, working under the role-scoped reading rule of `AGENTS.md`.
- Active issue: #208, AC-5, batch 3. The master plan is #143, and the approval statements are the author's, unverified.
- Flow: adding a source strength checklist to `Verified` briefs, under the `governance/status-model.md` paragraph "Source strength checklist". No Flow A–E source flow is selected.
- Sources in scope: P-2025-05, P-2025-08, P-2025-06, P-2026-06.
- Evidence review and integration audit: neither is re-run. I check the checklist items against the briefs and the originals.
- Content synchronization: the independent review of the work record covers it.
- Independent reviewer available: yes. I am on a model that wrote neither the drafts nor the records.
- Substantive-change discussion: may be triggered by the N/A-for-confounding and company-link questions, which are rubric gaps for the maintainer.

## Read in full, first line to last
- `AGENTS.md` (511 lines, three pages).
- `DOCTRINE.md`.
- `GLOSSARY.md`.
- `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`.
- `.claude/skills/independent-review/SKILL.md`.
- `.claude/skills/validator-pitfalls/SKILL.md`.
- `governance/independent-review.md`.
- `governance/status-model.md`.
- `governance/hypothesis-evaluation.md`, the whole *Source strength rubric* section (lines 454–599).
- `governance/templates.md`, *Source strength checklist* (lines 88–112).
- The status-model paragraph "Source strength checklist".
- The implementation record and the work record.
- The four briefs, every line including historical blocks.
- In `evidence/SOURCES.md`: the rows of my four sources, plus the P-2024-02 and M-1984-01 rows for check (b) and the D-2026-xx rows for check (c). I did not read the whole registry, only the grep-selected rows.
- I also read the Source strength sections of P-2025-04 (GitClear), P-2025-11 (Faros), P-2023-02 (McKinsey), the Linux Foundation brief and others, as precedent. I read the new CHANGELOG and memory diffs.
- Nothing mandatory was read in part.

## Commands and scripts
- `git -C /tmp/rvb3 diff 125754c af6cb88` and `--stat`.
- `/tmp/rvb3_scripts_b/diffcheck.py`, run with `python3 -I`. For each of my four briefs it compares base and head.
  - Each file has one inserted block of lines, with 0 lines removed or changed.
  - The block begins with `## Source strength` and holds ten items in the template's order.
  - The section sits after the findings and method sections and before the interpretation and limits section, as in P-2025-04.
- P-2024-02: registry row is `Brief in progress` / `Not started` / `—`. M-1984-01: `Needs re-review` / `Needs re-verification` / `—`. Neither brief file nor `evidence/SOURCES.md` appears in the diff. Check (b) holds.
- `curl -sL`, one try per URL, default User-Agent. The proxy refused six hosts with 403, and I did not work around the refusals.
  - Not opened: www.gitclear.com, public.amplenote.com, www.mckinsey.com (page and PDF), menlovc.com (page and PDF), and assets.claude.com (one Figure image, tried once).
  - Opened: the HTML page of P-2026-06 at https://www.anthropic.com/research/employment-at-anthropic. Raw HTML sha256 `10339402df07d389c7be8cce5dc194ce8dd1007356ee4b76ff6e249ceaaf29e2`. Text extract (`/tmp/rvb3_dl_b/an1.txt`) sha256 `ab1907ee40e969b53fdef37e074d2fc92107f9a8c044d84003d91f3500843a7f`.
- `python3 tools/claim_check.py evidence/primary/2026-anthropic-employment-and-organization.md --source /tmp/rvb3_dl_b/an1.txt --sections "Source strength"`.
  - Quotes: 22 found, 0 not found, 0 not checked.
  - Numbers: 20 found, 12 not found, 0 not checked. All 12 are the "12" in the date "2026-12-20" on lines 42, 47, 53, 61, 74, 84, 89, 92, 95, 99, 109 and 117. I checked each line by hand. Nothing is a real mismatch.
  - For P-2025-05, P-2025-08 and P-2025-06 the check was `not checked`, because the original text was not available.
- `python3 -m tools.repository_validator`: passed. `python3 -m tools.evidence_state_check`: passed.
- On a copy: 298 unit tests OK; RI `verify` fresh; `hypothesis_register.py check` OK; `repository_gate.py --base 125754c --head HEAD` passed.

## Table of the four briefs

| Source ID | Original opened | My design class | My marks (S / C / Me / P / COI / T) | Count check | Verdict |
| --- | --- | --- | --- | --- | --- |
| P-2025-05 (GitClear) | No (both hosts refused). The facts the section takes from the brief are confirmed against the brief. | Grey literature with a stated method that includes a before/after comparison. Agrees with the section. | Grey items: producer m, method m, objectivity m, date m, cites own sources m. | 0 majors; matches the section. | Marks and class agree. Two non-material wording points (F7, and the open points in Observations). |
| P-2025-08 (McKinsey) | No (refused) | Descriptive survey for all results | (a1) 88%: M / n/a / m / M / m / m. (a2) 39% and about 6%: M / **M** / m / M / m / m. (b) relative weights: M / M / m / M / m / m. | Mine: (a1) 2, (a2) 3, (b) 3. The section gives (a) 2 and (b) 3. | Corrections required (F1, F2). |
| P-2025-06 (Menlo) | No (refused) | Descriptive (survey and market model) | M / **M** / m / M / m / M | Mine: 4. The section gives 3. | Corrections required (F3, F4). |
| P-2026-06 (Anthropic) | HTML page opened. The Figure images and the linked PDF were not (assets.claude.com refused). | (a) descriptive. (b) quasi-experimental. (c) observational with controls. Agrees. | (a) M / M / m / M / M / M. (b) and (c) M / m / m / m (precision unresolved) / M / M. | 5 / 3 / 3. Matches the section. | Marks and classes agree. Facts confirmed. One wording fix (F5). |

## Findings

### F1. Material. P-2025-08 states a fact that a registered brief contradicts
- File and line: `evidence/primary/2025-mckinsey-ai-adoption-value.md`, lines 82–88, the Conflict of interest item.
- Text: "...but no product or service; no registered source states what McKinsey sells, so whether it sells AI tools or a service of the kind the survey evaluates is open."
- Problem: the registered brief of P-2023-02 (`evidence/primary/2023-mckinsey-developer-task-study.md`, line 80) records that McKinsey "sells implementation advice". That brief is in this same batch, and its section (lines 57–66) treats that as the product. The two McKinsey briefs now disagree. The record's open point 2 repeats the claim, and open point 3 contradicts it.
- The mark itself, Minor with the "of the kind" question left open, matches how P-2023-02 is treated. I keep it with that caveat. If the maintainer rules that advice on implementing AI is a service of the kind, it becomes Major and the counts rise by one. Classes do not change.
- Fix, replacing lines 82–88 (this avoids citing P-2023-02, which would add a use to that source's `Current use`):

```
- Conflict of interest: Minor concern. The authors are with QuantumBlack, AI
  by McKinsey (opening paragraph), and the brief records "Commercial
  consulting affiliations and recommendations" (Interpretation and limits)
  but names no product or service. Product and judgment: this brief records
  no product or service that McKinsey sells, so whether McKinsey sells AI
  tools or a service of the kind the survey evaluates is open for the
  maintainer, and the mark is the one for an unstated conflict statement. A
  funding or conflict-of-interest statement is not stated in the brief;
  original not opened on 2026-12-20.
```

- Also fix the implementation record, open point 2 (line 36). Remove "and P-2025-08 (McKinsey)" and P-2023-02 from the list "where no registered source says what the company sells". The P-2023-02 brief does record that McKinsey sells implementation advice.

### F2. Material (changes a count of major concerns). P-2025-08 marks confounding Not applicable for the 39% and the 6%
- File and line: lines 50–54, 65–67, 77 and 95–98.
- Item (a): the template and the rubric allow `Not applicable` for items 2–7. Neither says when it fits. It fits the 88%, a prevalence share at one time with no comparison.
- It does not fit the 39% ("respondents attributing any enterprise EBIT impact to AI", p 10) or the "about 6%". The 6% is a joint category that requires AI-attributed EBIT of at least 5%. Both are respondents' attributions of an effect. The brief records no handling of other influences on EBIT. Under the rubric's "Other items" rule, an unstated "what else changed" is `Major concern`, so the section's own wording ("no effect is estimated") understates the marks.
- Same standard: the Linux Foundation brief marks confounding Major for a descriptive survey of respondent-estimated effects.
- Fix, replacing the affected bullets:

```
- Source kind: study (original commercial survey/report, not a peer-reviewed
  experiment; opening paragraph). Named results: (a1) the share reporting
  regular AI use, 88% (p 3 / Exhibit 1); (a2) the shares attributing EBIT
  impact to AI, 39% (p 10), and the joint high-performer category, about 6%
  (p 13) (Reported results and numeric checks); (b) the authors'
  relative-weights analysis of 31 predictors of high performance (p 15;
  Interpretation and limits).
- Design (studies): (a1), (a2) and (b) descriptive, survey or case study.
  Online fieldwork 25 June–29 July 2025; 1,993 respondents in 105 countries,
  weighted by national GDP; no randomized intervention (printed p 28;
  Version, design and scope).
```

  Keep the Selection bullet. Replace the Confounding bullet:

```
- Confounding: (a1) Not applicable. A share of respondents at one time; no
  effect is estimated (Reported results and numeric checks). (a2) Major
  concern. The shares are respondents' own attribution of EBIT impact to AI
  (Reported results and numeric checks); how other influences on EBIT were
  separated is not stated in the brief; original not opened on 2026-12-20.
  (b) Major concern. Management practices "correlate with high performance"
  in cross-sectional responses (Interpretation and limits); beyond the 31
  predictors analysed together, how other differences between high
  performers and others were handled is not stated in the brief; original not
  opened on 2026-12-20.
```

  In the Precision bullet change "(a) and (b) Major concern." to "(a1), (a2) and (b) Major concern." Replace the last bullet's results:

```
(a1) descriptive (survey); two major concerns (selection, precision). (a2)
descriptive (survey); three major concerns (selection, confounding,
precision). (b) descriptive (survey); three major concerns (selection,
confounding, precision).
```

  Update the record table row for P-2025-08: Confounding "(a1) n/a; (a2) M; (b) M", Major concerns "(a1) 2; (a2) 3; (b) 3". Update open point 4 to drop P-2025-08 (a) from the N/A list.
- Derived strength is not affected: a descriptive survey with no comparison is `Weak` under rule 3 either way. The class does not change.

### F3. Material (changes a count of major concerns). P-2025-06 marks confounding Not applicable for a two-year comparison
- File and line: `evidence/primary/2025-menlo-enterprise-ai-spend.md`, lines 41–44 and 69–71.
- Problem: the result relied on is $37B in 2025 against $11.5B in 2024, and the brief derives +221.7% from it. That is a comparison across years. Footnote 4 revises the 2024 baseline boundary, and the brief itself says "A spending rise can reflect useful adoption, new applications, scale, mix or prices". The record's own criterion for N/A (open point 4) is "a share or an estimate at one time, with no comparison", and this result is not that. Handling of other changes is not stated.
- Fix, replacing lines 41–44:

```
- Confounding: Major concern. The spending comparison relied on, $37B in
  2025 against $11.5B in 2024, is a difference between two years' estimates;
  footnote 4 revises the 2024 baseline's boundary, and the brief records that
  "A spending rise can reflect useful adoption, new applications, scale, mix
  or prices" (Findings and derived result; Interpretations and limitations).
  How other changes between the two years were handled is not stated in the
  brief; original not opened on 2026-12-20 (the publisher host was refused by
  the proxy).
```

  Replace the last bullet's text after the colon with: "descriptive (survey and market model); four major concerns (selection, confounding, precision, transparency)." Update the record table row for P-2025-06 (Confounding M, Major concerns 4) and drop P-2025-06 from open point 4.

### F4. Non-material. P-2025-06 conflict of interest paraphrase goes beyond the brief
- Location: lines 56–61.
- Text: "the brief records investment in AI companies". The brief says only "Menlo invests in the ecosystem and identifies portfolio companies".
- Fix: replace "the brief records investment in AI companies, not a product or service that Menlo sells;" with "the brief records that Menlo \"invests in the ecosystem and identifies portfolio companies\", not a product or service that Menlo sells;". The mark (Minor) is unchanged. An investor sells no tools, so I agree with Minor.

### F5. Non-material. P-2026-06 precision (a) asserts absence from a figure not inspected
- File: `evidence/primary/2026-anthropic-employment-and-organization.md`, lines 86–90.
- Problem: the section says the shares "carry no interval or standard error". I confirmed the numbers, "from 21% to 14%" and "from 27% to 9%", in the text. I could not inspect the Figure 1 image, because assets.claude.com was refused.
- Fix: replace "carry no interval or standard error (read in the original on 2026-12-20, section "Labor demand at the frontier"; not recorded elsewhere in this brief)." with "carry no interval or standard error in the text (read in the original on 2026-12-20, section "Labor demand at the frontier"; not recorded elsewhere in this brief); the Figure 1 image was not inspected." The Major mark stays, as an unstated item.
- Unresolved, not validated: the width of the 95% intervals in Figure 4. The section marks (b) and (c) precision Minor because the width is not recorded. Neither the drafter nor I could open the figure. If the intervals prove wide, the mark is Major and the counts for (b) and (c) become 4. The classes do not change.

### F6. Non-material. Implementation record wording after F1–F3
- File: `governance/reviews/issue-208-2026-12-20-strength-checklists-batch-3-implementation.md`, lines 28–31 and 36–38.
- Apply the table and open-point edits named in F1, F2 and F3. This also corrects the record's P-2025-05 line: "GitClear sells code-measurement products". That is supported only by the registered P-2025-04 brief, not by the P-2025-05 brief. Add "(per the P-2025-04 brief)".

### F7. Non-material. P-2025-05 "not reviewed here"
- File: `evidence/primary/2025-gitclear-developer-output.md`, lines 91–96.
- Text: "the popularity/adoption surveys the author cites are not reviewed here". The brief says only that those surveys "do not assign exposure to these records".
- Fix: replace "are not reviewed here" with "are not recorded in the brief".

## Checks that passed (no finding)
- **Check 1.** Pure insertion of one section in each of the four briefs, ten items in the template's order, allowed marks only. For the grey-literature source (P-2025-05), the study items are `Not applicable` as the template directs.
- **Check 4 (Several results).**
  - P-2026-06: the trigger is met, because the designs differ. The last bullet gives a class and a count per result. They equal the marks: 5, 3, 3.
  - P-2025-08: the trigger is met, because confounding differs. The counts equal the marks (2 and 3 as drafted; they change after F2).
  - P-2025-05 and P-2025-06 report one result each, so no per-result marks are needed.
- **Check 5 (product claims).**
  - P-2026-06: "sell a strong model" is quoted from the original and I confirmed it. The "Claude agents" and coding agents wording is also in the original. The section cites no registered company page (D-2026-08 is not cited).
  - P-2025-05: the product ("whose product calculates the metric") is the brief's own words.
  - P-2025-08: see F1.
  - P-2025-06: see F4.
- **Check 6.** No Strong, Moderate or Weak is stated for a hypothesis. The Anthropic item says "Facts relevant to an E3 cap" and decides no cap.
- **Wording rules.** None of the four sections says "no effect" or "no difference". None asserts that there is no funding or conflict. The Anthropic "no funding or conflict-of-interest statement" refers to a statement, and a text search of the whole HTML for "funding" and "conflict" returned nothing.
- **P-2026-06 quotes against the HTML (all confirmed).**
  - 192 and 74 engineers.
  - "person and calendar-month two-way fixed effects" and "first month with at least five agentic sessions".
  - "tool adoption is not random" and "would bias our estimates".
  - The 95% intervals with errors clustered on person.
  - "steeply upward trajectory".
  - "More code does not necessarily mean better code or business impact".
  - "It is easier to close deals when you sell a strong model".
  - "the natural expansion of business functions as the company scales".
  - "from 21% to 14%" and "from 27% to 9%".
  - "comprehensive internal Anthropic data" and "17 employee interviews".
  - The suggested citation naming "The Anthropic Institute".
  - An acknowledgments section with no funding statement.
  - The quality proxies listed in the Figure 4 note.
- **Check (b).** See the commands above. P-2024-02 and M-1984-01 are not `Verified`, and their files are unchanged.
- **Check (c).** None of the four sections cites a registered company page, so there is no `Current use` to check. Note for P-2025-08: citing P-2023-02 would add a use to that source's `Current use`. That is why F1 uses a no-citation fix.
- **CHANGELOG.** The newest #208 entry is on top and is accurate for my four briefs: nothing else in the files changes.
- **memory.md.** The newest line is accurate. Seven originals are not opened. P-2026-06 may be incomplete on the Figure 4 design. P-2024-02 and M-1984-01 are not `Verified`.
- **Counts.** The implementation record's counts for P-2025-05 (0), P-2025-08 (2 and 3), P-2025-06 (3) and P-2026-06 (5/3/3) equal the section marks as drafted. They change after F2 and F3.
- **Work record.** `independent_review = "Review unavailable"` is not a finding.

## Observations for the maintainer (not findings)
These are interpretive differences where I kept the author's mark. If read literally they would change a count, but not a class.
1. **Wording of the rubric's "Other items" bullet.** P-2025-05 producer authority and track record is marked Minor, with "track record not stated in the brief". P-2025-08 transparency is marked Minor, with data and code inspectability "not stated", although the method is published. P-2026-06 confounding (b) and (c) are marked Minor, with a "not stated" residual. A literal "unstated is Major" reading would raise each count by one.
2. **GitClear "of the kind".** The Faros brief marks an analytics vendor Major, while P-2025-04 and P-2025-05 mark GitClear Minor with an open question. If code analytics count as "of the kind", P-2025-05 goes from 0 to 1 major. The class is unchanged.
3. **P-2026-06 and Flow D.** The `governance/status-model.md` paragraph "Source strength checklist" says a checklist that shows a finding to be incomplete is a correction under Flow D. The brief is silent on Figure 4, and its repository use is qualitative. I find no wrong finding. Whether the silence counts as incompleteness is a maintainer decision. The record and memory already flag it.

## Outcome
**Corrections required**

I recommend F1 to F3, and F5 to F7 and F4 as wording corrections, then a repeat review of the touched items.

Unresolved, not validated: the P-2026-06 Figure images and PDF, and the original text of P-2025-05, P-2025-08 and P-2025-06. E7 was not run for those three. I did not open these originals, and I could not reproduce the author's statement that the briefs' facts match them.

Reviewer: claude-sonnet-5-5. Author models: claude-opus-5-5 (drafts) and claude-fable-5-2 (records).
