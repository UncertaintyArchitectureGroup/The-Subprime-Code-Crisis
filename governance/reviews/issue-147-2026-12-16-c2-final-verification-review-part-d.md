# Independent review, final verification of the C2 intake, Part D (file as `governance/reviews/issue-147-2026-12-16-c2-final-verification-review-part-d.md`)

- Part: D. Source IDs: P-2026-30, P-2025-19, P-2025-20, P-2024-05, P-2025-21.
- Head `daede27`, base `9d5e4d1` (`origin/main`), date 2026-12-16.
- Change author: claude-fable-5-2. Briefs by claude-fable-5-2 and claude-opus-5-5.
- Reviewer: claude-sonnet-5-5 (Sonnet 5.5), session `session_01K7YjB1KYFN27bYPXvtxJa3`. Neither the change author nor a brief author. Author's notes not seen.
- Mode: read-only, no network. Only `/tmp/rvfv`, `/tmp/rvfvsrc`, `/tmp/rvD` and my five text paths were opened. Scripts are in `/tmp/rvD/`.

## Outcome: Confirmed (for these five Source IDs only)

No material finding on this exact head. Two non-material findings (F1, F2) are listed below. Confirmation covers the five briefs, their registry rows, index entries and REFERENCES entries. Nothing here covers the other 21 sources.

## Mandatory reading, each read in full, every line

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
| evidence/SOURCES.md | 164 (read in two parts) |
| governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md | 196 |
| Brief P-2026-30 (`2026-ghimire-agent-context-files-architecture.md`) | 323 |
| Brief P-2025-19 (`2025-borg-echoes-of-ai-maintainability.md`) | 479 |
| Brief P-2025-20 (`2025-cao-ai-coding-digital-entrepreneurship.md`) | 386 |
| Brief P-2024-05 (`2024-yeverechyahu-copilot-open-source-innovation.md`) | 459 |
| Brief P-2025-21 (`2025-ye-genai-effort-reallocation-firm-value.md`) | 462 |

The `wc -l` counts for the five briefs are 323, 479, 386, 459 and 462 (the figures above come from the Read tool's last line number).

## Per source

| | P-2026-30 | P-2025-19 | P-2025-20 | P-2024-05 | P-2025-21 |
| --- | --- | --- | --- | --- | --- |
| claim_check quotes (found / not found) | 29 / 0 | 47 / 0 | 15 / 0 | 21 / 0 | 15 / 0 |
| claim_check numbers (found / not found) | 74 / 0 | 157 / 1 | 92 / 1 | 184 / 6 | 197 / 4 |
| Sections read by the tool | design; findings; interpretation; strength; limitations | same | same | same | same |
| Original text SHA-256 prefix | ac6dd80e | 79c3e9b7 | 7007350e | 34f59a93 | a1ba28a5 |

Every miss was disposed of:

- **P-2025-19.**
  - "150" is computed: 225 assigned − 75 valid = 150.
- **P-2025-20.**
  - "−0.015" is computed: 0.022 − 1.96 × 0.019 = −0.015. The estimate 0.022 (0.019) is in Table 8.
- **P-2024-05.**
  - "1,652" is computed: 2,000 − 348. The 348 is in the text.
  - "79.5%" and "400" are the printed 79.50% (Table C1) on "200 Python and 200 R commit messages".
  - "−3.5" and the "95%" of Figure 5 are figure reads. I had no figure image, so I could not check them; the brief labels them approximate. Figure 4's "99% confidence interval bars" is in the text.
  - The second "95%" (line 371) is the same Figure 5 item.
- **P-2025-21.**
  - "−5", "−3" and "−5" are quarter labels of Figure 4. I rendered page 41 of `ye.pdf` and read the figure:
    - Right panel: quarters −5, −3 and −2 are about 0.065, 0.07 and 0.05 with intervals above zero, against about 0.06 to 0.10 for quarters 0 to 4 and about 0.19 for 5+. The quarter-4 interval includes zero.
    - Left panel: −7+ is about 0.027 with an interval above zero, −6 about 0.02 touching zero, −5 to −2 within ±0.01, and after the launch about 0.01 to 0.05. This matches the brief.
  - "49.4%" is computed: 12,858 / 26,026.

Hand-checked against the originals, with locators:

- **P-2026-30.** Fifteen items, all match.
  - Abstract and §4.1: 2.2% real errors (1.9% to 2.6%), READMEs 3.5% (2.7% to 4.6%), 4.9% vs 5.5%.
  - §4.2: 61% fixed; 445 stale claims (39%) at a median of 59 days.
  - §4.3 and Fig. 6a: 33 of 184; 50 of 51 still broken; "Only 4 rules held"; 5 of 40 missed breaks; 26 of 33 and 24 of 33; 14 of 58 and 19 of 126.
  - §4.3 (commit comparison):
    - 7,480 commits; 1,728 agent-assisted (1,332 + 65 + 331).
    - 14 confirmed breaks (5 + 9).
    - OR 2.6 (0.7 to 10.2, p = 0.21); "Only 8 of the 51 projects".
    - OR 2.4 (0.9 to 6.5, p = 0.13); leave-one-out 1.9 to 5.4; 54,000 commits; 29 repairs with 2 agent-assisted.
  - §3.7 and §6: 3 of 53 unmarked agent commits; second reviewer accepted 34 of 35.
  - Declarations: "Funding. Not applicable"; no competing interests.
  - Direction row DES-1 (OR 2.6, 14 breaks), the "Confounding: Major concern" item, and registry 0.29% vs 0.16% (5/1,728; 9/5,752) are correct.
- **P-2025-19.** Sixteen items, all match.
  - §4.2.1: medians 136 and 173; −37 (−90 to +38), p = 0.56; Bayesian −12.59% (−45.77% to +32.68%), P = 76%.
  - §4.2.2: perceived productivity 3.95 vs 4.06, p = 0.37; −1.26 SD (−2.46 to +2.31); P = 84%.
  - §4.3.1: CodeHealth 8.49 vs 8.44, p = 0.24, d = 0.28; Bayesian +0.10 (+0.02 to +0.19).
  - §4.3.2: coverage difference 0 (−0.01 to 0.01), p = 0.49.
  - §3.4.1: power 0.57 and 0.17; target 128.
  - §3.3.2: 73 of 151 (48.3%).
  - §4.4: 30.7%, p = 0.0029.
  - Table 7: added lines 642.74 vs 216.41, medians 123 and 166.
  - §4.1.3 and Table 8: four AI developers above 2,000 lines; Complex Method 55% (22) vs 31% (11).
  - §4.4.2: Bumpy Road 72% vs 46%.
  - §4.2.1, §5.1: 55.9%, about 60% and 59.6%.
  - §4.1.2: "24 were not evolved" of 75, with 76 recorded in the brief; 92.2% professionals.
  - Direction row DES-1; Selection and Conflict-of-interest items; the CodeScene employment quote.
- **P-2025-20.** Fourteen items, all match.
  - Table 3: 0.205 (0.067); "21% (p = 0.002)"; 2021 interaction −0.017 (0.063).
  - Table 4: 0.051 (0.025); average 34.3%.
  - Table 5: −0.035 (0.018), −0.058 (0.019); with controls −0.031 (0.019), −0.051 (0.020); 2021 survival −0.017 (0.014).
  - Table 6: triple interaction 0.069 (0.036); pre-period Expo. Partial × Sftw. Expr. −0.055 (0.028).
  - Table 7: 0.036 and 0.068; 2021 −0.011 (0.016); 2023 0.021 and 2024 0.024.
  - Table 8: 0.110 (0.037), 0.145 (0.038); without a software-experienced founder −0.006 and 0.022; triple interactions 0.095 and 0.098; pre-period −0.092 and −0.087.
  - Table A5 column 6: 0.038 (0.017).
  - Sample: 41,487 and 33,155; 310 clusters; "retain 82%".
  - Appendix A1 "Assume modern AI tools (2024-2025 capabilities)"; Bright Initiative funding.
  - Direction row INT-1 and the Measurement item.
- **P-2024-05.** Seventeen items, all match.
  - Table 3: 6.816 (39.55%) on a pre-launch mean of 17.235; balanced 5.496 (31.89%); SDiD 4.894 (28.40%); within-Python 4.638 (27.13%), 4.328 (25.31%), 3.431 (20.07%).
  - Table 4: 0.800 vs 6.016; 0.626 vs 4.870; 0.600 vs 4.226.
  - Table 5: 1.472 vs 2.299.
  - Tables A2 and A3: 4.979 (0.653) and 0.822 (0.267).
  - Appendix A5 and A6: log 0.186 and 0.397; 0.191 and 0.259.
  - Appendix B (Rust vs Haskell): 0.094 vs 0.099 by function; the message-classification pair (0.093 vs 0.114) from the brief was not rechecked.
  - Table 7 (§5.3.2): 0.288 and 0.948.
  - Table A4: 0.094.
  - Sample and tools: 1,187 and 1,373 pairs; 272 thousand vs 273,000 commits; 720 million tokens; Horizon 2020 funding; "lower bound" quote.
  - "exogenous" and "likely endogenous" quotes.
  - Appendix D "def" rule; Table C1 79.50% and kappa 0.72.
  - Direction row INT-1.
  - Brief arithmetic recomputed: 6.816/17.235, 6.016/6.816, 13.40/15.91.
- **P-2025-21.** Seventeen items, all match.
  - Table 6: −0.0021 (−1.42), −0.0065 (−2.66), total 0.0006 (0.32), −0.0012 (−0.39), 0.0002, −0.0019; N 194,973.
  - Table 3: 0.0116 (2.39), 0.0574 (2.63); senior totals 0.0167 and 0.0924; 0.0942 (2.09).
  - Table IA3: 0.0167 (4.60), 0.0263 (3.03).
  - Table 7: 0.4382 (2.21); 1,995 repositories; 0.0636; value 0.0796 (1.68), 0.0747, pre-event 0.0523 (2.06) and 0.0557 (1.40); 0.3012 and −0.4256, N = 1,666.
  - Table 9: −8.9922, −9.0036, 16.3546, sum −1.64; 21.9545 (N = 96) and 7.8709 (N = 95).
  - Table 2 (Jan 2021 to Jun 2022): coding events 24.81 (high exposure) vs 35.37 (low), exposure mean 0.81.
  - Sample sizes: 168,085 repositories; Erasmus Trustfonds.
  - Figure 4 (rendered, above).
  - Direction row INT-1 and the Confounding item.

State, index and references:

- **Registry.** For all five rows, only the two state cells changed (In progress to Verified; — to 2026-12-16). I checked by script: no other column or line differs. All five rows are in the `Verified` / 2026-12-16 state.
- **Front matter.** For all five briefs:
  - `evidence_review = Reviewed brief`, `integration_audit = Verified`, `last_verified = 2026-12-16`.
  - `verification_id = issue-147-2026-12-16-c2-final-verification-review`, `independent_review = Confirmed`, `current_use = ["REFERENCES.md"]`.
  - These agree with the registry.
- **Briefs.** Each has the new first section, the "Integration status" bullet and the "Independent review" bullet. Nothing else changed apart from front matter.
- **Index and references.** `evidence/primary/README.md` (lines 68 to 72) and `REFERENCES.md` (lines 295, 300, 305, 310, 315) are byte-identical to base and agree with the briefs and rows.
- **Work record and changelog.** The work record says `independent_review = "Corrections required"` (the expected pre-review value). The changelog entry is present.

Version:

- The saved abstract pages (`2611.29916.html`, `2507.00788.html`, `2511.06545.html`, `2409.08379.html`) list:
  - P-2026-30: only v1, 23 November 2026.
  - P-2025-19: v1 1 July 2025, v2 18 December 2025, v3 26 February 2026, with the comment "Preprint of study preregistered at ICSME 2025…".
  - P-2025-20: v1 9 November 2025, v2 8 May 2026, v3 8 September 2026.
  - P-2024-05: v1 12 September 2024, v2 13 May 2025, v3 10 June 2025, v4 24 May 2026.
- Each matches the brief and its "Version check" bullet.
- `ye.pdf` SHA-256 is `bf8b55b422181867…`, the same as the prefix in the brief and registry.
- Limit: I checked only the author's saved copies.
- The Empirical Software Engineering version of P-2025-19 and the later version linked from Ye's title page are unread; both are stated as unread.

Use search:

- I searched all tracked files outside `governance/` and `CHANGELOG.md` for the Source ID, first-author surname, title fragment and arXiv id (script `/tmp/rvD/search.py`).
- The only uses are `REFERENCES.md`, the registry row, the primary index and the source's own brief. So `Current use = REFERENCES.md` is correct. No report, README, protocol or register text uses these sources.
- Mentions in other briefs (all checked):
  - Asam-Heller lines 66 to 83.
  - Hoffmann lines 82 to 89.
  - Kim lines 54 to 58.
  - The Ye brief itself (lines 60 to 68), for P-2024-05.
- They carry only design and dependence facts, no unverified finding of these sources, and the design facts match the verified briefs. For example, Ye cites Yeverechyahu and not Xu et al. (text-checked), and Cao cites Demirer et al. (text-checked).
- Surname hits "Cao" (P-2025-18) and "Ye" belong to other sources and authors.

Doctrine, glossary and evidence/README check: pass.

- Observed findings, source-author interpretation (own sections) and repository interpretation are kept apart.
- Non-significant results are worded as "no significant change", "not evidence of equivalence" or similar. Examples: Ghimire OR 0.7 to 10.2, Borg null results, Cao financing without a software-experienced founder, Ye project starts. None is worded "no effect" except in quoted author sentences, which are marked as the authors' and caveated.
- Activity is labelled as activity: Ye "favourable for activity", Yeverechyahu "volume of commits", Borg "perceived productivity" as the paper's own measure.
- Vendor and conflict facts are stated:
  - Borg: CodeScene employment of the first author, and Equal Experts.
  - Cao: Bright Data funding.
  - Yeverechyahu: EU and NYU funding.
- Cao, Yeverechyahu and Ye rate an unstated conflict-of-interest statement "No concern" with reasons and flag the question. That is the intake's known open item (record item 2), not a new defect.
- The briefs meet the 14-item brief standard and the audit and review templates.

## Commands

All run from `/tmp/rvfv` with `PYTHONDONTWRITEBYTECODE=1`.

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 9d5e4d1 --head HEAD`: exactly one issue, the expected one: "Verified transition introduced for … requires work record independent_review = "Confirmed"". It is raised because the work record still says `Corrections required`.
- `python3 tools/claim_check.py <brief> --source <text>` for the five briefs: counts above.
- Not run (outside this part's list): the unit tests, RI `verify`, the register check.
- Scripts and images: `/tmp/rvD/g.py` (normalised text search), `/tmp/rvD/reg.py` (registry diff), `/tmp/rvD/search.py` (use search), `/tmp/rvD/img/*.png` (Ye pages 22, 23, 24 and 41).
- Originals: the five text paths from `/tmp/rvfvsrc/texts/text-paths.txt`; `ye.pdf` for the Figure 4 read; the four saved abstract pages.
- Not opened: any original PDF for P-2024-05, so Figures 4 and 5 there remain figure reads I did not check.

## Findings (both non-material; no correction is needed for `Confirmed`)

F1. Literal `\n` characters in two Independent review bullets. These were in the base and are carried through unchanged.
- Files and lines: `evidence/primary/2025-cao-ai-coding-digital-entrepreneurship.md` line 383 and `evidence/primary/2024-yeverechyahu-copilot-open-source-innovation.md` line 456.
- Defect: the text reads `…were applied afterwards\n  without a further review; 2 and 3 were not applied; 5 was not accepted\n  (see the implementation record).`
- Replacement: three real lines, "…were applied afterwards", "  without a further review; 2 and 3 were not applied; 5 was not", "  accepted (see the implementation record)." Pure formatting; no meaning changes.

F2. The routing sentence is stale after this change and contradicts the implementation record.
- Files and lines: `evidence/primary/2024-yeverechyahu-copilot-open-source-innovation.md` lines 300 to 302 and `evidence/primary/2025-ye-genai-effort-reallocation-firm-value.md` lines 291 to 292.
- The briefs say routing to C1 "is left to the final verification of this intake". The final verification PR does not route; implementation record open item 3 says routing is "a later C1 decision".
- Replacement for the Yeverechyahu brief: "Routing it there is a later C1 decision (final verification implementation record, open item 3); C1 matrices are not changed in this PR."
- Replacement for the Ye brief: "Routing to C1 is a later C1 decision (final verification implementation record, open item 3); C1 matrices are not changed in this PR."
- This is a dated-history statement in a brief that the new first section says "supersedes the state sentences". I mark it non-material.

Not findings: each brief's "Current state — 2026-12-15" section still says "In progress" and "this PR does not propose Verified". The new first section explicitly supersedes it, so it is stated history. The 21-vs-22.8% difference in Cao and the 55.9% / about 60% / 59.6% spread in Borg are recorded in the briefs as found in the originals.

## Metadata

- This part reaches its own outcome; no other review record was opened.
- Model diversity: the author, the brief authors and this reviewer are all Claude-family. No human or non-Claude check covers this part.
- Human decisions required:
  - The E3 cap, the unstated-conflict rubric reading, and the routing of the coding-node results to C1 (implementation record, open items). None blocks these five sources.
  - Model-diversity check (open item 4).
- Condition for the `Verified` state to stand: Confirmed on the exact head `daede27`, with the PR merged as a merge commit while up to date with `main`. Per the same-PR rule, only a record-only commit may follow this review.
