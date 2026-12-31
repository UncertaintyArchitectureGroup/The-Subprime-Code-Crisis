# Issue #236, eight briefs corrected: independent review 1, part A

- **Reviewer:** independent reviewer (role `independent-reviewer`), a Claude-family model, `claude-sonnet-5-6`, a subagent session.
- **Author:** `claude-opus-5-6` (change and records). Matrix rows first written by `claude-opus-5-5` and `claude-fable-5-2`.
- **Finished:** 2026-12-31 13:02:36 UTC
- **Reviewed head:** `f46eae0950fd66e38f96439531dc3adc9da3ac08` (worktree `/tmp/rv257-1`). **Base:** `7b06ab44968d813a244b45a6cdb47f2bb89c25f4` (main; it is also the merge base).
- **Outcome for part A: Corrections required** (M1 to M4).

## Start-of-work declaration

Role: `independent-reviewer`. Repository `UncertaintyArchitectureGroup/The-Subprime-Code-Crisis`, read-only, no edit, commit, push or comment.

Read in full: `AGENTS.md`, the role file, skills `independent-review` and `validator-pitfalls`, `governance/independent-review.md`, `governance/status-model.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the COD-1 pre-registration record.

Read in part: `governance/hypothesis-evaluation.md` (the sections on the two codes, coherence, strength and derived verdicts), the HUM-3 pre-registration record, `governance/templates.md` (review record), the eight registry rows, the eight briefs (changed parts in all; large parts of some), the diffs of the matrices, COD card, register rows, CHANGELOG and REFERENCES, the implementation, work and labelling records, and parts of the two earlier strength records.

Not read: the `governance/memory.md` handoff. `GLOSSARY.md` and the second part of `DOCTRINE.md` were read after my labels, which departs from the reading order.

## My two labels (step 1, as written, unchanged)

> Step 1 labels, written 2026-12-31T12:55:52Z, from the original P-2026-14 (arXiv 2607.26375v1) and the two pre-registration records and rule text only.
>
> Pair A: P-2026-14 x "COD-1 (correct accepted useful change)": Not informative, no-measure.
> Deciding passages: Fig. 4(b) p.5 and s.3.2: initial-task accuracy (share of 15 rubric rules met) per assigned task, agent about 0.95 against chatbot about 0.55. That is a later-side quantity. App. A.11 Table 5: mean lines of the final JavaScript file, agent 124.89, chatbot 83.08. s.3.2 and Fig. 3: both groups start from HTML/CSS/JS starter files, so this is the length of a final file (starter code included, one file of three, no starter length given), not a count of coding activity and not its growth; no test. Without the activity side the difference of two growths is not measured (reading 1).
> Strongest alternative: Weakens. Accuracy +73% against file length +50%, at least nine tenths, so proportional under reading 4, with the agent arm as the one with more AI use. Not chosen: the +50% is diluted by the unreported starter code; with the starter removed the growth in added lines could exceed the growth in accuracy and reverse the direction, so no baseline for the activity is given (reading 4, "where the source gives no baseline for one of the two measures ... no direction").
> Second alternative: Not informative, no-exposure (both arms use an AI assistant; the source reports no amount of use showing the agent arm has more; prompts run the other way, 5.8 against 11.6). no-measure precedes it in the code order in any case.
>
> Pair B: P-2026-14 x "HUM-3 mechanism": Not informative, no-exposure.
> Deciding passages: the mechanism entry of 2026-12-29 needs both the volume per receiver and the checking time available to that receiver, recorded before outcomes. s.3.2 and s.3.4 give only time limits on whole tasks (50 and 20 minutes); "a time limit on a whole task is not checking time". No checking time is recorded anywhere. A measure of a named neighbour exists (understanding after AI-assisted work, s.3.3, s.4.1), so no-measure does not apply.
> Strongest alternative: Consistent (neighbour, ALT and HUM-1): agent arm has longer code and lower comprehension. Not chosen: the second element of the exposure is absent, and a row lacking the exposure is no-exposure whatever its result.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `python3 tools/hypothesis_register.py check` | matches |
| `tools/claim_check.py` against text of each original | results below |
| Own scripts for the drawings (`/tmp/rv257-1-scratch/scripts/fig4.py`, `fig28.py`, `f28v.py`, `vals.py`, `vals2.py`), run with `python3 -I` | used for items 1 and 2 |

Unit tests, RI verify and the Repository Gate were not run.

`claim_check` (SHA-256 prefix is of the text file used; quotes found / not found; numbers found / not found). "Unchanged" means the miss is on a line this change does not add.

| Source | Text | Quotes | Numbers | Misses |
| --- | --- | --- | --- | --- |
| P-2026-14 | bfb687ed | 31/2 | 163/14 | quotes: "R^2" rendering, unchanged; numbers: Figure 4 reads, checked by hand (M1) |
| P-2025-11 | d612b59b | 11/1 | 17/26 | non-breaking hyphen, unchanged; chart values checked by eye, and dates |
| P-2026-03 | 91ecbdc7 | 8/0 | 28/7 | dates |
| P-2025-10 | b9582993 | 20/6 | 65/20 | blog and web quotes not in the PDF, unchanged; Figure 28 recomputed |
| P-2026-01 | 6ccde897 | 0/1 | 192/36 | a P-2024-07 quote, unchanged; no miss on a changed line |
| P-2026-10 | e8e32012 | 6/1 | 63/1 | unchanged text |
| P-2023-03 | 90c5f272 | 13/0 | 90/0 | none |
| P-2026-15 | 262aaabf | 12/0 | 91/1 | a degrees-of-freedom string |

Originals opened (SHA-256 prefix): P-2023-03 `eb6d2ca1`, P-2025-10 `b403c537`, P-2025-11 zip `4349adf8` and HTML `6cbd1ea4`, P-2026-03 `7a5fd7d2`, P-2026-10 `8ed0fe33`, P-2026-14 `774a5755`, P-2026-15 `fedfae39`, P-2026-01 `a11c3c74` (matches its brief).

## What I checked and found

### 1. The two labels

- COD-1: matrix, labeller A, labeller B and my label are all `Not informative` (`no-measure`).
- HUM-3 mechanism: all four are `Not informative` (`no-exposure`).
- There is no difference of label. There is one difference of grounds on COD-1. The labellers rest on the score not being accepted change. I also hold that the length of a final file, starter code included, is not a count of coding activity. Their reading (lines are candidate coding activity) is defensible and gives the same code.
- The coherence lines did not change and agree with the matrices.
- **No new rating:** formally right. No row is added, and no source, fit, direction or strength changes, so E6 is not triggered. HUM-3 `Weak` is unaffected.
- **COD-1 `Moderate`:** it stands and counts for nothing. It was resolved on 2026-12-20 on the extension result, with a note that the row is to be rated again after Table 7 "±" values and Figures 4 to 7 are recorded. Figure 4 is now recorded; the others are not. See N4 and matter 1.

### 2. The briefs against the originals

| Source | Checked | Result |
| --- | --- | --- |
| P-2026-14 | All seven pairs of Figure 4 read from the vector drawing (p. 5): 0.601/0.681, 0.548/0.951, 0.454/0.534, 30.15/13.04, 14.02/14.74, 0.850/0.647, 0.811/0.685; every p and d; medians; rule counts; quotation; ratios | One wrong value (M1). The rest agrees |
| P-2025-11 | Three chart images: 21.4 (n=279), 97.8 (643), 91.1 (451), 9.0 (165), 46.9 (616), 9.1 (172), 154.7 (488); error bars; correlation quotation and heading | Agrees |
| P-2026-03 | Confidence level not stated on the page; heading quotation; completion and quality row | Agrees |
| P-2025-10 | All ten Figure 28 intervals recomputed from the drawing (p. 38): 0.146 to 0.198, 0.067 to 0.129, 0.066 to 0.123, 0.059 to 0.113, 0.039 to 0.102, 0.028 to 0.083, -0.001 to 0.059 (throughput), 0.002 to 0.055, -0.017 to 0.036, -0.046 to 0.011; p. 10 quotations and their second-hand origin | Agrees |
| P-2026-01 | Per-tool rows against Table 6; GitHub Pro and Docker against Table OA-10; Section 5.2 sentence | Agrees (see N1) |
| P-2026-10 | Section 3.6.3 score definition; section 4.1 quotation | Agrees |
| P-2023-03 | Table 2 definitions; section 5.1.1 quotation | Agrees |
| P-2026-15 | Section 3.5.3 quotation; p = .953 row | Agrees |

### 3. What a correction left behind

- P-2025-10: M2.
- P-2026-14: M3; omissions N2 and N3.
- P-2026-01: N1.
- The other five: nothing found in what I read.

### 4. Front matter and top sections

- All eight front matters have `Reviewed brief`, `Verified`, 2026-12-31, the same `verification_id` and `independent_review` `Confirmed` as a proposal. All eight registry rows are `Verified` / 2026-12-31. Each top section supersedes the older state sentences and says it stands only if the review confirms. This follows the same-PR procedure.
- The work record says `Review unavailable`, as expected before a result.
- `Uses`: wrong for P-2026-14 (M4), incomplete for P-2025-10 (M2). The other six agree with what I found.
- `Added`, `Changed` and `Not changed` agree with the diff, subject to M2.

### 5. Validator and evidence state

Both pass (table above).

## Material findings

### M1. A group mean of P-2026-14 is wrong

`evidence/primary/2026-balepur-agent-comprehension.md`, line 153.

Present:
```
| (d) Comprehension accuracy, code reasoning | 0.81 | 0.68 | p=0.08, d=0.5 |
```
Replace with:
```
| (d) Comprehension accuracy, code reasoning | 0.81 | 0.69 | p=0.08, d=0.5 |
```
Evidence: the agent mean in the drawing is 0.685185, which is 111/162. Table 7's purpose (0.630) and change (0.741) means average to 0.6855.

Also: the filed labelling reports repeat 0.68 from the brief copy they were given. Do not edit them. In `governance/reviews/issue-236-2026-12-31-p-2026-14-labelling.md`, after item 4 under *Limits* (line 48), add: "5. The copies gave the agent mean of code reasoning as 0.68; the drawing gives 0.685 (0.69). The labels do not rest on it." No label changes.

### M2. The DORA brief was corrected in one place and not where the old statement is used

The change records that the 89% interval of delivery throughput includes zero. The same brief still says otherwise or omits it. File: `evidence/primary/2025-dora-ai-assisted-development.md`.

(a) Lines 210, present: "None. No numbers behind the figures were read, so nothing was recomputed." This is now false. Replace with: "None. The interval ends of Figure 28 were read from the drawing on 2026-12-31 (top section); nothing was recomputed from data."

(b) Lines 214 to 216, present: "goes with higher self-reported throughput and product performance but also higher delivery instability." Replace with: "goes with higher self-reported product performance and higher delivery instability; the report's text also gives higher throughput, whose 89% interval in Figure 28 includes zero."

(c) Lines 221 to 222, present: "The positive throughput association weakens a strong claim that AI gains do not reach delivery;" Replace with: "The throughput estimate is positive but its interval includes zero, so it weakens a strong claim that AI gains do not reach delivery only slightly;"

(d) Line 229, present: "Positive associations with throughput and product performance alongside higher instability;" Replace with: "Positive associations with throughput (89% interval includes zero) and product performance alongside higher instability;"

(e) Line 230, present: "Throughput now positive weakens strong attenuation;" Replace with: "Throughput, positive in the report's text with an 89% interval that includes zero (Figure 28), weakens strong attenuation only slightly;"

(f) Line 232, present: "The authors read the 2024→2025 throughput reversal as adaptation;" Replace with: "The authors read the 2024→2025 throughput reversal (the 2025 interval includes zero) as adaptation;"

(g) `evidence/SOURCES.md`, line 57, column *Can support*, present: "Cross-sectional survey associations of AI adoption with higher throughput and instability," Replace with: "Cross-sectional survey associations of AI adoption with higher instability and with higher throughput as the report's text states it (its 89% interval in Figure 28 includes zero),"

(h) Lines 29 to 31 (`Uses`), present: "The Code card and the table of the brief on H0-B name higher throughput as the report's text gives it; the Code card now adds what Figure 28 shows. No report, README or protocol text uses an estimate." Replace with: "The Code card, this brief's repository interpretation and its H0-A, H0-B and ALT-2 rows, the registry row and the ALT-2 row of the 2024 DORA brief name higher throughput as the report's text gives it. The Code card, this brief and the registry row now add what Figure 28 shows; the 2024 row only says what the 2025 report states. No report, README or protocol text uses an estimate."

(i) Lines 26 to 28 (`Not changed`), present: "Every association as the report's text states it, every other finding and locator, and every mark of the strength checklist." Replace with: "Every association as the report's text states it, the direction of every card row, every other finding and locator, and every mark of the strength checklist."

Where the implementation record defers these statements to a later hypothesis assessment, change that sentence to say they are qualified here. A later assessment cannot replace the correction in a source proposed as `Verified`.

### M3. A false statement about standard errors in the P-2026-14 brief

Lines 142 to 143, present: "The source gives no interval and no standard error for any of these results."

Replace with: "Figure 4 gives no interval and no standard error for any of these results; for the group difference in extension accuracy the path model of Figure 9 gives a standard error (total effect 0.038, SE 0.103)."

Evidence: Appendix A, Figure 9 gives SE and a 95% CI for that effect, and the same brief records it elsewhere.

### M4. The `Uses` statement of P-2026-14 is false

Lines 27 to 30, present: "The Code card now names the result. The other uses give comprehension, lines and the extension result, and nothing in them changes."

Replace with: "The Code card now names the result, and the entry in `REFERENCES.md` and the registry row no longer say that the means are not read. The other uses give comprehension, lines and the extension result, and nothing in them changes."

Evidence: the diff changes both, and both are listed uses that said the means were not read.

## Non-material points

- **N1. Docker.** The authors say: "Since Docker itself likely has a positive productivity effect, however, it is more appropriately interpreted as providing an upper bound on the magnitude of coefficients we may see in our headline event studies in the absence of a real effect." (Appendix E.3, p. OA-51). The brief (`2026-writing-code-vs-shipping-code.md`, line 267) says Docker is "without an AI tool" and draws a reading from it without this caveat. Fix: append to line 267 "The authors also say that Docker itself likely has a positive productivity effect (Appendix E.3), so its row is not a pure placebo." In `research/hypotheses/nodes/COD.md`, after "The authors find no attenuation in the two placebos." (line 249), add "They also say that Docker itself likely has a positive productivity effect (Appendix E.3)." Then rebuild the register.
- **N2. Judge validation.** P-2026-14 brief, after "judged by a language model: 15 rules in the initial task, 12 in the extension task." (lines 155 to 156), add: "Two authors scored the code of ten agent and ten chatbot users and agreed on 98% of rules; the model's agreement with one of them was kappa 0.96 (§3.2)."
- **N3. Starter code.** Both groups began from starter files, so 1.50 and 1.40 are ratios of final file length. Brief line 270: after "has 1.50 times as many lines" add "(the whole file, starter code included)". `COD.md` near line 310: after "about 1.5 times as many lines" add "(starter code included)", and put to the maintainer whether the length of such a file is a count of coding activity. Part B owns the card.
- **N4. Labelling record.** After the bullet on line 12 add: "The `Moderate` of the COD-1 row was resolved on 2026-12-20 on the extension result, with a note to rate the row again once Table 7 and Figures 4 to 7 are recorded. Only Figure 4 has been added."
- **N5. DORA access boundary** (line 122): "The report PDF could not be downloaded" reads against the top section, which opened it on 2026-12-31. Fix: "The report PDF could not be downloaded on 2026-11-29".
- **N6.** The `verification_id` `issue-236-2026-12-31-brief-corrections-review` is not the file name of a numbered report. Optional fix: file the confirming report under that name, or say in the work record which files it covers.

## Matters for the maintainer

1. Whether the COD-1 `Moderate` of P-2026-14 should be rated again, given the note of 2026-12-20.
2. The registry *Source* cell of P-2026-14 still says the main-outcome means are "not read". The *Can support* cell and the implementation record explain why it was left.
3. Figure 6 of P-2026-14 shows the group coefficient's interval including zero (about -0.15 to 0.92, at background 0, with an interaction), while §4.3 says agent users "still have significantly lower comprehension", which the brief quotes. This predates the change.
4. Open rule questions: what "accepted" means in an experiment; whether an editing agent is more use of AI than a chatbot; whether final file length with starter code is a count of activity.

## Limits of this review

- I am a Claude-family model. Labeller A and the reviewers of the earlier change are sessions of my model; labeller B and the author are `claude-opus-5-6`. This is not a model-diversity check.
- Before my two labels I had read the task text, which mentions a new precision mark, the rule sections, the two pre-registration records and the original.
- Values from drawings are my own reads of coordinates, not printed numbers.
- The Code card, the other texts that follow, the trace of uses, the labelling record and other records belong to part B; I report only what I met.
- I did not re-check unchanged content of the briefs as a whole. The full Faros report was not read. Unread DORA pages were not re-read.
- Originals were used as supplied; nothing was downloaded.

## Independent review record

| Field | Value |
| --- | --- |
| Primary agent or reviewer | `claude-opus-5-6` (author) |
| Independent reviewer | subagent in role `independent-reviewer` |
| Reviewer model ID and session | `claude-sonnet-5-6`; subagent, its own session ID not given to it |
| Access to author's notes | None |
| Flow reviewed | Flow D with same-PR final verification, and the relabelling (part A) |
| Materials checked | As in the declaration and items 1 to 5 |
| Originals opened | The eight listed under *Commands* |
| Numbers recomputed | Figure 4 of P-2026-14, Figure 28 of P-2025-10, table rows of P-2026-01, ratios |
| Applicable rival selection and predictions | No rival selection or prediction changes in this part |
| Full-check scope and sampled uses by location | Every added or rewritten brief statement in item 2; uses of the two rows in the matrices and COD card; `REFERENCES.md`; registry rows |
| Review round | 1 |
| `verification_id` confirmed | None |
| Model-diversity check | Unavailable |
| Outcome | Corrections required |
| Discrepancies | M1 to M4, N1 to N6 |
| Corrections completed | None (read-only) |
| Human decision required | None for M1 to M4; see *Matters for the maintainer* |
| Review date | 2026-12-31 |

## Outcome

**Corrections required**
