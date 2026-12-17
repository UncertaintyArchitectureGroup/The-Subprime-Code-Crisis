# Issue #177 (HUM-3 matrices): independent review, part B

Reviewer model: claude-sonnet-5-5. Author model (per the records): claude-fable-5-2. These differ.
Date: 2026-12-17. Reviewed head: 540cd22 (base 95895fb). Worktree: /tmp/rvh3, read-only.
Part B covers the self-check sources P-2025-02, P-2026-05, P-2026-14 and P-2026-15. That means the last four rows of `research/hypotheses/HUM-3/matrix-mechanism.md`, the mechanism assessment line and verdict, the mechanism rows of the summary of findings and gap map, and the card text for the self-check bullets and the mechanism method fields.

## Outcome: Corrections required

Part B has one material finding (F1) and five non-material findings. The four rows, their strengths, the `Open` verdict and the register rows hold up. The material problem is that the self-check evidence is presented one-sidedly.

## What I read

Read in full, from disk:
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `.claude/skills/validator-pitfalls/SKILL.md`
- `AGENTS.md` (511 lines)
- `DOCTRINE.md`
- `GLOSSARY.md`
- `evidence/README.md`
- `evidence/SOURCES.md` (164 lines)
- `governance/independent-review.md`
- `research/hypotheses/HUM-3/card.md` and the three `matrix-*.md` files
- the full briefs of P-2025-02 (429 lines), P-2026-05 (376), P-2026-14 (306) and P-2026-15 (256)
- the brief of P-2025-01 (186 lines), read in full, although the task called that reading partial
- `issue-177-2026-12-17-hum3-preregistration.md` and `issue-177-2026-12-17-hum3-matrices-implementation.md`
- the diff of `research/hypotheses/register.md`

Read in part:
- `governance/hypothesis-evaluation.md`: lines 1–80 and 255–699. This covers *Direction and certainty*, *Evidence matrix*, *Source strength rubric*, *Derived verdicts* and *Mechanism, test type and system links*. I did not read the rest.
- `issue-177-2026-12-17-hum3-strength-rating.md`: the first output was truncated. I read the intro, all of rater A's table and reading statements, the agreement and disagreement sections, and rater B's rows and reading statements for my four pairs only (by grep). I did not read rater B's other rows.
- The briefs of P-2023-03 and P-2026-10 were read only by grep, for their HUM-1 bearing lines and retention findings.

Originals:
- I had no text copies for my four sources (`text-paths.txt` lists none of them).
- I made WebFetch reads of arXiv pages. They are helper-model readings of cached copies (retrieved dates before the paper dates in one case), so they are not byte-level and I treat them as unverified leads.
- `tools/claim_check.py`: not checked. There is no plain-text copy of any of the four originals.
- E6 resolution: none is needed. All four of my pairs are `Weak` from both raters, with no disagreement.

Commands run in /tmp/rvh3:
- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: matches.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests OK.
- RI `verify`: fresh.
- I did not run the Repository Gate. The work record's `independent_review` placeholder is expected to fail it.

## Findings

**F1 (material). The self-check evidence is presented one-sidedly: null and mixed rows on later understanding are omitted without disclosure.**
- Location: `research/hypotheses/HUM-3/card.md`, the "Self-check." bullet ("Three randomised studies find lower understanding of one's own AI-assisted work …"). Also `research/hypotheses/HUM-3/matrix-mechanism.md` and the "Considered and not entered" paragraph of `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md`.
- Problem:
  - The mechanism part predicts lower later independent understanding.
  - Registered `Verified` briefs report the same outcome type with null or imprecise results:
    - P-2023-03 (`2023-kazemitabaar-novice-code-generators.md`): unaided immediate and one-week retention were not significantly different. Its brief's HUM-1 line is "Weakens (within scope, imprecise)".
    - P-2026-10 (`2026-gardella-pair-programming-retention.md`): the one-week absolute retest difference was imprecise (p_adj = .529). Its brief's HUM-1 line is "Mixed (imprecise)".
  - Both already appear as `Cannot distinguish` / `Weak` rows in COD-1.
  - Neither is in the HUM-3 mechanism matrix, named in the card, or listed under "Considered and not entered". That list names only P-2025-01, P-2025-10, P-2026-24 and P-2026-25.
  - Only the adverse randomised results are shown, so a reader sees uniformly adverse self-check evidence.
  - P-2026-13 (Kaufman) is a `Cannot distinguish` row in REV-1 and TST-1 on programmers' ability to check LLM output. It is entered for HUM-3 in the remedy matrix only. Its absence from the mechanism matrix is also unexplained.
  - The verdict stays `Open` either way. The defect is selective visibility of contrary or null evidence (Constitution 5; reviewer standard on omitted contrary sources).
- Exact fix. Either:
  - (a) add P-2023-03, P-2026-10 and, if judged to fit, P-2026-13 as mechanism rows with a direction and independence family. The new pairs need blind double rating (E6) and an update of the rating record, the row counts in the gap map (0 / 0 / 8 becomes 0 / 0 / 8+n) and the summary row; or
  - (b) keep them out of the matrix, but add to the Self-check bullet a sentence such as "Two registered studies of learning with AI found no significant or no clear later difference: P-2023-03 (unaided tests including one week, not significant) and P-2026-10 (one-week retest, imprecise); neither varies volume", and add both, with the reason for non-entry, to "Considered and not entered" in the implementation record.
- Either route needs the implementation record corrected. I accept either.

**F2 (non-material). "Three randomised studies" overstates P-2026-15.**
- Location: `card.md`, the Self-check bullet.
- Problem: the P-2026-15 brief says "pseudo-randomly assigned (§3.3)" to balance gender. The strength-rating record itself calls it "a weaker comparison than randomised". The family label `bergh-novice-rct` carries the same overstatement.
- Fix: write "Two randomised studies and one pseudo-randomised classroom experiment (P-2026-15) find …".

**F3 (non-material). The card says "None varies or measures the volume of generated content accepted per unit of time".**
- Location: `card.md`, the Self-check bullet.
- Problem: the P-2026-14 brief (Tables 5–6) reports final-code size, with lines 124.89 against 83.08 (about 1.5 times) in the agent arm. This confounds volume with who writes the code, and per-time figures were not read. The brief also reports an exploratory comprehension difference of 0.615 (auto-accepted edits, n = 6) against 0.777 (file by file, n = 7). That difference is a checking-depth proxy, relevant to "checks less deeply". I saw it in the brief and in a helper-model reading of the PDF (Table 2). Withholding `Supports` for it is defensible because it is exploratory and tiny, but the card should not say nothing was measured.
- Fix: replace the sentence with "None varies the volume of generated content accepted per unit of time. P-2026-14 reports about 1.5 times as many lines in the agent arm's final code, confounded with who wrote it, and an exploratory comprehension difference between auto-accepted and file-by-file edits (0.615, n = 6; 0.777, n = 7). HUM-1 predicts the same results without a volume mechanism."

**F4 (non-material). The screening statement for P-2025-01 rests on the brief alone and is incomplete.**
- Location: `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md`, "Considered and not entered".
- Problem:
  - The statement "its brief records no measure of checking time against volume" is true of the brief. I checked all 186 lines.
  - However, a helper-model reading of the arXiv v2 HTML (cached, not byte-level, unverified) says the original reports an activity breakdown from 74 screen recordings. In it, developers with AI allowed spent less time coding and more time reviewing AI output, prompting and waiting (about 9% reviewing or cleaning AI output in App. C.1.4; about 4% waiting in C.2.9). It also reports "47% more lines of code per forecasted hour" (C.2.3).
  - None of this is scaled to volume per receiver, so exclusion as a `Supports` row is right and the verdict is unaffected. The brief is silent on it, so a brief-only screen could not see it.
- Fix: reword to "its brief records no measure of checking time; the original may report a time breakdown including time reviewing AI output (not read here), not scaled to volume per receiver; to be checked against the original in AC-4/AC-6, and entered as `Cannot distinguish` / `Weak` after E6 if it fits". I could not open the original, so this stays unresolved, not validated.

**F5 (non-material). The "Against a simple reading" bullet omits the size caveat of the exercise.**
- Location: `card.md`, the "Against a simple reading" bullet.
- Problem:
  - The bullet reports a contrary observation without its scale.
  - The brief says it is five issues, six tasks, one repository, scored manually, and that the exercise compares scoring time with human completion time.
  - The bullet is otherwise accurate.
  - Direction `Cannot distinguish` is defensible: HUM-3 does not claim that checking takes as long as doing. The register's own C8 "weakened" claim concerns exactly that stronger claim, and REV-1's `Weakens` row concerns it too.
- Fix: add "a five-issue, one-repository exercise, scored by maintainers against human completion time".

**F6 (non-material). The self-check bullet omits the populations.**
- Location: `card.md`, the Self-check bullet.
- Problem: the three studies are short single-session experiments with students, novices or online participants.
- Fix: add "in short sessions with students, novices or online participants" so the self-check support is not read as team evidence.

## Checks that passed

1. **Directions.** All four rows are `Cannot distinguish`. This is right for the pre-registered scope:
   - P-2026-05, P-2026-14 and P-2026-15 measure immediate or 48-hour understanding after AI assistance, with no volume exposure and no checking-time measure, and HUM-1 predicts the same.
   - P-2025-02 measures time to score against human completion time.
   - No row is wrongly given `Supports` or `Weakens`.
2. **Strength.** I re-derived each row against the rubric, applying the literal "unstated counts as `Major concern`" rule. Each is `Weak`.
   - All four have indirect fit (the pre-registered neighbour "understanding after AI-assisted work without a volume measure", or "time to score against time to write").
   - Each has at least one major concern (transparency, selection or allocation, or no comparison on the outcome), so rule 2 does not apply and rule 3 gives `Weak`.
   - No E3 cap applies. METR is not a vendor running its own users' data, and the Anthropic, NSF and Google.org links do not promote a product.
   - Both raters give `Weak` for all four (record rows reviewed). The matrix carries `Weak`. There is no E6 disagreement in Part B.
3. **Independence families.** These are sound for these rows: `metr-horizon`, `shen-tamkin-rct`, `balepur-comprehension-rct`, `bergh-novice-rct`.
   - The P-2026-14 brief notes that Chen is shared with P-2025-13, and that P-2025-13 is not in this matrix.
   - Anthropic's own summary of Shen–Tamkin (same family) is not a row.
4. **Assessment line and verdict.**
   - `direction: Open · certainty: Not assessed · derived: yes` is the correct form.
   - E1 derives `Open` (no `Supports` row and no material `Weakens` row).
   - No pre-registration line is needed for an unassessed `Open` matrix. The validator agrees.
5. **Card figures I traced against briefs.**
   - P-2026-05: lower immediate unassisted quiz performance. Matches.
   - P-2026-14: lower comprehension of one's own code against a restricted chatbot. Matches.
   - P-2026-15: lower cued recall at 0 h and 48 h. Matches.
   - P-2025-02: scoring faster than completing, and not a measure of generation time. Matches the brief.
6. **Summary and gap map.**
   - The mechanism summary row (`Open`, `Not assessed`, `—`, `—`, 0 families, `None available`) matches the matrix and the Open form.
   - The gap map count 0 / 0 / 8 equals the eight `Cannot distinguish` rows.
   - The built appendix matches (`hypothesis_register.py check`).
   - The mechanism method fields (test type "none available", every row `Cannot distinguish`) are consistent with the verdict.
   - The card uses no E8 verbs at the part's `Open` level (the validator passes).
7. **States.** The four briefs and registry rows are `Verified` and in sync. The register is already in each source's `Current use`, as the implementation record says. No source state changes in this diff.

Not independently reviewed here: the premise and remedy matrices, the first eight code-review rows of the mechanism matrix, E6 resolutions for P-2026-12 and P-2026-13, and the work record, CHANGELOG and RI beyond `verify`. These belong to other parts.

Files used: /tmp/rvh3/research/hypotheses/HUM-3/card.md; /tmp/rvh3/research/hypotheses/HUM-3/matrix-mechanism.md; /tmp/rvh3/evidence/primary/2025-metr-task-horizon.md; /tmp/rvh3/evidence/primary/2026-ai-impacts-skill-formation.md; /tmp/rvh3/evidence/primary/2026-balepur-agent-comprehension.md; /tmp/rvh3/evidence/primary/2026-bergh-chatgpt-retention-ownership.md; /tmp/rvh3/evidence/primary/2025-metr-experienced-developer-productivity.md; /tmp/rvh3/governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md; /tmp/rvh3/governance/reviews/issue-177-2026-12-17-hum3-strength-rating.md; /tmp/rvh3/governance/reviews/issue-177-2026-12-17-hum3-preregistration.md; /tmp/rvh3/research/hypotheses/register.md.
