# Issue #177 AC-6, HUM-3 intake batch 1: independent review 1, part A (P-2026-31, P-2026-34)

- Reviewer model ID: `claude-sonnet-5-5` (Sonnet 5.5). Role: `independent-reviewer`.
- Authors named in the brief: the four briefs were written by `claude-opus-5-5`. The registry, index, bibliography, changelog and implementation record were written by `claude-fable-5-2`. I am neither, so I may review.
- Review date: 2026-12-21. Reviewed head: `0a29fb6`. Base: `80db487`.
- Worktree used read-only: `/tmp/rv177i1`. Checks ran in a separate copy, `/tmp/rvA_copy`.
- Author's notes: none seen. Statements about the maintainer's decisions in the implementation record (the "Сам відсорту кращу послідовність" approval, the AC-4 acceptance) are the author's unverified statements. I could not verify them. They do not affect any finding.
- This report carries no user authority and assigns no verdict on HUM-3.

## Outcome: Corrections required

Part A has five material findings (M1 to M5) and seven non-material findings (N1 to N7). Neither brief has a quote that fails the check, and every number I checked against the originals matched. The defects are:

- two direction judgments and one section of text in the P-2026-34 brief that read more in favour of the rivals than the original supports;
- one strength-checklist mark in the P-2026-34 brief that is inconsistent with the mark given for P-2026-31;
- four wrong derived intervals in the P-2026-31 brief;
- one wrong locator in the P-2026-34 brief.

Part B (P-2026-32, P-2026-33) is not covered here.

## Start-of-work declaration

- Active issue and plan: #177 (HUM-3), AC-6; live plan #143. Scope approval is as stated in the implementation record and is not verified by me.
- Role: `independent-reviewer` (role-scoped reading under `AGENTS.md`, *Agent roles and harness*).
- Selected flow under review: Flow A (add source). Evidence review and integration audit both apply. Review is independent.
- Source IDs in scope: P-2026-31 and P-2026-34.
- Files in scope:
  - the two briefs under `evidence/primary/`;
  - their rows in `evidence/SOURCES.md`;
  - their entries in `evidence/primary/README.md`, `REFERENCES.md` and `CHANGELOG.md`;
  - the statements about them in `governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-implementation.md`;
  - RI output (checked by `verify`).
- Content synchronization assessment: required, and not mine to waive. The work record is added after review, so the gate was not run.
- Independent reviewer available: yes (me, a different model, a clean session).
- Substantive-change discussion potentially required: not by Part A.

## Read in full, from disk

I read all of the following from the first line to the last.

- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`.
- The three skills: `independent-review`, `flow-a-intake`, `validator-pitfalls`.
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`.
- `governance/templates.md` (all 441 lines, including the evidence brief standard and the *Source strength checklist*).
- `governance/hypothesis-evaluation.md`: the *Compare explanations* section (lines 39–118) and the whole *Source strength rubric* (lines 454–599, with its *Concerns* and *Caps* paragraphs).
- `research/hypotheses/HUM-3/card.md` (359 lines).
- The implementation record (169 lines).
- Both briefs (570 and 597 lines).
- Both originals, every page of text, every table and footnote.
- Figures read by rendering:
  - P-2026-31: Figures 3 and 4 (pages 11–12), Figure 5 (page 16, zoomed on 5a and 5b), Figure 6 (page 17).
  - P-2026-34: Figure 3 (page 7, zoomed) and Table II (page 9).
- Figures I did not render: P-2026-31 Figures 1–2 (workflow diagram and screenshots) and P-2026-34 Figure 1 (pipeline diagram). I looked at P-2026-34 Figure 2 only at page scale. None of these carries a number the briefs use.

I did not read the rest of `hypothesis-evaluation.md`, which the brief did not require.

## Originals opened

| Source | URL | Result |
| --- | --- | --- |
| P-2026-31 PDF | https://arxiv.org/pdf/2611.22793v1 | 24 pages, 650,037 bytes. sha256 `868ce9cb2e7c1aac1add05514b4a82281bfb239057a15727114c579797dad10d`, same as the implementation record. |
| P-2026-34 PDF | https://arxiv.org/pdf/2607.05677v1 | 12 pages. sha256 `fc6aaa86c4db34e8076e8ae07ca2ffa3dbfde5d7bbd33ff891d404a556829943`, same as the record. |
| P-2026-31 abstract page | https://arxiv.org/abs/2611.22793 | Confirms title, authors, v1 on 17 Nov 2026, econ.GN, and the comment "Presented at WISE 2026, ICIS 2026, INFORMS 2026, CIST 2026, SCECR 2026". No journal reference. |
| P-2026-34 abstract page | https://arxiv.org/abs/2607.05677 | Confirms the arXiv listing title "Characterizing Coding Agent in Open-Source Software", the PDF title "Characterizing Vibe Coding", v1 on 6 Jul 2026, comment "10 pages, 3 figures". |

- No proxy refusal occurred.
- I did not open the ICIS proceedings page for P-2026-31 or any replication package. The brief likewise says it did not.

Text copies, kept outside the repository:

- `/tmp/rvA_t/p31.txt` (pdftotext `-layout`): sha256 `a9f118a529eaec8d90a30c4f963097ab81193497510f6de4b1ccfb090d34e536`, identical to the record.
- `/tmp/rvA_t/p34raw.txt` (pdftotext raw mode): sha256 `ebcd0de2da83aeeedca16ebdd1240b5eec0ce72c16249c037b5b506ec39db743`, identical to the record.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 tools/claim_check.py evidence/primary/2026-ai-reviewer-maintenance-burden.md --source /tmp/rvA_t/p31.txt` | Quotes 50 found, 0 not found. Numbers 224 found, 20 not found. Equals the record. |
| `python3 tools/claim_check.py evidence/primary/2026-fang-conversation-to-contribution.md --source /tmp/rvA_t/p34raw.txt` | Quotes 65 found, 0 not found. Numbers 221 found, 14 not found. Equals the record. |
| `python3 -m tools.repository_validator` (copy) | passed |
| `python3 -m tools.evidence_state_check` (copy) | passed |
| RI `verify` (copy) | "context is fresh" |
| `python3 -m unittest discover -s tests -p 'test_*.py'` (copy) | 298 tests OK |
| Repository Gate | not run, as instructed |

Notes on the claim_check runs:

- On the P-2026-34 brief, the layout-mode text copy finds only 11 of its 65 quotes, because of column wrapping. The raw-mode copy that the author used is the right one.
- The tool skips the sections headed "Derived calculations" and "Repository interpretation". I checked those by script and by hand (below).

Numbers not found by the tool, checked by hand:

- P-2026-31: all 20 are readings off Figures 5 and 6.
  - I checked the Figure 5a points at months −12 to −2 and 0 to 11, the Figure 5b range, and the three Kaplan–Meier end values (0.14, 0.24, 0.30) on rendered pages.
  - All are within reading tolerance.
  - I also checked the statements that the lead −1 bar "appears to exclude zero", that the month 10 bar "reaches about zero", and that the months 7 to 9 bars include zero.
  - The Figure 4 bars sum to 714 (102+128+66+62+49+35+31+34+52+50+58+47), as the brief says.
  - The Figure 6 axis label "log Hours since PR creation" runs to about 9. The brief's remark is correct that this cannot be log10 hours: 10^9 hours is far beyond the panel.
- P-2026-34: all 14 checked.
  - The 12 Figure 3 readings agree with the zoomed render. The main cohort peaks at about 37, is about 17.5 at −1, about 10.5 at −2, about 12.5 at +1 and about 7.5 at +2. The validation cohort peaks at about 21.
  - −13.2% is the paper's "decreased by 13.2%" with a sign.
  - 181 is the issue number #181.

Numbers the tool found, checked by hand against table, page and context. There are more than 15 per brief.

- P-2026-31:
  - 3,937, 689, 1,902, 974,654 and 62,184.
  - Table 2: 0.131 (0.039), 0.099 (0.036), −0.006 (0.003).
  - Table 3: 0.079 (0.037), 0.053 (0.015).
  - Table 4: all six pairs.
  - Table 5: 1.042 (SE 0.011), 0.785 (SE 0.078), 643,272, 500,419, 0.541.
  - Table 6: 0.146 (0.012) with hazard ratio 1.157, −0.100 (0.001), −0.030 (0.005) with hazard ratio 0.971.
  - Table 7: 0.216 (0.234), 0.233 (0.102), 31,092.
  - 1.7% (footnote 3), 13 of 119 bot accounts, and the page locators for §4.1, §4.2, §5, §6.1, §8.1, §8.2 and §8.3.
- P-2026-34:
  - 13,360, 79,172, 1,356, 1,287, 47 (3.7%), 1,240, 12,108, 632, 608, 114, 5.0 and 3.5.
  - 652, 589, 25, 4.2%.
  - 44.3, 32.8, 16.1, 4.4, ρ = −0.940, OR 0.762.
  - 7.1% (p = .007) and −13.2% (p = .002).
  - 19.2 to 7.7, 13.4 to 4.7, −2.00%, −1.36%.
  - 5.1 to 6.3 and 4.1 to 3.9; 70.4 to 80.8; 29.6 to 19.2; 40.0 to 95.7.
  - 10.5 to 29.4 and 6.6 to 50.1.
  - 1.4 to 2.0, 1.7 to 2.1, 1.4 to 1.7, 87.9 to 74.1.
  - 9.6 to 16.9, 17.3 to 16.1, 5.2 to 6.0.
  - Survey: 3.9 with p = .009, 3.1, p = .029, 76%, 68%, and the page locators.
  - The Table II arrows, read from the rendered page.

Derived values recomputed by script (an inline Python script run from the shell; no file kept):

- P-2026-31, correct:
  - the relative effects e^b − 1 (all 13);
  - 689 + 1,902 = 2,591 and 2,591 × 24 = 62,184;
  - 0.089 × 62,184 = 5,534;
  - the intervals for pull requests reviewed (2.9% to 18.5%) and human-authored pull requests (0.7% to 16.4%);
  - the z-ratios 0.92, 2.28, 3.10 and 6.0, and the p-values 0.36, 0.02 and 0.002;
  - −0.073 and 0.090.
- P-2026-31, wrong: three intervals, see M4.
- P-2026-34, all correct:
  - the funnel arithmetic;
  - +23.5%, −4.9%, 0.80, 0.62, −59.9%, −64.9%;
  - 13.7 and 4.5, 2.8 and 7.6;
  - +23.5% and +42.9%;
  - 0.73;
  - −34.1% and −13.6%.

## Findings (material first)

### M1. P-2026-34 brief: ALT-3 and ALT-5 marked `Supports`, which the original does not support (direction less favourable to the card than the source allows)

- File and lines: `evidence/primary/2026-fang-conversation-to-contribution.md`, lines 391–392 (table rows), lines 402–405 (*Source hypothesis comparison* sentence) and lines 566–567 (item 10 of the screening differences).
- Problem:
  - The row for ALT-5 says its own result "does not show which HUM-3 result selection explains". That is a design limit, which the brief already records under *Source strength*. It is not an observation that ALT-5 predicts more specifically than the premise.
  - ALT-3 rests on the pull-request rise (5.1 to 6.3). The brief itself records that this rise is not reliable in the time-series models and that the medians are 0.
  - The unit is "not stated unambiguously", and there is no comparison group and no reviewer count.
  - The card's own method says a shared compatible result alone does not establish relative support, and AGENTS.md says nonsignificance is not equivalence.
  - The brief tags ALT-1 and ALT-2 `Cannot distinguish` on similar facts, and P-2026-31 tags ALT-5 `Cannot distinguish` although it has a stronger design.
  - The implementation record lists this as a judgment call and names `Cannot distinguish` as the cautious alternative. I judge the cautious reading to be the supported one.
- Exact fix:
  - **Line 391**, present text starts `| ALT-3 (task mix, scope or counting) | Supports (indirect; weak) | The rise in PR openings comes with …`. Replace the row with:
    `| ALT-3 (task mix, scope or counting) | Cannot distinguish (indirect) | The rise in PR openings (5.1 to 6.3) comes with a fall in the issue share (29.6% to 19.2%) and in commits, which the authors read as "a reallocation of effort toward PR-based contribution rather than a net expansion" (§IV-B3, page 8). That fits a change in mix, as ALT-3 predicts for a count rise, but the PR rise is not reliable in the time-series models, the medians are 0, the unit (counts over unequal periods or rates) is not stated, there is no comparison group and no reviewer count. It does not separate ALT-3 from the premise, and it does not show that AI-assisted production did not raise volume. |`
  - **Line 392**, present text starts `| ALT-5 (selection, setting or concurrent change) | Supports (indirect) | Repositories select themselves …`. Replace the direction cell with `Cannot distinguish (indirect)` and replace the last sentence of the Why cell (`This shows that the before-after contrasts here cannot be attributed to AI; it does not show which HUM-3 result selection explains.`) with:
    `This is a limit on attributing the before-after contrasts to AI, recorded under Source strength. No result is predicted specifically by selection rather than by the premise or ALT-3, so the source cannot distinguish selection from them.`
  - **Lines 402–405**: replace `The pattern fits ALT-3 and ALT-5 more specifically than the premise, because the count rise is confined to pull requests while total activity falls and adoption coincides with a project-phase burst.` with:
    `The pattern is compatible with ALT-3 and ALT-5 as well as with the premise and does not separate them: the count rise is confined to pull requests while total activity falls and adoption coincides with a project-phase burst, but the pull-request rise is not reliable in the time-series models and there is no comparison group.`
  - **Lines 566–567**: replace `ALT-3 and ALT-5 support is kept here, with ALT-3 marked weak.` with `ALT-3 and ALT-5 are recorded here as Cannot distinguish (indirect); the screening record's support is not kept.`
  - Implementation record, decision 5 (lines 148–150), to be updated after the correction so that it no longer lists ALT-5 and ALT-3 for P-2026-34 as `Supports`. P-2026-32 is Part B.

### M2. P-2026-34 brief: a within-post-adoption trend is listed as "Against" the premise, and the result that points the other way is omitted from the same cell

- File and lines: same file, line 382 (Part 1 cell) and lines 356–358 (*Repository interpretation*).
- Problem:
  - The Part 1 cell lists "source-code churn of AI-related commits −13.2% per month" under "Against". The brief's own findings (line 161) and the implementation record both state that this is "a trend within the period after adoption", with no pre-adoption comparison.
  - The "Toward" side omits the companion result, total churn up 7.1% per relative month (p = .007, §IV-A1, page 6). That is the card's own measure ("changed lines"), and the paper reports it in the same sentence as the −13.2%.
  - The *Repository interpretation* then says commits fell about 60% and source-code churn of AI-related commits fell, "the opposite direction for content". That treats a count of commits as content and a within-period trend as a before-and-after fall.
  - The brief promises that results pointing different ways are "listed with equal detail".
  - The `Cannot distinguish` direction stays.
- Exact fix:
  - **Line 382**: replace `Against: commits per repository-month 19.2 to 7.7 (p < .001; §IV-B1, page 7), source-code churn of AI-related commits −13.2% per month (§IV-A1, page 6), merged PRs 4.1 to 3.9.` with:
    `Against: commits per repository-month 19.2 to 7.7 (p < .001; §IV-B1, page 7; a count of commits, not content, and the adoption-month peak of Figure 3 lies in the period before) and merged PRs 4.1 to 3.9. Within the post-adoption period, among AI-related commits only, total churn rose 7.1% per relative month (p = .007) and source-code churn fell 13.2% per month (p = .002; §IV-A1, page 6); neither is compared with the period before, so neither points either way for part 1.`
  - **Lines 356–358**: replace `Commits per repository-month fell by about 60% and source-code churn of AI-related commits fell over months, which is the opposite direction for content.` with:
    `Commits per repository-month fell by about 60%, a count of commits and not of content, and the adoption-month peak lies in the period before (Figure 3). Churn of AI-related commits moved both ways within the post-adoption period (total +7.1% per month, source code −13.2% per month), with no comparison with the period before.`

### M3. P-2026-34 brief: *Selection* mark does not follow the rubric consistently

- File and lines: same file, lines 425–433 (*Selection*), and the counts at lines 482–489.
- Problem:
  - The brief marks repository-analysis selection `Minor concern`, although it records that repositories enter only by committing SpecStory logs. Exposure is therefore self-selected, 632 of 1,240 are dropped from RQ2, and the validation filter is not stated.
  - The P-2026-31 brief marks self-selected adoption `Major concern` on the same ground. The two marks cannot both follow the rubric.
  - The rubric's *Several results* bullet allows a per-result class only for design, confounding and precision. A per-result split of selection is the brief author's extension.
  - The brief flags the split as open to review.
  - Derived strengths do not change (every named result stays `Weak`), but the checklist is the input to the blind rating (E6).
- Exact fix: replace lines 425–433 with:
  `- Selection: Major concern. Repositories enter the data only by committing SpecStory chat logs, so exposure is self-selected and the sample is a narrow group (the ground on which self-selected adoption is marked Major in P-2026-31); 632 of 1,240 repositories are left out of RQ2 because their first chat predates their GitHub history; the rule that filters the 114-repository validation cohort is not stated. The funnel from 1,356 to 1,240 and 608 is reported. For the survey the concern is the same mark and larger: 25 responses from 589 delivered invitations (4.2%), from developers with public email addresses.`
  Then at lines 482–489 change the counts to: before-against-after comparisons, three major concerns (selection, confounding, measurement validity); ITS estimates, four (selection, confounding, measurement validity, precision); unique reviewers and commenters, four (selection, confounding, measurement validity, precision); churn trends, three (selection, confounding, measurement validity); survey, two (selection, measurement validity), unchanged.

### M4. P-2026-31 brief: three derived intervals are wrong by the brief's own stated method

- File and lines: `evidence/primary/2026-ai-reviewer-maintenance-burden.md`, lines 227–230.
- Problem:
  - The brief says it used b ± 1.96·SE, then e^x − 1.
  - Recomputing gives 23.1% for the upper bound on review comments, 2.4% to 8.6% for bot-authored pull requests, and −23.8% for the lower bound on human additions.
  - The other two intervals (2.9% to 18.5%; 0.7% to 16.4%) are right.
  - The errors are small, but derived values are numbers and the brief presents them as script-recomputed.
- Exact fix: replace `review comments per pull request 5.6% to 23.0%; human-authored pull requests reviewed 0.7% to 16.4%; bot-authored 2.2% to 8.7%; human additions per pull request −24.0% to −3.2%.` with `review comments per pull request 5.6% to 23.1%; human-authored pull requests reviewed 0.7% to 16.4%; bot-authored 2.4% to 8.6%; human additions per pull request −23.8% to −3.2%.` (The phrase "pull requests reviewed per maintainer 2.9% to 18.5%" before it is correct. The sentence at lines 289–290 keeps "about 3% to 19%".)

### M5. P-2026-34 brief: wrong locator for the conclusion

- File and line: `evidence/primary/2026-fang-conversation-to-contribution.md`, line 327.
- Problem: "The conclusion (page 11) says 'projects generally gained contributors' and 'code quality/merge rates held steady'". In the PDF the conclusion begins on page 10, and "projects generally gained contributors" is on page 10. Only "code quality/merge rates held steady" is on page 11.
- Exact fix: replace `The conclusion (page 11) says` with `The conclusion (pages 10 and 11) says`.

### Non-material findings

**N1. `evidence/SOURCES.md` row P-2026-31 (and the RI mirror) overstates the human series.** The row says "human pull requests reviewed spike in the adoption month and later fall below the comparison group". The paper says this too, but the brief shows that only the last one or two lags (from the earliest cohorts) lie clearly below zero.

- Replace with `human pull requests reviewed spike in the adoption month and later fall to or below the comparison group (only the last one or two lags, from the earliest cohorts, are clearly below zero)`.
- Rebuild RI after the edit.

**N2. `REFERENCES.md` heading `### P-2026-31 — Maintainers' review load after adopting GitHub Copilot Reviewer`.** The brief's own measurement concern is that the paper counts pull requests reviewed and comments per pull request, not load or effort.

- Replace with `### P-2026-31 — Pull requests reviewed per maintainer after adopting GitHub Copilot Reviewer`.

**N3. Author name.** The PDF and the arXiv page print "Murat M. Tunc", not "Tunç". The brief's title line (line 10), the SOURCES row, `evidence/primary/README.md`, `REFERENCES.md` and the changelog use "Tunç".

- Use "Tunc" in all of them. The brief body (line 32) already does.

**N4. P-2026-34 brief, Table II omission.** Table II marks contributor concentration `↘*` in the main cohort and `✗` in the validation cohort. The brief records the validation reversal only for active contributors.

- Append to line 248: `The validation cohort does not show the same pattern for contributor concentration either (Table II, ✗).`

**N5. P-2026-31 brief wording, lines 372–374 and 292.** "More receiving-side work by these counts, not less" and "counts per receiver therefore rise" treat pull requests reviewed (throughput; Table 1: "Number of PRs reviewed") as load arriving.

- Add after line 374: `(pull requests reviewed is a throughput count, not arrivals; a rise can also reflect more review capacity, as ALT-1 allows)`.

**N6. State wording.** The briefs' account of the placeholder is accurate. `Reviewed brief` plus integration `In progress` follows the Flow A transitions in `governance/status-model.md`.

- `independent_review = "Corrections required"` before any review is the #147 batch-14 practice. That batch's reviewer called it "a gap in the rules", and the validator accepts only the four outcomes (`tools/repository_validator/evidence_state.py:162`).
- I accept it for an intake, but it must not be read as the outcome of a review.
- After this review the value coincides with the real outcome. The author must still set the value from the repeat review's outcome, and a repeat review is needed in any case.

**N7. Strength checklist, transparency.** P-2026-34 *Transparency* is marked `Minor concern`, with the replication package stated but with no location. The rubric's "Other items" bullet makes "not stated whether code can be inspected" a `Major concern`. Here the package is stated but not locatable.

- `Minor concern` is defensible, and no derived strength changes.
- I suggest adding "the package could not be inspected" to the mark, which the brief already says.

### Checked, no discrepancy

**Directions in P-2026-31.**

- Part 1 `Cannot distinguish`, indirect, is supported. The exposure is a tool on the reviewing side, upstream AI use is not observed (footnotes 3 and 8), and content per receiver is not computed.
- Both directions are carried: pull requests reviewed +10%, human pull requests smaller (−14.1%, −33.8%, −15.9%) and bot pull requests slightly larger in additions (+3.8%).
- The Part 2 predictions are marked `Not applicable` or `Cannot distinguish` correctly.
- Remedy 4 `Cannot distinguish`, indirect, is right. Elapsed time to merge is never read as checking time.
- ALT-1, ALT-2, ALT-3, ALT-5 and ALT-6b are each `Cannot distinguish` with stated reasons.
- Elapsed time is kept separate from effort throughout, and no result is read as equivalence.

**Directions in P-2026-34.**

- Part 1 and Part 2 `Cannot distinguish` carry results in both directions, and non-significance is kept as "no difference detected, not equivalence".
- The `Not applicable` marks (Predictions 1, 2 and 4, Part 3, ALT-6b) follow from what the paper measures.
- The brief's screening-record differences were sampled: items 1, 2, 3, 4 and 5 against the original and the candidate register (H55, H19, H01). All hold. The five I sampled are the direction (item 1), reviewers "low and stable" (item 2), churn (item 3), the p = .029 attribution (item 4) and the author order and title (item 5).

**Strength checklist, other items (both briefs).**

- The *Conflict of interest* marks follow the rubric's *Concerns* paragraph. Each brief writes "not stated", names where it looked, and records the product and the judgment.
- P-2026-31: Tilburg authors, public GitHub API data, no visible vendor link, so `Minor concern`. The E3 cap facts hold: not a vendor-run study, public data only.
- P-2026-34: Vanderbilt and Notre Dame authors, public repositories, no sponsor or data partner stated, so `Minor concern`.
- The per-result design, confounding and precision marks follow the rubric's *Several results* bullet.
- Design classes are acceptable: staggered difference-in-differences is quasi-experimental; Cox models stratified by repository are observational with controls; before/after paired tests with no comparison group are descriptive.

**Separation, locators and metadata.**

- Findings, authors' interpretation and repository interpretation are kept apart in both briefs. The briefs list the paper's own inconsistencies correctly: the Table 7 attribution of the 8% and 5% figures, "Figures 4a and 4b" for Figure 5, the Table 7 standard error larger than its coefficient, the control group described as both never-treated and not-yet-treated, the Table 1 repeated standard deviation, and the PDF versus arXiv title.
- Citation, authors, version, dates, publication status and peer-review statements are accurate for both, against the PDFs and abstract pages. The "not peer reviewed as far as shown" wording is correct.
- Duplicate check: `grep` across `evidence/SOURCES.md` shows no other version, DOI or author-set duplicate. The registered P-2025-03 is the same author family with different data. The brief says so and gives its dataset and period correctly. P-2026-34 shares four authors with candidate H19 (Tang, Huang, McMillan, Li); the register confirms it.
- `current_use` is `REFERENCES.md` in both briefs and in the SOURCES rows, and the integration audit is `In progress` with `Last verified = —`.
- A repository-wide `grep` for the IDs, arXiv numbers and titles finds uses only in the registry, index, bibliography, changelog and brief files. The only other hits are the #177 discovery and search records (not uses) and the RI file. This supports the implementation record's trace.
- Changelog, index and registry numbers for P-2026-31 and P-2026-34 match the briefs, except for the points in N1 to N3.

## Limits

- I did not open the ICIS 2026 proceedings page for P-2026-31, which the screening record found, or the replication packages. The publication status of P-2026-31 (preprint versus a proceedings version) therefore stays as the brief says: peer review not established.
- I did not open the P-2026-34 reference list items, such as [11] and [32].
- I did not run the Repository Gate (the work record is added after review). I did not review the P-2026-32 or P-2026-33 briefs, their registry rows, or the implementation-record statements about them (Part B).
- I did not review CHANGELOG sentences for P-2026-32 and P-2026-33.
- I did not independently verify the maintainer approval quoted in the implementation record.
- A defect found in the sampled P-2026-34 screening-differences list would extend the check to every item. I found none in the five I sampled, so the other five are unchecked.

## Outcome: Corrections required

A repeat review of Part A should check M1 to M5 and N1 to N7 and what they touch. That is the P-2026-34 HUM-3 section, the P-2026-34 strength checklist counts, the P-2026-31 derived section, the registry row, the bibliography entry and the RI rebuild. The corrections are small, and Part B should be reviewed in parallel.
