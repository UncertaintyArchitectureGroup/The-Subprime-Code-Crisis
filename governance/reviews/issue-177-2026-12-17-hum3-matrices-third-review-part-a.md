# Issue #177 (HUM-3 matrices): third independent review (delta), part A

**Reviewer model ID:** claude-sonnet-5-5. **Author of the change:** claude-fable-5-2, so the reviewer is a different model and the stop condition does not apply.
**Disclosure:** the first-round and second-round part A reviewers and blind rater A used the same model ID, in other sessions. I did not use their conclusions without re-checking. No model outside the Claude family has checked this part.
**Date:** 2026-12-17. **Reviewed head:** 1d106bf (branch issue-177-hum3-matrices, base main 95895fb). **Scope:** the delta from ab8ba54 to 1d106bf, for part A only. Part A is the *Premise* paragraphs of the card, the 'Waiting and coverage at code review' bullet (Linux Foundation clause), the premise matrix `post hoc` value, the *Post hoc changes* section of the pre-registration, and the P-2025-03 entry of the implementation record. The Source IDs are P-2025-03, P-2026-12, P-2026-04 and P-2026-16.

## Outcome: Confirmed

I found no material finding. There are three non-material findings (F1 to F3) and one carry-over note outside the delta. Every second-round part A finding is resolved. No matrix row, strength or verdict changed. The assessment and pre-registration lines remain valid.

## What I read

**Read in full, first line to last:**
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`
- `AGENTS.md` (511 lines), `governance/independent-review.md`
- `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md` and `evidence/SOURCES.md` (164 lines). The task's list did not name these. The role file does, so I read them.
- `governance/hypothesis-evaluation.md`, lines 219–648. This covers *Evidence matrix*, *Direction and certainty*, *Source strength rubric* and *Derived verdicts* in full. Lines 1–218 and 649 onward were not read, and they are not mandatory.
- `research/hypotheses/HUM-3/card.md` (348 lines, in full) and the three `matrix-*.md` files.
- The second-round part A report (271 lines), and the part B and part C second-round reports (also in the diff).
- The whole diff ab8ba54..1d106bf. I read these in full: the card, the matrices, the pre-registration, the work record, CHANGELOG, `evidence/SOURCES.md`, the Singh brief, the built register diff, the implementation record diff and the RI `agent-context.json` diff. The three new second-round review files I read as files.
- The four briefs of my part, each first line to last: P-2025-03 (175 lines), P-2026-12 (357), P-2026-16 (283) and P-2026-04 (1147, in three pages).

**Read in part only:**
- The implementation record: the diff in full, and the P-2025-03 entry and the second-review section. I did not read the unchanged remainder.
- `CONTRIBUTING.md`: not read. I opened no PR.

## Commands, scripts and originals used

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/hypothesis_register.py check`: the register matches `research/hypotheses/`.
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 95895fb --head HEAD`: passed.
- `git status` in the worktree was clean. I did not run the unit tests or RI `verify`.
- **P-2025-03 original.** I fetched arXiv v3 (`/tmp/rv3a_xu/xu.pdf`). Its SHA-256 `446bd915…81594e` equals the brief's recorded hash. I converted it to text with `pdftotext -layout` (SHA-256 `531863211206ed295d31617817417a20ee7c1112e1220920d253bb46156e388a`).
  - Table 11, subgroup 75–100%: 0.0628, SE 0.0366, p = .086, interval −0.0089 to 0.1345.
  - Table 12, subgroup 75–100%: 0.0530, SE 0.0192, p = .006.
  - Recomputed by script: exp(0.0628) − 1 = +6.5% (−0.9% to +14.4%).
  - The tables' own heading is "(PR controlled)". See F1.
  - `claim_check.py`: quotes 0 found, 0 not found. Numbers 35 found, 9 not found. The 9 are the derived percentages. I recomputed the HUM-3 ones.
- **P-2026-12 original.** I fetched arXiv v3 HTML (`/tmp/rv3a_he/he.html`) and converted it with a script (text SHA-256 `a320fbffe6430cc6d855279cc2c1f31e11a9ab0c0497d999a2c5ed76791d8658`).
  - The paper has no funding or acknowledgements statement. It says "The company's role was limited to data sharing" and that analysis code is public.
  - I confirmed 3.1×, 1.5× and 2.0× ("so the load per reviewer roughly doubled"), and 89% to 68%, ~19% to ~84% and 39% to 21%.
  - I confirmed the "single time series … descriptively" sentence and the 35 to 61 line median.
  - `claim_check.py`: numbers 107 found, 0 not found. Quotes 17 found, 13 not found. The misses are markup and italics differences, and none of the HUM-3 quotes I hand-checked differ in content.
- **P-2026-04 original.** `fion.ac` is refused in this session and no text copy is listed. E7 is **not checked**.
  - I recomputed from the brief's printed values: −221.76 ± 1.96 × 239.01 on baseline 1,208.23 gives −18.4% (−57.1% to +20.4%).
  - The card figures were checked against the brief only.
- **P-2026-16 original.** The Linux Foundation PDF is not available. No text copy is listed. E7 is **not checked**. The clause was checked against the brief only.

## Second-round part A findings

| Finding | Status |
| --- | --- |
| F1 (material): P-2025-03 omitted, and "the one source" wrong | **Resolved.** The card now says "the one of these four sources", and the Xu sentence is added. The fix follows the reviewer's text (a). The implementation record carries the P-2025-03 entry as fix (b). I checked the Xu figures against the original (above). The author did not take option (c) (a row). The reviewer did not require it, and no verdict depends on it. |
| F2: Linux Foundation "longer review" too broad | **Resolved**, with the reviewer's exact wording. It matches the brief (64% large, 46% small, chart-only reduced-review shares, solo maintainers). |
| F3: `post hoc` incomplete | **Resolved**, with the reviewer's exact wording in `matrix-premise.md` and in the pre-registration *Post hoc changes*. The pre-registration does contain "Expected strongest test type" lines. `risk of bias` is among the downgrades, and the validator passes. |
| F4: funding clause in the E6 sentence | **Resolved**, with a small wording difference: "read literally, the paper's missing funding statement counts as an unstated item". It is true of the original, hedged, and the verdict is unchanged. The difference is acceptable. |
| F5: Chen–Stratton imprecision | **Resolved**, with the reviewer's exact wording. I recomputed it. |
| F6: P-2026-12 facts absent from the brief | Left for the brief's next Flow C. The reviewer asked for no card change, so this is acceptable. |

## Findings on the delta

**F1 (non-material). The Xu sentence omits that the review counts are conditional on the contributor's own PR count.**
- File and text: `research/hypotheses/HUM-3/card.md`, *Premise*: "formal pull-request reviews per core contributor rose 6.5% with an interval that includes zero (−0.9% to +14.4%), and the number of repositories each core contributor reviewed rose (β = .0530, p = .006)".
- The original's Tables 11 and 12 are headed "Regression Results for PR Reviews (PR controlled)" and "…PR Reviewed Repos (PR controlled)". The appendix states "The PR Reviews, PR Reviewed Repos have PR controlled". The outcomes are log(1+count) per contributor-month. The brief records neither the PR control nor the per-contributor-month unit.
- Why it is not material: the sentence already says the counts are reviews, not content, gives the interval that includes zero, and does not enter the source as a row. A reader is not misled about the source's finding or any verdict.
- Fix: after "(β = .0530, p = .006)" add "; both are log counts per contributor-month with the contributor's own pull-request count controlled". Record the PR control in the P-2025-03 brief at its next change.

**F2 (non-material). "The difference is small" now has an ambiguous referent.**
- File and text: `card.md`, *Premise*. The inserted Xu sentences end "…where it needs a blind double rating (E6). The difference is small: the brief records no definition of how the reviewer pool was counted, so this row adds little to the per-author rows."
- The sentence originally referred to the difference between the He et al. row and the other three. After the insertion it can be read as referring to the Xu result.
- Fix: replace "The difference is small:" with "The difference between He et al. and the other three is small:".

**F3 (non-material). The registry `Current use` cell for P-2026-11 uses a different separator from the other rows.**
- File and text: `evidence/SOURCES.md`, row P-2026-11: "`REFERENCES.md`, `report/appendices/mechanism-hypotheses.md`". Neighbouring rows separate paths with "; ".
- Registry rule 10 only requires backticks, and the state check passes. This is cosmetic.
- Fix: write "`REFERENCES.md`; `report/appendices/mechanism-hypotheses.md`".

**Carry-over note (outside the delta, not a finding of this round).** The *Premise* sentence on Faros calls "average pull-request size up 154%" a measure "per author". Its size is per pull request. The second-round reviewer already named this as a small imprecision and proposed no fix. It does not change any row.

## Check results by item

1. **Added or changed sentences against brief and original.**
   - The Xu sentence is accurate to the original: language-availability difference-in-differences, +6.5% (−0.9% to +14.4%), β = .0530, p = .006. It states the interval that includes zero and does not treat it as "no effect". F1 is the only gap.
   - The Chen–Stratton clause is accurate, calibrated ("no significant change", "imprecise") and arithmetically reproduced.
   - The Linux Foundation clause is accurate to the brief and calibrated (self-reported, chart-only shares named).
   - The E6 sentence is accurate and hedged.
   - No new sentence asserts an absence that the briefs do not support.
   - Treatment is symmetric: the He et al. row is favourable and `Supports`, while the Xu counts (inconclusive for reviews, up for repositories reviewed) are reported beside it rather than dropped.
   - The Chen–Stratton and Xu results are given with their uncertainty, and the favourable He et al. series is described with its limits.
2. **Second-round findings:** see the table above.
3. **No row, strength or verdict changed.** `matrix-premise.md` differs only in the `post hoc` text. The assessment line is unchanged: Supports, Very low, start Moderate, downgrades `indirectness, risk of bias`, triangulated no, derived yes. It is valid under E1 and E5, and the validator passes. The premise stays `Provisional support`. P-2025-03 would at best add a `Weak` row, so the verdict does not depend on it.
4. **P-2026-11.** `current_use` in the brief, the registry row and the brief's location list all name `report/appendices/mechanism-hypotheses.md`, and they agree. The card names Singh et al. in the mechanism bullet, and the location entry says "not a matrix row". No state, date or `verification_id` changed. The state is still Verified / 2026-11-29. The register is listed in `registry.non_resetting_current_use` of `governance/repository-contract.toml`. The CHANGELOG line, the implementation record and the work record (which dropped the now-false "no registry row changes" claims) are consistent.

## Sample of other uses checked (chosen by me)

- The card's code-to-review row in "Handoffs to assess".
- The method fields for the premise.
- The register's built text for the delta, checked against `research/hypotheses/` by `hypothesis_register.py check`.
- The CHANGELOG entry, the work record comment block and the RI digests for the changed files.
- The implementation record's "Considered and not entered" premise entry.

I found no defect beyond F1 to F3.

## Unresolved checks

- The originals of P-2026-04 and P-2026-16 were not opened (hosts refused). E7: **not checked**. The card figures for them rest on the briefs, which earlier reviews confirmed.
- Parts B and C of the card were outside my part and were not judged.

**Outcome: Confirmed**
