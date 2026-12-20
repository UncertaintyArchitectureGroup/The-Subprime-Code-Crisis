# Issue #208 AC-5 (strength checklists, batch 2): second independent review

- **Reviewer model ID:** claude-sonnet-5-5. I am neither claude-opus-5-5 (drafted the checklists) nor claude-fable-5-2 (wrote the records and corrections). The first review was also run on claude-sonnet-5-5, in a separate session. I had no access to the author's notes or to the first reviewers' working files.
- **Date:** 2026-12-20
- **Reviewed head:** 94bc975 (branch `issue-208-checklists-batch-2-corrections`, detached worktree `/tmp/rvb2c`).
- **First-review head:** 49ec380.
- **Base:** 6c7cc2e, the head of PR #213, based on main 46e6dde. I did not check the main 46e6dde relationship.
- **Unverified statements:** statements about the maintainer's decisions (the decision-card quotes in the rubric, status model and work record) are the author's unverified statements. I could not see the project thread.
- **Read-only:** I edited, committed, pushed and commented nothing. Downloaded originals are in `/tmp/rv2o/<name>/`, each in its own directory. My scripts are in `/tmp/rv2scripts/`, a different directory, and I ran them with `python3 -I`.

## Start-of-work declaration

- **Role:** independent-reviewer, role-scoped reading under `AGENTS.md` ("Agent roles and harness").
- **Issue and plan:** #208, AC-5, batch 2, repeat review of the corrections. Live master plan #143. Scope approval is as stated in the work record, which I cannot verify.
- **Primary flow:** adding or aligning a `## Source strength` checklist in `Verified` briefs under the `governance/status-model.md` paragraph "Source strength checklist". This does not trigger Flow D unless a finding in a brief is shown wrong.
- **Source IDs in scope:** P-2026-01, P-2025-01, P-2023-01, P-2025-04, P-2026-09, P-2025-13, P-2026-03, D-2025-11, with P-2024-07 for cross-reference.
- **Evidence review and integration audit:** neither is required of this change. This is a mark and source-fit review of the corrections and what they touched.
- **Content synchronization assessment:** I checked the CHANGELOG, `governance/memory.md`, the implementation record and the work record.
- **Independent reviewer available:** yes (this session).
- **Substantive-change discussion:** not triggered by my findings. The three maintainer questions the first review left open stay open.

## What I read in full, first line to last

- `AGENTS.md` (lines 1–511, in two pages).
- `DOCTRINE.md`.
- `GLOSSARY.md`.
- `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`.
- `.claude/skills/independent-review/SKILL.md`. The `validator-pitfalls` skill text was given in the task.
- `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md`, the whole *Source strength rubric* section, heading to the next `## `.
- `governance/templates.md`, the whole *Source strength checklist* section.
- `governance/status-model.md`, the whole paragraph "**Source strength checklist.**".
- The nine `evidence/SOURCES.md` rows: P-2026-01, P-2025-01, P-2023-01, P-2025-04, P-2026-09, P-2025-13, P-2026-03, D-2025-11 and P-2024-07. The P-2024-07 row is 1,564 characters and I read all of it.
- Both first-review reports, part A (276 lines) and part B (235 lines).
- The implementation record (56 lines, including the new section "First independent review and corrections") and the work record.
- The whole `## Source strength` section of each of the eight changed briefs.
- Other brief parts that a corrected sentence cites:
  - P-2024-07 brief, lines 108–122, 468–475 and 528–552.
  - P-2026-01 brief Table 6, lines 228–238.
  - P-2025-04 brief lines 14–24 and 116–120.
  - P-2025-01 brief lines 127 and 194.
  - P-2026-03 brief lines 123–128 and 184–188.
  - P-2025-13 brief lines 93–94.
- The CHANGELOG and `governance/memory.md` diffs against 6c7cc2e.
- I did not read `CONTRIBUTING.md`, because this session opens no PR. I did not read the rest of `evidence/SOURCES.md` or step 4 of the gate beyond what the role-scoped rule requires.

Nothing mandatory was read in part.

## Commands run

- `git diff 49ec380 94bc975 --stat` and `--name-only`. Twelve files changed:
  - the eight briefs;
  - the implementation record;
  - the two review reports (filed only);
  - the regenerated RI context.
- `/tmp/rv2scripts/chk.py`. It splits each of the eight briefs at `## Source strength` and compares the text before and after the section, 49ec380 against 94bc975.
  - All eight: text outside the section is identical, and the section differs.
- The same split against base 6c7cc2e, for all 12 briefs that differ from the base.
  - Each is a pure single insertion of one `## Source strength` block.
  - The four briefs not in the corrections (P-2025-10, P-2025-12, P-2026-02, P-2025-14) are unchanged since 49ec380.
  - No other brief changed.
- `git diff --check 49ec380 94bc975`: clean.
- `/tmp/rv2scripts/cmp.py`. It compares each reviewer's exact replacement text with the new brief text after whitespace normalisation. Results are in the table below.
- A grep of every section for `Strong|Moderate|Weak|E3|cap` found no hit. No section states a strength or decides an E3 cap.
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "Repository Intelligence context is fresh."
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 6c7cc2e --head HEAD`: "Repository Gate passed."
- `python3 -I tools/claim_check.py <brief> --sections "Source strength" --source <pdftotext -layout text>` (E7):

| Brief | Text SHA-256 | Quotes (found / not found) | Numbers (found / not found) |
| --- | --- | --- | --- |
| P-2023-01 | `08c199888b2e44c92b8f54546711e88449d8786fbd3037ec3b20bcd41aabc5a1` | 1 / 0 | 24 / 2 |
| P-2025-01 | `c0e72494fed7ea27eb14697657d900a2c8645b70683e1f9066bb57ebc9b513b0` | 0 / 0 | 19 / 3 |
| P-2025-13 | `ad757359ea82ca0621719df77cc01b596963a0f0d638c02dbb76e4eb8bdee2a4` | 0 / 0 | 17 / 0 |
| P-2026-09 | `4acf973673bb3d6356a3668366f2ddb18e8453cfaf6668a942375ed8a9728e9b` | 3 / 0 | 12 / 1 |
| P-2025-04 | `c66d3ce53e8f968b60f0c0de567a1532ffab512dedbdb45ca74b8603d289f682` | 0 / 0 | 7 / 3 |

- Numbers not found, each explained:
  - P-2023-01: `70` is the brief's derived 2×35. `−11` is printed in the paper as `[-0.11, 0.25]`.
  - P-2025-01: `0.013`, `0.394` and `0.188` are in the public GitHub README at the pinned commit (the brief says so), not in the paper.
  - P-2026-09: `83%` is the rounded +82.8% the brief derives from Tables 6–8.
  - P-2025-04: `27` is the page locator "p. 27" (A3), which I checked on the rendered page.
- Not checked with E7: P-2026-01, P-2026-03 and D-2025-11, because the originals could not be opened.

## Originals opened or not opened

- Opened by `curl` on 2026-12-20:
  - arXiv 2507.08149v2 (Chen et al.).
  - arXiv 2302.06590v1 (Peng et al.).
  - arXiv 2507.09089v2 (METR).
  - arXiv 2603.20028v1 (Armesto and Kolb).
  - The GitClear PDF from the URL in its brief. Its SHA-256 `5c5291d96a25dbba88b6c14993261c969406ee5ac459846f62b82687baf992a5` equals the hash the brief pins. It has 34 pages.
- **Not opened** (one attempt each, HTTP 403 from the proxy, not circumvented):
  - `www.nber.org` (P-2026-01).
  - `metr.org` (P-2026-03 article, P-2025-01 author report and FAQ).
  - `github.blog` (D-2025-11).
- `services.google.com` (P-2025-10) was not tried, because P-2025-10 is not in the corrected set.
- Consequences:
  - Every fact in the P-2026-01, P-2026-03 and D-2025-11 corrections can be checked only against the briefs. They stay unresolved against the originals, not validated.
  - The P-2025-01 sentence about the FAQ describing METR as donation-funded is also unchecked against the original.

## First-review findings: applied as asked or deviation

The "same text" results come from the whitespace-normalised substring check in `cmp.py`.

| Finding | Brief or file | Result |
| --- | --- | --- |
| A1 (material) | P-2026-01, precision (b) | Applied as asked. Same text. Table 6 row "Pooled async … 60.7 (2.4)" and "(PDF35)" are in the brief (lines 234 and 228). |
| A2 | P-2025-01, conflict of interest | Applied as asked. Same text. The implementation-record table row is now `m` with count 0. |
| A3 | Implementation record, open point 1 | Applied as asked. Same text. |
| A4 | P-2023-01, selection | Applied as asked. Same text. |
| A5 | P-2026-01, conflict of interest | Applied as asked. Same text. |
| A6 | P-2025-12 and P-2025-10 | No change asked. None made. |
| B1 (material) | P-2025-04, objectivity | Applied with one known addition: the marker inserted after "Pull Request Review tool". With the marker removed, the sub-bullet equals the reviewer's text. The last bullet ("…; no major concerns.") is the same text. Table and open point 4 updated: `m`, count 0. The marker is inaccurate in part (Finding 1 below). |
| B2 (material) | P-2026-09, transparency | Applied as asked. Same text. |
| B3 | P-2026-09 | No change asked. None made. |
| B4a | P-2025-13, locator | Applied as asked (§3.3). Same text. |
| B4b | P-2025-13, All Hands AI | Applied as asked. Same text. |
| B4c | P-2025-13, marks per result | Applied as asked. Same text for the precision sentence and the last-bullet ending. |
| B5 | P-2025-13 | No change asked. None made. |
| B6 | P-2026-03, conflict of interest | Applied as asked. Same text. |
| B7 | D-2025-11 | Applied as asked. Same text for the insertion after "Product: Copilot code review;" and for the track-record wording. |
| B8 | P-2025-04 | Covered by the B1 replacement. |
| B9 | Records | No change asked. See Findings 2 and 3 for what is now stale. |

Apart from the B1 marker, no word deviates from the reviewers' texts.

## Source-fit results for the corrected sentences

**P-2025-04 (GitClear), original opened.**
- Appendix A3, PDF p. 27, is headed "A3: GitClear Solutions".
  - It says the data are "available to GitClear customers with a basic subscription".
  - It mentions a free "Starter" subscription and a trial.
  - Its list includes "Code Line Provenance graph", "Tech Debt browser" and "Pull Request Review tool: provably reduces lines to review by roughly 30%".
- So "sells subscriptions to code analytics and a Pull Request Review tool" is supported by A3, with the reading that the paid basic subscription is a sale.
- The cover names "William Harding, Lead Researcher & CEO, Alloy.dev Research". A text search for fund, sponsor, conflict, disclos, independen, paid and commission finds only "well-funded" (Google) and one "bias" sentence about clone backfill. "No funding, sponsor or conflict statement" is true.
- **The marker is inaccurate in part.** Brief line 120 (Limitations, outside the new section) says "The author leads a company selling the analytics/review products described in A3 (p27), a documented commercial interest". The brief therefore records, in general terms, the fact the marker says is "not recorded elsewhere". Only the detail (subscriptions, tool names) is new. See Finding 1.
- The marker sits correctly, directly after the sentence it qualifies.

**P-2025-13 (Chen), original opened.**
- Authors 1, 3 and 4 (Chen, Brennan, Neubig) list "All Hands AI" on the title page. The text names All Hands AI nowhere else, so the paper does not say what the company does.
- It does not say the company develops OpenHands.
- §3.3, "Task Types", says "select example questions that are not solved by existing agents".
- Observation, not a finding, because the reviewer noted it and asked for no change: the section still says tasks were "chosen where OpenHands could not fully solve them alone", which paraphrases the brief (line 93). The paper says "existing agents".

**P-2026-09 (Armesto), original opened.** The text has no statement about availability of the records. §3.2 says "compiled retrospectively from engineering records and practitioner recall". The corrected wording "does not say whether … can be inspected" is accurate.

**P-2023-01 (Peng), original opened.**
- "Thirty-five developers from both the treated and control groups completed the task and survey" is in the first Results paragraph.
- "five who did not finish the sign up" is in the Study Design text before "Results".
- I did not re-render Figure 6. The first review did, and the correction only restates its reading as a reading.

**P-2025-01 (METR), original opened.** §5 Acknowledgments thank participants, reviewers and data-collection and operational staff, and name no funder. There is no conflict-of-interest statement. The metr.org FAQ sentence is not checkable.

**P-2024-07 brief (the cross-reference), read.**
- Line 111 (Treatment, §2.2) says "…and then pay $10 a month".
- Line 545 says "developers outside the programme pay $10 a month after a free trial (§2.2)".
- Lines 536–537 quote "was built collaboratively between OpenAI and Microsoft/GitHub".
- Line 473 says "the tool's vendor (Microsoft Corporation and GitHub Inc.)".
- All the quoted words and the $10 fact are present, with the locator §2.2. The D-2025-11 and P-2026-01 insertions are supported by that brief.

**P-2026-03 (not opened).** The brief says "accessed 2026-10-20" and "the full public article was accessible". Limitations says "the article does not supply a separate funding declaration". The phrase "full reading of 2026-10-20" is the reviewer's wording and is consistent with this.

## Marks and counts after the corrections

| Brief | Marks per section | Count in last bullet | Implementation-record table | Consistent |
| --- | --- | --- | --- | --- |
| P-2026-01 | (a) M, m, m, N, M, m; (b) M, M, m, m, M, m; (c) M, M, m, M, M, m | (a) 2; (b) 3; (c) 4 | same | yes |
| P-2025-01 | m, N, m, m, **m**, N | 0 | `m`, 0 | yes |
| P-2023-01 | m, N, m, m, M, M | 2 | same | yes |
| P-2025-04 | method m; authority m; **objectivity m**; date m; own sources m | **0** | `m`, 0 | yes |
| P-2026-09 | M, M, M, M, m, m | 4 | same | yes |
| P-2025-13 | m, m, m, m, m, m | 0, "for any named result"; marks per result coincide | same | yes |
| P-2026-03 | M, m, M, m, m, N | 2 | same | yes |
| D-2025-11 | authority m; method M; objectivity M; date m; own sources M | 3 | same | yes |

- The only mark changes are P-2025-01 conflict of interest (`N` to `m`, count unchanged) and P-2025-04 objectivity (`M` to `m`, count 1 to 0). Both were asked for by the first review. No unrequested mark change alters a count or a design class.
- The P-2025-04 change moves a count and was asked for by part B finding 1. The maintainer question "of the kind" stays open, and the record says so. That is not a finding.
- No section states a strength or decides an E3 cap.

## Findings

### 1. Material. P-2025-04, `## Source strength`, objectivity sub-bullet: the added marker says something false about the brief

**File:** `/tmp/rvb2c/evidence/primary/2025-gitclear-code-quality.md`, lines 87–89.

**Text:** "(read in the original on 2026-12-17, PDF, A3, p. 27; not recorded elsewhere in this brief)".

**Problem:**
- Line 120 of the same brief (Limitations, outside the checklist) records, in general terms, that "The author leads a company selling the analytics/review products described in A3 (p27), a documented commercial interest".
- So the claim "not recorded elsewhere in this brief" is false for the substance. Only the detail (subscriptions, the named tools) is new.
- The first review treated a false statement about what a brief records as material (part A finding 1; part B finding 2). The same standard applies here.
- The placement is right and the A3 fact is accurate. Only the provenance clause is wrong.

**Exact fix:** replace the clause with

> (read in the original on 2026-12-17, PDF, A3, p. 27; the brief elsewhere records only "the analytics/review products described in A3 (p27)", without naming them or saying they are sold by subscription)

so that lines 87–90 read: "…code analytics and a Pull Request Review tool (read in the original on 2026-12-17, PDF, A3, p. 27; the brief elsewhere records only \"the analytics/review products described in A3 (p27)\", without naming them or saying they are sold by subscription). The data are…".

### 2. Non-material. Implementation record, open point 1 and the table: "three originals" no longer matches the briefs

**Files:** `/tmp/rvb2c/governance/reviews/issue-208-2026-12-17-strength-checklists-batch-2-implementation.md`, open point 1 and the D-2025-11 row of the table.

**Text:**
- Open point 1 begins "**Three originals could not be opened** from this environment (www.nber.org for P-2026-01, services.google.com for P-2025-10, metr.org for P-2026-03)".
- The D-2025-11 row ends "| not needed |".

**Problem:**
- Correction B7 added to the D-2025-11 brief "the post itself was not opened on 2026-12-17 (github.blog refused)".
- Correction A2 added to the P-2025-01 brief that the METR author-report FAQ was "not reopened on 2026-12-17, metr.org refused".
- The record's own new section lists "the unopened post".
- So four originals are recorded as not opened (the fourth is the github.blog post of D-2025-11), plus the P-2025-01 FAQ. The table cell "not needed" contradicts the D-2025-11 section.
- The "Original opened by the drafter" column is historically right for the drafter, but it now conflicts with the brief.

**Exact fix:**
- In open point 1, replace the first clause with: "**Four originals could not be opened** from this environment (www.nber.org for P-2026-01, services.google.com for P-2025-10, metr.org for P-2026-03, github.blog for D-2025-11; the metr.org author report and FAQ that P-2025-01 cites were also not reopened, while the P-2025-01 paper itself was read)."
- In the D-2025-11 row, replace "not needed" with "No (github.blog refused by the proxy; the post was not needed for the drafter's marks, which rest on the brief)".

### 3. Non-material. CHANGELOG and `governance/memory.md`, newest #208 lines: same "three originals" statement

**Files:** `/tmp/rvb2c/CHANGELOG.md`, first entry (2026-12-17 — #208: strength checklists for 12 more briefs). `/tmp/rvb2c/governance/memory.md`, first line under "## Evidence".

**Text:**
- CHANGELOG: "For three of them the original could not be opened, and the items that needed it say so."
- memory: "Open: three originals not opened (nber.org, services.google.com, metr.org)".

**Problem:** the same as Finding 2. The "items that needed it say so" half is now true for P-2026-03 (the first review's B6 is fixed), but the count is four once D-2025-11 is counted.

**Exact fix:**
- CHANGELOG: "For four of them (P-2026-01, P-2025-10, P-2026-03, D-2025-11) the original could not be opened, and the items that needed it say so."
- memory: "Open: four originals not opened (nber.org, services.google.com, metr.org, github.blog);".
- If the maintainer prefers to count only originals needed for a mark, leave "three" and say so in the record. The two records must then agree with the brief wording.
- Rebuild RI after the edit, since `governance/` changes.

### 4. Non-material, optional. Line wraps in three corrected bullets

**Files and locations:**
- `/tmp/rvb2c/evidence/primary/2026-armesto-orchestrated-delivery.md`, Transparency bullet, lines 240–247. Short ragged lines: "them and the method is described; the paper does / not say whether…".
- `/tmp/rvb2c/evidence/documentary/2025-github-code-review-ownership.md`, Objectivity bullet. One overlong line: "post itself was not opened on 2026-12-17 (github.blog refused); judgment: a vendor's own post about its own product, as the".
- `/tmp/rvb2c/evidence/primary/2025-chen-agent-vs-copilot.md`, Conflict of interest bullet. A short line "interpretation). A company link is visible, but neither".

**Problem:** cosmetic only. The words are the reviewers' and are correct. The validator passes.

**Exact fix:** optionally reflow to about 78 columns without changing a word. I do not require it.

## Other checks

- **New section of the implementation record.**
  - The finding table matches the diff. I checked the A1, A2, A3, A4, A5, B1, B2, B4, B6 and B7 rows against the briefs.
  - The statement "One marker was added to the reviewer's text" is accurate (see Finding 1 on the marker's content).
  - "Not changed: A6, B3, B5, B8, B9" is accurate.
  - The record says each fact was re-checked against the briefs or the originals "arXiv 2507.08149v2, 2302.06590v1, 2507.09089v2 and the GitClear PDF". I could not confirm what the author re-checked, but the facts agree with those originals as I opened them.
- **Reworded open points 3 and 4:** both are accurate for the corrected briefs. Point 3 matches the P-2025-13 and P-2026-09 sections. Point 4 matches the P-2025-04 section and the table.
- **Work record:** `independent_review = "Review unavailable"` is not a finding. The synchronization surfaces and the changelog decision are consistent with the diff. The Repository Gate passes against 6c7cc2e.
- **Registry:** no row, state or date changes in the diff. The briefs' states are untouched. The validator and the evidence-state check pass.
- **Observation on P-2023-01 (no finding):** its conflict-of-interest bullet still cites only the D-2025-11 brief for "GitHub sells Copilot code review". The part A reviewer asked for no change there. The paper's own willingness-to-pay question and the P-2024-07 brief would give a non-circular basis if the maintainer wants one.

## Outcome

**Corrections required**

- There is one material finding (1: an inaccurate provenance note on the P-2025-04 marker). Findings 2 and 3 are non-material record inconsistencies caused by the corrections. Finding 4 is optional.
- Every one of the other first-review fixes was applied with the reviewers' text. The marks, counts and design classes agree inside each section and with the table.
- Nothing changed outside the eight `## Source strength` sections, and no other brief changed.
- This is the second `Corrections required` on the same change. Under `AGENTS.md` and `governance/independent-review.md` (round limit), the author does not start a third round alone. The remaining findings, the author's position and the reviewer's position go to the maintainer. The maintainer decides whether to correct, accept with a recorded limit, or stop. I cannot verify the author's position.
- The correction needed is one parenthetical (Finding 1) plus the two wording updates (Findings 2 and 3).
- The three open maintainer questions are not findings here: whether "developed the tool studied" counts, whether code analytics are "of the kind", and how strict the "Other items" bullet is.
- Unresolved, not validated: every fact in the P-2026-01, P-2026-03 and D-2025-11 corrections that rests on an original I could not open.
