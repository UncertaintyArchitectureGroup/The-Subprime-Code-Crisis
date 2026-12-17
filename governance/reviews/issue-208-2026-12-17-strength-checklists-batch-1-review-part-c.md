# Issue #208 (strength checklists, batch 1): independent review, part C

- **Reviewer model ID:** claude-sonnet-5-5. This is neither of the author models: rule text and records were by claude-fable-5-2, checklists by claude-opus-5-5.
- **Date:** 2026-12-17.
- **Reviewed head:** 7f79422 (base 95895fb).
- **Part C Source IDs:** P-2026-13 (Kaufman), P-2026-14 (Balepur), P-2026-15 (Bergh), P-2023-03 (Kazemitabaar), P-2026-10 (Gardella).

## What I read

Read in full, first line to last:
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `AGENTS.md` (lines 1–511, in two reads)
- `governance/independent-review.md`
- `governance/status-model.md`
- `governance/hypothesis-evaluation.md`, *Source strength rubric*, lines 454–557 up to *Derived verdicts*
- `governance/templates.md`, *Source strength checklist*, lines 88–112
- the author's record `governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md`
- the five briefs, lines 1 to end: 2026-kaufman-llm-assertion-judgment.md, 2026-balepur-agent-comprehension.md, 2026-bergh-chatgpt-retention-ownership.md, 2023-kazemitabaar-novice-code-generators.md, 2026-gardella-pair-programming-retention.md

Read as diffs only:
- the changes to `CHANGELOG.md`, `governance/memory.md`, `governance/status-model.md`, `governance/templates.md`, `.claude/agents/strength-rater.md` and `.claude/skills/flow-a-intake/SKILL.md`
- the changed *Concerns* paragraph of `governance/hypothesis-evaluation.md`
- the work record `governance/work-records/2026-12-17-issue-208-strength-checklists-batch-1.toml`

I did not read:
- the other 11 briefs in full. I parsed all 16 checklists by script for marks and design class only.
- `DOCTRINE.md` and `GLOSSARY.md`.

## Commands and originals used

- `python3 -m tools.repository_validator` passed.
- `python3 -m tools.evidence_state_check` passed.
- `python3 tools/repository_gate.py ... --base 95895fb --head HEAD` passed.
- Repository Intelligence `verify` reported "fresh".
- `git diff 95895fb 7f79422 --numstat` on the five briefs: each is one hunk with 0 deletions (35, 36, 35, 39 and 35 insertions). Each diff is exactly the one inserted `## Source strength` section and nothing else.
- Originals opened through curl on 2026-12-17 and converted to text with `/tmp/rvC/scripts/txt.py`:
  - arxiv.org/html/2607.08885v1 (Kaufman)
  - arxiv.org/html/2607.26375v1 (Balepur)
  - arxiv.org/html/2609.21194v1 (Bergh)
  - arxiv.org/html/2302.07427v2 (Kazemitabaar)
  - arxiv.org/html/2604.18538v1 (Gardella)
- Not opened: the Zenodo, OSF and GitHub repositories, and the PDF of Bergh. My Bergh check of "no data or code availability statement" covers the HTML only.
- Marks and design class of all 16 checklists were extracted with `/tmp/rvC/scripts/marks.py`.
- `tools/claim_check.py` was run on each brief against the original's text:

| Brief | Quotes | Numbers | SHA-256 of text |
| --- | --- | --- | --- |
| Kaufman | 20 found, 0 not found | 55 found, 4 not found | c6a2184d… |
| Balepur | 30 found, 2 not found | 129 found, 0 not found | a0e27ab2… |
| Bergh | 12 found, 0 not found | 90 found, 2 not found | 8cbbb7d7… |
| Kazemitabaar | 13 found, 0 not found | 90 found, 0 not found | 49ed427d… |
| Gardella | 7 found, 0 not found | 61 found, 1 not found | 44c4dbd1… |

- Every miss lies outside the new sections, or is a harmless format difference (for example "44.8", which the original prints in the form `[4.0,44.8]`).
- Original-text dates not found, 123/97/2.1 for Kaufman, 0.99 for Gardella and the two Balepur caption quotes are all in older brief text and are unchanged by this PR.

## Checks that passed

- **Labels and order.** All five checklists carry the ten template labels in order.
- **Marks.** Every Selection-to-Transparency item has exactly one allowed mark and a reason. Location gaps are in F6.
- **Major-concern counts.** The last bullet equals the number of `Major concern` marks: 0, 1, 1, 0, 0 for Kaufman, Balepur, Bergh, Kazemitabaar and Gardella.
- **Marks table.** The marks table in the author's record matches all 16 checklists on every mark and design class. The P-2025-11 grey items are Major for objectivity and own sources. P-2026-12 is Minor for Tables I and IV and Major for the review series.
- **Facts read in the original.** Every fact marked "read in the original on 2026-12-17" holds in the original:
  - Kaufman: random allocation is not stated in §3.1 (the stimuli are only "balanced within and across participants"). The Data Availability sentence is exact.
  - Balepur: footnote 1 is a GitHub link. Appendix A.1 contains "release data where users are associated with a randomized ID".
  - Bergh: §3.2 contains "stored in university-managed secure storage and analysed in de-identified form". The only appendix is the survey instrument.
  - Kazemitabaar: recruitment was through coding camps. "No common factors were identified among the 21 students who dropped out". The Coding Steps source is an open-source repository on GitHub. §5 reports 95-percentile intervals per condition.
  - Gardella: §3.4 says "counterbalanced (rotated)". The Zenodo supplement holds the screening tasks, task folders and questionnaire items.

## Author-flagged judgments in my part

- **P-2026-10 and P-2026-13, quasi-experimental because random allocation is not stated: I agree.** The originals say "counterbalanced (rotated)" and "balanced within and across participants". Neither says random.
- **P-2026-15 and P-2023-03, transparency: I agree.**
  - Bergh is Major: no data, code or task materials are released, and only the survey instrument is appended.
  - Kazemitabaar is Minor: method is described and the tool's source is public, but data availability is not stated.
- **Bergh design class `randomised`: I agree, with a note.** The source says "pseudo-randomly assigned ... to ensure gender balance". Both classes allow `Strong`, so nothing turns on it. The checklist could add that the source does not say how the assignment was generated.

## Findings

### F1 (material): Bergh conflict of interest should be `Major concern`

- **File and location:** `evidence/primary/2026-bergh-chatgpt-retention-ownership.md`, section *Source strength*, the Conflict of interest bullet and the last bullet.
- **Problem:**
  - The rubric makes a vendor or sponsor link `Major` where "a link to a vendor or sponsor whose product or service the result could promote is visible, for example in ... the acknowledged support".
  - The checklist records the acknowledged support ("a Google.org GAIR/GARA grant", confirmed in the original's Acknowledgements) and writes "Google sells AI tools". That meets the rubric's test.
  - It then marks `Minor` on grounds the rubric does not list: the studied tool is ChatGPT, and the control was Google search.
  - The same reasoning is not accepted for P-2026-05, which is marked `Major` although "the tested assistant was another company's".
  - The result includes "ChatGPT-assisted students achieved higher coding scores (89% vs. 69%)", which could promote AI coding assistants as a category.
  - The rule applies the same standard whatever the direction of the result.
- **Effect:** the count of major concerns goes from 1 to 2, which is material. Two majors put the source at `Weak` under the derivation.
- **Exact fix:** replace the Conflict of interest bullet with:

```
- Conflict of interest: Major concern. Support is disclosed: "This project was
  supported by a Google.org GAIR/GARA grant" (partial quote; Acknowledgements;
  the grant contributed to participant compensation). Google sells AI tools, so
  a link to a vendor whose product category the result could promote is visible
  in the acknowledged support, which the rubric's *Concerns* paragraph marks
  `Major concern`. The tool studied is ChatGPT, not a Google product, and the
  control used Google search with AI Overviews disabled; the brief records no
  alleged influence. All authors at UNSW Sydney.
```

  Replace the last bullet's text with "randomised; two major concerns (transparency, conflict of interest)." Change the P-2026-15 row of the author's record to COI `Major` and `2`. If the author keeps `Minor`, the rule needs a sentence on the exception, and that is a maintainer decision.

### F2 (non-material): precision item needs a mark per result

- **Rule:** the new precision sub-rule says that where several results have different uncertainty reporting, "the item gives a mark for each named result".
- **Locations:** the Precision bullets of P-2026-15 (Bergh) and P-2026-14 (Balepur) each give one mark for results that are reported differently.
- **Fix, Bergh:**

```
- Precision and reported uncertainty: Minor concern for the recall results,
  which carry test statistics, p-values and effect sizes (t(53.0) = 2.68,
  p = .010, g = 0.71; t(52.9) = 2.91, p = .005, g = 0.77; Table 4) without an
  interval in the brief. Minor concern for the authorship rating, whose
  interval is reported and wide (OR 13.4, 95% CI 4.0–44.8). Holm correction
  applied.
```

- **Fix, Balepur:**

```
- Precision and reported uncertainty: Minor concern for the comprehension
  result, which is reported as "(Cohen, 2013, p<0.002, Cohen's d>0.80)" (Figure
  1 caption), a bound, with per-type p and d in Table 7; the Figure 4 group means
  and intervals were not read, so their width is not known. Minor concern for
  the extension result: the path model gives a standard error (total effect
  0.038, SE 0.103), wide relative to the estimate.
```

### F3 (non-material): Balepur Selection cites the wrong clause

- **Location:** `evidence/primary/2026-balepur-agent-comprehension.md`, the Selection bullet. The mark `Major concern` is defensible, so I do not change it.
- **Problem:**
  - The reason says the missing numbers are "not stated, which the rubric counts as a major concern".
  - The source does say who was selected: 59 CS students at two US colleges (17 B.S., 31 M.S., 11 Ph.D.), with course extra credit.
  - What it does not say is the per-condition counts or which arm the five dropped users belonged to. That falls under rubric study item 2, "who dropped out", not under the "does not say who was selected" clause.
  - Under the literal clause I would mark `Minor`. That would change the major count from 1 to 0, so the author or maintainer should decide it.
- **Fix:** replace "which the rubric counts as a major concern" with "which leaves 'who dropped out' (rubric study item 2) unstated by condition; marked `Major concern` on that ground".

### F4 (non-material): Kaufman wording not in the brief or original

- **Location:** `evidence/primary/2026-kaufman-llm-assertion-judgment.md`, Selection and Precision bullets.
- **Problem:**
  - "A convenience sample (§9: US universities and company contacts only)": "convenience sample" appears in neither the brief nor the original. §5 says email lists and Slack channels at three public universities plus snowball sampling seeded by company contacts.
  - "no multiple-comparison correction (§9)": the statement is in §4.1 of the original, not §9.
- **Fix:**
  - Selection: replace the last sentence with "Recruited through email lists and Slack channels at three public universities and snowball sampling seeded by software-company contacts (§5); US universities and company contacts only (§9)."
  - Precision: replace "(§9)" with "(§4.1)".

### F5 (non-material): Kazemitabaar asserts an absence

- **Location:** `evidence/primary/2023-kazemitabaar-novice-code-generators.md`, Precision bullet.
- **Problem:** "not for the difference" asserts an absence. The original sentence only says means, SDs and "95-percentile confidence intervals" are reported "for each condition". It is also "95-percentile", not "95%".
- **Fix:** replace "§5 says 95% confidence intervals are reported for each condition, not for the difference" with "§5 says that means, SDs and 95-percentile confidence intervals are reported for each condition; an interval for the difference is not stated".

### F6 (non-material): items without a source location

The template asks for "a short reason and the source location". These items have none:
- Kaufman: Confounding and Conflict of interest.
- Balepur: Confounding, Measurement validity and Conflict of interest.
- Bergh: Conflict of interest.
- Gardella: Conflict of interest.

Fix: add the following locations.
- Kaufman Confounding: "(§3.1, §3.1.1)".
- The four Conflict of interest items: "(Acknowledgements)".
- Balepur Confounding and Measurement: "(§3; Figure 1 caption)".

### F7 (non-material): `governance/memory.md` line

- **Location:** the 2026-12-17 Evidence line.
- **Problem:**
  - "40 older briefs still lack one" is a count of `Verified` briefs only. At head 44 briefs with `source_ids` lack the section: 40 `Verified`, 3 `Needs re-verification` and 1 `Not started`. I counted these by script.
  - "16 briefs under the HUM-3 matrices" is true only for the unmerged branch `issue-177-hum3-matrices`. On this head HUM-3 has a card and no matrix files.
- **Fix:** write "40 `Verified` briefs (44 briefs in all) still lack one" and "16 briefs cited by the HUM-3 matrices on branch `issue-177-hum3-matrices` (not on `main`)".

### F8 (non-material): rule text is ambiguous where funding is stated but conflict of interest is not

- **Rule:** "A source with no funding or conflict-of-interest statement is `Minor concern`."
- **Effect in my part:**
  - Kaufman, Balepur and Gardella state funding but no conflict statement, and are marked `No concern`.
  - The Balepur brief itself writes "no conflict statement was seen".
  - Read as "lacks either statement", the mark would be `Minor`. The count of majors does not change.
- **Fix:** add to the rubric: "A funding statement without a conflict-of-interest statement is `No concern` when no vendor or sponsor link is visible." Alternatively mark these `Minor`. This needs the author or maintainer.

### F9 (non-material): additions to the author's gap list

Facts the briefs do not record:
- Kaufman: stimulus-level exclusion of 18 of 737 stimuli under 20 s; snowball sampling.
- Balepur: course extra credit; 17 B.S./31 M.S./11 Ph.D.
- Bergh: Hedges' g reported "with 95% confidence intervals" (§3.7); the authorship OR interval is in the text; the Table 7 intervals.
- Gardella: "convenience sampling" (§3.1).

## Part-specific task

- **CHANGELOG.md:** accurate.
  - The two rule statements and the status-model statement are correctly marked "proposed with this change" where they are the author's proposals.
  - The list of 16 IDs counts to 16 and matches the diff.
  - "No finding, source state, matrix row or verdict changes" holds.
- **`governance/memory.md`:** see F7.
- **Work record:** the shape and surfaces pass the validator and the Repository Gate. `independent_review = "Review unavailable"` is the placeholder you said to ignore. The maintainer quotations in `human_decision` are in Ukrainian and cannot be checked from the repository, so I leave them unverified. The other statements are consistent with the diff.
- **Marks table in the author's record vs all 16 checklists:** matches on every mark and design class.

## Outcome

**Corrections required** (F1 is material; F2 to F9 are non-material).

If the author keeps `Minor` for F1 or `Major` for the F3 selection mark, that judgment is the maintainer's. Until it is settled, those two marks are unconfirmed.
