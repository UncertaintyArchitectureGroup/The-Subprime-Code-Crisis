# Issue #177 AC-6, HUM-3 intake batch 2: independent review 1, part B (P-2026-37, P-2026-38)

- **Reviewer model:** `claude-sonnet-5-6`, clean session, no access to the author's notes. I wrote none of the reviewed work. Authors as stated: opus `source-reviewer` sessions (briefs) and `claude-fable-5-2` (shared files and implementation record).
- **Date:** 2026-12-21. **Reviewed head:** `fe6133f` (`fe6133f455cabb0f617be9b55e09440d878567a8`). **Base:** `c0d361b`.
- **Authority:** this report carries no user authority. Statements about the maintainer's decisions (order of intake, merge of batch 1, host approval) are the author's statements, which I have not verified.

## Outcome: `Corrections required`

There are four material findings and six non-material ones. The numbers, quotes and locators of both briefs that I checked match the originals. All HUM-3 direction labels stand. The defects are one strength mark, two statements about the P-2026-38 lines-of-code result and record, and one changelog sentence. I assign no verdict on the hypothesis.

## Start-of-work declaration

- Active issue and plan: #177 (HUM-3), AC-6; #143. Scope approval is taken from the author's record.
- Role: `independent-reviewer`. Flow: A.
- Files in scope: the two briefs, and the P-2026-37 and P-2026-38 parts of `evidence/SOURCES.md`, `evidence/primary/README.md`, `REFERENCES.md`, `CHANGELOG.md` and the implementation record.
- Source IDs: P-2026-37, P-2026-38.
- Evidence review and integration audit: both under review. Content synchronization assessment: required.
- Substantive-change discussion: not triggered by this review.
- Playbooks: status model, evidence review, integration audit, independent review, templates.

## Read in full (first to last line)

- **Instructions and doctrine:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, and the skills `independent-review`, `flow-a-intake` and `validator-pitfalls`.
- **Playbooks:** `independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`.
- **Named sections:** `templates.md` lines 1 to 200, which include the *Source strength checklist*; it has no heading for an evidence brief standard, which I read in `evidence/README.md` and `evidence-review.md`. From `hypothesis-evaluation.md`, the rubric with *Concerns* and *Caps*.
- **Work under review:** the HUM-3 card, the implementation record, both briefs, `evidence/SOURCES.md`, and the diffs of the shared files.
- **Originals:** both, every page.

## Originals opened

| Object | Result | SHA-256 |
| --- | --- | --- |
| `arxiv.org/pdf/2508.11034v2` (29 pages) | 200; Figures 1, 2, 3 rendered | `530fa8cd…44b2a556`, matches the record |
| `arxiv.org/abs/2508.11034` | 200 | not hashed |
| `arxiv.org/pdf/2508.11034v1` (31 pages), to check the version note | 200 | `994d2d7f…0af2b5a9`, matches |
| `sscalabrino.github.io/.../TSE2026MoreCodeLess.pdf` (14 pages) | 200; Figures 1, 2, 3 and Tables V, VII, VIII rendered | `2e228e9a…8207c85f`, matches |
| `doi.org/10.1109/TSE.2026.3679627` | redirects to ieeexplore; refused by the proxy (403) | not opened |
| `blog.se.com/...plc-coding/` (cited for the conflict mark) | refused by the proxy (403), one try | not opened |

I did not work around either refusal, and did not use WebFetch to reach the refused blog.

## Commands and results

- `claim_check.py`, P-2026-37 (`pdftotext -layout`, text `20e9e6ed…f146b91`): quotes 41 found, 0 not found; numbers 141 found, 0 not found.
- `claim_check.py`, P-2026-38 (`pdftotext` default, text `5bbba024…df06b4e4`): quotes 48 found, 0 not found; numbers 255 found, 7 not found.
- The seven not found are all acceptable:
  - 7.5 years, 94%, 86% and 97% are correct approximate readings of Figures 1 and 3.
  - 68% and 23.3% are correct derivations.
  - 181 is an issue number.
- P-2026-37 has no unfound number and P-2026-38 only seven, so fewer than ten per brief exist to check.
- By hand, I checked more than fifteen found numbers per brief behind the HUM-3 section:
  - P-2026-37: the Table 2 coefficients, errors and p-values, the Table 3 medians, the Table 4 range.
  - P-2026-38: 42.99 and its interval, the odds ratios and intervals for all, open, closed, interaction, session 1 and subgroup, the average marginal effect, the BSc, MSc and D4 values, Table VII lines of code.
- I recomputed the derived values of both briefs by inline `python3 -I` script; all reproduce. This includes the Table 4 denominators (only 78, 156, 234, 312 fit up to 319) and the MSc E4 range of about −7 to +26. See N2 for one wording defect.
- In a copy of the worktree:
  - `repository_validator`: passed.
  - `evidence_state_check`: passed.
  - Repository Intelligence `verify`: fresh.
  - Unit tests: 298, OK.
- The gate was not run, as instructed. The worktree stayed clean.

## Material findings (ranked)

### M1. P-2026-38: the conflict-of-interest `Major concern` rests on a page that was not opened or registered

**Location:** `evidence/primary/2026-martin-lopez-more-code-less-understanding.md`, lines 369-390 and 396-402.

**Problem:**
- The paper shows only that one of nine authors is at Schneider Electric.
- That the company sells a tool of the kind studied rests on an unregistered blog page. The author saw it only as web-fetch extracts, which show no price or sales terms, and I could not open it.
- `AGENTS.md` requires every material factual claim to trace to a registered source. Earlier conflict items of this kind cite registered pages (D-2026-08 to D-2026-16).
- The mark is decisive. With `Major concern`, a result with indirect fit derives `Weak`. Without it, randomised results (a), (b) and (d) would be `Moderate` with indirect fit, and could be `Strong` with direct fit.

**Exact fix:** replace the whole bullet from "- Conflict of interest: Major concern." to "…and each count below falls by one." with:

> - Conflict of interest: No concern. Funding is stated (acknowledgements, page 14): project PID2024-156482NB-I00, "funded by MICIU/AEI/10.13039/501100011033 and by the ESF+", and the Swiss National Science Foundation (project 219294). A conflict-of-interest statement is not stated: none was found on the title page, in the footnotes, in sections I to VI or in the end matter. An industry affiliation is visible: page 1 says "Ana Lourdes Sanz is with Schneider Electric"; her role, and whether the company's staff took part, are not stated. The other eight authors are listed at universities. Product and judgment: the study evaluates AI coding assistants. Neither the paper nor any opened and registered page read for this brief shows that Schneider Electric sells a tool of that kind (a company blog page about a PLC code copilot was seen only as web-fetch extracts, and a direct request was refused), so no qualifying vendor link is established. Re-judge this item if such a page is opened and registered.

Replace the five count lines with:

> - (a) randomised; none;
> - (b) randomised; none;
> - (c) randomised, subgroup; one (precision);
> - (d) randomised; none;
> - (e) descriptive; two (confounding, precision).

In the implementation record, after line 144 ("The reviewer is asked to judge."), add:

> Review 1, part B, did not accept the mark: the page is neither opened nor registered. The brief now marks `No concern`.

**Alternative:** the maintainer allows the host, the page is opened and registered as a `D-` source, and `Major concern` is then re-judged on it.

### M2. CHANGELOG says all four works concern AI-produced code

**Location:** `CHANGELOG.md`, line 6.

**Present:** "All four bear on how checking responds to AI-produced code: review depth over reviewer experience, gaze time on labelled code, elapsed review times, and understanding of one's own code."

**Problem:** this is false for two of them.
- P-2026-37 studies recorded GPT use by authors or reviewers. Its brief says it is "neither a study of AI-written code arriving at reviewers nor a study of a tool given to reviewers".
- P-2026-36 used human-written code labelled as LLM-generated.

**Replace that sentence with:**

> All four bear on how checking or understanding behaves where AI is in use or thought to be: reviewer behaviour on agent pull requests over experience (P-2026-35), gaze time on human-written code labelled as LLM-generated (P-2026-36), elapsed times of pull requests that record GPT assistance (P-2026-37), and understanding of one's own code written with and without AI assistants allowed (P-2026-38).

### M3. P-2026-38: the lines-of-code coefficient is read as contrary evidence and described beyond the paper

**Locations:** the same brief, lines 200-204, 287-294 and 311.

**Problems:**
- Line 311 says "Against it". OR 1.00 is a main effect on correct answers, not a treatment-by-size interaction. It cannot test whether the loss grows with volume. This reads an uninformative non-significant coefficient as evidence, and lines 289-293 say the two results "point different ways".
- Line 202 says the count is "all the code of the submission". The paper never defines its LOC variable; page 6 speaks of "more written code".
- Line 288 says the study "does not record how … large the programs were". It did record LOC, used it as a covariate and normalised editor switches by it. It does not *report* program sizes.

**Exact fixes:**

(a) Replace lines 200-204 with:

> - **Lines of code: no association detected.** Locator: Table VII, page 10. In the model of correct answers the coefficient for lines of code is OR 1.00, 95% CI [1.00, 1.01], p = 0.529. The paper does not say whether the count covers the whole submission or only the code written in the task, and it is not a count of content accepted from AI. It is a main effect; no interaction of lines of code with treatment is reported.

(b) Replace the paragraph at lines 287-294 with:

> For HUM-3 the main gap is volume. The study does not record how much generated content people accepted, does not report how large the programs were, and does not measure how long people spent checking them. One descriptive result bears on the idea that understanding falls as the amount of content rises: the task with the largest completeness gain had the largest loss (up to 12 people, confounded with task and student group). The lines-of-code coefficient is a main effect on correct answers, not an interaction with treatment, so it neither supports nor counts against the idea. Completeness is functional output per author; it is not content per receiver.

(c) In line 311, replace "Against it, lines of code show no association with correct answers (OR 1.00, 95% CI [1.00, 1.01], p = 0.529; Table VII). Neither isolates accepted content, and delegation was not logged." with:

> The lines-of-code coefficient (OR 1.00, 95% CI [1.00, 1.01], p = 0.529; Table VII) is a main effect, not an interaction with treatment, and does not test this clause either way. Nothing isolates accepted content, and delegation was not logged.

The direction `Cannot distinguish` is unchanged.

### M4. The account of screening record H16 is wrong

**Locations:** implementation record lines 124-127, and the brief, lines 460-461.

**Problem:**
- The record says H16 "kept only the loss" and that the brief adds "the professionals-and-researchers subgroup without a detected difference".
- The Candidate Register's H16 `diagnostic_assessment` already says "professionals and researchers only OR = 0.55 [0.17, 1.79], not significant; answering time … not robust".

**Exact fixes:**

(a) Implementation record: replace lines 124-127, up to "one test-writing task)", with:

> - **P-2026-38 (H16).** The record's main numbers hold, including the professionals-and-researchers subgroup without a detected difference. The brief adds results on both sides that the record left out (almost no loss for BSc students; closed questions without a detected difference; a larger loss in session 1 and on one test-writing task)

Keep "and marks prediction 3 `Cannot distinguish`, …" after it.

(b) Brief: replace "The record says "May support part 2 prediction 3" and keeps the loss only. It omits" with:

> The record says "May support part 2 prediction 3". It carries the professionals-and-researchers subgroup (OR 0.55, not significant) and says the answering time is not robust, but omits

## Non-material findings

**N1. P-2026-38 brief, two one-sided author statements.**
- Lines 268-270: after "…reduced effectiveness"." add:
  > They add that even then they expect "human oversight, accountability, and collaboration" to remain central.

  The original reads "we expect human oversight, accountability, and collaboration remain central".
- Line 426-427, after the ceiling-effects limit, add:
  > The authors argue that a ceiling would bias the effect toward zero, so the −5.95 points are "conservative rather than inflated" (page 11).

**N2. P-2026-37 brief, lines 207-209.** "At most 2,734 observations" gives an upper bound on the residual spread, not "about 1.95".
- Replace "If the regression had at most 2 × 1,367 = 2,734 observations in two equal groups, a standard error of 0.0745 implies" with:
  > With 1,367 observations in each of two groups, a standard error of 0.0745 implies
- After "…2 to 36 hours." add:
  > Fewer merged controls would imply a smaller value, but still far wider than the boxes unless there were only a handful.

The conclusion holds.

**N3. P-2026-37 brief, lines 35-36.** The abstract page does show arXiv's own DOI (10.48550/arXiv.2508.11034).
- Replace "shows no comment, journal reference or DOI" with "shows no comment, journal reference or publisher DOI (only arXiv's own DOI)".

**N4. Stale text in both briefs.**
- P-2026-37 line 435: replace "bibliography entry to be added in this PR by the calling session" with "bibliography entry added in this PR".
- P-2026-38 line 489: replace "bibliography entry to be added in this change by the calling session" with "bibliography entry added in this change".

**N5. P-2026-38 brief, line 91-93.** The experience summary leaves out BSc students, the largest group and the one with almost no loss. Figure 1 shows a median of about 2 years.
- Replace "Median about 3 years of programming overall, 3 for MSc students" with "Median about 3 years of programming overall, 2 for BSc students, 3 for MSc students".

**N6. Author model ID.** Both briefs name `claude-opus-5-6` as the primary agent. The implementation record (lines 17-18) and my task say only the P-2026-38 session reported an ID. The calling session should say which is right for P-2026-37 and correct either the brief's "Primary agent" line or the record. My independence is unaffected.

## Checked and accepted

**HUM-3 directions.**
- All part, prediction, remedy and rival labels in both briefs stand. None is more or less favourable to the card than the original supports.
- P-2026-37: keeping the faster times as a contrary observation under `Cannot distinguish` is right, because higher volume per receiver is not shown.
- P-2026-38: prediction 3 as `Cannot distinguish` is consistent with how the card treats the self-check studies that HUM-1 also predicts.
- Non-significance is otherwise kept as "no difference detected". Elapsed time is not read as checking time.

**Judgment calls.**
- P-2026-37 conflict `No concern` and facts for the E3 cap: accepted.
- Phase-median precision `Major concern`: defensible, although "p < 0.05" could be read as a p-value (`Minor concern`). It does not change the derived strength.
- P-2026-38 selection `Minor concern`: accepted as a judgment. Eight of 21 exclusions depended on output, and the brief says so.

**Screening differences.** All H08 items hold. For H16, items 2, 3, 4, 6 and 7 hold; item 1 is M4.

**States.** `Reviewed brief`, `In progress`, `Last verified —` and the disclosed `Corrections required` placeholder follow the practice of earlier intakes, which the batch 1 review accepted. The briefs describe the placeholder accurately.

**Registry, index and bibliography.** The P-2026-37 and P-2026-38 entries match the briefs and originals.

**Duplicates.** No other version or same dataset is registered. The shared authors with P-2026-08 and P-2026-24/25 are recorded.

**E3 facts.** Accurate for both.

## Limits

- I did not open the publisher's version of P-2026-38, either replication package or the Schneider blog.
- I did not read the GitHub issue or project thread, and did not repeat the author's web search for other versions of P-2026-37.
- Part A sources (P-2026-35, P-2026-36) were not reviewed, except where the changelog sentence names them.

**Outcome: `Corrections required`**
