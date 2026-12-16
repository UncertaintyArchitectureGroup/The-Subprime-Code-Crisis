# Issue #147 (C2 matrices): independent review, part C (Design)

**Reviewer model:** claude-sonnet-5-5. This is not the author's model (claude-fable-5-2). Date: 2026-12-16. Reviewed head: d834ff8, branch issue-147-c2-matrices, base 7bceea9. Worktree: /tmp/rvmx, read-only.

## Outcome: Corrections required

I found no material finding. I cannot return `Confirmed` because the mandatory reading is not complete (see "What I read"). The listed non-material findings are for the author to correct or answer.

Summary of the substance:
- DES-1 (10 rows) and DES-2 (3 rows) both derive `Open` from the rows. There is no `Supports` row and no material `Weakens` or `Contradicts` row.
- The `Cannot distinguish` directions are sound for all 13 rows. Strengths match the two rater tables, and the 13 DES pairs agree between raters.
- The node text figures match the briefs and the originals I could open.
- Two extra duties:
  - Entering P-2026-02 and P-2025-12 as `Cannot distinguish` is sound, and P-2025-12 should not be `Supports`.
  - The C2 system-model additions are consistent with the verdicts.

## What I read

**In full:**
- `.claude/agents/independent-reviewer.md` and the two skills (the skill texts were supplied with the task).
- `AGENTS.md` (all 511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md` lines 255–746: *Hypothesis verdict vocabulary*, *Direction and certainty*, *Evidence matrix*, *Source strength rubric*, *Derived verdicts*, *Mechanism, test type and system links*, *Node output for the playbook*, *Integrate and hand off*.
- All ten briefs of part C, first line to last: P-2025-12, P-2025-19, P-2026-02, P-2026-24, P-2026-25, P-2026-26, P-2026-27, P-2026-28, P-2026-29, P-2026-30.
- `research/hypotheses/nodes/DES.md`, `DES-1` and `DES-2` (matrix, state, statement), and the C2 additions to `research/hypotheses/register.md` (diff).
- The three author records and the work record.

**Only in part:**
- `evidence/SOURCES.md`. I read the whole file, but my display truncated the tails of long cells in rows outside my part (the first ~60 rows cut at 1,500 characters, the rest at 900 to 700). Rows of my ten sources were read in full. This is why I withhold `Confirmed`.
- `governance/hypothesis-evaluation.md` lines 1–254 (comparison method and inventory), which are not among the sections the task named.
- Reviewer-only: I did not open the Zenodo or replication packages.

## Commands and originals used

- `python3 -m tools.repository_validator`: passed. `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the register matches `research/hypotheses/`. `status`: DES-1 and DES-2 are `Open`, stage `review`.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- RI `verify`: fresh. `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 7bceea9 --head HEAD`: passed.
- E7, `python3 tools/claim_check.py <brief> --source <text>`. These briefs were not changed in text by this change (only the `Current use` line and *Repository locations* were), so the counts are context. All text copies come from `/tmp/rvfvsrc/texts/text-paths.txt`.

| Source | SHA-256 prefix | Quotes (found / not found) | Numbers (found / not found) |
| --- | --- | --- | --- |
| P-2025-19 | 79c3e9b7f5dd509a | 47 / 0 | 157 / 1 (the "150" in the selection concern, a derived count) |
| P-2026-24 | 22a81fa8f36d1c86 | 30 / 3 | 166 / 4 (rounded or derived values) |
| P-2026-25 | 245eb55bf6d151b1 | 51 / 1 | 230 / 0 |
| P-2026-26 | 1c9880dc462472a2 | 31 / 1 | 121 / 1 (21.3%, a derived value) |
| P-2026-27 | 81fce1748cbd9f30 | 14 / 3 | 32 / 0 |
| P-2026-28 | d85e0550b42d05b1 | 29 / 1 | 77 / 0 |
| P-2026-29 | 1901472dd42e3b00 | 21 / 0 | 35 / 0 |
| P-2026-30 | ac6dd80e0708bc24 | 29 / 0 | 74 / 0 |

- The not-found quotes look like pdftotext line-wrap or hyphenation breaks. I spot-checked P-2026-24 and P-2026-25 and found the passages present in the text.
- P-2025-12 and P-2026-02: no plain-text original was available, so `not checked`.
- I recomputed by script the figures that the node text restates from the originals:
  - Larsen +1.1% (−8.1% to +11.2%) and +12.8% from the coefficients.
  - Agarwal +34.85% and +42.87%, He +8.98% and +41.64%.
  - Borg −37 minutes, Eun 9/40 → 18/40, Ghimire 33/184 = 17.9%, and the pooled 0.29% against 0.16%.
  - All agree.
- I grepped the Borg, Eun, Ghimire, Larsen, Xia and Rahman texts for the node-text values. All are present.

## Checks per task item

**1. Rows and directions (DES-1, DES-2).**
- Every row is `Cannot distinguish`. For each source I compared the brief's bearing with the hypothesis's falsifier (stable or lower later effort under a measured structural exposure).
- No source measures coupling or dependencies apart from later effort with assessment and ownership recorded. So none can be `Supports` or `Weakens`.
- P-2025-19 (Borg) is a null with a wide interval and power for large effects only. It is not an equivalence result, and the system is too small for architecture. `Cannot distinguish` is right.
- Larsen (P-2026-28), Xia (P-2026-26), Ghimire (P-2026-30), the AIDev line-survival papers (P-2026-24, P-2026-25, P-2026-27) and Eun (P-2026-29) each measure a neighbour only. `Cannot distinguish` is right.
- `Context` bearings entered as `Cannot distinguish` are sound by the C1 convention. These are P-2026-29 in DES-1, and P-2026-30 and P-2026-26 in DES-2.
- A weak spot: P-2026-26 in DES-2 and P-2026-29 in DES-1 are `Context` rows that tell nothing about the card, so they add count rather than information (finding 5).
- I found no missing registered source that should clearly be a row. Only my eight briefs name DES-1 or DES-2. One candidate, P-2025-04 (GitClear moved and clone proxies), is discussed in finding 8.
- Families: `aidev-agent-prs` (P-2026-24, -25, -27), `cmu-vasilescu-group` (P-2025-12, P-2026-02), `xia-miller-agents-in-the-wild` and the other single-source families are sound. See finding 7 on P-2026-02's second dependence. Since there is no `Supports` row, no verdict depends on a family.

**2. Strength, re-derived from the rubric and E3.**
- P-2025-19 is `Weak`: randomised, but four major concerns (selection, confounding, precision, conflict of interest).
- P-2026-24, -25 and -26 are `Weak`: observational, 2–3 major concerns counting the unstated conflict-of-interest item, neighbour fit.
- P-2026-27 is `Weak`: descriptive.
- P-2026-28 is `Weak`: quasi-experimental but one major concern (selection) plus indirect fit.
- P-2026-29 is `Weak`: five major concerns. P-2026-30 is `Weak`: two major concerns.
- P-2026-02 is `Weak`.
- P-2025-12 is `Moderate` in the matrix; I derive `Weak` (finding 2).
- Both rater tables (A: claude-sonnet-5-5, B: claude-opus-5-5) agree on all 13 DES pairs, and the matrices carry those values. The E6 record exists. The only recorded disagreement (P-2026-19 / REQ-1) is outside my part. No E3 cap applies to my ten sources.

**3. Assessment lines and derived verdicts.**
- Both lines read `direction: Open · certainty: Not assessed · derived: yes`.
- E1 gives `Open`, since there is no `Supports` row and no material contrary row.
- No pre-registration or disconfirmation line is needed for an `Open`, not-assessed matrix, as in the existing C1 `Open` matrices.
- The summary of findings rows (0 supporting families, `Open`, `Not assessed`, `—`) and the gap-map counts (DES-1 0/0/10, DES-2 0/0/3) agree with the matrices.

**4. Node text (`research/hypotheses/nodes/DES.md`, C2 part).**
- All figures match the briefs and the originals.
- The four groups sum to 10 rows (1+3+4+2).
- The detection metrics have all required fields. All three interventions are `Proposed`, so none is graded above its evidence.
- Verdicts by function are all `Open`. The test types (DES-1 straw in the wind, DES-2 none available) agree with the gap map.

**5. Extra duty (a): P-2026-02 and P-2025-12 in DES-1.**
- `Cannot distinguish` is sound for both. The Design card already names Agarwal's structural proxies as a motivation. Both measure only static structure (complexity, warnings) and later lines added, which the card itself says are not coupling, human load or effort.
- P-2025-12 should not be `Supports`, for two reasons.
  - He et al.'s own GMM result runs against the card's mechanism step. Higher velocity has no significant effect on warnings or complexity, and codebase growth absorbs most variance (brief, §4.2).
  - The row is verdict-relevant. A `Supports` row would turn DES-1 into `Provisional support` on a proxy the pre-registration lists only as a neighbour.

**6. Extra duty (b): the system model.**
- The three new nodes and the links Intent → Requirements, Requirements → Design, Requirements → Code and Design → Code have a table row each and a diagram link each. The validator passes.
- Their support cells are consistent with the verdicts: `inferred (INT-1 is Open)`, `inferred (DES-1 is Open)`, and REQ-1 `Provisional support` for the one task.
- See finding 6 for one non-material gap between the card's stated downstream links and the model.

## Findings

All findings are non-material. None changes a verdict or a row direction.

1. **Non-material. `research/hypotheses/nodes/DES.md`, bullet "Structure after adoption".**
   - Problem: it says Agarwal's and He's results "are the card's direction on proxies". It omits He et al.'s null and size-control results (brief §4.2, Table 3). Those are the contrary results for the card's mechanism step, and Constitution principle 5 asks that they stay visible.
     - Higher velocity has no significant effect on warnings or complexity.
     - After controlling for codebase size, adoption has no significant direct effect on warnings.
     - Codebase size absorbs most of the variance.
   - Fix: after "…lower later lines added", add: "In the same models higher lines added had no significant effect on warnings or complexity, and with codebase size controlled adoption had no significant direct effect on warnings (He et al., §4.2); the rise is largely tied to codebase growth." Also change "These are the card's direction on proxies" to "These point in the card's direction on proxies only in part".

2. **Non-material. `research/hypotheses/DES-1/matrix-main.md`, row `| P-2025-12 | Cannot distinguish | Moderate | cmu-vasilescu-group |` and the node sentence "He et al. was rated `Moderate` by both blind raters".**
   - Problem: the P-2025-12 brief has no *Source strength* checklist. Both raters inferred "no major concern" from prose.
     - The rubric counts a missing item as `Major concern`.
     - The brief itself states observable-adoption selection, imperfect matching, unobserved confounders and contamination as limits.
     - With even one major concern and indirect fit, the rubric gives `Weak` (rule 3). `Moderate` needs zero major concerns for a would-be-Strong design.
   - Effect: the row is `Cannot distinguish`, so no derivation changes.
   - Fix: in `governance/reviews/issue-147-2026-12-16-strength-rating.md`, add after "Resolution of the disagreement" a line "Reviewer's value for P-2025-12 against DES-1: Weak (brief has no checklist; rubric counts unstated items as major; selection and confounding limits are stated in the brief). Matrix keeps Moderate pending author or maintainer", as E6 asks. Or set the row to `Weak`.

3. **Non-material, E8 wording. `nodes/DES.md`, the paragraph beginning "*DES-2.* One source specifies and compares an intervention".**
   - Text: "explicit edit boundaries for a coding agent raised strictly acceptable patches from 9 to 18 of 40".
   - Problem: "raised" is causal. The pilot has no test and one run per task, and the authors say they cannot separate boundary roles from better file localisation.
   - Fix: "…was followed by an increase in strictly acceptable patches from 9 to 18 of 40; the authors say the study cannot separate boundary roles from better localisation".

4. **Non-material. `nodes/DES.md`, "written architectural rules often untrue of the code when written (33 of 184 confirmed)" and the intervention row "written rules were often untrue of the code in one study".**
   - Problem: 33 of 184 is 18%, and "often" overstates it.
   - Fix: write "in about one rule in five (33 of 184 confirmed)" in both places.

5. **Non-material. `nodes/DES.md`, "*Measures DES-1 and DES-2 lack.*": "its three rows measure immediate acceptance or the truth of written rules".**
   - Problem: the third row, P-2026-26 (Xia and Miller), is a `Context` row that measures neither of those. It measures line termination by commit class, and the no-review association is not the remedy.
   - Fix: "…its three rows are one pilot of immediate acceptance, one check of written rules, and one source (Xia and Miller) that does not study the remedy."

6. **Non-material. `nodes/DES.md`, DES-1 and DES-2 *System links*, and the system model in `research/hypotheses/register.md`.**
   - Problem: the cards name downstream "Review work" and rework returned to Code and review load. The model has only Design → Code, so the cards state links the model does not carry.
   - Fix: reword the cards to the model's one link ("structure sets the size and risk of later Code work; effects on Review load and DEBT-1 are inferred and not drawn"), or add a diagram link and table row `Design → Review` marked `inferred`.

7. **Non-material, independence. `matrix-main.md` for DES-1, the P-2026-02 row.**
   - Problem: P-2026-02 uses the AIDev dataset (brief: AIDev v3) and shares authors with P-2025-12. One label (`cmu-vasilescu-group`) cannot show both dependences. The implementation record states this. The matrix does not.
   - Effect: none, because there is no `Supports` row.
   - Fix: one sentence in the node text saying P-2026-02 also draws on AIDev and is not independent of P-2026-24, -25 and -27.

8. **Non-material, coverage and records.**
   - (a) P-2025-04 (GitClear) is a `Verified` source that reports structural proxies after the AI period: moved lines 24.65% → 9.47% and clone-containing commits 0.70% → 6.66%. The author added Agarwal and He on the same proxy logic but did not enter or exclude it, and no C1 matrix contains it. The implementation record admits C1 sources were not re-searched.
     - Fix: add a `Cannot distinguish` / `Weak` row for P-2025-04 in DES-1 with its own family label, or record in the implementation record why GitClear is excluded (a descriptive series with no comparison, and the producer sells a product).
   - (b) The pre-registration says "Post hoc changes: None", but the DES-1 expected test type changed from hoop to straw in the node text. The implementation record discloses this.
     - Fix: add a line to the pre-registration's post hoc section naming that change; no criterion in the card changed.
   - (c) The P-2025-12 and P-2026-02 briefs' *Repository locations* sections list only the C1 rows. The DES-1 row is not named there, although the implementation record says both already list the register.
     - Fix: add one bullet to each brief's *Repository locations* naming the DES-1 `Cannot distinguish` row. The `Current use` line and state do not change, because the register is a non-resetting path.

## Notes for other parts (not findings against part C)

- P-2026-19 is `Supports` in REQ-1 and REQ-2 on a neighbour outcome (hidden-test failures), while the DES-1 neighbours (Xia's bug-fix hazard ratio 1.51 and Ghimire's odds ratio 2.6) are `Cannot distinguish` on a similar logic. The briefs decide the directions, and the author followed them. The REQ part reviewer should check the asymmetry.
- Model diversity: the author, raters and reviewers are all Claude-family models. The once-per-cluster check by a human or a non-Claude model is not provided (already disclosed in the implementation record).

**Outcome: Corrections required.** There is no material finding. `Confirmed` is withheld only because the `evidence/SOURCES.md` reading is incomplete. If the author addresses findings 1–8 or answers them, a delta review can follow."
