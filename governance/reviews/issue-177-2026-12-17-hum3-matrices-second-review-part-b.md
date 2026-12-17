# Issue #177 (HUM-3 matrices): second independent review, part B

Reviewer model: claude-sonnet-5-5 (a fresh session; the first-round reviewer and blind rater A used the same model ID). Author model per the records: claude-fable-5-2. These differ. Every model involved is Claude-family, so this is not a model-diversity check.
Date: 2026-12-17. Reviewed head: ab8ba54 (base 95895fb), read-only worktree /tmp/rvh3b.
Part B covers P-2025-02, P-2026-05, P-2026-14 and P-2026-15. That means the last four rows of `research/hypotheses/HUM-3/matrix-mechanism.md`, the mechanism assessment line and verdict, the mechanism rows of the summary of findings and gap map, the 'Self-check' and 'Against a simple reading' bullets, and the mechanism method fields. P-2023-03 and P-2026-10, cited in the new Self-check text, are also checked.

## Outcome: Corrections required

The four rows, the `Open` verdict, the strengths and the register rows hold up. All six first-round findings of this part are applied, but two of the applied corrections are not clean.

- There is one material finding (F1). The sentence added to show the null and mixed learning studies misstates the P-2023-03 result and leaves out counter-details its brief flags.
- There are six non-material findings.
- This is the second `Corrections required` round on this change, since round one returned that outcome for parts B and C. Under `governance/independent-review.md` (round limit), the maintainer decides how to proceed.

## What I read

Read in full from disk:
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md` and `.claude/skills/validator-pitfalls/SKILL.md`.
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md` (164 lines) and `governance/independent-review.md`.
- `research/hypotheses/HUM-3/card.md` (322 lines) and the three `matrix-*.md` files.
- The briefs of P-2025-02 (429 lines), P-2026-05 (376), P-2026-14 (306) and P-2026-15 (256), first line to last.
- The briefs of P-2023-03 (253) and P-2026-10 (237), first line to last.
- The preregistration record, the implementation record and the first-round part B report.
- The corrections diff `540cd22..ab8ba54` for `research/hypotheses/`, `CHANGELOG.md`, `governance/memory.md` and the work record.

Read in part:
- `governance/hypothesis-evaluation.md`, lines 255–698 only. This covers the vocabulary, *Direction and certainty*, *Evidence matrix*, *Source strength rubric*, *Derived verdicts* and *Mechanism, test type and system links*. Lines 1–254 and 699 onward were not read.
- The strength-rating record. I read the intro, all of rater A's table and reading statements, rater B's rows for my four pairs, and the agreement and disagreement sections. I did not read rater B's other rows or rater B's reading statements.
- The P-2025-01 brief, as asked. I read lines 118–186 (design, findings, limits, repository use) and grepped the rest, which is checkpoint history. The reading is partial.
- The P-2026-11 brief, lines 40–125 only.
- The briefs of P-2025-13, P-2026-13, P-2026-17 and P-2025-19, by grep of their hypothesis-bearing lines only.
- I did not read the part A and part C reports or the other parts' rows.

Originals:
- `/tmp/rvfvsrc/texts/text-paths.txt` lists no text for any of my six sources. `tools/claim_check.py` was **not checked** (E7). It cannot run without a plain-text original, and no pass is claimed.
- I made three WebFetch reads: arXiv HTML for P-2025-01 (2507.09089v2) and P-2026-14 (2607.26375v1), and the abstract page of P-2026-10. These are helper-model readings of cached copies, not byte-level, so they stay unresolved leads. They are used only in F5 and in the P-2025-01 screening check, and are labelled there.
- I could not open any original of my four rows byte-level. Every figure below was checked against the brief only, except where stated.

Commands run in /tmp/rvh3b, all clean:
- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the register matches `research/hypotheses/`.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests OK.
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: fresh.
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 95895fb --head HEAD`: passed.
- Arithmetic by script: 124.89 / 83.08 = 1.503 and 144.79 / 103.56 = 1.398 (P-2026-14 line counts). P-2023-03 immediate point differences (Codex minus Baseline) are −1.6, +0.4 and +7.3 points for authoring, modification and multiple choice. The one-week differences are +9.3, +12.7 and +9.5 points. P-2026-11 post-test means differ by 0.95 points (5.70 against 4.75).

## Findings

**F1 (material). The P-2023-03 sentence misstates the immediate results and omits the counter-details its brief flags.**
- Location: `research/hypotheses/HUM-3/card.md`, bullet beginning "Two registered studies of learning with AI assistance did not find a clear later difference". It was added in this round to resolve first-round F1. The same sentence is the basis of the implementation record's "Named by the first review and not entered" entry.
- Text: "young novices' unaided tests, immediately and after one week, were not significantly different with a code generator, with point estimates in its favour."
- Problem:
  - The brief (§5, "Directly observed findings") gives the immediate post-test as authoring 61.3% (Codex) against 62.9% (Baseline), modification 59.7% against 59.3%, and multiple choice 49.3% against 42.0%.
  - Codex is lower on authoring and level on modification, so the immediate point estimates are not "in its favour". Only the one-week estimates favour Codex on all three tests.
  - The brief itself flags a counter-detail. At one week, errors per authoring task were higher with Codex (1.58 against 0.99, p = .042), and modification errors were "slightly higher". The card omits both.
  - The sentence is the author's only treatment of the null evidence. It reads that evidence as uniformly favourable to AI. That is the one-sidedness that made the first-round finding material, now reversed in direction. The brief's own repository-interpretation sentence ("point estimates favouring the Codex group") has the same looseness. The card should follow the brief's numbers, not that sentence.
  - The P-2026-10 sentence is accurate to the brief (relative change p_adj = .054, absolute p_adj = .529, human-pair comparator). It does not say the retest-change gap mostly reflects the AI arm's higher first-session score (−4.79 − 14.09 = −18.88, brief "Derived calculations"). It also omits n = 22 and that the same tasks were retested.
  - The verdict is unaffected: the part is `Open` either way.
- Exact fix: replace the whole bullet with the text below. It also covers F2's missing source, P-2026-11:

> - Three registered studies of learning with AI assistance found no clear later difference or an imprecise one, and none varies volume. In Kazemitabaar et al. (P-2023-03) young novices' unaided tests were not significantly different with a code generator: the one-week point estimates favour it on all three tests (authoring 59.1% against 49.8%), the immediate ones are mixed (authoring 61.3% against 62.9%, multiple choice 49.3% against 42.0%), and errors per authoring task at one week were higher with it (1.58 against 0.99, p = .042). In Gardella et al. (P-2026-10; 22 novices, the same tasks retested, a human-pair comparator) the one-week retest change was worse with Copilot (marginally significant after adjustment, p = .054), mostly because the first-session score was higher with it, and the absolute retest difference was imprecise (adjusted p = .529). In Singh et al. (P-2026-11; one graduate course, hints written with deferred or on-demand AI) the post-test difference was not significant (p = .18; on-demand AI group's mean lowest, 4.75 against 5.70 without AI), with 35 of 97 post-tests missing. Neither is a matrix row; the implementation record says why.

(Change the last clause to match whichever F2 option is taken, and name all three.)

**F2 (non-material). The reason given for not entering P-2023-03 and P-2026-10 does not distinguish them from the rows that are entered, and P-2026-11 is missing.**
- Location: the implementation record, "Named by the first review and not entered", first bullet. Also the card bullet cited in F1.
- Problem:
  - The record says P-2023-03 and P-2026-10 "do not vary or measure volume per receiver". The same record, under "Directions → Mechanism", gives exactly that reason for P-2026-05, P-2026-14 and P-2026-15, which are entered as `Cannot distinguish` rows.
  - The pre-registered neighbour ("understanding after AI-assisted work without a volume measure") fits all five studies equally.
  - The matrix therefore shows only the three adverse studies, and the two nulls appear in prose. This is a selection asymmetry in the formal inspection surface. It is disclosed, so it is not material.
  - P-2026-11 (Singh; `Verified`) is a third registered null study of later learning with AI assistance. Its brief's HUM-1 line is "Context (null, imprecise)", with the on-demand AI mean lowest. It is named nowhere in the card or the record. The card's count "Two registered studies" is therefore wrong for registered sources.
  - Also checked and not a row for this part: P-2025-19 (the brief says it does not measure understanding), P-2025-13 (perceived understanding only), P-2026-13 (remedy row only) and P-2026-17 (remedy row).
- Exact fix, either:
  - (a) enter P-2023-03, P-2026-10 and P-2026-11 as `Cannot distinguish` rows. Use independence families `kazemitabaar-novice-rct`, `gardella-pairing-study` and one for Singh. Give them a blind double rating (E6) and add it to the rating record. Update the gap-map count from 0 / 0 / 8 to 0 / 0 / 11.
  - (b) keep them out of the matrix, and replace the record's reason with the true one: "they fit the same pre-registered neighbour as the three rows entered; they are reported in the card and entered at the AC-6 matrix update after a blind rating". List P-2026-11 beside the other two.

**F3 (non-material). The P-2026-14 clause omits two null results inside the same source.**
- Location: `card.md`, Self-check bullet: "lower comprehension of one's own code with an editing agent than with a restricted chatbot (P-2026-14)".
- Problem: the brief records that the deficit holds for three of four question types. Change questions are null (agent 0.741, chatbot 0.750, p = 0.916). The extension-task total effect is also null (0.038, p = .712), with offsetting paths. The self-check sentence is the card's account of "later independent understanding", and ability to change the system is part of the ownership function.
- Exact fix: after "restricted chatbot (P-2026-14)" insert "on three of four question types, with no difference on questions about changing the code and no total difference in a later extension task".

**F4 (non-material). The P-2026-15 clause omits the decay null.**
- Location: `card.md`, Self-check bullet: "lower cued recall immediately and at 48 hours (P-2026-15, the pseudo-randomised one)".
- Problem: the mechanism predicts lower later understanding. The brief records no detected difference in loss over 48 hours (group × time p = .391, not an equivalence test). The deficit is already present at the immediate test.
- Exact fix: append "; no difference in the loss between the two tests was detected (p = .391, not an equivalence test)".

**F5 (non-material, unresolved, verdict-sensitive). The P-2026-14 brief may omit an exploratory within-arm association between code volume and comprehension.**
- Location: `card.md` ("None varies the volume of generated content accepted per unit of time"; "No registered source measures comprehension rate or active checking time against volume per receiver"), and the P-2026-14 brief, "Directly observed findings".
- Problem:
  - My helper-model view of the arXiv HTML (not byte-level, not validated) quotes §5.3 takeaway 3: "Users with JS code of fewer lines, comments, and volume had higher comprehension (Figure 8)". The same view says this is a regression among agent users only and exploratory, with coefficients in a figure it could not read.
  - The brief records the Table 5–6 line counts (1.50 times in the initial task) but not this analysis.
  - If the original confirms it, it is a weak, exploratory comprehension-against-volume observation in the self-check handoff. That would make the card's "no registered source measures … against volume" too strong. It would also raise the direction question for the P-2026-14 row (`Cannot distinguish` or `Supports` at `Weak`).
  - Under E1, a `Supports` row at any strength with no contrary row derives `Provisional support`, so this one question could move the mechanism off `Open`.
  - I do not claim it should: the analysis is exploratory, within one arm, n about 27, and its fit to the pre-registered exposure is doubtful. It cannot be settled from the repository.
- Exact fix: add to the implementation record's "Considered and not entered" (or to the AC-6 list) "P-2026-14 §5.3 and Figure 8 (exploratory regression of comprehension on final-code size among agent users): read the original, record it in the brief at its next change, and if it stands, decide direction and strength through E6." Meanwhile, in the card change "No registered source measures" to "No registered brief records a measure of".

**F6 (non-material). One source has opposite directions in two matrices without the card saying why.**
- Location: `card.md`, 'Against a simple reading' bullet, and `research/hypotheses/REV-1/matrix-demand-capacity-mechanism.md`.
- Problem: P-2025-02 is `Weakens` / `Weak` in the REV-1 mechanism matrix and `Cannot distinguish` / `Weak` here. I judge `Cannot distinguish` defensible, because HUM-3's asymmetry is between AI generation time and human comprehension time, not between human scoring time and human implementation time. A `Weakens` row at `Weak` would not change the `Open` derivation. The card gives that reason but does not say that REV-1 reads the same observation differently.
- Exact fix: append to the bullet "REV-1 counts the same exercise as `Weakens` because its claim concerns checking time against task time; this card's claim does not."

**F7 (non-material). The family label `bergh-novice-rct` carries the "RCT" overstatement that first-round F2 removed from the prose.**
- Location: `matrix-mechanism.md`, row P-2026-15 (a label shared with the COD-1 and REV-1 matrices).
- Problem: the P-2026-15 brief says "pseudo-randomly assigned (§3.3)".
- Exact fix: leave the label, since a family label must match across matrices. Rename it consistently in a later cluster change, or note it in the implementation record.

## First-round findings of part B

| First-round finding | Status |
| --- | --- |
| F1 (material): null and mixed results not shown | Partly resolved. The card now reports P-2023-03 and P-2026-10, and the implementation record lists them. The sentence is inaccurate for P-2023-03 and incomplete, and P-2026-11 is missing (this round's F1, F2). |
| F2: "Three randomised studies" overstates P-2026-15 | Resolved in the prose. The card now says "Two randomised studies and one pseudo-randomised classroom experiment". The family label is unchanged (F7). |
| F3: "None varies or measures volume" | Resolved. The card now says "None varies"; it adds about 1.5 times as many lines (the brief's 124.89 / 83.08, in the JavaScript file, initial task) and the 0.615 (n = 6) against 0.777 (n = 7) comparison. Both match the brief. My helper-model view of the original shows the same n and means. See F5 for what the brief omits. |
| F4: P-2025-01 screening statement | Resolved in the implementation record. See below. |
| F5: size caveat of the P-2025-02 exercise | Resolved: "five issues in one repository, scored by hand and compared with human completion time". It matches the brief (App. C.2). |
| F6: populations | Resolved: "in short sessions with students, novices or online participants". It matches the briefs (P-2026-05 online platform; P-2026-14 CS students; P-2026-15 undergraduates). |

## Checks that passed

1. **Directions.** All four rows are `Cannot distinguish`. I agree.
   - P-2026-05, P-2026-14 and P-2026-15 measure immediate or 48-hour understanding after AI-assisted work. None varies or measures volume or checking time, and HUM-1 predicts the same results.
   - P-2025-02 measures time to score against human completion time.
   - The question I weighed most is whether any of these should be `Supports`. For the three learning studies I decided not, because the pre-registered prediction needs a volume or checking-depth link they lack. F5 is the one open qualification.
2. **Independence families** `metr-horizon`, `shen-tamkin-rct`, `balepur-comprehension-rct` and `bergh-novice-rct` are separate data and authors. The P-2026-14 brief notes only a shared author with P-2025-13, which is not in this matrix. Anthropic's own summary of Shen–Tamkin (same research family) is not a row.
3. **Strength.** I re-derived each row from the rubric, applying "unstated counts as `Major concern`". Each is `Weak`, and the matrix carries `Weak`.
   - P-2025-02 has a descriptive five-issue scoring exercise, indirect fit, and unstated funding and selection. Rule 3.
   - P-2026-05 has a randomised design with indirect fit and a major transparency concern: no participant-level quiz outcomes, an inaccessible preregistration and inconsistent supplementary counts. Rule 3.
   - P-2026-14 has a randomised design with indirect fit. Arm sizes and data or code availability are unstated, so there are two major concerns. Rule 3.
   - P-2026-15 has pseudo-random assignment, indirect fit and unstated data availability. Rule 3.
   - No E3 cap applies: METR is not a vendor running its own users' data, and the Anthropic, NSF and Google.org links do not promote a product.
   - Both raters give `Weak` for all four pairs (record rows 47–50 and 90–93).
4. **Assessment line and verdict.** `direction: Open · certainty: Not assessed · derived: yes` is the correct form. E1 gives `Open`: no `Supports` row and no material `Weakens` row. An unassessed `Open` matrix needs no pre-registration line, and the validator agrees.
5. **Summary row and gap-map row.** The summary row (`Open`, `Open`, `Not assessed`, `—`, `—`, 0 families, `None available`) matches the matrix. The gap-map count 0 / 0 / 8 equals the eight `Cannot distinguish` rows. The built appendix matches. The mechanism method fields are consistent with the verdict. E8: no E8 verb names a HUM-3 sentence at a certainty above `Open`.
6. **Figures traced to briefs:**
   - P-2026-05: lower immediate unassisted quiz performance.
   - P-2026-14: lower comprehension against a restricted chatbot; 1.50 times the lines; 0.615 (n = 6) and 0.777 (n = 7).
   - P-2026-15: lower cued recall immediately and at 48 hours.
   - P-2025-02: five issues, one repository, scoring faster than completing.
   - P-2026-10: p = .054 and p = .529.
   - The P-2023-03 sentence fails this check, as in F1.
7. **Screening statement for P-2025-01** (partial reading, as asked). "Its brief records no measure of checking time" is true of the brief. The brief records active implementation time before and after review, and a sensitivity check using screen-recorded time. It lists "review-load redistribution" as not established.
   - My helper-model view of the original (unverified) matches the first reviewer's report. It shows Table 1 entries "9% of time spent reviewing/cleaning AI outputs" (App. C.1.4) and "4% of time waiting on AI generations" (App. C.2.9).
   - It also shows "47% more lines of code per forecasted hour" (App. C.2.3). It saw no measure that scales checking time to volume. The full breakdown is in a figure and the page was truncated.
   - The record's added caveat, with the follow-up to check the original, is adequate.
8. **States.** Nothing in this part changes a source state. The four briefs are `Verified` and in sync with the registry, and the register is already in each source's `Current use`.
9. **Sample for the full check.** No part B use is load-bearing, because the part is `Open`. I checked all four rows, every added sentence in the Self-check and 'Against a simple reading' bullets, the mechanism method fields, the summary and gap-map rows, and the P-2025-01 screening statement. That is every use in my part.

## E6 resolution

No pair in part B disagrees: all four are `Weak` from rater A (claude-sonnet-5-5) and rater B (claude-opus-5-5), so I make no choice. I re-derived each as `Weak` independently (check 3).

On the record's account of the two runs: the author's note says that in the first run every pair other than three was `Weak` from both raters, which includes all four of mine. Run instability therefore does not touch part B, and the second-run table is an acceptable basis for these rows.

I did not review the two resolved differences (P-2026-12 premise and P-2026-13 remedy), which are in parts A and C. The raters' reading statements for P-2025-02 and the rest are in the record. One limitation applies: rater A and this reviewer are the same model ID.

## Outcome

**Corrections required.** F1 (material) must be corrected, and F2 to F7 addressed or declined with a reason. Because this is the second `Corrections required` round on the change, the maintainer decides how to proceed, as the round limit in `governance/independent-review.md` provides.

Files used:
- /tmp/rvh3b/research/hypotheses/HUM-3/card.md
- /tmp/rvh3b/research/hypotheses/HUM-3/matrix-mechanism.md
- /tmp/rvh3b/research/hypotheses/register.md
- /tmp/rvh3b/evidence/primary/2025-metr-task-horizon.md
- /tmp/rvh3b/evidence/primary/2026-ai-impacts-skill-formation.md
- /tmp/rvh3b/evidence/primary/2026-balepur-agent-comprehension.md
- /tmp/rvh3b/evidence/primary/2026-bergh-chatgpt-retention-ownership.md
- /tmp/rvh3b/evidence/primary/2023-kazemitabaar-novice-code-generators.md
- /tmp/rvh3b/evidence/primary/2026-gardella-pair-programming-retention.md
- /tmp/rvh3b/evidence/primary/2025-metr-experienced-developer-productivity.md
- /tmp/rvh3b/evidence/primary/2026-singh-deferred-ai-hints.md
- /tmp/rvh3b/governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md
- /tmp/rvh3b/governance/reviews/issue-177-2026-12-17-hum3-strength-rating.md
- /tmp/rvh3b/governance/reviews/issue-177-2026-12-17-hum3-preregistration.md
- /tmp/rvh3b/governance/reviews/issue-177-2026-12-17-hum3-matrices-review-part-b.md
