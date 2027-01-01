# Issue #236, TST-2 labelled again and the results that 44 briefs had left out: independent review 1, part B

- Reviewer: independent-reviewer role, model `claude-sonnet-5-6`, a Claude-family model. I wrote none of the change and had no access to the author's notes.
- Author of the change and its records: `claude-opus-5-6`. Look sessions, labeller A and rater A: `claude-sonnet-5-6` (my model, other sessions). Labeller B and rater B: `claude-opus-5-6`. Rater C: `claude-haiku-5-5`. Older TST-2 rows: `claude-opus-5-5`. The records bear these statements out.
- Finished: 2027-01-01, about 14:20 UTC.
- Reviewed head `28a896405882f1c699a4571d4faf7080fec2e2a6`, base `eba12c54e55d273be0a87f103d97babf83ea6ca3`.

## Start-of-work declaration

Role: independent reviewer, read-only. Issue #236, step 6; live plan #143. Flow under review: D (briefs and readings), inside the re-labelling of TST-2 (part A is another session's). Scope: the briefs of 44 sources, `evidence/SOURCES.md`, the two look records and the 2027-01-01 implementation record. Read: `AGENTS.md` in full, the role file, the skill `independent-review`, `governance/independent-review.md`, `governance/status-model.md`, the sections *Consistent and Not informative* and *What a brief leaves out* of `governance/hypothesis-evaluation.md`, the three implementation records, the independent review record template.

## Commands and results

| Command or script (in `/tmp/rv259-1b-scratch`) | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed.", exit 0 |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed.", exit 0 |
| `readings.py` (33 old/new pairs of the two comments) | every old text once at base and absent at head; every new text once at head and absent at base |
| `sample.py`, `chk.py` | sample of 109 added rows, see 2 |
| `count.py`, `c3.py`, `cnt.py`, `h.py`, `w.py` | counts, see 5 |
| `st.py` | states, see 6 |
| `rep.py`, `n19.py` | record sentences, see 5 |
| `gh api .../issues/comments/<id>` | the five approval comments, read only |
| `git status` after the tools | clean |

## What was checked and found

**1. Fourteen readings.** The approved words stand in every named place, including `SOURCES.md`, and the old words stood at base. I checked each against the original at the pages named, rendering figures and tables where they decide: readings 1 to 14 are true. Two sentences elsewhere in the same briefs still say what a reading corrects (M1, M2).

**2. Added results.** The sample was drawn before I read any look report: `random.Random(259)`; 6 rows from each of P-2026-04, -12, -16, -31, P-2025-10, P-2026-01; 3 rows from each of 20 other sources drawn at random; and every row matching a "read off / by eye" pattern, or citing a figure, in P-2026-12, -04, -41 and P-2025-03. 109 rows, 26 sources: P-2026-04 9, -12 12, -16 6, -31 6, P-2025-10 6, P-2026-01 6, P-2025-03 5, P-2026-41 5, and 3 each from P-2024-03, P-2026-40, -32, -36, -09, -22, -20, P-2023-04, P-2026-10, P-2025-18, P-2026-34, -42, P-2025-11, P-2026-13, P-2025-15, P-2025-02, P-2026-15, -38. Numbers were checked on the text layers, figures and tables on rendered pages, and the code rows of P-2026-12 against the R files. **3 rows defective**: P-2026-31 1 of 6 (M3), P-2026-12 1 of 12 (N1), P-2026-34 1 of 3 (N2). The other 106 rows showed no defect in number, unit, sign, significance, comparison, quotation or locator.

**3. Both directions.** P-2026-16, -31, -04, -12, -11, -08, -33, -34, -32, -38 and P-2025-03: a screen for numbers in the results sections that the brief lacks, and reading by topic. I found nothing material left out and no one-sided addition.

**4. Corrected passages.** P-2023-04, P-2025-03, -15, -17, P-2026-05, -07, -08, -11, -12, -14, -16, -19, -22, -31, -34, -42: the old text was wrong or out of date and the new text agrees with the original. Exceptions: the sentence on Figure 5a of P-2026-31 (M3) and the imprecision in P-2026-19 (N3). The SHA-256 of P-2026-16 matches, and the link annotation of P-2026-34 exists (`pdfinfo -url`).

**5. Counts and record sentences.** First look: 38 sources, 303 rows, 63 passages in 25 sources. Second look: 23 sources, 122 rows, 13 passages in 9. Union 44 sources; 425 rows. Rows of each source match both tables, except that P-2026-07 and P-2026-12 each carry one more row, added after the labelling (427 rows in the briefs; N4). Passage counts per source were checked by diff of commits `7a200a7` and `eceda21`: they match for the second look (apart from the dated header) and for the first look wherever reflow does not split or merge blocks (P-2026-16: my diff merges adjacent passages, so its 11 is not separately confirmed). "Nineteen of the 38" and the six sources newly reset are right. A text comparison found the added rows to be the reports' words apart from small rewordings and the documented changes. The approvals cited were given: 8264158278, 8264320803 and 8282642703 say what the records say.

**6. States.** All 44 front matters and registry rows read `Reviewed brief`, `Needs re-verification`, `Last verified` —, no `verification_id`; all 44 were `Verified` at base; nothing is newly `Verified`. I found no place in `README.md`, `report/` or `protocols/` that a corrected passage now makes false (limit below).

**7. Tools.** Both pass.

## Material findings

**M1. The P-2026-31 brief still says that maintainers chose the tool.** Reading 2, approved, says that the paper does not use who asked for it and that adoption is to be stated as "not assigned". File `evidence/primary/2026-ai-reviewer-maintenance-burden.md`.

- Line 597, present: `maintainers who chose to use Copilot Reviewer from March 2025; a follow-up of`
  Replace with: `maintainers counted as treated once Copilot Reviewer appeared in their review process, from March 2025; a follow-up of`
- Line 468, present: `  Adoption is chosen; the staggered design with not-yet-treated controls and`
  Replace with: `  Adoption is not assigned; the staggered design with not-yet-treated controls and`

These words go slightly beyond the approved old/new pairs. The author decides whether to show them to the maintainer with the correction. No other place (`SOURCES.md`, cards, matrices) was found to carry them.

**M2. A heading of the P-2026-38 brief still ranks D4 by loss.** Reading 3 says that by task the paper prints a loss and a gain for D4 only. File `evidence/primary/2026-martin-lopez-more-code-less-understanding.md`, line 212.

- Present: `- **MSc students and task D4: the largest loss.** Locator: §III-B, page 10.`
- Replace with: `- **MSc students and task D4: a wider gap on D4 alone.** Locator: §III-B, page 10.`

**M3. P-2026-31, Figure 5a: a month whose bar excludes zero is left out of the statement of which months do.** Page 16, rendered: month 11 of the human series is about −0.40, bar about −0.64 to −0.15, wholly below zero; month 10 reaches about zero. The brief says which months exclude zero and names only 0 to 4, so the fall below the control group, which the paper states, is lost. Same file.

- Table row, line 263, present: `Human series: the bars for months 0 to 4 exclude zero (about +0.32, +0.18, +0.10, +0.11, +0.11); months 5 to 9 include zero.`
  Replace with: `Human series: the bars for months 0 to 4 exclude zero above it (about +0.32, +0.18, +0.10, +0.11, +0.11) and the bar for month 11 excludes it below (about −0.40); months 5 to 10 include or reach zero.`
- Corrected passage, lines 201–202, present: `In Figure 5a the bars of months 0 to 4 exclude` / `zero.`
  Replace with: `In Figure 5a the bars of months 0 to 4 exclude zero above it and the bar of month 11 excludes it below.`

## Non-material findings

**N1.** `evidence/primary/2026-he-enterprise-2x-mandate.md` line 768. Present: `The "82% of PRs received an automated review" figure is computed the same way (`auto_rev = any(!human)`).` In the code `human = !is_automated` there, so templated events are not counted, unlike the series described before it. Replace with: `The "82% of PRs received an automated review" figure also has no filter for AI reviewers, but counts events of automated accounts only, not templated ones (`auto_rev = any(!human)`, where `human = !is_automated`).`

**N2.** `evidence/primary/2026-fang-conversation-to-contribution.md` line 333. Present: `5.5 to 6 (+7, +8)`. Month +7 reads about 5.2. Replace with: `5 to 6 (+7, +8)`.

**N3.** `evidence/primary/2026-onagh-specification-explicitness.md` lines 88–89. Present: `as printed (Figure 4) it has no field for acceptance criteria` / `or for assumptions`. The G3 "Inputs" field asks for assumptions, as the table row at line 151 says. Replace with: `as printed (Figure 4) it has no field for acceptance criteria and no separate field for assumptions (the "Inputs" field asks for them)`.

**N4.** `governance/reviews/issue-236-2027-01-01-tst2-labelling-implementation.md`, under *What changed*: add `The briefs of P-2026-07 and P-2026-12 each gained one further row after the labelling of TST-2 (commit a9cdec5), so the tables hold 427 rows, 425 from the two looks.` The labelling record already says that the rows were added; the numbers 303 and 122 are right for the looks.

**N5.** `evidence/primary/2025-dora-ai-assisted-development.md` lines 300, 367 and 401 and the `SOURCES.md` row say "pp. 1–51 read", while the brief now reports pp. 51–64 from the second session (lines 146–149 say so). Add to each: `; on 2026-12-31 a second session read all 142 pages for the second part of REV-1 only`.

**N6.** P-2026-31 brief line 502, `with self-selected adoption`: may be aligned with M1 as `with adoption that was not assigned`.

## Matters for the maintainer (not defects of this change)

- The approved words of reading 2, "the review process of their pull requests", can be read as the pull requests a maintainer writes. The measures count pull requests that the maintainer reviews. The paper's phrase is "a maintainer's PR review process".
- As comment 8264812692 says and leaves to the cards: the Design node cites the lasting rise of complexity of P-2025-12 without the third method; the Code and Test nodes give the issue load of V1 and V2 of P-2026-09 without the exception; the Code node calls the capabilities chapter of P-2025-10 unread.

## Limits

- I am a Claude-family model, and the same model as the look sessions, labeller A and rater A. Errors that the model shares may pass both.
- 109 of 427 added rows were checked. The other 318 were not opened against the originals.
- The screen in check 3 finds missing numbers, not missing qualitative results.
- Check 4 covers 16 sources, not every corrected passage.
- The search for outside reliance used the links of corrected sources and targeted phrases; not every sentence of `README.md`, `report/` and `protocols/` was compared with every corrected passage.
- I did not review labels, strengths, texts or records of TST-2 (part A), and did not open any other issue, comment or web page.

## Independent review record

- Primary agent or reviewer: `claude-opus-5-6`
- Independent reviewer: independent-reviewer role, this session
- Reviewer model ID and session: `claude-sonnet-5-6`, review 1, part B
- Access to the author's notes or session: None
- Flow reviewed: D (briefs and readings) within #236 step 6
- Materials independently checked: see checks 1 to 7
- Originals opened by the reviewer (exact version and location; unopened originals): the versions in `/mnt/project-files/source-originals/` for the sources named in checks 1, 2 and 4; the read-only clones for P-2026-12 and P-2026-14; originals of the other sources in scope were not opened; D-2025-11 not in scope
- Numbers recomputed (script or method; where not possible, why): counts by script; numbers of sampled rows against text layers and rendered pages; figure values by eye
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not in part B, except that P-2026-31's rival notes were read for M1
- Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location: all fourteen readings and all states in full; added rows and corrected passages sampled
- Review round (1, 2, or maintainer decision after two): 1
- verification_id confirmed by this review, when it confirms a Verified state: none
- Model-diversity check for the cluster, when applicable: not performed in part B
- Outcome: Corrections required
- Discrepancies found: M1 to M3, N1 to N6
- Corrections completed: none (read-only)
- Human decision required: no for M2, M3 and the non-material points; for M1 the author judges whether the added words need approval
- Review date: 2027-01-01

## Outcome

**Corrections required**
