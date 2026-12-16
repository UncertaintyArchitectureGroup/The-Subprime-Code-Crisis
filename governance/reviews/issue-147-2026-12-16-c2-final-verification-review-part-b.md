# Independent review, final verification of the C2 intake sources: part B (issue #147)

- Part: B. Source IDs: P-2026-17, P-2026-18, P-2026-19, P-2026-22, P-2026-23, P-2026-24.
- Commit `daede27`. Base `9d5e4d1`. Date 2026-12-16.
- Change author: claude-fable-5-2. Brief authors: claude-fable-5-2 and claude-opus-5-5.
- Reviewer: claude-sonnet-5-5 (Sonnet 5.5), clean session, no access to author notes. Read-only. `/tmp/rvfv` was not edited, and scripts and outputs are in `/tmp/rvB/`. Verification id under review: `issue-147-2026-12-16-c2-final-verification-review`.

## Outcome: Confirmed (for P-2026-17, 18, 19, 22, 23 and 24 only, on head `daede27`)

No material finding. Three non-material observations are listed below. The mandatory reading was completed.

## Reading, each in full, every line

| File | Lines |
| --- | --- |
| AGENTS.md | 511 |
| DOCTRINE.md | 210 |
| GLOSSARY.md | 379 |
| .claude/agents/independent-reviewer.md | 23 |
| .claude/skills/independent-review/SKILL.md | 27 |
| .claude/skills/validator-pitfalls/SKILL.md | 39 |
| governance/independent-review.md | 96 |
| governance/status-model.md | 78 |
| governance/integration-audit.md | 206 |
| governance/evidence-review.md | 149 |
| evidence/README.md | 150 |
| evidence/SOURCES.md | 164 |
| governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md | 196 |

Briefs, all in full:

| Brief | Lines |
| --- | --- |
| 2026-broccia-llm-requirements-inspection.md | 261 |
| 2026-tufano-spec-driven-test-generation.md | 245 |
| 2026-onagh-specification-explicitness.md | 273 |
| 2026-salgado-neto-ai-supported-requirements-elicitation.md | 284 |
| 2026-kim-generative-ai-solo-entrepreneurship.md | 348 |
| 2026-rahman-fate-of-agent-authored-code.md | 381 |

All briefs are under `evidence/primary/`.

Departure from the rules: a `grep -rn` of mine, meant to find hypothesis-card wording, also printed a few lines from earlier batch review records under `governance/reviews/` (batches 6 to 9). I did not open those files and did not use the lines. I did not open any C2 final-verification review record.

## Per-source results

claim_check was run from `/tmp/rvfv` as `claim_check.py <brief> --source <text path>`. Each run read the sections Research question, Directly observed findings, Source-author interpretation, Source strength and Limitations. SHA-256 is of the text copy.

| ID | claim_check quotes / numbers (SHA-256 prefix) | Disposition of misses |
| --- | --- | --- |
| P-2026-17 | 11 found, 0 missed / 33 found, 0 missed (`17902b37`) | none |
| P-2026-18 | 3 / 0 missed; 46 / 0 missed (`5a3c45a2`) | none |
| P-2026-19 | 8 / 0 missed; 59 / 0 missed (`cfaa493a`) | none |
| P-2026-22 | 20 / 0 missed; 46 / 0 missed (`3c1d4dee`) | none |
| P-2026-23 | 21 / 0 missed; 89 found, 3 missed (`3002a4c3`) | 1,664.53 and 3,339.94 are in Table A1, split by the extraction. 55% is derived: 58,353 / (3,339.94 × 32) = 54.6%. I recomputed all three. The implementation record's explanation holds. |
| P-2026-24 | 30 found, 3 missed / 166 found, 4 missed (`22a81fa8`) | The three quotes differ only by line-break hyphens in the text ("supervisedassistant" at text lines 731 and 894, "agentattributed" at 1031). The text agrees with the brief character for character. The four numbers 0.38, 93.3%, 26,963 and 88.6% belong to P-2026-25. I checked them in `/tmp/rvfvsrc/texts/P-2026-25.flow.txt`: 0.38 at line 2680, 93.3% at 1196, 26,963 at 1870, 56.3 + 20.5 + 11.8 = 88.6 at 1872-1873. |

Hand checks against the original. Each check used a different section, and I recomputed derived numbers by script (kept in `/tmp/rvB`).

- **P-2026-17**
  - Design and counts (§3.2, 3.3): 17 + 17 participants matched by Mahalanobis distance; the text does not say the assignment to sequence was random. Documents: 40 requirements / 21 smells and 39 / 19.
  - Results (§4.2): "about 8% higher F1" with overlapping intervals. Group 1 improved about 12% and group 2 about 7% (the answer box says 6% against 12%, "by half").
  - Others: "virtually no effect" on classification (§4.3); only two participants finished outside class.
  - Direction row HUM-1 (cannot distinguish) and source-strength item "Confounding: Major concern". Both are supported by the carryover text and the lack of a randomisation statement.
- **P-2026-18**
  - Table 2: 36.9% / 41.1%, 53.4% / 63.2%, p = 0.3075, 0.4545, 0.0574, 0.0352, 0.0352.
  - Table 4 and cost: 243.9M / 336.7M tokens (1.38×); the text says 336.6M. 5.9M / 5.1M tokens per detected bug, ratio 1.157.
  - Contract and judge: 151 / 275 = 54.9%, 34 / 175 = 19.4%; 77.8% and 56.7%; contract coverage 61.1% and 78.9%.
  - Exact McNemar test on 12 against 3 discordant bugs gives 0.0352.
  - The human-review step is bypassed (§4.3). Direction rows TST-2 (supports, weak) and ALT-6b (cannot distinguish) follow from the text. Conflict of interest "Major concern" is correct: all authors are at Google.
- **P-2026-19**
  - Table I: 21.54, 19.67, 11.38. ANOVA F(2, 69) = 26.77. IRR 0.48 [0.24, 0.93], Holm-adjusted p = 0.205. 47.2% reduction recomputed.
  - Process and calibration: 1 of 72 submissions passed all 33 tests. Phase I calibration G1 +22.78, G2 +5.65, G3 −22.20; Phase II −17.43 and −18.22; the −45.33 contrast. Regression 4/24 with OR 2.22 [0.39, 17.35].
  - Sample: 300 invited, 76 respondents, 72 analysed. The original's own "ICSE2027" repository address supports the brief's note on conflicting venue signals.
  - Direction rows REQ-2 and ALT-6b, and the "Measurement validity: Major concern" item, follow.
- **P-2026-22**
  - Table II (all 28 cells) and Table III agree with the brief. The 2.58 / 3.75 / 3.33 / 3.92 means are recomputed.
  - Quotes: "without further manual modification", "convenience and snowball", "restricted to descriptive statistics", "Neither the human-only condition…". The original states no scale and no blinding.
  - Direction row ALT-1 is rated "very weak; documentation step only". That rating is bounded by the one-document-per-condition design.
- **P-2026-23**
  - 160,143 launches; 29,326 → 41,169 (×1.404); β = 0.621 gives 86%; pooled 0.264.
  - 2021 pre-year −0.105 (p = 0.006); without three months −0.069 (p = 0.053).
  - Table A6: 0.497 → 0.530, change 0.033 [0.009, 0.056]; N 6,616 / 6,919 / 22,405 / 58,353. A1 means × 32 = 53,265 + 106,878 = 160,143. Team share of launches 20.8% → 16.2%.
  - Top-10 places per day: 6,616 / 974 = 6.8 per day. Figure 4 coefficients 0.009 and 0.004; the text's 95.1% → 97%.
  - The "platform-weighted algorithm" quote is in the original at line 231. The ALT-4 and INT-1 rows are correctly rated "cannot distinguish" or "context". The brief reports its own table discrepancies as its observations, which is correct.
- **P-2026-24**
  - Table 3: 0.83 [0.75, 0.93], supervised 0.76 [0.65, 0.87], Devin 0.95 [0.82, 1.11], unweighted 0.91, 0.80, 1.06.
  - Later periods: 1.01 / 0.85 / 0.65 by period; 8.3 / 12.0 / 9.6%; from 16 May 2025: 0.70, 0.73, 0.61 [0.44, 0.84] with 133 Devin PRs; stratified by repository and month 0.96 [0.74, 1.24]; 128 of 657 strata.
  - File history and task type: 0.88 and 0.81; 0.77 [0.61, 0.96]. Hunks: 1.24 [1.00, 1.53].
  - Audit and intent: 87.3% and 82.8%; V = 0.080; the substring result V = 0.155; AUC 0.78 / 0.93.
  - Cohort: 2,802 and 6,618 PRs; derived sums 1,470 and 2,794 recomputed.
  - The registry-row and REFERENCES wording "not modified sooner… in the paper's line-level designs" is bounded by the unweighted Devin hunk estimate the brief records. Direction rows DES-1 and ALT-1 (cannot distinguish) are correct, and the three card quotes (DES-1, DEBT-1, INT-1) exist in `research/` and `report/`.

State, index, references, version and search:

- **Front matter.** All six briefs carry `evidence_review = "Reviewed brief"`, `integration_audit = "Verified"`, `last_verified = "2026-12-16"`, the common `verification_id`, `independent_review = "Confirmed"` and `current_use = ["REFERENCES.md"]`.
- **Registry rows.** I parsed rows at base and head. For each of the six, only the integration-audit cell (`In progress` → `Verified`) and `Last verified` (`—` → `2026-12-16`) changed.
- **Diff of the briefs.** Apart from the added section, the integration-status bullet and the independent-review bullet, no body text changed.
- **Index and bibliography.** The `evidence/primary/README.md` entries and the `REFERENCES.md` entries are unchanged in the diff and agree with the briefs and the rows. This includes the dependence note P-2026-24 ↔ P-2026-25.
- **Version.** The saved abstract pages agree with the version each brief records as read:

| ID | arXiv page |
| --- | --- |
| P-2026-17 | v1, 21 Aug 2026 |
| P-2026-18 | v2, revised 21 Aug 2026 |
| P-2026-19 | v1, 15 Nov 2026 |
| P-2026-22 | v1, 23 Jun 2026 |
| P-2026-23 | v1, 11 May 2026 |
| P-2026-24 | v3, 14 Nov 2026 |

- **Use search.** I ran a script over all tracked files outside `governance/` and `CHANGELOG.md` for each Source ID, first-author surname, title fragment and arXiv id.
  - Hits in `REFERENCES.md`, `evidence/SOURCES.md`, `evidence/primary/README.md` and each source's own brief, as claimed. No `report/`, `README.md`, `protocols/` or `research/` hit, so `Current use = REFERENCES.md` is right.
  - Mentions in other briefs carry no unverified finding of these sources. Asam, Cao, Sawada and Xia give dependence notes only. The "Tufano" hit in the Crupi brief is Rosalia Tufano, a different person. The P-2026-25 brief carries P-2026-24 numbers (Table 3 "Line, unweighted" Devin 1.06 [0.65, 1.71], 2,802 PRs, 215 repositories, "5,600 commits"). I matched these to the P-2026-24 text.

## Doctrine, glossary and evidence/README check

- Observed findings, source-author interpretation and repository interpretation are separated in all six briefs. The briefs use the labels in the source-strength template.
- Activity is not called productivity. No "no effect" wording is applied to a nonsignificant result except as an attributed quote (see N1).
- Vendor and conflict facts are stated: Google authors for P-2026-18, the tool maker for the reported tool, no funding statement noted as an absence.
- Proxies are bounded: the Top-10 share is not quality, the first change to a line is not effort, and document ratings are not requirement correctness.
- All 14 items of the `evidence/README.md` brief standard are present, and the audit and review sections match the registry state.

## Commands (from `/tmp/rvfv`, `PYTHONDONTWRITEBYTECODE=1`)

- `python3 -m tools.repository_validator` → "Repository contract passed."
- `python3 -m tools.evidence_state_check` → "Evidence-state integrity passed."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 9d5e4d1 --head HEAD` → exactly one issue, as expected: "Verified transition introduced for P-2023-04 … P-2026-30 requires work record independent_review = "Confirmed"". It names the work record's pre-review value. This is the by-design exception in the status model.
- `python3 tools/claim_check.py` ×6, as above, with outputs in `/tmp/rvB/cc.txt`. I wrote and ran Python scripts with `python3 -I`, for example the registry-row comparison at base and head, the use search, and the recomputations.
- I did not run the unit-test suite, RI `verify` or `tools/hypothesis_register.py check`. They were outside the brief, and no register or governance file other than the new record is in my scope.

## Findings (all non-material, no correction required for `Confirmed`)

- **N1.**
  - Location: `evidence/primary/2026-broccia-llm-requirements-inspection.md`, line 112, "**Classification (RQ3, no difference).**".
  - Problem: the paper says "virtually no effect" without printing an interval. A heading of "no difference" can be read as equivalence.
  - Optional fix: "**Classification (RQ3, no clear difference).**".
- **N2.**
  - Location: the same brief, lines 257-258: "it does not verify the source, whose integration audit stays `In progress`".
  - Problem: this is stale historical text from the intake review. The new first section says it supersedes the dated section's state sentences, so it is not a defect.
  - Optional fix: append "(until 2026-12-16)".
- **N3.**
  - Location: `evidence/primary/2026-onagh-specification-explicitness.md`, lines 45-52.
  - Observation: the saved arXiv page now shows the field "Journal reference: International Conference on Software Engineering (ICSE) 2026". The brief says the venue is not confirmed and records the source's own conflicting signals. That text is accurate and bounded, and no change is required.

## Metadata

- Model diversity: every author and reviewer of this change and of the intake is a Claude-family model. This review is by claude-sonnet-5-5, a different model from claude-fable-5-2 (author) and claude-opus-5-5 (brief reviewer).
- A human or non-Claude check of the verdicts (`governance/independent-review.md`, model-diversity rule) is not provided by this record.
- Human decisions required: the maintainer decides on the model-diversity check. They also decide the E3 cap for P-2024-07 and the other items in the implementation record. Neither bears on my six sources.
- This part-B outcome covers only the six IDs above and the exact head `daede27`. The same-PR rule requires the whole change to be confirmed on that head, so the other parts' outcomes are needed. I do not endorse any merge.
