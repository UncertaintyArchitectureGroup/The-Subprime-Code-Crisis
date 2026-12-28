# Issue #236, step 7: five small points of the validator — implementation record

Author: `claude-opus-5-6` (session of #236). Date: 2026-12-28. Base: head `3a30547` of the change that carries the five rule fixes (#245), which was merged on the same day; `main` is merged into this branch, first at `5db0f8a`, which holds it, then at `148c3af` (#247) and at `e6de200` (#248).

## Scope and approval

Step 7 of *Work after the pilot* in [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236): four points of independent review 3 of the version 3 change (#243) and one of independent review 1 of #245 (part A, note 3). The work after the pilot is part of the active issue. No rule text, matrix, row, label, strength, verdict, brief or source state changes. No substantive-change discussion was opened, because the validator is brought to rules that stand: point 5 enforces the E1 table, which gives a matrix with a material row against it a verdict only from a certainty (or `Mixed`, beside a `Supports` row).

## What changed

| Point | Before | Now |
| --- | --- | --- |
| 1. White space in the wording search | A phrase with doubled white space before a mark that is dropped, as in "with  AI_assisted", passed the search for causal wording. | The first of the three forms of a sentence is read with each run of white space as one space. The comment beside it says why. |
| 2. Cases without a test | Branches of the check that reads whether a record says its results were already seen (other list marks, a number of three digits, an empty heading, seven number signs, two quotation marks) had no test. | A test case for each. |
| 3. Tabs | A tab counted as one character of indentation in that check. | Tabs are written out to tab stops of four columns before quotation marks are dropped. The reviewer's fix writes them out after; a tab after a quotation mark ends at a tab stop of the whole line, so the order matters. |
| 4. Tags | The comment did not say that a tag can still hide a phrase. | It does, and a test holds the limit. |
| 5. A row against, and no certainty | A derived matrix with no `Supports` row, a `Weakens` or `Contradicts` row of strength `Moderate` or `Strong` and `certainty: Not assessed` passed when its label was `Open`, or another label given by a verdict override. | It is reported as `derived-verdict-mismatch`. No matrix of the repository has this form. |

Files: `tools/repository_validator/evidence_matrix.py`, `tools/repository_validator/derived_verdict.py`, `tests/repository_validator/test_relabelled_matrix.py`, `tests/repository_validator/test_derived_verdict.py`.

## How it was checked

- 471 tests pass with `main` merged in (467 on `main` at `e6de200`), and the repository passes its own validator. The next three points were run before those merges, which changed neither validator module.
- 22 changes of one condition were made in a copy, one at a time. Two passed the tests at first; each got a test case. The tests now fail on all 22.
- The record check gives the same answer before and after on all 622 Markdown files of the base. No field line in them holds a tab.
- On 30,000 generated documents, compared with GitHub's parser (cmark-gfm): the check at the base misses 2,757 fields that say the results were seen, all with tabs; the present one misses none of them. The documents of review 1 reach forms that these do not hold: there it still misses fields, though fewer than before (see *What is not settled* and the review). Both also read too much in some documents, where the next list item is indented by a space or so more than the field and GitHub still reads it beside the field, not in it: 942 documents without a tab, before and now, and with a tab 3,510 before and 3,191 now. Reading too much makes the validator ask for `record: retrospective` where it need not, which is the safe side.

The scripts for the last three points are not part of the repository.

## What is not settled

- A tag, a reference-style link, an image, a character entity or a backslash line break inside a phrase can still hide it (a tag when no space stands beside it, after a `<` with no `>` between, or with `>` inside an attribute value), and so can some inline links and a sentence mark inside a tag or a link title (see the comment on the three forms). Independent review reads such sentences.
- Counting tabs in columns also ends the answer earlier than before for some unevenly indented lines that GitHub shows as running text; the generated documents of this record did not include them.
- The check of a record misses some forms of an answer that it also missed before this change: a wrapped line, indented no deeper than the field's list mark (or not at all where the field has none), that begins with a number of up to three digits other than 1 followed by `.` or `)`, such as `10.`; a wrapped line that begins with `#` after four or more spaces, or with `|`; and an answer with a character entity or a backslash line break inside the words. Review 1 lists them. No record of the repository has such a line.
- This record says nothing about the four wording repairs proposed to the maintainer; they change rule text and are a separate change.

## Independent review

Review 1 (2026-12-28, head `92f9f87`, an `independent-reviewer` session on `claude-sonnet-5-6`; [report](issue-236-2026-12-28-validator-points-review-1.md)): `Corrections required`. It has four material findings on what the comments and this record say, one of them on a loss of the tab change that neither named, and asks for no change of a condition in the code. Each finding was checked before it was applied.

| Finding | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: two comments say that the verdict depends on the certainty also beside a `Supports` row | Both comments replaced | None |
| M2: what passed before | The table above and `CHANGELOG.md` | None |
| M3: a tab can end the answer earlier than a count of characters did | The limit is stated in the function and under *What is not settled* | A test holds the reviewer's two inputs |
| M4: what still hides a phrase | The comment on the three forms and *What is not settled* | The test of the earlier limit is renamed and holds the reviewer's five further inputs |
| N1: the sentence of E1 cited for point 5 | *Scope and approval* | None |
| N2: two variants without a test | Both cases added | None |
| N3: an ambiguous sentence in a comment | Replaced | The words are fitted to the sentence around them |
| N4: the work record | `Corrections required` until the repeat review | None |

Beyond the findings: the sentence on the 30,000 documents under *How it was checked* now says that other forms are still missed, and the third point under *What is not settled* names the forms that review 1 found missed before and after the change. No condition of the two modules was changed after review 1, only comments, tests and records.

Review 2 (2026-12-28, head `1155eea`, a new session on `claude-sonnet-5-6`, limited to these corrections; [report](issue-236-2026-12-28-validator-points-review-2.md)): `Corrections required` again. It found no fault in the code and two false sentences written after review 1, one in this record (M1) and one in a test comment (M2), with five non-material points (N1 to N5). It is the second `Corrections required` on this change, so under the round limit what remains goes to the maintainer. The author holds that all seven points are right and proposed to correct them and to have only the corrected lines read again. The maintainer decided so on 2026-12-28 (19:16 UTC): "Виправити й звірити" ("Correct and check"), on the decision card "Виправити дрібні помилки у двох змінах і звірити лише їх?" ("Correct small errors in two changes and check only them?"); the other change is the first part of step 4. The corrections had been written on the branch before the answer; review 3 was started after it.

| Finding | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: this record points to the wrong bullet | *Independent review*, above | None |
| M2: a test comment false for one of two inputs | Replaced | None |
| N1, N2: the comment on the three forms | Two places narrowed, one more way named; a test holds the reviewer's input for N2 | The test is added |
| N3: which numbers | *What is not settled*, third point | "of up to three digits" is added, because a line that begins with a year is read |
| N4: the work record's words on the rule | `contributor-guidance` | None |
| N5: two overlong lines | The comment and the docstring are wrapped again | None |

Review 3 (2026-12-28, head `af55a64`, a new session on `claude-sonnet-5-6`, limited to the corrections made after review 2; [report](issue-236-2026-12-28-validator-points-review-3.md)): `Corrections required`. It found all seven points of review 2 corrected and no fault in the code. It has one material finding (M1): the comment on the three forms says that an inline link or a tag does not hide a phrase except in the cases it lists, and more cases exist. The code behaves the same on `main`, whose comment names no exception at all. Three non-material points (N1 to N3) are on this record and the handoff. Under the round limit this went to the maintainer again. The author holds that all four points are right and proposed to have the corrected lines read once more. The maintainer decided so on 2026-12-28 (19:41 UTC): "Перевірити ще раз" ("Check once more"), on the decision card "Дозволити четверту перевірку двох змін чи прийняти їх без неї?" ("Allow a fourth check of two changes, or accept them without it?"); the other change is again the first part of step 4. The corrections were on the branch before the answer, and no reviewer had read them when the maintainer was asked.

| Finding | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: more ways to hide a phrase than the comment lists | The list at the end of the comment is replaced | None in the list. The claim before it is also softened ("does not, as a rule, hide", "the known exceptions"), because the reviewer says that the list may still be incomplete |
| N1, N2: two points under *What is not settled* | Replaced | None |
| N3: what the maintainer decided | `governance/memory.md` | None |

Each form that the new list names was run through the three searches: each kind can hide the phrase, and the same phrase in plain emphasis, a plain link or a plain tag is found. No condition of the two modules was changed after review 1.
