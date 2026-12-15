# Issue #147, C2 intake batch 7: independent review 1

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`). I ran as a read-only subagent and had no access to the author's working notes or scripts.
  - Disclosure: the attribution reminder in this environment carries the session URL `session_01K7YjB1KYFN27bYPXvtxJa3`. That is the same parent session as earlier batches.
  - I am a different model from the author, who is named in the briefs as Claude Fable 5.2. I ran in a separate context, but I was launched from the same parent session.
- **Date:** 2026-12-15.
- **Commit reviewed:** `d8dc4f2` on base `022a710`, detached in the worktree `/tmp/review147p`. HEAD was confirmed as `d8dc4f2` and the working tree was clean.
- **Flow reviewed:** Flow A (Add source) for P-2026-24 (K41) and P-2026-25 (K42).
- **Review round:** 1.
- **Rules read:**
  - `AGENTS.md`: the evidence and claim-type rules, competing explanations, the canonical source state model, the Flow table and short rules, the completion and verification gates, and the PR rules.
  - `governance/independent-review.md` and `governance/evidence-review.md`, both in full.
  - The source strength rubric in `governance/hypothesis-evaluation.md`, including the rule that a missing or unstated item counts as `Major concern`, and conflict-of-interest item 6.
  - The independent review record template and the source strength checklist in `governance/templates.md`.
  - These cards in `report/appendices/mechanism-hypotheses.md`: DES-1/DES-2, ALT-1, ALT-3 and ALT-5 in full, and DEBT-1.
  - Register entries K41 to K44 in `governance/reviews/issue-147-2026-12-01-c2-candidates.json`.
  - The batch 6 review 1 record in full and the header of the review 2 record, for shape and for the conflict-of-interest precedent (N10).
  - The batch 7 implementation record and work record, read only after my own reading of the originals. I relied on neither for facts.
- **Originals opened by the reviewer:** the files are treated as untrusted. Python ran with `-I`, from scripts in `/tmp/rv7/`.
  - **K41** (`/tmp/rev7/k41/`):
    - `paper.pdf`: arXiv 2601.16809v3, 12 pages per `pdfinfo`, sha256 `dd0c838048b9521f…`.
    - I read `k41.flow.txt` in full: abstract, sections 1 to 9, Tables 1 to 5, the captions and printed numbers of Figures 1 and 2, Data Availability and the Acknowledgement. I did not read the reference list.
    - `k41.abs.txt`: submission history v1 Fri 23 Jan 2026, v2 Thu 12 Nov 2026, v3 Sat 14 Nov 2026. Comments field: "This paper has been submitted to a conference and is currently under review".
  - **K42** (`/tmp/rev7/k42/`):
    - `paper.pdf`: arXiv 2611.21784v2, 60 pages, sha256 `5b41367adbfbe975…`.
    - I read `k42.flow.txt` in full: sections 1 to 13, Tables 1 to 19, the captions and printed numbers of Figures 1 to 10, Data Availability and the Acknowledgement.
    - From the reference list I read only entries [27], [82] and [83].
    - `k42.abs.txt`: v1 Mon 16 Nov 2026, v2 Thu 19 Nov 2026, with no comments field.
- **Recomputed by script:**
  - **Quotations.** `/tmp/rv7/q.py` runs a normalised substring check (NFKC, unified quotes and dashes, whitespace collapsed, with a lenient pass that ignores line-break hyphenation) against `flow.txt`, `txt` and `abs.txt`.
    - Every quotation of the papers in both briefs is verbatim.
    - The only strings not found are repository phrases: register wording and the placeholder state. Two more are in the repository, not the papers: "Static complexity alone…" is in the DES-1 card, and "May weaken DES-1" is in the register. "The 5,600 commits that modify our lines" is in K41 at §3.2.
    - I checked every locator by hand against section headings and tables.
  - **Arithmetic.** `/tmp/rv7/calc.py` covers every number in both "Derived calculations" sections:
    - 1,470; 2,802; 2,794 from Table 4 (3 Copilot and 5 human PRs dropped); 325; 88.9%; 648,959 (Figure 1 at day 0); 6,112; −6.5; 10.0 weeks between the merge medians.
    - 644,857 and 644,177; 177,787; 41.69%; 215; 0.0585; 74.9%; 5,300; 254; 1,816 (87.73%); 618; 47.5; the Table 10 to Figure 10 sums (24/19/1 and 1/40/3); 91.0% and 96.6%; 1,055.
    - All match the papers.
  - **Transcribed numbers.** I checked every interval and count in the brief findings, registry rows, index lines, `REFERENCES.md` entries and changelog against the papers' tables and text.
- **Checks run on `d8dc4f2`:**
  - `python3 -m tools.repository_validator` reported "Repository contract passed."
  - `python3 -m tools.evidence_state_check` reported "Evidence-state integrity passed."
  - `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` reported "Repository Intelligence context is fresh."
  - `git diff 022a710 d8dc4f2 -- report protocols governance/status-model.md` is empty. The changed paths are limited to `evidence/`, `governance/reviews/`, `governance/work-records/`, `CHANGELOG.md`, `REFERENCES.md` and the RI output.
  - `git grep` at `022a710` over the stated scope for the arXiv IDs, both titles and "Begoug" found no hit, as the briefs state.
- **Full-check scope and sample:** no matrix row, verdict or report use is added, so nothing is load-bearing in the #163 M4 sense. I nevertheless checked every finding, number, quotation, direction row and source strength item in both briefs, plus all four summary surfaces (registry, index, references, changelog). No sampling was used.

## Outcome

**Corrections required**

## Material findings

**M1. P-2026-24: the post–mid-May 2025 result is omitted, although the abstract and conclusion foreground it. The calendar-time limits are reported only on their adverse side.**
- **Brief:**
  - "Calendar time is not separated from the agent" (findings) reports only the repository × merge-month estimate (0.96 [0.74, 1.24]) and the merge-date medians.
  - Repository interpretation: "not for Devin over the whole period … and not when repository and merge month are held fixed together".
  - The ALT-5 row: "Agent tiers were merged in different months and the result is not confirmed within repository and merge month".
  - The registry row and `REFERENCES.md` entry also omit it.
- **Source:**
  - §3.3, Calendar time: "When we keep only the PRs merged on or after May 16, 2025, the release of Codex [48], instead of the full cohort, the HR is 0.70 [0.57, 0.84] for agent-attributed code, 0.73 [0.58, 0.92] for the supervised assistants and 0.61 [0.44, 0.84] for Devin, although only 133 Devin PRs remain. Within this period, Devin code is therefore also modified later than human code, so the difference between the tiers in the full cohort may partly reflect when their PRs were merged."
  - Abstract: "among PRs merged after mid-May 2025, code from both the supervised assistants and Devin is modified later". The same result appears in the RQ1 Summary, §6.2 and §9.
- **Why it matters:**
  - This is a favourable result for agent code.
  - It is also the authors' main explanation for the tier difference, and it bears directly on the ALT-5 row. The brief's "not for Devin" is true only for the full cohort.
  - `AGENTS.md` requires that positive, negative and limiting evidence be preserved.
- **Correction:**
  - Add a findings bullet with the three post–16 May estimates, the 133 Devin PRs, and the authors' reading that the tier difference "may partly reflect when their PRs were merged".
  - Qualify the Repository interpretation and the ALT-5 row: within the later period both tiers are modified later, but stratifying by repository and merge month does not confirm the supervised-assistant estimate.
  - Mention it in the registry row, for example "Devin also later among PRs merged after 16 May 2025 (0.61, 0.44 to 0.84; 133 PRs)".

**M2. P-2026-25: "significant under the structural definition only" is wrong.**
- **Brief, findings bullet heading:** "Within repositories, the human-supervised difference is significant under the structural definition only."
- **Source:**
  - §7.2: "Within repositories, however, human-supervised code is retained longer when each PR counts once (HR = 0.765) and under the structural definition."
  - Table 10 (repository-clustered, within): human-supervised 11 longer / 10 none / 1 sooner of 22. §11.2 adds that the structural result also holds "with file covariates (0.742, [0.487, 0.967])".
  - The §6.2 quote the brief uses is about all lines with each line counted once, not about every within-repository specification.
- **Why it matters:** the heading contradicts the brief's next bullet ("11 of the 22 within-repository specifications"). It understates the within-repository human-supervised result. The registry row is not affected.
- **Correction:** replace the heading with "Within repositories, all lines, each line counted once: significant under the structural definition, not the syntactic one". Add that the PR-weighted within-repository estimate (0.765) is also significant, and that 11 of 22 within-repository specifications report retained longer.

**M3. P-2026-25: the DES-1 row and the source hypothesis comparison overstate the absence of adverse results for Devin, and omit the window-variant permutation results.**
- **Brief:**
  - DES-1 row: "The source finds no earlier modification of merged agent lines that survives repository clustering".
  - Source hypothesis comparison: "this source finds no adverse difference that survives its own checks".
- **Source:**
  - **Hunk level.** §5.2 Step 4: the Devin hunk estimate is 1.56 with "95% CI [1.07, 2.28]" under clustered errors. The Table 6 note says: "The pooled Devin hunk estimate (1.56) is also significant with repository-clustered errors". Small and large Devin blocks are significant too: 1.736 [1.11, 2.71] and 1.440 [1.01, 2.05].
  - **Line level, restricted cohort.** §5.2 Step 5: dropping the 142 early PRs and censoring at 150 days gives 1.717 "([1.010, 2.916])", with repository-clustered errors.
  - **Window variants.** §10.1: "Against permuted labels, the median across-repository hazard ratio is beyond chance in every variant (𝑝 = 0.008 to 0.040) except the full window (𝑝 = 0.052). The count of 'sooner' verdicts under repository clustering is beyond chance only with eight months of follow-up (𝑝 = 0.046, Figure 6b)."
  - **Human labels.** §8.2 shows more corrective modifications for human-supervised code (p = 0.038; 0.076 after Bonferroni). The brief reports this elsewhere.
  - **The authors' own claim is narrower.** It covers the full window and the variance estimator only (§11.2: Devin "shows no difference that survives the variance estimator"). The window dimension was added after seeing results (§4.8).
- **Why it matters:**
  - DES-1 is the card the register expects this source to bear on. "Survives repository clustering" and "survives its own checks" are factually wrong as written.
  - The window-variant permutation results are adverse signals for Devin across repositories. No findings bullet reports them.
- **Correction:**
  - Rewrite the DES-1 sentence along these lines: "across repositories, Devin hunks (1.56 [1.07, 2.28]) and, on the cohort with at least eight months of follow-up, Devin lines (1.70–1.72, lower bound about 1.00) are modified sooner under repository clustering. In the full window the count of such verdicts is no more than permuted labels give, and within repositories nothing is detectable."
  - Make the same change to the source hypothesis comparison.
  - Add a findings bullet for the §10.1 window-variant permutation results, flagged as post hoc (§4.8).
  - The direction `Cannot distinguish (indirect; weak)` can stand.

## Non-material findings

**N1. P-2026-24: "not when every line counts once" is too general.**
- **Brief, Repository interpretation:** the favourable result holds "not when every line counts once".
- **Source, §3.3 Task type:** "Without weighting, the supervised-assistant difference is now significant (0.77 [0.61, 0.96])" within repository and task type.
- **Correction:** add "except within repository and task type (0.77 [0.61, 0.96])".

**N2. P-2026-24: the source-author interpretation quotes only the limiting half of §6.1.**
- The brief quotes "Survival also does not imply quality, since stable code may lie in rarely changed parts of the system."
- It omits the next sentence: "However, RQ2 shows that agent-attributed code is modified for much the same reasons as human code, so we see no sign that its defects surface later within our observation window." The RQ2 Summary says the same.
- **Correction:** quote both sentences. Note that P-2026-25 shows the RQ2 classifier family is unreliable (κ 0.38 for keyword rules in P-2026-25's version).

**N3. P-2026-24: the paper contradicts itself on "any design", and the brief does not note it.**
- §1, §6.1 and §9 say agent code is not modified sooner "in any design we examined", including the hunk level.
- Yet §3.3 reports "Without weighting, Devin hunks are modified sooner (HR = 1.24 [1.00, 1.53], 𝑝 = 0.049)". §6.5 also reports Devin lines "modified somewhat more often within two weeks (12.0% vs. 9.6% of lines)".
- The brief reports both numbers but not the contradiction.
- **Correction:** add one sentence. Also qualify the registry row's "agent-attributed lines are not modified sooner" as "in the paper's line-level designs".

**N4. P-2026-24 Derived calculations: two explanations are wrong or overstated.**
- **The two Devin estimates.**
  - The brief says "Two Devin estimates differ in the second decimal without explanation": 0.95 in Table 3, 0.96 in Table 4.
  - §3.2 explains the difference: "A second model replaces is_agent with one indicator per tier, and a third with one indicator per agent." Table 3's Devin column comes from the tier model and Table 4 from the per-agent model, so the two need not agree.
  - **Correction:** reword.
- **The single large Devin PR.**
  - The brief says the single Devin PR holding 41.6% of Devin's lines is "why" the unweighted rate is lower.
  - The Table 2 note says: "because its large PRs are modified less often than its small ones, and its largest PR adds 41.6% of its lines".
  - **Correction:** use the paper's reason. P-2026-25 §5.2 adds that the five largest Devin PRs hold 50.2% of Devin lines, with 5.5% of those lines modified.

**N5. P-2026-24 registry row: "within repository and merge month the estimate is 0.96 (0.74 to 1.24)" does not name the group.**
- The estimate is the supervised-assistant HR (§3.3).
- **Correction:** write "the supervised-assistant estimate".

**N6. P-2026-24: an omitted adjustment.**
- §3.3: "Adjusting for the history of each line's file moves the agent HR to 0.88 [0.79, 0.98] … About a quarter of the difference is explained by the files that the PRs change, but the difference remains." §6.2 also states that 35.6% of supervised-assistant lines are in test files, against 24.1% of human lines.
- **Correction:** mention both in the Confounding item or the findings.

**N7. The two briefs treat measurement validity inconsistently.**
- The P-2026-24 Measurement item is `Major concern` and counts "Time to first change of a line is a proxy for later change need and is not effort".
- The P-2026-25 item is `Minor concern` and says the same proxy gap "is a matter of fit to the hypothesis".
- The outcome is the same in both papers. Under rubric item 4 ("whether the outcome measure is valid for what it claims"), the P-2026-25 treatment is the correct one.
- P-2026-24's Major rating can still rest on its unvalidated intent classifier and its tracker (P-2026-25 §4.5: 93.3% precision; 26,963 moved or renamed lines counted as modified).
- **Correction:** remove the proxy argument from P-2026-24's Measurement item and cite the tracker and classifier instead.
- The derived strength is `Weak` either way, because fit is indirect.

**N8. P-2026-25 Derived calculations: the cross-paper Devin comparison is not like for like.**
- The brief compares 1.06 [0.41, 2.08] (line, unweighted, identity tracker) with P-2026-24's 0.95 [0.82, 1.11] (PR-weighted).
- The like-for-like P-2026-24 estimate is in Table 3, "Line, unweighted": Devin 1.06 [0.65, 1.71]. The point estimate is the same and P-2026-25's interval is wider.
- **Correction:** use that estimate.

**N9. P-2026-25: "Not discussed by the authors" is inaccurate, and "lower bound" is unsupported.**
- The authors do discuss this:
  - §12.2: "The curve covers measurement choices, not modeling choices such as covariates".
  - §12.3: "All our data come from one dataset, AIDev … Whether the agent effects themselves generalize needs replication on other datasets".
- That the range shown is "a lower bound on what other cohorts might show" is a repository inference the source does not establish.
- **Correction:** reword it as a bounded repository remark and cite §12.2 and §12.3.

**N10. P-2026-25 Research question, design and population: the "Manual validation" line overstates the first author's labelling.**
- The line says "By the first author: … 200 human-baseline PRs".
- §4.3: rules labelled most of these PRs; the first author reviewed 26 by hand and relabelled 100 from their pages.
- **Correction:** state that.
- Also, Figure 1 ("200 human PRs checked (100 by two raters)") sides with §12.1 in the reporting gap the brief notes. Cite it there.

**N11. P-2026-25: early-period and agent self-modification results are omitted.**
- **Early period:**
  - §5.2: "In the first weeks after merge, lines of both tiers are modified slightly sooner than human lines: 30 days after merge, 88.8% of human-supervised lines, 88.2% of Devin lines, and 90.4% of human lines are still unmodified".
  - §7.2: human-supervised piecewise HR is 1.20 [0.67, 2.15] in days 0 to 30, and 0.45 [0.23, 0.90] in days 30 to 90.
- **Agent self-modifications** (§9.2, §11.5): Devin self-modifies after a median of 2.8 days, and 14 of 20 sampled self-modifications belong to the original PR's work. The authors conjecture that such follow-ups "may be reviewed less carefully".
- **Largest agent share:** the brief says it is 29.9%, but §9.2 also gives 37.7% when each pair of original and follow-up PR counts once.
- **Correction:** add these. The early pattern is the one the "disposable code" question is about.

**N12. DEBT-1 is not mentioned.**
- The card says: "Changed lines, short-term rework and throwaway code are not debt stock".
- That is the clearest card statement of why line survival does not reach the debt and later-cost claim.
- **Correction:** add a DEBT-1 `Context` row, or name it in the DES-1 rows of both briefs.

**N13. Conflict of interest.**
- Both briefs rate it `No concern`: university authors, no product evaluated, no funding or conflict statement.
- This is consistent with the batch-6 N10 reading. Under the strict "unstated counts as Major" rule, the absence of a funding statement could be read otherwise.
- It does not change the derived strength. The maintainer question from batch 5 M3 and batch 6 N10 remains open.

**N14. Minor locators.**
- The P-2026-25 "Data (§4.2)" bullet places the window ("merged before 1 August 2025 and followed to 31 December 2025") in §4.2. It is in §4.5.
- The P-2026-25 Repository interpretation says choices "change whether agent code is reported as changed sooner or later". That holds for Devin. For human-supervised code the paper says the direction does not change.
- **Correction:** add "for Devin" in the first sentence.

## Confirmed by the reviewer

- **Identity and versions:**
  - Authors, affiliations and titles.
  - K41: v3, 14 November 2026 (v1 23 January 2026, v2 12 November 2026), the conference-review comment and the ACM placeholder venue.
  - K42: v2, 19 November 2026 (v1 16 November 2026), with no venue stated.
  - Page counts and sha256 prefixes.
  - The register's K41 version and dates differ from the abstract page, as the brief says.
- **Quotations:** every quotation from the papers in both briefs is verbatim and correctly located.
- **Numbers:** all other numbers in both briefs, both registry rows, both index lines, both `REFERENCES.md` entries and the changelog match the papers. All Derived calculations reproduce.
- **Reporting gaps:** the two gaps the P-2026-25 brief records are real: the second rater is not described in §4.6, and §4.3 and §12.1 disagree.
- **Dependence:** both briefs, the registry rows and `REFERENCES.md` treat the two papers as one evidence family. The re-runs of other studies are reported as the authors' approximations ("These are approximations, not reproductions", §10.2).
- **Design class and directions:**
  - Both papers are observational with controls.
  - Major-concern counts: two for P-2026-24 and one for P-2026-25. These are defensible apart from the consistency point in N7.
  - DES-1 and ALT-1 `Cannot distinguish (indirect; weak)` and ALT-3 and ALT-5 `Context` are justified by the card texts and the sources. Neither brief reads a null as equivalence.
  - The rows' wording needs the corrections in M1 and M3.
- **States and scope:**
  - `Reviewed brief` / `In progress` / `—`, with `Current use` set to `REFERENCES.md`, in both briefs and both registry rows.
  - The placeholder `independent_review = "Corrections required"` is disclosed.
  - No report, verdict, matrix, protocol or `Verified` state changed. All three checks pass.

## Not checked

- Plotted values not printed as numbers in figures (the K41 Figure 2 markers; K42 Figures 4, 6, 7 and 10 beyond their printed counts).
- The reference lists, except K42 [27], [82] and [83].
- Both replication packages.
- K41 v1 and v2, and K42 v1. No version comparison was made.
- Whether either paper has been accepted at a venue.
- The content of `agent-context.json` beyond the diff stat and the `verify` result.
- Earlier batches.

## Human decision required

None for this round. The maintainer may still wish to settle how the "unstated counts as Major" rule applies to conflict of interest when a paper has no funding or conflict statement (N13).
