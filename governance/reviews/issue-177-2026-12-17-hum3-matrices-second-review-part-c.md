# Issue #177 (HUM-3 matrices): second independent review, part C

- Reviewer model ID: claude-sonnet-5-5. The author is claude-fable-5-2, so I am not the author. I am the same model as strength rater A and as the first-round part C reviewer, in a different session with no memory of either. I disclose this because my E6 value agrees with theirs. The model-diversity check (a human or a non-Claude model) is still not provided.
- Date: 2026-12-17
- Reviewed head: ab8ba54 (round 1 was 540cd22). Base: main 95895fb. Worktree: /tmp/rvh3b, read-only.
- Part C: remedy matrix rows P-2026-13, P-2024-03, P-2026-08, P-2026-17 and P-2026-07, the remedy assessment line and verdict, the remedy *Remedy* paragraph and method fields, and the remedy rows of the summary of findings and gap map. The P-2026-12 remedy row belongs to part A.

## Outcome: Confirmed

I found no material finding. Four non-material findings are listed below, and none changes a row, a strength or a verdict. The remedy verdict `Open` re-derives. All five strengths re-derive as `Weak`. For P-2026-13 I choose `Weak` (see *E6 resolution*).

## What I read

Read in full, from disk, first line to last:
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `.claude/skills/validator-pitfalls/SKILL.md`
- `AGENTS.md` (511 lines), `DOCTRINE.md` and `GLOSSARY.md`
- `evidence/README.md`
- `evidence/SOURCES.md` (165 lines, both pages)
- `governance/independent-review.md`
- `governance/hypothesis-evaluation.md` lines 255–694. That covers *Hypothesis verdict vocabulary*, *Direction and certainty*, *Evidence matrix*, *Source strength rubric*, *Derived verdicts* and *Mechanism, test type and system links*. I did not read lines 1–254 (thesis, comparison method, node inventory, harms and remedies); they are outside the mandatory list.
- `research/hypotheses/HUM-3/card.md` (322 lines), the three `matrix-*.md` files and `state.toml`
- The five briefs of my part, each in full: P-2026-13 (260 lines), P-2024-03 (208), P-2026-08 (236), P-2026-17 (266), P-2026-07 (242)
- The pre-registration record, the strength-rating record (both rater tables, reading statements, agreement and disagreement sections), the implementation record and the round-1 part C report, all in full
- The diffs 540cd22..ab8ba54 for the card, remedy matrix, register skeleton, CHANGELOG, memory, work record, pre-registration, rating record and implementation record

Read in part:
- The brief of P-2026-12 (part A's source): only the passages on automated review, 89%→68% and the reviewer pool, by grep.
- The "Hypothesis cards this source bears on" tables of P-2026-09, P-2026-18, P-2026-19, P-2026-29 and D-2025-11 (to check for omitted rows).
- The round-1 part A and part B reports (only the lines referenced in the implementation record).

Originals I opened:
- P-2026-17: `/tmp/src/2608.21298/flow.txt` (SHA-256 17902b374c34d465362b40fca56429a473149eb755e6e156ac2394a1e8c899a8)
- P-2026-13 (arXiv 2607.08885v1), P-2024-03 (2412.18531v2), P-2026-08 (2602.11925v1) and P-2026-07 (2601.18844v1): I downloaded the arXiv PDFs into `/tmp/rv2c_src/` and converted them with `pdftotext`, in raw and `-layout` modes.
- I read the passages that bear on the card text. These were Kaufman's comment condition, response time, design and stimulus construction. They were also Broccia's design, documents and RQ1, Du's Tables 2–4 and effectiveness discussion, Crupi's Table 3 text and Cihan's abstract.

## Commands and results

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the appendix matches `research/hypotheses/`.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests OK.
- RI `verify`: fresh.
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 95895fb --head HEAD`: passed.
- E7, `python3 tools/claim_check.py <brief> --source <text>`:

| Brief | Text (SHA-256) | Quotes | Numbers |
| --- | --- | --- | --- |
| P-2026-17 | provided flow.txt (17902b37…c899a8) | 11 found, 0 not found | 33 found, 0 not found |
| P-2026-13 | raw pdftotext (340b6eaa…5036f) | 14 found, 1 not found | 44 found, 3 not found |
| P-2024-03 | raw pdftotext (d9820253…a619) | 3 found, 3 not found | 25 found, 0 not found |
| P-2026-08 | raw pdftotext (cbf7209b…b16b) | 7 found, 0 not found | 46 found, 2 not found |
| P-2026-07 | raw pdftotext (34345d80…c6c535) | 7 found, 0 not found | 59 found, 0 not found |

  - P-2026-13: the quote miss is the hyphenation "GPT-4" against the original's "GPT4". The number misses are 4.0, 123 and 97. The original prints 123.0 s and 97.1 s, and its confidence range is 3.98–4.14. None of these enters the card text.
  - P-2024-03: the three quote misses are the brief's paraphrases of the abstract. The original reads "73.8% of automated code review comments were labeled as resolved" and "five hours 52 minutes to eight hours 20 minutes". The figures are correct. This is round-1 F5 and is outside this change.
  - P-2026-08: the two number misses are derived counts. I recomputed 292−23 = 269, 269−115−68 = 86 and 115/269 = 42.8%. The original prints "115 (43%)".
- Recomputed by script: 45/447 = 10.1%, 103/447 = 23.0%, and Cihan's closure time (8 h 20 min against 5 h 52 min) is +42.0%.

## Status of the round-1 findings of part C

- **F1 (material), card and pre-registration misstate which criteria were fixed before the results: resolved.**
  - The card sentence "neighbours in the pre-registered scope" is gone. In its place the card gives the substantive reason: Crupi has no receiver and no time, and Broccia inspects documents not produced by AI with overlapping intervals. It then discloses that the neighbour list was written after the results were known.
  - The pre-registration record drops "add no condition that the card does not state". Its *Post hoc changes* section now says the lists are post hoc. The premise matrix carries that under `post hoc`.
  - One stale surface remains (finding 1 below), and it is non-material.
- **F2 (non-material), rating record *Limits*: resolved.** The line about the author-written neighbour lists was added.
- **F3 (non-material), Crupi, Du and Broccia sentences: resolved.** Each added sentence is checked below.
- **F4 (non-material), P-2026-18 and P-2026-09: resolved** by listing them under "Named by the first review and not entered".
- **F5 (non-material, outside the change), P-2024-03 paraphrased "verbatim" quotes: correctly left for the brief's next change.** I re-ran E7: 3 of 6 quotes are still not found, as stated above.

## Added sentences checked against briefs and originals

- Du: "the authors' own technique; the other hybrid removed 84–96%".
  - Original Table 2: LLM4PFA FPR_R 0.98, 0.94, 0.98, 0.95 and recall 0.75, 0.88, 0.79, 0.86. LLM4SA FPR_R 0.84, 0.89, 0.96, 0.92.
  - The brief says four authors wrote LLM4PFA.
  - Correct.
- Du: "recall below the firm's 90% threshold". The original has "recall remains below the enterprise-expected threshold of 90%". Correct.
- Du: "time savings taken from interviews". The brief and original (about 10 minutes per round, five interviewees) agree. Correct.
- Crupi: "about 43% of 269 sampled additional comments … meaningful". The original reads "115 (43%)" of the 269 left after 23 were not evaluated. Correct.
- Crupi: "the authors treat the tool as an addition to human review, not a replacement". The original and brief agree ("complementarity", "should not be considered a valid alternative"). Correct.
- Broccia: "inspection time and same-session detection". RQ1 is duration and RQ2 is detection F1 in the same session. Correct.
- Broccia: "documents not produced by AI". The original (§3.3) says the documents were "extended versions of two documents previously used in [58]" and that "one of the authors extended" them. Nothing says an LLM produced them. This rests on the original, not the brief. It is correct.
- Broccia: "about 8% less accurately in F1, with overlapping intervals, and no credible time difference". Original §4.1 and §4.2 agree. Correct.
- Card Kaufman and Cihan figures: 94.3, 105.3–114.5 s; 73.8%; 5 h 52 min to 8 h 20 min; projects diverging. All correct. The original prints no confidence intervals or standard errors for the comment contrast or the response times. Figures 4–6 are about confidence, the think-aloud functions and a Sankey diagram, not response time.
- The E6 sentence on Kaufman ("without intervals or standard errors") is true of the text and figures.

## Rows, direction, strength and independence (items 1 and 2)

| Row | Direction | My derived strength | Matrix and raters |
| --- | --- | --- | --- |
| P-2026-13 | Cannot distinguish | Weak | Weak; rater A Weak, rater B Moderate |
| P-2024-03 | Cannot distinguish | Weak | Weak; both raters Weak |
| P-2026-08 | Cannot distinguish | Weak | Weak; both raters Weak |
| P-2026-17 | Cannot distinguish | Weak | Weak; both raters Weak |
| P-2026-07 | Cannot distinguish | Weak | Weak; both raters Weak |

I applied "a missing or unstated item counts as `Major concern`" literally and re-derived each row.

- **P-2024-03.**
  - Design: an unadjusted before/after t-test at one firm, which is grey literature or a case study.
  - Concerns: confounding is major (no size adjustment, seasonality named, projects diverge) and selection is major (small surveys, no response rates).
  - Fit: neighbouring outcomes (comment resolution, closure time).
  - Result: `Weak`.
- **P-2026-08.**
  - Design: a retrospective observational comparison with no intervention and no receiver.
  - Concerns: precision is major (no uncertainty reported) and selection is major (292 of 739 comments discarded).
  - Fit: indirect.
  - Result: `Weak`.
- **P-2026-17.**
  - Design: quasi-experimental crossover. The brief's checklist gives two major concerns, confounding (carryover, period tied to document, sequence allocation not stated as random) and precision (n = 34, intervals overlap).
  - With two major concerns neither Moderate route applies, so rule 3 gives `Weak`. This holds even if fit were called direct.
  - I confirmed the carryover, the overlap and the document-to-period tie in the original.
- **P-2026-07.**
  - Concerns: conflict of interest is major (Tencent authors on Tencent data, and the authors wrote LLM4PFA, the best technique evaluated). Label reliability, precision and manual time are unstated or interview-based.
  - The E3 cap does not formally apply, since Tencent does not sell to the data's users, and the result is `Weak` either way.
- **Rating record.**
  - The record exists and holds both rater tables. For all five pairs the matrix carries the agreed value or the more cautious one.
  - For the four non-Kaufman pairs both raters said `Weak` in both runs, so they do not depend on the run instability.
- **Independence families.**
  - The families `kaufman-assertion-study`, `beko-case-study`, `usi-review-comparison`, `broccia-inspection-experiment` and `tencent-alarm-triage` are distinct, and each source keeps the label it has in REV-1, REV-2, TST-1, TST-2 and REQ-1 (I grepped the register).
  - The P-2026-12 remedy row (`cmu-vasilescu-group`) is part A's.
- **Omitted rows.**
  - I checked the registered `Verified` sources that could bear on the remedy: P-2026-18, P-2026-09, P-2026-19, P-2026-29 and D-2025-11 (cards tables) and, by keyword scan of all briefs for AI-review wording, the other review-tool briefs.
  - P-2026-18, P-2026-19 and P-2026-29 would at best be `Cannot distinguish` at `Weak` (no receiver intake time against an unchanged workflow). P-2026-18 is already named in the record.
  - D-2025-11 is an omission worth listing (finding 3).

### Cannot distinguish for P-2026-08 and P-2026-17, and symmetry (the specific question)

I judge both entries sound. They are symmetric with how favourable evidence is treated inside the remedy matrix. The points below are the reasons they are sound.

- **The remedy's own context is not met.**
  - The card's remedy applies to a receiver of AI-assisted output given a specified way of reducing what it must read, compared with the unchanged AI-assisted workflow.
  - Crupi reviews ordinary merged pull requests (the brief says its changes are not AI-generated code) and has no receiver, no time and no with/without comparison.
  - Broccia compares receivers with and without ChatGPT, but on documents not produced by AI, with overlapping intervals and no later outcome.
  - Neither tests the remedy as stated. These are substantive reasons that do not depend on the post hoc neighbour list.
- **Nonsignificance is not `Weakens`.** For Broccia the detection difference has overlapping intervals and the time difference is not credible. For Crupi, the authors' expectation that review cost rises (§4.2) is an expectation, not a measured time.
- **The favourable rows are treated by the same standard.**
  - Du (94–98% of false alarms removed), Cihan (73.8% of comments resolved) and He (automated review replacing human coverage) are `Cannot distinguish`, not `Supports`.
  - The one source whose result the card itself predicts, Kaufman (no benefit from a prose explanation), is also `Cannot distinguish`, not `Supports`.
  - So no direction in this matrix rests on a neighbouring outcome.
- **The verdict is robust to the choice.**
  - A `Weakens` row at `Weak` is not material under E1, so `Open` holds. This is what the card says.
  - Even if P-2026-13 or P-2026-08 were entered as `Weakens` at `Moderate`, as in REV-2 (P-2026-13 is `Weakens` / `Moderate` in REV-2's tested-aids matrix), the matrix would derive a graded `Open`.
  - The best design would start at `Moderate` or `High`, and indirectness, imprecision and the retrospective pre-registration (risk of bias) would take certainty to `Very low`. Under E1, material contrary rows at `Very low` give `Open`.
- **Cross-matrix note for the maintainer, not a part C finding.** The premise matrix enters P-2026-12 as `Supports` on measures that the same pre-registration record lists as neighbours. The remedy matrix withholds both directions from neighbouring outcomes. The rule recorded in the implementation record ("`Supports` only where the source gives a count on the receiving side") is a defensible and different test. Part A's reviewer should judge that row.

## E6 resolution: P-2026-13 | HUM-3 remedy (rater A `Weak`, rater B `Moderate`)

I choose **Weak**, the value the matrix carries.

- **Why not Moderate.**
  - Moderate needs either (a) a comparison design with at most one major concern and direct fit, or (b) a would-be-Strong design (randomised or quasi-experimental, no major concern, reported uncertainty) with indirect fit.
  - Fit is indirect: single-assertion judgement accuracy and response time in an online task, with no later detection, no total effort and no unchanged-workflow comparator at a handoff. Route (a) is therefore closed.
  - Route (b) fails on precision.
- **Why precision is a major concern.**
  - I searched the original text for intervals, standard errors and "95%" and found none. Figures 4–6 are about confidence, the think-aloud functions and a Sankey diagram, not response time.
  - The pre-registered comment contrast is reported only as "p > 0.1". Response times are bare estimated marginal means with one omnibus p = 0.022, with no pairwise tests.
  - The result that matters here is a null, and how wide it is stays unknown. "Reported uncertainty" is not met, and under "a missing or unstated item counts as `Major concern`" that closes route (b).
- **Reasons I do not rely on.**
  - I do not rely on rater A's reason that random assignment is not stated. Design class is item 1 of the checklist, not a concern item.
  - Rater B's "no major concern" overlooks the precision gap.
  - Transparency is not the source of the difference. The paper includes replication artifacts.
- **A second, minor consideration.** The comment conditions are author-curated: GPT-3.5-turbo filled in missing categories, then authors reviewed and annotated them (§3.1.2). The "no overall benefit" figure therefore mixes natural and deliberately mis-specified comments. This is a measurement concern and I do not need it to reach `Weak`.
- **Effect.** The row is `Cannot distinguish`, so the value does not enter the derivation. If it were ever re-entered as `Weakens` at `Moderate`, the reasons above should be re-examined, and the verdict is still graded `Open`.

**The record's account of the two rating runs is an acceptable basis, with disclosed limits.**
- Rater output is filed for the second run only, and the first run is correctly labelled an author's recollection, not evidence.
- The raters were blind in both runs.
- Three of 18 pairs changed between runs; the record discloses this as instability and uses the most cautious value for each.
- The raters' fit judgements followed author-written neighbour lists. This is now disclosed in *Limits*.
- Agreement is 16 of 18, with kappa near zero because 33 of 36 values are `Weak`; the record explains this.
- The model-diversity limit stands.

## Assessment line and derived verdict (item 3)

- The line is `**Assessment —** direction: Open · certainty: Not assessed · derived: yes`.
- All six rows are `Cannot distinguish`. There is no `Supports` row and no material `Weakens` or `Contradicts` row, so E1 derives `Open`.
- The label says `Open`. E4 and E5 do not apply to an unassessed `Open` matrix.
- The part label `HUM-3 (remedy: verifiable compression)` matches the other two matrices, and the validator passes.

## Card text, summary row, gap map (items 4 and 5)

- The *Remedy* paragraph, its bullets and the remedy method fields agree with `Open`, "none available" and "every row `Cannot distinguish`".
- No "no effect" is used for a nonsignificant result.
- The E8 verbs are respected; the validator passes.
- The wording "Six rows come near with a different outcome" matches the six rows.
- The remedy summary row (`Open`, `Open`, `Not assessed`, `—`, `—`, 0 families, `None available`) matches the label and assessment line.
- The remedy gap-map row ("0 / 0 / 6", test `None available`, route "A new study per remedy …") matches the matrix, and the appendix is regenerated (`hypothesis_register.py check` passes).
- CHANGELOG, memory entry and work record are consistent: 18 rows from 13 sources (I recounted), 16 of 18 agree, and the differences are resolved at `Weak`. The work record's `independent_review = "Corrections required"` is correct until this round is filed.

## Findings (all non-material)

1. **Non-material. Stale reason in the implementation record.**
   - File and lines: `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md`, lines 113–118 (*Directions*, *Remedy*).
   - Current text: "P-2026-08 and P-2026-17 point against "AI tools for the receiving role" on outcomes that the pre-registration lists as neighbours (agreement with human comments, detection of seeded smells), so they are not entered as `Weakens`; the card says so."
   - Problem: the neighbour list is the post hoc judgement that round 1 F1 found, and the card no longer says this. The same record's *First independent review* section says the card now gives the substantive reason, so the two parts contradict.
   - Fix: replace the quoted sentence with: "P-2026-08 and P-2026-17 point against "AI tools for the receiving role" but are not entered as `Weakens`: Crupi et al. measure a tool's agreement with human comments on ordinary merged pull requests, with no receiver and no time, and Broccia et al. compare receivers with and without the tool on documents not produced by AI, with overlapping intervals and no later outcome. The list of neighbouring outcomes in the pre-registration record was written after the results were known. P-2026-08 is `Weakens` in REV-2, where agreement with human review is nearer to that card's outcome."
2. **Non-material. Response-time wording is stronger than its basis.**
   - File and lines: `research/hypotheses/HUM-3/card.md`, lines 235–238, "generated comments gave no overall accuracy benefit and lengthened responses (94.3 s with no comment against 105.3–114.5 s with one)".
   - Problem: the paper gives one omnibus p (0.022) for the comment condition and bare means, with no pairwise tests or intervals. This is the same gap the E6 sentence uses to rate the row `Weak`.
   - Fix: replace with "generated comments, even exact ones, gave no overall accuracy benefit, and estimated mean responses were longer with a comment (94.3 s with no comment against 105.3–114.5 s with one; p = 0.022 for the comment condition overall, no pairwise tests or intervals printed)".
3. **Non-material. A favourable-direction source is not listed as considered.**
   - File and lines: `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md`, *Considered and not entered* (lines 54–85).
   - Problem: D-2025-11 (GitHub vendor statement that AI pre-review keeps human ownership) is `Verified` and is a `Cannot distinguish` / `Weak` row in REV-2's specified-combination matrix and in REV-1 (demand-capacity mechanism) matrix. It bears on "AI tools for the receiving role", is not in the remedy matrix and is not listed as considered. The list names the contrary near-misses and only one favourable one (P-2026-18).
   - Fix: add a bullet: "D-2025-11 (GitHub), for the remedy: an unquantified vendor statement that AI pre-review reduces back-and-forth while human ownership remains; it would be `Cannot distinguish` / `Weak`, as in REV-2, so no verdict depends on it. A new row needs a blind double rating (E6), left to the AC-6 matrix update." Also add P-2026-19 and P-2026-29, which a reader might ask about, with the reason (neither measures a receiver's intake with a remedy against an unchanged workflow).
4. **Non-material. The context mismatch is stated for Broccia only.**
   - File and lines: `research/hypotheses/HUM-3/card.md`, lines 258–263.
   - Problem: the card gives "documents not produced by AI" as the scope reason for Broccia. The same scope gap applies to Crupi (ordinary merged pull requests; the brief says AI-generated code is not what was reviewed), Cihan (the paper does not say whether the reviewed code was AI-assisted) and Du (static-analysis alarms). The card's remedy context is receivers of AI-assisted output, so a reader could take Broccia as the odd one out.
   - Fix: after "…with overlapping intervals." add: "None of the five studies reviews output known to be produced with AI assistance by a receiver using the tool, which is the remedy's own context."

Round-1 F5 (P-2024-03 brief's paraphrased quotes) stays open for that brief's next change. I recommend recording it in the issue so it is not lost.

## Sample of other uses checked (full check of every load-bearing use of my five sources, plus about one in five of the rest)

- Full: all five remedy rows, assessment line, label, summary row, gap-map row, method fields, the *Remedy* paragraph and its figures, the E6 resolution sentence, and the rating-record rows for my five pairs.
- Sample, chosen by me: the pre-registration *Post hoc changes* and line 5; the rating-record *Limits* and *Disagreements* table; the premise matrix `post hoc` line; the register introduction sentence on HUM-3; the CHANGELOG and memory entries; the work-record `independent_review` comment; the count of 18 rows and 13 sources.
- Not checked: the premise and mechanism matrices and their card text (parts A and B).

## Unresolved

- No human or non-Claude model has checked a sample of the verdicts of at least `Provisional support` (model-diversity check). The author, both raters and the reviewers are all Claude-family models.
- The two rater runs differ on three of 18 pairs. The record discloses this; the maintainer may weigh it.
- Of the P-2024-03 brief's quotes, 3 of 6 are paraphrases, as in round 1 F5.

## Outcome: Confirmed
