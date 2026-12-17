# Issue #208 (strength checklists, batch 1): second independent review, part C

- **Reviewer model ID:** claude-sonnet-5-5. I am neither author model: rule text and records were written by claude-fable-5-2, checklists by claude-opus-5-5.
- **Date:** 2026-12-17.
- **Reviewed head:** 1823e64 (base 95895fb; first review at 7f79422).
- **Part C Source IDs:** P-2026-13 (Kaufman), P-2026-14 (Balepur), P-2026-15 (Bergh), P-2023-03 (Kazemitabaar), P-2026-10 (Gardella).

## What I read

**Read in full, first line to last:**
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `AGENTS.md` (511 lines)
- `governance/independent-review.md`
- `governance/status-model.md`
- `governance/hypothesis-evaluation.md`, *Source strength rubric* (lines 454–576, to *Derived verdicts*)
- `governance/templates.md`, *Source strength checklist* (lines 86–113)
- the author's record `governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md` (111 lines)
- the first-review part C report (211 lines)
- the complete `## Source strength` section of the five briefs, as they stand at this head
- the work record `governance/work-records/2026-12-17-issue-208-strength-checklists-batch-1.toml`
- the diffs `7f79422..1823e64` and `95895fb..1823e64` for the five briefs, `CHANGELOG.md`, `governance/memory.md`, the work record, `governance/hypothesis-evaluation.md`, `governance/status-model.md` and `governance/templates.md`

**Read in part only:**
- The rest of each of the five briefs, by grep, for the facts the delta touches. This includes the Bergh "Google sells AI tools" sentence and the front matter.
- The first-review part A and B reports: part A lines 20–60 and its outcome line, the tail of part B, and a grep for helper-model and "not opened" statements. I used these only to check the author's statement that 13 of 16 originals were opened.
- The 16 checklists outside my part: parsed by script for ten labels, marks and counts only.
- The HUM-3 branch `issue-177-hum3-matrices`: read only to count the Source IDs it cites.

**Not read:** `DOCTRINE.md` and `GLOSSARY.md`. The task's mandatory list does not include them.

**Maintainer decision card:** I cannot see it. I checked only that the rule text, the author's record and the work record quote the same answer, and they do. The rule text gives "Major only if the company sells tools of the kind studied." The record and the work record add "Needs a judgment per source."

**Side effect:** I ran `git fetch origin issue-177-hum3-matrices` in the worktree to count the HUM-3 IDs. It wrote only `FETCH_HEAD` and the remote-tracking data. The working tree is unchanged, and `git status --short` is empty.

## Commands and originals used

All five originals were fetched by curl from arxiv.org/html on 2026-12-17. I converted them with `/tmp/rvC2/scripts/txt.py`, run as `python3 -I`.

| Source | Original | Text SHA-256 (first 12) |
| --- | --- | --- |
| Kaufman | 2607.08885v1 | c519637a9251 |
| Balepur | 2607.26375v1 | 9e5c9b2a6a17 |
| Bergh | 2609.21194v1 | 8a971af72604 |
| Kazemitabaar | 2302.07427v2 | 36a5d173a61d |
| Gardella | 2604.18538v1 | f008ca85dd37 |

**Not opened:** the OSF, Zenodo and GitHub repositories, and the Bergh PDF.

**`python3 tools/claim_check.py <brief> --source <text>` (E7):**

| Brief | Quotes | Numbers | Misses |
| --- | --- | --- | --- |
| Kaufman | 20 found, 0 not found | 55 found, 4 not found | 123, 97, 2.1, and "17" from the date "2026-12-17" in the checklist |
| Balepur | 30 found, 2 not found | 131 found, 0 not found | two caption quotes at brief lines 121 and 132, outside the checklist |
| Bergh | 12 found, 0 not found | 90 found, 2 not found | 44.8, which the original prints as `[4.0,44.8]` |
| Kazemitabaar | 13 found, 0 not found | 90 found, 0 not found | none |
| Gardella | 7 found, 0 not found | 61 found, 1 not found | 0.99, in older brief text |

Every miss is outside the new text, or is a format artefact.

**Repository checks at 1823e64:**
- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: fresh.
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 95895fb --head HEAD`: passed.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.

**Brief diffs against base:** each of the five is one hunk with 0 deletions (Kaufman 41, Balepur 38, Bergh 41, Kazemitabaar 35, Gardella 36 insertions). Each is exactly the inserted `## Source strength` section and nothing else.

**Labels, marks and counts:** all ten template labels are present in order in all five. Every mark is an allowed one. The last bullet equals the `Major concern` marks: 0, 1, 2, 0, 0 for Kaufman, Balepur, Bergh, Kazemitabaar and Gardella. None of the five has a split result.

## Status of each first-review finding

| Finding | Status |
| --- | --- |
| **F1 (material).** Bergh conflict of interest `Major`. | **Resolved.** The brief carries the reviewer's text. The last bullet reads "randomised; two major concerns (transparency, conflict of interest)." The author's record table row is `Major` and `2`. I confirmed "supported by a Google.org GAIR/GARA grant which contributed towards the participant compensation" in the original's Acknowledgements (line 729). |
| F2. Per-result precision marks (Bergh, Balepur). | Applied correctly, with the reviewer's texts. |
| F3. Balepur Selection clause. | Text applied exactly. The author kept `Major` and listed it as not applied (mark). See new finding 1. |
| F4. Kaufman wording. | Applied exactly. Original: §5 has "computing-specific email lists and Slack channels at three large public universities. We also used snowball sampling seeded by software company contacts." The no-correction statement is in §4.1 (lines 442–473), and §9 has the US-only limitation. |
| F5. Kazemitabaar absence. | Applied exactly. Original §5 opening: "means, standard deviations, and 95-percentile confidence intervals for each condition". |
| F6. Locators. | Applied: Kaufman Confounding "(§3.1, §3.1.1)", four Conflict of interest "(Acknowledgements)", Balepur Confounding and Measurement "(§3; Figure 1 caption)". |
| F7. `memory.md` line. | Applied as the reviewer wrote it. The "40 `Verified` briefs (44 briefs in all)" count is correct. I counted 86 briefs with `source_ids`; 44 lack the section, split 40 `Verified`, 3 `Needs re-verification` and 1 `Not started`. The wording "cited by the HUM-3 matrices" is imprecise. See new finding 2. |
| F8. Funding stated without a conflict statement. | Applied as a proposed reading in the rule text, with the reviewer's wording. |
| F9. Gap list additions. | Applied in the author's record. Checked: "18/737 total stimuli" under 20 seconds, snowball sampling, extra credit and the 17/31/11 degree mix, Hedges' g "with 95% confidence intervals", and "convenience sampling" are all in the originals. |

## Delta sentences checked against the original

- **Kaufman.** §5 recruitment, §3.1 and §3.1.1 balancing, §4.1 no correction, the NSF grant and Acknowledgements. All hold. The authors are at UMass Amherst and Wisconsin–Madison, with no vendor.
- **Balepur.**
  - "59 CS students at two U.S. colleges", extra credit, and five users dropped for failing attention checks and comprehension quizzes (§3.5) all hold.
  - "Cohen, 2013, p<0.002, Cohen's d>0.80" and the path-model SE are pre-existing text and unchanged.
  - Acknowledgements give NSF only and no conflict statement. The authors are at Maryland, NYU and CMU.
- **Bergh.** Pseudo-random assignment "to ensure gender balance", n = 31 and 28. The Google.org grant sentence. "OR=13.4 [4.0,44.8]". "All data were stored in university-managed secure storage and analysed in de-identified form". No data or code availability statement in the HTML. The authors are all at UNSW.
- **Kazemitabaar.**
  - Recruitment "through multiple coding camps".
  - "No common factors were identified among the 21 students who dropped out in terms of disability, native language … and computer or internet access." The brief drops the three named factors, which is harmless.
  - Acknowledgements thank the camps and name no funder.
  - The Coding Steps repository is open source.
  - The authors are at Toronto, Michigan and Maryland.
- **Gardella.**
  - "counterbalanced (rotated)" (§3.4).
  - The Zenodo supplement referenced in §3.1, §3.2, §3.5 and §3.6.5.
  - The Acknowledgements funders match.
  - The authors are at UVA, Abilene Christian, Aalto and Auckland, with no vendor.

## Conflict-of-interest marks re-derived under the rule as it now stands

I applied the same standard to every direction of result.

- **P-2026-13 Kaufman, `No concern`.** NSF funding stated, university affiliations, no vendor link. I agree. It relies on the proposed "funding without a conflict statement" reading, and the count is unchanged under the plain reading.
- **P-2026-14 Balepur, `No concern`.** NSF only. I agree, on the same proposed reading.
- **P-2026-15 Bergh, `Major concern`.** A Google.org grant, and Google sells AI tools, which is the kind of product the study evaluates. This holds under the decided reading, where the product need not be the one studied, and also under the plain reading. I agree. It is consistent with P-2026-05, marked `Major` although the tested assistant was another company's.
- **P-2023-03 Kazemitabaar, `Minor concern`.** No funding statement, and no vendor link visible. I agree.
- **P-2026-10 Gardella, `No concern`.** Funding stated (UVA fellowship, NSF, CCI), no vendor link. I agree.

I would differ on no conflict-of-interest mark.

## Part-specific task

- **`CHANGELOG.md`.** Accurate. The 16 IDs are correctly listed, and nothing claims a finding, state, row or verdict change. It reports the first maintainer decision without the second decision's qualifier. See new finding 3.
- **`governance/memory.md`, 2026-12-17 Evidence line.** The `Verified` and total counts are correct. The branch name exists on the remote. The file is 41 lines, within the 120-line limit. The wording issue is new finding 2.
- **Work record.** The shape and surfaces pass the validator and the gate. `independent_review = "Corrections required"` is truthful for the first review, and the comment says the corrections are not yet reviewed. `human_decision` quotes the second card in the same words as the author's record and the rule text. It correctly lists the precision and several-results rules, the two further funding readings and the status-model paragraph as the author's proposals. All `non_applicable` reasons hold: the diff touches no registry, index, `REFERENCES.md`, report or protocol file.
- **Marks table, all 16 checklists.** I parsed every checklist for design class, the six marks and the count. All 16 rows match, including the split marks of P-2025-02 and P-2026-12 and the grey-literature items of P-2025-11. The P-2026-15 row now reads `Major` and `2`.
- **Review section of the author's record.**
  - It matches the filed reports: outcomes, the 13 of 16 originals, and the helper-model note for Chen–Stratton, Faros and Linux Foundation.
  - It matches the head on applied and not-applied items, with one exception. Listing C-F3 both as applied (text) and as "not applied" (the mark stays `Major`) is consistent, but see new finding 1.
  - The "Rule changes" section (lines 12–15) still describes "three rules", while the rule text now has four bullets plus three proposed readings. The review section covers the difference. See new finding 4.

## New findings

### 1 (material): `evidence/primary/2026-balepur-agent-comprehension.md`, Selection bullet: `Major concern` goes beyond the rule and is inconsistent with other briefs

- **Problem.**
  - The rule's "Other items" clause makes Selection `Major` where the source "does not say who was selected or who dropped out". The original does say both. The sample is 59 CS students at two US colleges, and the five dropped are the users who failed the attention checks and comprehension quizzes (§3.5). What is unstated is the condition of those five.
  - The brief's own wording extends the clause: "unstated by condition; marked `Major concern` on that ground". Under the same standard, Kazemitabaar (21 of 90 dropped, partial reasons, `Minor`) and Bergh (4 excluded, two per group, `Minor`) are not `Major`. Balepur's 5 of 59 (8.5%) are identified by reason.
  - The brief's text "The number assigned to each condition … not stated" overlooks that §5 says "Our sample size (n=27)". That is the only per-condition indication, and the original does not say it is per condition.
  - I would mark Selection `Minor concern`, matching the first reviewer's reading under the literal clause. That changes the count of major concerns from 1 to 0, so this is material under the task's definition. The author asked this review to judge it.
- **Fix, Balepur Selection bullet, full replacement:**

```
- Selection: Minor concern. 59 CS students at two US colleges; five who failed
  attention checks or comprehension quizzes were dropped, leaving 54 (§3, §3.5).
  The source identifies who was dropped (users who failed the checks) but does
  not state the condition of those five or the number assigned to each
  condition; "Our sample size (n=27)" (§5) is the only per-condition figure, and
  the original does not say it is per condition (read in the original on
  2026-12-17, §3.5 and §5; not recorded elsewhere in this brief). Attrition by
  condition cannot be checked, which limits but does not remove the
  comparison; marked `Minor concern`, not `Major concern`, because the
  dropped users are identified and are 5 of 59.
```

- **Companion changes.**
  - Last bullet of the same brief: "randomised; no major concerns."
  - `governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md`, table row P-2026-14: `Major | Minor | Minor | Minor | No | No | 1` becomes `Minor | Minor | Minor | Minor | No | No | 0`.
  - The same record, "Not applied", bullet C-F3: delete it and add C-F3 to the applied list.
  - If the author keeps `Major`, the "Other items" clause needs the sentence "or in which condition those who dropped out were" and a maintainer decision. Until then, this mark is unconfirmed.

### 2 (non-material): `governance/memory.md`, 2026-12-17 Evidence line: the HUM-3 reference is imprecise

- **Problem.** On branch `issue-177-hum3-matrices`, the HUM-3 matrices cite 13 Source IDs. Four of the 16 briefs (P-2023-03, P-2025-03, P-2026-10, P-2026-11) are cited only by the HUM-3 card. The union of card and matrices is 17 IDs, with P-2026-17 outside the batch.
- **Fix.** Replace "16 briefs cited by the HUM-3 matrices on branch `issue-177-hum3-matrices` (not on `main`) gain the checklist" with "16 briefs cited by the HUM-3 card and matrices on branch `issue-177-hum3-matrices` (not on `main`) gain the checklist".

### 3 (non-material): `CHANGELOG.md` and `governance/memory.md`: the conflict-of-interest rule omits the second decision

- **Problem.** Both say "Major only where a vendor or sponsor link is visible (maintainer decision)". A reader would take any link as enough. The maintainer later chose "major only if the company sells tools of the kind studied".
- **Fix, `CHANGELOG.md`.** Replace "it is a `Major concern` only where a vendor or sponsor link is visible (maintainer decision of 2026-12-17)" with "it is a `Major concern` only where a vendor or sponsor link is visible and the company sells tools of the kind the study evaluates (maintainer decisions of 2026-12-17)".
- **Fix, `governance/memory.md`.** Replace "`Major` only with a visible vendor or sponsor link (maintainer decision)" with "`Major` only with a visible vendor or sponsor link where the company sells tools of the kind studied (maintainer decisions)".

### 4 (non-material): author's record, "Rule changes (AC-1)" item 1, lines 12–15

- **Problem.** The paragraph says "three rules" and describes the conflict-of-interest rule by the first decision only. The rule text now has Conflict of interest (with three readings), Precision, Several results and Other items.
- **Fix.** Replace "What the source itself leaves unstated is marked by three rules:" with "What the source itself leaves unstated is marked by four rules (conflict of interest, precision, several results, other items; the second decision card and the author's proposed readings are listed under A1 below):".

## Outcome

**Corrections required.** Finding 1 is material and findings 2–4 are non-material. Findings 2–4 have exact fixes above. Every first-review material finding of part C is resolved. I completed all the mandatory reading listed above, and I found no unresolved originals in my part apart from the unopened OSF, Zenodo, GitHub and Bergh PDF resources. The model-diversity check is not provided; drafting, authoring and both reviews all ran on Claude-family models.
