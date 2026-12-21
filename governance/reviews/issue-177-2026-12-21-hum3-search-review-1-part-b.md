# Issue #177 AC-4 (HUM-3 Flow E search): Independent Search Review, part B (disconfirmation arm and merging)

- **Outcome: `Corrections required`.** There are 13 material findings, M1 to M13. Flow E assigns no hypothesis verdict, and this review gives none.
- Date: 2026-12-21. Reviewed head `24d8ba4` (branch `issue-177-flow-e-search`), base `b6f728d`. I worked in the clean, detached, read-only worktree `/tmp/rv177`.
- Reviewer model: **claude-opus-5-5**, in a subagent session separate from every search and merging session. The session ID is not exposed to me.
- Authors:
  - Strategy, merging of the two arms and discovery report: claude-fable-5-2.
  - Primary arm (Q01–Q51, H01–H42): `evidence-scout` on claude-opus-5-5.
  - Disconfirmation arm (D01–D42, F01–F18): `falsifier` on claude-sonnet-5-5.
- **Independence statement.** I am claude-opus-5-5. The primary arm ran on my model in a separate session, so I do not review that arm. I did not write any of the work and have not seen any author notes.
  - Limit: reviewing the merge means comparing the falsifier's readings with H records written by my model. Where I judge H against F below, the H side comes from my model.
  - Statements in the files about maintainer decisions (scope approval, the decision of 2026-11-30 on #173, the split review) are the authors' statements and I have not verified them. I read the body of issue #177 through the REST API: AC-4 reads "A bounded Flow E search … explicitly seeking nulls and successful adaptation; Independent Search Review `Confirmed`". I did not verify that the maintainer approved it.
- This report carries no user authority.

## Start-of-work declaration

- **Role:** `independent-reviewer`, with role-scoped reading under `AGENTS.md`, *Agent roles and harness*.
- **Active issue:** #177, AC-4. Live plan: #143.
- **Scope approval:** the assignment text. The AC-4 wording is confirmed in the issue body; the maintainer's approval is not verified.
- **Flow:** E, Independent Search Review, part B: the disconfirmation arm (D01–D42, F01–F18, including the 13 `second_arm` objects) and the merging of the two arms.
- **Files in scope:** the six `governance/reviews/issue-177-2026-12-21-hum3-*` files.
- **Source IDs:** none changes use or status. Registered IDs were used only to check for duplicates.
- **Evidence review and integration audit:** not required.
- **Content synchronization assessment:** not required. This review is read-only: no repository file was edited, nothing was committed and nothing was posted.
- **Independent reviewer:** this session.
- **Substantive-change discussion:** may be triggered. The post hoc routing rule (M6), the tier-rule inconsistency (M7) and the split-review limit are for the maintainer.
- **Worktree:** detached at `24d8ba4`; `git status` clean.

## What I read in full (from disk, first line to last)

- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md` and the skills `independent-review`, `evidence-scout` and `validator-pitfalls`.
- `governance/independent-review.md`, `governance/evidence-discovery.md`.
- `governance/templates.md`, sections *Search Strategy comparison fields* and *Candidate Register* (lines 325–361).
- `research/hypotheses/HUM-3/card.md`.
- The strategy, the discovery report, the primary arm report and the disconfirmation arm report.
- The query log: the `arms` block, and every field of D01–D42 printed by script.
- The Candidate Register: every field of F07, F11, F12, F13 and F16, and of the 13 H records that carry a `second_arm`, with every `second_arm` field, printed by script (`/tmp/rvB_pairs.txt`, read in two pages).
- `evidence/SOURCES.md`: ID and citation columns only, by grep, for duplicates, as the assignment specifies.
- Issue #177 body: the AC-4 section, through the REST API.
- No mandatory item was read in part.
- The falsifier's raw output under `/tmp/s177/falsifier/` was **not** opened: the assignment limits the folding judgment to the committed files.

## Strategy freeze

- `git show faf33e2 --stat`: one file, the strategy, 192 lines.
- `git diff faf33e2 24d8ba4 -- <strategy>`: only the dated section "Change after the search, 2026-12-21" was appended (17 lines).
- That section says that no query family, criterion, tier rule or stop rule changed. See M6: a Tier B routing rule was introduced after the search and is not recorded there.

## Commands and results

All were run in the copy `/tmp/rvB_wt`, made with `git archive 24d8ba4`.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed (exit 0) |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed (exit 0) |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Context is fresh (exit 0) |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |

- **Gate:** not run, as instructed.
- **`tools/claim_check.py` (E7):** not checked, because no evidence brief is in scope.

Scripts used:
- Python `-I` one-liners over the two JSON files: per-part tag counts, Section-12 field presence, routing and tier totals.
- `/tmp/rvB_scripts/axs.py` and `/tmp/rvB_scripts/axs2.py`: arXiv listing search.
- `pdftotext` over each download, each in its own directory `/tmp/rvB_dl_*`.

## Item 1: Disconfirmation search (E4)

- **Counts by script (`hum3_parts`):** P1 = 11, P2 = 14, P3 = 19, from 42 queries (24 in family 6, 18 in family 7, all "WebSearch standard"). The arm report, the query-log note and discovery report §1 match these counts.
- **Aim of the queries.** They are genuinely aimed at null, contrary and adaptation results:
  - Smaller AI pull requests: D01, D07, D33.
  - Review time not rising: D02, D28.
  - Detection unrelated to size: D05.
  - Easier to review: D09.
  - Adaptation: D06, D37.
  - Comprehension null: D10.
  - AI summaries or aids improving detection: D12, D17, D22, D29, D36.
  - Against remedies: D14, D15, D16, D34, D39.
  - D20 and D30 are title look-ups, not disconfirmation queries. Even without them every part keeps at least six.
- **Coverage per remedy is thin.**
  - Remedy 1: D15 only.
  - Remedy 2: D34; D35 and D42 are tester intake.
  - Remedy 5: D16 and D39, and **no result was opened** for either ("None opened").
- **Contrary count per part.** The arm reports 0 for part 1 and 0 for part 2, but **gives no number for part 3**. The discovery report gives none for any part (M2).
- **Do the counts follow from the records?**
  - Part 1 (F01, F03, F04 null or unstable; 0 contrary) and the routing totals (11 Accept, 7 Context only) do follow.
  - For the 13 folded works, the falsifier's `expected_direction` and `falsifier_category` are no longer in the register, so its classification cannot be re-derived from the committed records (M1).
  - Non-material: the arm report's ranges include D13 under part 3 and D07 under part 2, although both are tagged P1 only. The counts are unaffected.

## Item 2: My queries, channels and what they found

**Channel limit (affects completeness).**
- No WebSearch tool was available in this session.
- The proxy refused every general index I tried, and I did not work around any refusal. Refused: dblp.org, api.semanticscholar.org, search.brave.com, www.google.com, api.crossref.org and four further hosts that the proxy did not name.
- **The ≥8 general-web-index reruns were therefore not done.** I ran 26 queries in one channel, the arXiv listing search (arxiv.org/search), on 2026-12-21:
  - 21 returned a page.
  - 4 returned HTTP 429. Three of them were not retried; "code review change size defect detection" was tried twice. None was worked around.
  - 1 returned an error page: `code review "change size" defects`. With five queries returning 0 results, 6 of the 26 gave no results at all.
- Of the 21, the first page of up to 50 results was inspected for 18; the first-page results of "AI-assisted code review time saved", "LLM code review assistant controlled experiment developers" and "AI-generated pull requests smaller" were not checked.
- The repeat review must still run the general-web reruns.

| # | Query (arXiv listing, all fields) | Total | Relevant result opened or identified |
| --- | --- | --- | --- |
| 1 | `code review "change size" defects` | error page | — |
| 2 | code review change size defect detection | HTTP 429 (twice) | — |
| 3 | pre-merge static analysis code review effort | 0 | — |
| 4 | code review AI generated pull request summary reviewers | 2 | 2402.08967 (= H11/F08) |
| 5 | LLM code review assistant controlled experiment developers | 2 | first-page results not checked |
| 6 | AI-generated pull requests smaller | 1 | first-page result not checked |
| 7 | code review AI assistance user study | 19 | **2607.24601** (opened, abstract) |
| 8 | LLM code review industrial | 78 | 2609.15877, 2606.01969 (opened, abstract) |
| 9 | code change summarization human study | 9 | 2601.17627 (opened, abstract; the falsifier's unopened D01/D07 lead: no size result in the abstract) |
| 10 | static analysis bots code review effort | 0 | — |
| 11 | continuous integration code review discussion | 19 | 2603.15935 (= H38) |
| 12 | self-review code | 333 | 2611.12019 (= H14); nothing else in the first 50 |
| 13 | AI-generated code review longitudinal | 7 | 2606.22721 (= H03/F02), 2604.00917 (in the primary notes) |
| 14 | code review explanation experiment | 30 | 2607.08990 (opened: preference study, no outcome) |
| 15 | AI code review defects detection experiment | 5 | nothing relevant |
| 16 | reviewers AI-generated code detection | 83 | **2607.29516** (PDF opened), **2609.06213** (abstract opened), 2603.15911 (= H24) |
| 17 | code review workload quality | 21 | 2607.13196 (= H09), 1807.01851 (abstract opened; primary arm opened it, not entered) |
| 18 | pull request size review | HTTP 429 | — |
| 19 | agentic pull requests review | HTTP 429 | — |
| 20 | Copilot code review | 67 | 2607.29516, 2609.06213 again |
| 21 | agentic pull requests size | 32 | 2610.29143 (opened), 2606.06752 (opened), 2611.21784 (registered via #147) |
| 22 | pull request size review defects | 2 | 2609.22610 (= H34/F18), 2603.13870 (opened: a queueing model, no data) |
| 23 | AI-assisted code review time saved | 0 | — |
| 24 | code review checklist LLM experiment | 4 | nothing relevant |
| 25 | test generation code review effort | 46 | 2607.02333 (opened: tool evaluation) |
| 26 | AI code review assistance (cross-check of 7) | — | as 7 |

**Material omissions found (M8):**
- 2607.29516: remedy 5, verification returned to the author.
- 2607.24601: explanations in AI-assisted review, a null on time.
- 2609.06213: a same-data null for the "checks less deeply" reading of H03 = F02.
- Bosu, Greiler and Bird (MSR): the original behind F16.

**Non-material (Context only at most):** 2609.15877 (Ericsson tool accuracy), 2606.01969 (participatory design, self-report), 2610.29143 (instrument failed its pre-registered calibration), 2606.06752 (Bloomberg, small agentic PRs, experience report), 2603.13870 (theory), 2607.02333 (tool evaluation), 2607.08990 (preferences).

**Sample of the arm's "opened but not entered" list (7 checked, abstract pages opened):**

| Work | Judgment |
| --- | --- |
| 2508.11034 | = H08 in the register; the choice is harmless. Its contrary "waits less" reading is not counted in the arm's part 2 tally. |
| 2607.13196 | = H09; harmless. |
| 2603.15911 | = H24; harmless. |
| 2611.24216 | = H15; harmless. |
| 2509.19708 | = D32 of #111; harmless. |
| 2610.21144 | Survey of 239, self-report; defensible. |
| 2508.18771 | No receiver outcome; defensible. |

Not sampled: Bosu, Greiler and Bird (MSR). It is the one wrong choice: F16 was entered and the original was not (M8d).

## Item 3: Originals opened, and checks of the F records

| F | Original opened (PDF SHA-256 prefix) | Numbers | Citation, version, status, entity |
| --- | --- | --- | --- |
| F01 (H02) | Dagstuhl PDF, 6 pp. (342b776c023a75dd) | All match: p = .805, r = .011; DiD +10.5, p = .053, "No effect"; 49.8/50.2; 20.43→16.75 h; DiD −1.54 h, p = .090; comments 5.0→4.0, DiD p = .649; approval .333→.441, DiD p = .877; 7 months; pseudo-adoption. No count metric among the 11. | ESEM 2026 art. 67; MAISA funding as stated |
| F02 (H03) | arXiv PDF (2c6176f628a7ec04) | All match. The 1.01→0.79 decline is first to tenth decile; p = .0014 is the early-vs-late test (conflated; non-material) | KDD 2026 workshop per arXiv comment |
| F03 (H05) | arXiv PDF (0f6fc1be1e4fb879) | 18,290; 14,938; 38→797; 42→743; ×21 and ×17.9; <0.2%; 1.04 and 0.62 days: all match | preprint |
| F04 (H10) | arXiv PDF (dc73b1935e28cc05) | "flips"; 38,709 and 3,100; 26 constructs and 67 relationships: match | preprint |
| F05 (H17) | arXiv PDF (120a66874e511f79) | "comparable" thoroughness; up to 60%; 20/12; 14: match | ASE 2026 per arXiv comment |
| F06 (H21) | arXiv PDF (aa9a65161b74cfa6) | n = 15; p = 0.59; ρ = 0.50 and −0.57; 4.7×; p = .001: match | v3 preprint |
| **F07** | arXiv PDF v3 (893d91254e035f79) | 29 developers; >50 h; no saved time; no more high-severity issues: match | USI and Florida State as stated. Shares authors (Tufano, Bavota) with registered P-2026-08, so "Replication: Unavailable" misses a family dependence (N2) |
| **F08** (H11) | arXiv PDF (456fce562312c058) | 19.3 h (ATT) and 1.57× match. In the analysis the treatment group was 17,177 merged or closed PRs, not 18,256; the method is propensity score weighting (N4) | DOI 10.1145/3643773 = arXiv 2402.08967 |
| **F09** (H22) | arXiv PDF (83d2630b05ed27d3) | 38.70%, −30.8%, −35.6%, >1,900 repositories: match | ICSE-SEIP 2026; DOI matches |
| F10 (H23) | arXiv PDF (002b03d74f5e2e7c) | Abstract numbers match. "74% vs 73%" is Ubisoft only (N3) | Record says abstract-page summary: **yes** (screening_depth, opened_url, diagnostic) |
| F11 | arXiv PDF (776cbd56ee2e6024) | Null correlation matches; favourable self-report omitted (**M12**) | v1 is dated **13 Nov 2026**, not 2026-11-17 |
| **F12** | arXiv PDF (4bc01c89bfe77d37) | "up to 12% for 87%" is the abstract's wording; the body differs (**M11**) | Vanderbilt and UNAM are printed on p. 1 |
| **F13** | arXiv PDF (80d961a1a057ffc0) | 23,247; 406 (1.7%); 45.4%; 28.3/80.0; 55.8/16.0; 974: all match | **Accepted at MSR'26 Mining Challenge** (arXiv comment and ACM reference block); the record says "preprint" (**M10**). Record says abstract-page summary: **yes** |
| **F14** (H35) | arXiv v2 PDF = PeerJ Comput. Sci. 5:e193 (715fcb45908e26c7) | n = 28 and the result text match | Published 2019-05-13, peer-reviewed. Funding disclosed (H2020 MSCA 642954; SNF PP00P2_170529). Competing interests declared (van Deursen is a PeerJ CS academic editor; di Biase and Bruntink are employed by SIG). H35 says "None declared on the page read" |
| F15 (H36) | arXiv PDF (3548918e872009b0) | 845,316; 100 projects; 10 languages; 401,790: match | MSR 2022. Record says abstract-page summary: **yes** |
| **F16** | Microsoft PDF, 2 pp. (23f741d538e21768) | 15%; ≥50%; 33%→67%; ≥20 files: match. **Six hours a week and 24 hours are cited from refs [6] and [5], not F16's own data** (**M9**) | A talk abstract ("IV. SPEAKER", "With this talk") |
| F17 (H32) | Springer page via WebFetch (stored copy; cannot be hashed) | 12.5/7.53/2.41; p < 0.1, p < 0.05, p < 0.01; half an hour; 71.6%; 67 of 70 from an outsourcing firm in India: match | SNF funding on the page |
| **F18** (H34) | arXiv PDF (468c7e7c86ede9ad) | 330,343; 756,814; 182; 56.7→61.5; ~10 files; 8.7%: match | Collection period **not stated**; "no AI" is unsupported (N1). Record says abstract-page summary: **yes** |

**Mandatory fields (Section 12), checked by script:**
- The five standalone F records carry all 18 fields, non-empty.
- Each of the 13 `second_arm` objects lacks citation, canonical_version, research_entity, funding, conflicts, scope, external_validity and replication. It also lacks the falsifier's `expected_direction` and `falsifier_category` and its tier.
- Those fields are present in the H record, but as the primary arm's reading.

**Could material be lost?** Yes, as far as the committed files show:
- F14's canonical URL (the PeerJ DOI) shows that the falsifier resolved the canonical version which H35 leaves "not verified". The falsifier's canonical version, conflicts and funding for F14 are gone.
- The direction and category fields that underlie the E4 counts are gone for 13 of 18 works.
- This contradicts the report's statement that nothing was dropped (M1).

## Item 4: Merging

**Pair identity.** All 13 pairs are the same work. Identifiers match: the same DOI or arXiv ID, or an arXiv ID whose page links the falsifier's DOI (F08 → 10.1145/3643773; F09 → 10.1145/3786583.3786851; F14 → 10.7717/peerj-cs.193).

**Routing conflicts.** Four, as stated: H21 = F06, H32 = F17, H34 = F18, H36 = F15. The rule's problems are in M6 and M7.

**Differences in number or direction between the two arms' readings:**

| Pair | H (primary) | F (falsifier) | Which the original supports |
| --- | --- | --- | --- |
| H05/F03 | "May weaken part 1 (content per change)" | "per-change null; count ×21/×17.9, so this does not weaken the premise and may fit it" | F: size stable; human-driven throughput ×21/×17.9; receivers not counted |
| H11/F08 | "Magnitudes not read"; "matching (entropy balancing)" | 19.3 h ATT; 1.57× | F. The method is propensity score weighting, not entropy balancing |
| H35/F14 | arXiv v2 2020-01-18; PeerJ "not opened, year not verified"; conflicts none; funding not checked | canonical PeerJ DOI | F. The arXiv v2 PDF is the PeerJ article, published 2019-05-13, with declared funding and competing interests |
| H32/F17 | "67 developers from one outsourcing firm (India)" | "67 professional Java developers" | Both consistent with the page; H is more exact |
| H34/F18 | AI-era share "not read" | "no AI" | H. The period is not stated |
| H03/F02 | words 18.6→13.5 | inline comments 1.01→0.79 with p = .0014 | Both numbers are in the original; F pairs the decile figures with the early-vs-late p-value |
| H02/F01 | changes requested 3.5→2.6% | approval .333→.441; DiD values | Both supported; no conflict |
| H21/F06, H10/F04, H36/F15 | relevance Direct / Contextual / Direct | Adjacent | A judgment, not a number; no error |
| H17/F05, H22/F09, H23/F10 | — | — | Consistent |

## Item 5: Routing of the F records against the criteria

- F07, F11, F12 and F13 meet inclusion (dated, attributable, empirical, Tier A). Accept is consistent with the playbook.
- F16 is a talk abstract without method, which fits the exclusion "commentary presented as empirical evidence". Context only is defensible. But the arm opened the fuller original (Bosu, Greiler and Bird) and did not enter it (M8d).
- Tier B F records: F14 and F15 are used for remedy 1 and F18 for remedy 1 and part 2, against the strategy's tier definition (M7).

## Item 6: Discovery report statements resting on the disconfirmation arm

- §1: the counts are accurate. No contrary count is given (M2).
- §2: "Nothing … dropped" is false (M1). "set by one rule" is false for H21 (M6).
- §4 part 1: "The disconfirmation arm found no work contrary at the card's level and three null or unstable results" is accurate against the records (F01, F03, F04). "size of a change did not rise **where counts did** (H02 = F01, H03 = F02 …)" is not supported (M4).
- §4 part 2: "low baseline detection (F16 …)" is not supported (M5). "found no study of volume absorbed with measured preserved detection" is accurate.
- §4 part 3: "shorter review or cycle time in … F12" is wrong (M3). "none shows the absence of a loss" holds only for a *later* loss, since F12 measures immediate comprehension. "Verification returned to the author: nothing found by either arm" is accurate about the arms, but a relevant work exists (M8a). Using Tier B smaller-batch work as remedy evidence breaks the tier rule (M7).
- §5: the remedy 5 gap row must change (M8a).
- §6: the deviation account is incomplete (N7).

## Item 7: The falsifier's mandatory-reading deviation

- **Accuracy of the record.** §6 is accurate in what it says but incomplete. The arm also reports:
  - `evidence/SOURCES.md` read only through grep of two columns.
  - The earlier Candidate Registers read at "title, routing and one grep hit only". The strategy requires them for deduplication.
  - The skill files not read from disk.
  - No evidence brief read.
  - `AGENTS.md` lines 401–511 unread.
- **Visible harm:**
  - Deduplication: I grep-checked every F identifier against all committed Candidate Registers and the registry. Only F06 (= D10 of #111) recurs, and it was flagged. No missed duplicate.
  - Vocabulary: consistent with the repository (Observed, Provisional, not equivalence, Cannot distinguish).
  - Claim boundaries slipped several times, all of the kind `DOCTRINE.md` and `GLOSSARY.md` guard against:
    - numbers cited by F16 recorded as its own findings (M9);
    - time to merge read as review time (M10);
    - an abstract's claim preferred over the body (M11);
    - a one-sided reading of F11 (M12);
    - "no AI" asserted for F18 (N1).
  - I cannot show that the missed reading caused these slips.
- **What should follow:**
  - Complete the §6 record (N7).
  - Correct the affected records (M9–M12, N1).
  - A full rerun of the arm is not needed. The maintainer should weigh the deviation together with the split-review limit.

## Findings

Material findings are M1–M13; non-material are N1–N7.

**M1 (material): discovery report §2, folding.**
- File: `issue-177-2026-12-21-hum3-discovery-report.md` §2, sentence "Nothing from either arm's record is dropped."
- Problem: by script, each of the 13 `second_arm` objects lacks citation, canonical_version, research_entity, funding, conflicts, scope, external_validity, replication, `expected_direction`, `falsifier_category` and tier.
- Fix: copy those fields for F01–F06, F08–F10, F14, F15, F17 and F18 from the falsifier's preserved file into each `second_arm` object in `issue-177-2026-12-21-hum3-candidates.json`. If that file is not available, replace the sentence with: "The disconfirmation arm's search provenance, URLs, screening depth, relevance, relationship, hypothesis comparison, diagnostic assessment, inclusion result, decision reason and routing are kept in `second_arm`; its citation, canonical version, research entity, funding, conflicts, scope, external validity, replication, expected direction and category were not carried over and are not in the committed record."

**M2 (material): no contrary count per part (E4).**
- Files: discovery report §1, and the arm report (part 3).
- Fix: add a row to the §1 table: "| Contrary candidates per part (E4) | Part 1: 0 (null or unstable: F01 = H02, F03 = H05, F04 = H10). Part 2: 0 (no work shows volume absorbed with preserved detection). Part 3: 0 at the card's level (no prose summary or AI aid shown to improve intake with no later loss; no checkable remedy shown to give no gain); against a remedy: 4 (F07; F10 = H23; F11; F14 = H35, Tier B); nearest to contrary: F12 (immediate comprehension with AI-written comments above human-written comments). |"

**M3 (material): discovery report §4 part 3, F12 misdescribed.**
- Replace "AI summaries and AI tools for the receiver: shorter review or cycle time in H11 = F08, H22 = F09 and F12, none with a later detection or understanding outcome, so none shows the absence of a loss; against, F07 …, H23 = F10 …, H24 and F13 …"
- with: "AI summaries and AI tools for the receiver: shorter review or cycle time in H11 = F08 and H22 = F09, and in F12 higher immediate comprehension with AI-written comments than with the original human-written comments on C/C++ snippets (short-answer questions only; no difference on the debugging task); none has a later detection or understanding outcome, so none shows the absence of a later loss. Against: F07 (no time saved and no more high-severity issues found with an AI review aid), H23 = F10 (low acceptance of generated comments), F11 (AI review use not correlated with less difficulty keeping up with pull-request volume; self-report), H24 and F13 (wrong agent descriptions)."

**M4 (material): discovery report §4 part 1, unsupported statement.**
- Problem: H02 = F01 has no count metric (11 metrics, none a count). H03 = F02 reports no rise in counts.
- Replace "Several works report that the size of a change did not rise where counts did (H02 = F01, H03 = F02, H05 = F03), which is the card's own stated weakener for a count-based reading; receivers are not counted in them."
- with: "Several works report that the size of a change did not rise (H02 = F01, pull-request size per developer; H03 = F02, median size of agent pull requests; H05 = F03, where merged pull requests per month also rose 21 and 17.9 times). Stable size is the card's own weakener for a content-per-change reading; none counts receivers, so none measures content per receiver."

**M5 (material): discovery report §4 part 2.**
- Replace "and low baseline detection (F16, H32), which fits ALT-1"
- with: "low baseline detection of seeded defects in one experiment (H32) and, in one company, a low share of review comments about possible defects (F16, a two-page talk abstract without a method), which fit ALT-1".

**M6 (material): discovery report §2 merge rule.** Three problems:
- (a) "For four they differ, and the merged routing is set by one rule" is false for H21 = F06, which is Tier A and was decided by D10 of #111.
- (b) The rule is a routing criterion written after both arms reported. It is not in the frozen strategy, whose change section says no criterion changed.
- (c) It was applied only to conflicts. F16 (usefulness against files changed, the arm's own "size relates to usefulness") stays Context only, and H37 (no detection, understanding or depth outcome) stays Accept.

Fixes:
- In §2 replace the sentence with: "For four they differ. H21 = F06 (Tier A) is kept as Hold because it is D10 of #111. For the three Tier B conflicts the merged routing is set by one rule, written after both arms had reported:"
- Add to the strategy's change section: "- **Tier B routing rule (added after the search, 2026-12-21).** A Tier B work is accepted for Flow A when it reports detection, understanding or checking depth against change size, review rate, reviewer load or position, or tests a remedy on such an outcome; a Tier B work that reports elapsed time only is context. Reason: the arms routed three Tier B works differently. Applied to all 15 Tier B records; changes: <list>."
- Then apply the rule to all 15 Tier B records. At least F16 and H37 (and H39, which the part A review should check) must be stated as kept or changed, with a `routing_note`.

**M7 (material): tier rule against part 3 use.**
- Problem: the strategy says Tier B "can bear only on the baseline of part 2 and on ALT-1", but family 5 lists "Tiers A and B, part 3". F14 ("contradict-in-part (part 3 remedy 1)"), F15 and F18, and discovery report §4 part 3 ("Smaller batches: one experiment …"), use Tier B works as remedy evidence.
- Fix in §4: replace "Smaller batches: one experiment with no gain" with "Smaller batches, Tier B only (pre-AI; under the strategy's tier rule these bear on the part 2 baseline and ALT-1 and do not test the remedy against the unchanged AI-assisted workflow): one experiment with no gain".
- Add to §6: "- **Tier rule inconsistency.** The strategy's tier definition limits Tier B to the part 2 baseline and ALT-1, while family 5 searches Tier B for part 3. The Tier B remedy works (H35 = F14, H36 = F15, H37, H38, H39, H34 = F18) are recorded as pre-AI context for the remedies; the maintainer decides whether family 5 or the tier definition governs."

**M8 (material): omitted works found by my queries.** Add each to the Candidate Register (new IDs) with all Section-12 fields:
- **(a) arXiv 2607.29516 v2 (14 Aug 2026).** Maddila, Rashik, Khan, Jha, Saindon, Nagappan, Rigby (Meta; Concordia), *From Code Review to Code Critique: Intent, Drift, and Spotlight for AI-Generated Diffs at Scale*. I opened the PDF.
  - In a progressive opt-in rollout, not randomised (Spring 2026), AI-assisted author self-review lets eligible diffs land without upfront peer review.
  - Guardrails: 0 defects attributed to self-reviewed diffs; revert rate 0.33% against a 0.17% baseline.
  - Showing drift scores gave an additional −5.76 points (Welch, one-sided p = .026, d = −0.28; Mann-Whitney p = .063).
  - Bears on remedy 5 (verification returned to the author) and remedy 3. The vendor evaluates its own tool. Tier A.
  - Proposed routing: Accept for Flow A.
  - In §5 replace the row "| Remedy 5 (verification returned to the author) | D16, D39 | #177 |" with "| Remedy 5 (verification returned to the author): one vendor-internal, non-randomised rollout of AI-assisted author self-review (<new ID>); no comparison of later detection or understanding | D16, D39; review query 'reviewers AI-generated code detection' | #177 |".
  - Correct §4 "Verification returned to the author: nothing found by either arm" to "Verification returned to the author: nothing found by either arm; the search review found one vendor-internal rollout (<new ID>)".
- **(b) arXiv 2607.24601.** Gao, Muñoz Barón, Habiba, Graziotin, Wagner; ISSTA 2026 (PACMSE) per arXiv comment. Abstract opened.
  - Within-subjects study, 34 participants, AI-generated reviews with full, feedback-only or no explanations.
  - "Explanation level did not significantly affect review time"; trust and agreement differ.
  - A null on intake time for prose explanations in an AI review aid (remedies 3 and 4). Tier A. Proposed routing: Accept for Flow A.
- **(c) arXiv 2609.06213.** Yu, Liu, Zhang (2026). Abstract opened.
  - The same 400 reviewers and 11,429 reviews of AIDev as H03 = F02. Four linguistic depth features show no monotonic decline across exposure deciles (Bonferroni-corrected p ≥ .36).
  - A same-family null on the "checks less deeply" reading. Proposed routing: Accept for Flow A, linked to H03 as one family.
  - Add to §4 part 2 after the H03 sentence: "A companion analysis of the same reviewers (<new ID>) finds no decline in four linguistic measures of comment depth."
- **(d) Bosu, Greiler and Bird (MSR study of useful code reviews at Microsoft).** The arm opened its page ("more files, lower share of useful comments") and did not enter it, but entered F16, a two-page talk abstract by the same group. I did not open it; this rests on the arm's own note.
  - Add it as a Tier B candidate and route it under the rule of M6.
  - Set F16 `decision_reason` to "Talk abstract by Microsoft authors without method; derivative of <new ID>; kept as context and pointer."

**M9 (material): F16 `diagnostic_assessment` and `canonical_version`.**
- In the diagnostic, replace "developers spend on average six hours a week reviewing others' changes; median 24 hours from request to sign-off" with "the paper cites other studies for developers spending on average six hours a week reviewing (its ref. [6], Bosu and Carver 2013) and a median of about 24 hours from request to sign-off (its ref. [5], Rigby and Bird 2013); these two are not F16's own data".
- Replace `canonical_version` with: "Two-page talk abstract (experience report with a 'Speaker' section) by Microsoft authors; venue and year not printed; URL path indicates 2015 (not verified)".

**M10 (material): F13 `canonical_version` and direction.**
- Replace `canonical_version` with: "arXiv v2, 2026-01-26 (v1 2026-01-08); accepted at the MSR '26 Mining Challenge Track per the arXiv comment and the paper's ACM reference block; proceedings version not opened".
- In the diagnostic, replace "Direction: the description is wrong in a small share of cases and when it is, review time rises and acceptance falls, consistent with reviewers checking the summary against the code;" with "Direction: the description is wrong in a small share of agent PRs (1.7%); where it is, acceptance is lower (28.3% against 80.0%) and mean time to merge longer (55.8 against 16.0 hours, among 115 merged high-inconsistency PRs), with slightly fewer reviews and comments per PR (0.42 against 0.74; 0.37 against 0.64; negligible effects). Time to merge is elapsed time, not review effort, so this does not show reviewers checking the summary against the code;".
- Set `research_entity` to "King's College London; University of Trieste; Harbin Normal University".
- Add to `scope`: "AIDev data (shared with H02, H03, H06, H07)".

**M11 (material): F12 diagnostic, decision reason and entity.**
- Replace the diagnostic's text from "Direction:" through "no active-time measure read." with: "In the 30-participant study the comparator was the original human-written comments of the same code (no no-comment arm). Overall correctness was 71.90% with human-written and 83.88% with COMCAT comments (p < 0.001). By task: short answer 72.38% against 86.46% (p < 0.001); code writing 66.67% against 82.22% (p = 0.097); debugging 75.6% with both. The abstract's 'across three … tasks' is not borne out task by task. Direction: AI-written comments beat human-written comments on immediate comprehension questions, not on the debugging task, which is the nearest to detection; no delayed test; no review of AI-produced changes; authors' own pipeline."
- Replace `decision_reason` with: "Human experiment in which AI-generated comments gave higher immediate comprehension than human-written comments on snippets; against the card's prediction for prose representations on that outcome only."
- Replace `research_entity` with: "Vanderbilt University (Grandel, Huang, Leach); Universidad Nacional Autónoma de México (Andersen)".

**M12 (material): F11 diagnostic one-sided; date and conflicts.**
- In the diagnostic, after "'AI review usage was not correlated with less difficulty keeping up with PR volume';" insert: "personally using AI for review was correlated with higher current difficulty (p = .006, r = .16), which the authors read as volume driving adoption; in the same survey 78% reported better review quality with AI (4% worse) and 68% faster review (11% slower), self-reported;".
- Replace `canonical_version` with "arXiv v1 preprint, 2026-11-13".
- Replace `conflicts` with: "Three of four authors are Microsoft employees and the first author was a Microsoft intern; the studied firm is described as 'a large, multinational software company', inferred (not stated) to be Microsoft".

**M13 (material): remedy 5 reported as a gap without opening any lead (D16, D39).**
- This conflicts with the `evidence-scout` skill: "Before reporting a gap, try a few more targeted queries for it".
- Fix: covered by M8a. In the arm report's line "remedy 5 (verification returned to the author; D16, D39: no accessible empirical study)" add "(no lead was opened; see the search review)".

**Non-material:**

- **N1. F18:** in `second_arm.diagnostic_assessment` replace "no AI" with "AI use not measured; the collection period is not stated in the text read, so AI-era PRs may be included".
- **N2. F07 `replication`:** "Unavailable; shares authors (Tufano, Bavota) with registered P-2026-08, so not an independent family for remedy 4". Add F07 and P-2026-08, and F13 (AIDev), to the §6 independence bullet.
- **N3. F10/H23:** after "74% against 73%" add "(Ubisoft)".
- **N4. F08:** replace "18,256 PRs … against 50,695 PRs without" with "18,256 PRs collected; in the analysis 17,177 merged or closed PRs with Copilot-for-PRs content against 50,695 without; average treatment effect on the treated under propensity score weighting". H11's "matching (entropy balancing is cited in references)" should read "propensity score weighting" (this is for the part A review).
- **N5. F02:** replace "inline comments per review 1.01 to 0.79 (-22%, p = 0.0014)" with "inline comments per review 1.01 (first decile) to 0.79 (tenth decile), −22%; early-vs-late paired test p = 0.0014".
- **N6. Arm report query ranges:** part 3 "D12 to D18" includes D13 (P1); part 2 "D05 to D11" includes D07 (P1). Correct the ranges to the `hum3_parts` tags.
- **N7. Discovery report §6:** append to the first bullet: "It also reports reading `evidence/SOURCES.md` only through grep of the ID and source columns, the earlier Candidate Registers at title and routing level only, `AGENTS.md` lines 1–400 of 511, the skill files only as supplied text, and no evidence brief. A check of every F identifier against the committed registers and the registry found no missed duplicate."

## Limits

- No general web index was reachable, so the required ≥8 general-web reruns were **not done**. The ≥3 second-channel reruns were exceeded in the arXiv channel. The repeat review must complete the general-web reruns.
- F17 rests on a WebFetch stored copy of the Springer page. Bosu, Greiler and Bird (M8d) was not opened by me.
- For M8b and M8c only the abstracts were opened.
- The arXiv listing search returned HTTP 429 on 4 queries (one of them tried twice). They were not retried further and were not worked around.
- The merge comparison judges H records written by my own model (claude-opus-5-5).
- Whether folding lost material beyond M1 could only be judged from the committed files, as instructed.
- Maintainer approvals are unverified.

## Outcome

**`Corrections required`.** The material findings M1–M13 cover:
- the folding statement;
- the missing E4 contrary count;
- four statements in the discovery report;
- the post hoc, selectively applied Tier B rule and the tier-rule inconsistency;
- three omitted works and one omitted original;
- errors in the F07-group records (F11, F12, F13, F16).

After correction, a repeat review should check these items and complete the general-web reruns.

Files: `/tmp/rv177/governance/reviews/issue-177-2026-12-21-hum3-discovery-report.md`, `/tmp/rv177/governance/reviews/issue-177-2026-12-21-hum3-candidates.json`, `/tmp/rv177/governance/reviews/issue-177-2026-12-21-hum3-strategy.md`, `/tmp/rv177/governance/reviews/issue-177-2026-12-21-hum3-search-arm-disconfirmation.md`. Working outputs: `/tmp/rvB_pairs.txt`, `/tmp/rvB_dl_*/`, `/tmp/rvB_abs/`, `/tmp/rvB_search/`, `/tmp/rvB_scripts/`.
