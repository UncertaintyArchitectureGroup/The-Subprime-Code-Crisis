# Independent review record: issue #147 (C2), final verification of the 26 intake sources

## Header
- Issue: #147; live plan #143.
- Reviewed commit: `daede27` (`git rev-parse --short HEAD` in `/tmp/rvfv`; working tree clean).
- Base: `origin/main` = `9d5e4d1`. The change is one commit (`git diff 9d5e4d1 daede27`, 32 files).
- Date: 2026-12-16.
- Author of the change: `claude-fable-5-2`. Author of the briefs: `claude-fable-5-2` for most, with some batches written by `claude-opus-5-5` source-reviewer agents; the two batch 14 briefs by `claude-opus-5-5`.
- Reviewer: `claude-sonnet-5-5` (Sonnet 5.5), a model that wrote neither the change nor the briefs. Role `independent-reviewer`, skills `independent-review` and `validator-pitfalls`. This session has no identifier of its own.
- Access: read-only. No access to the author's notes; I saw only the repository, the saved originals and the author's saved tool output. Network: I re-fetched 4 arXiv abstract pages only.
- Mode: full review of P-2026-20 and P-2026-21; delta review of the four wording changes N21 to N24 in P-2024-06 and P-2024-07; audit-claim checks; sample of other briefs.
- Round: 1 of this change.

## Outcome: Confirmed

- `verification_id` confirmed: `issue-147-2026-12-16-c2-final-verification-review`.
- Date confirmed: `Last verified = 2026-12-16`.
- The outcome covers exactly these 26 Source IDs, on head `daede27`:
  - P-2023-04, P-2024-04, P-2024-05, P-2024-06, P-2024-07.
  - P-2025-15, P-2025-16, P-2025-17, P-2025-18, P-2025-19, P-2025-20, P-2025-21.
  - P-2026-17, P-2026-18, P-2026-19, P-2026-20, P-2026-21, P-2026-22, P-2026-23, P-2026-24, P-2026-25, P-2026-26, P-2026-27, P-2026-28, P-2026-29, P-2026-30.
- I found no material finding for any of the 26. P-2026-20 and P-2026-21 were reviewed in full against the PDFs. Every earlier finding for them is resolved in the present text. Four non-material observations follow (O1 to O4).
- This confirms only the head above. The same-PR rule allows only a record-only commit after this review (review record, work-record value, RI rebuild). Confirm with `git diff --name-only daede27 HEAD` before merge, and merge as a merge commit while the head is up to date with `main`.

## Reading
- `AGENTS.md`: all 511 lines, in full.
- Read in full:
  - `governance/independent-review.md` (96 lines), `governance/status-model.md` (78), `governance/integration-audit.md` (206), `governance/evidence-review.md` (149).
  - `.claude/agents/independent-reviewer.md` (23); the two skills (text supplied in the task).
  - The implementation record (196 lines).
  - The K19 and K39 briefs in full; the earlier review records for them (batch 3 reviews 1 to 3, batch 4 reviews 1 and 2), read from "Outcome" to the end.
  - The batch 14 review 3 record from its outcome section.
  - The diffs of both batch 14 briefs; the diff of the Ronanki brief as a template for the other 24 (the others were checked by script).
- `evidence/SOURCES.md`: all 164 lines opened. Lines 1 to 83 came through a view that cut each row at 1,500 characters. The rows were then checked in full by script (check 1) and the rest of each row was read for the sampled sources.
- Declared as not read, because they are outside what this change touches: `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `CONTRIBUTING.md` (no PR opened by me), `governance/templates.md`, `hypothesis-evaluation.md` beyond the direction vocabulary, and the owning issue text (not reachable offline; I judged scope from the work record and implementation record).
- Repository-use search covered all tracked files outside `governance/` and `CHANGELOG.md`.

## Originals opened (untrusted; Python run with `python3 -I`; scripts in `/tmp/rvfvscripts/`)

| Original | SHA-256 |
| --- | --- |
| `/tmp/rvfvsrc/k19/paper.pdf` (P-2026-20, arXiv 2608.25202v5) | `39b2f4d75267d0e69e1c68b6f105915ea5ea2c5b795aaf8453b0862d1723fcb6` (matches the brief's prefix `39b2f4d75267d0e6`) |
| `/tmp/rvfvsrc/k39/paper.pdf` (P-2026-21, LIPIcs.ESEM.2026.84) | `c28a29ded7936c578c9875b424d574b5aceac48d73192b4fb84989a358447152` (prefix matches) |
| `/tmp/rvfvsrc/k48/ssrn-4877505.pdf` (P-2024-06) | `ead389ddafa78f0e305f701f3a0e33416cbf8f9b754b1c023142ad22e8f54c8b` (prefix matches) |
| `/tmp/rvfvsrc/k62/ssrn-5007084.pdf` (P-2024-07) | `d303f0132f13bb24cd2acbf34675cf7793de1bd991dc0e834bd31be70b290f35` (prefix matches) |
| `/tmp/rvfvsrc/vercheck/ye.pdf` (P-2025-21) | SHA-256 prefix `bf8b55b422181867` (matches) |
| `/tmp/rvfvsrc/vercheck/*.html` (22 arXiv pages and `hill.html`) | read, not hashed |
| `/tmp/rvfvsrc/texts/P-2023-04.pdf` | page 4 rendered |
| `/tmp/rvfvsrc/texts/P-2026-25.flow.txt` | read |
| The 19 text paths in `text-paths.txt` | read, used for claim checks |

Extractions I made:
- `pdftotext` raw and `-layout` copies of all four PDFs, in `/tmp/rvfvscripts/t/`.
- K19 text SHA-256s: raw `b68625ab…c91c`, layout `15773efe…d8e`.
- K39 text SHA-256s: raw `2e744f22…1030`, layout `9a81c3b1…cb`.
- K48 layout copy: `8da404b7…d`; K62 layout copy: `6eab4fd8…c`.

## Commands and results (from `/tmp/rvfv`, `PYTHONDONTWRITEBYTECODE=1`)

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed. |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed. |
| RI `verify` | Repository Intelligence context is fresh. |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK. |
| `python3 tools/repository_gate.py … --base 9d5e4d1 --head HEAD` | FAILED with exactly 1 issue: "Verified transition introduced for [the 26 IDs] requires work record independent_review = "Confirmed"". No other gate issue. |
| Scratch clone `/tmp/rvfvscripts/clone` at `daede27`, work-record value set to `Confirmed`, committed there, same gate | Repository Gate passed. |

Scripts I wrote:
- `state.py`: check 1.
- `recompute.py`: ratios.
- `usage.py`: repository-use search.

## Per-check results

**Check 1: state consistency. No defect.**
- The registry diff has 26 removed and 26 added rows. In each, only columns 4 and 5 differ: `In progress` to `Verified`, and `—` to `2026-12-16`. No other row changed.
- For each of the 26 briefs, by script:
  - Front matter: `evidence_review = Reviewed brief`, `integration_audit = Verified`, `last_verified = 2026-12-16`, `verification_id = issue-147-2026-12-16-c2-final-verification-review`, `independent_review = Confirmed`, `current_use = ["REFERENCES.md"]`.
  - The registry row agrees and links the brief.
  - The "Final verification proposal" section, the "Integration status: **Verified** proposed" bullet and the "Final verification (2026-12-16)" independent-review bullet are all present.
- The removed lines in all briefs are only the state lines, the old "In progress" bullet and (in K19 and K39) the old `Corrections required` value. The only other body changes are the N21 to N24 edits in two briefs.
- Registry `Current use` is `` `REFERENCES.md` `` for all 26. All 26 have a REFERENCES entry whose URL matches the registry row, and an entry in the primary index.

**Check 2: P-2026-20 and P-2026-21, full review. No material defect.**

*P-2026-20 (K19).*
- E7 raw mode, 39/1 quotes and 53/1 numbers, as the author reported.
  - The one miss is "end-to-end" (the extraction lost a line-break hyphen). Verbatim in the original at raw line 1563, in §IV-D Finding 10.
  - "02" is part of the Source ID P-2026-02.
- Layout mode splits the two columns, so its 30 quote misses are an artefact. Raw mode is the valid run.
- I read §I to IX of the paper and Appendix B (LLM judging), C (Table VII), D, H and J (Table X) against the brief. Findings that match:
  - Design counts: 23 communities, 70 terms, 1,497 records, 154 coded, 99 relevant, 47 records coded twice.
  - Interviews: 21 (8 tool makers, 13 users), May to September 2026, 39 to 106 minutes.
  - SpecMine: 470,795 files in 73,030 repositories; sample 266 repositories and 36,890 files.
  - Repository shares: 77.6% and 58.2% (Finding 1), 82.0% (Finding 2), 98.3% and 68.5% (Finding 3), 81.5% (Finding 4).
  - OpenSpec 28,935 / 36,890 = 78.4%; 19,067 / 6,644 = 2.87; (165 + 71) / 279 = 84.6%; 99 / 154 = 64.3%; 266 / 85,300 = 0.31%.
  - Table X Finding 3: 11 coded human-anchored verification, 8 coded "hard or unsolved", 2 in both (P1, P16), so 9 of 11 and 4 of 10 not coded with it.
  - Appendix H test participants (five named, plus P16).
  - Appendix B quote-match 98.3% / 99.4%.
  - Gemini CLI listed for Conductor in Table VII; one Google author; funding NSF, CMU fellowship, Google gift.
- All locators (§ and Finding numbers), the rival-account quote in §V-D, the §V-C quotes and the §VI limits are correct.
- All earlier findings are resolved in the present text:
  - Review 1: F1 (REQ-2 row qualified), F2 (independence note names P-2026-02, P-2025-12, P-2026-12; "Shyam" appears in all three briefs), F3 (precision Major, three major concerns), F4 (registry row), F5 to F12.
  - Review 2: N1 ("about half", 11 of 21), N2 ("fewer reports", supported by Table X: 2 of 11 against 6 of 10), N3 (heading label), N4, N5 (appendix access list).
  - Review 3: M1 (no "same agent" claim; the brief says the paper does not state it), O1 ("not coded with it"), O3.
- Directions use the repository's established vocabulary (`Cannot distinguish`, `Context`). Cards REQ-1, REQ-2, ALT-6 (6b) and TST-1 exist.

*P-2026-21 (K39).*
- E7: 22/0 quotes and 75/0 numbers in both modes.
- I read the paper from abstract to references and checked these against the brief:
  - The matched estimates (−0.6 pp, p = 0.133, 17,375 pairs; +0.5 pp, p = 0.146, 19,648 pairs; rates 14.7 / 15.2 and 15.2 / 14.7).
  - Within-author results, quality coefficients, Table 6 rows (including 5,324 SZZ-covered AI-tagged PRs), Table 7, Table 8, §5.6.5, §5.6.10 and §5.6.11.
  - Table 2 shares (46.7 + 29.8 + 21.0 = 97.5%).
  - REQ-1 evidence (median 64 against 116, §6.1), the limits in §7.1 to §7.4, and P-2026-20's reference [28] (an SSRN working paper, not this paper).
- Recomputed: the approximate intervals. From the estimate and p-value, defects −0.6 with p 0.133 gives about [−1.38, +0.18]; rework +0.5 with p 0.146 gives about [−0.17, +1.17]. The brief's [−1.4, +0.2] and [−0.2, +1.2] are right and labelled as the brief's approximations.
- Also recomputed: 24,298 / 88,052 = 27.6%; 100,247 − 12,195 = 88,052; 9,754 / 77,814 = 12.5%; 11,820 / 88,052 = 13.4%; 25,209 / 88,052 = 28.6%; 1 / 0.012 = 83.
- All earlier findings are resolved:
  - Batch 4 review 1: M1, M2, N1 to N10.
  - Batch 4 review 2: A1 ("only nominally significant protective estimate"), B1 (the REQ-2 row now gives the interval basis, 1.4 points and the subgroup), B2 (author experience added), B3 ("98 repositories", with the caution on a nonsignificant correlation).
- The DOI landing page (`hill.html`) shows publication date 2026-10-05, CC BY 4.0 and pp. 84:1 to 84:20.
- The "No concern" conflict-of-interest mark follows precedent and is flagged for the strength raters in the author's open item 2 (see O4).

**Check 3: P-2024-06 and P-2024-07, N21 to N24. No defect.**
- N21 matches the note to Table A16: "we replace the Post-dummy with three alternative measures of VC cycles". The edit says Panel C replaces the Copilot term.
- N22 matches the originals:
  - Table A15 N is 15,977 / 12,299 / 18,295 / 14,139 / 15,977 / 18,295, and the interaction columns are I, II and V.
  - Table 3 N is 18,295 / 14,139 / 18,295.
  - The note to Table A15 gives no release date.
  - The ratio 0.355 / 0.568 is exactly 62.5%.
  - Recomputed ratios: 76.34, 77.82, 69.08, 62.50, 72.70, 79.37.
- N24, the funding range tied to four columns, is correct and better than the earlier reviewer's text.
  - Table 4 columns I to IV are −3.084, −2.802, −2.526, −2.637. The note to Table 4 says columns I and II correspond to Table 2 columns I and III (−4.793, −3.843).
  - Ratios: 64.3, 72.9, 52.7, 68.6, so 53% to 73%.
  - Columns V and VI (the two with other-software terms) would give 73.2% and 51.7%. Tying the range to the four columns avoids that ambiguity.
  - Attention interaction −0.434 (0.124); developer-count interactions −0.034, −0.031, −0.041* as stated.
- N23 matches Table C6: coding 0.058 / 0.044 / 0.022; project management −0.112 / −0.089 / −0.070. 0.022 / 0.054 = 41% and 0.070 / 0.100 = 70%. The main estimates 0.054 and −0.100 are in Table 2.
- The decision not to apply N25 is acceptable: it edits merged history, and the correction is recorded in the new implementation record.
- E7 after the edits: K48 43/0 quotes and 350/49 numbers; K62 41/0 and 317/45. The 49 K48 misses are the 39 figure reads, 8 ratios from the Table A15 text, and the 2 ratios at brief line 576. I recomputed them all (above). K62's 45 are unchanged since the intake review.

**Check 4: audit claims.**

(a) Repository-use search. No defect. I ran `usage.py`: Source ID, surname as a whole word, first four words of the title, arXiv or DOI fragment, over tracked files outside `governance/` and `CHANGELOG.md`.
- For all 26, ID/title/arXiv hits are only `REFERENCES.md`, `evidence/SOURCES.md`, the source's own brief, `evidence/primary/README.md` and other briefs. The other-brief hits are dependence notes (for example P-2024-05 in the P-2024-06, P-2024-07 and P-2025-21 briefs; P-2026-24 and P-2026-25 in each other and in P-2026-26 and P-2026-27).
- Nothing in `report/`, `README.md`, `protocols/`, `research/`, `DOCTRINE.md`, `GLOSSARY.md` or `TERMINOLOGY_AND_ATTRIBUTION.md` hits any of the 26 by ID, title or identifier.
- The only surname hit outside briefs is "Agarwal" in README, report and register. All instances are P-2026-02 (`2026-agarwal-agent-adoption.md`, arXiv 2601.13597) or an "E-Agarwal" card label. Topic terms (SpecMine, Product Hunt, Crunchbase, SZZ and the like) do not appear in those files.
- So `Current use = REFERENCES.md` is right for each.

(b) Version table. No defect.
- I extracted the version lists from the 22 saved arXiv pages. Each current version and date equals the brief's recorded version:
  - P-2024-05 v4 (24 May 2026), P-2025-18 v3, P-2025-19 v3, P-2025-20 v3, P-2026-24 v3, P-2026-25 v2, P-2026-27 v2, P-2026-18 v2, P-2026-20 v5, P-2025-15 v2.
  - The remaining 12 are v1.
- The arXiv comments agree with the registry's venue wording, for example SEAA 2023, RE@Next! 2024, ICSE 2026, EASE 2026, SEAA 2026 and JAWS 2.
- I re-fetched 2608.25202, 2409.08379, 2611.21784 and 2601.16809 with a 3 s pause. All four show the same version lists.
- P-2026-21: DOI page and publication date confirmed.
- P-2025-21: `ye.pdf` hash prefix matches. But the PDF's front page reads "This Version: September 3, 2025 … Link to the Latest Version". See O2.
- SSRN limit (P-2024-06, P-2024-07): acceptable for `Verified`, with the limit kept visible. Reasons:
  - Each file was supplied by the maintainer on the day of verification and is pinned by hash. K48's PDF has no printed date (PDF created 23 March 2026); K62 prints 18 April 2025.
  - The registry row and the brief state exactly what was read and that other versions were not.
  - No repository text uses either source, so no claim depends on the version.
  - A later version, if found, is a Flow C trigger.
  - The text does not claim that no newer SSRN version exists. I do not think the two must be excluded. The maintainer may want to see the limit stated once (see O2).

(c) E7 for batches 1 to 9. I reran `tools/claim_check.py` for all 19 briefs, not just 8, against the listed text paths. The counts equal the author's table for every brief. Dispositions I verified:
- **P-2023-04, 19/5 numbers.** I rendered page 4 at 450 dpi and read Figure 3. Q5 feasibility: expert 5,68, ChatGPT 5,80. Q2 feasibility: 6,28 and 6,20. Q5 unambiguity: ChatGPT 6,40 (expert 4,36), and Q5 feasibility 5,80. Correct as the brief states.
- **P-2024-04.** The quote runs across a page break with figure text between; both parts are in the original verbatim.
- **P-2025-15.** "p < 0.001" restates p = 1.18E-06 and 1.30E-08.
- **P-2026-20.** See check 2.
- **P-2026-23.** 1,664.53 and 3,339.94 are present in Table A1. 3,339.94 × 32 = 106,878 and 58,353 / 106,878 = 54.6%, so 55% is right.
- **P-2026-24.** Three quotes: the original reads "supervisedassistant" / "agentattributed", a line-break artefact; otherwise verbatim. Checked in P-2026-25's text:
  - 93.3% is the earlier tracker's precision of "modified" claims (§4.5; also line 1865 of the text).
  - 26,963 lines are recorded as modified by the earlier tracker but retained under identity tracking.
  - 56.3 + 20.5 + 11.8 = 88.6%.
  - kappa 0.38 appears for keyword rules.
- **P-2026-25, P-2026-26, P-2026-27, P-2026-28.** The misses are hyphen losses ("humansupervised", "crossproject", "humangenerated", "shortterm"); verbatim. P-2026-26's 21.3% = 46,320 / 217,437 = 0.2130.
- Also verified verbatim after de-hyphenation: P-2026-24's three quote misses, P-2026-25's corrected-corrective-share quote, P-2026-26's meta-regression quote, P-2026-27's three quotes and P-2026-28's short-term sentence.

**Check 5: sample of other briefs.** At least four findings or numbers each, checked against the plain-text originals in `text-paths.txt`, plus registry row and REFERENCES entry.

| Brief | Checked |
| --- | --- |
| P-2025-17 | 885 respondents (17%); 731 consented; 81% agree it often saves time; 56% say effort has not decreased |
| P-2026-17 | 34 participants, crossover design; F1 for smell detection; ChatGPT condition |
| P-2026-18 | 63.2% at k = 5 against 53.4% (9.8 pp); 1.38× tokens; 90 bugs; Google data |
| P-2026-19 | 72 participants; failure means 21.54 (unstructured); 11.38 (the registry's 11.4); Holm-adjusted IRR 0.95 |
| P-2026-22 | Two specialists; seven criteria; mean scores 4.0 against 2.5 (brief and registry rows) |
| P-2026-26 | 182 repositories; HR 1.11 [0.85, 1.45], p = 0.45; RR 1.49 and 1.51; Semgrep 1.14 |
| P-2026-28 | 151 repositories (74 + 77); +1.1%; +12.8%; +9.7%; −6.7%; 29 of 180 lost |
| P-2026-29 | F1 0.440 to 0.682; coverage 0.429 to 0.673; 9 to 18 of 40; 40 tasks |
| P-2026-23 and P-2025-18 | Figures via E7 (89/3 and 39/0 matches) plus registry row and REFERENCES URL |
| P-2025-16 and P-2026-25 | Counts via the full E7 reruns |

- No defect found in the sample, so there was no extension of the check.
- Registry row, REFERENCES entry and index entry match the brief for all 26 (script: URL match for all, index entry for all).

**Check 6.** See "Commands and results". The gate failed with the one expected issue, and passed in the scratch clone after only the work-record value changed.

**Check 7: CHANGELOG and memory.** The CHANGELOG entry is accurate, with one understatement (O3). The `governance/memory.md` line is accurate. RI `verify` is fresh.

## Findings
None material. Non-material observations (none holds back the outcome):

- **O1. Work record and CHANGELOG, state wording.** The CHANGELOG, registry and briefs all say "proposed". After this review the record-only commit should set the work-record value to `Confirmed`; the briefs' "proposed" sentences are meant to be read as the pre-review wording and are fine under the same-PR rule. No change to this head is needed. Do not edit them in the record-only commit (that commit may add only the review record, the work-record value and RI).
- **O2. P-2025-21 and the two SSRN sources: version limit.**
  - Location: the P-2025-21 registry row and brief, and the version bullets of P-2024-06 and P-2024-07.
  - The Ye PDF says "This Version: September 3, 2025" and "Link to the Latest Version". The registry already says a linked later version was not opened.
  - The audit is accurate for the version read. But `Verified` here does not cover whatever the latest version says. If the later version is opened and differs, Flow C applies.
  - Fix: none required for this head. Maintainer decision: accept the limit (my judgment) or open the later version before the matrices cite P-2025-21.
- **O3. CHANGELOG, second bullet.** It says "Two wording corrections … state more fully how far each robustness check moves the estimates". Four edits were made (N21 to N24). N22 states sample-size and release-date limits, which is not about robustness checks moving the estimates.
  - Exact replacement for the second bullet, if the maintainer wants it precise: "Four wording corrections from the last batch review: the briefs of P-2024-06 and P-2024-07 now state more fully how far each robustness check moves the estimates and which samples and release dates the compared tables use."
  - Changing it requires a repeated review under the same-PR rule, so I recommend leaving it.
- **O4. Strength-rater inputs carried forward.** The author's open items (E3 cap for P-2024-07; unstated conflicts counted as No concern, including P-2026-21; model-diversity check) are not blocked by this change. They need a maintainer decision before the C2 matrices use these sources. All authors and reviewers of this intake are Claude-family models, and no model-diversity check has been done.

Checks with no defect: all of check 1; the version table; the repository-use search; the E7 dispositions; the N21 to N24 edits; and every earlier finding for P-2026-20 and P-2026-21.

## Samples (by me, chosen from batches 1 to 9)
P-2025-16, P-2025-17, P-2025-18, P-2026-17, P-2026-18, P-2026-19, P-2026-22, P-2026-23, P-2026-26, P-2026-28, P-2026-29 (11 briefs; the findings are in the check 5 table).

## Review metadata
- Primary reviewer (author): `claude-fable-5-2`. Independent reviewer: `claude-sonnet-5-5`. Author-notes access: none.
- Originals opened: the four PDFs, `ye.pdf`, the 23 saved pages, `P-2023-04.pdf` (page 4 rendered), `P-2026-25.flow.txt` and the 19 text copies.
- Numbers recomputed by script: Table A15 and Table 4 ratios, Table C6 ratios, K19 and K39 derived values, 21.3%, 55%.
- Model diversity: author and all brief writers are Claude-family models, and so am I. No model outside the Claude family has reviewed this intake. The C2 cluster check under the playbook (model diversity, round-limit rules) is still due before the matrices merge.
- Human decisions required: none for this outcome. Optional: O2 (accept the version limit for P-2025-21 and the SSRN sources) and O4.
- Review date: 2026-12-16.
