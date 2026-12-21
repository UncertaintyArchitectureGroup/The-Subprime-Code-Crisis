# Issue #177 AC-4 (HUM-3 Flow E search): Independent Search Review 2, part A1 (primary arm records, correction round, H54, reruns of families 1 to 5)

- **Reviewer model ID:** `claude-sonnet-5-5`. Role: `independent-reviewer`, clean session, no access to the authors' notes.
- **Date:** 2026-12-21. **Reviewed head:** `d1036fd` (worktree `/tmp/rv177c`, read-only). **Base:** `b6f728d`.
- **Same-model disclosure:** the disconfirmation arm, review 1 part A and the failed review 2 part A each ran on my model, in separate sessions. I do not review the disconfirmation arm's own records (F01 to F18, D01 to D42). I read `second_arm`, F07, F11, F12, F13 and F16 only for merge and fix checks, and I do not confirm them.
- **Maintainer decisions:** statements about the maintainer's decisions come from the author and are unverified. I could not check them.

## Outcome: Corrections required

I found no defect in any of the 12 records I checked against the original (H43 to H54), and no missing mandatory field. The cause is one material omission and several non-material defects. The omission is a null or mixed Tier A work that my own general-web queries found and that is absent from the register, the query log and the registry. Flow E assigns no verdict, and I give none on HUM-3.

## Start-of-work declaration

- **Active issue:** #177, AC-4. **Live plan:** #143. Scope approval: not verified (author's statement only).
- **Role:** `independent-reviewer`, role-scoped reading. **Flow:** Flow E, Independent Search Review (`governance/evidence-discovery.md` section 14), part A1.
- **Files in scope:** the `governance/reviews/issue-177-2026-12-21-hum3-*` records. No Source ID changes state.
- **Evidence review:** no. **Integration audit:** no. **Content synchronization assessment:** not required, because this review is read-only and changes no repository file.
- **Independent reviewer:** me. **Substantive-change discussion:** possibly, for the maintainer's items.

## What I read in full

I read these from disk, first line to last, with no partial reads:
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md` and `evidence/README.md`.
- `.claude/agents/independent-reviewer.md` and the three skills `independent-review`, `evidence-scout` and `validator-pitfalls`.
- `governance/independent-review.md` and `governance/evidence-discovery.md`.
- In `governance/templates.md`, the sections *Search Strategy comparison fields* and *Candidate Register*.
- `research/hypotheses/HUM-3/card.md`.
- The strategy, the discovery report, the correction-round report and review 1 part A, whole.
- The findings section of review 1 part B (lines 247 to 357).
- A script dump of every field of H43 to H54 and of all 25 H and F records that carry `corrections`. I wrote it to `/tmp/a1out/` and read it whole.
- Query entries Q52 to Q79 and the `arms` and `review_found` blocks.

I did not read `evidence/SOURCES.md` linearly. I used it for duplicate checks only (grep on identifiers). Review 2 part B was not read in full; I read only what H54 needed.

## Commands and results

I ran these in a copy of the worktree at `/tmp/a1run/wt`:

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed", exit 0 |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed", exit 0 |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | "context is fresh", exit 0 |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | Ran 298 tests, OK |
| Repository Gate | not run, as instructed |
| `tools/claim_check.py` (E7) | not checked: no brief is in scope |

**Script checks on the register (59 records):**
- Every Candidate Register field of section 12 is present and non-empty in every record.
- Every `search_provenance` has queries, channel and date.
- Every `inclusion_result`, `relevance` and `proposed_routing` is an allowed value.
- Routing counts are Tier A 33 Accept, 7 Context, 1 Hold, 1 Reject and Tier B 10 Accept, 5 Context, 2 Hold. They match report section 3.
- There are 17 Tier B records, within the cap of 20, and each carries a `routing_note`.
- The 13 `second_arm` blocks each carry 26 keys, including citation, version, entity, funding, conflicts, scope, external validity, replication and category.

## Task 1: review 1 part A findings

| Finding | Status | Notes |
| --- | --- | --- |
| 1(a) Add H43, H44, H45 | applied with a difference | The records are fuller than the suggested text. They add that the 24-hour figure is chart-only and that "over 330%" is uninterpretable. The differences are corrections of detail and do not change meaning. Section 3 (table), section 4 parts 1 to 3 and section 5 are all updated. |
| 1(b) Seven context items | applied | They are listed with reasons in `review_found.part_a`. `2607.24601` became H47. |
| 1(c) Reruns with firm names, a second channel, wider listings | applied | Q52 to Q65, plus extended-mode Q66 to Q69. |
| 2 Part 1 sentence | applied with a difference | The replacement text is part A's. The report's text differs from part A's in three places. (i) "H43 and H44" replaces "H43 (`2605.30208`) and H44 (ESEM 2026.93)". (ii) The H28 clause now says it "concerns maintainers' review activity", replacing "reports that treated maintainers review fewer pull requests". (iii) The closing sentence now says "Only H01 measures work per receiving person", replacing "Only H01 and H28 count receivers". The H28 change is the more careful reading, and it matches the registered brief's share-of-events carrying. It does not change meaning. |
| 3 Part 3 text | applied with a difference | F12 is described by its outcome. H24 and F13 are separated. Smaller batches carry the Tier B label. F13 now says "longer time to merge, which is elapsed time", not "3.5 times". H37 is dropped because it was re-routed. Meaning is unchanged or more accurate. |
| 4 Routing rule | applied exactly (option a) | H37 and H39 are now Context only, and H38 is kept with a stated reason. The strategy section is appended. The strategy's "no stop rule changed" sentence gained "other than the cap as stated above", which is correct. |
| 5 "Nothing dropped" | applied exactly | The three raw arm files are committed. The remaining fields are in `second_arm`. |
| 6 Snowballing row | applied exactly | |
| 7 Independence bullet | applied with a difference | The bullet adds F13 and the Meta group. It omits H51 (see N-1 below). |
| 8 H27 relationship | applied with a difference | Part A's clause is present. The text before it still states developer-side facts as findings (see N-2 below). |
| 9 Tier B sentence in H35 to H39 | applied exactly | The same contradiction survives in H32 (see N-3 below). |
| 10 H42 URL and requests, H11 and H22 DOIs, H05 title | applied | H35: part A asked for "2019 (PeerJ CS, year not verified)". The record instead resolves the year to 2019-05-13 in `canonical_version`. That is better, but `publication_date` still reads 2020-01-18 (see N-4 below). |
| 11 H13 | applied | Now Context only with a shared `underlying_study`. H28's `relationship` still ends "is for the steward" (see N-5 below). |
| 12 Deviation bullet | applied | The bullet is extended with part B's N7 text. |
| 13 Timing limit | applied | |

I checked the places each finding names. No fix was applied in only some of them.

## Task 2: correction round and H54, against the originals

I opened every original myself with `curl` into its own directory under `/tmp/a1dl/` and read it with `pdftotext`. The PDF sha256 prefixes match the records' `screening_depth` for H43, H45, H46, H47, H48, H49, H50, H51, H52, H53 and H54. For H44 the file hash `5e05052e9f01121f` also matches. I also checked H27 (ESEM 2026.91).

All 12 are Tier A or B inclusions with an opened original, full text, an exact version and a routing that follows the stated rule.

| Record | What I checked | Result |
| --- | --- | --- |
| H43 (2605.30208 v2) | +105.9%, +51%, 80%+, 535,290 and 331,720 diffs, 25K per day, revert rate 1/3 and PI rate 1/50 (Fisher), 60.31% and 26.31%, "over 330%" and 35%, footnote 2, "diffs not randomly assigned", the §5.5 network-analysis sentence | Every number matches. The record's reading of §5.5 as having no method or result is correct. The data are not released. |
| H44 (ESEM 2026.93) | Table 2 coefficients (1.10, 0.29, 0.16, −0.08 p=.00, −0.06 p=.03), adjusted R² 14%, pseudo-R² 0.12 to 0.17, 52% of diffs and 8% of bytes, spring 2025, elapsed-time definition, prior-year replication | All match. The −0.01 is the file-centrality coefficient, as stated. |
| H45 (2609.06213) | 30.5% to 36.6%, p = 8.6e-8, d = 0.25, deciles 27.9 to 42.8, 173 reviewers and 8,481 reviews, four lexical ρ and p values, Bonferroni p ≥ 0.36, Granger p = 0.036 at one lag, 342 reviewers, authors and affiliations | All match. The paper does not cite H03 by title, as the record states. |
| H46 (2607.29516) | 0.33% against 0.17%, 124 and 78, 76%, 37%, −11.82, t = −8.057, −5.76 with Welch one-sided p = .026 and d = −0.28, Mann-Whitney p = .063, 247 and 193 pairs, n = 94 and 99, 90.2% (101 of 112), QWK 0.907 on 118 diffs, 0.582 against 0.239 on 208 | All match. The "non-randomised opt-in" description is correct. |
| H47 (2607.24601) | 34 participants, 166.42, 147.75 and 164.18 s, F(2,66) = 0.5704, p = 0.5681, 89.22%, 77.45% and 66.67%, F = 9.1042, p = 0.0003, the "always matches" sentence, Prolific at $7 per hour, nine PRs from TheAlgorithms/Python | All match. |
| H48 (Bosu, Greiler and Bird) | seven interviews and 145 comments, 844 oracle, 89.1% / 85.1% / 16.6%, 1,496,340 comments from 190,050 requests, 65.5% overall, 63.3% to 68.6% by project, 65–71% against 32–37%, 70% / 65% / 53% by file type, the trendline sentence without a test | All match. |
| H49 (2507.13499) | Table 4 (+5.5% p=.029, +6.7% p≪.001, +3.0% p=.095; 0.42%, 1.24%, 0.26%), the conflicting text figure of 5.5%, trial dates, 10.71% against 10.53% (p=.75), "randomized" | Numbers match. One wording problem remains (see N-6). |
| H50 (2601.22832) | 22,126 tests, 4.0% and 7.9% against 3.6% and 1.6%, 600 diffs, 70% (the team's review load), 41 reach-outs, 8 confirmed (19.5%), 4 serious | All match. |
| H51 (2606.18168) | 33,596 PRs, 2,807 repositories, 86,156 patches, 80.2%, 59.7% against 72.6%, 4.2× (r = 0.38), 2.4× (r = 0.36), 1.7× to 2.5× in buckets, Codex 65%, OR = 1.28 | All match. |
| H52 (2405.13565) | A/B test on about half of developers, assignment by SHA256 hash, the "did not detect any statistically significant change" sentence, 54% and 60% rising to 66% and 74%, the 17 URLs, target 80%, no magnitudes | All match. |
| H53 (1903.10893) | 22 enrolled and 17 finished, 47 programs, 10% effort for 27% of defects, "almost one third" in the abstract, median 67 to 48, test phase 10 to 5, fall 2001 | Numbers match. The research-entity field is wrong (see N-7). |
| H54 (2403.02491) | 32 programmers (31%, 63%, 3%), 90.2% against 65.0% (F = 23.6), 2.8 s against 3.6 s (F = 9.82, p = 0.011), 3.36 against 4.13 minutes (F = 4.25, p = 0.14), five NASA-TLX items at p < 0.001, four programmers in an error state, GPT-3.5, Copilot-generated code | All match. The comparator is another AI explainer, as the record says. The routing is sound. |
| H27 (ESEM 2026.91) | the quotes and the part A fix | The PO-reported quotes are real. The text on prior-work citations is correctly placed in the relationship (see N-2). |

Citation, canonical version and publication status follow the originals for all 12. The venue-only items are recorded as unopened (H44 is peer-reviewed ESEM; H47 is ISSTA via the footer; H50, H51, H52 and H54 are noted as unverified or unopened).

Research entity, funding, conflicts, external validity and replication hold up, with these exceptions:
- **H53 research entity** (see N-7).
- **H46 and H49 independence** are not independent of H43, H44 and H50 (same firm), as H43 and H46 each state. This is correct.

The inclusion results follow the rule for every record.

## Task 3: my own queries

All queries ran on 2026-12-21. The general web index is WebSearch, standard mode. The `site:` queries ran through the same tool, so they are a search-engine channel and not arXiv's own listing search.

**General web index (families 1 to 5, and the non-review handoffs):**
1. AI coding assistant pull request size review workload reviewer burden empirical study
2. code review defect detection change size review rate empirical study replication
3. developers comprehension of AI-generated code delayed test experiment understanding retention
4. reviewers over-reliance AI generated code review experiment automation bias verification time
5. Copilot agent generated pull requests review time larger pull requests no increase null result study maintainers
6. AI-generated requirements user stories review effort practitioners experiment quality downstream
7. LLM generated unit tests testers effort review field study industrial acceptance human verification
8. AI generated pull request description summary reviewers comprehension controlled experiment
9. code inspection rate lines per hour defects found optimal review speed empirical
10. AI code generation did not increase review burden maintainers survey open source contribution volume review time decreased
11. LLM-assisted code review field study industrial randomized reviewers faster merge time no quality loss escaped defects

**`site:arxiv.org`:**
12. code review cognitive load AI-generated code reviewers eye tracking experiment
13. smaller pull requests batch size review quality defects empirical AI era
14. reviewing AI-generated code detection of defects human reviewers miss experiment
15. AI adoption open source repositories interrupted time series review comments per pull request reviewers unchanged

**Registry check.** For each work below I checked the arXiv identifier against the register, the query log (including notes and `review_found`) and `evidence/SOURCES.md`. Almost all the works returned are already in the register or the log: H01, H02, H03, H05, H09, H10, H11, H12, H17, H24, H34, H35, F07, F11, 2601.00753, 2602.17084, 2604.00917, 2602.00164, 2601.18749, 2505.16339, 2412.18531, 2504.19037, 2604.13277, 2603.00539 and others.

**Not in the register, the log or the registry** (opened by me, and both have a PDF hash recorded in the report only):

- **2607.05677** (Fang, Zhang, Tang, McMillan, Li and Yu, Vanderbilt and Notre Dame; arXiv v1 2026-07-06; PDF sha256 prefix `fc6aaa86c4db34e8`). I read the abstract and §III-B and the results sections; I did not read it in full. It covers 13,360 AI chat sessions from 1,356 open-source repositories, linked to repository histories with relative-month interrupted time series and a targeted survey. I read it as follows:
  - Projects tend to show more active contributors and lower contributor concentration after adoption (p < .001), but the main cohort is not consistent on broader participation.
  - Communication and review activity (comments per PR and PR review comments per PR) are not significantly changed.
  - Unique commenters and reviewers per repository are stable and low, and reviewer concentration stays high.
  - Total churn rose 7.1% per month (p = .007), while source-code churn fell 13.2% per month (p = .002). The authors read the total-churn rise as driven by non-source changes or unusually large commits.
  - There is "no broad deterioration" in code-quality signals or PR merge rates. The abstract adds that developers perceive others' AI-generated code as harder to maintain (p = .029).
  - **Route:** Tier A, preprint, `Accept for Flow A`. It bears on part 1 (no per-receiver rise: unique reviewers and review comments flat, source churn down) and on ALT-3 and ALT-5. It is a null or mixed result of the kind the strategy asks to be kept visible. It carries two limits: the exposure is chat sessions, not PR-level AI use, and reviewer count is per repository. The primary rule gives Accept, because it measures reviewers and review comments per repository. Context only would be defensible, as for H05.
- **2612.04234** (Lee, Dai, Wijaya and Li, Nanyang Technological University; arXiv 2026-12-02; sha256 prefix `f99b7fb43d714688`). I read the text in full (146 lines). It identifies 95 defects in 57 agent commits of one deployed system, found by tracing human-directed corrections. Its text says that the tests, 1,238 by the end, caught only 6 of the 95 defects. It is a one-system, short paper, with no receiver measure and no AI-versus-baseline comparison. It bears on prediction 4 and on remedy 2's TST-1 risk (tests written with the code can share its assumptions). **Route:** `Context only`. It is not a candidate under H50 and H51's rule, because it measures no receiving-side outcome.

**Not omissions, with reasons:**
- **2505.16339**: opened in an earlier round and not entered. I read the abstract. It is a preference study with no detection or time outcome, so Context only is sound.
- **2607.13196, 2601.13754 and 2610.10064**: 2607.13196 is H09 and 2601.13754 was judged context by review 2 part B. 2610.10064 is a position paper on research automation, not about software review.

**Non-review handoffs** (requirements, design, test, operation): my queries 6 and 7 found only tool evaluations and interview studies. 2504.18985 and 2603.28163 are a test-generation evaluation framework and a user-story LLM comparison, neither with a receiver measure. This is consistent with the report's gap table. It is a search-engine result, not proof of absence.

## Findings

Severity is material or non-material.

### Material

**M-1. Omitted Tier A null or mixed work: 2607.05677.**
- **Location:** `…hum3-candidates.json` (missing record), `…hum3-queries.json` (not in any note), and report sections 1, 3 and 4 part 1.
- **Problem:** the work is absent from the register, the log and the registry. Both of my general-web queries 5 and 10 and my `site:arxiv.org` query 15 returned it. It reports a null on unique reviewers per repository and review comments per PR, a fall in source-code churn, and a rise in total churn that the authors attribute to non-source changes or very large commits.
- **Fix:**
  1. Add record H55 with the 19 fields. Suggested `relationship`: "May weaken part 1 at repository level (unique reviewers and review comments per PR flat, source-code churn down after AI adoption) and supports ALT-3 and ALT-5; total churn rose 7.1% per month, which the authors attribute to non-source changes or very large commits." Suggested `proposed_routing`: "Accept for Flow A", `tier` A, `underlying_study` "Fang et al., arXiv 2607.05677".
  2. Add to `…hum3-queries.json` a Q80 entry (my queries 5, 10 and 15; channel WebSearch standard) or a note under `review_found`.
  3. In report section 4 part 1, append: "H55 (2607.05677; 13,360 AI chat sessions in 1,356 open-source repositories) reports no significant change in review comments per PR and unique reviewers per repository, and source-code churn down 13.2% per month; exposure is chat sessions, not PR-level AI use."
  4. Update the counts in sections 1 and 3: 60 works, Tier A Accept 34.

### Non-material

**N-1. Independence bullet omits H51.** Location: report section 6, "Independence". H51 states that it uses AIDev. Fix: in "(H02, H03, H06, H07, F13; H45 reuses H03's data)" insert H51 after "F13".

**N-2. H27 relationship states developer-side facts as findings.** Location: H27 `relationship`, first clause. Fix: replace "developers receiving AI-generated stories sometimes react negatively, often do not notice differences, and lose the conversational context;" with "product owners report that developers sometimes react negatively to AI-generated stories and often do not notice differences, and the author argues that the team receives the artefact without the conversational context;". Also in `diagnostic_assessment`, after "plausible but incorrect requirements 'requiring additional review effort'" add "(the author's citation of prior work [7, 15])".

**N-3. H32 keeps the Tier B sentence that finding 9 corrected elsewhere.** Location: H32 `relationship`, last sentence, which says "bears only on the pre-AI baseline of part 2" while the same field states a relationship to part 3. H34's `second_arm` also names remedy 1. Fix: replace the sentence in H32 with part A's finding 9 text: "Tier B (pre-AI): bears on the baseline of part 2, on ALT-1 and, for part 3, on the effect of the remedy in non-AI review; it is never evidence about the remedy under AI-assisted volume, and never evidence that AI use raised volume or caused a loss."

**N-4. H35 `publication_date`** is "2020-01-18 (arXiv v2)", while `canonical_version` gives the published article date as 2019-05-13. Fix: set `publication_date` to "2019-05-13 (PeerJ CS; arXiv v2 2020-01-18)".

**N-5. H28 `relationship`** still ends "whether the registered version and brief carry it is for the steward", while the report (section 4, part 1) says the brief carries it as a share of events. Fix: replace the clause with "the registered brief of P-2024-07 carries it as a smaller share of treated maintainers' events spent on reviewing pull requests (about −0.028)."

**N-6. H49 overstates the second trial.** Location: H49 `relationship` ("collapsing them for reviewers (shown to authors only)", and "moving the AI output to the author") and report section 4 ("shown to authors only"). The paper says the patch was collapsed for the reviewer, who "could still see the generated change if they were interested". Fix: replace with "collapsed in the reviewer's view (authors saw them; reviewers could still expand them)".

**N-7. H53 `research_entity`** says "affiliations in the arXiv copy point to Denmark". The copy gives VTT Electronics (Oulu, Finland) for Abrahamsson and Copenhagen Business School for Kautz. Fix: replace the field with "Pekka Abrahamsson (VTT Electronics, Finland) and Karlheinz Kautz (Copenhagen Business School, Denmark); the course ran at Copenhagen Business School".

**N-8. Record 2612.04234** is not in the register or the log. Fix: list it under `review_found.part_b_review_2.leads` or in a new part A1 block as "2612.04234 (one system, 95 defects, tests caught 6; Context only)".

## Checks that passed, where I found no issue

- **Strategy changes after the first query.** All are recorded in the strategy's last section: the review split, routing rules, caps, the correction round, H54 and the tier definition against family 5. The timing of "before the first query" can be confirmed only by date (strategy commit 13:45:57 UTC, query log has dates only), as the report says.
- **Tier B rule application** across all 17 records, with `routing_note` on each, gives the stated results. H38's judgment is stated.
- **Routing and inclusion.** Every inclusion result follows its rule, and H21 is held for the D10 version question.
- **Section 14 sampling.** I did not do my own sample of excluded and held candidates beyond H41 and H42 (both Hold, requests present, originals not opened). Part A2 and review 1 covered the excluded sample.

## Limits

- WebSearch is a search-engine channel and leans to arXiv, as the arms did. No citation index was reachable, so forward snowballing was not repeated. My omission list is a lower bound.
- I read the abstract page only for 2505.16339 and I did not open H41 or H42 originals (proxy-refused in the arms, and I did not retry). 2607.05677 I read in part. 2612.04234 I read in full.
- The PDF checks cover H43 to H54 and H27. I did not open the other 47 records' originals, which earlier reviews opened.
- The publisher versions of H44 (opened), H47, H50, H51, H52 and H54 (not opened) are not verified.
- I did not read review 2 part B in full. I did not run the Repository Gate, as instructed.

## Files and scripts

- Worktree: `/tmp/rv177c`. Run copy: `/tmp/a1run/wt`. Downloads: `/tmp/a1dl/<id>/` (one directory per work). Output dumps: `/tmp/a1out/`.

**Outcome: Corrections required** (material finding M-1; non-material N-1 to N-8).
