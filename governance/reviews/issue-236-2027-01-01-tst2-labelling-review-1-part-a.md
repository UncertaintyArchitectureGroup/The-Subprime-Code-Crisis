# Issue #236, TST-2 labelled again and the results that 44 briefs had left out: independent review 1, part A

- **Reviewer:** independent reviewer (`.claude/agents/independent-reviewer.md`), `claude-sonnet-5-6`, a separate session with no access to the author's notes.
- **Author of the change and its records:** `claude-opus-5-6`. Other sessions: look sessions, labeller A, rater A on `claude-sonnet-5-6` (my model); labeller B and rater B on `claude-opus-5-6` (the author's model); rater C on `claude-haiku-5-5`. The three older TST-2 rows are by `claude-opus-5-5`; the commit trailers of the row history (`671a70f`, `13864f7`) agree. I found nothing to correct in this list.
- **Date:** 2027-01-01. Finished: 2027-01-01 14:13 UTC.
- **Head reviewed:** `28a896405882f1c699a4571d4faf7080fec2e2a6`. **Base:** `eba12c54e55d273be0a87f103d97babf83ea6ca3`.

## Start-of-work declaration

Role: `independent-reviewer`, role-scoped reading. Read in full: `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `governance/independent-review.md`, the role file and the skills `independent-review` and `validator-pitfalls`. Read in part: `governance/hypothesis-evaluation.md` (*Consistent and Not informative*, *Re-labelling*, *What a brief leaves out*, *After a rule change*, coherence, strength rubric, derived verdicts); the six briefs (the sections and diffs in scope); `evidence/SOURCES.md` (the diff only). Not read in full: `evidence/SOURCES.md`, `CONTRIBUTING.md` (no PR is opened by me). See *Limits*.

## Blind labels (step 1), as written

Written: 2027-01-01 14:06 UTC (before opening the matrix, the Test node, the register, the appendix, the diff, any labelling or rating record, or any brief). Sources: the originals (text layer plus page images) and the pre-registration record. Not changed afterwards.

P-2026-07: **Not informative (mixed-results).** Exposure: element 3 (a model decides about an alarm; sections 3.2, 4.3). Outcome: N2, guarded by recall; the source states the level it requires, 90% (section 5.1.1, p. 7). Favourable: CoT with Claude-Opus-4 recall 0.94, FPR_R 0.25, and CoT with DeepSeek-R1 recall 0.90, 0.24 (Table 2, p. 8). Against: every LLM4SA and LLM4PFA variant removes most false alarms at recall 0.65-0.88, below 90% (Table 2). The 10-to-3-minute figure (p. 9) has no method and gives no direction (reading 5). Strongest alternative: Weakens (take the hybrid variants the authors recommend); not chosen because reading 3 makes each evaluated variant a result of its own and two meet the level.

P-2026-09: **Consistent (neighbour, ALT-5, tool or model improvement).** Exposure: element 3, validation against acceptance criteria from V3 and repository-native review in V4 (Table 1). Outcome: N4, validation-stage issues per 100 tasks, 8.03 traditional, 4.19 V3, 2.09 V4 (Table 3, p. 8), no test (section 3.6), point estimate gives the direction. Validation-stage duration also falls, but no detection is measured, so no favourable N3 result (reading 1); review containment 51.4% (section 4.5) is a level at one version. ALT-5 (concurrent changes, section 6) and tool or model improvement predict the same. Strongest alternative: Not informative (mixed-results), because V1 and V2 are above the traditional baseline (8.63, 8.17); not chosen because Table 1 and section 4.3 give V1 "limited integrated validation" and call the early versions those before "adequate downstream controls". It is a real doubt for V2, whose pipeline is said to include "validation".

P-2026-12: **Not informative (no-exposure).** Neighbour measured: N4, revert share, which declines company-wide (section IV-C, Fig. 8). The review bots whose coverage rises from ~19% to ~84% comment on changes (record boundary: REV-2); auto-approval, which is element 3, is named as begun "late in the window" (p. 9) and its extent is not measured for any period or compared group. AI-authored against other PRs (Table IV) does not differ in checking. Strongest alternative: Consistent (neighbour, ALT-5, tool or model improvement), reading the automated review that replaced part of human review as a tool that runs the checks; not chosen because of the boundary sentence and the missing measure of what decides.

P-2026-13: **Not informative (no-exposure).** Measure: developers' accuracy in finding incorrect postconditions (74% against 49%, p. 2 and section 6.1). The conditions differ in the natural-language comment (section 6.2), which the record's boundary says is none of the three; tool-written assertions are in every condition and are the thing judged. Strongest alternative: Not informative (no-measure), on the view that judging a check is not detection in software; not chosen because a wrong assertion is a defect in test code and its detection is measured.

P-2026-18: **Not informative (no-exposure).** Detect@5 63.2% against 53.4%, p=0.0352 (Table 2); tokens per unique bug 5.1M against 5.9M (Table 4, p. 9). The two agents use the same model, tools and code (section 4.2); the specification is a further step of the same tool reading the same artifact ("Two tools compared"), and both automate the checking, so element 3 does not differ. The comparison with developer-written tests is an LLM judge's quality rating, not detection. Strongest alternative: Not informative (mixed-results: detection up, cost per bug up, reading 4), if the specification counted as an oracle or a new kind of check; not chosen because its source is the agent and the code it reads.

P-2026-33: **Consistent (neighbour, ALT-5).** Exposure: element 3 (eligible changes land with no human review, sections 2.6-2.9). Outcome: N4, revert rate 1/3 and production-incident rate 1/50 of non-RADAR changes, Fisher p reported (Table 4, p. 8). The changes are selected as low-risk (section 2.7; 6.3), so ALT-5 predicts the same. Time to close and review wall time are latencies, not effort, and detection is not measured. Strongest alternative: ALT-1 as a further blocking reason (low-risk changes need no check); not chosen because ALT-1 predicts no gain, not lower rates than in other changes. 

## Commands and results

Run at the head in `/tmp/rv259-1` with `PYTHONDONTWRITEBYTECODE=1`. The worktree stayed clean.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `python3 tools/hypothesis_register.py check` | the appendix matches `research/hypotheses/` |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | "Repository Intelligence context is fresh." |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `python3 tools/repository_gate.py ... --base eba12c54 --head HEAD` | "Repository Gate passed." |
| `python3 tools/rating_compare.py` (raters A/B, A/C, B/C) | 4 of 4 agreed in each pair; kappa undefined |
| `rating_compare.py --direction` (labellers) | 6 of 6 direction; kappa 1.000 |
| `tools/labelling_copies.py` on the files of `f419bf5`, from the filed list | script SHA-256 `0204e9d8...9185a55` and list `c6418ff3...7c7c452d` as recorded; 26 passages, 9 sections, 37 removals, 13 kept, 3 in fields, 0 unaccounted; all 7 copy hashes match |

`python3 -I tools/claim_check.py <brief> --source <.raw.txt>` on the six briefs (the quotes and numbers not found were not followed up one by one; briefs are mainly part B):

| Source | Quotes found / not | Numbers found / not | Text SHA-256 (start) |
| --- | --- | --- | --- |
| P-2026-07 | 15 / 1 | 127 / 0 | `34345d80` |
| P-2026-09 | 23 / 5 | 114 / 35 | `083a4799` |
| P-2026-12 | 123 / 54 | 787 / 36 | `b344e46e` |
| P-2026-13 | 89 / 3 | 321 / 4 | `340b6eaa` |
| P-2026-18 | 6 / 3 | 139 / 1 | `5a3c45a2` |
| P-2026-33 | 90 / 3 | 188 / 7 | `9f335d21` |

## What was checked and found

### 1. Labels

Matrix, both labellers' reports and the labelling record compared. Both labellers agree on all six rows, and the matrix carries their labels. The coherence line (`consistent 1/1`, `null 1`, `not informative 4`, `ALT-5 x1; neighbour x1`), the assessment line (`Open`, `Not assessed`), the pre-registration line and the verdict follow from the rows. No row is `Supports`, `Weakens` or `Contradicts`.

The four points asked of the reviewer:

1. **P-2026-33 `Consistent` (`neighbour`, ALT-5): confirmed.** Same as my blind label. Reverts and incidents are neighbour N4, with p-values (Table 4); selecting low-risk changes is what ALT-5 covers. ALT-6b and ALT-1 do not themselves predict lower rates, so they are not further blocking reasons.
2. **P-2026-07 loses `Supports`, `mixed-results`: confirmed.** False alarms are neighbour N2, so no `Supports` is possible; the level of §5.1.1 (90%) decides (reading 1); each variant is a result of its own (reading 3), and they fall on both sides.
3. **P-2026-12 `null-imprecise`: accepted as defensible; a close call.** My blind label was `no-exposure`. What moved me: the source reports review routed to AI review and auto-approval late in the window and not in the early period, which is element 3 present later and absent before; the record says that how well the exposure is measured is a matter of strength. The non-detection follows from the source calling the series stable and flat. The code order is applied. Either code leaves the verdict `Open`.
4. **P-2026-09 `mixed-results`: confirmed on reconsideration.** My blind label was `Consistent`. The brief's description of V2 ("CLI-orchestrated delivery pipelines for context preparation, implementation, and validation") meets element 3; weak measurement is a matter of strength; the untested 8.17 against 8.03 counts by its sign; reading 3 makes each version a result. The record's account of what it rests on is incomplete (M4).

### 2. Strengths

All four rows that need a rating have three ratings, all `Weak`; the rows of P-2026-09 and P-2026-13 keep the values of the record of 2026-12-20 and need no new rating. The matrix carries these values. My own judgment agrees: P-2026-07, indirect fit with three major concerns; P-2026-18, indirect with two or three; P-2026-33, indirect, and the E3 cap applies by name; P-2026-12, indirect with two or three. E6 is met by raters A and C. The departure from `research/models.yaml` is not recorded (M7).

### 3. Texts of the card, register, `state.toml` and CHANGELOG

- Checked against the originals (text and page images): for P-2026-07, 84-98%, 65-88%, CoT .94/.90 with .25/.24 of false alarms removed, 18 other variants below 90%, 26 of 28, precision 63-93% against 29% and 28%, 105 of 433 = 24.2%; the eight hybrid variants are the most precise. P-2026-33: one third, one fiftieth, the four kinds of change and the two that skip the score. P-2026-12: 19% to 84%, revert share about 3.2% (January to April 2025) and 1.7% (April 2026) read from Figure 8, +0.003 unmarked, the quoted words on p. 9. P-2026-09: 8.03, 8.17, 4.19, 2.09, 8.00, 5,850 against 3,200, 257 to 478, 245, 122. P-2026-18: 63.2 against 53.4, p = .0352, +16.2%, no detection at one to three runs. P-2026-13: p > 0.1. Counts 303 + 122 = 425 and 38 + 6 = 44; all 44 had a `Last verified` date at the base and lose it. No number in the card or register was found wrong.
- The rows set aside for no exposure whose result goes against the prediction are listed. The weaker-later-check sentence stands for P-2026-33 and in substance for P-2026-09, and is missing for P-2026-12 (M2).
- No current passage in `README.md`, `report/` (outside the generated appendix, which follows the cards), `protocols/`, another node or the register still says that TST-2 has support; older paragraphs are dated and carry pointers.
- Against the proposal (comment 8265359354): the matrix, the node section, the gap paragraph and each old/new pair stand as approved, with paths turned into links. `state.toml`, the CHANGELOG entry and the brief paragraphs were not given as exact words in the approval; they follow from it (section 5 describes the brief paragraphs).

### 4. Records

- The pre-registration file differs from comment 8263766096 only by the title, the approval paragraph and the removal of the two named sections. Comment 8264320803 supports the quoted approval; comment 8282642703 approves the texts, the fourteen readings and the COD-2 and TST-1 conditions; the proposal was posted (2026-12-31 21:02 UTC) before the change was committed.
- The task texts of labellers and raters quote the fields and state no expected label or direction.
- Trace of uses: the claims in the listed locations are right and `README.md`, report chapters and `protocols/` do not name TST-2 (N5 for two unlisted locations).
- Memory entry: agrees with the records. Work record: nothing found false; `independent_review = "Review unavailable"` is the pre-review state.
- Labelling, rating records and CHANGELOG: defects M1 and M3 to M7.

### 5. "TST-2 on 2026-12-31" paragraphs

All six name the current label and strength correctly and say that older words are history.

### 6. Checks

See *Commands and results*. All pass.

## Material findings

**M1. Two rows were not labelled again after their briefs changed.**
- Where: `evidence/primary/2026-du-llm-static-false-positives.md:182` and `evidence/primary/2026-he-enterprise-2x-mandate.md:761` (added in `a9cdec5`, after the labels of `225eced`); `governance/reviews/issue-236-2026-12-31-tst2-labelling.md:58`.
- Present text: "Neither changes a direction: the two variants still remove false alarms at the required level, and the row of P-2026-12 gives no direction."
- Evidence: *What a brief leaves out* says "In a matrix already labelled, a row whose source's brief changes in what it records on the outcome, a neighbour or the exposure is labelled again from copies prepared as *After a rule change* says, and E1 to E6 apply." It gives no exception for a change that the author judges harmless. The P-2026-07 row adds values on neighbour N2 for two variants; the P-2026-12 row adds the authors' limit on neighbour N4.
- Fix: label the rows of P-2026-07 and P-2026-12 against TST-2 again with two labellers from copies that hold the two new table rows, compare, apply E1 to E6, and replace the sentence above with the result: "Because the two briefs then recorded more on a neighbour, the two rows were labelled again by two models from new copies: <both labels>." If the maintainer prefers to accept the gap instead, record that decision in place of the sentence. I do not expect either label to change.
- My other check of later edits: the approved readings changed the briefs of P-2026-33 and P-2026-09 after the labelling, but restate facts that the briefs already held at `f419bf5` (the two groups that skip the risk model; ACAS at 8.00), so the rule is not triggered by them.

**M2. The card lacks the sentence that the approved record requires beside an N4 result.**
- Where: `research/hypotheses/nodes/TST.md:163-169` (bullet P-2026-12), built at `report/appendices/mechanism-hypotheses.md` near line 3175.
- Present text (end of the bullet): "printed without a mark of significance (Table I)."
- Evidence: pre-registration record, line 15: "N4 has no guarding quantity, so the card says beside such a result that fewer failures found later can also mean a weaker later check." The revert share is read as N4 and it falls; the sentence stands for P-2026-33 and, in other words, for P-2026-09, not here.
- Fix: "printed without a mark of significance (Table I). Fewer failures found later can also mean a weaker later check." Rebuild the appendix. The proposal that the maintainer approved lacks the sentence too, so the maintainer is told of the added words before they are written.

**M3. The labelling record misstates the share of false alarms that the two passing variants remove.**
- Where: `governance/reviews/issue-236-2026-12-31-tst2-labelling.md:33`.
- Present text: "with Claude (recall .94) and with DeepSeek (.90), which remove 24–40% of the false alarms (range over the four models)".
- Evidence: Table 2 (p. 8): these two remove .25 and .24. 24-40% is the range of chain-of-thought prompting over all four models.
- Fix: "with Claude (recall .94) and with DeepSeek (.90), which remove 25% and 24% of the false alarms (the labellers had only the range over the four models, 24–40%)".

**M4. The labelling record is wrong about what `mixed-results` of P-2026-09 rests on.**
- Where: same file, line 49.
- Present text: "P-2026-09: `mixed-results` rests on V2, whose difference from the baseline is small (8.17 against 8.03). Without V2 as a case of automated checking only favourable results remain, and the row would be `Consistent` (`neighbour`, ALT-5)."
- Evidence: labeller A reads V1 (8.63) as against too (reports file, lines 16 and 172; the record's own line 53), so under that reading unfavourable results remain without V2.
- Fix: "P-2026-09: `mixed-results` rests on V2 (8.17 against 8.03) and, for labeller A, also on V1 (8.63). Without V2 as a case of automated checking, labeller B's reading leaves only favourable results, and the row would be `Consistent` (`neighbour`, ALT-5); under labeller A's reading of V1 it stays `mixed-results`."

**M5. The CHANGELOG names the wrong next step.**
- Where: `CHANGELOG.md:8`, last sentence.
- Present text: "The rows of HUM-3, REQ-1 and COD-1 that rest on changed briefs are labelled again next."
- Evidence: `governance/memory.md:41` ("Next: REV-1, then the changed rows of HUM-3, REQ-1 and COD-1"), the implementation record (*Next*) and the accepted order.
- Fix: "REV-1 is labelled next, and then the rows of HUM-3, REQ-1 and COD-1 that rest on changed briefs."

**M6. The labelling record says that one session did the look.**
- Where: labelling record, line 58.
- Present text: "A session that had seen no label compared the brief of each of the six sources with its original before the labelling"
- Evidence: the linked implementation record lists the six sources in reports 1, 4 and 6, three sessions.
- Fix: "Three sessions that had seen no label compared the briefs of the six sources with their originals before the labelling".

**M7. The rating record does not record a departure from `research/models.yaml`.**
- Where: `governance/reviews/issue-236-2026-12-31-tst2-strength-rating.md`, *Limits* (lines 19-25).
- Evidence: `research/models.yaml`: strength-rater `model: sonnet, alternate: fable`, "neither may be the model that authored the rows (if it is, use opus in its place)". Fable was not run; opus, the author's model for the three new rows, was; haiku is outside the list. `AGENTS.md` asks for the model that the file assigns. The record of 2026-12-20 recorded its use of haiku as a departure.
- Fix: add under *Limits*: "**Departure from `research/models.yaml`.** The `strength-rater` role runs on sonnet and on its alternate, fable, and opus takes the place only of a model that authored the rows. Rater B is on opus, the model that enters the three new rows; fable was not run; rater C, on haiku, is outside the file's list. Raters A and C are on models that wrote no row of this matrix and meet E6. No value changes. The maintainer may reject the departure."
- No strength or verdict is affected.

## Non-material findings

- **N1.** Labelling record, line 58: "The labellers had the range of the first (24–40%) and not the second." Fix: "The labellers had the range of the false alarms removed (24–40%), not the two values and not the precision."
- **N2.** Labelling record, limit 2 (line 70): add "Labeller B's model also enters the three new rows."
- **N3.** `research/hypotheses/nodes/TST.md:218`: "no source with a row in it has an independent oracle" states more than is known for P-2026-09, where the paper does not say who writes the criteria. Fix: "no source with a row in it is shown to have an independent oracle" (approved wording, so tell the maintainer).
- **N4.** `research/hypotheses/register.md:929-931`: item "(6)" is placed after a sentence that closes item (5) and reads awkwardly. Fix: end item (5) with a semicolon before "(6)".
- **N5.** Implementation record, *Where TST-2 is used*: `research/hypotheses/TST-2/statement.md` and `evidence/documentary/2026-tencent-cloud-codebuddy-page.md:201` also name TST-2. Neither states a verdict. Fix: add one row for each with action "Keep".
- **N6.** Card, P-2026-09 bullet: V1 (8.63 against 8.03) is not named, although labeller A counts it against. Optional, with the maintainer told: add "(the version before it, with limited validation, had 8.63)".

## Matters for the maintainer

1. The approved node text omits the N4 sentence that the approved record requires (M2).
2. The proposal told you that P-2026-09 "is mixed because of one small difference (8.17 against 8.03)". That holds for labeller B's reading; labeller A also counts V1. No verdict depends on it.
3. Whether "neither of which authored the rows" covers rows that the calling session's model enters after the labelling (labeller B, rater B).
4. A field of the approved record ("Registered sources already known") showed the labellers and raters "Supports (weak; detection only)" for P-2026-18; fields are not removed by rule. The record discloses it.
5. The approved record says that the labelling reports will be filed with it; that tense is now out of date, and the words are approved text.
6. The gaps in the rules that the labelling record lists (reverts as N4, N1 where the reference is actual checking, checking effort without detection, the boundary to REV-2) are real; the P-2026-12 call turns on two of them.

## Limits of this review

- I am a Claude-family model, the model of labeller A, rater A, the red team and the look sessions; the author's model is also Claude. This is not a model-diversity check.
- My blind labels were written before the matrix and the records, but after the pre-registration record, which shows some earlier judgments.
- That the labelling and rating sessions were clean and did not see each other's work cannot be checked from the files.
- Part B's scope (the other briefs, the fourteen readings, the looks' additions) was not reviewed. I did not verify the six briefs line by line.
- Figure 8 of P-2026-12 was read from the rendered figure; the published code was only lightly searched; no code was run.
- `CONTRIBUTING.md` and the full source registry were not read.
- The three older rows' authorship rests on commit trailers.

## Independent review record

- Primary agent or reviewer: `claude-opus-5-6` (session of #236, `hypothesis-steward`)
- Independent reviewer: part A of review 1
- Reviewer model ID and session: `claude-sonnet-5-6`; subagent of the calling session (session ID of the run not visible to me)
- Access to the author's notes or session: None
- Flow reviewed: re-labelling of the TST-2 matrix, with its records and texts (Flow D additions only where they touch TST-2)
- Materials independently checked: as under *What was checked and found*
- Originals opened by the reviewer: `/mnt/project-files/source-originals/` P-2026-07 (arXiv 2601.18844v1), P-2026-09 (2603.20028v1), P-2026-12 (2607.01904v4), P-2026-13 (2607.08885v1), P-2026-18 (2608.17177v2), P-2026-33 (2605.30208v2); none unopened in this scope
- Numbers recomputed: 105/433, 303+122, 38+6, brief dates, read from Tables and page images as listed above
- Applicable rival selection, predictions/results and diagnostic conclusions checked: ALT-5, ALT-1, ALT-6b for P-2026-33; ALT-5 for P-2026-09
- Full-check scope and sampled uses by location: full check of the matrix, the node section and changed places, register changes, `state.toml`, CHANGELOG entry, the six label paragraphs and the TST-2 records; no sample
- Review round: 1
- verification_id confirmed by this review: none
- Model-diversity check: unavailable
- Outcome: Corrections required
- Discrepancies found: M1-M7, N1-N6
- Corrections completed: none (read-only review)
- Human decision required: matters 1 to 3; M1 if the author does not relabel; M7 acceptance
- Review date: 2027-01-01

## Outcome

**Corrections required**

The verdict `Open`, all six labels and all strengths are what the rules and the approved record give. The findings concern one unmet condition of the flow, one missing sentence of the card and five statements or omissions in records and the CHANGELOG.
