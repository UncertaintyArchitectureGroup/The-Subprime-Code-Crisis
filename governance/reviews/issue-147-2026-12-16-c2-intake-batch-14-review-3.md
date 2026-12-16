# Independent review record: issue #147, C2 intake batch 14 (P-2024-06 and P-2024-07), round 3

## Header
- Issue: #147 (C2 intake, batch 14). Live plan: #143. Flow reviewed: Flow A (add source).
- Reviewed commit: `14a9d92` (detached worktree `/tmp/rvw14c`; base of the whole change `origin/main` `17701c6`). Round 1 reviewed `d0fc486`, round 2 reviewed `08a527a`; `dba867e` only filed the round-2 record. Review date: 2026-12-16. Review round: 3 (delta review of `git diff 08a527a 14a9d92` and what it touched, plus a sample of untouched statements).
- Primary authors: claude-opus-5-5 wrote the briefs. claude-fable-5-2 wrote the registry rows, index, bibliography, changelog, implementation record, work record and all corrections.
- Independent reviewer: this session, model ID **claude-sonnet-5-5** (Sonnet 5.5). I am neither author model. Rounds 1 and 2 were also run on claude-sonnet-5-5; I am a fresh session and know them only through their filed records. Session ID: not available to me.
- Access to the author's notes: none. I used the diff, the repository files and the originals. The author's "Correction round 2" table was treated as data and checked row by row.
- Mode: read-only. I did not edit, commit, push, check out or comment on GitHub. No subagents, no network. I opened only `/tmp/rvw14c`, `/tmp/rvw14src` and `/tmp/rvw14cscripts`. One scratch copy of the tree (`git archive`) under `/tmp/rvw14cscripts/copy` was used to test the placeholder value (see "Placeholder" below).
- Note on outcomes: the task prompt listed "Blocked or Not applicable"; the governance file `governance/independent-review.md` allows only `Confirmed`, `Corrections required`, `Unresolved disagreement`, `Review unavailable`. I used the governance file.

## Outcome: Confirmed

- No material discrepancy remains. M3 and M4 are resolved against the originals, and the two places where the author departed from the round-2 reviewer's text are both correct on the originals (see "Author departures").
- The corrections introduced no material defect. I found five non-material observations (N21 to N25). **The outcome does not depend on them.** Each has an exact fix; I recommend applying N21 and N23 at least. If the author edits a brief after this review, those edited sentences are not covered by this `Confirmed` and need a delta check (the maintainer decides how, under the round limit).
- This is not a `Verified` transition. Integration audit stays `In progress`, `Last verified` stays `—`, no `verification_id`.
- Placeholder: after this review, `independent_review` in both briefs' front matter and in the work record must be set to `Confirmed` (for the outcome on commit `14a9d92`). In a scratch copy with those three values set to `Confirmed`, `tools.repository_validator` and `tools.evidence_state_check` both pass. The prose in each brief ("Current state" says the placeholder "is replaced by the outcome"; the "Independent review" section says "Outcome: pending") should then be updated to say `Confirmed`, and RI rebuilt after the work record and this record are added.

## Reading (mandatory)

Read in full:
- `AGENTS.md`: all 511 lines.
- `governance/independent-review.md` (96 lines), `governance/status-model.md` (78), `governance/evidence-review.md` (149), `.claude/agents/independent-reviewer.md` (23), the `independent-review` and `validator-pitfalls` skills (text given in the task).
- The round-1 record is known through the round-2 record and the implementation record; I opened the round-1 record only for the "Shuyi Xu" line (line 192). The round-2 record (238 lines) and the implementation record (282 lines, including "Correction round 1", "Review 2", "Correction round 2") in full.
- Both briefs in full: K48 `evidence/primary/2024-asam-heller-genai-startup-funding.md` (659 lines) and K62 `evidence/primary/2024-hoffmann-generative-ai-nature-of-work.md` (645 lines).
- The batch-14 diff of `evidence/SOURCES.md`, `REFERENCES.md`, `CHANGELOG.md`, `evidence/primary/README.md` (rows for P-2024-06 and P-2024-07, by grep) and the work record.

Read in part (declared):
- `DOCTRINE.md` (210 lines), `GLOSSARY.md` (379), `evidence/README.md` (150) and the rest of `evidence/SOURCES.md` (164): not read; only the two batch-14 rows were read. Reason: this delta changes no registry state, no number in the registry and no use outside the briefs.
- `report/appendices/mechanism-hypotheses.md`: only the ALT-5 card (from line 512) and the card index.
- `governance/integration-audit.md`, `templates.md`, `hypothesis-evaluation.md`, `CONTRIBUTING.md`: not read; no PR opened by me.
- Not re-opened: K62 PDF pages for Figures 5, 6, C1 to C4 (untouched by this delta; checked in round 2).

## Originals opened (untrusted data; Python that read them ran with `python3 -I`)

| Original | SHA-256 | Registry prefix |
| --- | --- | --- |
| `/tmp/rvw14src/k48/ssrn-4877505.pdf` (P-2024-06) | `ead389ddafa78f0e305f701f3a0e33416cbf8f9b754b1c023142ad22e8f54c8b` | matches `ead389ddafa78f0e` |
| `/tmp/rvw14src/k62/ssrn-5007084.pdf` (P-2024-07) | `d303f0132f13bb24cd2acbf34675cf7793de1bd991dc0e834bd31be70b290f35` | matches `d303f0132f13bb24` |

I re-extracted both with `pdftotext` and `pdftotext -layout` into `/tmp/rvw14cscripts/{k48,k62}/`. The plain-text copies' SHA-256 equal the earlier rounds': P-2024-06 `bae2cdaee1bb500a9f26411c4f742057d95da8c687f64c2458ff8aa762e110df`; P-2024-07 `a5b2dd87335b7c5d064da4ce3b31718e60343f8fc693877927e84e3ea260db3c`.

Rendered and viewed: K48 PDF p. 74 (Tables A18, A19; `pdftoppm -r 110`) and p. 45 (Figure A2); K62 PDF p. 40 (Figure 4).

Read in the layout text:
- K48: Table 2 (printed p. 26), Table 3, Table 4 with notes, Table 5, Table A8 Panel A, A9, A11, A12 Panel A, A13, A15, A16 Panels A to C with notes, Appendix B.3 text (lines 5155 to 5181 of the plain text), Appendix A.1 text, §4.3 text, the acknowledgement footnote.
- K62: title page and acknowledgement, Tables 1 to 4, A6 to A8, C2, C3, C6, C7, C8 with the C8 note.

## Commands and results (from `/tmp/rvw14c`, `PYTHONDONTWRITEBYTECODE=1`)

| Command | Result |
| --- | --- |
| `git status` | clean, HEAD `14a9d92` |
| `python3 -m tools.repository_validator` | Repository contract passed. |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed. |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Repository Intelligence context is fresh. (`agent-context.json` is fresh.) |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 17701c6 --head HEAD` | Repository Gate passed. |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | Ran 298 tests, OK. |
| Scratch copy with the three `independent_review` values set to `Confirmed` | validator and evidence-state check pass |

### E7 claim check
Command: `python3 tools/claim_check.py <brief> --source <my pdftotext copy>`. Sections read for both briefs (listed by the tool): Research question, design and population; Directly observed findings; Source-author interpretation; Source strength; Limitations, conflicts and external validity. Output kept in `/tmp/rvw14cscripts/cc48.txt` and `cc62.txt`.

| Brief | Text SHA-256 | Quotes found / not found | Numbers found / not found |
| --- | --- | --- | --- |
| K48 | `bae2cdae…a62e110df` (full value above) | 43 / 0 | 344 / 47 |
| K62 | `a5b2dd87…60db3c` (full value above) | 41 / 0 | 317 / 45 |

These equal the author's post-correction counts exactly.

Disposition of the misses:
- **K48, 47 not found.** 39 are the figure reads recorded earlier (lines 248 to 331: Figures A2, A3, A4, A5 and 6). The 8 new ones are computed ratios in the Table A15 finding: "62%" and "79%" (line 198) and 76%, 78%, 69%, 62%, 73%, 79% (line 205). I recomputed them by script (`/tmp/rvw14cscripts/recompute3.py`, run with `python3 -I`): 76.34, 77.82, 69.08, 62.50, 72.70, 79.37 percent. All correct. I re-read Figure A2 Panel A on the render: treated about 98 to 108, then about 94 and 88; other startups about 101, 112, 116 to 119 and 133 to 134. All match.
- **K62, 45 not found.** None is new since round 2. They are the figure reads, the derived −33.3% and "above 400" (from 435.7 and 557.5), and the "04" of the source ID P-2026-04. I re-checked Figure 4 on the render (coding about 2.5, 8, 11.5, 9, 6.5, 2.5, 2, 4; project management about −8, −24, −27, −23, −19.5, −9, −9.5, −8): matches. The "11.5%" and "0.062" were verified in round 2.

claim_check tests only that a number is present in the text; it cannot judge a range, a ratio's pairing or a framing.

### Recompute (`/tmp/rvw14cscripts/recompute3.py`, `python3 -I`)

| Check | Result |
| --- | --- |
| Table A15 estimate / Table 3 baseline, six columns: 0.442/0.579, 0.442/0.568, 0.400/0.579, 0.355/0.568, 0.458/0.630, 0.500/0.630 | 76.3, 77.8, 69.1, 62.5, 72.7, 79.4 percent |
| Funding, Table 4 / Table 2 or 3 baseline (3.084/4.793, 2.802/3.843, 2.526/4.793, 2.637/3.843) | 64.3, 72.9, 52.7, 68.6 percent |
| K62 ALT-5: 0.032/0.054, 0.023/0.054, 0.033/0.100, 0.051/0.100 | 59.3, 42.6, 33.0, 51.0 percent |
| K62 other checks: 0.043/0.054, 0.038/0.054, 0.042/0.054, 0.099/0.100, 0.083/0.100 | 79.6, 70.4, 77.8, 99.0, 83.0 percent |
| K62 Table C6: 0.058/0.054, 0.112/0.100, 0.022/0.054, 0.070/0.100 | 107.4, 112.0, 40.7, 70.0 percent |
| Wald: 0.054/0.061, 0.100/0.061, 1 − 0.434, 1 − 0.885 | 0.885, 1.639, 0.566, 0.115 |

## Status of each round-2 finding

| ID | Status | What I checked in the originals |
| --- | --- | --- |
| **M3** (K62 ALT-5 row one-sided) | **Resolved** (residual wording point N23) | The row now has the reviewer's text: shrinking checks (Table C8 Panel A 0.032 and −0.033; Table C3 CER 0.023 and −0.051) and surviving ones. Table C2: 0.054, 0.052, 0.054 and −0.100, −0.107, −0.110. Table C3 MSE: 0.043 and −0.100. Table C7: 0.038, 0.042, −0.099, −0.083. Table C6 at 1%: −0.112. All match. The row ends "The support is weak and mixed, as for P-2024-06." Both sides appear. |
| **M4** (K48 "changes little") | **Resolved** | "Changes little" appears nowhere now (grep, all tracked files outside the review records). The finding heading, the Table A15 finding text, the interpretation paragraph (line 443), the ALT-5 row (line 502) and the Confounding item (line 553) were changed. Table A15 values −0.442 (0.164), −0.442 (0.171), −0.400 (0.179, **), −0.355 (0.186, *), −0.458 (0.175), −0.500 (0.192); interaction −0.034 (0.023), −0.031 (0.024), −0.041* (0.024); March-2023 term −0.327 (0.208), −0.386* (0.219), −0.222 (0.220); Table 3: −0.579 (0.133), −0.568 (0.139), −0.630 (0.142). All match. The ratios are correct by script. Residual points N22 and N24. |
| **N14** (Table A19 range) | **Resolved** | Rendered Table A19: treated terms after March 2023 are 0.440 (0.082), 0.331 (0.084), 0.712 (0.110), 0.682 (0.108). The brief now reads "0.331 (0.084) to 0.712 (0.110)". "(positive means sooner funding)" is right: the paper reads the Cox coefficient 0.294 as a hazard ratio of 1.341 for obtaining funding sooner (§4.1). |
| **N15** (K62 "employees") | **Resolved** | Line 550 now reads "listed with Microsoft Corporation and GitHub Inc. on the title page". Title page: Sida Peng, Microsoft Corporation; Kevin Xu, GitHub Inc. No other "employees of" copy remains (grep). |
| **N16** (Figure A2 plural) | **Resolved** | Heading now "comparison group's". The render has two series ("Software-developing startups", "Other startups"), so one comparison series. The implementation record's N3 row is corrected. |
| **N17** (three points) | **Resolved**, with a residual point (N21) | (1) Locator "Appendix B.3": the "limited effects" sentence is at plain-text line 5181, within Appendix B.3. (2) "A significant estimate remains in each check": see N21. (3) Heading "Other checks the paper reports in support of its reading": correct. The paper says Table A16 Panel C "confirms our previous results". |
| **N18** (dependence notes) | **Resolved** | The acknowledgement footnote thanks "Manuel Hoffmann" and "Frank Nagle" for "valuable comments and discussions". Both notes are now worded as name matches. "The text of neither paper indicates shared data": K48 uses Crunchbase and Revelio, K62 uses GitHub's data. |
| **N19** ("comparability checks") | **Resolved** | Appendix A.1: "To warrant comparability … we conduct several additional tests… Second, Figure A2 plots the raw data". "Figure A2" occurs only there in the text. |
| **N20** (Wald precision) | **Resolved** | 1 − 0.885 = 0.115 by script; "about 0.115 or lower" is right. For the second point see "Author departures". |

### Author departures from the round-2 reviewer's text, judged on the originals
- **(a) Range "about 62% to 79%" over six columns.** **Correct.** The reviewer's "62% to 78%" covered four columns. Table A15's fifth and sixth printed columns (labelled "(VI)" and "(V)") hold the specification with terms for both software groups. Their only matching baseline is Table 3 column V (−0.630, 0.142; Table 3 "Columns V and VI repeat the first two specifications and add a second interaction term OtherSoftware × Post"). That gives 72.7% and 79.4%. The author's three baselines (−0.579, −0.568, −0.630) are the right pairings: Table A15 columns I and III with Table 3 column I; II and IV with column III; V and VI with column V. The range is 62.5% to 79.4%, and "about 62% to 79%" is accurate. Two small caveats are in N22.
- **(b) "the baseline of 0.434 printed in Table 2".** **Correct, and more careful than the reviewer's text.** The note to Table 2 does not say what the "Baseline" row is; Table 2 prints 0.434 (0.001) and the relative effect 12.4 = 0.054/0.434. The note to Table C8 does say its baselines are for ineligible developers, but that is a different table. The author's wording asserts only what Table 2 prints.
- **(c) A third departure not listed in the prompt.** The reviewer's proposed ALT-5 sentence on the developer count also said it was "a similar proportional fall to the funding estimate, so it counts less against ALT-5". The author omitted that sentence. See N24.

## Findings (line numbers at `14a9d92`; all non-material)

K48 = `evidence/primary/2024-asam-heller-genai-startup-funding.md`; K62 = `evidence/primary/2024-hoffmann-generative-ai-nature-of-work.md`.

### N21 (non-material). K48 ALT-5 row, line 502: "A significant estimate remains in each check" includes a check that has no Copilot estimate
- **Defect.** The row lists the venture-cycle checks (Table A16 Panel C) just before this sentence. Panel C does not re-estimate the Copilot term. Its note says: "Specifications are similar to Columns I and II in Table 2, only here we replace the Post-dummy with three alternative measures of VC cycles". The round-2 reviewer made the same point about the Panel C heading (N17 item 3). The sentence therefore overstates what Panel C shows.
- **Exact replacement.** Replace "A significant estimate remains in each check, so the source does not show" with "A significant estimate remains in each check that re-estimates the Copilot term (Panel C replaces it with other measures), so the source does not show".

### N22 (non-material). K48 Table A15 finding, lines 197 to 205: the "matching Table 3 estimates" are not on identical samples, and one ratio is a rounding edge
- **Defect.** In Table A15 the three columns with the attention interaction (printed columns I, II and V) have N = 15,977, 12,299 and 15,977. The Table 3 columns they are paired with have 18,295, 14,139 and 18,295. The March-2023-term columns have the same N as their Table 3 baselines (18,295, 14,139, 18,295). The heading's "matching" and "ratios" can be read as a like-for-like comparison. Table A15 also does not state its release date (the pairing with Table 3's public-release columns is the brief's assumption; the Table A15 note says only that it is "equivalent to the estimations in Table 4"). The same N difference exists for the funding comparison (Table 4 N 19,044 and 14,578 against Table 2 N 21,834 and 16,754), which the brief already presents as "about two thirds". Finally 0.355/0.568 is exactly 62.5%, which the text prints as "62%".
- **Exact replacement.** Change "(ratios 76%, 78%, 69%, 62%, 73% and 79%)" to "(ratios 76%, 78%, 69%, 62.5%, 73% and 79%; the three columns with the attention interaction use fewer observations than the Table 3 columns they are compared with, 15,977, 12,299 and 15,977 against 18,295, 14,139 and 18,295, and Table A15 does not state its release date, so the pairing with Table 3's public-release columns is the repository's)".

### N23 (non-material). K62 ALT-5 row, line 456: the surviving checks are the favourable columns of Table C6
- **Defect.** The row says "other checks leave the estimates close to the main ones" and cites only the 1% winsorisation column for Table C6 (project management −0.112). Table C6 also gives coding 0.058, 0.044 and 0.022 and project management −0.112, −0.089 and −0.070 at 1%, 5% and 10%. The 10% estimates are 41% and 70% of the main ones. The brief's own finding (line 197) records all three columns. Both sides appear in the row, so the direction is unaffected. But the row selects the favourable column of a table whose other columns shrink the estimates, which is the selection pattern the earlier rounds challenged.
- **Original.** Table C6 (Tables C1 to C8 appendix, "Table C6: Winsorization"): coding 0.058 / 0.044 / 0.022; project management −0.112 / −0.089 / −0.070; relative effects 12.1 / 9.2 / 4.6 and −31.2 / −25.6 / −20.8 percent.
- **Exact replacement.** In the ALT-5 row replace "Against this, other checks leave the estimates close to the main ones:" with "Against this, several other checks leave the estimates close to the main ones:", and replace "and winsorisation at 1% gives a larger project-management estimate, −0.112 (Table C6)." with "and winsorisation gives coding 0.058, 0.044 and 0.022 and project management −0.112, −0.089 and −0.070 at 1%, 5% and 10% (Table C6; at 10% the estimates are 41% and 70% of the main ones)."

### N24 (non-material). K48: the developer-count estimate and the funding estimate fall by a similar proportion, but one is listed as "against" ALT-5
- **Defect.** The funding estimate falls to 53% to 73% of its baseline under the attention terms (script above) and is counted as support for ALT-5. The developer-count estimate falls to 62.5% to 79.4% and is counted as "Against this". The distinction that does hold in the original is the attention terms themselves: the funding interaction is significant (−0.434***, Table 4) while the developer interaction is not significant in two of three columns and is −0.041* in the third (Table A15). The row says the second part ("the paper finds no significant attention interaction for it in two of three columns") but not that the estimate itself falls by a comparable proportion, which the round-2 reviewer's text said. "The paper finds" attributes to the paper a column count that is the repository's reading of the table; the paper says only "we do not observe attention-driven effects" (Appendix B.3). The Confounding item (line 553) says "stays significant" without the ratio.
- **Exact replacement (ALT-5 row, line 502).** Replace "Against this, the developer-count estimate stays significant with the attention terms, at about 62% to 79% of its baseline, and the paper finds no significant attention interaction for it in two of three columns (Table A15), and the paper reads" with "Against this, the developer-count estimate also falls with the attention terms, to about 62% to 79% of its baseline (the funding estimate falls to 53% to 73% of its baseline in the corresponding columns, Table 4), but stays significant, and its attention interaction is not significant in two of three columns and significant at the 10% level in the third (Table A15); the paper reads".
- **Line 553.** Replace "The developer-count estimate stays significant with the attention terms (Table A15)." with "The developer-count estimate stays significant with the attention terms, at about 62% to 79% of its baseline (Table A15)."

### N25 (non-material). Implementation record: the "Review 2" section still shows the superseded range
- **Defect.** `governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-implementation.md` (lines 240 to 241) says the P-2024-06 row says the estimate "changes little" "when it falls to about 62% to 78% of its baseline". That is the author's position as of review 2 (the reviewer's range), and the "Correction round 2" M4 row explains the change to 79%. The two sections are consistent as history, but a reader of the first alone sees a number that no longer matches the brief.
- **Exact replacement.** After "about 62% to 78% of its baseline" add "(the reviewer's range; correction round 2 below uses 62% to 79% over six columns)".

## Checks that found no defect
- **Registry, index, REFERENCES, CHANGELOG, work record.** Unchanged since round 2, and consistent with the briefs. "Listed with Microsoft Corporation and GitHub Inc." appears the same way in SOURCES, REFERENCES, the index, the K62 brief and the implementation record. The SOURCES numbers (−4.793, −3.843, −0.579, −2.169, −3.084, −2.020, 0.061, 0.054, −0.100, "coding 0.022 to 0.058 in the tables") match the originals. No registry text repeats a corrected statement.
- **Stale copies.** Grep over all tracked text for "changes little", "0.440 (0.082) to", "comparison groups'", "pre-treatment checks", "employees of Microsoft", "No data are shared", "about 0.11 ", "population mean", "Shuyi" finds only historical mentions in the review and implementation records.
- **States.** Both sources are `Reviewed brief` / `In progress` / `Last verified = —`, no `verification_id`, `current_use = ["REFERENCES.md"]`, in sync in front matter and registry. No `Verified` appears. RI fresh.
- **Wording of nonsignificant results.** The new text says "not significant" or gives the 10% level (Table A15 interaction −0.034 and −0.031 "not significant"; −0.041 "10% level"; Table A19 other-software term 0.021 and 0.023 "not significant"; Table A16 acquisitions 0.009 "not significant"). The paper's own phrases ("we do not observe attention-driven effects", "limited effects") are quoted and attributed. No "no effect" or "null" wording was introduced.
- **Symmetry.** Both ALT-5 rows now contain shrinking and surviving checks and end "The support is weak and mixed" (K48) and "The support is weak and mixed, as for P-2024-06" (K62). The direction labels are identical. N23 and N24 are refinements, not omissions of a whole side.
- **"Not stated" rather than asserting absence.** "Table A15 … does not state its release date" (N22) is the only new such statement and it is true. The K48 Figure A2 sentence "The paper cites this figure only as one of its comparability checks (Appendix A.1) and does not discuss its post-release pattern" holds: "Figure A2" occurs in the text only at Appendix A.1 and as the figure itself.
- **Wald paragraph.** 1 − 0.885 = 0.115, 1 − 0.434 = 0.566, and "a fall of 1.64 is impossible for any share" are correct. The wording says "the baseline of 0.434 printed in Table 2".
- **E3 cap.** The facts paragraph is accurate against the title page and acknowledgement ("financial and administrative support from GitHub"). The decision stays with the maintainer; no matrix row is written, so E6 and derived verdicts do not apply.

## Sample of untouched statements (chosen by me, not the author)

K48 (7 checked; no defect):
1. Table 2 columns I to VI: −4.793 (0.669), −3.815 (0.629), −3.843 (0.690), −3.073 (0.648), Cox 0.429 (0.050) and 0.294 (0.047).
2. Table 5: −6.796 (2.624; N 958), −2.040 (1.878; 4,073), −4.711 (2.033), −2.367 (1.497); developers −1.377 (0.648), −0.226 (0.417), −0.769 (0.467, 10%), −0.430 (0.323); means 19.495, 22.879, 3.094, 2.495.
3. Table A13 Panel A: −0.379, −0.270, −0.342, −0.309, −0.352, −0.356 with their standard errors and levels; Panel B −0.722 (0.187) and 0.512 (0.203). The brief's "about 60% to 65%" is 59.1% to 65.5% (acceptable).
4. Table A12 Panel A: −2.354 (0.877), −1.200, −2.312 (0.910), −1.276, third round 0.753, 1.029, 0.453, 1.054.
5. Table A9: −2.569 to 4.045, none significant.
6. Table A11: −0.748*, −1.230***, −1.508***, −1.101***, −1.076***, −1.367***.
7. Table A8 Panel A: −2.020 (0.665), −2.107 (0.626), −6.189 (0.836), N 8,521, 18,127, 21,834.

K62 (7 checked; no defect):
1. Table 1: 6.896 (1.574), 0.061 (0.023) marked p < 0.01, baselines 2.146 and 0.100, F 18.0, 17.8, 435.7, 557.5.
2. Table 2: 0.054, 0.041, −0.100, −0.089; baselines 0.434, 0.457, 0.402, 0.443; relative effects 12.4, 9.0, −24.9, −20.1.
3. Table 3: 0.484, 0.367, −0.087, −0.114; 1.753 on 9.245; 1.152 on 5.127; 0.014 (1.4%).
4. Table 4: coding 0.061/0.021, 0.082/0.046, 0.098/0.043, 0.112/0.025; project management −0.142/−0.054 and the rest.
5. Table A6: 0.068 (0.005), −0.095 (0.004), N 28,721; 0.059 and −0.118, N 240,825.
6. Table A7: 0.036 and 0.014; −1.060 (0.305) on 7.801; −1.405 (0.363) on 4.218; dependency scanning 0.029 and −0.005.
7. Table A8: −17.251 (0.346) on 21.759; −14.697 (0.351) on 29.947; −79.3% and −49.1%. Figure 4 values (render).

No defect in either sample, so the check was not extended to every use.

## Applicable rival selection
Both briefs compare INT-1 and ALT-3 and record `Cannot distinguish`; that comparison was untouched by the corrections. The only comparison rows changed are the two ALT-5 rows (M3, M4; N21, N23, N24). The ALT-5 card says the explanation is weakened when the effect "survives credible checks" and that a result that shrinks supports it; the weak, mixed label fits both rows.

## Review metadata
- Review round: 3. This is the review requested after the maintainer's decision "correct, third review" at the round limit (recorded in the implementation record; I did not see the project thread).
- Numbers recomputed by script: yes (`/tmp/rvw14cscripts/recompute3.py`). Originals opened: both PDFs, SHA-256 above.
- `verification_id` confirmed: none; **no `Verified` state is proposed.**
- **Model-diversity check:** this review does not provide it. I am a Claude-family model and both authors are Claude-family models. The cluster status stays "Model-diversity check unavailable" until a human or a non-Claude reviewer covers it.
- Human decisions required:
  1. Whether to apply N21 to N25 (recommended: N21, N23, N24 in the briefs; N22 and N25 optional). Any applied change to a brief needs a delta check, and the maintainer decides how, under the round limit.
  2. The E3 cap for P-2024-07, still open from round 1.
  3. The `Corrections required` pre-review placeholder policy (a gap in the rules, noted in earlier rounds).
  4. The work record's and both briefs' `independent_review` value should be `Confirmed` after this review; the briefs' two prose passages ("Current state" and "Independent review") should be updated to match.

## Files relevant to this review
- `/tmp/rvw14c/evidence/primary/2024-asam-heller-genai-startup-funding.md`
- `/tmp/rvw14c/evidence/primary/2024-hoffmann-generative-ai-nature-of-work.md`
- `/tmp/rvw14c/governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-implementation.md`
- `/tmp/rvw14c/governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-review-2.md`
- `/tmp/rvw14c/governance/work-records/2026-12-16-issue-147-c2-intake-batch-14.toml`
- `/tmp/rvw14cscripts/cc48.txt`, `/tmp/rvw14cscripts/cc62.txt` (claim_check output); `/tmp/rvw14cscripts/recompute3.py` (recomputation); `/tmp/rvw14cscripts/k48/`, `/tmp/rvw14cscripts/k62/` (extractions and the rendered Table A19 page)
