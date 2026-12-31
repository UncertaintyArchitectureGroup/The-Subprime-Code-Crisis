# Issue #236, the released data of P-2026-14 and the rule on what a brief leaves out: independent review 2

- **Reviewer:** independent-reviewer role, `claude-sonnet-5-6`, a Claude-family model, clean session without the author's notes.
- **Author of the change and its records:** `claude-opus-5-6`. Matrix rows first written by `claude-opus-5-5` and `claude-fable-5-2`.
- **Finished:** 2026-12-31 19:05 UTC.
- **Reviewed head:** `c51f5685cb8eba74087b636808277459d1c222d3`. **Base:** `e38af82b81fced4599530eaf41197fbe181a2b30`. Corrections read: `ba24763..c51f568`.
- **Outcome:** Confirmed. No material finding. `verification_id` confirmed: `issue-236-2026-12-31-released-data-review`, for this head only.

## Start-of-work declaration

Role: `independent-reviewer`. Active issue #236, step 6; live plan #143 (not opened). Scope approval: comments 8258430642 and 8262863881 on #236. Flow: governance change of one rule, and Flow D with same-PR final verification for P-2026-14. Source IDs: P-2026-14; one sentence of P-2025-10. Evidence review: not reopened; integration audit: yes, on the corrections. Content synchronization assessment: checked on the corrections. Read-only, so no substantive-change discussion is opened.

Read in full: `AGENTS.md`; the role file; the skills `independent-review` and `validator-pitfalls`; `governance/independent-review.md`, `status-model.md`, `integration-audit.md`; `DOCTRINE.md`; `GLOSSARY.md`; `evidence/README.md`; in `hypothesis-evaluation.md` *Consistent and Not informative* with its items, *What a brief leaves out*, *Source strength rubric* and *Derived verdicts*; the COD-1 pre-registration record; both reports of review 1; the implementation, labelling and rating records; the four labelling reports and both task texts; the four comments.
Read in part: the brief (the top sections, lines 134-445 and 575-742, and the tables under *All counts tried* by script against the look report); the look report (section 3 and its tables); the registry (the P-2026-14 row and its diff); `governance/templates.md` (the two record shapes); the Code node (the changed parts); the paper (pages 5-8 as images; other places as text).

## Commands and results

| Command (in `/tmp/rv258-3`, `PYTHONDONTWRITEBYTECODE=1`) | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches |
| RI `verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `tools/repository_gate.py ... --base e38af82 --head HEAD` | passed |
| `tools/claim_check.py <brief> --source q.txt` (E7; `pdftotext` without `-layout`) | quotes 40 found, 3 not found; numbers 257 found, 85 not found; text SHA-256 `7e8e0876cef81014a31e1b79bc1be373dcf4225fc4d140f38e2af89ea9b0ed11`; PDF SHA-256 `774a575510539b7ca3b7b3e91927eccb67fae537e86a23ea455841c3f5ae5e30` |
| `tools/labelling_copies.py` over an export of `23fba20` with the second list | tool and list hashes as filed; the three copies (brief, two records) have the filed SHA-256 |
| `git status --porcelain` afterwards | empty |

Of the 3 quotes not found, I saw two on the page images (Figure 5 and Figure 6 captions); the third (Appendix A.9.2) rests on review 1. The numbers not found are figure readings, notebook outputs and repository calculations; those the corrections add are recomputed below.

Own scripts in `/tmp/rv258-3-scratch/scripts`, run with `python3 -I`: `calc.py` (starter file, counts, samples, tokens, volume, ratios, bootstrap, rule by rule), `c3.py` (`index.html`), `ols.py` (the regressions of Figures 5, 6 and 7), `times.py`, `words.py` (card against the approved text), `tables.py` (copied tables against the look report). Data: copies of the clone at `5bab733`; nothing from it was run. `esprima` 4.0.1 from PyPI. Originals: arXiv 2607.26375v1 (PDF) and the released data.

## What I checked

### 1. Each point of review 1

All of A M1-M4, N1-N8 and B M1-M9, N1-N8 are settled or are disclosed as not changed (B N4, B N6). Checked at the places named and by search for the same defect:

- A M1: Figures 5 and 7 as drawn are recorded; the top-section sentence is now true.
- A M2, B M1: Tables C0-C4, the accuracy table and the method paragraph are in the brief, identical to the look report. The rule-by-rule result is added. The CHANGELOG sentence now holds.
- A M3, B M7: the reviewer's words.
- A M4, B M9: the decisions are in comments 8259396828 and 8262863881 and in the files; see limit 1.
- B M2: the second labelling was made after the brief was completed. B M3, M4, M5, M6, M8: the reviewers' words or the described change.
- A N1-N6 and A N7 with B N2, A N8 with B N1, B N3, N5, N7, N8: done. The stated differences in the implementation record's table are right. See N5 for a wording in B N3 and N6 for one change in `governance/memory.md` that the table does not name.

### 2. The corrected and added sentences of the brief

All that I checked are true.

- **Figures 5, 6, 7** (my own least squares): reasoning alone, 52 users: background 0.321 (-0.238, 0.880) with the chatbot, 0.703 (0.212, 1.194) with the agent, adjusted R² 0.169; Figure 7: 0.563 (0.238, 0.888) and 0.737 (0.357, 1.117). Combined: 0.406, 0.562; extension 0.423, 1.107. Initial and extension accuracy on background as printed. Page 6 of the PDF shows the panels and captions as the brief says. The brief says which of these are repository calculations.
- **Chatbot time:** 32.02 / 34.23; 13.04 / 11.12; six over 50 minutes; extension 13.89 with all 27 and 14.02 without the user of 80.6 minutes.
- **Question check:** 20 chatbot questions plus 30 more, two of 50 (Appendix A.9.1).
- **§5.2 quotations and the category `other`** (0.767, n = 5): as in the paper (page 7) and the notebook.
- **Tables of counts.** Calculated on my own: the whole ten-count table (all cells agree; one row, "the same, added or changed", comes out 42.4 and +69% with my comment stripper against 42.2 and +70%, a difference of method); the accuracy table (all four samples); in C1, C2, C4 (52 and 59) and C3 (both files) the rows for lines, non-blank, non-blank non-comment, characters, non-space characters, added, added and removed, code lines added, indent-ignored added and lines not found in the starter. Not calculated: the "added+removed" rows for code lines and indent-ignored lines, the rows of "diff tokens" and the look's own tokenizer (I used `esprima`), and C0 except its volume and token rows.
- **"On every count of whole files the requirements grew more than the code"** among the 54, by means and medians: true on every count I formed, `esprima` tokens and Halstead volume included.
- **Starter file:** 36 lines, the first state for 22 of 29 (20 of 27); users 45 and 80 submitted it; user 80 met no rule and left all three files unchanged.
- **Rule by rule:** agent at least as high on all 15; 0.81-1.00 against 0.33-0.81.
- **Each repository calculation** in the corrections is marked as one.
- **Front matter and top section** agree with the registry row, the work record and the status model; the `Confirmed` value in the head is by design.

### 3. The Code card

`words.py`: the paragraph equals the proposal's text with the four wordings of comment 8259396828 applied, plus exactly two insertions (the sentence on counts without comments; the words on the medians), which match the descriptions of the 16:23 decision, and the link. The built register equals the node. Cohen's d is in the brief.

Numbers: other counts of the whole file all grew less than the requirements (54 users and 53); characters and non-blank lines beyond the starter +115% and +100% against +73%; code lines beyond the starter +74%, tokens +62.4%; medians without the two users +50% against +57%. "If both were answered yes": the paper's figures give about +73% against +50%, at least nine tenths, so against COD-1: true. No other sentence of the card, brief, registry row or records contradicts these.

The second paragraph is true against the rating record and states facts only.

### 4. The second labelling

Two models, neither an author of the rows; script-made copies that I reproduced; reports complete with their model IDs and reading lists; both task texts filed and quoting the records rather than rewording them. The record's statements match the four reports (directions, codes, near alternative `Weakens` in all four, the ratios 1.46 and 0.44, what each session could see). Only *Repository interpretation* of the brief changed after it (`git diff 23fba20 c51f568`). The rule text is the same at `a80f93b` and `23fba20`. The matrices carry `Not informative` (`no-measure`) / `Weak` and `Not informative` (`no-exposure`) / `Weak`, which is what the rules give from the brief as it is now.

**The two codes of the COD-1 row, after the second labelling: `no-measure` stands.** The new argument of labeller A (an assigned task has no other acceptance step) does not change it: the record asks for "correct, accepted useful change" and names an independently assessed measure of "correct and accepted change"; a rubric share with no decision to accept is neither that nor a named neighbour; `no-measure` is first in the order. The question whether such a score is accepted change stays open for the maintainer.

The strength needed no new rating: the added material gives no interval that the source reports for a result a row relies on. Page 21 of the paper gives standard errors for the path model's effects on extension accuracy, not for the group difference in initial accuracy.

### 5. What the corrections touched

No contradiction found between the corrected sentences and the brief, card, records, CHANGELOG, `governance/memory.md` or work record. The trace of uses holds: the search over the tree finds no file outside its rows (history and generated files aside). No approval is claimed that the comments do not show. The deviations from the proposal (the strength, the second card paragraph, the double rating and labelling) are disclosed.

### 6. Validators

See the command table.

## Material findings

None.

## Non-material points

None of these needs to be fixed for this head. A change to any file other than the record-only kind would need a repeat review.

- **N1.** Brief line 459, `### Counts of the code`, ranks above `#### All counts tried` (line 444), so Tables C0-C4 fall outside that heading. Fix: `##### Counts of the code`.
- **N2.** Brief line 26, "Figures 5 and 8 with intervals" leaves out Figure 7, also added. Fix: "Figures 5, 7 and 8 with intervals".
- **N3.** Brief lines 394-396, "twice and separately": the rows for tokens and Halstead volume (263, 427; 1,827, 2,960) use the paper's parser over 54 users, which the look report does not have (it has 53 users, or its own tokenizer). The values are right (mine agree). Fix: after "which has the full tables and the method." add "The rows for tokens and Halstead volume use the paper's parser over 54 users; the report has these two counts over 53 users and, for tokens, with its own tokenizer over 54."
- **N4.** Labelling record line 33: the list of what the first copies lacked leaves out the sentence of §5.2 and the category `other`, both on comprehension. Fix: after "the result rule by rule," add "the sentence of §5.2 on review, the notebook's category `other`,". The rows were labelled again, so nothing else follows.
- **N5.** `CHANGELOG.md` line 7: the words for HUM-3 are a paraphrase, not the card's. Fix: "HUM-3 (a person can take in and verify output that someone else, or an AI tool, produced only at a limited rate)".
- **N6.** `governance/memory.md` line 20: the corrections removed "and the original of P-2026-16 is missing", which review 1 did not ask for and the implementation record does not mention. If it is still missing, restore: "P-2026-14 is done, and the original of P-2026-16 is missing."
- **N7.** Implementation record line 29, "For the next looks the copies leave such statements out, and the task asks for `AGENTS.md` in full" speaks of looks not yet made. Fix: "will leave such statements out, and the task will ask".
- **N8.** The exact words of the three edits approved at 16:23 UTC are in no comment on #236 that I was given; the comments describe them. Fix, without changing the head: add a comment on #236 that quotes the two card sentences and the brief's parenthesis with Cohen's d as they stand at `c51f568`.

## Matters for the maintainer

1. **"By every other count of the whole file too"** (approved words) holds for the 54 students of the card and for the paper's 53, by means and medians. It does not hold for every sample: without the two users who submitted the starter file, the median of whole-file characters grew by 57.8% against 50.0% for requirements; with all 59 records, characters grew more than requirements by means and medians, and non-blank lines by medians. The sentence also stands before the words "(repository calculation)" that mark what follows it.
2. The two open questions remain: is a rubric score accepted change, and is an agent more use of AI than a chatbot.
3. As review 1 said, no mechanical check stops a merge of this head before the record-only commit: the gate passes with `Corrections required` in the work record, because the date and `Current use` of the source do not change.
4. For the next change of the HUM-3 card (disclosed, not of this change): its note that §5.3 of this paper is still to be read is out of date.

## Limits of this review

1. I could not see the decision cards. The approvals rest on comments posted under the maintainer's account with a Claude Code footer. For the three edits of 16:23 UTC I confirmed that the files differ from the approved proposal only as the comments describe, and that the sentences are true, but not that they are word for word what was shown.
2. Same model family as the author. The look, labeller A and rater A and review 1 were sessions of my model; labeller B and rater B of the author's. I decided by the paper, the data and the rule text, but shared blind spots remain.
3. For the parts that the corrections did not touch (the rule text, the other findings in the brief, the first-round strengths, the trace of each use, the DORA sentence), the outcome rests on review 1.
4. I did not compare the labelling reports with session files, or the filed reports of review 1 with what the reviewers returned.
5. Table cells not calculated are named under item 2. Table 7 cannot be checked from the release.
6. No sample of further uses was drawn: review 1 read every use.

## Independent review record

- Primary agent or reviewer: `claude-opus-5-6`, session of #236 (`hypothesis-steward`).
- Independent reviewer: this session, `independent-reviewer` role.
- Reviewer model ID and session: `claude-sonnet-5-6`; review 2, 2026-12-31.
- Access to the author's notes or session: None (the task file and the two originals).
- Flow reviewed: governance change of one rule; Flow D with same-PR final verification, P-2026-14.
- Materials independently checked: as under *What I checked*.
- Originals opened by the reviewer: arXiv 2607.26375v1 (PDF); the authors' repository, local clone at `5bab733`. Not opened: the DORA report.
- Numbers recomputed: by the scripts named above.
- Applicable rival selection, predictions/results and diagnostic conclusions checked: both rows are `Not informative`; no rival blocks and no verdict changes.
- Full-check scope and sampled uses: the corrections of the brief, the card, the two matrix rows, the labelling, the records; no further sample.
- Review round: 2.
- verification_id confirmed by this review: `issue-236-2026-12-31-released-data-review`.
- Model-diversity check: Model-diversity check unavailable.
- Outcome: Confirmed
- Discrepancies found: none material; N1-N8.
- Corrections completed: none (read-only).
- Human decision required: none for the verification; matters 1 and 2 are open for later.
- Review date: 2026-12-31.

## Outcome

**Confirmed**, for head `c51f5685cb8eba74087b636808277459d1c222d3` and `verification_id` `issue-236-2026-12-31-released-data-review`. It stands only if the one commit added afterwards is the record-only commit of the status model (the review record, the work record's `independent_review` value and regenerated Repository Intelligence) and the merge is a merge commit.
