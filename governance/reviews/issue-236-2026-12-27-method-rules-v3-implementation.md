# Issue #236: version 3 of the labelling rules — implementation record

Date: 2026-12-27. Author: Claude (Fable 5.2), as `hypothesis-steward`. Owning issue: #236 (the third version of the rule text, which the pilot report under AC-6 recommended).

## Substantive-change discussion

- 2026-12-27, 07:33 UTC: after the pilot report the maintainer chose "Rule fixes, then the code" on a decision card: version 3 of the rule text first, then the statistical code that the authors of P-2026-12 link.
- Four drafts, each a comment of #236, with three checks by a second model in the red-team role, each filed verbatim: draft 1 ([8115124133](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8115124133)) and the first report (`claude-sonnet-5-6`, [8115124367](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8115124367)); draft 2 ([8115511291](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8115511291)) and the second report (`claude-opus-5-6`, [8115702235](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8115702235)); draft 3 ([8116267873](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8116267873), [8116268152](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8116268152)) and the third report (`claude-sonnet-5-6`, [8116376934](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8116376934)); draft 4 ([part 1](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8116896154), [part 2](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8116896396)).
- 2026-12-27, 10:16 UTC: on a decision card ("Approve version 3 of the evidence-labelling rules?") the maintainer chose "Approve, strict reading": the text of section 2 of draft 4 as it stands, with the stricter reading of split results (section 3.1). No alternative of sections 3.2, 3.6 or 3.7 was named.
- 2026-12-27, 10:33 UTC: on a second card ("Add one sentence to AGENTS.md so labellers read copies of briefs?") the maintainer chose "Add the sentence". The [proposal](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8118117677) was posted after the author, writing the role file, found a gap in draft 4's statement that `AGENTS.md` is not edited.

The cards and the maintainer's choices are in the maintainer's project thread. A reader of the repository cannot see them, and this record is the author's account.

## Human decision

- Current repository position or rule: version 2 of the rule text, approved on 2026-12-26 and merged in #238; the pilot applied it to the 62 rows of the four HUM-3 matrices (#240, #241).
- Triggering evidence, inconsistency, failure, or recurring need: the two labelling records of the pilot list where version 2 is silent or says two things (`issue-236-2026-12-26-hum3-relabelling.md`, `issue-236-2026-12-26-hum3-occurrence-labelling.md`). Twelve cells were settled by the tie-break or by a reviewer and not by the text.
- Classification, if a workflow signal: workflow ambiguity and missing step, signal by signal in the table of draft 4, part 1, section 1. No execution error: the labellers followed the text.
- Exact proposed change: section 2 of draft 4, sixteen passages (a) to (p) of `governance/hypothesis-evaluation.md`; the matching templates, role file, validator and tests (draft 4, part 2, section 7); and one sentence in `AGENTS.md` (the proposal).
- Alternatives considered, including preserving current state: no change (the gaps stay and every later re-labelling settles them row by row); the other reading of split results (draft 4, section 3.1); the alternatives of sections 3.2 to 3.7; for the sentence, leaving `AGENTS.md` as it is.
- Expected consequences for briefs, report, protocols, maps, statuses, workflows, and contributors: adoption changes no matrix, row, verdict, brief, protocol, map or source state. Contributors get six new duties (draft 4, part 1, *For contributors: new duties*). Labels change only when a matrix is labelled under the new text; draft 4 names the verdicts most exposed (TST-2 and REQ-1).
- Migration or synchronization required: the files below. HUM-3 is the only re-labelled card and is labelled again in full under the new paragraph *After a rule change*; that is a later change, in the order given at the end of this record.
- Unresolved uncertainty and reversibility: below, under *What is not settled*.
- Decision required: approve the text of section 2, approve it with the other reading of split results, or leave version 2; then, add the sentence to `AGENTS.md` or leave the file as it is.
- Recommended next action: approve the text as it stands; add the sentence.
- Maintainer decision and date: "Approve, strict reading", 2026-12-27, 10:16 UTC; "Add the sentence", 2026-12-27, 10:33 UTC.
- Accepted direction and rejected alternatives: the text of section 2 as it stands and the sentence. Not taken: the read-alike reading of split results, the alternatives of sections 3.2, 3.6 and 3.7, and no change.
- Independent-review outcome: not known when this record was first written. The review records beside this file (`issue-236-2026-12-27-method-rules-v3-review-<n>.md`) and the work record hold it.

## What changed

**Rules.**

- `governance/hypothesis-evaluation.md`, *Consistent and Not informative*: the `Not informative` bullet (a sixth code, `outside-population`, and an order among the six); new bullets *A level without a comparison*, *Mixed, pooled and two-part results*, *Detections and non-detections* and *A size, threshold or level named late*; the bullet *Nulls and results against the prediction*; the paragraphs *How a row leaves `Consistent`* and *Re-labelling an existing matrix*; a new paragraph *After a rule change*; the closing paragraph.
- The same file, *Occurrence parts*: rules 3 to 9, with four sub-items under rule 5 (*Measurement rivals*, *No change*, *Named neighbours*, *The codes `no-exposure` and `outside-population`*).
- The same file, the paragraph *What the validator checks for re-labelled matrices and occurrence parts*: the new checks, and a longer list of what the validator cannot check.
- `AGENTS.md`, *Agent roles and harness*, role-scoped reading: one sentence after the `strength-rater` exception.
- `governance/templates.md`: the sixth code and the order in the re-labelled matrix template; in the pre-registration template, the size is required for an occurrence part, the field for measurement rivals also takes anything the record asks beyond rule 5, and a paragraph after the template says how a size named late is read and what a retrospective occurrence part writes on its `Pre-registration` line.
- `.claude/agents/strength-rater.md`: the reading list for a direction labelling (rules 3 to 5 for an occurrence pair), a sentence on the copies under the `AGENTS.md` exception, and seven points under *Direction labelling* (copies, every row, one code, reading a result, the quotation for `outside-population`, an occurrence pair, the task text).

**Tools.**

- `tools/repository_validator/evidence_matrix.py`: `outside-population` is an allowed `Not informative` code; the tuple of codes is in the order of precedence; the wording list gains "causes", "owing to" and "attributable to"; the matrix check takes a function that reads a repository file.
- `tools/repository_validator/derived_verdict.py`: for an occurrence part whose `Pre-registration` line names a record file, the validator reads the file and reports `derived-verdict-preregistration` when the file answers `Written before assessing:` with `retrospective` or with the words "results already seen".
- `tools/repository_validator/validator.py`: the reader, which returns nothing for a path that leaves the repository.
- `tools/rating_compare.py --direction`: an item of a `Reason` cell that is not a known code is reported as "unknown reason", leaves the row unresolved and gives exit status 1. The known codes are the validator's own lists.

**Tests.** `tests/repository_validator/test_relabelled_matrix.py` (11 new tests), `tests/repository_validator/test_validator.py` (2), `tests/test_rating_compare.py` (3). The suite has 368 tests; `main` at `0d98eec` has 352.

**Other files.** `CHANGELOG.md`: the entry for this change, and one wording fix in the entry of 2026-12-26 that the third review of the occurrence part asked for (N1: "(rule 8 as the validator applies it)"). `governance/memory.md`: one dated entry.

**Not changed.** No matrix, row, verdict, card, brief or source state. E1 to E8, the *Direction* bullet and the rubric. `research/workflow.yaml` and `.claude/README.md` describe the E6 strength rating and say nothing on direction labelling, as before this change. The role files of the steward and of the independent reviewer send to the playbook and are not edited.

## Where the merged text differs from the approved text, and why

1. **The sixteen passages are the approved words.** A script wrote each passage from the posted comment into the rule file and compared them afterwards: sixteen passages, none differing, white space aside. Lines are wrapped again at 79 columns. New bullets and the new paragraph stand in the order of their letters, and passage (p) follows (e), as draft 4 says.
2. **The validator paragraph is the author's wording.** Draft 4 (part 2, section 7) said it would be "brought in line with the checks below and with what stays with independent review" and gave no text. It now names the six codes, the override check of rule 8, the record check, the tool check, the words "cause" and "causing" as outside the list, and a second list of what only independent review can check.
3. **Templates.** Draft 4 named three changes. Two sentences are added beyond them, each restating a rule: a `Not informative` row gives one code by the order shown, and a retrospective occurrence part writes `record: retrospective`.
4. **Role file.** Draft 4 named five points. The file also has *Every row* and *Task text*, which restate passage (g), and the sentence that the copies are read in place of the briefs, which follows the new sentence of `AGENTS.md`.
5. **The record check fails closed, and is narrow.** It applies to occurrence parts only, graded or `Open`, and only when the line names a file. One retrospective answer in a file that holds several parts is enough, so a file that mixes a retrospective part with one written in advance fails. A record that does not use the template's field passes: the validator cannot tell when a record was written.
6. **The tool check is narrow.** It tells a known code from an unknown one. Whether a known code fits the direction of its row is checked by the validator on the matrix, not by the tool. An empty `Reason` cell is reported.
7. **`AGENTS.md`.** Draft 4 said the file is not edited. The sentence was approved separately (above). On the decision card the sentence was shown without link markup; in the file the words "re-labelling rules" carry a link, as in the proposal.
8. **Two statements of draft 4 outside section 2 were corrected in the comments, with visible notes.** Draft 4 said that neither TST-2 nor REQ-1 has a pre-registration record file. REQ-1 has a retrospective one, the REQ-1 section of `issue-147-2026-12-16-c2-preregistration.md`; TST-2 has none. Step 5 of the order of work (the trial on REQ-1) therefore quotes that record and writes no new one. An earlier note corrected the statement that #241 was still open.

## What is not settled

- **Model diversity.** All three red-team checks and the review of this change run on Claude-family models. No model outside the family has read the text.
- **Draft 4 was not attacked again.** The third check's own replacement texts, the author's changes to them, the second sentence of passage (p) and sentence 6 of passage (c) were read by the maintainer and by no second model before approval (draft 4, part 1, *Uncertainty and reversibility*). The independent review of this change is their first reading by another model. The sentence for `AGENTS.md` is in the same position.
- **The rules were written on 62 rows that are all `Weak` or uninformative.** What the text does to a `Moderate` row or to a row that reads `Supports` is not known; the trial on REQ-1 is for that.
- **HUM-3 is not yet labelled under this text.** Until it is, its four matrices and its card stand as merged under version 2: the card does not list the rows set aside because the exposure is not measured, the occurrence record names no size, and the labellers of the pilot could see earlier judgments.
- **Reversibility.** A later approved change can restore any sentence. A label given under version 3 stays in its record; reverting a rule means labelling again.

## What the rules say the validator cannot check

Stated in the rule text and left to independent review: which code applies when more than one fits; the reading rules (a level without a comparison; mixed, pooled and two-part results; detections and non-detections; a value named late; in an occurrence matrix, whether a measurement rival is removed, a result of no change and a named neighbour); that the card lists the rows set aside because the exposure is not measured; that the label and the text after the coherence line name the settings rule 3 asks for; that an occurrence record names a size, and when; whether a record that does not call itself retrospective was written before its results were seen; that every row was labelled, or labelled again after a rule change; what was removed from the labellers' copies; whether a task text put a field of the record into other words; and the quotation a labeller owes for `outside-population`.

## Order of work after this change

1. The authors' code for P-2026-12, as a new reading of a `Verified` source (Flow D): what it gives for each of the four measurement rivals, and the caption of Figure 2 into the brief.
2. The split of the HUM-3 remedy part, as its own proposal.
3. A dated entry in each of the two HUM-3 pre-registration records (what each names of the things version 3 asks a record to name), approved by the maintainer; then the script for the labellers' copies with its list of passages, and the four HUM-3 matrices labelled again in full.
4. A trial on REQ-1, a matrix that was not used to write the rules, before any other is labelled.
5. The order of the remaining matrices, recorded in #236 first.

## Checks

Recorded in the pull request after the last commit.
