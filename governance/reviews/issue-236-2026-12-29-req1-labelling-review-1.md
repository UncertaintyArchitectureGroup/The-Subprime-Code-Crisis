# Issue #236, REQ-1 labelled again: independent review 1

**Outcome: Corrections required** (3 material findings). The labels, strength, coherence line and verdict are what the rules give. The findings are one false CHANGELOG sentence, one missing item in the rating record and one false count in the labelling record.

- **Reviewer:** independent-reviewer, model `claude-sonnet-5-6` (session ID not known to me). I am a Claude-family model.
- **Author and other models:** `claude-opus-5-6` wrote the change and its records; `claude-fable-5-2` first wrote the rows and the pre-registration record. Another session of my model was labeller A and rater A; other sessions of the author's model were labeller B and rater B.
- **Date and time:** 2026-12-29; last `date -u` before writing: Tue Dec 29 11:37:42 UTC 2026.
- **Head and base:** `125244d05c36dc0537b3d709c8ee7cdff4e23be5` against `68ddfc749523c82157bc97482128a5e272313e46` (`main`). Worktree `/tmp/rv253-1`, clean at the end. Nothing edited, committed, pushed or commented.

## Start-of-work declaration

- Role: independent-reviewer. Active issue: #236 step 5 (live plan #143). PR #253, review round 1. Flow: re-labelling after a rule change.
- Read in full: `AGENTS.md`, the role file, the `independent-review` and `validator-pitfalls` skills, `governance/independent-review.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the Requirements node, and the labelling, rating, reports, implementation and passages/copies records.
- Read in the relevant sections: `hypothesis-evaluation.md`, `templates.md`, the C2 pre-registration record and the six briefs.

## Commands and results

| Check | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` / `status` | register matches `research/hypotheses/`; REQ-1 `Open` |
| `repository_intelligence.py ... verify` | context is fresh |
| `python3 -m unittest discover` | 471 tests, OK |
| `repository_gate.py`, base `68ddfc7` | passed |
| `rating_compare.py` on the labellers (`--direction`) and on the raters | 11/11 and 1/1 agreed; kappa undefined |
| `labelling_copies.py` regenerated at `6001279` | 12 files, 28 passages, 11 sections, 46 places removed, 6 labels kept with reason, 0 unaccounted; all 12 SHA-256 match the filed list; passages-list and tool hashes match the record |

## 1. My own reading of six pairs

Written at 11:31Z, before I opened the matrix, node, register or labelling records. Reproduced as written.

| Source | Direction | Reason | Rule sentence that decides | Other label considered |
| --- | --- | --- | --- | --- |
| P-2026-19 | Not informative | no-exposure | "`no-exposure` (the pre-registered exposure is absent or not measured)". No requirement is drafted by or with AI in any arm (humans write templates or none; no writing time). | null-imprecise, if G1 (ambiguity left to the model) is read as the exposure: G3 vs G1 failures is Holm p = 0.205, so "Where tested analyses of one contrast disagree, a favourable result counts only if all of them detect it". Not Supports on either reading. |
| P-2025-16 | Not informative | mixed-results | "`mixed-results` needs two results, each with its own comparison, that point in different directions": semantic rejection worse for LLM drafts, syntactic defects better for two of three. Coverage gaps observe the exposure in part. | no-exposure (whole exposure with downstream scoring not measured). |
| P-2026-21 | Not informative | no-exposure | same no-exposure sentence: no AI drafting of a specification is measured (issue references). | null-imprecise / mixed-results if "specification present" were the exposure. |
| P-2024-04 | Not informative | no-exposure | "the source measures the exposure named in the pre-registration record": AI drafting and time measured, but no unresolved intent or assumption is identified against anything. | mixed-results, if AI drafting alone is the exposure. |
| P-2025-15 | Not informative | no-exposure | same; "Where the exposure is absent or not measured the row is `Not informative` (`no-exposure`) whatever its result." | Weakens (alignment higher for the LLM, p = 0.002), if AI drafting alone is the exposure. |
| P-2026-22 | Not informative | no-exposure | same. | Weakens (model documents rated above the no-AI one, untested point estimates), if AI drafting alone is the exposure. |

All six match the matrix. Step 1 was not blind to P-2026-19 leaving `Supports`, because my task said so.

## 2. Originals for the six

Opened:

| Source | Version |
| --- | --- |
| P-2026-19 | arXiv 2611.20195v1 |
| P-2025-16 | arXiv 2507.19113v1 |
| P-2024-04 | arXiv 2404.17842v1 |
| P-2025-15 | arXiv 2501.19297v2 |
| P-2026-22 | arXiv 2606.24060v1 |
| P-2026-21 | ESEM 2026 publisher PDF (drops.dagstuhl.de, LIPIcs vol. 394); SHA-256 matches the brief's prefix |

Not opened: P-2023-04, P-2026-17, P-2026-20, P-2025-17, P-2025-18.

P-2026-19, what the original says:
- Participants wrote the specifications: "G2 and G3 first produced a specification artifact", required to complete the template before coding.
- ChatGPT-4o was used "for reasoning, coding, debugging, and test generation". No AI use for writing specifications is reported, and none is expressly allowed or forbidden.
- The data/AI statement says generative AI was part of the experimental method and, outside the experiment, was used only for language and grammar editing.
- Writing time is not reported.
- Three-group ANOVA F(2,69) = 26.77, p < .001. Negative binomial G3 against G1: IRR 0.48 [0.24, 0.93], p = 0.029, Holm 0.205. Tukey pairwise results are printed for failure-mode diversity, not for failure counts.
- RQ2 also has an adverse association for acceptance criteria (OR 0.37 [0.30, 0.45]). The regression OR is 2.22 [0.39, 17.35].

The record's exposure quotation matches. The numbers the card and records give for P-2025-16, P-2025-15, P-2026-22 (Table II, all seven criteria) and P-2026-21 are correct.

`claim_check` (E7), quotes found/not found and numbers found/not found:

| Brief | Quotes | Numbers |
| --- | --- | --- |
| P-2026-19 | 8/0 | 61/0 |
| P-2025-16 | 12/2 (both quotes are from a web page source, D-2026-14) | 75/0 |
| P-2026-21 | 22/0 | 79/0 |
| P-2024-04 | 11/1 (broken by figure text; verified by hand) | 45/0 |
| P-2025-15 | 13/0 | 49/1 (0.001 is "p<0.001") |
| P-2026-22 | 21/3 (web page D-2026-13) | 50/3 (the three are date artefacts) |

## 3. Verdict for P-2026-19

- The rule text with the pre-registration record gives `Not informative` (`no-exposure`).
- `Supports` is not open.
- If the exposure were taken as met, the code would be `null-imprecise` or `mixed-results`. A non-detection is not a direction, so `Consistent` on that contrast is not available, contrary to labeller A's stated alternative (M-level: none, because the card only reports what the labeller named).
- The verdict is `Open` either way.
- The assessment line, the pre-registration line with its `post hoc` item, the coherence line (0/0, 0/0, 0/0, 0, 11) and the verdict are what the rules give.

## 4. All eleven rows

- By script, direction and reason equal both labellers' and the main matrix in 11/11.
- The record's old-to-new table matches `main` and the new matrix in 11/11. Ten rows were `Cannot distinguish` and P-2026-19 was `Supports`. Families and strengths are unchanged.
- The other five, judged from briefs: P-2026-17 `no-exposure`; P-2026-20, P-2025-18 and P-2025-17 `no-measure`; P-2023-04 `no-exposure`. I agree with all five.
- The rules do not say whether unnamed proxies of the outcome (SZZ, hidden tests) count. P-2026-21 could otherwise be `no-measure`. The labelling record says as much.

## 5. An exposure with several parts

- The rule text does not expressly decide how many parts must be measured.
- The relevant sentences are "the source measures the exposure named in the pre-registration record", "Where the exposure is absent or not measured ..." and "How well the exposure is measured is a matter of strength, not of this test". The natural reading is the exposure as named, that is, whole.
- The record's statement is fair. Its table has an omission (N2).
- The HUM-3 statements are true (only P-2026-12 is `Consistent`; the other 22 are `no-exposure`).
- "REQ-1 would be `Open` on that reading too" is true, because `Weak` contrary rows are not material. "No answer makes a row support either card" also holds.

## 6. Strength

- Both ratings are recorded (`Weak`/`Weak`), only P-2026-19 needed one, and the matrix has `Weak`.
- My judgement is `Weak`: randomised, one major concern (measurement validity), indirect fit (the population is not AI-drafted). With direct fit it would be `Moderate`. No E3 cap applies.
- The raters' task named the result by measure, comparison and location without direction or value, as *Measurement by result* asks.
- The agreement rate is missing (M2).

## 7. Labelling and strength records

- The task texts quote or name the fields, without paraphrase or an expected label. The departure for rivals without an ID is disclosed.
- "2 of 2" and "9 of 9" are correct.
- Draft 4, section 7 step 5, says labellers are not given the author's expectation for the row. I found none in their inputs.
- Removal sample (three diffs and a script over all): only direction parentheticals and card sections were removed, and no row label remained. Some finding-direction words remain in the P-2026-21 copy, which is not a row label.
- One count is false (M3, with N7).

## 8. Card and register

- The numbers and the gap-map, summary and register statements check out. The rows against the prediction and the mixed-results row are named (points at N3 and N5).
- The system-model text is flagged as stale for the system analyst. No intervention is graded on REQ-1. `report/01_the_illusion.md` line 217 is still true.
- I found no other current text citing REQ-1 or P-2026-19 as support apart from the brief table row, which carries a note, and historical CHANGELOG and memory entries.
- Test type "none available" is consistent with its routing.

## 9. Briefs

Each of the eleven has one state sentence, and it matches the matrix. The only changes are additions under "Repository locations using the source". No finding, quote, locator, mark, state or date changed, so not resetting any state is right.

## 10 and 11. Records, PR and flow

- #236 is the active issue, with a checkpoint for step 5. There is one new work record, the surfaces are covered and the gate passes.
- #236 itself calls steps 3 to 6 the author's proposed order. Draft 4, section 7, which includes this trial, was approved on 2026-12-27, and #143 places it in the order of 2026-12-28. The trial is approved; the wording about the approval is imprecise (N1).
- "Independent review: not done yet" in PR #253 and `Review unavailable` in the work record are true until this review is recorded.

## Material findings

### M1. A false statement in the CHANGELOG

`CHANGELOG.md` line 8 reads:

> - The requirements card lists the results that go against the prediction in sources without the exposure. The C2 summary, the gap map and the system model say `Open`, and REQ-1 now has no test from public evidence.

The gap map does not say `Open` anywhere. `research/hypotheses/register.md` line 978 shows "0 / 0 / 0; labelled again on 2026-12-29: 11 `Not informative`" and "None available". "C2" is also unexplained for an outside reader.

Replace with:

> - The requirements card lists the results that go against the prediction in sources without the exposure. The summary table of the requirements, intent and design hypotheses and the system model say `Open`, the gap map shows all eleven rows as `Not informative`, and REQ-1 now has no test from public evidence.

### M2. The rating record states no agreement rate

File: `governance/reviews/issue-236-2026-12-29-req1-strength-rating.md`, *Outcome*. `governance/hypothesis-evaluation.md` lines 1186-1189 require the record to hold "both tables, the resolution of each disagreement and the agreement rate", computed by `tools/rating_compare.py`, per cluster.

Add after line 8 (the bullet "Rater A ... and rater B ... both gave **`Weak`**. ..."):

> - Agreement: 1 of 1 row (100%) by `python3 tools/rating_compare.py`, cluster C2; Cohen's kappa is undefined for one row. There is no disagreement to resolve.

### M3. A false count in the labelling record

File: `governance/reviews/issue-236-2026-12-29-req1-labelling.md` line 62:

> 3. **What the removal cost.** The removed sections of the briefs, *Hypothesis cards this source bears on*, held two readings of the exposure by the author of the briefs that differ from both labellers'. For P-2024-04: "Shows the exposure (drafts 7–47× faster than self-reported human writing)". For P-2025-15: "Establishes the exposure side only". The labellers did not know them. They bear on the first finding below.

There is a third. The removed row in `evidence/primary/2025-ulloa-product-manager-genai-delegation.md` line 222 (P-2025-17) begins "The exposure exists in this setting: drafting and refining documents is the most reported use (73%)".

Replace with:

> 3. **What the removal cost.** The removed sections of the briefs, *Hypothesis cards this source bears on*, held three readings of the exposure by the author of the briefs that differ from both labellers'. For P-2024-04: "Shows the exposure (drafts 7–47× faster than self-reported human writing)". For P-2025-15: "Establishes the exposure side only". For P-2025-17: "The exposure exists in this setting". The labellers did not know them. They bear on the first finding below; the P-2025-17 row is `no-measure`, a code that comes before `no-exposure`.

## Non-material points

**N1. Approval wording.** Present text:
- `governance/reviews/issue-236-2026-12-29-req1-labelling-implementation.md` line 7: "The maintainer set the order of the steps on 2026-12-28."
- Work record line 4: "Step 5 of #236, whose order the maintainer set on 2026-12-28."
- PR body: "the order of work was set by the maintainer on 2026-12-28" and "Maintainer decision and date: the order of the steps, 2026-12-28."

Replace in all of them with the content: "Step 5 of #236 is in draft 4, section 7, approved by the maintainer on 2026-12-27; #143 places it in the order of work of 2026-12-28."

**N2. The question table omits two rows.** Labelling record line 90, second cell, reads "P-2025-15 and P-2023-04 turn against REQ-1, and P-2026-22 turns against it or becomes mixed". Replace with: "P-2025-15 and P-2023-04 turn against REQ-1, P-2026-22 turns against it or becomes mixed, P-2024-04 becomes mixed, and, if unresolved assumptions alone count, P-2026-19 becomes `null-imprecise` or `mixed-results`".

**N3. One model is not named.** `research/hypotheses/nodes/REQ.md` lines 162-163 read "7.14% against 37%), which is the other direction." Replace with: "7.14% against 37%), which is the other direction; GPT-3.5 had more (53.85%), which is the predicted direction."

**N4. The card's Context is wider than the record's population.** Lines 172-174 still say "or left implicit in prompts". The summary row at `register.md` line 962 dropped "or implicit" without the implementation record saying so.
- Append to the paragraph ending at line 131: "The card's *Context* below also names requirements left implicit in prompts; the pre-registration record's population does not, and the labels follow the record."
- Add to the implementation record's *What changed*: "The summary row of REQ-1 no longer says 'or implicit'."

**N5. An adverse association and an absence are not on the card.**
- After line 156, add: "P-2026-19 also reports an association against the prediction: acceptance criteria in a specification went with fewer passed tests (odds ratio 0.37, 95% CI 0.30 to 0.45), which the authors read as a signal of task complexity."
- At lines 153-155, after "drafting with AI is not measured", add "; the source found no output of a spec-driven tool in its sample (§6.3)".

**N6. A missing limit.** Draft 4 had already discussed the REQ-1 row and expected it to fall, so "a matrix not used to write the rules" holds only in part. Add to the labelling record's *Limits*: "8. **The row was looked at when the rules were written.** Draft 4 of version 3, section 1, discussed the REQ-1 row and expected it to fall; the labellers were not given that."

**N7. A source fact also went with the removal.** "median 64 against 116" prior commits (§6.1, P-2026-21) stands only in the removed row (`evidence/primary/2026-hill-specification-artifacts-defects.md` line 224 in the unstripped brief). It has no label effect. Append to Limit 3: "One source fact also went with those sections: the median of prior commits in P-2026-21 (§6.1)."

## Matters for the maintainer

These are not defects of this change.
- How many parts of an exposure a source must measure.
- The card's *Context* against the record's population, and "assisted" in "clearer assisted specifications" being undefined. Labeller B and rater B raised this, and it is not in the labelling record's findings.
- Whether unnamed proxies of an outcome count.
- How fit is rated when the measure is direct but the population is not.
- Whether a three-group ANOVA is a tested analysis of the pairwise contrast.
- The system-model row still says "consistent with" for a row now `Not informative` (already flagged for the system analyst).

## Limits of this review

- I am a Claude-family model, the same model as labeller A and rater A, and the author's model is that of labeller B and rater B. This is not a model-diversity check. Other sessions of my model may have reviewed several of the briefs.
- Step 1 was not blind to P-2026-19 leaving `Supports`.
- Five originals were not opened.
- For P-2026-21, a publisher URL I guessed returned 404; I then reached the PDF through the DOI.
- The labellers' blindness and separation cannot be verified from the records.
- I read draft 4's approval through the issue text.
- Some long files and issue comments were read through truncated output, so not every line may have been seen.
- The harness auto-loaded `CLAUDE.md` and skill texts from `/home/user/the-subprime-code-crisis`; I opened no file there. I read my own tool-output overflow files under `/root/.claude`.
- Scratch files are in `/tmp/rv253-1-scratch`.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (session of #236, hypothesis-steward).
- **Independent reviewer:** independent-reviewer role.
- **Reviewer model ID and session:** `claude-sonnet-5-6`; session ID not known to me.
- **Access to author's notes or session:** none.
- **Flow reviewed:** re-labelling of the REQ-1 matrix after a rule change (#236 step 5), PR #253.
- **Materials independently checked:** the diff, the matrix, card, register, eleven briefs, the records, the PR text, the checks above.
- **Originals opened:** the six in item 2; unopened: P-2023-04, P-2026-17, P-2026-20, P-2025-17, P-2025-18.
- **Numbers recomputed:** matrix, labeller and record agreement; coherence line; copy hashes; card numbers against originals.
- **Rival selection, predictions/results and diagnostic conclusions:** checked for REQ-1; no row is `Consistent`, so no rival blocks a row.
- **Full-check scope and sampled uses:** all eleven rows; six originals; other uses sampled at `report/01_the_illusion.md:209-217`, `register.md`, `evidence/primary/README.md:55`, `REFERENCES.md:228` and the REQ-2 paragraph of the Requirements node.
- **Review round:** 1.
- **verification_id confirmed:** none confirmed; no source state changes.
- **Model-diversity check:** no (Claude family throughout).
- **Outcome:** Corrections required.
- **Discrepancies found:** M1 to M3, N1 to N7.
- **Corrections completed:** none (read-only review).
- **Human decision required:** none for these corrections; the method question stays with the maintainer.
- **Review date:** 2026-12-29.

## Outcome

**Corrections required**
