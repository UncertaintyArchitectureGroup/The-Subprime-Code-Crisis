# Issue #177 AC-4 (HUM-3 Flow E search): Independent Search Review 4 (last check of the fixes after review 2 parts A1 and A2 and review 3 part B)

- **Outcome: `Corrections required`.** There are 2 material findings (M-1, M-2) and 7 non-material findings (N-1 to N-7), ranked below.
- **Reviewer model ID:** `claude-opus-5-5`. Role: `independent-reviewer`. This is a clean subagent session with no access to the authors' notes, and the session ID is not shown to me.
- **Date:** 2026-12-21. **Reviewed head:** `73e5eef` (branch `issue-177-flow-e-search`). **Base:** `b6f728d`. **Scope:** `git diff d1036fd HEAD`.
- **Same-model disclosure:** I am not claude-fable-5-2, so I continued. The primary arm (Q01–Q51, H01–H42), the correction round (Q52–Q79, H43–H53), review 1 part B, review 2 part B and review 3 part B all ran on my model, each in a separate session. This check is therefore partly a check of my own model's texts: R3-1 and R3-N1 to R3-N3, and the H-records that the A1 and A2 fixes touch.
- **Authors of the diff:** claude-fable-5-2 wrote the corrections, the H55 record, the strategy change and the discovery report.
- **Maintainer decisions:** statements about the maintainer's decisions are the author's and I have not verified them. That includes the cards of 15:27 and 16:05 and the rule that what this check finds is listed as a known limit. This report carries no user authority. I edited, committed and posted nothing. Flow E assigns no verdict on HUM-3, and I give none.

## Start-of-work declaration

- **Active issue and live master plan:** #177 AC-4; #143. Maintainer approval of scope: the brief only, not verified.
- **Role:** `independent-reviewer`, with role-scoped reading under `AGENTS.md`, *Agent roles and harness*.
- **Selected primary flow:** Flow E, repeat Independent Search Review (`governance/evidence-discovery.md` §14). This is the last check of the corrections in `d1036fd..73e5eef`.
- **Files in scope:** the `governance/reviews/issue-177-2026-12-21-hum3-*` files changed in the diff (strategy, candidates, queries, discovery report), and `governance/repository-intelligence/agent-context.json`. The three review reports filed in `e31b576` were filed as returned and are not under review.
- **Source IDs:** none changes use or status, so `evidence/SOURCES.md` was not needed.
- **Evidence review:** No. **Integration audit:** No.
- **Content synchronization assessment:** not required, because this review is read-only and changes no file.
- **Independent reviewer available:** Yes, this session, with the same-model limit above.
- **Substantive-change discussion potentially required:** Yes, for the items left to the maintainer and for the handling of these findings as known limits.
- **Mandatory playbooks read:** `governance/evidence-discovery.md`, `governance/independent-review.md`, and the two named sections of `governance/templates.md`.

## What I read in full (from disk, first line to last)

- `AGENTS.md` (511 lines, read first), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md` and the skills `independent-review`, `evidence-scout` and `validator-pitfalls`.
- `governance/independent-review.md`, `governance/evidence-discovery.md`.
- `governance/templates.md`, lines 325–361: *Search Strategy comparison fields* and *Candidate Register*. I did not read the rest of that file, and the brief did not require it.
- `research/hypotheses/HUM-3/card.md` (359 lines).
- In `governance/reviews/`, whole:
  - the strategy (249 lines) and the discovery report (395 lines);
  - review 2 part A1 (202 lines), review 2 part A2 (305 lines) and review 3 part B (184 lines).
- Candidate records, every field, printed by script to `/tmp/rv4/rec.txt` (618 lines) and read whole:
  - every record the diff touches: H06, H27, H28, H32, H34, H35, H37, H38, F11, H48, H49, H53, H54, H55;
  - plus H07, H08, H09, H12, H18, H19, H20, H25 and H51.
- The `review_found` block of the query log, whole.
- The whole diff `d1036fd..73e5eef`, including `git diff 0776794 1cc61cf` and `git diff 1cc61cf 73e5eef`.
- The whole H55 PDF text: 746 lines from `pdftotext -layout`, 12 pages, including the references.

I read no mandatory item only in part.

## Originals opened

Each was fetched once with `curl -sL` into the new directory `/tmp/rv4dl_h55/`. Nothing was refused.

| Work | Copy | Result |
| --- | --- | --- |
| H55, arXiv 2607.05677 | Abstract page | Listing title "From Conversation to Contribution: Characterizing Coding Agent in Open-Source Software". Authors in order: Fang, Zhang, Tang, McMillan, Li, Huang. Comment "10 pages, 3 figures". Only version: [v1], Mon 6 Jul 2026. No journal reference. |
| H55, PDF | `h55.pdf`, SHA-256 `fc6aaa86c4db34e8076e8ae07ca2ffa3dbfde5d7bbd33ff891d404a556829943` | `pdfinfo`: 12 pages. The prefix matches the record and A1. The PDF title is "From Conversation to Contribution: Characterizing Vibe Coding in Open-Source Software". Fang, Zhang and Huang are at Vanderbilt; Tang, McMillan and Li are at Notre Dame. |

## Commands and results

All were run in a `git archive 73e5eef` copy at `/tmp/rv4run/wt`. A `git init` was also run in that copy.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed." (exit 0) |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." (exit 0) |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | "Repository Intelligence context is fresh." (exit 0) |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | Ran 298 tests, OK |

- The Repository Gate was not run, as the brief says.
- `tools/claim_check.py` (E7) was not run, because no brief is in scope.
- No queries were rerun, as the brief says.
- Scripts (run with `python3 -I`, kept outside the worktree):
  - `/tmp/rv4/dump.py` prints the records.
  - `/tmp/rv4/scripts/check.py` compares 35 fix texts after collapsing whitespace, and searches for stale strings.
  - `/tmp/rv4/scripts/counts.py` checks counts, routing lists and mandatory fields.

## Item 1: findings of the earlier reviews

Texts were compared by script, so only line wrapping is allowed.

**Review 2 part A1**

| Finding | Status |
| --- | --- |
| M-1 (2607.05677) | **Applied.** Everything A1 asked for is done:<br>• H55 is recorded, and its `relationship` starts with A1's sentence, character for character.<br>• The §4 sentence is exact. It was inserted before "Only H01 measures…" rather than appended at the end of the bullet. That placement does not change the meaning.<br>• The query log gets a `part_a1_review_2` note, which A1 allowed in place of a Q80 entry.<br>• The counts in §1 and §3, the Data bullet and the strategy are updated.<br>The record itself has a material defect (M-1 below). |
| N-1 | Exact. |
| N-2 | Exact, in both `relationship` and `diagnostic_assessment`. |
| N-3 | Applied using A2 N-1's whole-field text, which contains A1's sentence. Exact. |
| N-4 | Exact. |
| N-5 | Applied with A2 N-7's text instead of A1's, as section 9 states. Same meaning. |
| N-6 | **Applied** in both places named (H49 `relationship`, report §4). "collapsed" became "collapsing" to fit the grammar. Section 9 says "kept reviewer time unchanged" was also replaced, and the replacement text is accurate. A residue remains in a place N-6 did not name (N-1 below). |
| N-7 | Exact. |
| N-8 | Applied (`review_found.part_a1_review_2`). |

**Review 2 part A2**

| Finding | Status |
| --- | --- |
| S-1, S-2 | Exact (strategy). |
| R-3 | Exact: the `routing_note` of H27, F11 and H06, and the §2 sentence. Each record has a `corrections` entry. |
| R-4 | Fix 1 (H07, H08, H25) is exact and in place. Fix 3 (H09) is exact and in place. **Fix 2 was applied with a difference.** The difference itself barely changes the meaning, but the reason section 9 gives for it is not true against the records (M-2 below). |
| N-1 | Exact for H32. For H34, H37 and H38 the named strings were replaced, and every place is listed. A residue remains in H34 (N-2 below). |
| N-2, N-3, N-4, N-5, N-6, N-9, N-11 | Exact. |
| N-7 | Exact (H28 `relationship` and `decision_reason`). |
| N-8 | Applied with a difference that section 9 states: section 10 records the decisions instead of saying they are missing. The header text and the strategy's two part A sessions are applied. The stated reason is consistent with the commit times (see Item 4). |
| N-10 | Applied: ESEM 2026 article 11 (Leu et al.) is named in §5. |

**Review 3 part B**

| Finding | Status |
| --- | --- |
| R3-1 | Applied with the difference that section 9 states. "Left for the maintainer" no longer lists the round-limit decision, because §10 records it. The escalation of part A's `Review unavailable` is covered by the first item of that list ("how part A's scope counts as reviewed…"). The meaning is unchanged. |
| R3-N1, R3-N2, R3-N3 | Exact. |

**What else the diff changes.** Every hunk of the candidates file, the strategy and the query log is described by section 9 or by the strategy's change section. Two changes in the report are not listed in section 9, though both are accurate:
- the §6 Channels bullet (A1's reruns, H55);
- the §4 H49 wording, which section 9 lists only as "H49 … corrected" (N-3 below).

The three review files were not edited after `e31b576`.

## Item 2: H55 against the original

| Field | Check |
| --- | --- |
| Citation, titles | Both titles are present. The note on the PDF title quotes only part of it, and the author order is changed (N-4). The affiliations are correct. |
| Canonical URL, version, date | v1, 6 Jul 2026, only version; "10 pages, 3 figures"; 12 pages in the PDF; no venue. All correct. |
| Screening depth and hash | The hash matches. |
| Sample | All correct: 13,360 sessions, 79,172 messages, September 2024 to March 2026, 1,356 repositories, 1,287 with complete histories, 47 excluded, main cohort n = 608, validation cohort n = 114, repository-month ITS with fixed effects. |
| Churn | Total churn +7.1% per month (p = .007) and source-code churn −13.2% per month (p = .002), both "across AI-related commits" (RQ1). The quoted sentence matches. |
| Commit trend | −2.00% and −1.36%, not significant. Correct. |
| Comments and reviewers | Comments per issue or PR 1.4 to 2.0; PR review comments per PR 1.7 to 2.1; "neither change was statistically significant"; "unique commenters and reviewers per repository remained low and stable"; concentration not significant. All correct. |
| Contributors | Active contributors 1.4 to 1.7, median 1.0, and the validation cohort did not show the same pattern. Correct (Table II). |
| Abstract quote | "no broad deterioration…" matches. |
| Survey | 25 of 589 (4.2%) is correct. The p = .029 is attributed as the paper's RQ3 summary box does, but the test behind it is the paired comparison on maintenance burden (N-5). |
| Funding, conflicts | No statement in the full text; none declared. Correct. |
| Scope, external validity, replication | Supported: 90% of repositories were created in 2025 or later and are "small or solo-maintained"; median of one contributor; no non-adopter group; validation cohort drawn from the same sample. One gap: H55 shares four authors with H19 (N-6). |
| Tier, routing, `routing_note` | Tier A is correct. Accept follows the Tier A rule (receiving-side measures). The note states A1's view accurately. |
| §12 mandatory fields | All 18 are present and non-empty in all 60 records, by script, including the three parts of `search_provenance` and of `citation`. |
| **What the record leaves out** | The paper's RQ2-3 and RQ2-1 results, which bear on part 1 in both directions, are not in the record (M-1). |

## Item 3: sentences added to section 4

Each sentence was checked against the record's `diagnostic_assessment`:

- **H07** (about 80%, non-owners, against a human baseline): supported.
- **H08** (9 against 23 h, −33%, cross-sectional and unadjusted, contrary within its scope): supported, including the `relationship` wording.
- **H25** (+8% coordination time, net more timely merges, receivers not counted): supported.
- **H18**: supported.
- **H19** ("better performance, more search effort and higher cognitive workload"): supported by the quote in the diagnostic.
- **H20** (22.4%, 21 programmers, retrospective labelling): supported.
- **H09** (1.02 million, faster decisions without better quality, abstract depth): supported.
- **H37** (median 2.6 times): supported.
- **Prediction 4** (H12 stated practice, H38 Tier B, H51 observational): supported.
- **H49**: supported.
- **H55**: the numbers match the record and the original. "No significant change in … unique reviewers" goes slightly beyond the paper's "low and stable" (N-7). The selection of results is one-sided (M-1).

## Item 4: counts, tables, Status, section 10 and closing

- **Counts (script):** 60 works; 13 `second_arm` blocks, so 73 screenings; Tier A 43 and Tier B 17.
- **Routing:** Accept 34 A + 10 B = 44 ("Forty-four" is correct); Context 7 + 5; Hold 1 + 2; Reject 1 + 0. The §3 ID lists equal the register. The §2 Tier B table equals the routing. The E4 part 3 count of 5 is exact. 121 queries.
- **Commit order and times (UTC):**
  - `d1036fd` 15:18:07, which is before the 15:27 decision ("had already applied" holds);
  - `e31b576` 15:33:22 files the reviews;
  - `0776794` 15:35:50 and `1cc61cf` 15:36:01, before the 16:05 decision ("before the answer" holds);
  - `73e5eef` 16:06:06 records that decision.
  
  The second row's history (asked "about 16:10", then "about 15:30", then the decision added) is visible in `1cc61cf` and `73e5eef`.
- **Status paragraph, §10 and the closing paragraph:** consistent with the three filed reports, all `Corrections required`, and with review 3 part B's note that the maintainer had not yet answered. The section 9 statement that "the maintainer had decided" fits the first decision as of `0776794`. The "Left for the maintainer" list is accurate.

## Findings (ranked)

### Material

**M-1. The H55 record and the §4 sentence leave out results of the original that point the other way on part 1, so the recorded direction is one-sided.**

- **Location:** `governance/reviews/issue-177-2026-12-21-hum3-candidates.json`, H55 `diagnostic_assessment`, `relationship` and `expected_direction`; discovery report §4 part 1, the H55 sentence.
- **What the original reports (§IV-B1 and IV-B3, main cohort, before against after per repository):**
  - mean PR openings rose from 5.1 to 6.3 (p < .001, q < .001; medians 0);
  - mean merged PRs went from 4.1 to 3.9;
  - the PR share of opened items rose from 70.4% to 80.8% (p = .001);
  - the relative-month ITS models "showed no reliable immediate or trend-level changes" in PR openings or merged PRs;
  - PR merge time showed no significant increase;
  - issue-resolution time rose (mean 10.5 to 29.4 days, p = .002);
  - commits per repository-month fell (mean 19.2 to 7.7, p < .001).
- **The problem:** with unique reviewers "low and stable", the before-after rise in PR openings bears on the card's part 1 measure (changes per receiver) in the direction the card predicts. The fall in commits points the other way. The record gives neither and calls the work "May weaken part 1". The paper gives a mixed picture; the record gives a null.
- **Fix, `diagnostic_assessment`:** after "concentration measures unchanged." insert:
  > "Pull requests and commits (main cohort, before against after per repository): mean PR openings 5.1 to 6.3 and merged PRs 4.1 to 3.9 (both p < .001; medians 0), PR share of opened items 70.4% to 80.8% (p = .001), while the relative-month ITS models 'showed no reliable immediate or trend-level changes' in PR openings or merged PRs; PR merge time showed no significant increase and issue-resolution time rose (mean 10.5 to 29.4 days, p = .002); commits per repository-month fell (mean 19.2 to 7.7, p < .001). The review-activity and reviewer measures are before-after comparisons, not ITS estimates."
- **Fix, `relationship` (whole field):**
  > "Mixed for part 1 at repository level: unique reviewers and review comments per PR flat and source-code churn per AI-related commit down after the first logged AI chat, while PR openings per repository rose in the before-after comparison (5.1 to 6.3, p < .001; not reliable in the time-series models) and commits per repository-month fell; supports ALT-3 and ALT-5; total churn rose 7.1% per month, which the authors attribute to non-source changes or very large commits. The repositories are small and mostly solo-maintained, so few of them have a receiver other than the author."
- **Fix, `expected_direction`:**
  > "Mixed for part 1 at repository level (null on reviewers and review comments, lower source-code churn, PR openings up before against after but not in the time-series models); cannot distinguish at the level of content per receiver."
- **Fix, report §4 part 1 (replace the H55 sentence):**
  > "H55 (2607.05677; 13,360 AI chat sessions in 1,356 open-source repositories) reports no significant change in review comments per PR, unique reviewers per repository low and stable, and source-code churn down 13.2% per month, while PR openings per repository rose before against after (5.1 to 6.3) but not reliably in its time-series models; exposure is chat sessions, not PR-level AI use."
- **Origin:** this omission was carried over from A1's own partial reading (A1 read the original in part), not introduced by the author alone.

**M-2. Section 9 gives a reason for the R-4 difference that the records contradict.**

- **Location:** discovery report §9, row "A2 R-4".
- **Text:** "the reviewer's clauses "accepted suggestions often verified later or not completely" (H20) and "higher validation effort" (H19) are not in the records".
- **The problem:** both clauses are in the records' `relationship` fields:
  - H20: "accepted suggestions are often verified later or not completely ('deferring thought')";
  - H19: "knowing that code is LLM-generated raised validation effort and performance".
  
  They are not in the `diagnostic_assessment` fields, which carry the source's words: H19 "increased search efforts"; H20 22.4% and "53.2% verify immediately afterwards". The sentences the author wrote follow the diagnostic and are supported. The H20 sentence drops the deferred-verification point.
- **Fix, row text:** replace the sentence after "Inserted in part 2 (H07, H08, H25; H18, H19, H20) and part 3 (H09)." with:
  > "Applied with a difference for H20 and H19: the reviewer's clauses "accepted suggestions often verified later or not completely" (H20) and "higher validation effort" (H19) appear in the records' `relationship` fields but not in their `diagnostic_assessment`, which carries the source's words (H19: 'increased search efforts'; H20: 22.4% of session time verifying, and 53.2% verifying immediately after deferring thought); the sentences give what the `diagnostic_assessment` carries."
- **Optional, §4:** after "(21 programmers, retrospective labelling)" insert "; after deferring thought on an accepted suggestion, 53.2% verified immediately afterwards".

### Non-material

- **N-1. H49 `hypothesis_comparison`** still says "not detectably in experiment 2 (shown only to authors)". This is the overstatement that A1 N-6 corrected elsewhere. Fix: replace that phrase with "not detectably in experiment 2 (patches collapsed in the reviewer's view; authors saw them; reviewers could still expand them)".
- **N-2. H34 `relationship`** now says "collection period not read" and, in the next sentence, "bears only on the pre-AI baseline of part 2". Fix: replace "Tier B: bears only on the pre-AI baseline of part 2 and on ALT-1;" with "Tier B: bears only on the baseline of part 2 in non-AI review and on ALT-1;".
- **N-3. Section 9 does not list two report changes.** Both are accurate. Fix: in the "A1 M-1" row, replace "added to sections 1, 3 and 4" with "added to sections 1, 3, 4 and 6 (Channels)". In the "A1 N-2, N-4, N-6, N-7" row, replace "H27, H35, H49 and H53 corrected as given" with "H27, H35, H49 and H53, and the H49 clause in section 4, corrected as given".
- **N-4. H55 `citation`.** The PDF-title note gives only the subtitle, and the author order is regrouped by affiliation.
  - Fix, `title`: "From Conversation to Contribution: Characterizing Coding Agent in Open-Source Software (arXiv listing title; the PDF's title reads 'From Conversation to Contribution: Characterizing Vibe Coding in Open-Source Software')".
  - Fix, `authors_or_entity`: "Zihan Fang, Yueke Zhang (Vanderbilt University); Ningzhi Tang, Collin McMillan, Toby Jia-Jun Li (University of Notre Dame); Yu Huang (Vanderbilt University)".
- **N-5. H55 survey p-value.** Fix: replace "respondents were more concerned about others' AI-generated code than their own (p = .029)" with "concern about others' AI-generated code was above neutral (mean 3.9, p = .009) and about one's own was not (mean 3.1); in a paired comparison respondents rated others' AI-generated code as more likely to need extra maintenance than their own (p = .029)".
- **N-6. Dependence between H55 and H19 is not recorded.** H55 shares Tang, Huang, McMillan and Li with H19 (Tang et al. 2024). Fix: append "H19 and H55 share authors (Tang, Huang, McMillan, Li)." to the §6 Independence bullet, before "They are not independent families". Add "Shares four authors with H19 (different data and design)." to H55 `replication`.
- **N-7. §4 "no significant change in … unique reviewers per repository".** The paper gives no test for this measure, only "low and stable". This is covered by the replacement sentence in M-1.

## Limits

- **Same model:** the H-records touched here, review 2 part B's and review 3 part B's fix texts, and earlier reviews ran on my model.
- **No searches:** I reran no queries, as the brief says. This check cannot find further omitted works, and I made no search for null or contrary works.
- **Originals:** I opened only H55. The other records touched (H27, H49, H53, H54 and so on) were checked against the earlier reviews' readings and the records, not against their originals.
- **Unverified decisions:** the maintainer's decisions and their times are the author's statements. I checked only that they are consistent with the filed reports and the commit times.
- **Model diversity:** the check by a human or a model outside the Claude family has not been done.
- **Working files:** `/tmp/rv4/` (record dump and scripts), `/tmp/rv4dl_h55/` (downloads), `/tmp/rv4run/wt` (run copy). The worktree `/tmp/rv177d2` was not edited.

## Outcome

**`Corrections required`.**

- **Material:** M-1 (the H55 record omits results that point the other way on part 1, and §4 inherits it) and M-2 (section 9's stated reason for the R-4 difference is contradicted by the records).
- **Non-material:** N-1 to N-7.
- **Everything else:**
  - Every other finding of A1, A2 and review 3 part B was applied exactly, or with a difference that section 9 states accurately and that does not change the meaning.
  - All counts and tables match the files.
  - The four checks pass.
  - H55's numbers match the original.

Under the maintainer's decision as the author reports it (unverified), these findings go to the pull request as known limits. This review does not endorse any merge or next step.
