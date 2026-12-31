# Issue #236, the released data of P-2026-14 and the rule on what a brief leaves out: independent review 1, part B

## Reviewer, author, state

- Reviewer: role `independent-reviewer`, model `claude-sonnet-5-6` (a Claude-family model), a clean session without the author's notes.
- Author of the change and its records: `claude-opus-5-6`. Matrix rows first written by `claude-opus-5-5` and `claude-fable-5-2`.
- Finished: 2026-12-31 16:14 UTC
- Reviewed head `ba2476311798b1a98b8a0db0c1ff02d4500bbcde`; base `e38af82b81fced4599530eaf41197fbe181a2b30`. Worktree `/tmp/rv258-2`, left unchanged.

## Start-of-work declaration

Role: independent reviewer. Active issue #236 (step 6), live plan #143, scope approval: decision record comment 8258430642. Flow: governance change of one rule, and Flow D with same-PR final verification for P-2026-14; integration audit yes; content synchronization assessment checked. Read-only, so no substantive-change discussion is opened.

Read in full: `AGENTS.md`; the role file; the skills `independent-review` and `validator-pitfalls`; `governance/independent-review.md`, `status-model.md`, `integration-audit.md`; in `hypothesis-evaluation.md` *Consistent and Not informative* (all items and subsections), *Coherence line*, *Occurrence parts*, *Source strength rubric*, *Derived verdicts*; the COD-1 pre-registration record; `DOCTRINE.md`; the two comments on #236; the diff (registry, rule, card, records); the look report's text parts, the labelling record with its passages and copies files, the implementation record. Read in part (truncated on screen or by section): the two labelling reports and the rating reports, the look report's count tables, `GLOSSARY.md`, `evidence/README.md`, the brief (the changed parts and most of the rest; not line by line), the Code node.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches |
| RI `verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `tools/repository_gate.py ... --base e38af82 --head HEAD` | passed (see Matters 3) |
| `PYTHONPATH=. tools/evidence_transition_gate.py ... --base e38af82` | passed |
| `tools/rating_compare.py` on tables extracted from the reports | labels 2 of 2, one reason differs (A `no-exposure`, B `no-measure`); first rating 3 of 3, kappa 1.0; second 1 of 1. As the records say |
| `tools/labelling_copies.py` at `a80f93b` and `43f10fa` with the filed list | every SHA-256 of the filed copies list reproduced; 13 places removed; tool and list hashes as stated |
| the same at `e38af82` for the look | see M4 |

Own scripts (in `/tmp/rv258-2-scratch/scripts`, run with `python3 -I`): `words.py` (approved words), `calc.py` (every number of the card from the released data), `ols.py` (the regression in the brief), `tables.py`, `drop.py`. Originals: the paper (arXiv 2607.26375v1; page 5 viewed, text searched) and the clone at `5bab733` (copied; data and notebooks read as data and text; nothing run from it).

## What was checked, by item

**1. The rule.** Equal word for word to the approved text (1,107 characters); the rest of the file equals the base. No direct contradiction with the items around it or with E1 to E8; open points are under Matters 1 and 2. No file states the labelling procedure falsely; two leave the new step out (N4). The implementation record gives classification, extension and alternatives; the posted proposal gave no signal classification (N5). The rule's first use does not meet it: M1 to M3.

**2. The Code card.** The paragraph equals the approved text apart from the link, in the node and the built register. Recomputed: 0.951/0.548 (1.73 times); 124.89/83.08 (1.50); 36 lines (first snapshot of 22 of 29 agent users, 20 of the 27 counted; chatbot users 45 and 80 submitted it); lines beyond 36 +88.4%; requirements +73.4%; non-blank +100%, characters +115%; added or changed, log ratio 0.908 (JavaScript) and 0.910 (three files), in per cent 0.88; medians +150% and +69%; ceiling 1/0.55 - 1 = 82%. Bootstrap of the difference about -51 to +31 points under my sign (requirements minus lines), that is -31 to +51 the other way, close to the brief's -32 to +52. All numbers hold. Fairness: the old reading rested on the whole-file count, and the new one says so. One sentence overstates (M9). The paragraph leaves out that on counts without comments the code grew about as much as the requirements or less, and that the medians rest on few users (Matters 4). The strength paragraph is true against the rating record and states facts only; one point of reading is N1. Coherence line, counts and assessment are unchanged and consistent; the 2026-12-20 `Moderate` is pointed to by the new paragraph.

**3. Other texts.** The registry handling is right: `validate_transition` treats any change of the *Source* cell as a changed source identity, and *Can support* says which words are older. The register is built.

**4. Every use.** I repeated the search by ID, author, title words, arXiv ID and file name over the listed places. I found no file that the trace misses; the rows of the trace group several occurrences (`REV.md:110`, `COD.md:62`, `HUM-3/card.md:948` and `:1110`), all of which I read and none of which the change makes false. All uses were checked, so no sample was taken. Leaving the HUM-3 card and the Review node is acceptable: neither says that the auto-accept difference or the length relation is detected, both call the former exploratory, a new HUM-3 text needs approval, and the implementation record discloses the deferral. Two older points for that change: N6. One related card sentence outside this source: N2.

**5. Labelling and rating records.** Comparisons, hashes and copies reproduce. The regression in the brief reproduces (0.399, 0.095 to 0.703 at background zero; 0.238, 0.144 to 0.332 at the mean; 0.385 and 0.146 on reasoning alone), so the corrected wording is right. The two ratings of the HUM-3 row are told with both values, the reason, the narrowed location and the doubt a reader may have. `Weak` is right: the average difference has no interval that the source reports. The reports and task texts are complete on their face; I could not compare them with the session files. Defects: M2, M3, M5, M6.

**Resolution asked of the reviewer:** the reason of the P-2026-14 COD-1 row is `no-measure`. A score of requirements met with no decision to accept the work is neither the registered outcome ("correct, accepted useful change") nor a named neighbour, so the side is missing, and `no-measure` comes first in the order. This resolves the code only; it does not answer the open question for later records.

**6. Implementation record, look report file, work record, CHANGELOG, memory.** Defects: M1, M3, M4, M7, M8; N3, N5, N8. The proposal's "no label, strength or verdict changes" deviates in one strength, and the implementation record discloses it, as it does the second card paragraph, the double rating and the open wordings. The decision card of item 4 ("the author put to the maintainer ...") I could not verify.

**7. Flow.** One active issue, approval as quoted in the decision record, one new work record, surfaces complete, protocol outcome stated. The only approval claimed beyond the comments is M8.

## Material findings

**M1. The brief does not have every count that was tried, and the CHANGELOG says it has.**
The approved rule: "A figure that the repository calculates from released data is recorded in the brief as a derived calculation, with every count that was tried"; and "What is found goes into the brief first."
- `evidence/primary/2026-balepur-agent-comprehension.md:412-414`: "The report has more counts of the same kinds (whole files, all three files together, HTML and CSS alone, lines removed); their ratios ... lie on both sides of nine tenths as well." The brief has 10 counts; section 4 of the look report has some two dozen for the JavaScript file, about as many for the three files, HTML and CSS alone, and two further samples.
- `CHANGELOG.md:6`: "The brief of P-2026-14 has every count that was tried, with the limits" is false.
- `governance/reviews/issue-236-2026-12-31-released-data-implementation.md`, table row "Accuracy rule by rule; the growth of HTML and CSS alone; ...", "No", "the report has them": against the rule's words.

Fix: in the brief, replace the sentence from "The report has more counts" through "nine tenths as well." with "Every other count that was tried is in the tables below.", and insert after that paragraph Tables C0 to C4 and the table "Accuracy growth, agent over chatbot" of section 4 of `issue-236-2026-12-31-released-data-look-report.md`, unchanged, under a heading "All counts tried", with its method sentence. The CHANGELOG sentence then stands. Add the rule-by-rule result, or record that the maintainer accepts its omission. Because this changes what the brief records on a side of the outcome and on the volume of code, label the two rows again from new copies (this also cures M2).

**M2. "What it found went into the brief first" is false.**
`issue-236-2026-12-31-released-data-labelling.md:27`: "What it found went into the brief first." Line 30 of the same file says that the sentences on the number of reasoning scores, the editor events and the printed d of Figure 1 came later. All three are in the look report; the editor events bear on the missing element of the HUM-3 exposure (checking time). The labellers' copies also had the wrong description of the coefficient. The rule asks that what is found goes into the brief first and that a row whose brief changes on the outcome, a neighbour or the exposure is labelled again; "Neither label rests on these passages" is no exception that the rule gives.
Fix: with the re-labelling of M1, nothing more. Without it, replace the sentence with: "What it found went into the brief before the labelling, except the number of reasoning scores, the editor events and the printed d of Figure 1, which were added after it; the rule asks for them first, and the rows were not labelled again for them.", and put the same deviation under *What changed beyond the approved words* for the maintainer to accept.

**M3. The condition on the session that looks is not met as written, and the records state a narrower one.**
The rule: "a session that has seen no label of the matrix". `...released-data-implementation.md:29` and `...labelling.md:27`: "had seen no label of this source". The look read the COD-1 record, whose entry of 2026-12-31 says how the P-2026-04 pair of the same matrix reads ("the result is against the hypothesis in the first part"); its section 6 says so.
Fix, in both places: replace "had seen no label of this source" with "had seen no label of this source; in its copy of the COD-1 record it read how one pair of another source of that matrix reads (P-2026-04, entry of 2026-12-31), while the rule asks for a session that has seen no label of the matrix". The maintainer is to know this (Matters 2).

**M4. The look's copies cannot be made as the record says.**
`...released-data-look-report.md:5`: "made at `e38af82` with `tools/labelling_copies.py`, from the list of passages filed with the earlier labelling". With that list the tool refuses at `e38af82` ("remove 7: found 0 time(s)", the entry that begins "- **Uses.**"). Without that one entry it reproduces the filed hashes of the brief and of both records exactly. So the copy kept the sentences that the rows "were labelled again by two models" and "The Code card now names the result" (the report lists both).
Fix: replace "from the list of passages filed with the [earlier labelling](...)" with "from the list of passages filed with the [earlier labelling](...) without its last entry for the brief (the passage that begins \"- **Uses.**\"), which no longer matched the brief".

**M5. A reason is attributed to the maintainer that nobody gave.**
`...released-data-labelling.md:43`: "The maintainer left both open on 2026-12-31, because no calculation of ours can give this row a direction." The approved proposal says: "The two open questions on this source need no decision now. If both were answered yes, only the paper's own count of the whole file could give the row a direction, because by part 2 our calculations give none. It would be against COD-1 ..." The "because" belongs to the second sentence, and the passage says that an answer could give the row a direction.
Fix: replace that sentence with: "The maintainer accepted on 2026-12-31 that both need no decision now. The accepted proposal says that, if both were answered yes, the paper's own count of the whole file could give the row a direction, against COD-1."

**M6. The record says the card does something it does not do.**
`...released-data-labelling.md:18`: "The card's paragraph on this source already says how the comparison reads on each count." The card gives some counts and neither per cent for lines added or changed, nor the counts without comments, tokens or volume.
Fix: replace with: "The card's paragraph on this source says that the reading depends on the count and gives some of the counts; it does not list the row among those against the prediction."

**M7. The brief says the registry row spoke of the starter length. It did not.**
`evidence/primary/2026-balepur-agent-comprehension.md:32-33`: "The COD-1 entry of this brief, the Code card and the registry row said that the length of the starter file is not given, or rested on it, and are changed." The row at `e38af82` says nothing of starter files.
Fix: "The COD-1 entry of this brief and the Code card said that the length of the starter file is not given, or rested on it, and are changed; the registry row gains a sentence on what the released data show."

**M8. The handoff records an order as approved that was not.**
`governance/memory.md:20`: "Order: TST-2, REV-1, then COD-2, DES-1, DES-2, INT-1, INT-2, REQ-2, REV-2 and TST-1." The approved proposal says "TST-2 first, then REV-1, then the other eight cards" and gives no order among them.
Fix: "Order: TST-2, then REV-1, then the other eight cards (COD-2, DES-1, DES-2, INT-1, INT-2, REQ-2, REV-2 and TST-1), with no order set among them." Rebuild RI. If the Ukrainian request (which I cannot see) gave this order, record that in the decision record and drop this finding.

**M9. "It would not count in any case" is stronger than the record.** (Approved words; the fix needs the maintainer.)
`research/hypotheses/nodes/COD.md:319` (and the built register): "It would not count in any case: a language model scored the code ..., while the record asks for correct and accepted change." The next sentence says that whether such a score is accepted change stays open. The accepted proposal says that with both open questions answered yes the row would be against COD-1, and the rating record (line 18) that it would then be `Moderate`, which is material. If "in any case" means "on any count of the code", a reader cannot tell.
Fix: replace "It would not count in any case:" with "It does not count under the record as it stands:", and after "... a chatbot, stay open." add "If both were answered yes, the paper's own count of the whole file would put the comparison against COD-1, unless the record says that a file with its starter code does not measure coding activity." Then `python3 tools/hypothesis_register.py build`.

## Non-material points

- **N1.** `nodes/COD.md:328-335`: "the first task" and "the next task" are not explained on the card, since the approved paragraph dropped the sentence on the second task. Fix: "the first task (building the website)" and "the next task, an extension that both groups did with the chatbot,".
- **N2.** `nodes/COD.md:440`: "P-2025-10 has no measure of activity". This change corrects the same statement in the DORA brief. Fix: "P-2025-10 has no outcome that measures activity"; rebuild the register.
- **N3.** `CHANGELOG.md:7-8`: HUM-3 and REQ-1 are not explained. Fix: "of HUM-3 (that reviewers and authors cannot take in AI-written content fast enough) and REQ-1 (the first requirements hypothesis)", in the wording of their cards.
- **N4.** `.claude/README.md:381` and the `rate` stage of `research/workflow.yaml:41` describe labelling without the look. Fix, in a change the maintainer approves as needed: add "Before any row is labelled, the look for what a brief leaves out is made (*What a brief leaves out*)." The implementation record's *Not changed* line should name `.claude/README.md` too.
- **N5.** Work record `primary_flow` names two flows, and the posted proposal gave no signal classification (AGENTS, governance change procedure, steps 4 and 5). Fix: begin `primary_flow` with "Flow D ... ; with it a governance change ..."; add to the implementation record "The proposal did not state the classification; this record does."
- **N6.** For the next HUM-3 change (older text, not from this change): `HUM-3/card.md:275-276` "in the agent arm's final code" is the JavaScript file only (all three files: 1.3 times), so "in the agent arm's final JavaScript file"; the sentence that the reading of §5.3 is still to do is now out of date.
- **N7.** The look report (section 6) says that the session read only the opening sections of `AGENTS.md`, which asks for a reading in full. Add this to the implementation record.
- **N8.** `CHANGELOG.md:9`: the reason for `Weak` is also that the row now rests on the first task. Fix: "because the row now rests on the first task, whose result is reported without an interval".

## Matters for the maintainer

1. **The rule leaves open:** whether a row labelled again under it needs two labellers, the tie-break and the reviewer's confirmation; what follows from a correction of a brief after the labelling (M2); whether "a matrix already labelled" includes matrices with labels of the earlier rules.
2. **"Seen no label of the matrix"** is hard to meet where a pre-registration record states how a pair reads; either the look gets no record copy with such statements, or the words are narrowed.
3. **No mechanical stop before merge.** The source was already `Verified` on 2026-12-31 and its surface is unchanged, so the code sees no verification event: the Repository Gate passes with `Review unavailable`, and the post-merge tree check will not treat this as a transition. Do not merge until the review outcome is recorded.
4. **Two omissions of the approved card paragraph** (disclosed, item 4 of the implementation record): without comments, lines beyond the starter grew by 74% and added lines by 69% against 73% for requirements, tokens by 62%; and without the two users who submitted the starter file the median of requirements grows by 50% and of lines by 57%, not 150% against 69%. Both bear on the judgement of a paragraph that removes a point against COD-1. Suggested sentence, after "(ratio 0.91).": "Without comments, the code grew about as much as the requirements met or less, and the medians rest on few users."
5. The `Weak` strength means that a later `Weakens` label on this result would not be material, unless the fit is then judged direct (the rating record says `Moderate` in that case). The strength would have to be rated again with any such decision.

## Limits of this review

- Same model family as the author; the look, labeller A and rater A were sessions of my model, labeller B and rater B of the author's model. I judged by the data and rule text, but shared blind spots remain. No model-diversity check.
- The brief against the paper and data, and the labels and strengths, are part A's. I did not run `tools/claim_check.py`: `not checked` in this part.
- I could not see the Ukrainian request, the later decision card or the session report files. I did not open the DORA original.
- Several long files were read in part, as listed above.

## Independent review record

- Primary agent: `claude-opus-5-6`, session of #236.
- Independent reviewer: this session, part B of review 1.
- Reviewer model ID and session: `claude-sonnet-5-6`, clean subagent session.
- Access to the author's notes or session: None.
- Flow reviewed: governance change (one rule); Flow D with same-PR final verification, P-2026-14.
- Materials independently checked: as under *What was checked*.
- Originals opened: arXiv 2607.26375v1 (supplied PDF); released data at `5bab733`.
- Numbers recomputed: the card's, by `calc.py`; the brief's regression, by `ols.py`.
- Rivals and diagnostic conclusions: no new comparison in this change; the card's ALT-3 and ALT-5 reading is unchanged.
- Full-check scope and sample: every use of P-2026-14; no sample.
- Review round: 1.
- verification_id confirmed: none (`issue-236-2026-12-31-released-data-review` is not confirmed by this part).
- Model-diversity check: Model-diversity check unavailable.
- Outcome: Corrections required.
- Discrepancies found: M1 to M9, N1 to N8.
- Corrections completed: none (read-only).
- Human decision required: M9 (approved words); Matters 1 to 4; acceptance of any deviation from the rule in M1 to M3.
- Review date: 2026-12-31.

## Outcome

**Corrections required**
