# Issue #208 AC-5 (strength checklists, batch 2): independent review, part B

- **Reviewer model ID:** claude-sonnet-5-5. I am neither claude-opus-5-5 (drafted the checklists) nor claude-fable-5-2 (wrote the records). I had no access to the author's notes. Statements about the maintainer's decisions are the author's unverified statements.
- **Date:** 2026-12-17
- **Reviewed head:** 49ec380 (branch issue-208-checklists-batch-2). **Base:** 6c7cc2e, the head of PR #213, itself based on main 46e6dde. I did not check the main 46e6dde relationship.
- **Role and scope:** I did not edit, commit, push or comment on GitHub. I worked in the read-only worktree /tmp/rvb2b and kept the downloaded originals in /tmp/orig_b.

## Start-of-work declaration

- **Role:** independent-reviewer, with role-scoped reading under AGENTS.md ("Agent roles and harness").
- **Issue:** #208, AC-5, batch 2, part B. Scope approval is as stated in the work record (the author's statement, unverified). Master plan: #143.
- **Primary flow:** Flow D-adjacent. Under `governance/status-model.md` ("Source strength checklist"), adding a checklist to a `Verified` brief with nothing else changed does not trigger Flow D.
- **Source IDs in scope:** P-2026-03, P-2025-14, P-2025-13, P-2026-09, D-2025-11, P-2025-04.
- **Reviews required:** independent review of the checklist items against the brief and the originals. No integration audit and no state change.
- **Content synchronization assessment:** required. I checked the CHANGELOG, `governance/memory.md`, the implementation record and the work record.
- **Independent reviewer:** this session.
- **Substantive-change discussion:** possibly triggered. The reading of "tools of the kind the study evaluates" (findings 1 and 2) is a maintainer decision.

## What I read in full

- AGENTS.md (all 511 lines), DOCTRINE.md, GLOSSARY.md, evidence/README.md.
- The six rows of my sources in evidence/SOURCES.md (each row printed untruncated, 520 to 637 characters). I did not read the rest of that file.
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `governance/independent-review.md`, `governance/status-model.md`.
- `governance/hypothesis-evaluation.md`, the whole *Source strength rubric* section (lines 454 to 599).
- `governance/templates.md`, lines 80 to 169 (the *Source strength checklist* section and what follows it).
- The implementation record and the work record.
- All six briefs, every line including the historical blocks.
- The batch-wide diff stat, the CHANGELOG and memory.md hunks, and the P-2025-01 Source strength section for comparison.

## Commands and originals

**Structure check.** I ran `python3 -I /tmp/chk_b.py`, which compares `git show 6c7cc2e:<path>` with `git show 49ec380:<path>`. All six files are a pure single insertion of one `## Source strength` block. The sizes are METR 32 lines, Stray 42, Chen 42, Armesto 48, GitHub 43, GitClear 56. Each block starts with the heading `## Source strength` and carries the template's ten items in order. Every mark is an allowed value. Placement matches comparable briefs: before "What the source does not establish" or the equivalent. No section states `Strong`/`Moderate`/`Weak` or decides an E3 cap. The grep hits for "cap" and "Weak" were false positives ("caption", "escapes").

**Repository checks.**
- `python3 -m tools.repository_validator` passed ("Repository contract passed.").
- `python3 -m tools.evidence_state_check` passed ("Evidence-state integrity passed.").
- I did not run the unit tests, the RI verify or the Repository Gate. They are outside the requested commands.

**Originals.**

| Original | How I got it | Result |
| --- | --- | --- |
| Stray, arXiv 2509.20353v2 PDF | curl, pdftotext | Opened. |
| Chen, arXiv 2507.08149v2 PDF | curl, pdftotext | Opened. |
| Armesto, arXiv 2603.20028v1 PDF | curl, pdftotext | Opened. |
| GitClear PDF (publisher bucket URL in the brief) | curl, pdftotext | Opened. 34 pages. SHA-256 5c5291d9…992a5 matches the brief's pinned hash. |
| metr.org | curl once | HTTP 403 from the proxy. **Not opened.** I did not try to get around it. |
| github.blog | curl once | HTTP 403 from the proxy. **Not opened.** |

**claim_check (E7).** I ran `python3 -I tools/claim_check.py --sections "Source strength" <brief> --source <text>`.

| Brief | Source text SHA-256 | Quotes (found / not found) | Numbers (found / not found) |
| --- | --- | --- | --- |
| Stray | 8dbeba0c…0434b | 0 / 0 | 15 / 0 |
| Chen | d59f3511…420d0 | 0 / 0 | 17 / 0 |
| Armesto | 083a4799…c0442 | 3 / 0 | 12 / 1 |
| GitClear | 7913815c…8825b | 0 / 0 | 2 / 1 |

- The Armesto miss is "83%". It is the rounded +82.8% from Tables 6 to 8 (5,850 / 3,200), which the brief already derives.
- The GitClear miss is "27", the page range pp26–27.
- Run over the whole briefs, the tool reported misses only in pre-existing text outside the diff (Stray lines 90 and 118, Chen line 104, and Armesto and GitClear derived numbers). Nothing there was changed by this PR.
- METR and GitHub: **not checked**, because the originals were not opened.

## Table of the 6 briefs

Here M = Major concern, m = Minor concern, N = No concern. Marks are in the template order: Selection, Confounding, Measurement, Precision, Conflict of interest, Transparency.

| Source ID | Original opened by me | My design class | My marks | Majors: author / mine | Verdict |
| --- | --- | --- | --- | --- | --- |
| P-2026-03 METR design update | No (metr.org 403). Facts checked against the brief only. | randomised | M, m, M, m, m, N | 2 / 2 | Marks agree. Non-material findings 6 and 8. |
| P-2025-14 Stray et al. | Yes, v2 PDF | descriptive (case study) | M, M, m, m, N, m | 2 / 2 | Marks and facts confirmed. No finding. |
| P-2025-13 Chen et al. | Yes, v2 PDF | randomised | m, m, m, m, m, m | 0 / 0 | Marks agree. Non-material findings 4 and 5. |
| P-2026-09 Armesto and Kolb | Yes, v1 PDF | descriptive | M, M, M, M, m, m | 4 / 4 | Marks agree. Finding 3 (material, one unsupported assertion). |
| D-2025-11 GitHub post | No (github.blog 403) | grey or vendor literature, no stated method | authority m; method M; objectivity M; date m; own sources M | 3 / 3 | Marks agree. Non-material findings 7 and 8. |
| P-2025-04 GitClear | Yes, PDF with matching hash | grey or vendor literature with a stated method that includes a comparison | authority m; method m; objectivity **m**; date m; own sources m | 1 / **0** | **Material difference** (finding 1). |

**Count sensitivities.** Where my count rests on a reading flagged to the maintainer:
- Armesto becomes 5 if the maintainer counts "developed the platform" as "sells". The author flagged this in open point 3.
- GitClear stays 1 if the maintainer counts code analytics as "of the kind".
- My reading of the "Other items" bullet applies it only when the source states none of the listed things. The author applied it the same way, so Stray, Chen and Armesto are marked Minor for transparency where the code, tables or method are stated but the data availability is not.
- Under the stricter reading, any one of data, method or code unstated counts. Counts would then be Stray 3, Chen 1 and Armesto 5.
- That ambiguity also touches the Part A brief P-2023-01, whose Major for "availability not stated, method published" is not matched by Armesto's Minor on a similar pattern. I leave that to the other reviewer and the maintainer.

## Findings

### 1. GitClear (P-2025-04): objectivity item marked Major without recording the rubric's "of the kind" test (material; maintainer decision may be needed)

- **Location:** `evidence/primary/2025-gitclear-code-quality.md`, `## Source strength`, "Objectivity and conflict of interest" sub-bullet and the final bullet.
- **Problem:**
  - The rubric makes the item Major only where the vendor sells tools or a service "of the kind the study evaluates". The brief must record the product and the judgment.
  - The recorded judgment is "a vendor's own report that describes its own products (A3), whose code-quality findings could promote them". That is the older "result promotes" test, not the narrowed one.
  - I opened the PDF. A3, p. 27, "GitClear Solutions", shows that GitClear sells subscriptions to code analytics: a Tech Debt browser, a Code Line Provenance graph and a Pull Request Review tool.
  - The study's subject is the effect of AI code assistants on code quality. It evaluates no tool GitClear sells, and no AI coding assistant.
  - Applied as written, with the same standard I applied to Chen (All Hands AI) and Armesto (Taller), where "develops" without "sells" stays Minor, this item is `Minor concern`.
  - That makes the major count 0, not 1. The design class is unchanged. The author flagged the reading in open point 4 as "for the maintainer".
- **Exact fix, under the rubric as written.** Replace the sub-bullet and final bullet with:

```
  - Objectivity and conflict of interest: Minor concern. The author is CEO of
    Alloy.dev Research (PDF cover) and the report is published as GitClear
    research; Appendix A3 (p. 27) shows that GitClear sells subscriptions to code
    analytics and a Pull Request Review tool. The data are opted-in private
    corporations' and OSS repositories analysed with a proprietary
    classification. Funding is not stated: the PDF text has no funding, sponsor
    or conflict statement (text search of the 34-page PDF on 2026-12-17).
    Product: GitClear code analytics and Pull Request Review tool; judgment: a
    link is visible, but these are not tools of the kind the study evaluates (AI
    coding assistants), so the mark stays at `Minor concern`; whether code
    analytics count as "of the kind" is open for the maintainer.
```

and

```
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature
  with a stated method that includes a comparison; no major concerns.
```

- **If the maintainer instead decides that code analytics count as "of the kind":** keep Major, but rewrite the judgment to say "tools of the kind the study evaluates" and cite that decision. Either way the current judgment text needs to change.
- Also update implementation-record open point 4 and the table row (GitClear: conflict of interest `m`, major concerns `0`).

### 2. Armesto (P-2026-09): "records are not available" is not in the original (material, unsupported fact)

- **Location:** `evidence/primary/2026-armesto-orchestrated-delivery.md`, `## Source strength`, Transparency item.
- **Text:** "the underlying engineering records are not available and data availability is not stated (read in the original on 2026-12-17, v1 PDF, §3.2, §7 and Appendix A; …)".
- **Problem:** I opened the v1 PDF. §3.2 says the benchmark was "compiled retrospectively from engineering records and practitioner recall". §7 says the paper "reports all project-version tables available in the source material". Appendix A is the complete benchmark tables. Nowhere does the paper say the records are unavailable. The paper is silent on availability.
- **Exact fix.** Replace "the underlying engineering records are not available and data availability is not stated" with "the paper does not say whether the underlying engineering records can be inspected: data availability is not stated".
- The mark stays `Minor concern`. All 15 project-version cells are printed, so the data used in the analysis can be inspected.

### 3. Armesto (P-2026-09): Conflict of interest, open question confirmed (non-material, flag for the maintainer)

- I confirmed §7 verbatim: "Both authors hold executive roles at Taller Technologies, the company that developed Chiron."
- The paper never says Taller sells Chiron or a delivery service. It says "industrial platform … deployed in practice".
- No registered source says it either. I searched the repository for Taller and Chiron.
- Under the rubric as written, `Minor concern` is correct (a link is visible, but sale is not shown). The count stays 4.
- It becomes 5 only if the maintainer decides that "developed the tool studied" counts. The author flagged this in open point 3. No change is required.

### 4. Chen (P-2025-13): locator, company claim, and per-result marks (non-material)

- **a. Locator.**
  - Text: "the six tasks were chosen where OpenHands could not fully solve them alone (Research question, design and population; §5.3)".
  - The original says in §3.3 "select example questions that are not solved by existing agents". §5.3 only says tasks were pre-defined by the authors.
  - Fix: replace "(Research question, design and population; §5.3)" with "(Research question, design and population; §3.3)".
  - The "could not fully solve" wording is the brief's earlier paraphrase. The original says "existing agents", not OpenHands specifically.
- **b. Company claim (checklist item 5).**
  - Text: "list All Hands AI, which develops OpenHands, the agent studied".
  - The paper names All Hands AI once, in the affiliation line. It never says the company develops OpenHands. Reference [6] is cited with "et al." The claim rests only on the brief's earlier sentence (Repository interpretation) and the registry's "tool-developer affiliation".
  - Fix: replace "Three of four authors (Chen, Brennan, Neubig) list All Hands AI, which develops OpenHands, the agent studied (Limitations, conflicts and external validity; Repository interpretation)" with "Three of four authors (Chen, Brennan, Neubig) list All Hands AI as an affiliation (title page); the paper does not say what the company does, and the brief's statement that it develops OpenHands, the agent studied, is not in the paper (Limitations, conflicts and external validity; Repository interpretation)".
  - The mark stays Minor.
- **c. Several results.** Uncertainty reporting differs (standard errors for correctness and effort; p-values only for Table 2 and 3). The trigger is therefore met, and the item should give a mark per named result. Marks coincide, so the count is unchanged. Fix: end the Precision item with "Marks per result: correctness and effort, `Minor concern` (standard errors, wide); experience and future-use results, `Minor concern` (p-values only)." End the last bullet with "no major concerns for any named result."

### 5. Chen (P-2025-13): Selection mark, sensitivity (non-material, no change)

- The paper states who was recruited (20 students, via mailing lists) and says nothing about dropouts or how many completed.
- The section writes "Dropouts are not mentioned" and marks Minor. That follows my reading of the rubric's "Other items" bullet: Major only where the source states none of who was selected or who dropped out.
- Under the stricter reading, Selection would be `Major concern` and the count 1. See the sensitivity note above. If the maintainer adopts that reading, change this item.

### 6. METR (P-2026-03): original not opened, and the changelog claim for this brief (non-material)

- **Location:** `evidence/primary/2026-metr-productivity-design-update.md`, Conflict of interest item.
- **Problem:** The CHANGELOG says "For three of them the original could not be opened, and the items that needed it say so". Implementation-record open point 1 says similar. The METR section says nowhere that metr.org was not opened. The "not stated" for funding rests on the brief's earlier reading, and the item does not give the date or place of that reading. I also could not open metr.org, so I could not confirm that nothing is stated.
- **Exact fix.** Replace the Conflict of interest item with:

```
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: the article does not supply a separate funding declaration, as
  recorded in this brief from the full reading of 2026-10-20 (Limitations,
  conflicts and claims not established); the original was not reopened on
  2026-12-17 (metr.org refused). Same METR research team as P-2025-01; no
  vendor or sponsor link is recorded.
```

### 7. GitHub (D-2025-11): basis of the product claim, and an unopened original (non-material)

- **Location:** `evidence/documentary/2025-github-code-review-ownership.md`, "Objectivity and conflict of interest" sub-bullet.
- **Problem:**
  - "GitHub sells Copilot code review" rests only on this brief's own Limitations sentence. That sentence draws on the post's call to action, which I could not open.
  - Other briefs in the batch (P-2023-01 and P-2026-01, which the other reviewer covers) cite the D-2025-11 brief as their basis for "GitHub sells Copilot code review". That is circular.
  - A registered, independent source does say GitHub sells Copilot: the P-2024-07 brief, which records "developers outside the programme pay $10 a month after a free trial (§2.2)". It covers Copilot, not the code-review agent.
- **Exact fix.** After "Product: Copilot code review;" insert: "the P-2024-07 brief records that developers outside the programme pay $10 a month for Copilot after a free trial (§2.2), and the post itself was not opened on 2026-12-17 (github.blog refused);".
- **Wording on "Track record":** "Track record is not stated in the brief" should read "Track record is not stated in the post as recorded in this brief". I accept the Minor mark for the item, because authority is documented.
- My count of 3 stands. It would be 4 if "track record not stated" were read as Major.

### 8. GitClear (P-2025-04): who "the author leads" and the funding wording (non-material)

- **Location:** `evidence/primary/2025-gitclear-code-quality.md`, same sub-bullet as finding 1 (covered by its replacement text).
- **Problem:**
  - "The author leads a company selling the analytics/review products described in A3" is not shown by the PDF text alone. The PDF's cover names Harding as "Lead Researcher & CEO, Alloy.dev Research". The report is published as "GitClear AI Code Quality Research", and A3 says "GitClear customers … subscription".
  - "No separate study-funding declaration was identified" does not name where the reader looked.
  - I searched the PDF text for "funded", "sponsor", "conflict" and "bias". The only hits are Google being "well-funded" and one "bias" sentence about the clone-detection backfill.
- The replacement text in finding 1 fixes both.

### 9. Implementation record, CHANGELOG, memory (non-material)

- **Table rows for my six briefs.** Each row's marks and counts equal the section marks, apart from finding 1's GitClear difference. Each "original opened" cell matches what I could verify: arXiv for Stray, Chen and Armesto, "not needed" for D-2025-11 and P-2025-04, and metr.org refused.
- **Open points that name my briefs.**
  - Point 1 (originals not opened) is accurate for metr.org. See finding 6 for the claim that the items say so.
  - Point 3 is accurate for Chen and Armesto. Chen's affiliation fact is not in the paper (finding 4b).
  - Point 4 (GitClear) is accurate and is the open question of finding 1.
  - Points 5 and 6 are not about my briefs, except that point 6 flags Stray as descriptive. I agree.
- **CHANGELOG, newest entry.** "the items that needed it say so" is not true for P-2026-03 (finding 6). Everything else is accurate for my briefs. Fix either the METR section (finding 6) or the sentence. If finding 6's fix is applied, no wording change is needed.
- **memory.md, newest line.** "three originals not opened (nber.org, services.google.com, metr.org)" is accurate. I did not check "32 briefs still lack a checklist" or the P-2026-01 statement, which are outside my six.
- **Work record.** I did not assess the work record's synchronization surfaces beyond the validator passing. I did not review the `independent_review` value, as instructed.

## Per-brief confirmations (what I checked)

- **Stray** (original opened). Confirmed:
  - NAV IT; 100 volunteers in September 2023; 63 usernames shared; 39 developers (25 Copilot users and 14 non-users) after cleaning; 26,317 commits; 105 weeks.
  - Mann–Whitney tests with p < 0.00555; Spearman ρ ≈ 0.17 with p = 0.406; Bonferroni α = 0.0083.
  - Acknowledgments: "supported by the Research Council of Norway … TransformIT … Kairos", with NAV IT and participants thanked, and no conflict statement.
  - Appendix A: scripts on figshare.
  - No difference-in-differences or time-series model.
- **Chen** (original opened). Confirmed:
  - 20 students recruited by mailing lists; randomized order; 40 minutes per condition; footnote 1 on p. 9 (analysis scripts on GitHub).
  - Correctness 25% (SE 10%) vs 60% (SE 11%), p = 0.02.
  - Copilot-side model choice uncontrolled (§5.3); Figure 4 caption on correct solutions only.
  - No funding or conflict statement; acknowledgements thank participants and colleagues.
- **Armesto** (original opened). Confirmed:
  - §2.3 quote "chosen because they differ in scale, technology mix, and legacy burden", and the "do not constitute a representative sample" statement.
  - §3.1 "versions are not independent replications" and "rather than null-hypothesis significance tests".
  - §3.2 provenance; §7 conflict-of-interest sentence; no funding statement.
  - Tables 6 to 9 in Appendix A.
- **GitClear** (original opened). Confirmed:
  - Cover (Harding, CEO of Alloy.dev Research); A3 on p. 27; A2 data mix.
  - No funding or conflict statement in the PDF.
- **METR and GitHub.** Not opened. The new sections' facts agree with their briefs, and I could not check them against the originals. This stays **unresolved, not validated**.

## Outcome

**Corrections required**

Findings 1 and 2 are material. Findings 3 to 9 are non-material, but 4 to 8 carry exact fixes I ask for. Finding 1 depends on a maintainer reading of "of the kind", flagged by the author as open point 4. Whichever way it is decided, the recorded judgment must be rewritten.

Per `governance/independent-review.md`, a repeat review should check the corrections and what they touched.
