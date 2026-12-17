# Issue #177 (HUM-3 matrices): independent review, part C

- Reviewer model ID: claude-sonnet-5-5. Author model: claude-fable-5-2. I am not the author. I am the same model as strength rater A, in a new session with no memory of that rating. I disclose this because my E6 resolution below agrees with rater A's value.
- Date: 2026-12-17
- Reviewed head: 540cd22. Base: main 95895fb. Worktree: /tmp/rvh3.
- Part: C, remedy sources P-2026-13, P-2024-03, P-2026-08, P-2026-17 and P-2026-07. The P-2026-12 remedy row belongs to part A.

## Outcome: Corrections required

One finding is material (F1). Every strength and the remedy verdict `Open` re-derive, so no verdict or strength changes.

## What I read

Read in full, from disk:
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `.claude/skills/validator-pitfalls/SKILL.md`
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`
- `evidence/README.md`
- `evidence/SOURCES.md` (both pages, 165 lines)
- `governance/independent-review.md`
- `research/hypotheses/HUM-3/card.md`
- the three `research/hypotheses/HUM-3/matrix-*.md` files and `state.toml`
- the five briefs of my part: P-2026-13, P-2024-03, P-2026-08, P-2026-17, P-2026-07
- the pre-registration record, the implementation record and the work record
- the strength-rating record, nearly all of it. I read it in full except rater A's group 1 and 2 rows and rater B's group 1 and 2 rows for the mechanism and premise sources, which belong to other parts.

Read in part:
- `governance/hypothesis-evaluation.md`. I read all of it: the opening sections, *Evidence matrix*, *Direction and certainty*, *Source strength rubric*, *Derived verdicts* and *Mechanism, test type and system links*, and the sections between them.
- For other briefs (P-2026-09, P-2026-18, P-2026-19, P-2026-29, P-2025-10, P-2025-13) I read only the "Hypothesis cards this source bears on" and "Source strength" sections, to check for omitted rows.

Originals opened myself:
- P-2026-17: /tmp/src/2608.21298/flow.txt, listed in text-paths.txt.
- P-2026-13 (arXiv 2607.08885v1), P-2024-03 (2412.18531v2), P-2026-08 (2602.11925v1) and P-2026-07 (2601.18844v1): I downloaded the arXiv PDFs into /tmp/rvc_src/ and converted them with `pdftotext`.

## Commands and results

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the appendix matches the cards.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests OK.
- RI `verify`: fresh.
- Repository Gate against 95895fb: one error, the placeholder `independent_review`. This is expected and is not a finding.
- E7, `python3 tools/claim_check.py <brief> --source <text>`:
  - P-2026-17, the provided text (SHA-256 17902b374c34d465362b40fca56429a473149eb755e6e156ac2394a1e8c899a8): quotes 11 found, 0 not found; numbers 33 found, 0 not found.
  - P-2026-13, raw `pdftotext` (SHA-256 340b6eaad276de0868ce1e6d884fd0d1e19e3c4acc2e53fa2995e63723b5036f):
    - quotes 14 found, 1 not found. The one miss is "GPT-3.5-turbo and GPT-4", a hyphenation difference. The original reads "GPT4".
    - numbers 44 found, 3 not found. I checked these by hand: 123.0 s and 97.1 s are in the original. The 4.0 confidence value I did not locate, and it does not enter this change.
  - P-2024-03 (SHA-256 d98202533fcdb6685fcd3a5d301696b227b3c88a663a07598ac97e81f464a619): quotes 3 found, 3 not found; numbers 25 found, 0 not found. The three unfound quotes are the brief's paraphrases of the abstract ("73.8% of automated comments were resolved", closure time, "Code review is a widespread practice..."). The original abstract reads "73.8% of automated code review comments were labeled as resolved" and "five hours 52 minutes to eight hours 20 minutes". The figures are correct. The brief is not changed in this PR, so I do not count this as a finding of this change.
  - P-2026-08 (SHA-256 cbf7209b74fbbec388975c17eed8adedd69feb53e0b0d0151b6aed7cdb35b16b): quotes 7 found, 0 not found; numbers 46 found, 2 not found. The two misses (269 and 86) are derived counts.
  - P-2026-07 (SHA-256 34345d8001931a348cba81ae6ad185e1eb163255a218a92cb4cba387c9c6c535): quotes 7 found, 0 not found; numbers 59 found, 0 not found.
- Card figures checked against the originals:
  - Kaufman: 94.3, 114.5, 105.3, 109.6 and 111.8 s (p = 0.022). The original prints no intervals or standard errors.
  - Cihan: 73.8%, and closure time from 5 h 52 min to 8 h 20 min. Per project, the three projects go up, down and unchanged.
  - Crupi: 45 of 447 (10%) and 103 (23%).
  - Broccia: about 8% F1, overlapping intervals, and no credible time difference. Lines 809–810 and 870–871 of the text.
  - Du: LLM4PFA false-alarm reduction 0.94–0.98 and recall 0.75–0.88.
  All card figures are correct.

## Rows, strength and direction (items 1 and 2)

I re-derived each strength from the rubric and the E3 caps, applying "unstated counts as `Major concern`" literally.

| Row | Direction in matrix | My derived strength | Matrix and raters |
| --- | --- | --- | --- |
| P-2026-13 | Cannot distinguish | Weak (see E6 resolution) | Weak; raters Weak and Moderate |
| P-2024-03 | Cannot distinguish | Weak | Weak; both raters Weak |
| P-2026-08 | Cannot distinguish | Weak | Weak; both raters Weak |
| P-2026-17 | Cannot distinguish | Weak | Weak; both raters Weak |
| P-2026-07 | Cannot distinguish | Weak | Weak; both raters Weak |

- **P-2024-03.** It is an unadjusted before/after t-test at one firm. Selection and confounding are both major (no adjustment, seasonality named as a threat, the three projects diverge). Fit is a neighbour. The result is Weak.
- **P-2026-08.** It is an observational comparison with no intervention. Precision is a major concern (no uncertainty reported), selection is major (292 of 739 comments discarded) and measurement is subjective. Fit is a neighbour. A neighbour outcome without a would-be-Strong design gives Weak under rule 3.
- **P-2026-17.** The brief's own checklist gives two major concerns (confounding through carryover and period tied to document; precision). That removes the would-be-Strong route, so the result is Weak. The original confirms the carryover and the overlapping intervals.
- **P-2026-07.** Conflict of interest is major (four authors wrote LLM4PFA, the best technique evaluated, on Tencent data). Label reliability and precision are unstated, so major. The E3 cap does not formally apply because Tencent is not selling to the data's users. The result is Weak either way.
- **Recorded values.** The rating record exists, and the matrix carries the agreed value or the more cautious one for all five rows. Rater A and rater B agree on Weak for four of the five rows.
- **Families.** The families are distinct: `kaufman-assertion-study`, `beko-case-study`, `usi-review-comparison`, `broccia-inspection-experiment` and `tencent-alarm-triage`. They match the labels used in REV-1, REV-2, TST-2 and REQ-1.
- **Omitted rows.** I checked the registered `Verified` sources P-2026-09, P-2026-18, P-2026-19, P-2026-29, P-2025-10, P-2025-13 and P-2025-01. None is a required row, because none measures a receiver-side intake with a remedy. P-2026-18 (executable contract and tests, detection 63.2% against 53.4%) and P-2026-09 (versions V3 and V4 changed validation and review workflows, with lower validation issue load) are the nearest. Either would be `Cannot distinguish` at `Weak` and would not change the verdict. See F4.

## Judgement on entering P-2026-08 and P-2026-17 as Cannot distinguish rather than Weakens (item 2, specific question)

- **Inside the remedy matrix the standard is uniform.** The favourable rows (P-2026-07 with 94–98% false alarms removed; Cihan's 73.8% of comments resolved) and the contrary rows are all `Cannot distinguish`.
- **P-2026-17.** The entry is sound. There is no comparison with the unchanged AI-assisted workflow. The inspected documents were not produced by AI. The detection difference has overlapping intervals, and a nonsignificant result is not a `Weakens`. This is also how REQ-1 enters the same source (`Cannot distinguish`, `Weak`).
- **P-2026-08.** The entry is defensible. The study measures the tool's agreement with human comments, with no receiver, no intake time and no comparator.
- **Neither entry changes the verdict.** A `Weakens` row at `Weak` is not material under E1, so the verdict is `Open` either way.
- **The stated reason is not sound, and the standard is not applied across the card's matrices.**
  - The card gives "neighbours in the pre-registered scope" as the reason. That neighbour list is not in the card as it stood at 95895fb. It was written in the retrospective record with all six sources already known (F1).
  - The premise matrix enters P-2026-12 as `Supports` although its two measures (pull requests per reviewer, and size) are each listed as neighbours in the same record. Part A's reviewer should judge that row. It is a different standard from the one used to withhold `Weakens` here.
  - The card text says the two rows "point against this remedy", while the matrix and gap map show 0 Weakens. The contrary reading stays visible in the prose only.

## E6 resolution: P-2026-13 | HUM-3 remedy (Weak against Moderate)

I choose **Weak**. This is the value the matrix carries. My reasons differ from rater A's.

- **Why not Moderate.** Moderate through rule 2 needs a design that "would be Strong": randomised or quasi-experimental, no major concern, reported uncertainty, with only the fit indirect.
- **The reason I do not rely on.** Rater A counted "random assignment is not stated" as a major concern. That is not an item of the rubric's concern list. The study is a controlled, counterbalanced within-participant experiment ("stimuli were balanced within and across participants", lines 282 and 407–409 of my text). I do not rely on that reason.
- **The reason I do rely on.** Precision. The pre-registered comment contrast (RQ2, p > 0.1) and the response times are reported only as p-values, odds ratios and bare estimated marginal means. The original prints no confidence interval or standard error. The result that matters here is a null, and the width of its uncertainty is unstated. Under "missing or unstated counts as `Major concern`" that is a major concern on precision, so Strong's "reported uncertainty" is not met and Moderate is unavailable.
- **Supporting facts.** Fit is indirect: lab judgement accuracy and response time on single HumanEval assertions are neighbours of intake time with later detection. The original states replication artifacts are included (line 465), so transparency is not the source of the difference.
- **Effect on the matrix.** The row is `Cannot distinguish`, so the value does not enter the derivation.
- **A caution.** If the row were ever re-entered as `Weakens`, as in REV-2, Moderate versus Weak would then decide the verdict. The reasons above would have to be re-examined at that point.

## Rating record as a basis for the rating runs (item 2)

The record is an acceptable basis, with disclosed limits.

- It files rater output for the second run only. The first run exists only as the author's recollection, and the record rightly says it is not rating evidence.
- The raters were blind in both runs. The author's knowledge of the first run does not breach that.
- Both runs gave the cautious value for the three flips. Three of 18 pairs changed between runs, which the record discloses.
- For my five rows, the four non-Kaufman rows are Weak in both runs. They hold independently of the instability.
- Weakness (F2): the record's *Limits* section omits that the "neighbour" lists given to the raters were written by the author with the sources known. Those lists drive the fit judgement in every rater reason. For my rows this changes no strength except possibly P-2026-13's.

## Assessment line and derived verdict (item 3)

- The line is `direction: Open · certainty: Not assessed · derived: yes`.
- All six rows are `Cannot distinguish`, so there is no `Supports` row and no material `Weakens` row. E1 derives `Open`, and the label says `Open`.
- E4 and E5 do not apply to an unassessed `Open` matrix. The verdict stands.

## Card text, summary row and gap map (items 4 and 5)

- The Remedy paragraph and its method fields are consistent with the `Open` verdict. They say "none available" and "every row `Cannot distinguish`".
- The summary row is correct: `Open`, `Open`, `Not assessed`, `—`, `—`, 0 supporting families, `None available`.
- The gap-map row is correct: `0 / 0 / 6`, matching six `Cannot distinguish` rows. The route is stated.
- The register check passes, and the appendix matches. Wording is calibrated (E8). I found no "no effect" for a nonsignificant result.

## Findings

1. **F1, material. The card and the pre-registration record misstate which criteria were fixed before the results.**
   - Location: `research/hypotheses/HUM-3/card.md` lines 233–235: "Agreement with human comments and detection of seeded smells are neighbours in the pre-registered scope, which is why the Crupi and Broccia rows are not entered as `Weakens`."
   - Location: `governance/reviews/issue-177-2026-12-17-hum3-preregistration.md` line 5, "add no condition that the card does not state", and line 50, "None at the time of writing." under *Post hoc changes*.
   - Problem: the "Neighbours:" lists (lines 15, 28 and 41) are not in the card at 95895fb. I checked `git show 95895fb:research/hypotheses/HUM-3/card.md`. The remedy list names exactly the outcomes of the six sources already known (agreement with human recommendations, comment resolution, closure time, alarm volume removed with recall, detection of seeded defects). The list was therefore written after the results were seen. It is then used to withhold `Weakens` from contrary rows, and the premise matrix's `post hoc: none` inherits the claim (a part A matter).
   - Fix 1: in the pre-registration record, replace line 50 with: "The 'Neighbours' lists in the three parts were written after the results of the sources named above were known; they are not in the card. They are a post hoc judgement, not a pre-registered condition." Also delete "and add no condition that the card does not state" from line 5.
   - Fix 2: replace the card sentence at lines 233–235 with: "Neither study compares the receiver with and without the tool against the unchanged AI-assisted workflow on intake time with later detection: Crupi measures the tool's agreement with human comments, with no receiver and no time, and Broccia's comparison is unassisted inspection of a document not produced by AI, with overlapping intervals. The rows are therefore `Cannot distinguish`. The neighbour list in the retrospective record was written after the results were known. A `Weakens` entry at `Weak` would not change the verdict."
   - Fix 3: tell part A's reviewer, so the premise matrix's `post hoc: none` line is judged against the same fact.

2. **F2, non-material.** `governance/reviews/issue-177-2026-12-17-hum3-strength-rating.md`, *Limits* (line 25 onward) omits the point in F1 as it affects the blind rating. Fix: add to *Limits*: "The pre-registration given to the raters contained neighbour lists the author wrote with the sources known; the raters' fit judgements follow those lists. Only P-2026-13's strength depends on fit."

3. **F3, non-material.** `research/hypotheses/HUM-3/card.md`, lines 219–235 (the Remedy paragraph, AI tools for the receiving role). The Crupi and Du sentences give only one side, so the card is not symmetric.
   - Crupi: add "about 43% of the 269 sampled additional comments were meaningful, and the authors treat the tool as an addition to human review, not a replacement".
   - Du: add "(the authors' own technique LLM4PFA; the other hybrid reached 0.84–0.96) with recall below the firm's 90% threshold".
   - Broccia: the sentence "none measures the receiver's intake time with later understanding, detection or ownership" understates Broccia, which measures inspection time and same-session detection. Change to "none measures later understanding, detection or ownership; Broccia measures inspection time and same-session detection".

4. **F4, non-material.** `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md`, *Considered and not entered*. Add P-2026-18 (nearest to "automated tests or checks before handoff") and P-2026-09 (a V3/V4 review and validation workflow change with lower issue load) with the reason they are not rows. Alternatively enter both as `Cannot distinguish` / `Weak`, with the vendor or developer-authored cap noted.

5. **F5, non-material, outside this change.** The P-2024-03 brief's "verbatim checks against the abstract" are paraphrases, per E7. Three of its six quotes are not found. Correct them at the brief's next change.

## Sample of other uses checked

- The HUM-3 summary and gap-map rows for the premise and mechanism (counts 1/0/3 and 0/0/8 match the matrices).
- The method fields for all three parts.
- The CHANGELOG and memory entries.
- The register introduction sentence.
- The work-record surfaces.

I found no defect in these beyond the F1 dependency noted above.

## Unresolved

The model-diversity check (a human or a non-Claude model) is not provided. The author, the raters and I are all in the Claude family.
