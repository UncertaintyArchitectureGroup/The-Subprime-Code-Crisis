# Issue #236, HUM-3 labelled again: independent review 1, part A

**Outcome for part A: Confirmed.** I found no material finding. There are three non-material points and six matters for the maintainer.

## Reviewer, author and scope

- **Reviewer:** independent-reviewer role, `claude-sonnet-5-6`, a Claude-family model.
- **Author of the change and its records:** `claude-opus-5-6`. The rows were first written by `claude-fable-5-2`.
- **Finished:** 2026-12-28, about 22:42 UTC (last `date -u`: 22:41:23).
- **Head and base:** `8dde86b18a5bbf7a7181cd21e22db14c92c552f3`; `main` is `6a3cace300be30f365f4cc51dcc3a5706f107001`. I read `git diff 6a3cace..8dde86b` in `/tmp/rv252-a`.
- **Model overlap:** other `claude-sonnet-5-6` sessions were labeller A and rater A and reviewed several briefs. `claude-opus-5-6` sessions were labeller B and rater B and wrote parts of several briefs. Where the labellers differ I decided by the rule text.

## Start-of-work declaration

- **Read:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, the `independent-review` skill, `validator-pitfalls` and `governance/independent-review.md`.
- **Read in `governance/hypothesis-evaluation.md`:** "Consistent and Not informative" (all), "Coherence line", "Occurrence parts", the source strength rubric and "Derived verdicts".
- **Read in full:** both HUM-3 pre-registration records and the labelling record.
- **Read in part:** `evidence/SOURCES.md` (the rows I needed), the strength rating record and the four labellers' report files (task texts and the passages I needed), and `governance/templates.md` (the review record).
- **Limit of the large reads:** some long outputs were cut by the tool, so not every line of every large file was displayed.

## Commands and results

| Command (in `/tmp/rv252-a`, `PYTHONDONTWRITEBYTECODE=1`) | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | `Repository contract passed.` |
| `python3 -m tools.evidence_state_check` | `Evidence-state integrity passed.` |
| `python3 tools/hypothesis_register.py check` | the appendix matches `research/hypotheses/` |
| `tools/labelling_copies.py <passages> --root <export of 6a3cace> --out` | 31/31 copy hashes equal `-labelling-copies.txt`; 128 passages, 29 sections, 170 removals, 55 kept, 15 in fields, nothing unaccounted |
| `sha256sum` of the list and the tool | `1f5ffb7f…7f42b63` and `0204e9d8…9185a55`, as the record states |
| `git status --short` | empty |

`labelling_copies.py --check` at the head stops on a passage in `2024-cihan-automated-code-review.md`. This is expected, because the briefs' state lines were changed after the copies were made. At `6a3cace` it reproduces them exactly.

## 1. My own reading first

Written before I opened any matrix, card, register or review file of this change. Before writing it I had seen the file names in `git diff --stat` and had run `git log`. As written:

| Pair | My direction | My reason | Deciding rule sentence | Open reading I noted |
|---|---|---|---|---|
| premise P-2026-04 | Consistent | neighbour, ALT-3, ALT-5 | "`Consistent`: the source reports a result in the direction the hypothesis predicts, on the pre-registered outcome or on a neighbour named ... and the row is not `Supports` because at least one named reason blocks it." (PRs opened per worker and time to merge rose, detected) | whether ALT-3 is among the rivals |
| premise P-2026-34 | Not informative | null-imprecise | "A tested result that does not exclude no difference is a non-detection" (merge time); PR openings per repository: "Where tested analyses of one contrast disagree, a favourable result counts only if all of them detect it" | mixed-results if per-repository counts (PRs up, commits down) were read as neighbours |
| premise P-2026-41 | Not informative | no-exposure | "Where the exposure is absent or not measured the row is `Not informative` (`no-exposure`) whatever its result." | none |
| mechanism P-2026-12 | Consistent | ALT-1, ALT-2, ALT-5, REV-1 | "A favourable result that a rival also predicts counts for nothing"; "How well the exposure is measured is a matter of strength, not of this test" | no-exposure, because no checking time is measured; the text does not clearly decide |
| mechanism P-2026-14 | Consistent | neighbour, HUM-1 | the same two sentences; comparator "comparable receivers at lower volume" (83 against 125 lines in equal time) | no-exposure |
| mechanism P-2026-38 | Not informative | no-exposure | "Where the exposure is absent or not measured..." | none |
| mechanism P-2026-40 | Not informative | no-exposure | the same sentence | none |
| remedy tools P-2026-12 | Not informative | mixed-results | "`mixed-results` needs two results, each with its own comparison, that point in different directions." | no-measure, or Weakens (untested 73 h against 63 h) |
| remedy tools P-2026-31 | Not informative | mixed-results | "A favourable pooled estimate never sets aside a subgroup result against the prediction that the source detects: the row is `mixed-results`" (hazard 1.042 human, 0.785 bot) | none |
| remedy tools P-2026-37 | Consistent | neighbour | "on a neighbour named in the pre-registration record" (time to merge lower, detected) | no-exposure, or outside-population |
| prose P-2026-13 | Not informative | null-imprecise | "`null-imprecise` (no difference detected, and the result is not precise enough to exclude the pre-registered meaningful size, or no size was registered)" | none |

**Comparison with the matrices.**
- **Direction agrees for 5 of 11:** P-2026-41, mechanism P-2026-12, P-2026-38, P-2026-40 and P-2026-13.
- **Reason differences among those five:**
  - P-2026-41: the matrix has `no-measure`, which comes first in the order of codes. I accept it, since editor session time is not a measure of the outcome or of a named neighbour.
  - Mechanism P-2026-12: I withdraw ALT-2. It predicts adaptation "within a defined period", and the coverage fall had not reversed in the last month.
- **Differences in direction:**
  - P-2026-04: I missed the subgroup results (item 4).
  - P-2026-34: the matrix reads commits per repository-month as output per author, and the card says so. Both labellers did the same. I accept it.
  - P-2026-12 tools: Figure 12 shows the all-PR series not below its pre-ramp level, so there is no favourable pooled result. My `mixed-results` was wrong.
  - P-2026-31 tools: the favourable human-PR result would be Not informative alone (AI use by contributors is not observed), so it does not make the row mixed. My `mixed-results` was wrong.
  - P-2026-37: I did not apply the unplaced-population rule. The row is Not informative under either labeller's code.
  - P-2026-14: the text does not decide (item 4).

## 2. Originals

I made one `curl -sL` try per address and compared SHA-256 with the brief. Numbers, comparisons and locators were checked by text search, and by rendering Figure 12.

| Source | Version | Result |
| --- | --- | --- |
| P-2026-12 | arXiv 2607.01904v4 | opened, hash equal. 3.1x volume, 1.5x pool, 2.0x load, 89% to 68%, about 19% to about 84%, 802, 196,212, "upper bound", Figure 12 (about 73 h against about 63 h) |
| P-2026-13 | arXiv 2607.08885v1 | opened, equal. p > 0.1, time p = 0.022, the arm means, 54.3 against 62.7, OR 0.58, 3.99 against 4.25 |
| P-2026-14 | arXiv 2607.26375v1 | opened (the brief records no hash). 0.038 (SE 0.103), 59 students |
| P-2026-31 | arXiv 2611.22793v1 | opened, equal. 1.042 (0.011), 0.785 (0.078), 0.971, 689/1,902 |
| P-2026-34 | arXiv 2607.05677v1 | opened, equal. 19.2 to 7.7, 5.1 to 6.3, 1.7 to 2.1, 10.5 to 29.4, no reliable ITS changes |
| P-2026-37 | arXiv 2508.11034v2 | opened, equal. -0.4921 (0.0745), 9 against 23 h |
| P-2026-38 | author copy of the TSE paper | opened, equal. 42.99 [36.12, 49.86], OR 0.58 [0.38, 0.91], no tool logs |
| P-2026-40 | arXiv 2407.13648v1 only | preprint opened (83.88 against 71.90). The journal version was refused (403), so its 84.7 against 71.4 is **not checked** |
| P-2026-41 | arXiv 2411.11401v3 | opened, equal. 4.269 (1.331), -0.004 (0.351), 4.710 (0.792), 89%, 50% |
| P-2026-04 | fion.ac/jellyfish.pdf | refused (403), **not opened**; the subgroup intervals are unverified |
| P-2026-17, P-2026-07 (samples) | arXiv 2608.21298v1, 2601.18844v1 | opened; the figures behind the rows are as the briefs give them (see A-N1) |

## 3. Rows the independent reviewer has to confirm

The record names P-2026-13 (leaves `Weakens`) and mechanism P-2026-12 (moves to `Consistent`). My script comparison with `main` shows these are all such rows. The other label changes are `Consistent` to `Not informative`, `Not informative` to `Weakens`, or a change of code only.

**P-2026-13, AI-written prose: confirmed, `Not informative` (`null-imprecise`).**
- The accuracy comparison of comment against no comment is a non-detection (p > 0.1, no estimate, no registered size).
- The longer time is a cost, which 3.2 says "gives no direction for this part".
- Under-specified against exact compares two AI representations.
- The move onto the prose is not measured by correctness.
- No other label is open. This agrees with my step 1.

**P-2026-12, mechanism: confirmed, `Consistent` (`ALT-1, ALT-5, REV-1`), on a reading the text allows but does not force.**
- **Exposure:** the registered exposure is "volume per receiver against the checking time available to that receiver, recorded from duties and schedules". It is only partly measured. PRs per reviewer is a count of changes, median size also rose, and checking time is not measured at all.
- **What decides it:** "How well the exposure is measured is a matter of strength, not of this test" allows the lenient reading. No sentence says that one of the two terms suffices.
- **Other label open:** `no-exposure`. The record, the card and finding 1 all say this openly.
- **Result:** human coverage fell and automated coverage rose, both in the predicted direction, on the direct response "share of content covered by human and by automated checks". The source gives shares of PRs, not of content, and no test.
- **Rivals:** ALT-1 (a substitute), ALT-5 (the mandate, tools and bots came together) and REV-1 (count, not content) each predict it. HUM-1 predicts lower understanding, which is not measured.

## 4. Rows where the labellers differ

| Row | My resolution | Deciding rule sentence | Direction changes? |
| --- | --- | --- | --- |
| Premise P-2026-04 | **Resolved: `Not informative` (`mixed-results`)**, the matrix label | "A favourable pooled estimate never sets aside a subgroup result against the prediction that the source detects: the row is `mixed-results` and the card names both." This rests on the brief's intervals read from plots; I could not open the original. | No |
| Mechanism P-2026-38 | **Resolved: `Not informative` (`no-exposure`)**, the matrix label | "Where the exposure is absent or not measured the row is `Not informative` (`no-exposure`) whatever its result." No line count by condition is printed. Separately, the interaction model (OR 0.46 [0.22, 1.00], p = 0.05) is a non-detection, and "a favourable result counts only if all of them detect it". The open-question subset is detected (OR 0.45), and no rule speaks of sub-outcomes. | No |
| Mechanism P-2026-14 | **The text does not decide.** The matrix label stands; question to the maintainer | It turns on whether the author's own longer file at self-check (124.89 against 83.08 lines in the same 50 minutes) is "volume per receiver against the checking time". No sentence says. A later `Consistent` would need an E6 rating first. | Not now |
| Remedy P-2026-37 (code only) | **The text does not decide.** The matrix code stands; question to the maintainer | The order of codes applies only once both fit. Whether pooled GPT use by either side measures "an AI tool for the receiving role" is not stated. 3.6 keeps the row in the part and gives no label. | No |

## 5. All rows

- **Script check:** all 62 rows (13, 23, 10, 3 and 13) equal the labellers' agreement or the tie-break. There are 4 differences between labellers (above) and 8 rows changed from `main`, exactly the record's table with the right old and new labels. No unlisted row changed, and no strength or family changed. All 13 former remedy rows are in the two new matrices.
- **Unchanged rows sampled, judged from the briefs, all agreeing:**
  - Premise: P-2026-32, P-2026-35, P-2026-16, P-2025-03.
  - Mechanism: P-2026-37, P-2025-02, P-2026-36, P-2026-31, P-2026-42.
  - AI tools: P-2026-33, P-2026-08, P-2026-42, P-2026-17, P-2026-07, P-2026-41.
  - Prose: P-2026-39, P-2026-40.
  - Occurrence: P-2026-12, P-2025-03, P-2026-31, P-2026-42.

## 6. Strength

- **Coverage:** 16 rows needed a rating, and none is omitted. Both raters gave `Weak` to all 16, and the matrices carry `Weak`. P-2026-41 (premise) and P-2026-40 (mechanism) changed only their code.
- **Prose rows (P-2026-13, -39, -40): `Weak`, in my judgment.** Fit is indirect, since the measure is the neighbour "accuracy or time in a laboratory judgement task" and not intake time with later understanding. None qualifies as "would be `Strong` but indirect": P-2026-13 reports only a p-value, P-2026-39 has a major measurement concern, and P-2026-40 has a major selection concern.
- **Mechanism P-2026-12: `Weak`.** The design is descriptive with major concerns on confounding and precision, so it is `Weak` under either fit.
- **Named results:** they give measure, comparison and place without direction, as *Measurement by result* asks. The record discloses that "by subgroup" lets a rater guess.

## 7. Coherence lines and verdicts

I recomputed these from the matrices; all match.

| Matrix | supports | consistent | against | null | not informative |
| --- | --- | --- | --- | --- | --- |
| Premise | 0 | 4/4 | 2/2 | 0 | 7 |
| Mechanism | 0 | 1/1 | 0 | 0 | 22 |
| AI tools | 0 | 1/1 | 7/7 | 1 | 1 |
| Prose | 0 | 0 | 2/2 | 1 | 0 |
| Occurrence | 0 | 1/1 | 0 | 0 | 12 |

- Every verdict `Open` is correct: there is no `Supports` row and every contrary row is `Weak`.
- The pre-registration lines are true to the records, including what they mark as `post hoc`.

## 8. The labelling record

- **Required content:** it holds both reports, the task texts, the tables, agreement overall and by favouring rows, the measurement-rival table with places in the brief, the `outside-population` quotation, what the labellers could see, and every changed row. The resolutions remain to be added (A-N2).
- **Figures verified by script:** 12/13 (kappa 0.874), 21/23 (0.465), 10/10, 3/3 and 13/13; 19/21 favouring rows and 40/41 others; 59/62. "Five rested on one" and "eleven rows against are all `Weak`" are true.
- **Task texts:** I found no field, rival or prediction reworded, and no expected label given. The occurrence example "`Provisional support`" is disclosed.
- **Removed passages:** I read samples from P-2026-35, -40, -41 and -12, and searched all brief copies for numbers lost in removal. I found no lost source fact beyond those the record names, apart from items retained elsewhere in the copy.
- **Findings on method and limits:** limits 4 and 5 and the "strict reading" statement match the briefs and reports.

## Material findings

None.

## Non-material points

**A-N1. The P-2026-07 brief does not record the recall of the standalone prompts.**
- **Location:** `evidence/primary/2026-du-llm-static-false-positives.md`, about lines 111-113.
- **Present text:** "- **Standalone prompting (weaker).** FPR_R ranges: basic 0.26–0.52, chain of / thought 0.24–0.40, few-shot 0.43–0.72, bug-type prompts 0.52–0.65; accuracy as low / as 0.40 for basic prompting."
- **Evidence:** Table 2 of v1 gives standalone recall of 0.54 to 0.94. Chain of thought reaches 0.94 (Claude-Opus-4, FPR_R 0.25) and 0.90 (DeepSeek-R1, FPR_R 0.24).
- **Fix:** append to that bullet "Recall of the standalone prompts runs from 0.54 to 0.94 (Table 2); chain of thought reaches 0.94 (Claude-Opus-4, FPR_R 0.25) and 0.90 (DeepSeek-R1, FPR_R 0.24), so these two meet the 90% threshold while removing about a quarter of the false alarms."
- **Effect:** no label changes. A favourable result from an unplaced setting would not make the row mixed. The gap predates this change.

**A-N2. The labelling record does not yet hold the resolutions.** *Re-labelling an existing matrix* asks for "each resolution".
- **Location:** `governance/reviews/issue-236-2026-12-28-hum3-labelling.md`, after the sentence "If a review resolves P-2026-14 or P-2026-38 as `Consistent`, the row changes direction and is rated for strength (E6) before the matrix changes."
- **Fix:** add "**Independent review 1, part A** (`claude-sonnet-5-6`) confirmed P-2026-13 and the mechanism row P-2026-12. It resolved P-2026-04 as `Not informative` (`mixed-results`) and P-2026-38 as `Not informative` (`no-exposure`). It found that the rule text does not decide P-2026-14 or the code of P-2026-37; the matrix labels stand and both go to the maintainer."
- **Related:** the card says "the second label stands by the tie-break" for P-2026-14 and P-2026-38. That stays true for P-2026-14 and may be updated for P-2026-38.

**A-N3. One card phrase about P-2026-07 is wider than the result it rests on.**
- **Location:** `research/hypotheses/HUM-3/card.md`, in "*Remedy: AI tools, what the seven rows do and do not say.*"; the appendix is built from it.
- **Present text:** "recall below the level the firm asks for (P-2026-07)" (wrapped across two lines).
- **Fix:** "recall of the hybrid techniques below the level the firm asks for (P-2026-07)".

## Matters for the maintainer

These concern the approved rules or division, not defects of this change.

1. The mechanism's exposure has two terms, and no source measures checking time. P-2026-12 counts only on a lenient reading.
2. The neighbour "understanding after AI-assisted work without a volume measure" sits beside a required volume exposure (P-2026-14 and P-2026-38).
3. No named neighbour covers a per-repository count. P-2026-34 rests on reading it as output per author.
4. No sentence says whether pooled use of a tool by author and reviewer measures a tool for the receiving role (P-2026-37).
5. One detected subgroup among many, without correction, makes a row mixed (P-2026-04).
6. A contrary or consistent result need not use the registered comparator (P-2026-35 premise, P-2026-12 AI tools). P-2026-12 AI tools has no comparison that isolates the tool.

## Limits of this review

- A Claude-family reviewer, the same model as labeller A and rater A; this is not a model-diversity check.
- The P-2026-04 original and the journal version of P-2026-40 were not opened.
- Sampled rows outside the eleven pairs were judged from briefs, except where originals were opened for P-2026-17 and P-2026-07.
- The card, register, briefs' state changes, CHANGELOG, implementation record and flow belong to part B. I read card passages only as needed here and did not read the CHANGELOG diff.
- I did not run the unit tests, the Repository Intelligence checks or the repository gate; they were not in this part's commands.
- The removal of passages was checked by sample and a numeric search, not line by line in all 31 files.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (calling session, hypothesis-steward).
- **Independent reviewer:** independent-reviewer role, review 1, part A.
- **Reviewer model ID and session:** `claude-sonnet-5-6`, a separate subagent session.
- **Access to the author's notes or session:** None. Apart from the task file I read nothing under `/tmp/s177h`, and nothing under `/home/user`.
- **Flow reviewed:** #236 step 4, re-labelling of HUM-3 and division of its remedy part (PR #252).
- **Materials independently checked:** items 1 to 9 above.
- **Originals opened by the reviewer:** the table in item 2.
- **Numbers recomputed:** row comparison, agreement and kappa, coherence counts, copy hashes and counts, by script.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** yes, for the pairs in items 1 to 5.
- **Full-check scope and sampled uses:** all 62 labels by script; all changed and disputed rows; the sample in item 5.
- **Review round:** 1.
- **verification_id confirmed:** not applicable.
- **Model-diversity check:** Model-diversity check unavailable.
- **Outcome:** **Confirmed** (part A only).
- **Discrepancies found:** A-N1 to A-N3, all non-material.
- **Corrections completed:** none; this review is read-only.
- **Human decision required:** none for this part to proceed; the six matters above are open questions.
- **Review date:** 2026-12-28.

Scratch files are in `/tmp/rv252-a-scratch`; the step 1 table is `/tmp/rv252-a-scratch/step1.md`.
