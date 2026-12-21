# Issue #177 AC-4 (HUM-3 Flow E search): Independent Search Review 2, part B (disconfirmation arm and merging)

**Outcome: `Corrections required`.** Review 1 part B's findings M1 to M13 and N1 to N7 were all applied or, where not, the report gives a reason. Part A's findings that touch the F records or the merging were also applied. This round finds five new material defects (R2-1 to R2-5) and six non-material ones (R2-N1 to R2-N6). Flow E assigns no verdict on HUM-3, and this review gives none.

- Reviewer model ID: **claude-opus-5-5**. I ran in a subagent session separate from every search, merging and earlier review session. The session ID is not exposed to me.
- Date: 2026-12-21. Reviewed head `0c946ff` (branch `issue-177-flow-e-search`), base `b6f728d`. The change reviewed is `git diff 24d8ba4 0c946ff`.
- Worktree: `/tmp/rv177b`, clean and detached. `git status` showed 0 changed files before and after.
- **Independence statement.** I am claude-opus-5-5. Three earlier pieces of work ran on my model, each in a separate session: the primary arm (Q01–Q51, H01–H42), the correction round (Q52–Q79, H43–H53) and review 1 part B. So I do not review the primary arm's records or the correction round's records. I read them only where the merging or the discovery report relies on them.
  - The other authors: the strategy, merging, corrections and discovery report are by claude-fable-5-2; the disconfirmation arm (D01–D42, F01–F18) is by claude-sonnet-5-5.
  - Limit: several fix texts that I check here were written by review 1 part B, which ran on my own model.
- Statements in the files about the maintainer's decisions are the authors' statements, and I have not verified them. This report carries no user authority. I edited nothing, committed nothing and posted nothing.

## Start-of-work declaration

- Active issue and live master plan: #177, AC-4; #143.
- Role: `independent-reviewer`, with role-scoped reading.
- Maintainer approval of scope: the brief only; not verified.
- Flow: E, repeat Independent Search Review (`governance/evidence-discovery.md` §14), part B.
- Files in scope: the `governance/reviews/issue-177-2026-12-21-hum3-*` files changed by `24d8ba4..0c946ff`.
- Source IDs in scope: none changes use or status. `evidence/SOURCES.md` and the earlier registers were used only to check for duplicates.
- Evidence review: No. Integration audit: No.
- Content synchronization assessment: No. This is a read-only review that changes no file.
- Independent reviewer available: Yes, this session, with the same-model limit above.
- Substantive-change discussion potentially required: Yes. The maintainer items in report §7 remain open.
- Mandatory playbooks read: `evidence-discovery.md`, `independent-review.md`, and the two named sections of `templates.md`.

## What I read in full (from disk, first line to last)

- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md` and the skills `independent-review`, `evidence-scout` and `validator-pitfalls`.
- `governance/independent-review.md`, `governance/evidence-discovery.md`.
- `governance/templates.md`: lines 1–25 (start-of-work template), *Search Strategy comparison fields* and *Candidate Register* (lines 325–361).
- `research/hypotheses/HUM-3/card.md`.
- In `governance/reviews/`: the strategy, the discovery report, the correction-round report, review 1 part A and part B, and the disconfirmation arm's report.
- The query log: every field of all 121 entries, printed by script (`/tmp/rv2B_q.txt`), plus the `arms` and `review_found` blocks.
- The Candidate Register for my part: every field of F07, F11, F12, F13 and F16, and of the 13 H records that carry `second_arm` (including every `second_arm` field). Printed by script to `/tmp/rv2B_rec.txt` and read in four pages.
- The raw disconfirmation file (`…-candidates-arm-disconfirmation.json`): compared by script, field by field.
- `evidence/SOURCES.md` and the other registers: checked by grep for duplicates only.
- No mandatory item was read only in part.

## Commands and results

All were run in a copy made with `git archive 0c946ff` into `/tmp/rv2B_wt`.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed (exit 0) |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed (exit 0) |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | RI context is fresh (exit 0) |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |

- The Repository Gate was not run, as instructed.
- `tools/claim_check.py` (E7) was not run, because no evidence brief is in scope.
- Scripts: `python3 -I` one-liners for the field comparisons, the character-level checks of the fix texts, the E4 tag counts and the routing comparison. PDFs were read with `pdftotext`, each download in its own directory `/tmp/rv2B_dl_*`.

## Item 1: Review 1 findings and their status

The character checks were run by script (exact substring or equality) against the corrected files.

| Finding | Status | Note |
| --- | --- | --- |
| B-M1 (folding) | Applied exactly | All 13 `second_arm` objects now hold every field of the raw falsifier record (item 2). "Nothing … dropped" is removed. The raw files are committed. |
| B-M2 (E4 contrary row) | Applied with a difference | Part B's text is present exactly. The report adds "This count is the disconfirmation arm's …; the works added in the correction round are not in it". This does not change the meaning, but see R2-2 on the substance. |
| B-M3 (§4 part 3, F12) | Applied with a difference | Part B's F12 and "Against" clauses are present exactly. Added: "(self-selected adopters)" and "(vendor-run)"; H24 and F13 separated using part A's text; correction-round works added. The meaning is the same or clearer. |
| B-M4 (§4 part 1) | Applied with a difference | Part A's text (A-2) was used instead of part B's. It no longer says counts rose for H02 or H03 ("Only H05 = F03 reports a rise in counts"). The meaning meets M4. |
| B-M5 | Applied exactly | |
| B-M6 (merge rule) | Applied with a difference | The §2 sentence keeps M6's meaning and adds the D10 detail. The strategy has the rule text exactly; "15 records" became "17" with the change list. The rule was applied to all 17 Tier B records, each with a `routing_note`. |
| B-M7 | Applied exactly | §4 text is exact. The §6 bullet adds H53. |
| B-M8 (a)–(d) | Applied | H46, H47, H45 and H48 added. The §5 remedy-5 row and §4 text are applied with additions (Q73–Q78, H53). The F16 decision reason is set, but see R2-4. |
| B-M9 | Applied exactly | |
| B-M10 | Applied exactly | The trailing "Provisional…" sentence was also changed to say who opened the PDF. This is marked in the record. |
| B-M11 | Applied exactly | |
| B-M12 | Applied exactly in the three fields named | `publication_date` still reads 2026-11-17 (R2-5). |
| B-M13 | Not applied in the arm report; reason given | The arm report is filed as returned. Report §7 states the correction, and §5 lists the remedy-5 gap with H46. Acceptable. |
| B-N1 | Applied exactly in the diagnostic | "no AI" remains in `second_arm.external_validity` (R2-N1). |
| B-N2 | Applied exactly | F07, P-2026-08 and F13 are added to the §6 independence bullet. |
| B-N3, B-N5 | Applied exactly | |
| B-N4 | Applied with a difference | ", in open-source projects" was dropped from F08's diagnostic (R2-N3). Not a change of meaning. |
| B-N6 | Not applied; reason given | The raw arm report is not edited; report §7 states the correction. |
| B-N7 | Applied with a difference | Part A's bullet plus the "no evidence brief" and duplicate-check sentences. The content is complete. |
| A-2, A-3 (statements on F01–F03, F12, F13) | Applied | See M3 and M4. |
| A-4 (routing rule) | Applied (option a) | H37 and H39 set to Context only; H38 kept with its reason. Strategy change section extended. |
| A-5 (folding) | Applied | As M1. |
| A-7 (independence) | Applied with additions | |
| A-10 (DOIs) | Applied for H11 and H22, not for H35 | R2-N4. |
| A-12 (deviation) | Applied | |

## Item 2: `second_arm` and the standalone F records against the raw falsifier file

I compared every field by script. The field `arm` was added to all 18 records; it is a label and changes no content.

| F | Register record | Fields that differ from the raw file | Explained by `corrections` |
| --- | --- | --- | --- |
| F01, F03, F04, F05, F06, F09, F14, F15, F17 | `second_arm` of H02, H05, H10, H17, H21, H22, H35, H36, H32 | none | — |
| F02 | H03 | `diagnostic_assessment` | Yes (N5) |
| F08 | H11 | `diagnostic_assessment` | Yes (N4) |
| F10 | H23 | `diagnostic_assessment` | Yes (N3) |
| F18 | H34 | `diagnostic_assessment` | Yes (N1) |
| F07 | F07 | `replication` | Yes (N2) |
| F11 | F11 | `canonical_version`, `conflicts`, `diagnostic_assessment` | Yes (M12) |
| F12 | F12 | `decision_reason`, `diagnostic_assessment`, `research_entity` | Yes (M11) |
| F13 | F13 | `canonical_version`, `diagnostic_assessment`, `research_entity`, `scope` | Yes (M10) |
| F16 | F16 | `canonical_version`, `decision_reason`, `diagnostic_assessment` (plus a new `routing_note`) | Yes (M9, M8d) |

- There is no unexplained difference.
- The routing fields `arm_proposed_routing` match both raw files for H21, H32, H34 and H36. The other nine pairs agree between the arms and with the merged routing.

## Item 3: My own queries (all 2026-12-21)

**Channel 1: general web index (WebSearch, standard mode), 10 queries.**

| # | Query | What it found |
| --- | --- | --- |
| W1 | code review effectiveness not related to change size defects found empirical study | 1805.10978 (= H35), 2610.15567 (arm notes), the PID3556473 PDF (= F16), 2005.09217 (= H31), 2609.22610 (= H34), refused hosts |
| W2 | AI agent pull requests smaller than human pull requests lines changed empirical | 2601.17581, 2601.17627 (abstract opened: symbol churn and message alignment; no size result), 2509.14745, 2610.03969 (off-scope) |
| W3 | LLM-generated pull request summary improves reviewer defect detection controlled experiment | 2505.16339, 2402.08967 (= H11), 2411.11401 (= F07), 2508.11034 (= H08), 2511.09223 (abstract opened: a 7-person preference study, context at most) |
| W4 | reviewers adapt to AI-generated code over time longitudinal review quality preserved | H03, H02, 2607.13196 (= H09), H01, 2610.11179 (arm notes), P-2026-12, F11. Nothing new. |
| W5 | author self-review before code review defects effectiveness experiment AI-assisted | F07, 2505.16339, P-2024-03, vendor blogs. Nothing new for remedy 5. |
| W6 | pre-merge automated tests static analysis reduce code review effort empirical study reviewers | Johnson et al. VL/HCC 2017 (D34 lead), 2003.03001, 2603.15935 (= H38), 2503.09510 (abstract opened: an SLR, context) |
| W7 | LLM code explanation improves program comprehension user study randomized developers 2025 | **2307.08177** (abstract opened), 2510.17894 (abstract opened: an SLR), 2606.28882 (abstract opened: introductory programming, not development work), 2408.00686, ComCat (= F12) |
| W8 | AI code review assistant controlled experiment reviewers found more bugs less time | F07, 2505.16339, 2508.09676, 2507.13499 (= H49). Nothing new. |
| W9 | code review volume increase AI review latency unchanged quality defects no increase study 2026 | Vendor and press pages (LeadDev, DX, CodeRabbit), H09. No study. |
| W10 | small pull requests stacked diffs no effect defects review overhead empirical | H35 (PeerJ), H36, ESEM 2026.26 (= H37), 2606.06752 (already judged by review 1). Nothing new. |

**Channel 2: `site:arxiv.org` (WebSearch), 4 queries.**

| # | Query | What it found |
| --- | --- | --- |
| S1 | site:arxiv.org explanations AI-generated code understanding lab study improved comprehension | **2403.02491 (Ivie)** at the top; 2307.08177; 2405.10250 and 2403.06050 (non-professional or education); H21 |
| S2 | site:arxiv.org code review AI assistance reviewers detection preserved workload increased pull requests field experiment | 2505.16339, 2604.03196, 2601.13754 (primary notes), H01, F11. Nothing new. |
| S3 | site:arxiv.org self-review AI-generated code developers verify own code before submitting study | 2504.16485 (Q74 lead), 2611.10058, 2405.12641. Nothing for remedy 5. |
| S4 | site:arxiv.org tests accompanying pull requests reduce review effort reviewers empirical | H38, 2602.14611, H35, 2108.09946 (latency overview). Nothing new for remedy 2. |

**What the reruns show.**
- Every routine hit was already in the 58-work register, in a query log note or in a review list.
- Remedies 2 and 5 and "volume absorbed with preserved detection" returned nothing new. This is consistent with the §5 gap rows.
- One material omission: Ivie (R2-3).
- One lower-relevance lead: Nam et al. (R2-N6).
- Both sit squarely under family 7 ("LLM explanations improve comprehension experiment"; the arm ran D17, D31 and D36).

## Item 4: E4 disconfirmation counts

**Queries by part (script, `hum3_parts`): P1 = 11, P2 = 14, P3 = 19.** There are 42 queries: 24 in family 6 and 18 in family 7. Each part has at least six, and each part still has at least six without the title look-ups D20 and D30.
- Remedy coverage in the arm: remedy 1 D15; remedy 2 D34; remedy 5 D16 and D39, with no result opened. This matches report §1.
- The correction round added Q70–Q72 (remedy 2) and Q73–Q78 (remedy 5), as §1 says.

**Contrary count (report §1), checked against the records:**
- **Part 1: 0.** Rests on F01 = H02, F03 = H05 and F04 = H10, all null or unstable. All three are fairly called null or unstable and not contrary at the card's level (content per receiver).
- **Part 2: 0 "no work shows volume absorbed with preserved detection".** Accurate at the card's level. But it names none of the arm's null or weakening part-2 records: F01 (ALT-5), F05 = H17 (thoroughness unchanged for LLM-labelled code; `expected_direction` "Weakens" in both arms) and F06 (null). See R2-2.
- **Part 3: "against a remedy: 4".**
  - F07: fair (no time saved; no more high-severity issues).
  - F10 = H23: weak. The falsifier's own `expected_direction` is "Cannot distinguish" and its category "mixed (remedy 4)".
  - F11: a null correlation, but in the same survey 78% reported better and 68% reported faster review with AI (record corrected under M12). "Against" is one-sided.
  - F14 = H35: fair as a pre-AI null, flagged Tier B.
- **"Nearest to contrary: F12".** Defensible, but F08 = H11 and F09 = H22 (both `expected_direction` "Weakens" in the arm; F08 is called "the main contrary item for prose summaries") go unnamed. See R2-2.

## Item 5: Originals opened (F-origin records changed after review 1)

All via curl from arxiv.org or microsoft.com, one try each. The SHA-256 prefixes match review 1 part B's where it gave them.

| Work | PDF SHA-256 prefix | Checked against the page |
| --- | --- | --- |
| F11 (2611.18939) | 776cbd56ee2e6024 | `[Submitted on 13 Nov 2026]`. n = 24 and 2,590. p = .006, r = .16; 78%/4% and 68%/11% (§4.3.1); Microsoft affiliations for Bird, Butler and Murphy-Hill; "internship at Microsoft"; "large, multinational" company. All match the corrected record. **`publication_date` 2026-11-17 is not supported (R2-5).** |
| F12 (2407.13648) | 4bc01c89bfe77d37 | 71.90% against 83.88%; 72.38% against 86.46% (p < 0.001); 66.67% against 82.22% (p = 0.097); 75.6% for both; Vanderbilt and UNAM. All match. |
| F13 (2601.04886) | 80d961a1a057ffc0 | 23,247; 406 (1.7%); 45.4%; 28.3 against 80.0; 55.8 against 16.0 (means); 115 merged; 0.42/0.74 and 0.37/0.64 (negligible); "Accepted by MSR'26 Mining Challenge Track"; King's College London, Trieste, Harbin. All match. |
| F16 (PID3556473) | 23f741d538e21768 | 15%; at least 50%; 33% to about 67%; 20 or more files; six hours [6] and 24 hours [5]; talk abstract. All match. Its references are [1]–[6]: Votta, Mäntylä, Bacchelli & Bird, Czerwonka 2013, Rigby & Bird, Bosu & Carver. **H48 (Bosu, Greiler and Bird) is not cited (R2-4).** |
| F07 (2411.11401 v3) | 893d91254e035f79 | 29 developers; "did not result in saved time"; authors Tufano, Martin-Lopez, Tayeb, Dabić, Haiduc, Bavota. The replication note is supported. |
| F08 = H11 (2402.08967) | 456fce562312c058 | 18,256 collected; 17,177 merged or closed; propensity score weighting; 19.3 h; 1.57×. Match. |
| F02 = H03 (2606.22721) | 2c6176f628a7ec04 | 1.01 (first decile) to 0.79 (tenth); early-vs-late Wilcoxon p = 0.0014. Match. |
| F18 = H34 (2609.22610) | 468c7e7c86ede9ad | No collection years appear in the text (grep for 20xx, "period"). "Not stated" is supported. |
| F14 = H35 (1805.10978 v2) | 715fcb45908e26c7 | "Published 13 May 2019"; H2020 MSCA 642954; SNF PP00P2_170529. Match. arXiv v2 date 18 Jan 2020 also matches. |
| F10 = H23 (2411.07091) | 002b03d74f5e2e7c | "74% vs 73% at chunk level) in Ubisoft". Match. |
| New: Ivie (2403.02491 v1) | 1e1da9d4c8e03c15 | See R2-3. |
| New: 2307.08177 | abstract page only | See R2-N6. |

## Item 6: Merging and routing

- **Tier B rule, applied to works from or screened by the disconfirmation arm:**
  - H32 = F17: detection by size, so Accept.
  - H34 = F18: comment presence by file count, so Accept.
  - H35 = F14: remedy tested on detection, so Accept.
  - H36 = F15: elapsed time only, so Context only.
  - F16: talk abstract, Context only.
  - H48 (opened by the arm, not entered): usefulness against files, so Accept.
  - Each follows the recorded rule, and each carries a `routing_note`. `arm_proposed_routing` is correct for the four conflicts.
- **Report statements resting on the disconfirmation arm:**
  - §1: query counts are correct; for the contrary row see R2-2.
  - §2: correct, except the F16 row (R2-4).
  - §4 part 1: supported.
  - §4 part 2: omits H17 = F05 (R2-1).
  - §4 part 3: F11 one-sided (R2-2).
  - §5: supported.
  - §6: the deviation account is now complete and accurate.
  - §7: accurate.
- **Falsifier reading deviation.** It is recorded in §6. Both reviews' positions are stated accurately, and it is left to the maintainer in §7. That is not a finding.
- **Self-review of the earlier review.** The F16 "derivative of H48" text (R2-4) and the E4 row (R2-2) originate in review 1 part B, which ran on my model. I correct them here.

## New findings

### Material

**R2-1. Discovery report §4, part 2 omits H17 = F05, a part-2 result both arms classified as weakening.**
- File: `issue-177-2026-12-21-hum3-discovery-report.md`, §4 "Part 2, mechanism".
- Problem:
  - Both arms record *Same Scrutiny, More Time* (eye-tracking experiment, 32 practitioners): thoroughness was "comparable" for LLM-labelled code, with longer fixation. The primary arm says "May weaken the 'checks less deeply' response"; the falsifier says "weaken (part 2 …)", `expected_direction` "Weakens", category "null (thoroughness) / adaptation".
  - Part 2 names H02, H03, H45, H44, H43, H15, H16, H14 and H21, but not H17. The omission predates review 1 and neither review caught it.
- Fix: after "They measure different contrasts." insert:
  > "In a laboratory eye-tracking experiment (H17 = F05; 32 practitioners, four small Python files, the LLM label manipulated, not the provenance), thoroughness did not change for code labelled as LLM-generated and fixation time was longer; both arms record this as weakening the 'checks less deeply' response at small, fixed volume; volume was not varied and no later outcome was measured."

**R2-2. The E4 contrary row (§1) and the "Against" list (§4 part 3) are not balanced against the records.**
- Files: discovery report §1 row "Contrary candidates per part (E4)", and §4 part 3.
- Problems:
  - (a) Part 2 names none of the arm's null or weakening records.
  - (b) F10 is counted "against a remedy", but the arm records it as "Cannot distinguish" / "mixed".
  - (c) F11 is counted, and listed in §4, as against remedy 4 without the favourable self-reports now in its own record (M12).
  - (d) F08 and F09, which the arm records as "Weakens" for part 3 on elapsed intake time, are not named.
- Fix: replace the row's result cell with:
  > "Part 1: 0 (null or unstable: F01 = H02, F03 = H05, F04 = H10). Part 2: 0 at the card's level (no work shows volume absorbed with preserved detection); null or weakening at a lower level: F01 = H02 (review changes also in control repositories, ALT-5), F05 = H17 (thoroughness unchanged for LLM-labelled code at small, fixed volume), F06 = H21 (no detected comprehension difference, n = 15). Part 3: 0 at the card's level (no prose summary or AI aid shown to improve intake with no later loss; no checkable remedy shown to give no gain); against a remedy or mixed: 4 (F07; F10 = H23, mixed: low acceptance at low cost; F11, a null correlation in a survey whose respondents mostly reported better and faster review with AI; F14 = H35, Tier B); weakening the card's prediction on elapsed intake time only: F08 = H11, F09 = H22; nearest to contrary: F12 (immediate comprehension with AI-written comments above human-written comments). This count is the disconfirmation arm's, as Independent Search Review 1, part B, stated it; the works added in the correction round and by review 2 are not in it."
- And in §4 part 3 replace:
  - "F11 (AI review use not correlated with less difficulty keeping up with pull-request volume; self-report)"
  - with "F11 (AI review use not correlated with less difficulty keeping up with pull-request volume, while 78% of respondents reported better and 68% faster review with AI; all self-report)".

**R2-3. Omitted Tier A work under family 7: Ivie (arXiv 2403.02491, CHI 2024).**
- Citation: Litao Yan, Alyssa Hwang, Zhiyuan Wu, Andrew Head (University of Pennsylvania), *Ivie: Lightweight Anchored Explanations of Just-Generated Code*. arXiv v1 2024-03-04; "to be published in … CHI 24" per the arXiv comment.
- Found by: S1 (top result) and W7 neighbourhood.
- Opened: the full PDF (3 pp.). §5–6 read.
- What the PDF reports:
  - 32 programmers (mostly graduate students), within-subjects. Copilot-generated OpenCV code in 5-minute tasks, with explanations anchored next to the code, against a GPT-3.5 chat-explainer baseline.
  - Comprehension of the generated code: 90.2% against 65.0% correct (F = 23.6, p < 0.001); answers faster, 2.8 s against 3.6 s (F = 9.82, p = 0.011).
  - Attention on generated code: no significant difference (3.36 against 4.13 min, p = 0.14).
  - Task load lower on all five NASA-TLX dimensions (p < 0.001).
  - The authors built the tool. The assessment is immediate. The comparator is another AI aid, not the unchanged workflow.
- Why it matters: it is the closest found test of remedy 3 (AI-written explanation) on the self-check handoff for AI-produced code. It shows higher immediate understanding against the card's prose-summary prediction, and it is not in the register, the query log or either review.
- Route: **Accept for Flow A**, Tier A. Parts: part 3, remedy 3 and the self-check handoff (prediction 3). It contrasts with F12 and H47.
- Fix:
  - Add record H54 (or the next ID) with all Section-12 fields from the PDF.
  - Add it to §3 Tier A Accept and §4 part 3 after the F12 clause: "and in H54 (Ivie; 32 programmers, Copilot-generated code, explanations anchored to code expressions, against a chat-explainer baseline) higher immediate comprehension of the generated code (90.2% against 65.0% correct), with the authors' own tool".
  - Add a query-log entry for the review's queries (`review_found`).

**R2-4. F16 described as "derivative of H48" and H48 as "its original"; the records and the original do not support this.**
- Files and texts:
  - `issue-177-2026-12-21-hum3-candidates.json`, F16 `decision_reason`: "derivative of H48".
  - F16 `routing_note`: "its original H48 is the accepted record".
  - F16 `replication`: "…opened at abstract level only" (stale).
  - Discovery report §2 table, F16 row: "its original is H48".
- Problem:
  - F16's reference list does not cite Bosu, Greiler and Bird. The H48 record itself says F16 reports "similar figures … without citing this paper".
  - F16 also reports a share of defect-related comments (about 15%) and a 20-file threshold that H48's record does not contain.
  - The wording came from review 1 part B (M8d).
- Fix:
  - F16 `decision_reason`: "Talk abstract by Microsoft authors without method; it reports figures similar to H48 (same Microsoft research programme, shared author Greiler) without citing it, and a share of defect-related comments (about 15%) that H48 does not report; kept as context and pointer."
  - F16 `routing_note`: "Tier B routing rule (strategy, change of 2026-12-21, applied to every Tier B record): a talk abstract without a method; H48, a related MSR study of the same research programme that F16 does not cite, is the accepted record; Context only (unchanged)."
  - F16 `replication`: "Unavailable; H48 (Bosu, Greiler and Bird, MSR 2015) is a related study of the same Microsoft research programme with a shared author; F16 does not cite it."
  - §2 table F16 cell: "Context only: a talk abstract without a method; H48, a related study of the same research programme that F16 does not cite, is accepted".
  - Add a `corrections` entry to F16.

**R2-5. F11 `publication_date` contradicts the original and the record's own version field.**
- File: `issue-177-2026-12-21-hum3-candidates.json`, F11 `publication_date`: "2026-11-17".
- Problem: the arXiv page reads "[Submitted on 13 Nov 2026]", and `canonical_version` (corrected under M12) says 2026-11-13.
- Fix: set `publication_date` to "2026-11-13 (arXiv v1)" and extend the M12 `corrections` entry.

### Non-material

- **R2-N1.** H34 `second_arm.external_validity`: "Mined proxies for bugs and attention, no AI, public projects." Replace "no AI" with "AI use not measured, collection period not stated". This is the same correction as N1; it reappeared when the field was copied under M1.
- **R2-N2.** F16 `replication`: stale reference to "opened at abstract level only". Covered by the R2-4 fix.
- **R2-N3.** H11 `second_arm.diagnostic_assessment`: the N4 replacement dropped ", in open-source projects". Restore it after "against 50,695 without".
- **R2-N4.** H35: `canonical_version` now gives the PeerJ article (published 2019-05-13), but `canonical_url` is still arXiv. By contrast, H11 and H22 were moved to the DOI the falsifier recorded. Set `canonical_url` to "https://doi.org/10.7717/peerj-cs.193 (publisher DOI, as the disconfirmation arm recorded; arXiv copy https://arxiv.org/abs/1805.10978)". `publication_date` "2020-01-18 (arXiv v2)" is supported as labelled.
- **R2-N5.** §4 part 2 does not mention H36 = F15 (Tier B; size not related to time to merge) against prediction 1. It is elapsed time only and recorded as context, so its omission from the narrative is acceptable. Optional mention.
- **R2-N6.** Lower-relevance lead, not in any record: Nam et al., *Using an LLM to Help With Code Understanding*, arXiv 2307.08177 (v3 2024-01-16). Abstract opened only. 32 participants; an in-IDE LLM explainer aided task completion more than web search. The comparator is web search, the code is not AI-produced and there is no detection outcome. Record it in the query log notes or as a Context-only or held candidate for the steward.

## Limits

- I did not review the primary arm's or the correction round's own records (H01–H53), because they ran on my model. I used them only for merging and report checks. Several fix texts that I checked were written by review 1 part B on my model.
- The general web reruns were done (10 queries), and a second channel (`site:arxiv.org`, 4 queries). There was no citation index. The results lean towards arXiv, like the arms'.
- Ivie was read in full from the arXiv PDF; 2307.08177 and five other leads only at abstract level.
- The maintainer's approvals and decisions are unverified.
- The model-diversity check (a reviewer outside the Claude family) is not addressed by this review, as report §6 states.

## Outcome

**`Corrections required`.** The material findings are:
- R2-1: §4 part 2 omits H17 = F05.
- R2-2: the E4 row and §4 part 3 are not balanced against the records.
- R2-3: an omitted Tier A work, Ivie (arXiv 2403.02491).
- R2-4: the unsupported "derivative/original" relationship of F16 to H48.
- R2-5: the F11 publication date.

All review 1 part B findings and the F- and merge-related part A findings were applied, or were not applied with a stated reason. This is the second `Corrections required` on this change. Under `governance/independent-review.md` (round limit, M9), the remaining findings and both positions go to the maintainer, who decides whether to correct, accept with a recorded limit, or stop.

Files: `/tmp/rv177b/governance/reviews/issue-177-2026-12-21-hum3-discovery-report.md`, `/tmp/rv177b/governance/reviews/issue-177-2026-12-21-hum3-candidates.json`, `/tmp/rv177b/governance/reviews/issue-177-2026-12-21-hum3-candidates-arm-disconfirmation.json`. Working outputs: `/tmp/rv2B_q.txt`, `/tmp/rv2B_rec.txt`, `/tmp/rv2B_wt/`, `/tmp/rv2B_dl_*/`, `/tmp/rv2B_abs/`.
