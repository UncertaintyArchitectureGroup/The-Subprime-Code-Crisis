# Issue #236, step 2: the authors' code for P-2026-12 (Flow D) — independent review 1

**Outcome: Corrections required.** There are four material points. The central correction (the 3.1× volume is company-wide) is right. No matrix row, label, strength or mark is wrong.

- **Reviewer:** `claude-sonnet-5-6`, a Claude-family model, in the independent-reviewer role.
- **Author:** the change was written by `claude-fable-5-2`. The findings of the brief before this change were written by `claude-opus-5-6` (2026-12-25).
- **Finished:** 2026-12-27, shortly after 13:02 UTC (last `date -u`: 13:02:44).
- **Head and base:** head `d6dc31045839159220c9cd158fb6501985c205e9`, base `origin/main` `749f8334534a64a50c2674ed3734c327c121ed0f`. Worktree `/tmp/rv236code-1`, clean; nothing edited, committed, pushed or commented.

## Start-of-work declaration

- **Scope:** issue #236, step 2; role independent reviewer.
- **Read in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, the `independent-review` and `validator-pitfalls` skills, `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `work-records/README.md` and `evidence/README.md`.
- **Read in the required sections:** `hypothesis-evaluation.md` and `templates.md`.
- **Read in full from the change:** the brief, the implementation record, the work record and the diff (without `agent-context.json`).
- **Read from the card:** the occurrence part to the end, and the premise paragraph naming He et al.
- **Read in full:** the three merged HUM-3 occurrence records (pre-registration, labelling, strength rating).

## Originals opened

- **arXiv:** the abs listing and the v4 PDF of 2607.01904. PDF SHA-256 `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91` matches the brief. The `pdftotext` output's SHA-256 is `b344e46e26f849d005fc88bdcde2390549654e8151ba43a66bce535752b22d24`; its prefix matches. Pages 4 to 6 were rendered.
- **Code:** `https://github.com/CMUSTRUDEL/2x-mandate`, cloned to `/tmp/rv236code-1-scratch/clonewrap/clone`, at head `eb565755e3c3d950639912aa19573035c0b13168`. `find . -maxdepth 1 -name '*:*'` printed nothing. **Nothing from the clone was executed.** It was read with git, grep, sed and a `python3 -I` script outside the clone.
- **Issue #236:** body and comments 8116896396 and 8119750270, through `gh api`.
- **Not opened:** v1, v2 and v3 of the paper.

## Commands and results

| Command | Result |
|---|---|
| `repository_validator` | Repository contract passed |
| `evidence_state_check` | Evidence-state integrity passed |
| `repository_intelligence.py ... verify` | Context is fresh |
| `hypothesis_register.py check` | Built register matches `research/hypotheses/` |
| `unittest discover` | 371 tests, OK |
| `repository_gate.py --base 749f833 --head HEAD` | Exactly one issue: the `Verified` transition needs work record `independent_review = "Confirmed"` (expected, not a finding) |

The head is up to date with `origin/main`.

## Findings by item

**1. Labels, strength, marks.**
- (a) Under `research/hypotheses/`, only `HUM-3/card.md`, `HUM-3/state.toml` and `register.md` changed. No matrix file and no evidence-matrix row of the built register changed.
- (b) I would keep both reworded marks at `Minor concern`. Measurement: the counts, sizes and total cycle time on which the rows mostly rest are unaffected. Transparency: the code is public, and its limits are stated.
- (b) The strictest-case claim is true. Eleven rows cite the source:
  - HUM-3: premise `Consistent`/`Weak`, mechanism `Not informative`/`Weak`, remedy `Not informative`/`Weak`, occurrence `Consistent`/`Weak`.
  - COD-1: activity `Cannot distinguish`/`Weak`, correct-accepted `Weakens`/`Weak`. COD-2: `Cannot distinguish`/`Weak`.
  - REV-1: review-process `Supports`/`Moderate`, demand-capacity `Cannot distinguish`/`Weak`.
  - REV-2: two rows, `Cannot distinguish`/`Weak`.
- (b) With `Major` on measurement, the ten `Weak` rows stay `Weak`. The REV-1 process row is observational with controls, has one major concern and direct fit, so it stays `Moderate`.
- (c) No rule at this head obliges a change before step 4. This is not a rule change, and no blocking reason is clearly removed (`sample-change` and `selective-reporting` certainly stay).
- (d) No sentence says a reason is removed. One bold lead in the card pre-judges `definition-change` (M2). The new code section names no direction, reason or strength, and the Consistent wording rule is respected.

**2. The corrected sentence is right.**
- Figure 4's caption says "companywide PR volume".
- Footnote 5 is attached to the per-developer increase.
- `R/figure_data.R:103`, `:176` and `:182` use the company-wide frame.
- The area in Figure 4 gives a ratio of 3.09. Estimation-sample volume is not what is plotted.
- The corrected bullet, dated note, "Frame" statement and registry sentence hold. The "Data" sentence has a minor omission (n5).

**3. Code section.**
- **Identity:** refs (one branch, no tags), three commits with hashes, times and messages, and 14 files with no data or output are all correct.
- **Locators:** 101 occurrences, 91 distinct, all in range and each supporting its sentence.
- **Quotations and descriptions:** the quotations are exact. The two computations, README and `run_all` mapping, check file, Figure 2 series, frames, Figure 11, review timing, comment outcomes, stacked 0.3 and `is_generated` descriptions agree with the code, except as in M1, M4 and the non-material points.
- **Plan terms:** none found in the code or commit messages.
- **Other files:** `make_synthetic_data.R`, `tables.R`, `02_rq2.R`, `reproduce.Rmd` and `.gitignore` add nothing on the four questions.
- **Repository readings:** both are marked. The late-April one applies only to the first computation (M1). The Figure 2 one draws a conclusion that v4 contradicts (M3).

**4. New v4 statements.**
- The quotations and pages are exact.
- The plan search found only a false match ("a priority").
- `claim_check` against the v4 text: quotes 81 found, 43 not; numbers 517 found, 9 not. The 43 are 28 code and 15 v3 quotations. The 9 are v3 values and the check file's 2.3.
- Against my own combined text (v4, the 14 head files, the three first-commit files and the commit messages): quotes 109/15, numbers 518/8. These match the record.

**5. Figures** (read from exact PDF vector coordinates via `pdftocairo -svg`, and the page images viewed).
- Figure 2, January 2025 to April 2026, in %: 0.0, 0.0, 0.3, 0.4, 3.4, 15.6, 22.1, 25.0, 31.1, 33.2, 33.4, 36.2, 57.3, 78.7, 89.8, 90.7. The brief is within about 1 point.
- Figure 4 volume: baseline months 5706, 5800, 6222, 6546; April 2026 18777 (ratio 3.09).
- Figure 4 per-developer line: baseline mean 21.16; last point 43.44.

**6. Version and flow.**
- v4 is the latest of four (2026-07-02 09:03:32, 10-27 16:28:21, 11-10 00:29:06, 12-01 01:06:45 UTC). There is no comment or journal field.
- Flow D is right: the source is unchanged and brief content changed. Keeping `Reviewed brief` is acceptable, since the brief was not inadequate and this review reads the changed text.
- The same-PR conditions are in place: `Verified`/2026-12-27 in registry and front matter, a new `verification_id`, the `independent_review` field and an up-to-date head. With this outcome the proposal cannot stand on this head.
- The history note is true: review `Confirmed` at `cfbd738`, and PR #234 merged (`617ac44`).

**7. Uses.**
- My search matches the brief's table and the record's trace. No README, protocol or report chapter names the source.
- Card and gap-map additions agree with the brief except where listed below.

**8. Merged records.**
- None changed.
- "Neither the reasons nor the strength of the row rest on it" holds. The sample frame was one supporting ground for `sample-change`, but the absence of counts in both periods is enough on its own. `Weak` rests on the undefined denominator.

**9. Authority.**
- On what the issue shows, the change is within step 2. I cannot see the decision cards, so the approvals rest on the author's account and the issue.
- The maintainer has not answered the report. For the differences the record does not list, see n2.

**10. Records.**
- The origin of the wrong sentence is as described (Flow C review 1, non-material point 1; review 2 let it stand).
- The counts (11 rows, 91 locators, nine rule-5 quotations, claim counts) are correct.
- No record claims a review outcome.
- The defects are M1, M3, n1, n2 and n3.

## Material findings

All line numbers are at head `d6dc310`. After editing card or `register.md`, rebuild `report/appendices/mechanism-hypotheses.md`.

### M1. Properties of the first computation are stated for both

The second computation (`R/03_rq3.R:39-46`) counts an event in the month of the event. Its reviewers need not have an event on a counted PR.

- **`evidence/primary/2026-he-enterprise-2x-mandate.md:657-658`**
  - Present: "An event counts for the month in which its PR was created, whenever the event happened (`R/figure_data.R:45-49`)."
  - Replace: "In the first computation an event counts for the month in which its PR was created, whenever the event happened (`R/figure_data.R:45-49`); the second counts it in the month of the event (`R/03_rq3.R:40`)."
  - At line 660, change "*Repository reading:*" to "*Repository reading* (first computation):".
- **Same file, `:672-674`**
  - Present: "The units are every PR not flagged automated that was created in the month, in any repository and by any author, and every account with a counted event on one of them."
  - Replace: "In both computations the PR units are every PR not flagged automated that was created in the month, in any repository and by any author. The reviewer units are, in the first, every account with a counted event on one of those PRs and, in the second, every account not flagged automated with any event dated in the month."
- **Same file, `:647`**
  - Present: "One function computes every month"
  - Replace: "In the first computation one function computes every month"
  - After line 650 add: "The second computation also applies the same statements to every month (`R/03_rq3.R:39-46`)."
- **`CHANGELOG.md:7`**
  - Present: "One function computes every month, from flags for automated accounts that the code takes as given."
  - Replace: "In each computation the same statements count every month, using flags for automated accounts that the code takes as given."
- **Implementation record, finding 3**
  - Present: "One function computes every month."
  - Replace: "In each computation the same statements compute every month."

### M2. The card's lead asserts the condition that rule 5 requires and the code cannot show

The location is `research/hypotheses/HUM-3/card.md:806` (built register, line 4161).

- Present: "- *The same rules in both periods.* One function computes every month. The flags that say which accounts and events are automated are inputs to it; how they were made is described in the paper and is not in the code."
- Replace: "- *Rules in the two periods.* In each computation the same statements compute every month. The flags that say which accounts and events are automated are inputs to them; how they were made is described in the paper and is not in the code, so the code does not show that they treat the two periods alike."

The brief already says the last clause (`:655-656`). The labellers of step 4 would otherwise read the heading as evidence that removes `definition-change`.

### M3. "The `created-by-ai` share at the end is given nowhere" is false for v4

v4 defines "AI-authored" as PRs with the `created-by-ai` label (§III-B, p. 3). It then says "AI-authored PRs grew to ∼90% of the total" (p. 8). So the paper does give the value. What the code shows is that this number is the broader series. That is a conflict between paper and published code, not an absence. It concerns the occurrence part's indicator.

- **Brief `:440-443`**
  - Present: "…on the estimation sample, and the share of PRs with the `created-by-ai` label at the end of the window is given nowhere; see"
  - Replace: "…on the estimation sample. v4's text gives about 90% as the share of PRs with the `created-by-ai` label (p. 3, p. 8), but by the published code that number is the broader series, so it cannot be confirmed as the share with that label; see"
- **Brief `:730-731`**
  - Present: "Its value at the end of the window is given nowhere, in v4 or in the code."
  - Replace: "v4's text gives about 90% as the share with the label (§III-B, p. 3; §IV-C, p. 8), but by the published code that number is the broader series; no other value of the narrow share at the end of the window is given."
- **Brief `:1121-1122`**
  - Present: "by the code, the about 90% of Figure 2 counts any AI-attribution label."
  - Replace: "by the published code, the about 90% of Figure 2, which v4's text gives as the share of PRs with that label, counts any AI-attribution label."
- **Card `:682`**
  - Present: "so that the share of pull requests with the `created-by-ai` label at the end of the window is given nowhere"
  - Replace: "so that the paper's about 90% cannot be confirmed as the share of pull requests with the `created-by-ai` label, although the paper's text uses it so"
- **Card `:809`**
  - Present: "The share with the `created-by-ai` label is printed for the whole window (30.2%) and not for its end."
  - Replace: "The paper's text gives about 90% at the end for pull requests with this label; by the published code that is the broader series. For the label alone, the paper prints the whole-window share (30.2%)."
- **`CHANGELOG.md:8`**
  - Present: "so the share with the `created-by-ai` label at the end is given nowhere"
  - Replace: "so the paper's about 90% cannot be confirmed as the share with the `created-by-ai` label, as its text uses it"
- **Implementation record `:102-103`**
  - Present: "The share with that label is printed for the whole window (30.2%) and not for its end."
  - Replace: "The paper's about 90% for that label is, by the code, the broader series; for the label alone it prints the whole-window share (30.2%)."

### M4. The 44.3 / 43.4 account omits that the check file does not fit the head code on this row

This is the most judgment-dependent of the four.

- The check file puts 44.3 under the figure frame (`ov.prs_per_author_end`).
- By the head code, that frame and the de-duplicated panel hold the same developer-months, apart from an edge case of the inclusion rule.
- Figure 4 draws that frame (`R/04_figures.R:347-349`), and its line ends at 43.4.
- `README.md:78` maps the §IV-A ratio to `01_rq1.R` as well as to `figure_data.R`.
- The same file is the only tie between 3.1×/1.5×/2.0× and the first computation, so this bears on the denominator question.

Corrections:

- **Brief `:344`**
  - Present: "by the code the two values come from different frames"
  - Replace: "the code computes this mean with and without repeated developer-months and does not show which computation gave 44.3"
- **Brief `:793-794`**
  - Present: "The code does not show why they differ."
  - Replace: "By the head code the first and the third hold the same developer-months, apart from an edge case of the inclusion rule, so they should agree; the difference that the code does show is between the panel with and without repeated developer-months (`R/05_supplement.R:20-21`). The file therefore does not show which computation gave 44.3."
- **Brief, end of the bullet at `:636-642`** (*Which computation gives the printed numbers*)
  - Add: "The file holds the paper's values, not the results of a run. Its row for 44.3 pull requests per developer names the frame of the first computation, whose line in Figure 4 ends at about 43.4, so its names are not proof of which computation gave a printed value."

## Non-material points

1. **Registry "correction".** `CHANGELOG.md:6` says "is corrected, in the brief and in the registry summary". The old summary never had the wrong sentence.
   - Fix: "is corrected in the brief; the registry summary now names the frame of each figure".
   - Apply the same in the work record's `primary_flow` ("one sentence of the brief and of the registry summary is corrected") and `changelog.reason`.
2. **Implementation record, decision 6:** "differs in one point" is not so. The report did not announce the registry-summary edit, the Table I comment outcome in this form, the rule-5 pointer table or the card's *Next* edit.
   - Fix: "Against the report in the issue, the change differs in these points:" and list them. Add the registry and card edits to *For the maintainer to weigh*, item 1.
3. **Implementation record `:59-60` and `:239`:** "three files that exist only in the first commit". Only `expected/paper_values.csv` and `R/check_paper.R` exist only there.
   - Fix: "two files that exist only in the first commit, and that commit's `README.md`".
4. **Brief `:696-699`:** "median taken over the accounts" covers Figures 7 and 9, but Figure 9 takes the mean (`R/04_figures.R:500-507`).
   - Fix: "with the median (Figure 7) or the mean (Figure 9) taken over …".
5. **Brief `:305`:** "One series in those figures is not on that sample". The code's Figure 13 spend series also uses the whole panel (`R/04_figures.R:351-357`).
   - Fix: "One series in Figure 4 is not on that sample".
6. **Brief `:1145-1150`,** *Between the paper and its code*, omits two items.
   - Add: "Figure 11's timing leaves out only templated events, so automated accounts can start it (`R/figure_data.R:151`), and Table IV's comment counts include templated events".
7. **Brief `:1081`:** "the size of the reviewer pool" could be read to cover rows that use the load ratio.
   - Fix: "the number of reviewers in a month". Add "Rows that use the load ratio rest on the pool's growth and keep this mark."
8. **Gap map (`register.md:1029`):** "which only the authors hold". The firm holds the data too.
   - Fix: "which are not published".
9. **Card *Next* (`:882`), `state.toml` `next_action` and the `governance/memory.md` entry** omit the rule proposal that issue #236 places before HUM-3 is labelled again.
   - Fix: insert "the short rule proposal on points M1 to M3 of review 1 of version 3;" before the re-labelling.
10. **Card `:791-792`:** "the source does not define the denominator" is a judgment made before the code was read.
    - Fix: add "(as rated on 2026-12-26, before the code was read)".
11. **Brief `:660`:** "so the data reach into May 2026" is an inference placed before its marker.
    - Fix: move it after "*Repository reading*".
12. **`research/hypotheses/nodes/REV.md:69`:** "These load and coverage figures are descriptive organization-level series". By the code, and by footnote 5, the coverage shares are on the estimation sample.
    - Fix: "These load and coverage figures are descriptive series (the load on the company's pull requests, coverage on the estimation sample)". Rebuild the register.

## Matters for the maintainer

- Every author, labeller, rater and reviewer here is a Claude model. No model outside the family checked the change.
- Step 4 may re-rate the occurrence row's strength. Rule 6 turns on a "defined" denominator, the code now gives two definitions, and both raters named `Moderate` as the alternative.
- The extras beyond the approved step's words, and the question of a request to the authors, remain yours.
- The REV-1 review-lead timing question belongs to that card's next labelling.

## Limits

- I am a Claude-family model. My model, `claude-sonnet-5-6`, also made both Flow C reviews of 2026-12-25, and review 1 proposed the wrong sentence. I checked that sentence against v4 and the code and did not rely on those reviews.
- The code was read, not run, and it has no data. Statements describe the published code, not what was run for the paper.
- v1 to v3 were not opened, so the v3 quotations and values were not checked.
- The maintainer's decision cards are not visible to me.
- The figure readings are from vector geometry and are approximate.

## Independent review record

- **Primary agent:** `claude-fable-5-2`.
- **Independent reviewer:** `claude-sonnet-5-6`.
- **Session:** clean reviewer subagent. No access to the author's notes.
- **Flow reviewed:** Flow D with same-PR final verification.
- **Materials and originals:** as listed above.
- **Numbers recomputed:** matrix rows and derivations, claim counts, locators and Figures 2 and 4. Model results cannot be recomputed without data.
- **Rival and diagnostic conclusions:** no matrix conclusion changed. The four measurement rivals were checked as brief content only.
- **Full-check scope:** the whole diff, the brief, and every non-governance use of the source.
- **Review round:** 1.
- **`verification_id` confirmed:** none. `issue-236-2026-12-27-p-2026-12-code-reading-review` is not confirmed at this head.
- **Model-diversity check:** unavailable.
- **Outcome:** Corrections required.
- **Discrepancies found:** M1 to M4 and non-material points 1 to 12.
- **Corrections completed:** none (read-only review).
- **Human decision required:** none to make these corrections.
- **Review date:** 2026-12-27.

The corrections need a new commit and a repeat review. If that review falls after 2026-12-27 UTC, the proposed `Last verified` date must change with it.

**Corrections required**
