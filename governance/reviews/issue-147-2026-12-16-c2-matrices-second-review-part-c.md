# Issue #147 (C2 matrices): second independent review, part C (Design)

**Reviewer model:** claude-sonnet-5-5 (exact ID `claude-sonnet-5-5`). The author is claude-fable-5-2, so I am not the author. This is a different session from the first-round part C reviewer, which was also claude-sonnet-5-5. I did not use the author's notes.
**Date:** 2026-12-16. **Reviewed head:** 8a4bacc (branch issue-147-c2-matrices; base main 7bceea9; first-round head d834ff8). **Worktree:** /tmp/rvmx2, read-only.
**Part:** C, hypotheses DES-1 and DES-2, node `research/hypotheses/nodes/DES.md`.

## Outcome: Confirmed

I found no material finding in part C. Six non-material findings follow. None changes a row direction, a strength, a verdict or the status of any source. The author can apply them or answer them without another review round.

- DES-1 (11 rows) and DES-2 (3 rows) each derive `Open` under E1. No row is `Supports`, and no row is `Weakens` or `Contradicts` at `Moderate` or above.
- `Confirmed` covers part C only. It does not cover the work record. That record still says `independent_review = "Corrections required"`, and the author must update it after all parts are reviewed.
- It does not provide the once-per-cluster model-diversity check (`governance/independent-review.md`). Author, raters and reviewers are all Claude-family models.
- The REQ-1 `Provisional support` verdict is outside my part.

## What I read

**In full:**
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`.
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `governance/independent-review.md`.
- `evidence/SOURCES.md`, all 164 lines. I read lines 1–127 and then 127–165 with the Read tool, and the long cells were not cut.
- `governance/hypothesis-evaluation.md`, all 746 lines. This includes the sections you named: *Evidence matrix*, *Direction and certainty*, *Source strength rubric*, *Derived verdicts*, *Mechanism, test type and system links* and *Node output for the playbook*.
- The briefs of all 11 Source IDs in my part, first line to last:
  - P-2025-04 (80 lines), P-2025-12 (284), P-2025-19 (484), P-2026-02 (189).
  - P-2026-24 (386), P-2026-25 (449), P-2026-26 (384), P-2026-27 (302).
  - P-2026-28 (353), P-2026-29 (309), P-2026-30 (328).
- `research/hypotheses/nodes/DES.md`, and for DES-1 and DES-2 the matrix, statement and state files.
- The diff `7bceea9..8a4bacc` of `research/hypotheses/register.md`.
- The records: first-round part C review, implementation record (including *First independent review*), pre-registration (DES-1, DES-2, post hoc section) and strength-rating record in full. The strength-rating record's long cells were cut in the display for the rater B reasons (rows 96 onward were read; the first 95 lines were read in the first output and cut only in long cells). I also read the work record and the CHANGELOG diff.

**Not opened:**
- The replication packages and the published versions of the papers. The ESE version of P-2025-19 and the proceedings versions of P-2026-27, P-2026-28 and P-2026-29 were not opened.
- Only the "Hypothesis cards" tables and use notes were read for other registered briefs. I screened those by keyword; see finding 6.

## Commands and originals

**Repository checks at 8a4bacc:**
- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the register matches `research/hypotheses/`.
- `python3 tools/hypothesis_register.py status`: DES-1 and DES-2 are `Open`, stage `review`.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: fresh.
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 7bceea9 --head HEAD`: passed.

**E7, `python3 tools/claim_check.py <brief> --source <text>`.** The briefs' quote and number sections are unchanged by this change. The counts are context; every "not found" I looked at is a line wrap, a derived count or a rounded value.

| Source | Text copy (SHA-256 prefix) | Quotes found / not found | Numbers found / not found |
| --- | --- | --- | --- |
| P-2025-19 | `/tmp/rev11/k01/k01.flow.txt` (79c3e9b7f5dd509a) | 47 / 0 | 157 / 1 (the derived "150") |
| P-2026-24 | `/tmp/rev7/k41/k41.flow.txt` (22a81fa8f36d1c86) | 30 / 3 | 166 / 4 |
| P-2026-25 | `/tmp/rev7/k42/k42.flow.txt` (245eb55bf6d151b1) | 51 / 1 | 230 / 0 |
| P-2026-26 | `/tmp/rev8/k43/k43.flow.txt` (1c9880dc462472a2) | 31 / 1 | 121 / 1 (21.3%, derived) |
| P-2026-27 | `/tmp/rev8/k44/k44.flow.txt` (81fce1748cbd9f30) | 14 / 3 | 32 / 0 |
| P-2026-28 | `/tmp/rev9/k40/k40.flow.txt` (d85e0550b42d05b1) | 29 / 1 | 77 / 0 |
| P-2026-29 | `/tmp/rev9/k64/k64.flow.txt` (1901472dd42e3b00) | 21 / 0 | 35 / 0 |
| P-2026-30 | `/tmp/rev10/k68/k68.flow.txt` (ac6dd80e0708bc24) | 29 / 0 | 74 / 0 |
| P-2025-12 | arXiv 2511.04427v3 PDF (sha256 9ad060ac…), `pdftotext -layout` (text sha 595a784b…) | 1 / 11 | 56 / 0 |
| P-2026-02 | arXiv 2601.13597v2 PDF (sha256 b6a59f69…, identical to the brief's hash), layout text (f6222aa2…) | 0 / 0 | 24 / 0 |
| P-2025-04 | GitClear PDF (sha256 5c5291d9…, identical to the brief's hash), layout text (c66d3ce5…) | 0 / 0 | 50 / 7 |

- **P-2025-12 quotes.** The 11 "not found" are two-column line wraps in the layout text. I read §4.2 of the PDF by hand, and its null and size-control sentences match the brief verbatim.
- **P-2025-04 numbers.** The 7 "not found" are derived sums or rounded values (for example the 211,087,305 total and the 2.13 files). I checked by script the four numerator/denominator pairs that the node text uses: 9,275,559/37,635,351 = 24.65%, 5,564,610/58,755,703 = 9.47%, 139/19,805 = 0.70% and 3,764/56,495 = 6.66%. All appear in the PDF text.
- **Other recomputations by script:**
  - Larsen: exp(0.0108) − 1 = +1.09%, with interval −8.10% to +11.19%, and exp(0.1201) − 1 = +12.76%.
  - Borg: median difference −37 minutes, 95% interval −90 to +38, p = 0.56, and "2 KLoC across 47 files" are in the text.
  - Eun: 0.440 → 0.682 and 9 → 18 of 40 are in the text.
  - Ghimire: odds ratio 2.6 with interval 0.7 to 10.2, "33 of 184 (18%)" and "confirmed 14" are in the text.
  - Xia: Cox 1.51 [1.06, 2.16] and 1.11 [0.85, 1.45] are in the text.
  - Rahman et al., second paper: the 0.68 and 1.37 re-run values (p = 0.22 and 0.14, neither significant) are in the text.
  - Agarwal: +34.85% and +42.87% (Table 2) are in the text.
  - He: the 9% direct complexity effect with codebase-size controls and the null results are in the text.
- **Counts:** 42 rows across the six matrices from 30 distinct sources, as the CHANGELOG says.

## First-round part C findings: status

| # | First-round finding | Status at 8a4bacc |
| --- | --- | --- |
| 1 | He's null and size-control results missing | **Resolved.** Added to the "Structure after adoption" bullet, with "only in part". Matches §4.2 of the original (checked above). |
| 2 | P-2025-12 `Moderate` against the rubric, reviewer's value not recorded | **Resolved.** The matrix row is `Weak`. The rating record has *Reviewer's value that differs from the raters* and the node text says so. This is the more cautious value and the row is `Cannot distinguish`. |
| 3 | "raised" is causal (Eun) | **Resolved.** The text now reads "were followed by an increase … and the authors say the study cannot separate boundary roles from better localisation". |
| 4 | "often untrue" overstated (33 of 184) | **Resolved** in both the DES-2 paragraph and the intervention row ("about one … in five"). |
| 5 | DES-2 rows mis-described | **Resolved.** One pilot, one check of written rules and one source that does not study the remedy. |
| 6 | System links not in the model | **Resolved.** Both cards now say the Review/DEBT-1 effects are inferred and not drawn. The model has Design → Code only. |
| 7 | Agarwal's AIDev dependence not stated | **Resolved.** The node text states it (see finding 6 here on the label limit). |
| 8a | P-2025-04 not entered or excluded | **Resolved.** Added as `Cannot distinguish` / `Weak`, family `gitclear-vendor-telemetry`, rated blind by both raters (`Weak`, `Weak`). |
| 8b | Pre-registration said "Post hoc: None" while the test type changed | **Resolved.** The pre-registration now names the hoop → straw change and the added sources. |
| 8c | Briefs' *Repository locations* omitted the DES-1 row | **Resolved.** Dated notes are in the P-2025-12, P-2026-02 and P-2025-04 briefs. |

I checked every sentence the corrections added against the briefs and the originals: the He null results, the GitClear sentence, the AIDev and author-family sentence, the Eun wording, the "one rule in five" wording, the three system-link bullets and the "Measures … lack" paragraph. All are accurate; the wording points are in the findings below.

## Check results

**1. Rows and directions (full check, all 14 rows).**
- Every row is `Cannot distinguish`. DES-1's falsifier is stable or lower later effort under a measured structural exposure, with ownership recorded. No source measures coupling and later effort in the same systems.
- **Borg (P-2025-19).** It measures later change time directly, once. It is a null with power for large effects only, on a 2 KLoC application the authors call too small for architecture. This is not equivalence and not a hoop failure.
- **Larsen (P-2026-28).** It measures output and smells, not effort, over six months, with differential attrition. The brief explicitly declines "May weaken".
- **P-2026-24, P-2026-25, P-2026-27, P-2026-26.** Line survival, first-change time, commit counts and bug-fix classification are neighbours of effort. The brief records the classifier instability: 0.68 and 1.37 for the same estimate on other data.
- **Ghimire (P-2026-30).** The odds ratio is 2.6 (0.7–10.2) on 14 confirmed breaks, and the authors call it an early signal.
- **`Context` bearings entered as `Cannot distinguish`** (P-2026-29 in DES-1; P-2026-30 and P-2026-26 in DES-2). This is sound by the C1 precedent, for example P-2026-13 in TST-1. These rows add count rather than information, and the node text and implementation record say so.
- **Extra duty (a).** I judge `Cannot distinguish` sound for P-2026-02, P-2025-12 and P-2025-04, which have no DES bearing in their briefs.
  - All three measure only static structure or proxies. The card itself says static complexity alone measures neither human load nor money-valued debt.
  - He's GMM results run against the first mechanism step: velocity has no significant effect on complexity, and codebase size absorbs most of the variance.
  - GitClear has no AI-exposure measure.
  - A `Weak` `Supports` row would flip DES-1 to `Provisional support` under E1 on a neighbour proxy the pre-registration lists only as a neighbour.
  - The entry is the author's recorded judgement. It would be easier to trace if the three briefs' tables carried a DES-1 line (finding 3).
- **Missing sources.** The briefs naming DES-1 or DES-2 are the 11 in the matrices and only those. Only the keyword screen found P-2025-03 (Xu et al.) as a candidate; see finding 6.
- **Independence families.** `aidev-agent-prs` (P-2026-24, -25, -27, same cohort or dataset), `cmu-vasilescu-group` (P-2025-12, P-2026-02, shared authors), and single-source families for the rest are sound. Xia and Miller share a co-author name with P-2025-12 but use different data (Agents in the Wild), so a separate family is right. No verdict depends on a family.

**2. Strength (E3, E6).**
- I re-derived every row from the briefs' checklists. Where a brief has no checklist (P-2025-12, P-2026-02, P-2025-04) I used the prose.
- **Every row is `Weak`:**
  - P-2025-19: randomised, four major concerns.
  - P-2026-24, -25, -26: observational, 1–3 major concerns, neighbour fit.
  - P-2026-27: descriptive, four major concerns.
  - P-2026-28: quasi-experimental, one major concern, so not Strong or Moderate with indirect fit.
  - P-2026-29: five major concerns.
  - P-2026-30: two major concerns.
  - P-2025-04: descriptive, no exposure.
  - P-2025-12 and P-2026-02: `Weak` as carried (see finding 3).
- The E3 cap applies to GitClear (a vendor analysing its own customers). It is not needed to reach `Weak`.
- **Rater tables.**
  - I extracted both tables from the rating record and ran `python3 tools/rating_compare.py` on them.
  - The result is "Rated by both: 40; agreed: 39 (97.5%)", kappa 0.655, and the single disagreement is P-2026-19 / REQ-1 (outside my part).
  - All 13 Design pairs agree, and P-2025-12 against DES-1 is `Moderate` by both raters.
  - The matrix carries `Weak` for it, the more cautious value, recorded as the reviewer's value.
- **Added pairs.** Both raters rated P-2026-01 / INT-1 and P-2025-04 / DES-1 `Weak`. The matrix carries `Weak` for both. The record says the raters saw sanitized, cut briefs and not the reviewers' proposed values.
- **Agreement count.** "42 pairs … 41 agreed (97.6%)" is correct: 41/42 = 97.6%. The CHANGELOG's "41 of 42" is the same figure.

**3. Assessment lines and verdicts (E1, E2, E5).**
- Both matrices end `**Assessment —** direction: Open · certainty: Not assessed · derived: yes`.
- E1 gives `Open`: no `Supports` row and no material contrary row.
- No pre-registration or disconfirmation line is required for an unassessed `Open` matrix. The pre-registration record exists.
- No downgrade or triangulation judgement is needed.
- `Open` is what the rows derive.

**4. Node text.**
- All figures match the briefs and the originals I opened (see the commands section). The four groups sum to 1 + 4 + 4 + 2 = 11.
- **E8.** No banned verb is applied to DES-1 or DES-2 outside a negation ("do not themselves establish" is the old, negated starting-verdict sentence). "Untested" is used where it should be.
- Detection metrics have all seven fields.
- All three intervention candidates are `Proposed`, none above its evidence, each with baseline, comparison, duration and stop rule.
- Verdicts by function are all `Open`. The test types (DES-1 straw in the wind, DES-2 none available) agree with the gap map and the pre-registration.

**5. Register.**
- The C2 summary rows are `Open`, `Open`, `Not assessed`, `—`, `—`, 0 supporting families, with test types matching.
- The gap-map counts 0/0/11 and 0/0/3 agree with the matrices, and `hypothesis_register.py check` passes.
- **(b) System model.** The Intent → Requirements, Requirements → Design, Requirements → Code and Design → Code diagram links each have a table row, and the validator passes.
  - The DES row cites `inferred (DES-1 is Open)`, which matches the current verdict.
  - The Requirements → Code row cites REQ-1, `Provisional support`, which matches the REQ-1 summary row. The cited effect text is part B's.
  - Nothing in the model depends on a DES verdict beyond `Open`.

## Findings (all non-material)

1. **`research/hypotheses/nodes/DES.md`, bullet "Boundaries", first sentence.**
   - Text: "Ghimire and Damian find that agent-assisted commits add imports that break stated dependency rules with an odds ratio of 2.6 (0.7 to 10.2, on 14 breaks)."
   - Problem: "find" reads as an effect, but the brief and the paper (§4.3) say the data are compatible with no difference, and the authors call it "an early signal, not evidence of a difference or of its absence".
   - Fix: "In an exploratory within-project comparison, Ghimire and Damian report an odds ratio of 2.6 (0.7 to 10.2, on 14 confirmed breaks) for agent-assisted commits adding imports that break stated dependency rules; the authors call it an early signal, not evidence of a difference or of its absence."

2. **`research/hypotheses/nodes/DES.md`, "No row is `Supports` or `Weakens`: … DES-1 stays untested on its own endpoint."**
   - Problem: Borg et al. measure the endpoint directly, once; the same node text says so ("Later change effort, measured once"; "The one experiment on the endpoint").
   - Fix: replace "stays untested on its own endpoint" with "stays untested for the mechanism it names (coupling outrunning assessment, then later effort at architectural scale)".

3. **Source strength checklists and bearing rows for P-2025-12, P-2026-02, P-2025-04.**
   - Problem: the three briefs predate the checklist and have no DES-1 line in their *Hypothesis cards this source bears on* table.
     - The row strengths rest on the raters' reading of prose, and the rubric says the source part is recorded once in the brief.
     - The node text justifies `Weak` for P-2025-12 with "the rubric counts an unstated item as a major concern". That reading would make every pre-checklist brief `Weak`.
     - Impact: all three rows are `Cannot distinguish` and `Weak` is the floor, so no derivation depends on it.
   - Fix: at the next Flow C or D of these briefs, add the checklist and a DES-1 line (`Cannot distinguish`, with the reason given in the implementation record). Until then, say in the implementation record's *Open items* that these three strengths are prose-derived.

4. **`research/hypotheses/nodes/DES.md`, GitClear sentence.**
   - Problem: the shares 24.65%, 9.47%, 0.70% and 6.66% are derived from the report's appendix counts, and the main table prints 24.8% and 9.5%. The brief records this and the sentence does not.
   - Fix: add "(derived from the report's appendix counts; its main table prints 24.8% and 9.5%)" after "9.47% in 2024".

5. **`research/hypotheses/nodes/DES.md`, Agarwal sentence ("+34.85% and +42.87% in two matched panels").**
   - Problem: the brief says IF complexity is already significantly elevated at t = −2 and that parallel trends should not be declared established. The figures are given without it.
   - Fix: append "(one of the two panels already shows a raised complexity coefficient two months before adoption)".

6. **Coverage and family records (implementation record).**
   - (a) P-2025-03 (Xu et al.) is a registered DiD source whose title claims "technical debt and maintenance burden". It measures follow-up commits on pull requests (rework), not later maintenance. It is a plausible neighbour of DES-1, and no row and no reason for exclusion is recorded. Fix: add one line to *How rows were chosen* saying it was screened and excluded because its rework count is review-stage activity, which the C1 matrices carry. Optionally add it as `Cannot distinguish` / `Weak` with its own family.
   - (b) P-2026-02 carries one family label (`cmu-vasilescu-group`) while it also shares the AIDev data with the `aidev-agent-prs` rows. The node text discloses this and no verdict depends on it. Fix: none required.
   - (c) Carried from the first round, with no change: the 20 `Context` rows of the 42 add counts. The gap-map column "0 / 0 / 11" could be read as 11 informative rows; the node text explains the composition.

## Not checked

- Originals not opened: the published versions of P-2025-19, P-2026-27, P-2026-28 and P-2026-29, and all replication packages.
- I checked P-2026-02 in the original arXiv v2 PDF (its SHA-256 matches the brief). I did not independently verify P-2026-02's Figure 2 pre-trend statement beyond the brief.
- Not covered by my part: the Intent and Requirements node text, the REQ-1 `Provisional support` verdict, and the model-diversity check. A human or a non-Claude model must check a sample of verdicts before the cluster's verdicts merge, or the maintainer must record `Model-diversity check unavailable`.

**Outcome: Confirmed** (part C, head 8a4bacc).
