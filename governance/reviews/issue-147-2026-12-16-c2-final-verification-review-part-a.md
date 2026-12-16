# Independent review, final verification of the C2 intake: part A

- Part: A. Source IDs: P-2023-04, P-2024-04, P-2025-15, P-2025-16, P-2025-17, P-2025-18.
- Issue #147 (plan #143). Head `daede27` (verify), base `9d5e4d1`. Date 2026-12-16.
- Author of the change: claude-fable-5-2. Briefs: claude-fable-5-2 and claude-opus-5-5.
- Reviewer: Sonnet 5.5, model ID `claude-sonnet-5-5`, role independent-reviewer. It wrote neither the briefs nor the change. It saw no author notes beyond the implementation record the task named.
- Mode: read-only, in a clean detached worktree. Scripts and output are in `/tmp/rvA`. No edit, commit, checkout or network use.

## Outcome: Confirmed (for the six Source IDs in this part only)

The mandatory reading is complete. No material finding remains. Two non-material wording findings are listed below. The Repository Gate fails with exactly one issue, which is the expected pre-review `independent_review` value in the work record.

## Reading list (all "read in full")

| File | Lines |
| --- | --- |
| `AGENTS.md` | 511 |
| `DOCTRINE.md` | 210 |
| `GLOSSARY.md` | 379 |
| `.claude/agents/independent-reviewer.md` | 23 |
| `.claude/skills/independent-review/SKILL.md` | 27 |
| `.claude/skills/validator-pitfalls/SKILL.md` | 39 |
| `governance/independent-review.md` | 96 |
| `governance/status-model.md` | 78 |
| `governance/integration-audit.md` | 206 |
| `governance/evidence-review.md` | 149 |
| `evidence/README.md` | 150 |
| `evidence/SOURCES.md` | 164 (long lines, read in three ranges) |
| `governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md` | 196 |
| Brief P-2023-04 (`2023-ronanki-…`) | 227 |
| Brief P-2024-04 (`2024-krishna-…`) | 254 |
| Brief P-2025-15 (`2025-hymel-…`) | 241 |
| Brief P-2025-16 (`2025-pasquale-…`) | 242 |
| Brief P-2025-17 (`2025-ulloa-…`) | 322 |
| Brief P-2025-18 (`2025-li-vibe-…`) | 332 |

I did not open other review records of this change. I did not read `CONTRIBUTING.md` because I am not opening a PR.

## Per-source results

`claim_check` was run from `/tmp/rvfv` as `python3 tools/claim_check.py <brief> --source <text>`. Its output is saved in `/tmp/rvA/cc-<ID>.txt`. The five sections it read were: Research question/design/population; Directly observed findings; Source-author interpretation; Source strength; Limitations. Every count equals the one in the author's record. SHA-256 prefixes are of the text copies at the `/tmp/src/<arXiv id>/flow.txt` paths listed in `text-paths.txt`.

| ID | Claim-check (SHA-256 prefix) | Disposition of misses |
| --- | --- | --- |
| P-2023-04 | quotes 11/0; numbers 19 found, 5 not found (`cc1d7ac1…`) | The five misses are Figure 3 cells. I rendered page 4 of `P-2023-04.pdf` at 200 dpi and read them. Q5 feasibility is HR 5.68, CR 5.80. Q2 feasibility is HR 6.28, CR 6.20. Q5 unambiguity is CR 6.40. Q1 unambiguity is HR 5.64, CR 4.60. Q3 feasibility is HR 6.00, CR 5.40. Q6 feasibility is HR 5.20, CR 4.20. The four expert-higher cells are therefore Q1 unambiguity, Q2 feasibility, Q3 feasibility and Q6 feasibility, so 38 of 42 holds. The brief's note that the text's Q5 cell contradicts the figure is correct. |
| P-2024-04 | quotes 11 found, 1 not found; numbers 43/0 (`e19ad846…`) | The one miss is the §IV-A quote, which breaks across Figure 3. Both parts are at lines 467-471 and 475 of the text. It is verbatim. |
| P-2025-15 | quotes 13/0; numbers 49 found, 1 not found (`b4214bea…`) | "0.001" restates p = 1.18E-06 and p = 1.30E-08 (the original's text near line 506-507). Correct. |
| P-2025-16 | quotes 11/0; numbers 66/0 (`40394505…`) | None. |
| P-2025-17 | quotes 39/0; numbers 51/0 (`ce0a4c48…`) | None. |
| P-2025-18 | quotes 39/0; numbers 18/0 (`0a0b1d5e…`) | None. |

### Hand-checked items against the originals

At least six per brief, across different sections. Locators are lines of the text copies unless a table or figure is named.

- **P-2023-04**
  - The 4-in-42 count and the Q-cell list (§IV-C, Fig. 5 text), checked with the page-4 render above.
  - §IV-B quote "not clear and feasible enough", and the Q6 omission of accountability, regulations and safety (§V).
  - §III-D blinding and random order.
  - Hallucination wording (§V).
  - Brief says ALT-1 "38 of 42" (direction row), which follows from the figure.
  - Source-strength COI: funding "Vinnova project ASPECT" is at line 626 of the text.
- **P-2024-04**
  - Tables VI and VII recomputed by script: ChatGPT ratios 21.7, 43.2, 7.7, 25.7, mean 24.6; CodeLlama-13b 28.3, 47.5, 14.4, 27.7, mean 29.5. All match.
  - Table III: functional requirements 10/8/9, use cases 10/7/4, glossary 14/6/3.
  - Table V: 300 ms average changed to 500 ms maximum.
  - §V-B: ten of 11 rewritten; CodeLlama rewrote four.
  - §VI "7-47x" and the "small portion" caution.
  - Four reviewers with at least three years' experience (§III-E).
  - ALT-1 row ("human draft still rated best overall", §IV-A).
  - Strength item "no funding statement": no match in the text.
- **P-2025-15**
  - t(48) = 3.179, p = 0.002, difference 1.122.
  - Table A-1 means 8.450 and 7.347. 8.450 − 7.347 = 1.103, so the brief's note on the 1.122 discrepancy is correct.
  - 60.5% against 41.9%, with p = 0.019.
  - Completeness t(94) = 0.155, p = 0.877.
  - Table A-5: 8.64 against 7.31.
  - Table A-7: 272 × 0.00003 + 862 × 0.00006 = 0.05988.
  - Table A-4 prints 43.6%; §V-C says 43.9%.
  - Sponsor acknowledgement (line 626), as the basis for the COI item.
  - ALT-1 row: p = 0.877, "not an equivalence test".
- **P-2025-16**
  - Table II rows and the 15.79 / 23.08 / 20 / 28.57% rejection rates, which correspond to 3/19, 3/13, 4/20 and 4/14.
  - GPT-4o at or above analysts on four of five criteria: 2.4 vs 2.38, 2.95 vs 2.92, 2.9 vs 2.85, 2.95 vs 2.77.
  - The printed Avg column equals the internal-consistency column: 3, 2.95, 2.86. The brief's claim of a table error is correct.
  - Analyst's 10–15% estimate.
  - Table IV costs €3.60, €24.80, €11.80.
  - Intern footnote and TITANUX funding.
  - Manual summarisation caveat.
  - ALT-1 "Weakens" row, which follows from the rates.
- **P-2025-17**
  - 5,111 emailed, 885 responded (17%), 731 consented.
  - Spearman 0.37; ANOVA F = 6.58.
  - 81% saves time; 72% quality; 56% effort not decreased.
  - 47% / 37% barriers; 67% aware vs 49% mitigating.
  - Manager item: 77 managers, 51% of 150.
  - Seven participants could not give an example.
  - The "hesitated with high-accountability work such as writing specifications" quote.
  - Footnote on inter-rater reliability.
  - H0-B row.
  - Strength item: all-Microsoft affiliations and no COI statement.
- **P-2025-18**
  - Tables 1 and 2: 9 + 4 + 2 + 3 + 4 = 22; 10 + 7 + 5; 9 + 4 + 2 + 4 + 3. Regions 12/8/2.
  - 50 responses, 22 selected; 617 statement cards.
  - Figure 1 identifier counts: five under articulating intent, six under language models for requirements, thirteen under balancing, seven under small increments, seven under manual review, one (P15) under production readiness.
  - §5.2 "fears of job replacement … reduced" sentence.
  - §5.3 "A recurrent finding".
  - "no firewall" quote.
  - v3 arXiv stamp, and CHIWORK '26 with placeholder DOI.
  - INT-1 and REQ-1 direction rows.
  - Strength item: unstated COI counted as a major concern, with Notion Labs and Collov AI affiliations.

### State, index, references, version, use search

- **State.**
  - For all six, front matter agrees: `Reviewed brief`, `Verified`, `2026-12-16`, the `verification_id`, `Confirmed`, `current_use = ["REFERENCES.md"]`.
  - In the registry diff only the two state cells changed per row (`In progress`→`Verified`, `—`→`2026-12-16`).
  - The new section, the "Search repeated" bullet, the integration-status bullet and the final-verification bullet are present in each brief.
  - The primary index entries (`evidence/primary/README.md` lines 49-52, 59, 61) and the `REFERENCES.md` entries (lines 140, 145, 160, 165, 250, 260) match the brief and row. Neither file is in the diff.
- **Version.** The saved arXiv pages match the brief and the "Version check" bullet.
  - 2307.07381: v1, 14 Jul 2023.
  - 2404.17842: v1, 27 Apr 2024. Journal reference RE 2024 and DOI 10.1109/RE59067.2024.00056 are listed.
  - 2501.19297: v2, 4 Feb 2025.
  - 2507.19113: v1, 25 Jul 2025.
  - 2510.02504: v1, 2 Oct 2025.
  - 2509.10652: v3, 1 May 2026. The text copy carries the stamp "v3 … 1 May 2026".
  - Titles agree.
- **Use search** (`python3 -I /tmp/rvA/search.py`): Source ID, surname, title fragment, arXiv id and Crowdbotics/Fincons over tracked files outside `governance/` and `CHANGELOG.md`.
  - Hits are only the registry row, the `REFERENCES.md` entry, the index entry and the source's own brief.
  - One other hit: `evidence/primary/2026-xia-post-merge-fate-of-agentic-code.md` line 55 names P-2025-17 only as shared authorship (Courtney Miller). It carries no finding.
  - The "Krishna" hit in the P-2023-04 brief is a first name.
  - `Current use = REFERENCES.md` is right for all six, and the Xia mention is not a use.

### Doctrine, glossary and evidence README

Observed findings, source-author interpretation and repository interpretation are kept apart in all six briefs. Nonsignificant results are worded as "no significant difference" with "not an equivalence test" (P-2025-15; also the registry rows). Activity and perceived time saving are not called productivity. Vendor and conflict facts are stated:

- Crowdbotics sponsorship (P-2025-15).
- The intern at the studied company and public funding (P-2025-16).
- All-Microsoft authorship (P-2025-17).
- Notion Labs and Collov AI with unstated COI, flagged under the rubric (P-2025-18).
- Public funding (P-2023-04).
- No funding statement (P-2024-04).

Each brief has the `evidence/README.md` standard items, including the Repository integration audit and Independent review sections. The terms "repository interpretation", "source-author interpretation" and "Not established" are used as the glossary defines them.

## Commands (from `/tmp/rvfv`, `PYTHONDONTWRITEBYTECODE=1`)

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 9d5e4d1 --head HEAD`: fails with 1 issue, the Verified transition for the 26 sources requiring work record `independent_review = "Confirmed"`. This is the expected pre-review state.
- Also run: `git diff 9d5e4d1 daede27` on the registry and briefs, `pdftoppm` for the Figure 3 render, and the claim-check runs above.
- Not run (outside this part's list): unit tests, Repository Intelligence `verify`, `hypothesis_register check`.

## Findings (both non-material)

1. **`evidence/primary/2025-ulloa-product-manager-genai-delegation.md` line 220 (INT-2 row).**
   - Defect: the text says 'The register's "may support the ownership condition in INT-2/REQ-2" is not adopted'. That phrase is in the C2 Candidate Register (`governance/reviews/issue-147-2026-12-01-c2-candidates.json` line 840), not in the hypothesis register. In this repository "the register" normally means the hypothesis register.
   - Fix: replace `The register's "may support` with `The C2 Candidate Register's "may support`.
2. **`evidence/primary/2025-li-vibe-coding-product-teams.md` line 229 (INT-1 row).**
   - Defect: same ambiguity. 'The register's "May support the INT-1 mechanism qualitatively"' comes from the candidate register (json line 808).
   - Fix: replace `The register's "May support` with `The C2 Candidate Register's "May support`.
3. **Observation, no fix required (briefs of P-2023-04, P-2024-04, P-2025-15).** The retained dated sections still say the integration audit "stays `In progress`" (for example P-2023-04 lines 33-35 and 223-224). The new first section states that it supersedes those sentences, so this is history, not a defect.

## Metadata

- Every author and reviewer of this intake and this review is a Claude-family model. No human or non-Claude model has checked these sources. The model-diversity check remains outstanding for the maintainer (`governance/independent-review.md`, model diversity).
- Human decisions required: none for these six sources beyond the merge decision and the maintainer's cluster-level model-diversity decision. The Repository Gate stays red until the record-only commit sets `independent_review = "Confirmed"`.
- Same-PR rule reminders for the maintainer: merge as a merge commit while up to date with `main`; between the reviewed head `daede27` and the final head only the review record, the work-record value and regenerated Repository Intelligence may change. This review confirms only the exact head `daede27`.
- Other reviews: not read, not assumed.
