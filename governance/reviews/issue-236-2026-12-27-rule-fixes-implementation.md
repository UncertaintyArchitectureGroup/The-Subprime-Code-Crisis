# Issue #236: five small rule fixes, and the script for the labellers' copies — implementation record

Date: 2026-12-27. Author: Claude (Fable 5.2), as `hypothesis-steward`. Owning issue: #236 (*Work after the pilot*: the short rule proposal that step 3 carried beside the split of the HUM-3 remedy part, and the script that step 4 names).

## Substantive-change discussion

- Where the points come from. Points 1 to 3 are M1 to M3 of [independent review 1 of version 3](issue-236-2026-12-27-method-rules-v3-review-1.md) (*Matters for the maintainer*), which the [implementation record of version 3](issue-236-2026-12-27-method-rules-v3-implementation.md) left for the maintainer. Points 4 and 5 come from reviews [2](issue-236-2026-12-27-p-2026-12-code-reading-review-2.md) and [3](issue-236-2026-12-27-p-2026-12-code-reading-review.md) of the reading of the authors' code for P-2026-12 (#244).
- Three drafts, each a comment of #236, with two checks by a second model in the red-team role, each filed verbatim with its draft: [draft 1 and the first report](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8125321258) (`claude-sonnet-5-6`: "Do not approve draft 1."); [draft 2 and the second report](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8125321577) (`claude-opus-5-6`: "Ready after the listed fixes."); [draft 3](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8125325804), which applies those fixes and says in its section 9 where its words differ from the reviewer's.
- 2026-12-27, 17:00 UTC: on a decision card ("Approve the five small rule fixes?") the maintainer chose "Approve all five". The other options of the card were "All but the last", "First three only" and "None". The choice is choice 1 of section 8 of draft 3: points 1 to 4, and the rule 6 sentence of point 5.
- One minute earlier (16:59 UTC) the maintainer chose "Approve as proposed" on a second card, for the [split of the HUM-3 remedy part](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8125325449). Nothing of the split is in this change; it is applied in step 4. Both decisions are in a [checkpoint of #236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8125692267).

The cards and the maintainer's choices are in the maintainer's project thread. A reader of the repository cannot see them, and this record is the author's account.

## Human decision

- Current repository position or rule: version 3 of the rule text, approved on 2026-12-27 and merged in #243. HUM-3 is the only re-labelled card; its four matrices were labelled under version 2 (#240, #241).
- Triggering evidence, inconsistency, failure, or recurring need: review 1 of version 3 found two passages that give different codes for one kind of occurrence row (M1), no start of certainty for an occurrence part without a `Supports` row (M2), and no statement of how a matrix stands between a rule change and its next labelling (M3). Review 2 of #244 found a sentence of the brief of P-2026-12 that fixed a measurement mark "without a reason", and review 3 found that two warnings of that brief both apply to one occurrence row.
- Classification, if a workflow signal: workflow ambiguity (points 1, 3, 4 and 5) and missing step (point 2). No execution error.
- Exact proposed change: the six quoted passages and the five quoted pointers of draft 3, in `governance/hypothesis-evaluation.md`, `governance/templates.md` and `.claude/agents/strength-rater.md`.
- Alternatives considered, including preserving current state: for each point, no change; for point 1, the other order of the codes; for point 2, the words of review 1; for point 3, the sentence of review 1 and the passage of draft 2; for point 4, a wider rule for a row that relies on more than one result, and two withdrawn forms; for point 5, the worse of the two marks, or no sentence now. Draft 3 gives each with its cost.
- Expected consequences for briefs, report, protocols, maps, statuses, workflows, and contributors: no label, mark, strength or verdict that stands today changes. Later effects: a code and the `null` count of an occurrence matrix (point 1); a start of certainty, and with it a verdict, for an occurrence part whose only rows that count are against it, and a start that can be higher than today where rows of both kinds count (point 2); a duty for a change made between a rule change and the next labelling (point 3); a duty for a brief that warns in words or leaves a mark open, and a duty for the session that calls the raters (point 4). Today the briefs that point 4 reaches are those of P-2026-12 and P-2026-40.
- Migration or synchronization required: the files below. The change touches *Consistent and Not informative* and *Occurrence parts*, so *After a rule change* asks that every row of each re-labelled matrix be labelled again. The four HUM-3 matrices are the only re-labelled ones, and step 4 labels them again after this change is merged, so no waiver was asked.
- Unresolved uncertainty and reversibility: below, under *What is not settled*.
- Decision required: each point could be approved or declined by itself.
- Recommended next action: points 1 to 4 and the rule 6 sentence of point 5.
- Maintainer decision and date: "Approve all five", 2026-12-27, 17:00 UTC.
- Accepted direction and rejected alternatives: the texts of draft 3 as they stand. Not taken: the alternatives above.
- Independent-review outcome: not yet reviewed when this record was written. The work record says `Review unavailable` until a report is filed beside this file; this record is then completed in the commit that files it.

## What changed

**Rules** (`governance/hypothesis-evaluation.md`, eight places).

- *Consistent and Not informative*: the sentence that gives the order of the six codes gets a pointer to the exception (point 1); the paragraph *After a rule change* gets the passage on the time between a rule change and the next labelling (point 3); the closing paragraph gets a pointer to it (point 3).
- *Occurrence parts*: two sentences at the end of the rule 5 item *The codes `no-exposure` and `outside-population`* (point 1); two sentences after the three strength lines of rule 6 (point 5); the opening words and the last sentence of rule 7 (point 2).
- *Source strength rubric*: a new item, *Measurement by result*, after *Several results* (point 4).

**Templates and role file.** `governance/templates.md`: the measurement line of the source strength checklist ("a mark per named result where the results are measured differently"), and the exception for an occurrence matrix in the sentence after the re-labelled matrix template. `.claude/agents/strength-rater.md`: one sentence at the end of the line *One code*.

**Tool.** `tools/labelling_copies.py`, new. It is the script that *After a rule change* asks for: it makes the copies of the briefs and of a pre-registration record that the labellers and raters of a re-labelled matrix read. What it does and what it leaves to people is under *The script*, below.

**Tests.** `tests/test_labelling_copies.py`, new, 32 tests. The suite has 403 tests; `main` at `066d32d` has 371.

**Harness files.** `.claude/README.md` gains one paragraph on the copies and the tool, after the points on E6 and E7. `research/workflow.yaml` gains one sentence in the `rate` stage. Both are supporting entry points and state no rule.

**Other files.** `CHANGELOG.md`: the entry for this change. `governance/memory.md`: one dated entry, which also names the approval of the split. The work record and the regenerated Repository Intelligence.

**Not changed.** No matrix, row, label, strength, checklist mark, verdict, card, brief or source state. `AGENTS.md`: no sentence there states the order of the codes, the start of certainty, the state of a matrix between two labellings or measurement marks. The validator and its tests: the tool takes the validator's lists of directions and codes and changes nothing in it. The four small points of review 3 of version 3 stay listed in #236 for the next change that touches the validator. E1 to E8 and the other rubric items.

## Where the merged text differs from the approved text, and why

1. **The passages are the approved words.** A script took the six block quotes and the five quoted pointers from draft 3 as posted, put them into the three files as they stand on `main` at `066d32d`, and compared the result with the files of this change: all three are equal, white space aside. So the playbook, the templates and the role file hold the approved words and nothing else is changed in them. Lines are wrapped again at 79 columns.
2. **Three places that draft 3 did not fix to the word.** Draft 3 says that the sentence on the order of the codes "gets the words" of the pointer; they stand at the end of that sentence, before its full stop. The two sentences of point 5 stand as a paragraph of their own after the three strength lines of rule 6, before the paragraph on when a measure is defined by the source. *Measurement by result* is a list item of the rubric between *Several results* and *Other items*.
3. **Nothing is added to the playbook, the templates or the role file beyond the approved words.** In particular the playbook does not name the tool, and the role file does not describe the marker; a task text says what the marker is.
4. **Not in draft 3: the tool and the two harness sentences.** Draft 3 is about rule text. The script is the one that step 4 of *Work after the pilot* names; it is carried here so that it is on `main` before the labelling starts, as the validator code was carried with version 3. `.claude/README.md` and `research/workflow.yaml` said nothing on direction labelling until now; each now has one statement on the copies, which points to the playbook for the rule.

## The script

**What the rule asks.** Copies "from which every statement of the direction, reason code or strength that a source's row has, had or was expected to have has been removed by script, from a list of passages filed with the labelling record; the fields of the pre-registration record are not removed."

**What the script does.**

- It reads a list (a TOML file) that names each file and, for each, the passages to remove. A file is a Markdown file under `evidence/` or under `governance/reviews/`; a path that leads out of the repository is refused.
- A passage is found wherever its words follow one another, with any white space between them; letter case and every other character must match, and a passage that begins or ends with a letter, a digit or an underscore is found at word edges only. The list gives the number of places for each passage (one unless stated), and a different number stops the run. Passages are taken in the order of the list, each in what is left of the file. Each place is replaced by the marker `[passage removed]`.
- In a pre-registration record it finds the fields: each list item, paragraph or table row that begins with a field name of the template (`governance/templates.md`) followed by a colon or by the rest of the template's label, to the end of that item. A list can also name sections of the record that hold the content of a field. A passage that reaches into a field or into such a section stops the run. A record in which one of the ten fields of the template is not found at all is refused.
- After the removal it searches each copy for labels written as the rules write them: the six direction values of the two matrix formats, the six `Not informative` codes, the four measurement rivals, a code span that contains the word `neighbour`, and `Weak`, `Moderate` and `Strong`. A label inside a field is left and reported. Any other label must lie inside a passage that the list marks as kept, with a reason; otherwise the script reports it, writes no copy and ends with status 1. A kept passage that covers no label is refused.
- It lists, without checking them, the places outside the fields where a word of direction is left in running text (forms of "supports", "weakens" and "contradicts"; "consistent with", "cannot distinguish" and "not informative"), where a verdict is named, or where a table cell or a code span begins with `Not applicable`. The list is for the labelling record, which "says what they could nevertheless see".
- It writes the copies under a directory outside the repository, each at the path of its source, and a report (a summary, or JSON) with the SHA-256 of the list, of each file and of each copy. With `--check` it writes nothing. It changes no file of the repository.

**What it cannot do.** It cannot tell whether a sentence without these words states a direction (the brief of P-2026-42 writes "in the direction the card predicts" and "Toward it:"). The author of the list reads every brief for that, and the independent reviewer checks the list. The script does not search for a hypothesis ID given as a blocking reason, for a certainty level, or for a direction word in lower case outside the list above. It does not decide which sections of a record are content of a field: the list names them, and the reviewer sees the names.

**The script's own choices.** Five things in it are the author's design and not rule text: what counts as a field (the template's names in the forms above, and the sections a list names); that a label inside a field is left; that a label left elsewhere stops the run unless the list keeps it with a reason; the words it searches for; and the marker. None of them is a rule. A labelling could meet *After a rule change* with another script, and the playbook is not changed for this one.

**How it was checked.**

- 32 tests, on a small brief and a small record written for them, and on the three pre-registration records of the repository, in each of which every part gives all ten fields (60, 30 and 10 fields; the occurrence record has five more).
- The author then changed one condition of the tool at a time in a copy, 39 changes in all, and ran the tests. Two changes first passed (the word edge at the start of a passage; a table row as a field of its own); a test case was added for each, and every one of the 39 now makes a test fail.
- A trial on the files that step 4 will use, with a list that names them and removes nothing (nothing of it is committed): the briefs of the 29 sources of the four HUM-3 matrices and the two HUM-3 records. The script found 521 labels on 271 lines of the briefs, at least one in every brief and 87 in the brief of P-2026-12; 9 labels on 3 lines of the occurrence record outside its fields, among them the label a labeller of the pilot gave; 14 labels inside fields of that record, with the sections *Sibling measures* and *Measurement rivals* named for the trial; and none in the record of 2026-12-17. It listed 199 places with a word of direction in running text. This is what the list of step 4 has to account for. Which sections a list names is decided with that list.

## What is not settled

- **Model diversity.** Both red-team checks ran on Claude-family models, and so will the independent review of this change. No model outside the family has read the text.
- **Draft 3 was not attacked again.** The replacement texts of the second check, and the author's changes to three of them (section 9 of draft 3), were read by the maintainer and by no second model before approval. The independent review of this change is their first reading by another model.
- **The texts of points 2 and 3 have not been applied to any matrix.** The one occurrence part is `Open` with certainty not assessed, and no change has yet been made between a rule change and a labelling.
- **A limit that point 2 leaves as it is.** A descriptive series without reported uncertainty has a precision mark of `Major concern`. As a row against a retrospective occurrence part it gives `Open`, while the same marks on a `Supports` row give `Provisional support`. That follows from E1 and rule 4; point 2 neither creates it nor changes it.
- **Which result a row relies on where two results would each carry it.** Draft 3 leaves this out (its sections 4 and 6). Three rows are known where the value turns on it: P-2026-14 in COD-1, and P-2026-14 and P-2026-38 in the HUM-3 mechanism matrix. None of them enters a verdict.
- **The script has not been used for a labelling.** Step 4 is its first use. Its search finds exact labels only, so the blindness of the copies still rests on the reading of the briefs by the author of the list and on the review of the list.
- **Reversibility.** Each passage is one to six sentences and can be taken out by a later approved change; taking out one of points 1 to 3 or point 5 would again call for the labelling that *After a rule change* asks for. The tool can be removed without touching a rule.

## Order of work after this change

1. Step 4 of #236. A dated entry in each of the two HUM-3 pre-registration records (the entry on the split is section 3 of the approved proposal). The brief of P-2026-12 under Flow D: marks by result, the load ratio included, points N1 to N5 of review 3 of #244, and the corrected sentence on pull requests flagged `is_generated`. The brief of P-2026-13 completed from the original, by a session other than the author's, for the accuracy under incorrect comments. Then every HUM-3 matrix labelled again in full from copies made with the script, with the result each row relies on named before the raters start.
2. Step 5: a trial on REQ-1, a matrix that was not used to write the rules.
3. Step 6: the order of the remaining matrices, recorded in #236 first.
4. Step 7: the four small points of review 3 of version 3, with the next change that touches the validator.

## Checks

Recorded in the pull request after the last commit.
