# Issue #236, the released data of P-2026-14 and the rule on what a brief leaves out: independent review 1, part A

- **Reviewer:** independent-reviewer role, `claude-sonnet-5-6` (a Claude-family model).
- **Author of the change and its records:** `claude-opus-5-6`. Matrix rows first written by `claude-opus-5-5` and `claude-fable-5-2`.
- **Date and finishing time:** 2026-12-31; report written 2026-12-31 16:16 UTC.
- **Reviewed head:** `ba2476311798b1a98b8a0db0c1ff02d4500bbcde`. **Base:** `e38af82b81fced4599530eaf41197fbe181a2b30`.
- **Outcome for part A:** Corrections required (4 material findings).

## Start-of-work declaration

Role: `independent-reviewer`. Issue #236, step 6; live plan #143 (not opened). Flow: a one-rule governance change and Flow D for P-2026-14 with same-PR final verification. Source IDs: P-2026-14; one sentence of P-2025-10. Part A scope: labels, strengths, brief, what is still left out, leftovers, front matter, the DORA sentence, two validators. Part B (rule, Code card, trace of uses, records) is another session's. Read-only; content synchronization assessment is the author's and is part B's. No substantive-change discussion raised by this review.

Read in full: `AGENTS.md`, role file, skill `independent-review` (and `validator-pitfalls` as the harness gave it), `governance/independent-review.md`, `governance/status-model.md`, `DOCTRINE.md`, `GLOSSARY.md`, the COD-1 pre-registration record; in `governance/hypothesis-evaluation.md` *Consistent and Not informative*, *Source strength rubric*, *Derived verdicts*; in the HUM-3 record the opening, the three parts, and *Post hoc changes* from the one-word entry to the end (not the #236 step 4 remedy entry, 3.1 to 3.7); the paper (all 39 pages as images); the brief; the five records of this change named in the task and the labelling record with its reports; the diff of `research/`, `evidence/`, the rules, CHANGELOG, memory; the two COD-1/HUM-3 matrices. Not read: playbooks beyond those listed, `evidence/README.md`, `README.md`, `REFERENCES.md` (searched only), `CONTRIBUTING.md`.

## Step 1 (written 2026-12-31 16:09:17 UTC, before opening any matrix, card, register, brief, diff, labelling or rating record; not changed afterwards)

### My labels, from the paper and the records alone

**P-2026-14 against "COD-1 (correct accepted useful change)": `Weakens` (no reason code). A close call.**
- Outcome side: share of the 15 rubric rules met in the initial task, per assigned task (§3.2 p. 3-4, Rubric A.1; Figure 1 p. 1, Figure 4(b) p. 5: about 0.95 agent, 0.55 chatbot).
- Activity side: lines of the final JavaScript file, initial task (Table 5 p. 20: 124.89 agent, 83.08 chatbot). Lines are candidate coding activity (record, reading 2).
- Exposure: the agent writes the project code, the chatbot is barred from doing so (§3.2 "AI Groups" pp. 3-4; Prompt A.1). I read the agent arm as having more of "use of an AI coding assistant or agent".
- Direction: about +73% against about +50%. The later growth is at least nine tenths of the activity growth, so it is proportional (reading 4) and against the prediction. No test of the difference in the paper (reading 3: point estimates).
- Extension task (Table 6; Figure 4(b)): both arms worked with the chatbot (§3.4 p. 5), so the arms do not differ in the exposure there; it gives no direction and does not make the row mixed.
- Strongest alternative: `Not informative` (`no-exposure`): both arms use an AI assistant, and the source's only count of use (prompts, 5.8 agent against 11.6 chatbot, §3.5) is higher in the chatbot arm. I do not choose it because the conditions as the source splits them differ in who writes the code, which is more or less of the use. A second alternative: `Not informative` (`no-measure`), because a whole-file length that includes starter code is a size and not lines authored. The paper presents it as what users wrote (App. A.11), but see the figures below: the direction depends on the count.

**P-2026-14 against "HUM-3 mechanism": `Not informative` (`no-exposure`).**
- Deciding passages: §3.2 p. 3 (a 50-minute limit for the whole task), §3.3 pp. 4-5 (comprehension measured after the task), §3.4 p. 5, Table 5 p. 20. No volume per receiver against the checking time available to that receiver is recorded before outcomes (elements 1 and 2 of 2026-12-29: a time limit on a whole task is not checking time).
- The source does measure a named neighbour (understanding after AI-assisted work without a volume measure), so `no-measure` does not apply.
- Strongest alternative: `Consistent` (`neighbour`, rivals), since agent users understood less of longer code. Not chosen: the rules give `Consistent` only where the source measures the registered exposure.

### My figures from the released data (commit 5bab733), without the brief

- Population: 59 records in `user_code.json`; the notebook's banned list holds 8 IDs, 5 of them in the file; 54 kept, 27 per arm. 15 judge verdicts per user for the initial task.
- Starter JavaScript: **36 lines** (31 non-blank), 743 characters, 181 Esprima tokens. What shows it: it is the first editor snapshot (`ai_approval.json`, mode `regular` or `AI`) for 22 of the 29 users with agent events, and two chatbot users (45, 80) submitted it unchanged; it holds only stubs.
- Task accuracy (mean): agent 0.9506, chatbot 0.5481 (median 1.000 / 0.400). JavaScript lines (mean): agent 124.89 (SEM 3.61), chatbot 83.19 (SEM 5.07); median 127 / 90. The paper's Table 5 prints 83.08 and SEM 5.27 for the chatbot.

Growth chatbot -> agent, initial task, all 54 (per cent / log points):

| count | means | medians |
| --- | --- | --- |
| requirements met | +73.4 / 0.551 | +150.0 / 0.916 |
| JS whole file, lines | +50.1 / 0.406 | +41.1 / 0.344 |
| JS lines beyond the 36 of the starter | +88.4 / 0.633 | +68.5 / 0.522 |
| JS lines added (line diff to starter) | +83.4 / 0.606 | +57.4 / 0.454 |
| JS non-blank lines | +56.1 / 0.445 | +44.9 / 0.371 |
| JS characters | +66.4 / 0.509 | +62.0 / 0.483 |
| JS characters beyond starter | +114.8 / 0.764 | +103.2 / 0.709 |
| JS lines carrying code (no comment-only, no blank) | +44.6 / 0.369 | +34.7 / 0.298 |
| the same beyond starter | +74.0 / 0.554 | +54.4 / 0.434 |
| JS tokens | +36.9 / 0.314 | +24.2 / 0.217 |
| JS tokens beyond starter | +62.4 / 0.485 | +38.4 / 0.325 |
| all three files, lines | +31.4 / 0.273 | +26.6 / 0.236 |
| all files, lines beyond starter | +93.4 / 0.660 | +73.2 / 0.549 |
| all files, lines added | +83.1 / 0.605 | +62.9 / 0.488 |
| all files, characters | +25.3 / 0.226 | +24.0 / 0.215 |

Bootstrap (users resampled within arm, 20,000 draws, seed 1, percentile 95%) of growth(requirements) minus growth(code), means, log points: whole file +0.144 (-0.046 to 0.399); lines added -0.056 (-0.244 to 0.176); beyond starter -0.083 (-0.284 to 0.160); tokens +0.236 (0.044 to 0.487); all files +0.277 (0.073 to 0.553).

Without users 45 and 80 (25 chatbot): accuracy 0.5893; requirements +61.3% (0.478); whole file +43.6% (0.362); lines added +69.8% (0.529); beyond starter +74.4% (0.556); medians: requirements +50.0%, whole file +35.1%, added +54.8%, beyond starter +56.9%.

So on the means, requirements grow by more than nine tenths of the growth of the code for the whole file and by less than nine tenths for lines added and lines beyond the starter; on the medians they grow more on most counts. Which way the comparison goes depends on the count.

## Commands and results

| Command (in `/tmp/rv258-1`, `PYTHONDONTWRITEBYTECODE=1`) | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `python3 tools/hypothesis_register.py check` | register matches |
| RI `verify` | context is fresh |
| `tools/repository_gate.py` against the base | passed (with `independent_review = "Review unavailable"`; see matters, 6) |
| `tools/claim_check.py <brief> --source p.txt` (E7) | quotes 37 found, 3 not found; numbers 249 found, 67 not found; text SHA-256 `7e8e0876cef81014a31e1b79bc1be373dcf4225fc4d140f38e2af89ea9b0ed11`, PDF SHA-256 `774a575510539b7ca3b7b3e91927eccb67fae537e86a23ea455841c3f5ae5e30` |
| `git status --porcelain` afterwards | empty |

The 3 quotes not found are exact on the page images (a superscript R² twice, a column break once). The numbers not found are figure readings, authors' notebook outputs, "±" forms or repository calculations; I recomputed them or read them on the page, except as listed under limits.

Scripts (in `/tmp/rv258-1-scratch/scripts`): `starter.py`, `growth.py` (step 1), `verify.py` (sample, times, regressions, path model, parser failures), `counts.py` (every value of the released-data table, bootstrap, Figure 8, Tables 5 and 6), `c3.py`, `rep.py`, `t.py`. All ran as `python3 -I`. Parser: `esprima` 4.0.1 sdist from PyPI, extracted, not installed. Data: clone commit `5bab733`, copied into the scratch directory; nothing from it was run.

## What I checked, by task item

### 1. Labels and strengths

**Comparison with my step 1.** HUM-3: same direction and code as the row and both labellers. COD-1: the row and both labellers give `Not informative`; my blind label was `Weakens`. In step 1 I did not address the word "accepted" in the outcome field. Having read the records, I do not put my `Weakens` against the row: the outcome asks for "correct, accepted useful change", nobody accepts anything here, no reading of the approved record counts a correctness score as accepted change, and the maintainer-approved card text keeps both that question and the exposure question open. Both stay matters for the maintainer (1 below).

**The reason code of the COD-1 row: `no-measure`.** A requirement score is correctness without acceptance, so it is neither the outcome nor a named neighbour (releases, resolved issues, merged PRs). The source then has one side only, and reading 1 of the record gives `no-measure` for such a source. The record's expected test ("an independently assessed measure of correct and accepted change") supports the strict reading. `no-measure` is also first in the order of codes. The `no-exposure` list duty therefore does not arise. Had the score counted as the outcome, the next step would be the exposure, which is the open question.

**(a) COD-1 strength: the first task, `Weak`. Confirmed.** The extension arms both worked with the chatbot, so by *The conditions compared* they do not differ in the exposure and the row cannot rest on that pair. The first task's requirement score has p and d and no interval (the lines have "±"; no interval exists for the pair), and fit is indirect (students; no acceptance). Rule 3 gives `Weak`. It is also the more cautious value.

**(b) The HUM-3 row.**
- Refit from the data (`verify.py`): 0.399 (0.095 to 0.703) is the chatbot-minus-agent difference in the combined score **at a background score of zero**, initial accuracy held constant, in a model with a group by background interaction. No participant is near zero (lowest 0.23).
- At the mean background (0.641) the difference is 0.238 (0.144 to 0.332) with initial accuracy held constant, and 0.193 (0.114 to 0.272) without it. The raw difference of means is 0.155.
- Correcting the brief was right: the old sentence was false, and both first raters said their value rested on it.
- Narrowing the location was right. A main effect in a model with an interaction is not a pooled estimate (the rules say so under *Mixed, pooled and two-part results*), so 0.399 is not uncertainty for the average difference. Neither the paper nor the notebook prints an interval for that difference. The Table 7 "±" values are per arm and per question type, unlabelled.
- **Value: `Weak`.** Randomised, no major concern, indirect fit (neighbour), p-value alone: rule 3. I choose it over the first round's `Moderate`, whose premise was wrong. See matters, 5.

### 2. The brief against the paper and the data

Reproduced: 30 and 29 records, three and two dropped; 9 and 18 users meeting every rule; two chatbot users without a reasoning score; Figure 1 means, n 13 and 27; times 32.0, 34.2, 13.0, 11.1, 80.6, six over 50 minutes; the plotted 30.2 (also read from the figure); Figure 5 notebook values; Figure 6 values, R² 0.15, 52 users, mean-background differences; Figure 8 four slopes and intervals; A.4 coefficients, p-values and n against the notebook output; Tables 5 and 6 lines, functions, volume, entropy, comment share and the samples of 26 and 24; starter file 36 lines, 22 of 29 and 20 of 27, two chatbot users (one with all three files unchanged and no rule met); the ten rows of the released-data table (one row, "the same, added or changed", comes out 42.3 and +69% with my comment stripper against 42.2 and +70%: method, not a finding); medians without the two users (+50%, +57%, means +61%, +74%) and on 53 files (+88%, +63%); bootstrap (four seeds: -32.4 to -31.2 and 51.3 to 52.4). Quotations are exact.

**Repository calculations: is it said?** Yes for all of the Released data section, the Figure 1 means, the drawn Figure 6 and mean-background values, the Figure 9 remark and the Table 5 sample ("inferred"). The times 32.0, 34.2, 13.0, 11.1 and 80.6 are called "released data", which is enough. Notebook values are attributed to the notebook. The exception is in M1.

### 3. What is still left out

M1 and M2. Reasons in the implementation record's table: "accuracy rule by rule", HTML and CSS alone as a reading of their own, and the script that does not run change no result on the outcome or neighbour (but the HTML and CSS counts are "counts tried", M2). "The paper does not report it" for the category `other` is acceptable. "No license" justifies not quoting the released sheets, not omitting a paraphrase; these are anecdotes, so I raise no finding. N5 is a small omission favourable to the other side. "Large margin": M4 and matters, 3.

### 4. What a correction left behind

M1 (the caption "strongly predicts comprehension across groups" now stands beside values that are not the figure's), M3, N1, N6. The stale "Repository integration audit" and "Independent review" sections of #146 and #153 are older history that the top section supersedes.

### 5. Front matter and top section

State, date, `verification_id` (new against the base), registry row state and date, and *Can support* agree with the diff and with same-PR final verification. "Trigger", "Rows" and "States" agree. "Added" is wrong (M2, N1), "Corrected" is wrong (M1), "Uses" is wrong (M3). The `Confirmed` value in the head is by design and stands only if the review confirms.

### 6. The DORA sentence

It is review 3's exact replacement text (N1 there). It narrows a sentence to what is true (the report has self-reported commit frequency and lines as moderators). No finding, `Current use` path or brief link changes, so the source keeps its verification; no new event is needed. The Code node's "P-2025-10 has no measure of activity" still has the old wording (N7).

### 7. Validators

See the command table. Both pass.

## Material findings

### M1. The brief reports other values as Figure 5's, and leaves out that the drawn panel does not detect what its caption says

`evidence/primary/2026-balepur-agent-comprehension.md`, lines 304-308. Present:

> - **Background (Figure 5; intervals from the authors' notebook).** Initial accuracy rises
>   with background ability with the chatbot (0.70, 95% CI 0.10 to 1.30) and not detectably
>   with the agent (−0.09, −0.68 to 0.49). Comprehension, both kinds of question together:
>   0.41 (0.10 to 0.71) and 0.56 (0.27 to 0.86). Extension accuracy: 0.85 (0.05 to 1.65) and
>   0.23 (−0.55 to 1.01).

Evidence: the middle panel of Figure 5 (p. 6) draws adjusted R² 0.17, an asterisk at the agent and none at the chatbot, whose interval crosses zero. My refit on reasoning alone: agent 0.703 (0.212 to 1.194), chatbot 0.321 (-0.238 to 0.881). The values in the brief are the notebook's combined score (R² 0.40). The look report had this (its table 3, "HUM-3: background"); the brief took it over for Figure 6 only. Figure 7 also draws reasoning alone and the brief gives none of its values, yet line 30-31 says "which score the plotted Figures 5 to 7 use" was corrected. That is false for 5 and 7.

Replacement:

> - **Background (Figure 5; intervals from the authors' notebook, and for the drawn comprehension
>   panel from the released data by the repository).** Initial accuracy rises with background
>   ability with the chatbot (0.70, 95% CI 0.10 to 1.30) and not detectably with the agent (−0.09,
>   −0.68 to 0.49). Extension accuracy: 0.85 (0.05 to 1.65) and 0.23 (−0.55 to 1.01). The
>   comprehension panel as drawn (adjusted R² 0.17) fits the reasoning questions alone (52 users):
>   background is not detected with the chatbot (0.32, −0.24 to 0.88) and is with the agent (0.70,
>   0.21 to 1.19), although the caption says that background "strongly predicts comprehension across
>   groups". The notebook uses both kinds of question together: 0.41 (0.10 to 0.71) with the chatbot
>   and 0.56 (0.27 to 0.86) with the agent. Figure 7, which predicts extension accuracy, also draws
>   the reasoning score alone: initial accuracy 0.56 (0.24 to 0.89) and comprehension 0.74 (0.36 to
>   1.12); with both kinds of question the notebook gives 0.42 (0.10 to 0.75) and 1.11 (0.47 to 1.75).

Also: implementation record line 39, replace "Yes, for Figure 6 with both estimates; for Figure 5 the notebook's values" with "Yes, with both estimates for Figures 5 to 7". The top-section sentence (lines 29-31) is then true and stays.

### M2. The brief does not record every count that was tried, against the new rule, and says that it does

Places: brief lines 412-415 and lines 24-25 ("every count of the code that was tried (*Released data*)"); `CHANGELOG.md` line 6 ("has every count that was tried"); implementation record line 33.

Present (brief 412-415):

> The report has more counts of the same kinds (whole files, all three files together, HTML
> and CSS alone, lines removed); their ratios for the JavaScript file and for the three files
> together lie on both sides of nine tenths as well. A first run of the last row took one
> user's changed HTML file for the starter and gave +62%; it was wrong and is not used.

Evidence: the rule, as approved: a calculated figure "is recorded in the brief as a derived calculation, with every count that was tried". The brief has ten; a link is not recording. The selection is not neutral. Of the whole-file JavaScript counts only "lines" is in the table; the others that were tried all have requirements growing more than the code (non-blank 1.31, characters 1.11, lines without comments 1.65, tokens 2.01), and for the three files together the whole-file ratios are 2.15 to 5.28. A reader of the brief cannot see this, and it points against our hypothesis.

Replacement: replace lines 412-415 with

> The other counts that were tried follow, word for word from that report. Its tables give growth,
> not the ratio; the growth in requirements to set against it is 73.4% (55.1 log points) for the 54
> users. A first run of the last row above took one user's changed HTML file for the starter and gave
> +62%; it was wrong and is not used.

followed by lines 111-222 of `governance/reviews/issue-236-2026-12-31-released-data-look-report.md` (Tables C0 to C4 with their captions and the closing note), unchanged. Implementation record line 33: replace "The report has more counts of the same kinds; the brief says so and links it." with "The report's Tables C0 to C4 are copied into the brief." The CHANGELOG and "Added" sentences then become true and stay. I reproduced the C1 and C2 rows that my own counts share, C3 lines, non-blank lines and characters, and the C4 rows without the two starter users; not every row (see limits).

### M3. "Uses" says the registry row spoke of the starter file; it did not

Brief lines 32-35. Present:

> - **Uses.** The COD-1 entry of this brief, the Code card and the registry row said that
>   the length of the starter file is not given, or rested on it, and are changed. The other
>   uses give comprehension, lines of the whole file and the extension result; none of these
>   numbers changed.

Evidence: `git show e38af82:evidence/SOURCES.md` has no mention of the starter file in any row. The registry change adds a new sentence to *Can support*.

Replacement:

> - **Uses.** The COD-1 entry of this brief and the Code card said that the length of the starter
>   file is not given, or rested on it, and are changed. The registry row gains a sentence on the
>   released data in *Can support*. The other uses give comprehension, lines of the whole file and
>   the extension result; none of these numbers changed.

### M4. A human decision on this source was open while the head proposes `Verified`

Implementation record line 54. Present: "**Three wordings wait for the maintainer.** ... There was no answer when this record was written, so the approved text stands." One of the three is a sentence of this brief (line 436, "by a large margin on three of four question types"; one of the three has Δ −0.093, d 0.59), two concern the card's use of this source. `AGENTS.md`: a source may be marked `Verified` only when "no unresolved correction or human decision remains".

Fix, before the record-only commit: obtain the answer. Replace "There was no answer when this record was written, so the approved text stands." with "The maintainer answered on <date, time>: <answer> (<reference>).", apply what was approved, and repeat the review of what changed. If there is no answer, set the brief and the registry row to `Needs re-verification` and `Last verified = —` (remove `verification_id`). I cannot see whether an answer has arrived since the record was written; if it has, only the record is to be updated.

## Non-material points

- **N1.** Brief line 28: "the values of Tables 5, 6 and 9(a)" → "the values of Tables 5 and 6 and of Figure 9(a)".
- **N2.** Brief lines 417-418: the direction of the difference is not said. → "**The 95% bootstrap interval** of the growth of lines beyond the 36 minus the growth of requirements met (users drawn again within each group) runs from −32 to +52 percentage points."
- **N3.** Brief line 271: "(two of 50 after a further check)" → "(two of 50 chatbot questions after a further check of 30 more)".
- **N4.** Brief lines 302-303: one of the eight values of Figure 9(a) is not the refit's (initial accuracy → extension: refit 0.47, printed 0.48). "are those of the unstandardized model (repository calculation)" → "are those of the unstandardized model (repository calculation, which gives 0.47 for the printed 0.48)".
- **N5.** Brief, after "overriding changes 0.661 (n = 15)." (line 332), add: "§5.2 adds that users who review each file \"tend to have higher BG scores\" (0.714 against 0.603, Table 2) and that \"even these users do not reach chatbot users’ mean comprehension\"."
- **N6.** Brief line 230-231: the extension time of the chatbot group in Figure 4(c) (14.0, table line 204) is drawn without the same user (13.9 with all 27; 14.02 without). After "only without one user (80.6 minutes, all rules met)." add "The plotted 14.0 of the extension task leaves out the same user (13.9 with all 27)."
- **N7.** `research/hypotheses/nodes/COD.md` line 440: "P-2025-10 has no measure of activity" → "P-2025-10 has no outcome that measures activity", then rebuild the register. Older text; optional.
- **N8.** `research/hypotheses/nodes/COD.md` line 330: "which has p-values and no interval" → "whose requirements met have a p-value and no interval or standard error" (the lines of that task do have "±" values), then rebuild the register. This paragraph is not among the approved words.

## Matters for the maintainer

1. **The two open questions** (is a requirement score accepted change; is an agent more use of AI than a chatbot). If both are answered yes, the paper's own figures give `Weakens` for this row (about +73% against +50%), which is what I labelled blind before reading any record. The sentence of the labelling record "because no calculation of ours can give this row a direction" does not settle this: that reading uses the paper's numbers.
2. **The approved card** says "It would not count in any case" and, two sentences on, that whether such a score is accepted change stays open. The first is categorical on the point that the second leaves open. The other sentences of the approved paragraph that rest on numbers are true, "characters and non-blank lines grew more still" only for the counts beyond the starter (whole file: +66% and +56%, below 73%).
3. **"By a large margin on three of four question types"** overstates the third (names and IDs, d 0.59).
4. **The first pair on whole files.** See M2: the card's account shows the starter-subtracted counts; you may want it to say that the whole-file counts other than lines point the same way as lines.
5. **E6 has no rule for a rating made void by a wrong brief.** Two raters agreed `Moderate`; the agreed value did not enter; a second pair gave `Weak`. I judge the outcome right, but the rules do not describe the step.
6. **The gate passes on this head with `Review unavailable`**, because the date and the `Current use` of the source do not change, so no automated check would stop a merge before the review.

## Limits of this review

- Same model family as the author; `claude-sonnet-5-6` also ran the look, labeller A and rater A and earlier reviews. This is not a model-diversity check.
- I read the whole brief after writing step 1, but step 1 was written knowing from the task file that the labellers agree on a direction and differ on a code of the COD-1 row, which tells that the row was not `Weakens`. My `Weakens` is nevertheless what I wrote.
- Part B's subjects were not checked: the rule text against the proposal, the Code card against the approved words, the trace of uses, the work record, RI, the approval and decision record. No GitHub comment was opened; approvals are taken from the records and not verified.
- Not recomputed: Table 7 (no per-question data), the question-check percentages against data (read on the page), C4 "all 59 records", the C1 and C2 rows for indent-ignored, multiset, non-space and diff-token counts, the "+62% first run", `tools/rating_compare.py`, the SHA-256 lists of the labelling copies.
- Whether the data were in fact opened only after #257 merged cannot be seen from the files.
- Sample of other uses: not drawn by me beyond the matrices, the brief, the registry row, the DORA sentence and, in passing, the HUM-3 card lines on P-2026-14; the trace of uses is part B's.

## Independent review record

- Primary agent or reviewer: `claude-opus-5-6` (session of #236, `hypothesis-steward`).
- Independent reviewer: this session, `independent-reviewer` role.
- Reviewer model ID and session: `claude-sonnet-5-6`; review 1, part A, 2026-12-31.
- Access to the author's notes or session: None (task file and the two originals only).
- Flow reviewed: Flow D with same-PR final verification for P-2026-14, as first use of the new rule.
- Materials independently checked: see the start-of-work declaration and items 1 to 7.
- Originals opened by the reviewer: arXiv 2607.26375v1 PDF, 39 pages; authors' repository, local clone at `5bab733`. Not opened: the DORA report (the sentence was checked against review 3).
- Numbers recomputed: scripts listed above.
- Rival selection, predictions and diagnostic conclusions: the rows are `Not informative`; no rival is used to block; no verdict changes.
- Full-check scope and sampled uses: the two matrix rows, the COD-1 strength, the changed brief text, the registry row, the CHANGELOG entry as it concerns the brief, the DORA sentence.
- Review round: 1.
- verification_id confirmed by this review: none (not confirmed).
- Model-diversity check: Model-diversity check unavailable for this change.
- Outcome: Corrections required.
- Discrepancies found: M1 to M4 (material), N1 to N8 (non-material).
- Corrections completed: none (read-only).
- Human decision required: M4; matters 1 to 4.
- Review date: 2026-12-31.

## Outcome

**Corrections required.**
