# Independent review 2: issue #147 (C2) final verification of 26 intake sources

Reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), clean read-only session, no access to the author's notes or to review 1. Date: 2026-12-16.
Author of the change: Claude Fable 5.2 (`claude-fable-5-2`). Brief authors: `claude-fable-5-2` and `claude-opus-5-5`.
Head: `daede27` at `/tmp/rvfv`, base `9d5e4d1`. Diff read in full for SOURCES.md, the two batch 14 briefs, the work record and the implementation record. The other 24 briefs were checked by script or by the diff, not read in full (see Reading).
Intended filing path: `governance/reviews/issue-147-2026-12-16-c2-final-verification-review-2.md`.
`verification_id` in the briefs: `issue-147-2026-12-16-c2-final-verification-review`.
Source IDs covered: P-2023-04, P-2024-04, P-2024-05, P-2024-06, P-2024-07, P-2025-15, P-2025-16, P-2025-17, P-2025-18, P-2025-19, P-2025-20, P-2025-21, P-2026-17 to P-2026-30.

## Outcome: Unresolved disagreement

I cannot give `Confirmed` on this head, because the mandatory reading is incomplete. I did not read 22 of the 26 briefs in full: P-2023-04, P-2024-04, P-2024-05, P-2025-15 to P-2025-21 and P-2026-17 to P-2026-19, P-2026-22 to P-2026-30. The reasons are my context budget and my choice to put effort into the full reviews of P-2026-20, P-2026-21, P-2024-06 and P-2024-07. This is not `Review unavailable`; a reviewer exists. It is an incomplete reading.

Every check I did run found no material defect. I recommend the caller either re-run this review with the 22 remaining briefs read in full, or have the maintainer decide whether the scripted checks below are enough for those 22. On the checks I completed, nothing found blocks `Confirmed`.

## Reading (line counts)

Read in full with the Read tool, which does not truncate long lines:
- AGENTS.md (511), DOCTRINE.md (210), GLOSSARY.md (379)
- .claude/agents/independent-reviewer.md (23), .claude/skills/independent-review/SKILL.md (27), .claude/skills/validator-pitfalls/SKILL.md (39)
- governance/independent-review.md (96), governance/status-model.md (78), governance/integration-audit.md (206), governance/evidence-review.md (149)
- evidence/README.md (150)
- evidence/SOURCES.md (164 numbered lines, over two reads with offset 131)
- the implementation record (196) and the work record (27)
- batch 3 reviews 1 to 3 (82, 73, 67) and batch 4 reviews 1 and 2 (76, 65)
- briefs read in full: P-2026-20 (358), P-2026-21 (329), P-2024-06 (693), P-2024-07 (672)

NOT read in full: the 22 other briefs listed above. For them I did the following:
- the diff of front matter and new sections
- a script for state consistency
- the claim check
- targeted passages for the sample

## Originals and SHA-256

- P-2026-20 paper.pdf: `39b2f4d75267d0e69e1c68b6f105915ea5ea2c5b795aaf8453b0862d1723fcb6` (31 pages)
- P-2026-21 paper.pdf: `c28a29ded7936c578c9875b424d574b5aceac48d73192b4fb84989a358447152` (20 pages)
- P-2024-06 ssrn-4877505.pdf: `ead389ddafa78f0e305f701f3a0e33416cbf8f9b754b1c023142ad22e8f54c8b` (74 pages)
- P-2024-07 ssrn-5007084.pdf: `d303f0132f13bb24cd2acbf34675cf7793de1bd991dc0e834bd31be70b290f35` (75 pages)
- ye.pdf: prefix `bf8b55b422181867`
- P-2023-04.pdf page 4 rendered at 220 dpi.
- The 19 plain-text copies from text-paths.txt.
- 22 arXiv abstract pages and hill.html in vercheck.

All hash prefixes match the briefs. For P-2026-20 and P-2026-21 the full text was converted three ways (raw, rawmode, layout). The claim-check hashes for each text copy are printed in the tool output; for the two main runs they are:

| Source | Mode | Text SHA-256 |
| --- | --- | --- |
| P-2026-20 | raw | `b68625ab…1c91c` |
| P-2026-20 | rawmode | `c1010f78…92a9d` |
| P-2026-21 | raw | `2e744f22…5c1030` |
| P-2026-21 | rawmode | `b1f99f82…e0fe606` |
| P-2024-06 | raw | `bae2cdae…2e110df` |
| P-2024-06 | rawmode | `aec98d5e…c968b` |
| P-2024-07 | raw | `a5b2dd87…ea260db3` |
| P-2024-07 | rawmode | `74382594…ec0cd` |

## Commands

All run with `PYTHONDONTWRITEBYTECODE=1`; scripts are in `/tmp/rvfv2scripts/`.
- Unit tests: 298 tests, OK.
- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- RI `verify`: fresh.
- Repository Gate (`--base 9d5e4d1 --head HEAD`): failed with exactly 1 issue, the expected one: the work record's `independent_review` value for the 26 Verified transitions.
- `tools/claim_check.py` on all 19 briefs with text paths, and on the four full-review briefs against my own pdftotext copies.
- Scripts written: `runcc.sh`, `quotemiss.py`, `use.py`, `state.py`.

## Per-check results

**1. State consistency.** A script over all 26 confirmed, for each brief:
- front matter has `Reviewed brief`, `Verified`, `2026-12-16`, `Confirmed`, the same `verification_id` and `current_use = REFERENCES.md`;
- one "Final verification proposal" section;
- the registry row matches;
- the primary index entry and the REFERENCES entry exist.

The registry diff changes exactly 26 rows, columns 3 and 4 only (`In progress` to `Verified`, `—` to `2026-12-16`). No other source's state changed. I did not diff the CHANGELOG entry or the `governance/memory.md` line.

**2. P-2026-20 and P-2026-21 (full review).**
- P-2026-20 claim check on both text modes: 39 quotes found, 1 not found; 53 numbers found, 1 not found.
  - The quote miss is "end-toend", a line-break hyphen artifact. It is verbatim in the original (§IV-D, Finding 10).
  - The number miss "02" is part of the Source ID P-2026-02. Disposed.
- P-2026-21 claim check: 22 quotes and 75 numbers, all found.
- I read both papers in full against the briefs: every locator, quote, direction row and strength item.
- Recomputed by script:
  - P-2026-20: Table X counts (11 human-anchored, 8 hard or unsolved, 2 in both, 9 of 11 and 4 of 10 not coded), 64.3%, 28,935 and 78.4%, 2.87, 84.6%, 0.31%.
  - P-2026-21: 27.6%, 97.59% (the paper prints 97.5%), 76.55%, 6.8%, 12.5%, 13.4%, 28.6%, 83 pull requests.
  - P-2026-21 approximate intervals: [−1.38, +0.18] and [−0.17, +1.17], matching the brief's rounded values.
- Earlier intake findings are all resolved in the text:
  - Batch 3 review 1 (F1 to F12): F1 and F4 are resolved. F2 (independence note naming P-2026-02, P-2025-12, P-2026-12) was checked against those briefs. F3 (precision marked Major, three major concerns, weak) holds. The non-material items F5 to F12 are applied.
  - Batch 3 review 2 (N1 to N5): N1 ("11 of 21", no "minority"), N2, N3 and N5 are applied. N4 is also reflected.
  - Batch 3 review 3: M1 ("agent-written tests", with the note that the paper does not say they come from the same agent) is resolved. O1 ("were not coded with it") is resolved.
  - Batch 4 review 1 (M1, M2, N1 to N10): M1 ("no protective association that survives correction") and M2 are resolved. N6 (5,324) and N7 are applied.
  - Batch 4 review 2: A1 ("only nominally significant protective estimate") is resolved. B1 (intervals, 0.2 and 1.4 points, nominal subgroup) is resolved. B2 (author experience, 64 against 116) is resolved. B3 (98 repositories, caution on nonsignificant correlation) is resolved.
- No material discrepancy in either brief. The maintainer-limit status is cleared on substance, subject to the incomplete-reading caveat above.

**3. P-2024-06 and P-2024-07 (N21 to N24).**
- N21: the ALT-5 wording now says the Copilot term is re-estimated in each check, with Panel C replacing it. Table A16 note: "we replace the Post-dummy with three alternative measures of VC cycles". Panels A and B and Table 4 columns V and VI are all significant. Correct.
- N22: Table A15 N values are 15,977, 12,299, 18,295, 14,139, 15,977, 18,295. The ratios 76.3, 77.8, 69.1, 62.5, 72.7 and 79.4 are correct. The note names no release date. Correct.
- N24: Table 4 gives −3.084, −2.802, −2.526, −2.637 against Table 2's −4.793 and −3.843, so 64.3, 72.9, 52.7 and 68.6 percent: "53% to 73%" is right. The attention interaction −0.434 (0.124) is right. The A15 attention interaction is not significant in two of three columns and 10% in the third, as stated.
- N23: Table C6 gives 0.058, 0.044, 0.022 and −0.112, −0.089, −0.070. At 10%, 0.022/0.054 = 41% and 0.070/0.100 = 70%. Correct.
- Claim-check misses for the two briefs are all figure-read or computed values that the briefs label as approximate; quotes all found (43 and 41). The E3 cap text matches `governance/hypothesis-evaluation.md`.

**4. Audit claims.**
- (a) A search by script over tracked files outside `governance/` and `CHANGELOG.md` for the Source ID and arXiv id found only: the registry, `REFERENCES.md`, the primary index, the source's own brief, and dependence notes in other briefs. It found no use in `report/`, `README.md`, `protocols/` or `research/`. `Current use = REFERENCES.md` is right. The mention of "Hoffmann et al." in the Chen–Stratton brief describes P-2026-04's own figure and is correctly not counted as a use.
- (b) The saved pages for all 22 arXiv sources show the same latest version the registry records. The DOI page for P-2026-21 shows 5 October 2026. The P-2025-21 hash prefix matches. The stated limits for the two SSRN sources (maintainer-supplied files identified by hash, newer SSRN versions not excluded) are honest and sufficient. I did not open SSRN. The P-2025-21 limit ("a linked later version was not opened") is stated in its registry row and is acceptable.
- (c) The E7 table: all 19 claim-check counts match the implementation record exactly. Every miss disposition is verified:
  - P-2023-04 Figure 3, page 4 rendered: Q5 feasibility 5,68 and 5,80, Q2 feasibility 6,28 and 6,20, Q5 unambiguity 6,40.
  - P-2024-04: the quote crosses a page break, and the first part is present.
  - P-2025-15: "p < 0.001" restates 1.18E-06 and 1.30E-08.
  - P-2026-24, -25, -26, -27 and -28: all quote misses are hyphenation artifacts, confirmed by a script that strips hyphens and spaces.
  - 54.6% (58,353 / 106,878) and 21.3% (46,320 / 217,437) recompute as stated.
  - I did not independently re-open the §4.5 "93.3%" and §5.2 "26,963" figures of P-2026-25.

**5. DOCTRINE and GLOSSARY, evidence/README.**
- In the four briefs I read in full, observed findings, source-author interpretation and repository interpretation are kept in separate sections.
- Nonsignificant results are worded as "no detected difference" or "not an equivalence test".
- Vendor affiliation and sponsor are flagged.
- Activity counts are not called productivity.
- Each brief has the required sections (citation, status, method, findings, interpretation, limits, uses, audit, review), and each registry row and index entry exists.
- For the other 22 I checked only the sections and index entries by script. I found no departure, but I did not read them.

**6. Sample of 8 other briefs**, against the plain-text originals, four or more items each. Where the table says "found in original", the claim check also found the numbers, and I read the surrounding text for the cited ones.

| Brief | Items checked against the text |
| --- | --- |
| P-2025-15 | n = 50, one-hour baseline, p = 1.18E-06 and 1.30E-08 |
| P-2026-22 | four elicitation approaches (document count); the seven-criteria regex did not match, but the claim check found the number in the full text |
| P-2026-24 | 648,959 lines, 2,794 PRs, 215 repositories, HR 0.83 [0.75, 0.93] |
| P-2026-27 | 83.21%, 21.78%, 16.76%, 1,543 and 1,695 commits |
| P-2026-17 | 34 participants, macro F1 |
| P-2026-19 | 72 participants, 21.54 mean failures |
| P-2025-16 | syntactic and rejection-rate findings |
| P-2026-29 | F1 0.440 to 0.682, 9 to 18 of 40 |

No discrepancy in any item.

## Findings (all non-material)

1. `evidence/primary/*.md` (all 26 briefs, "Final verification proposal" section) and the implementation record name `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md` as the confirming record and as the `verification_id` stem. This review is filed as `-review-2.md`.
   - Fix: file review 1 under the stem `issue-147-2026-12-16-c2-final-verification-review` so the `verification_id` resolves to a real record. If it is not filed, change the `verification_id` and the named record in the 26 briefs, the implementation record and the work-record comment to this review's stem.
2. `2024-asam-heller-genai-startup-funding.md` line 689 and `2024-hoffmann-generative-ai-nature-of-work.md` line 667. The text "Its five non-material observations (N21 to N25) are not applied in this change; they are carried to the final verification" is now stale in a brief that applies N21 to N24.
   - Fix: replace it with "N21 to N24 were applied in the final verification of 2026-12-16; N25 was recorded there and not applied."
3. Implementation record, Review state section. It says the 22 other sources' intake review "was `Confirmed`", while P-2026-20 and P-2026-21 are exceptions that need a full review. This is correct as written. After a `Confirmed` outcome here, add one line saying the maintainer-limit status of P-2026-20 and P-2026-21 is cleared by this review.

## Samples and what was not checked

- Reading of the 22 other briefs: not done in full, as stated.
- Did not open: SSRN pages, version 1 to 4 of 2608.25202, replication packages, the research/ register cards beyond the existence check, CONTRIBUTING.md (no PR opened by me).
- Targeted reading of the 18 briefs and the two matrices not touched by this change: not done.

## Metadata

- This is review 2 of the change, run because review 1's reading was incomplete.
- Model diversity: I am Claude Sonnet 5.5. The batch 14 briefs (P-2024-06 and P-2024-07) record Claude Sonnet 5.5 as their intake reviewer in three clean sessions. That makes me the same model family and model as those intake reviewers, though not the same session, and I did not write any of the work. Every author and reviewer in this intake is a Claude-family model. No human or non-Claude review covers it (implementation record open item 4).
- Human decisions required: (1) whether the scripted-only coverage of the 22 unread briefs is acceptable, or whether a further full read is wanted; (2) file review 1 or re-point the `verification_id` (finding 1); (3) the maintainer's pending questions in the implementation record (the E3 cap for P-2024-07, unstated conflicts of interest, routing of the C1 coding results, the model-diversity check).
