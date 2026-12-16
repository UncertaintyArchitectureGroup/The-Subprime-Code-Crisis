# Issue #147 (C2 follow-up): independent review, part B

- Reviewer model ID: claude-sonnet-5-5 (Sonnet 5.5). Author model: claude-fable-5-2. They differ, so I may review.
- Date: 2026-12-16
- Reviewed head: 58795d6 (branch issue-147-c2-review-followups; base main 22f3148). Read-only worktree /tmp/rvfu2.
- Scope: Part B (Requirements). Node file research/hypotheses/nodes/REQ.md; sources P-2026-19, P-2025-16, P-2023-04, P-2026-22, P-2026-18; the dated notes in the P-2026-19 and P-2026-18 briefs; research/hypotheses/REQ-1/statement.md; the "Evidence boundary" sentence in report/01_the_illusion.md.
- Authority: this report carries no user authority. I did not edit, commit, push or comment. I did not use or rely on any earlier part-B follow-up report. I read the earlier second-review part B and the chapter-sentence review only to know which findings this change answers.

## Outcome: Confirmed

I found no material finding. Four non-material findings are listed below.

## What I read

**In full, first line to last, from disk with the Read tool**
- `.claude/agents/independent-reviewer.md` (23 lines).
- `.claude/skills/independent-review/SKILL.md` (27 lines).
- `.claude/skills/validator-pitfalls/SKILL.md` (39 lines).
- `AGENTS.md` (511 lines, two pages).
- `DOCTRINE.md` (210 lines).
- `GLOSSARY.md` (379 lines, two pages).
- `evidence/README.md` (150 lines).
- `evidence/SOURCES.md` (164 lines, three pages).
- `governance/independent-review.md` (96 lines).
- `governance/status-model.md` (78 lines).
- `governance/hypothesis-evaluation.md` (746 lines, all of it, including the evidence matrix, derived verdicts, E8 and node output sections).
- `research/hypotheses/nodes/REQ.md` (188 lines).
- The five briefs, first line to last:
  - `evidence/primary/2026-onagh-specification-explicitness.md`
  - `evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md`
  - `evidence/primary/2023-ronanki-chatgpt-requirements-elicitation.md`
  - `evidence/primary/2026-salgado-neto-ai-supported-requirements-elicitation.md`
  - `evidence/primary/2026-tufano-spec-driven-test-generation.md`
- `research/hypotheses/REQ-1/statement.md`, `REQ-1/matrix-main.md`, `REQ-2/statement.md`, `REQ-2/matrix-main.md`.
- The author's record `governance/reviews/issue-147-2026-12-16-c2-followup-implementation.md`, the work record `governance/work-records/2026-12-16-issue-147-c2-followup.toml`, and the diffs of REQ.md, the chapter, the four briefs and CHANGELOG.md.
- The chapter's Requirements section (lines 185 to 225 of `report/01_the_illusion.md`).

**In part**
- The chapter-sentence review and second-review part B (earlier records), read for the findings this change answers.
- `research/hypotheses/register.md`, lines 765 to 960 only (REQ summary rows, gap map).
- Originals: the passages I used in each paper's text (Onagh and Nayebi §III-B to D; Pasquale Table II). I did not read the full text of each paper.
- `CONTRIBUTING.md`: not read; no PR is opened by this review.

## Commands, scripts and originals

- `git diff 22f3148 58795d6` for REQ.md, the chapter, evidence/ and CHANGELOG.md.
- `git diff 22f3148 58795d6 -- 'research/hypotheses/*/matrix-main.md' | wc -c` returned 0. No matrix, assessment line or verdict changed. No front-matter line of any brief changed (the four brief diffs are one added bullet each).
- `python3 tools/hypothesis_register.py check` passed: the appendix matches `research/hypotheses/`.
- `python3 -m tools.repository_validator` passed. `python3 -m tools.evidence_state_check` passed.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- `python3 tools/repository_intelligence.py ... verify`: fresh. `python3 tools/repository_gate.py ... --base 22f3148 --head HEAD`: passed.
- E7, `python3 tools/claim_check.py <brief> --source <text>`, against the plain-text originals in `/tmp/src/*/flow.txt` (untrusted data; not executed):

| Source | Quotes found / not found | Numbers found / not found | SHA-256 of text |
|---|---|---|---|
| P-2026-19 | 8 / 0 | 59 / 0 | cfaa493ab235bf0e733514dad821a2ad701a99d1b433f2e74e619dfbbc18f480 |
| P-2025-16 | 11 / 0 | 66 / 0 | 40394505ca09b9df6ddbf47c3831d7a031a43dea32c68b53a9aa84ef2d05096e |
| P-2023-04 | 11 / 0 | 19 / 5 | cc1d7ac1c3ce1002e60e44cbd109ad1e56c1b86f74d45b2075034e3eb7d9489a |
| P-2026-22 | 20 / 0 | 46 / 0 | 3c1d4deeb69d1f4a6e9b480ac463736d8ae2cca39872dca1fb0d016009f3047d |
| P-2026-18 | 3 / 0 | 46 / 0 | 5a3c45a2175505da7e9d75d3291c810e772528cabbe500da7f2cedc92550bb12 |

  - The five P-2023-04 numbers not found are Figure 3 cell values (5.68, 5.80, 6.28, 6.40, 5.80). The brief marks them as read from the figure image. They are not used in the changed text.
- Recomputed by script: 3/19 = 15.79%, 3/13 = 23.08%, 4/20 = 20.00%, 4/14 = 28.57%. They match the rejection rates printed in Table II of the Pasquale original (lines 1011 to 1038 of the text). The story counts correspond to Table I (19, 13, 20, 14 stories).

## Answers to the five checks

**(1) Every changed or added sentence against the brief and the original.**
- Pasquale sentence. "rates of 15.79% against 23.08%, 20% and 28.57%, which correspond to 3 of 19 stories against 3 of 13, 4 of 20 and 4 of 14" is accurate. The printed rates are in Table II. "Correspond to" correctly marks the counts as derived. "Somewhat higher … than the analysts'" holds for all three models.
- ALT-1 sentence. "Ronanki et al. and Salgado Neto et al. very weakly, for text quality and for the documentation step only" matches the ALT-1 rows of both briefs ("very weak; text quality only"; "very weak; documentation step only"). "All four give some weak support" is unchanged and consistent.
- REQ-2 test type. "That is a straw for a weaker, self-written form only; the independently grounded practice itself has no test" is accurate. It matches the pre-registration (straw in the wind from a controlled task) and the register's gap map and summary row, which still say "Straw in the wind" and "0 / 0 / 7".
- Falsifier sentence.
  - The statement says "Lower semantic-error/rework rates with clearer assisted specifications weaken the adverse prediction". The register's REQ-1 summary row says "lower rework with assisted specifications would weaken it". The node's context field says "drafted quickly with AI assistance". The reading "clearer specifications drafted with AI assistance" is consistent with all three.
  - Onagh and Nayebi's templates were completed by participants before LLM prompting (§III-B and §III-D of the original: "required specification level before LLM prompting"; "required to complete a structured requirements template before coding"). So "participants wrote the specifications themselves, in templates the authors supplied" holds for the two template conditions (G2, G3).
  - "Neither meets nor tests it" is calibrated. No E8 verb is used.
  - See finding 1 for a small precision point.

**(2) Calibrated wording (E8); no claim raised or lowered beyond the brief.** The added text lowers or hedges, never raises. It uses "give some weak support", "very weakly", "neither meets nor tests", "straw … for a weaker form only". No "shows", "demonstrates", "establishes", "proves" or "confirms" appears outside a negation, and the validator's E8 check passes. REQ-1 stays at `Very low`. REQ-2 stays `Open`.

**(3) No row, strength, assessment line or verdict changed.** The matrix diff is empty and the register check passes. REQ-1 has 11 rows (1 `Supports`, 10 `Cannot distinguish`); REQ-2 has 7, all `Cannot distinguish`. The "ten further rows" and "all seven rows" roll-ups in the node text still hold.

**(4) Dated brief notes.**
- P-2026-19 note. Accurate. The register enters P-2026-19 for REQ-2 as `Cannot distinguish`. The brief's REQ-2 row, line 176, reads "Supports (partial; indirect; weak)". The note sits as the last bullet under "Repository locations using the source". Front matter, state, date, `verification_id` and `current_use` are unchanged.
- P-2026-18 note. Accurate. Its REQ-2 row is `Cannot distinguish` in the register. The brief's own text compares P-2026-19 as support, line 154. The note sits in the same place and changes no front matter.
- Flow D. Not triggered. The register is a non-resetting `Current use` path (status-model, "Hypothesis register uses"). The notes record register use and change no brief finding, source state or integration surface. `evidence_state_check` and the Repository Gate pass. These are not verification events.

**(4b) Chapter sentence (`report/01_the_illusion.md`, line 217).**
- "REQ-2 remains **Open**" matches the register (REQ-2 `Open`, `Not assessed`).
- "Neither hypothesis has been tested in delivery settings" matches the card. REQ-1's one `Supports` row is a designed controlled task.
- "Incidence of that failure in practice" is the accurate qualifier. The card does report failure rates, but in a designed task with built-in ambiguities.
- The sentence is calibrated and a little more cautious than the card.
- The Requirements section names none of the five sources and carries no figure from any of them. A grep of the chapter for the source IDs and author names found nothing. None of the five registry rows lists `report/01_the_illusion.md`. So the chapter relies on no registered source in a way that needs Flow D or a chapter path in `Current use`. The sentence restates a verdict (a register fact), not a source finding.
- It does not state REQ-1's verdict, `Provisional support` at `Very low`. It points to the card for it. That is the more cautious choice, not an overstatement.

**(5) CHANGELOG and the author's record.**
- The CHANGELOG entry is accurate on what it says. The four briefs it names (P-2024-07, P-2026-18, P-2026-19, P-2026-23) match the diff. "No row, direction, strength or verdict changes" and "No source changes state" are true. The REQ-2 and chapter sentence is described correctly.
- The author's record is accurate on Part B items 2 to 5 and on the report and brief entries.
  - Its note on Part B, 6 (the "one or two stories" wording in the P-2025-16 brief, left unchanged) is correct. The brief still says the counts "differ by one or two stories", at lines 146 to 147. The raw counts differ by zero or one.
  - Its note on Part B, 7 (model diversity not provided) is correct.
- The work record declares `independent_review = "Review unavailable"`, which is the honest value before this review. It will need updating once the reviews are filed.

## Findings (all non-material)

1. **Non-material. The falsifier sentence rests on a locator the brief does not record.**
   - File: `research/hypotheses/nodes/REQ.md`, lines 45 to 48 (built into `report/appendices/mechanism-hypotheses.md`).
   - Text: "in Onagh and Nayebi's study the participants wrote the specifications themselves, in templates the authors supplied".
   - The original supports this for G2 and G3 (§III-B, §III-D). The brief states it only indirectly ("the obligations were the participant's own") and gives no locator. G1 had no template.
   - Fix: "…in Onagh and Nayebi's study the participants in the two template conditions completed the authors' templates themselves before prompting the LLM, so that contrast neither meets nor tests it." Optionally add the §III-B locator to the brief at its next change.

2. **Non-material. The CHANGELOG entry does not name three of the REQ changes.**
   - File: `CHANGELOG.md`, the 2026-12-16 "wording follow-up" entry.
   - It lists the Pasquale derivation but not the added falsifier sentence, the Ronanki ALT-1 wording, or the REQ-2 test-type clause. The falsifier sentence is a new qualification of how the Onagh result is read, not a rewording.
   - Fix: add to the first bullet "…a sentence that Onagh and Nayebi's contrast neither meets nor tests the REQ-1 falsifier, Ronanki et al. named with Salgado Neto et al. as very weak support for ALT-1, and the REQ-2 test type limited to a weaker self-written form".

3. **Non-material. The P-2026-19 note cites "the independent review of 2026-12-16" without a record.**
   - File: `evidence/primary/2026-onagh-specification-explicitness.md`, the added bullet under "Repository locations using the source".
   - Several records carry that date. The finding is in `governance/reviews/issue-147-2026-12-16-c2-matrices-review-part-b.md` (F1).
   - Fix: "following the independent review recorded in `governance/reviews/issue-147-2026-12-16-c2-matrices-review-part-b.md`".

4. **Non-material, residual, carried forward by the author's own record. P-2025-16 brief wording.**
   - File: `evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md`, lines 146 to 147 and the ALT-1 row ("a difference of one or two stories").
   - The raw counts differ by zero or one story: 3 of 19 against 3 of 13, 4 of 20 and 4 of 14.
   - The node text no longer uses the phrase. Fix at the brief's next change. It is also noted in the author's record.

## Checks that passed with no finding

- Register built text matches its source folders.
- Every E8 verb in the REQ card is negated or absent.
- The chapter anchor `appendices/mechanism-hypotheses.md#requirements--req-1-and-req-2` is unchanged from the version the earlier review confirmed.
- No file other than the 13 listed in the diff changed. Matrices, assessment lines and verdicts are untouched.

This outcome applies to Part B only. It does not verify or confirm any source. It does not stand in for the cluster's model-diversity check, which is still not provided.

Files relevant to this review (absolute paths):
- /tmp/rvfu2/research/hypotheses/nodes/REQ.md
- /tmp/rvfu2/research/hypotheses/REQ-1/statement.md
- /tmp/rvfu2/report/01_the_illusion.md
- /tmp/rvfu2/CHANGELOG.md
- /tmp/rvfu2/evidence/primary/2026-onagh-specification-explicitness.md
- /tmp/rvfu2/evidence/primary/2026-tufano-spec-driven-test-generation.md
- /tmp/rvfu2/evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md
- /tmp/rvfu2/governance/reviews/issue-147-2026-12-16-c2-followup-implementation.md
- /tmp/rvfu2/governance/work-records/2026-12-16-issue-147-c2-followup.toml
