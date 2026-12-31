# Issue #236, eight briefs corrected: independent review 1, part B

- **Reviewer:** independent-reviewer role, `claude-sonnet-5-6` (a Claude-family model).
- **Authors:** the change and its records `claude-opus-5-6`; the matrix rows first `claude-opus-5-5` and `claude-fable-5-2`.
- **Date and finishing time (UTC):** 2026-12-31 13:01 UTC
- **Reviewed head:** `f46eae0950fd66e38f96439531dc3adc9da3ac08`. **Base:** `7b06ab44968d813a244b45a6cdb47f2bb89c25f4`. Worktree `/tmp/rv257-2` (read-only, clean before and after).
- **Outcome for part B:** Corrections required (M1 to M5). I found no label, strength or verdict in part B's scope that must change in this change.

## Start-of-work declaration

Role: independent-reviewer. Flow under review: D with same-PR final verification (#236, step 6). Read-only.

- Read in full: `AGENTS.md`, the role file, the skills `independent-review` and `validator-pitfalls`, `governance/independent-review.md`, `governance/status-model.md`, the named sections of `governance/hypothesis-evaluation.md`, the COD-1 pre-registration record, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `governance/integration-audit.md`.
- Read for the change: the diff, the labelling record with its reports, passages and copies files, the implementation record, the work record, the CHANGELOG and memory entries.
- Read in part only: `evidence/SOURCES.md`, the eight briefs (their diffs and the passages named here), and the files that cite the sources (by search). This is less than the role file's minimum; part A reads the briefs against the originals.

## Commands and results

| Command (at the head, `PYTHONDONTWRITEBYTECODE=1`) | Result |
|---|---|
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches |
| RI `verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `tools/repository_gate.py --base 7b06ab44...` | one failure, the expected one: the eight `Verified` transitions need `independent_review = "Confirmed"` |
| `PYTHONPATH=. tools/evidence_transition_gate.py` | passed |
| `tools/labelling_copies.py` on a `git archive` of `f13de58` | 3 files, 14 places removed, 0 labels unaccounted; the brief and both records match the filed SHA-256, as do the other files except `evidence/SOURCES.md` (the filed copy is an extract) |
| `tools/rating_compare.py --direction` on the two label tables | 2 of 2, kappa undefined |
| Own ratio script | first task 73.5% / 50.3% = 1.46; extension 17.6% / 39.8% = 0.44 |
| `tools/claim_check.py`, `pdftotext -raw` copies | P-2026-14: quotes 31 found, 2 not; numbers 163 / 14 (the unfound ones I saw are figure readings); SHA-256 `bfb687ed...`. P-2025-10: quotes 20 / 6 (posts, pages and line breaks, not all traced); numbers 65 / 20 (Figure 28 readings); SHA-256 `b9582993...`. P-2026-01: quotes 0 / 1; numbers 192 / 36 (not all traced); SHA-256 `6ccde897...` |

Originals used: NBER w35275 (SHA-256 `a11c3c74...`, equal to the brief's): Table OA-10, sections 6.1 and E.3. DORA 2025: p. 38, rendered, and Figure 28 computed from the vector lines (throughput -0.0014 to 0.0586). Balepur v1: sections 3 to 5, Figure 4 (rendered; circle positions), Tables 2, 5, 6, 7. Bergh v1: section 3.5.3. METR page: the interval sentences and the two new statements.

## What was checked, by item

1. **Code card.** Every number in the three additions agrees with the originals: Docker 13.6 (1.2), -5.3 (2.6), 6.6 (1.4), lines down; GitHub Pro 23.4 (7.9), 12.1 (22.1); the authors find no attenuation; the DORA interval; 0.95 / 0.55, 0.53 / 0.45, p = 0.45, about 1.5 and 1.4 times the lines. No banned word, citing-rule or E8 defect. Older dated paragraphs that give the old state have pointers. The P-2026-14 paragraph has two defects (M1, M2).
2. **Following texts.** The HUM-3 cell agrees with section 3.5.3. C5 is right (no level on the page). `REFERENCES.md` is right. `review_rounds = 3` agrees with review 3's note. Registry `Source` cell: keeping it is handled acceptably. The gate treats any change of that cell as a changed identity (`old.source != new.source`), the P-2026-04 precedent did the same, and the row itself says the words are older (see matters).
3. **Every use.** I repeated the search by ID, name and title. "No file under `protocols/` names one of the eight sources" holds. I found no wrong "Keep" and no text that the corrected briefs make plainly false. Gaps: M4, N6, N7. Sample chosen by me: `README.md` lines 109, 135, 161; Chapter 1 lines 314, 400, 453; Chapter 3 line 15; Chapter 2 line 125; HUM-3 card lines 268 to 275. No defect in the sample.
4. **Labelling record.** Ratios, hashes, counts, the first labelling's split reason, labeller B's request to look again, and the limits (including that labeller B's model wrote the COD-1 record, the HUM-3 list and the brief text) are right. Both filed reports have their nine sections. No new E6 rating is required: no row's source, fit, direction or strength changes. Defects: M1 (a method point dropped), M2, M3.
5. **Implementation record, work record, CHANGELOG, memory.** The table of changes agrees with the diffs, and the difference column agrees with reviews 4 to 6 as far as I compared them. Defects: M2, M3, M4, M5, N3, N4. Of the two superseded sentences, the DORA one is right; the COD-1 one is half right (M3).
6. **Flow.** One new work record, surfaces declared, one issue (#236), protocol outcome recorded, head on the base, front matter as same-PR verification needs. No approval is claimed. See M5 and the matters.
7. Commands: above.

## Material findings

### M1. The result of P-2026-14 compares accuracy with the lines of a whole file that includes starter code, and the third open reading is dropped

**Evidence.** Section 3: users write code "with HTML/CSS/JS starter files". Tables 5 and 6 count the lines of the JavaScript file, and the starter length is not given. The starter holds code (the abstention rule in the appendix names a starter `renderBoard()`). With means 0.951 / 0.548 and 124.89 / 83.08, a starter file of more than about 32 lines would put accuracy growth below nine tenths of the growth in added lines (script: 30 lines gives 0.93, 32 gives 0.90, 40 gives 0.76). The card says this for the extension task only ("those of the first task included"). Labeller A raised it (reports file, section 7: a whole-file count that includes starting code); the labelling record's method list leaves it out.

**Fix.**
- `research/hypotheses/nodes/COD.md` lines 309 to 310. Present: "and the JavaScript file had about 1.5 / times as many lines, so accuracy grew more than the lines." Replacement: "and the whole JavaScript file, starter code included, had about 1.5 times as many lines, so accuracy grew more than the lines of the file."
- Same file, lines 316 to 319. Present: "The first result would count against COD-1 on two other readings together: that such a score measures correct, accepted change, and that an editing agent is more use of AI than a chatbot. The approved record says neither, and both questions go to the maintainer with the next proposal of rule changes." Replacement: "The first result would count against COD-1 on three other readings together: that such a score measures correct, accepted change, that an editing agent is more use of AI than a chatbot, and that the lines of a whole file, starter code included, measure the coding activity. Users started from starter files (§3) whose length the source does not give; with more than about 32 starter lines in the JavaScript file, the accuracy would have grown by less than nine tenths of the growth in added lines, and the comparison would point the other way. The approved record settles none of the three, and they go to the maintainer with the next proposal of rule changes." Rebuild the register and RI.
- `governance/reviews/issue-236-2026-12-31-p-2026-14-labelling.md`, after line 58 add: "6. A line count of a whole file that includes starter or earlier code: the record does not say whether it is activity over the change of condition (labeller A). The source gives no length of the starter files." At line 30 to 33, say "three readings" where the text says two, and add the third.
- `governance/reviews/issue-236-2026-12-31-brief-corrections-implementation.md` line 78: replace "says on which two readings it would count" with "says on which three readings it would count".
- `evidence/primary/2026-balepur-agent-comprehension.md`, in the COD-1 row (line 270) replace "and the JavaScript file has 1.50 times as many lines" with "and the whole JavaScript file, starter code included (§3; its length is not given), has 1.50 times as many lines".

### M2. "No person accepted or rejected the code" is false as written

**Evidence.** Figure 3 and section 3.2: the agent proposes edits "as diffs on users' code they can accept/reject". Table 2 reports users by how they accepted them, and the same brief cites "file-by-file acceptance of agent edits". Authors A and B also scored twenty submissions by the rubric (98% agreement between them; κ = 0.96 between the model and author A). What the source lacks is a decision by a reviewer or recipient to accept the finished work. The reason `no-measure` still stands on that.

**Fix.**
- `research/hypotheses/nodes/COD.md` lines 314 to 315. Present: "a language model scored the code against a list of requirements and no person accepted or rejected it". Replacement: "a language model scored the code against a list of requirements (close to one author's scoring on twenty submissions, κ = 0.96), and no reviewer or recipient decided whether to accept the finished work (users of the agent accepted or rejected its edits to their own code)". Rebuild the register.
- Brief lines 156 to 157. Present: "No person accepts or rejects the code." Replacement: "No reviewer or recipient decides whether to accept the submitted work. Users of the agent accept or reject its edits to their own code (§3.2, Figure 3), and two authors scored twenty submissions by the same rubric (κ = 0.96 between the model and one of them, §3.2)."
- Brief line 270. Present: "no person accepts or rejects the code". Replacement: "no reviewer or recipient decides whether to accept the submitted work".
- `CHANGELOG.md` line 6. Present: "and no person accepted the change". Replacement: "and no reviewer decided whether to accept the result".
- Labelling record line 32. Present: "and no person accepted or rejected it". Replacement: "and no reviewer or recipient decided whether to accept the finished work".
- `governance/memory.md` line 40. Present: "does a scored, unaccepted result of an assigned task count". Replacement: "does a scored result of an assigned task, with no decision of a reviewer to accept it, count".
- Record that the labellers read the old sentence (labelling record, limit 1): "Both labellers had the brief's sentence 'No person accepts or rejects the code', which was corrected after review."

### M3. "Its strength has not been rated" is false, and what follows from the first question is left out

**Evidence.** `issue-208-2026-12-20-c1-strength-rating.md`: rater C rated P-2026-14 for COD-1 `Weak` on the initial-task reading (lines 50 and 412), and so did the first rater A session (lines 82 and 104). The rating there took the fit as a neighbour. If the maintainer decides the score is the outcome itself, the fit is direct; the design is randomised with no major concern, so rubric rule 2 gives `Moderate`. A `Moderate` `Weakens` row is material (E1), and the verdict of the first part would have to be derived again. The new records replace the older warning of that with a statement that the `Moderate` belongs to another result.

**Fix.**
- Implementation record line 81. Present: "The accuracy of the first task has a p and a d and no interval, and its strength has not been rated." Replacement: "The accuracy of the first task has a p and a d and no interval; on that reading, with the fit taken as a neighbour, the row was rated `Weak` in #208 ([rating record](issue-208-2026-12-20-c1-strength-rating.md)). If the score were decided to be the outcome itself, the fit would be direct and rule 2 of the rubric would give `Moderate`: the row would then be material against the first part, and its verdict would have to be derived again." Add the last sentence also to the first bullet of that section (line 78).
- Labelling record line 35. Present: "The strength of such a row was not rated. The part is `Open`, and only a `Moderate` or `Strong` row against it is material (E1)." Replacement: "No strength was rated in this change. In #208 the first-task reading, with the fit taken as a neighbour, was rated `Weak`. If the score is decided to be the outcome itself, the fit is direct and rule 2 of the rubric gives `Moderate`. Only a `Moderate` or `Strong` row against the part is material (E1), so the verdict of the first part, `Open` today, would then have to be derived again."

### M4. The integration audit record is incomplete and miscounts what is left

**Evidence.** `integration-audit.md` step 4 asks for each material use: claim, location, **exact source result, relationship**, action. The trace (implementation record lines 47 to 66) has "What in the brief changed" and no relationship column; the COD-1 record of the same day has both. Line 80 says "Two statements" in the DORA brief still use the association; four places do (lines 215, 229 H0-A, 230 H0-B and 232 ALT-2).

**Fix.**
- Line 80. Present: "Two statements in that brief still use the association as the report's text gives it: its row for H0-B and its repository interpretation." Replacement: "Four places in that brief still use the association as the report's text gives it: its rows for H0-A, H0-B and ALT-2 and its repository interpretation."
- After the trace table (line 66) add:

| ID | Source result and locator | Relationship |
|---|---|---|
| F-1 | Faros page, three charts and company-level section | Direct |
| F-2 | Faros page | Direct (public statement) |
| M-1 | METR, opening results: -18% (-38% to +9%), -4% (-15% to +9%) | Direct |
| M-2 | METR: present magnitude unreliably estimated | Direct |
| D-1 | DORA Figure 28, p. 38: throughput about -0.001 to 0.059 | Direct |
| D-2 | DORA pp. 38 and 42: throughput higher | Direct |
| D-3 | DORA Figure 28 and capability posts | Direct; matrix rows are repository judgments |
| N-1 | NBER Table 6 and Table OA-10 | Synthesis (repository reading) |
| N-2 | NBER Table 6, pooled estimates | Direct |
| N-3 | NBER Table 6, marketplace series, calibration | Direct and synthesis |
| N-4 | NBER authorship, comparison | Direct |
| G-1 | Gardella §3.6.3, Tables 1 and 2 | Direct |
| K-1 | Kazemitabaar Table 2, §5 | Direct |
| B-1, B-2 | Bergh §3.5.3, Table 4 | Direct |
| P-1 | Balepur Figure 4(b) | Direct |
| P-2 | Balepur Figures 4 and 9, Tables 5 to 7 | Direct; "1.5 times" is derived |
| P-3 | Balepur Figure 4 | Direct |

### M5. The record states a rule that the repository does not have

**Evidence.** Implementation record line 11: "Flow D corrections of briefs with an unchanged source need an independent review and no decision of the maintainer." The flow table in `AGENTS.md` gives Flow D "Human discussion potentially required? Yes", and the approval gate covers evidence interpretation and the visibility of contradictory evidence. This change adds to the card a contrary result and a repository reading of a placebo.

**Fix.** Present: the sentence above. Replacement: "No approval of its own was asked. The author treats these corrections as work inside the approved step 6 of #236; they change no rule, verdict, label or strength. Telling the maintainer is not an approval, and the new text of the Code card and of the briefs is for the maintainer to accept or reject at merge." In the work record's `human_decision`, add: "Telling is not an approval."

## Non-material points

- **N1.** `nodes/COD.md` line 245 to 246: after "which is not an AI tool" add "(the authors expect it to help productivity and read it as an upper bound, Appendix E.3)". The paragraph also does not say why the sentence is there; before "For the other" or at its end add "So such a gap can appear without AI."
- **N2.** `nodes/COD.md` line 249 and the placebo paragraph of the P-2026-01 brief: "Table OA10" to "Table OA-10", as the paper prints it.
- **N3.** `CHANGELOG.md` entry, for a reader without the codes: "grew more with an AI agent than the number of lines" to "grew more, with an AI agent compared with a chatbot, than the number of lines"; "The two open questions" to "Two questions, whether such a score counts as accepted change and whether an agent is more AI use than a chatbot," (three with M1); "the interval of the higher throughput includes zero" to "the uncertainty range of the higher delivery throughput includes zero, that is, no difference".
- **N4.** Work record `changelog.reason`: "names two results that it did not have" to "gains a placebo row, an interval and a result that it did not have".
- **N5.** `CHANGELOG.md` and the implementation record say the card names the Docker row "as a further reason"; the card does not use those words. The sentence added under N1 closes this.
- **N6.** DORA brief, "Uses" (lines 29 to 30): name also its own H0-A and ALT-2 rows, the P-2024-02 brief (sign reversed) and the registry's "higher throughput". Trace row D-2: add the registry row of P-2025-10 (Keep: it gives the report's association).
- **N7.** Trace row B-2 leaves out the mention of P-2026-15 in the D-2026-16 brief (a conflict-of-interest item). Add it, Keep.

## Matters for the maintainer

1. The two questions on P-2026-14 can move a verdict (M3). Decide them knowing that a "yes" to both would make the row material unless its strength is rated `Weak` again.
2. Under those two readings the extension pair (0.44, accuracy difference not detected, both groups on the chatbot) points the predicted way. The labellers held that it would not set the first task aside; the approved record does not say whether the two would be `Weakens` or `mixed-results`.
3. The registry's `Source` cell of P-2026-14 now says something that is no longer so, with the correction in `Can support`. The transition gate cannot tell a descriptive note in that cell from a changed source.
4. The new card text and brief readings have no approval of their own (M5).

## Limits of this review

- Claude-family model, like the authors, both labellers and earlier reviewers; other sessions of my model were labeller A and reviewers of the earlier change. This is not a model-diversity check.
- Not checked: the two label reports and the task text against the session files (I was not to read them); the project thread message of 12:37 UTC; the GitHub issue.
- Not opened: the Faros page and charts, the Gardella and Kazemitabaar originals beyond conversion to text, the METR page beyond the passages named. Part A covers the briefs.
- The statement that the P-2026-07 brief leaves out recall results of its Table 2 is not confirmed (no original).
- The starter file's length is unknown; M1 rests on its presence, not on a measured length.
- The harness loaded two skills and the project instructions from `/home/user`; I opened no file there. A directory listing showed me the names of two files in the output directory; I did not read them.
- E7 was run for three originals only.

## Independent review record

- Primary agent or reviewer: `claude-opus-5-6` (hypothesis-steward session of #236)
- Independent reviewer: independent-reviewer role, part B
- Reviewer model ID and session: `claude-sonnet-5-6`, separate session; session identifier not available to me
- Access to the author's notes or session: None
- Flow reviewed: D with same-PR final verification
- Materials independently checked: see "What was checked"
- Originals opened by the reviewer: NBER WP35275 September 2026 (pinned SHA-256), DORA 2025 v. 2025.2, Balepur arXiv v1, Bergh arXiv v1, METR 24 February 2026 page, all from the supplied copies; P-2025-11, P-2026-10 and P-2023-03 not checked in this part
- Numbers recomputed: ratios by script; Figure 28 from vector lines; Figure 4 from circle positions
- Applicable rival selection, predictions/results and diagnostic conclusions checked: ALT-3 and ALT-5 wording in the added card text; no new rival comparison in the change
- Full-check scope and sampled uses: the added card text, the changed following texts, the records; sample as listed under item 3
- Review round: 1
- verification_id confirmed by this review: none (`issue-236-2026-12-31-brief-corrections-review` is not confirmed by this part)
- Model-diversity check for the cluster: Model-diversity check unavailable
- Outcome: Corrections required
- Discrepancies found: M1 to M5, N1 to N7
- Corrections completed: none
- Human decision required: none to apply the fixes; see matters for the maintainer
- Review date: 2026-12-31

## Outcome

**Corrections required.**
