# Issue #236: version 3 of the labelling rules — independent review 2 (the changes after review 1)

- **Reviewer:** independent reviewer role, `claude-sonnet-5-6`, a Claude-family model, in a clean subagent session of the coordinator.
- **Author:** `claude-fable-5-2`. Review 1 was by `claude-opus-5-6`.
- **Date:** 2026-12-27.
- **Heads and base:** reviewed head `e28f08a2270f263fed528849d7f640b7780205b8`. Review 1 read `d8d58d2`. Base `0d98eec418389a5b3e48ac1a97bf4c25233fb42c`.
- **Outcome: Confirmed.** It covers the delta `d8d58d2..e28f08a`; review 1 covers `d8d58d2`. There are no material findings and 7 non-material points. Points 1 and 2 are real code gaps that the delta left or introduced, and I recommend fixing them before merge. A fix would need its own delta check.

## Start-of-work declaration

- **Issue and plan:** #236; live plan #143. **Role:** `independent-reviewer`. **Flow:** governance and method change, with no source flow.
- **Source IDs in scope:** none. Evidence review: No. Integration audit: No. Content synchronization: Yes (item 5). Independent reviewer: this one. Substantive-change discussion: not triggered by the review.
- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `CONTRIBUTING.md`, the role file and both skills
  - `governance/independent-review.md`, `governance/work-records/README.md`
  - the named sections of `governance/hypothesis-evaluation.md` and `governance/templates.md`
  - review 1, the implementation record, the work record
  - `tools/rating_compare.py`, and the named functions and constants of the three validator files
  - the delta without the generated RI file. The `test_validator.py` diff was seen in two parts.

## Commands and results

| Command (worktree, `PYTHONDONTWRITEBYTECODE=1`) | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | fresh |
| `hypothesis_register.py check` | register matches |
| `unittest discover` at head | 371 tests, OK |
| `unittest discover` on an export of `0d98eec` | 352 tests, OK |
| `repository_gate.py ... --base 0d98eec --head HEAD` | passed |

The worktree was clean afterwards.

My scripts are in `/tmp/rv236v3-2-scratch`:
- `cmp.py`: the passages and the paragraph
- `p1.py`: record answers
- `p2.py`: wording check
- `p3.py`: repository fixtures
- `p4.py`: old against new on every `governance/**/*.md`
- `mut.py`: mutations and test counts
- `patch.py`: my proposed fixes

The approved comment 8116896154, as fetched, is at `/tmp/rv236v3-2-approved.md`.

## 1. The nine points of review 1

| # | Fix review 1 asked for (quoted, shortened) | What the delta does | Verdict | "Changes after review 1" |
| --- | --- | --- | --- | --- |
| 1 | "read the value to the end of its paragraph or list item, joining indented lines with a space. Accept `1.` as a list marker. Add a test." | Does this, and also accepts `2)` and table rows | Applied for the plain cases. Incomplete for nested items and some wrapped lines (point 2). It also drops the colon (point 3) | Overstated on "to the end of its ... list item" |
| 2 | "report `derived-verdict-record-invalid` ... Test both cases. The existing assertion ... then changes." | Does this, with a `path_exists` guard so a missing file is reported once | As written | True |
| 3 | Paragraph: "every prose sentence ... (not in headings or table cells)". Code: search `" ".join(visible_text(sentence).split())` | Both, literally | As written, but the written code fix introduces a miss (point 1) | True as to what was done |
| 4 | Add three duties to the "cannot check" list | Added | As written | True |
| 5 | Add a given sentence to item 4 of the record's differences | Added word for word | As written | True |
| 6 | Strip backticks in `items()` "and the same in `unknown_reasons`. Add a test." | Shared helper `reason_items`, with a test | As written | True |
| 7 | "assert the exact tuple, and add one case for each of the others"; new code comment | All done | As written | True |
| 8 | Two CHANGELOG sentences | Both replaced | As written | True |
| 9 | A sentence to add if points 1 and 2 were not fixed in code | Not added; item 5 rewritten | A different route. It holds except for the gap in point 2 | Partly: point 1 is not wholly fixed |

## 2. Code

**(a) Answer to "Written before assessing:".** `True` means the file is taken to say its results were seen.

| Input | New | Old | Agrees with the paragraph and docstring? |
| --- | --- | --- | --- |
| Template answer on one line; with emphasis | True | True (emphasis); True (template) | yes |
| Next line; wrapped; numbered list; table row; block quote over two lines; parentheses | True | False | yes |
| Another paragraph; next list item; mention inside a sentence on one line; field as a table column header | False | False | yes |
| Answer that denies ("no results already seen") | True | True | yes, stated |
| File with several parts, one retrospective | True | True | yes |
| Nested sub-list under the field | False | False | **no** (point 2) |
| Wrapped line beginning `#236` or `2025.` | False | False | **no** (point 2) |
| Sentence wrapped so a line begins "written before assessing, so none had results already seen" | True | False | **no, new false alarm** (point 3) |

I ran old and new on every `.md` file under `governance/`: no file changes result.

**(b) Unreadable records** (through `RepositoryValidator`):
- A non-UTF-8 file, a link that points outside and a `..` path to an existing outside file each give one `derived-verdict-record-invalid`.
- An absent file, a dangling link, a link loop, a directory and an absent `..` path each give one `derived-verdict-record-missing`.
- A malformed path gives one `record-invalid`.
- A causal part gives nothing, and its file is not read.
- With no reader, nothing is reported.

All correct.

**(c) Wording check.**
- The three new words and older words are now caught with emphasis, a doubled space, a non-breaking space or a link.
- It now also misses text the old code caught (point 1).
- New reports on text the old code accepted are contrived ones such as `be*cause`, or emphasised or code-marked forms of "with AI", which the code comment already says fail closed.
- The real register passes the validator, and none of its lines that contain "occurrence" contains `<`.
- The added `" ".join(...split())` is redundant, because `visible_text` already collapses white space.

**(d) `rating_compare.py --direction`.**
- Code marks on one side no longer give "reason differs".
- A trailing comma, an empty cell and a cell of two backticks are still reported as unknown `''`.
- ``` ` neighbour ` ``` is now accepted.
- Nothing that mattered and was reported before is now missed.

## 3. The validator paragraph

- **Approved passages.** All sixteen, (a) to (p), occur exactly once at head and at `d8d58d2`, and not at the base, white space aside.
- **Scope of the change.** The playbook before and after the paragraph is identical between `d8d58d2` and head.
- **Other files.** The delta does not touch `AGENTS.md`, `governance/templates.md` or anything under `.claude/`.
- **Nothing removed.** Nothing true was removed; the word-level diff shows only additions and rewordings.
- **True statements.** The new statements on "cannot be read", "prose sentence ... not in headings or table cells", the denial case and the three added "cannot check" duties are true.
- **Not wholly true.** "in the paragraph or list item of the field" (point 2) and "every prose sentence" (point 1, for sentences containing `<...>`).

## 4. Tests

- **Counts.** 12, 3 and 4 new tests by file against main, none removed; 371 in all and 352 on main. All correct. The delta itself adds one test in each file.
- **Old code.** Against the tools of `d8d58d2`, 6 head tests fail.
- **Mutations.** Removing any of these makes a test fail: multi-line reading, the blank-line stop, the numbered and table field, the parenthesis lead, case-insensitivity, the unreadable report, the `path_exists` guard, `visible_text`, the symlink check and the backtick comparison.
- **Untested.** Three stops can be removed with all tests still passing: next list item, heading, table row (point 4).

## 5. CHANGELOG and implementation record

- The changed CHANGELOG sentences are true against passages (g) and (n) and rule 6.
- The record claims no outcome for this review.
- The statements about review 1's outcome, the test counts and the tools are true.
- The exceptions are in points 2, 5 and 6.

## 6. M1 to M3

Leaving them out does not make the change false in a way that blocks merge. I agree with review 1 that they are not material.

- **M1.** This one is introduced by the change, since both the sixth code and the order are new. It can be read as the specific rule 5 governing the general order. It moves only the `null` count of the coherence line, which no rule reads.
- **M2.** The gap predates the change: at `0d98eec`, rule 7 already starts from "the best `Supports` row".
- **M3.** It is an unsaid interim state, not a contradiction. The validator passes HUM-3 as merged.

The record's account of the author's position is fair, except for one paraphrase of M2 (point 5).

## Material findings

None.

## Non-material points

**1. The wording check now misses attributions it caught before** (`tools/repository_validator/evidence_matrix.py`, `_relabelled_issues`). This is a regression from the delta. `visible_text` deletes anything matching `<[^>]+>`, including ordinary comparisons.
- *Failing input:* "In the COD-1 occurrence part the count (p<0.001) rose because of AI use, an effect of >10%." Head passes it; `d8d58d2` rejects it. The same happens with `<10 ... ->`.
- *Why not material:* it needs `<` before the word and `>` after it in one sentence, the register has no such sentence, and rule 9 still binds.
- *Exact fix:* search both forms.
```python
match = _ATTRIBUTION_RE.search(
    " ".join(sentence.split())
) or _ATTRIBUTION_RE.search(visible_text(sentence))
```
- Add the input above as a case in `test_the_three_words_added_in_version_3_are_rejected`.

**2. The record check does not read to the end of the list item** (`derived_verdict.py`, `_NEXT_UNIT_RE` and `record_says_results_seen`). A nested item is treated as the next item. So is a wrapped line starting `2025.`, and `#` matches without a following space.
- *Failing inputs* (both return `False` and pass the validator):
  - `- Written before assessing:\n  - retrospective: results already seen`
  - `- Written before assessing: no. Sources read for\n  #236; results already seen.`
- *Behaviour the fix must have:* stop at a blank line, a heading (`#{1,6}` followed by space or end of line), a table row, or a list item indented no deeper than the field's own. Keep deeper items, with their markers removed, and limit ordered markers to 1–3 digits. `patch.py` implements this; with it and fixes 1 and 3, all 371 tests and the validator pass.
- *If not fixed in code:* in the paragraph of `governance/hypothesis-evaluation.md`, after "or that answers it in another paragraph", add ", in a nested list item, or after a wrapped line that begins with `#` or with a number and a full stop,". Add the same to the docstring, to item 5 of the implementation record, and qualify "Point 1 applied in code".

**3. The colon is no longer required, which gives a new false alarm** (`_WRITTEN_BEFORE_RE`).
- *Failing input:* `- Comment: every entry below was\n  written before assessing, so none had results already seen.` Head returns `True`; `d8d58d2` returns `False`. The docstring names the field with its colon.
- *Exact fix:* `r"Written before assessing(?P<rest>[*_`?]*[ \t]*[:|].*)$"`. Add that input as a `False` case.

**4. Nothing tests where the answer ends.** The "next list item" case in `test_what_a_record_says_about_itself` passes even without the stop.
- *Exact fix:* add these `False` cases:
  - `"- Written before assessing: yes\n- Earlier reading: results already seen"`
  - `"Written before assessing: yes\n## Results already seen"`
  - `"| Written before assessing | yes |\n| Note | results already seen |"`

**5. M2 is paraphrased wrongly** (implementation record, "Not applied"). "no start of certainty to an occurrence part whose direction is not `Supports`" overstates it, because a `Mixed` part has `Supports` rows.
- *Exact fix:* "no start of certainty to an occurrence part that has no `Supports` row".

**6. The record's "cannot check" summary is now behind the rule text** (implementation record, "What the rules say the validator cannot check").
- *Exact fix:* add "that the labelling record lists every changed label and gives an answer for each measurement rival; that the independent reviewer confirmed the rows that need it; that the card reports a neighbour from a setting the label does not name;". After "does not call itself retrospective" add "in that field, or that answers it in another paragraph,".

**7. The work record still holds the placeholder `independent_review = "Review unavailable"`.**
- *Exact fix:* set it to the recorded outcome and file this report beside review 1 before merge. The implementation record says both hold it.

## Matters for the maintainer

M1 to M3 stand as review 1 wrote them, now or in a later change. Deciding them is not a condition of this outcome.

## Limits

- I am a Claude-family model, as are the author and reviewer 1, so this is no model-diversity check.
- The approved rule text contains sentences proposed by red-team reports of `claude-sonnet-5-6` and `claude-opus-5-6`. I share a model with the first.
- I cannot see the maintainer's decision cards; the approvals rest on the author's account.
- I did not re-review the whole change, check that review 1 was filed verbatim, or open any source, since no source use changes.
- The fixes proposed above were tried only in a scratch export.

## Independent review record

- Primary agent or reviewer: `claude-fable-5-2`
- Independent reviewer: `independent-reviewer` role
- Reviewer model ID and session: `claude-sonnet-5-6`, subagent session of 2026-12-27
- Access to the author's notes or session: none, apart from the task text
- Flow reviewed: governance and method change (#236)
- Materials independently checked: as listed above
- Originals opened by the reviewer: none; not applicable, no source use changed
- Numbers recomputed: 16 passages, 371 and 352 tests, 12 + 3 + 4 new tests, by script
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not applicable, no comparison changed
- Full-check scope and sampled uses: all changed code, tests and texts of the delta; no sampling
- Review round: 2
- verification_id confirmed by this review: none
- Model-diversity check for the cluster: not applicable; this change merges no verdict
- Outcome: Confirmed
- Discrepancies found: 7 non-material points
- Corrections completed: none at this head
- Human decision required: M1 to M3, now or later
- Review date: 2026-12-27

**Outcome: Confirmed**, for the delta `d8d58d2..e28f08a`.
