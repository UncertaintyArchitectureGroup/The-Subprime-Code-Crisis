# Issue #147, C2 intake batch 10: independent review 2

- **Reviewer:** Claude Opus 5.5 (model ID `claude-opus-5-5`). I worked in a clean session as a read-only reviewer and did not write the work under review. The author model named in the records is Claude Fable 5.2. Disclosure, as in round 1: the paper says its authors used Claude Opus 5.5 as a labelling tool (§3.8). That is not a conflict under the rubric.
- **Date:** 2026-12-15
- **Commit reviewed:** `2ccad7f`, base `600f8e4`, round-1 head `6b7609d`. Detached worktree `/tmp/review147v`; `git status --short` was empty before and after the checks.
- **Flow:** Flow A (Add source), P-2026-30 (K68).
- **Review round:** 2

## Outcome

**Confirmed**

There are no material findings. Four non-material observations follow (N-a to N-d), each with an exact fix. All four are optional for confirmation.

## Status of round-1 findings

| Finding | Status | Brief locator now | Paper locator |
| --- | --- | --- | --- |
| M1: "difference appears after human review" and the blinding insinuation | **Resolved** | Derived calculations, lines 144–149. Repository interpretation, lines 184–190. Implementation record decision 8 and the Differences list. | §4.3, p. 24: "Our checker flagged 30 commits as adding a rule break: 7 agent-assisted and 23 other, or 0.4% of each group (Figure 6b)." Also: "With all 30 flagged breaks, before human review, the odds ratio is 2.4 (95% interval 0.9 to 6.5, p = 0.13)." §3.10: "all 35 commit-rule pairs flagged as adding a break"; "34 of 35 for flagged commits"; "the second reviewer saw the first author's label and the LLM's reason". Blinding is not mentioned anywhere. |
| N1: 67-day per-file window presented as how long rules persisted | **Resolved** | Repository interpretation, lines 174–176. DEBT-1 row, line 207. | §3.2: "The median window is 67 days per file." I searched for "days" in the whole text and found no follow-up time per rule. The added sentence "the paper does not report how long each rule was followed" is correct. |
| N2: omitted results | **Resolved** | Lines 89–92 (§4.1: 4.9% vs. 5.5%, "may be noise"); lines 101–103 ("Only 4 rules…"); lines 111–113 ("24 of 33", "three projects"); lines 125–126 ("Only 8 of the 51…"). | All four are verbatim in §4.1 and §4.3. |
| N3: ALT-1 direction | **Resolved** | Line 205: `Cannot distinguish (indirect; weak)`. | Matches the Source hypothesis comparison ("It cannot decide between the two") and the P-2026-28 precedent (line 223 of that brief). |
| N4: registry row labelled pooled rates as within-project | **Resolved** | `evidence/SOURCES.md` P-2026-30 row: "0.29% against 0.16% pooled; within-project odds ratio 2.6". The RI `can_support` string matches. | The pooled rates are per 1,000 exposed commits, and the paper's RQ3 summary gives "(0.29% vs. 0.16%)". The odds ratio is the within-project figure ("Comparing the groups within projects, the odds ratio is 2.6…"). |

## Material findings

None.

## Non-material observations

### N-a. The implementation record still lists ALT-1 under `Context` in decision 5

- **Where:** `governance/reviews/issue-147-2026-12-15-c2-intake-batch-10-implementation.md`, decision 5.
- **Current text:** "DES-1 `Cannot distinguish (indirect; weak)`; DES-2, ALT-1, ALT-5 and DEBT-1 `Context` (ALT-1 changed to `Cannot distinguish (indirect; weak)` in Correction round 1)."
- **Problem:** the parenthesis corrects the sentence, but the sentence as written still names ALT-1 as `Context`.
- **Exact fix:** replace it with:
  > DES-1 and ALT-1 `Cannot distinguish (indirect; weak)` (ALT-1 was `Context` before Correction round 1); DES-2, ALT-5 and DEBT-1 `Context`.

### N-b. A transcribed figure sits under "Recomputed by script"

- **Where:** brief, Derived calculations, lines 147–149.
- **Problem:** the odds ratio 2.4 (0.9 to 6.5, p = 0.13) is the paper's own figure, not a recomputation. It is correctly transcribed.
- **Exact fix:** replace "the flagged breaks already give an odds ratio of 2.4 (0.9 to 6.5, p = 0.13) before review, against 2.6 after it." with:
  > the paper reports an odds ratio of 2.4 (0.9 to 6.5, p = 0.13) for the flagged breaks before review (§4.3), against 2.6 after it.

### N-c. The four rules broken after writing are checker status, not confirmed breaks

- **Where:** brief, lines 101–103: "Erosion after writing was uncommon: 'Only 4 rules held when written and were broken later.'"
- **Problem:** in §4.3 and Figure 6a, the 129 / 51 / 4 split is the checker's status for each rule. Human confirmation is reported only for the 51 rules broken when written (33 confirmed). The quote is correct; the bullet does not say which kind of count the 4 is.
- **Exact fix:** replace "Erosion after writing was uncommon:" with:
  > By the checker's status for each rule (Figure 6a), erosion after writing was uncommon:

### N-d. Line wrapping

- **Where:** brief, lines 144 and 149, and implementation record decision 5.
- **Problem:** the corrected lines were not re-wrapped (for example, line 149 runs to about 110 characters). This is cosmetic; the validator passes.
- **Fix:** re-wrap these paragraphs to the file's column width.

## What I checked and how

- **Rules read:** `.claude/skills/independent-review/SKILL.md` and the round-1 review record in full. I checked the direction vocabulary in `governance/hypothesis-evaluation.md` (line 333) and `governance/templates.md` (lines 153 and 181). I checked the DES-2 card wording in `report/appendices/mechanism-hypotheses.md` (line 1186 contains "architectural checks") and the ALT-1 card heading (line 357). I checked ALT-1 directions in the P-2026-28 brief (`Cannot distinguish (indirect; weak)`) and the P-2026-29 brief (`Context`, with a different reason). I did not re-read `AGENTS.md`, `governance/independent-review.md` or the Flow A playbook section in full in this session; I relied on the skill's working order and the outcome definitions it restates.
- **Diffs read in full:**
  - `git diff 6b7609d 2ccad7f` on every surface: brief, `evidence/SOURCES.md` row, RI `agent-context.json`, implementation record, and the new review-1 record.
  - `git diff 600f8e4 2ccad7f` for `CHANGELOG.md`, `REFERENCES.md`, `evidence/primary/README.md` and the work record. These surfaces did not change in round 2.
- **Original:** I read the passages of `/tmp/rev10/k68/k68.flow.txt` behind every changed sentence: §3.2 (lines 524–538), §3.10 Stage 4 (lines 825–870), §4.1 (lines 1080–1100) and §4.3 with the RQ3 summary (lines 1340–1540). I also searched for "days", "blind", "snapshot" and "second reviewer". I did not re-open the PDF or render figures in this round; the Figure 6a counts were checked against the §4.3 text (129 / 51 / 4).
- **Quotations:** `/tmp/rv10b/q.py`, run with `python3 -I`. It normalises Unicode, quotes, dashes, hyphenation and whitespace, and strips running page headers. Of 49 double-quoted strings in the brief, 40 are found verbatim in the paper. That includes all five quotations added in round 2 and the reused "0.4% of each group". The 9 misses are repository strings: the source ID, state names (twice for "Corrections required"), `REFERENCES.md`, "Accept for Flow A", the register's date string, and the DES-2 card phrase "architectural checks". Every quotation attributed to the paper matches.
- **Numbers recomputed:**
  - Rates and ratios: 7/1,728 = 0.405%; 23/5,752 = 0.400%; 5/7 = 71.4%; 9/23 = 39.1%; 5/1,728 = 0.289%; 9/5,752 = 0.156%; ratio 1.849.
  - Counts: 7,480 − 1,728 = 5,752; 1,332 + 65 + 331 = 1,728; 29 × 1,728/7,480 = 6.70.
  - All agree with the brief. Transcribed numbers on the changed lines also match the paper: 2.4 (0.9–6.5, p = 0.13); 2.6 (0.7–10.2); 35 pairs and 34 accepted; 4 rules; 8 of 51 projects; 24 of 33; three projects; 4.9% vs. 5.5%; 67 days.
- **Wording risks checked on the changed text:**
  - Nonsignificance as equivalence: none. The 4.9% vs. 5.5% comparison is labelled "without a test" and quotes the authors' "may be noise".
  - Absence asserted where the paper is silent: the blinding and per-rule follow-up statements now say "does not say" and "does not report", which is correct.
  - Repository inference presented as the paper's finding: none.
  - Causal verbs: none.
  - Headings or registry text that generalise beyond the sample: none ("in this sample", "exploratory").
- **Consistency across surfaces:**
  - Brief, registry row, RI `can_support`, `REFERENCES.md`, index line and `CHANGELOG.md` agree on pooled versus within-project figures, rarity, non-significance and what is not measured.
  - Directions are DES-1 and ALT-1 `Cannot distinguish (indirect; weak)`, and DES-2, ALT-5 and DEBT-1 `Context`, in the brief table and the implementation record's correction table. The only inconsistency is the wording of decision 5 (N-a).
- **Directions and strength:**
  - Directions are defensible. The commit comparison has the card's direction with an interval that includes no difference, so `Cannot distinguish` is right for both DES-1 and ALT-1. `Context` is right for DES-2 (remedy untested), ALT-5 (scope) and DEBT-1 (no cost measured).
  - The strength checklist was unchanged in round 2 and I agree with round 1's assessment. Design class is "observational with controls". Confounding and precision are Major (two major concerns). Selection, measurement and transparency are Minor. Conflict of interest is No concern. The measurement item keeps "whether review of flagged commits was blind to commit group is not stated", which is consistent with the corrected interpretation.
- **Omitted results:** with the N2 additions, the brief reports favourable, adverse, null and limiting results. Two §4.3 sentences remain unreported: "In all others, it stays above 0.17" and "The direction is stable: agent-assisted commits never break rules less often." The leave-one-out range (1.9 to 5.4) already conveys both, so I do not raise this as a finding.
- **Fresh pass over the whole brief:** nothing beyond N-a to N-d.

### Repository checks (run from `/tmp/review147v`)

```text
$ python3 -m tools.repository_validator
Repository contract passed.
$ python3 -m tools.evidence_state_check
Evidence-state integrity passed.
$ python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify
Repository Intelligence context is fresh.
$ git diff 600f8e4 2ccad7f -- report protocols | wc -l
0
```

## What I did not check

- I did not run the unit tests (`python3 -m unittest …`) or the Repository Gate.
- I did not re-open the PDF, render figures or verify the sha256 in this round; I relied on the round-1 record for those and re-read the text extraction.
- I did not open the replication package or dataset, and did not search for a published journal version.
- I did not re-verify unchanged surfaces line by line against the paper beyond the consistency check above. Round 1 did that at `6b7609d`, and those surfaces are unchanged since.
- I share a model family with the author, and I am the same model the study used as a tool. The cluster's model-diversity check is not provided by this review.
- Scratch script: `/tmp/rv10b/q.py`.
