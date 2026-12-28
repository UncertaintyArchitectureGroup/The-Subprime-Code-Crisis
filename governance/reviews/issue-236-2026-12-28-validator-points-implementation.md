# Issue #236, step 7: five small points of the validator — implementation record

Author: `claude-opus-5-6` (session of #236). Date: 2026-12-28. Base: head `3a30547` of the change that carries the five rule fixes (#245), which was merged on the same day; `main` at `5db0f8a`, which holds it, is merged into this branch.

## Scope and approval

Step 7 of *Work after the pilot* in [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236): four points of independent review 3 of the version 3 change (#243) and one of independent review 1 of #245 (part A, note 3). The work after the pilot is part of the active issue. No rule text, matrix, row, label, strength, verdict, brief or source state changes. No substantive-change discussion was opened, because the validator is brought to rules that stand: point 5 enforces a sentence of E1, "any other `Open` uses the `Not assessed` form", read together with the graded `Open` for a part with a material row against it.

## What changed

| Point | Before | Now |
| --- | --- | --- |
| 1. White space in the wording search | A phrase with doubled white space before a mark that is dropped, as in "with  AI_assisted", passed the search for causal wording. | The first of the three forms of a sentence is read with each run of white space as one space. The comment beside it says why. |
| 2. Cases without a test | Branches of the check that reads whether a record says its results were already seen (other list marks, a number of three digits, an empty heading, seven number signs, two quotation marks) had no test. | A test case for each. |
| 3. Tabs | A tab counted as one character of indentation in that check. | Tabs are written out to tab stops of four columns before quotation marks are dropped. The reviewer's fix writes them out after; a tab after a quotation mark ends at a tab stop of the whole line, so the order matters. |
| 4. Tags | The comment did not say that a tag can still hide a phrase. | It does, and a test holds the limit. |
| 5. A row against, and no certainty | A derived matrix with a `Weakens` or `Contradicts` row of strength `Moderate` or `Strong` and `certainty: Not assessed` passed. | It is reported as `derived-verdict-mismatch`. No matrix of the repository has this form. |

Files: `tools/repository_validator/evidence_matrix.py`, `tools/repository_validator/derived_verdict.py`, `tests/repository_validator/test_relabelled_matrix.py`, `tests/repository_validator/test_derived_verdict.py`.

## How it was checked

- 468 tests pass with `main` merged in (465 on `main` at `5db0f8a`), and the repository passes its own validator. The next three points were run before that merge, which changed neither validator module.
- 22 changes of one condition were made in a copy, one at a time. Two passed the tests at first; each got a test case. The tests now fail on all 22.
- The record check gives the same answer before and after on all 622 Markdown files of the base. No field line in them holds a tab.
- On 30,000 generated documents, compared with GitHub's parser (cmark-gfm): the check at the base misses 2,757 fields that say the results were seen, all with tabs; the present one misses none. Both also read too much in some documents, where the next list item is indented by a space or so more than the field and GitHub still reads it beside the field, not in it: 942 documents without a tab, before and now, and with a tab 3,510 before and 3,191 now. Reading too much makes the validator ask for `record: retrospective` where it need not, which is the safe side.

The scripts for the last three points are not part of the repository.

## What is not settled

- A tag with no space beside it, or a tag inside a phrase that also has comparison signs around it, still hides the phrase. Independent review reads such sentences.
- This record says nothing about the four wording repairs proposed to the maintainer; they change rule text and are a separate change.

## Independent review

Not yet done. It runs on a model other than the author's.
