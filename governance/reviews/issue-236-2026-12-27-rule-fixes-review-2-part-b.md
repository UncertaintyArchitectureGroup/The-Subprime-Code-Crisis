# Issue #236: five small rule fixes and the script for the labellers' copies — independent review 2, part B (the script and its tests: check of the corrections)

- **Reviewer:** independent reviewer (role `.claude/agents/independent-reviewer.md`), model `claude-opus-5-6`. I am a Claude-family model.
- **Author:** `claude-fable-5-2`. **Date:** 2026-12-27.
- **Reviewed head:** `fff90bc5cf85be6326ffc1ed3283858f80e23095`. **Base:** `066d32de83259826c1f8b2527c1e1d9f15c1d9e6`.
- **Scope:** part B of round 2: `tools/labelling_copies.py`, `tests/test_labelling_copies.py`, the tool's documentation, and the parts of the implementation record named in the task.

**Outcome: Corrections required.**

- All nine material findings of round 1 are corrected for the inputs that report gave.
- Every number in the record that I could recompute is right.
- On the real files the tool finds what it should. No field of a real record is cut or missed.
- What remains is six material findings. Each shows only on forms that no file of the repository has today, or on how the tool is run. M1 to M3 concern the records to which step 4 will add entries.

## Start-of-work declaration

Role: independent-reviewer, read-only. Active issue #236. Substantive change; no source's use or status is in scope.

- **Read in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, both skills, `governance/independent-review.md`, the two named sections of `hypothesis-evaluation.md`, the named `templates.md` sections, the tool, the tests, `derived_verdict.py`, the round-1 report, the implementation record, the three pre-registration records, and the author's two scripts.
- **Read in part:** `evidence_matrix.py` (its lists).
- **Not read in full:** `evidence/README.md`, `evidence/SOURCES.md` (used by script for paths).

## Commands and results

| Command | Result |
| --- | --- |
| `python3.11`, `3.12`, `3.13 -m unittest tests.test_labelling_copies` | 70 tests OK on each |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | head 441 OK; base (from `git archive`) 371 OK |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| Repository Gate against the base | passed |
| RI `verify` | fresh |

- `git status` was clean before and after.
- The hash over all worktree files is `b1ca4807…` before and after. The gate run had left an ignored `tools/__pycache__/repository_gate.cpython-313.pyc`, which I removed.
- Scratch work is in `/tmp/rvscratch2b`.
- As a yardstick for "as Markdown reads it" I used three parsers there: `cmarkgfm` (GitHub's), `commonmark` and `markdown-it-py`.

## Material findings

"Record" below means a file under `governance/reviews/` with the ten fields as `- Name: x.` items. The text shown replaces the Falsifier item unless stated. The list names the file and removes nothing unless stated. The command was `python3 -B tools/labelling_copies.py l.toml --root <repo> --out <dir>`.

### M1. A numbered item after a bulleted field is taken into the field, and the documentation gives a false reason

**Input 1**
```
1. Part one
   - Falsifier: stable volume.
2. The row of P-2026-01 was `Weakens` / `Strong`.
```
(added under `## Other`)

**Input 2**
```
- Falsifier: as computed:
2. The row of P-2026-01 reads `Weakens` / `Strong`.
```

Both end with status 0, the copy is written, and the report says `in a field: Weakens, Strong (Falsifier)`.

Lines 92-96 say: "elsewhere it is a wrapped line, as Markdown reads it (so a numbered item of an outer list that follows a bulleted field nested in that list is read as part of the field)". This is false for a bulleted field.
- `cmarkgfm` and `commonmark` render `- Prediction: the volume rises over month` / `12. The size is a fifth.` as a bulleted list followed by `<ol start="12">`.
- The same parsers render input 1 as an item "2." of the outer list.
- The statement is true only for a field that is a paragraph.
- The comment at lines 697-699 has the same fault, and so has the name of `test_a_line_that_begins_like_a_list_number_is_read_as_markdown_reads_it`.

Round 1's own fix asked for this reading. That protects a badly wrapped field, but it lets a label through in the outer-list form.

**Fix: do not guess, stop.** The three real records have no such line, so this costs nothing.
- In `_field_end`, take the case where the field is a bulleted item and a line at its depth or above begins with a number that is not 1 and does not begin a field.
- Raise `ListError` there: "line N begins like a list number directly after the bulleted field '<name>'; it cannot be told whether it continues the field".
- Replace the sentence in lines 92-96 with: "A line that begins like a list number is that next item after a numbered field, where the number is 1, or where it begins a field. After a field that is a paragraph any other such line is a wrapped line. After a bulleted field Markdown begins a new list there, but the line may be meant as a wrapped one, so the run stops with status 2."
- Add the cause to the status-2 list.
- Change the comment, the test (both inputs give status 2) and its name, and the record: line 67 and the M1 row.

I did not run this fix.

### M2. A field runs on past a block that ends it, and the labels after it pass

Lines 86-92 say that "a wrapped line without indentation" belongs to the field. Only a line that follows a line of text is a wrapped one. `_field_end` (lines 692-707) takes any line. Each input below ends with status 0, a copy, and both labels reported "in a field". The parsers named above place the last line outside the item.

```
- Falsifier: as computed:
  ```
  ratio
  ```
The row of P-2026-01 reads `Weakens` / `Strong`.
```

The result is the same when the fenced block is replaced by any of these:
- a blank line and an indented table;
- `  <!-- note -->`;
- `  ## Part`;
- a line `---`, `***` or `___`;
- a line `-` alone, with the row's sentence indented under it (the next item of the list).

It is also the same for a paragraph field followed by `---`.

**Fix.** Tested in a copy: all 70 tests pass, the real files give identical results, and every input above then ends with status 1.
```python
_RULE = re.compile(r"[ \t]*(?:(?:-[ \t]*){3,}|(?:\*[ \t]*){3,}|(?:_[ \t]*){3,}|[-*+][ \t]*)$")
```
In `_field_end`, before `item = _ITEM.match(body)`:
```python
        if _RULE.match(body.rstrip("\r\n")) or blocks[end - 1] or _NEXT_UNIT.match(lines[end - 1]):
            break
```
- In the documentation, after "so does a wrapped line without indentation", add: "where the line before it is a line of text".
- In the sentence on what ends either kind, add: "a rule (three or more hyphens, asterisks or underscores) and a list mark without text".
- Add the inputs as tests.

### M3. Part of a paragraph field can be removed after a deeply indented `#` or bar

```

Falsifier: the volume falls, see issue
    # 236 for the size of a fifth.

```
- Removing `for the size of a fifth.` ends with status 0, and the field's text is gone. A second line `    | x | absolute value.` behaves the same.
- In Markdown a line indented by four or more spaces continues the paragraph.
- The documentation says that an indented heading "is not read as a heading", but `_NEXT_UNIT` reads it as one here.

**Fix** (tested with M2, same results; both inputs then give status 2):
- Before the loop add `margin = _indent(_unquoted(lines[index]))`.
- In line 692 replace `_NEXT_UNIT.match(lines[end])` with `(_NEXT_UNIT.match(body) and _indent(body) <= margin + 3)`.
- Add to the documentation, in the paragraph on where a field ends: "a `#` or a bar indented by four or more characters beyond the field's line does not end it".
- Add both inputs as tests.

### M4. The code `neighbour` is missed where a stray backtick stands in an earlier block

Each input is a brief. Each ends with status 0 and a copy, and lists nothing:
```
- A stray ` mark.
- It stays `ALT-3, neighbour` as before.
```
```
| Note | Code |
| --- | --- |
| a stray ` mark | x |
| y | `ALT-3, neighbour` |
```
```
## A ` heading
It stays `ALT-3, neighbour`.
```
```
A stray \` mark and `ALT-3, neighbour` here.
```

- Lines 122-124 promise "inside a code span as Markdown pairs its marks". Markdown pairs marks within one item, cell or heading, and an escaped backtick opens nothing. `_CODE_SPAN` ends a span only at a blank line.
- The playbook allows either order ("the ID of each rival … and `neighbour`"). Every file of the repository puts `neighbour` first, so nothing is missed today.

**Fix** (tested with M2 and M3: 70 tests pass, no difference on the real files):
- Begin `_CODE_SPAN` with ``(?<![`\\])`` in place of ``(?<!`)``.
- In `neighbour_hits`, also run `_CODE_SPAN` over each line by itself and, in a table row, over each cell of `_cells(line)`, and add what it finds.
- Add the four inputs as tests.

### M5. Copies are written while the status is 3 (promise iii; two false statements)

`main` writes the copies (line 1239) and then prints the report (line 1240). When the printing fails, the copies stay. All of these leave the full set of copies in `--out` and end with status 3:

| Run | Error |
| --- | --- |
| `… --out X --json \| head -1` with a long report | `BrokenPipeError` |
| `PYTHONIOENCODING=ascii … --out X --json` with a dash in an excerpt | `UnicodeEncodeError` |
| `… --out X --json > /dev/full` | `OSError` |

These statements are false:
- "No copy is written unless the status is 0" (lines 202-203);
- "so a failure leaves none behind" (line 181);
- the same clause in line 75 of the record.

The labelling record needs this report, so a copy set without one matters.

**Fix:**
- Build the text of the report before `write_copies`.
- After it, run `print(text, flush=True)` inside a `try`. On any exception remove the directory just written and raise again. The status stays 3.
- Add a test with a `stdout` whose `write` raises.

I did not run this fix.

### M6. "The report lists every such line" is false, and stated behaviours have no test

**(a) The false statement.** A line that begins with a field name but has no colon or bar in the forms read is not listed. These two give an empty `not_fields`:
- a wrapped line `  Falsifier that is wrapped, no colon`;
- an item `- **Falsifier** — the volume falls by a fifth.`

In the second, `falls by a fifth.` can be removed with status 0 and no note.

The places are lines 85-86 of the tool, and lines 66, 76 and 153 of the record.

**Fix:**
- Tool: "the report lists under `not_fields` every such line that has the colon or the bar in one of the forms above; a line that begins with a field name in another form (a dash, no colon, a check box, a link) is neither a field nor listed".
- Record: the same limit in lines 66, 76 and 153.

**(b) Stated behaviours that no test catches.** Each change below passes all 70 tests.

| Line | Change | Stated behaviour lost | Test to add |
| --- | --- | --- | --- |
| 319, 326 | list marks `[-*+]` → `[-]`, `[-*]`, `[-+]` | a field behind `*` or `+`; such an item ends a field | the forms `* Comparator:` and `+ Comparator:`, each also as the item after a field |
| 319, 322 | emphasis `[*_`]` → `[*]`; `[*_`?]` → `[*]` | a name in underscores or backticks | `- _Comparator_:`, ``- `Comparator`:`` |
| 322 | `[^\n]*?[:\|]` → `[^\n]*?[:]` | the bar after words that go on from the name | `\| Comparator, source \| x \|` |
| 336, 338, 339 | `>` taken out of `_COMMENT_START`, `_ROW`, `_DELIMITER` | comments and tables in a quotation | a quoted table with `Context` under `Direction`; a heading in a quoted comment |
| 329 | `(?:[ \t]\|$)` → `[ \t]` | a heading without text ends a field | a field followed by `##` |
| 372, 374, 378, 379 | fewer forms: `supporting`; `might`, `would`, `could`, `can`, `do`, `did`, `will`, `should`; `weakened`, `weakening`; `contradicted`, `contradicting`, `contradictions`, `contradictory` | the listed forms | one sentence with every form |
| 363, 364 | `Open` in underscores; `remain`, `stay` | the listed forms | `_Open_`; "remain Open" |
| 1109 | the total of `prose` set to 0 | the count in the summary | assert the third summary line |

## Non-material points

1. **A `#` line in an HTML block ends a named section early.**
   - Input: `## Cards` / `<div>` / `## old` / `</div>` / `REV-1 gains`, or `# in pre` inside `<pre>`. The rest of the section stays, with status 0.
   - No real file has this. Naming it is enough.
   - Add to "What the tool cannot do": "A line that begins with `#` inside an HTML block other than a comment is read as a heading and ends a named section."
2. **Labels in underscore emphasis are not found.**
   - `_Weakens_`, `__Strong__` and `_Not informative_` pass with status 0 and are not listed. The definition in lines 121-122 implies it, but the limits do not say it. No real file has one.
   - **Fix:** add "a label in emphasis marks made of underscores" to the limits. Or drop `_` from the edge test where the underscores close on both sides.
3. **Half a label can be left.**
   - Removing `imprecise` from `null-imprecise` leaves `null-[passage removed]`. Removing `distinguish` leaves `Cannot [passage removed]`. Both end with status 0.
   - **Fix:** add to the limits "a passage that removes part of a label leaves the rest, which is not found".
4. **Other header forms not read:** `<b>Direction</b>`, `1. Direction`, and a table that begins on the line of a list mark. **Fix:** add them to the sentence on tables in the limits.
5. **Two limits stand in the record only:** a hypothesis ID given as a blocking reason, and the certainty levels outside a `Certainty` column. The author of a list reads the documentation, so add line 82 of the record to it.
6. **A sibling item indented by one space counts as part of the field** (`- Falsifier: x.` / ` - Note: … Weakens`). The rule on indentation implies it. **Fix:** add "also by one space, where Markdown begins a new item" to line 89.
7. **A misleading message.** With a repository directory named `copies.partial` and `--out …/copies`, the message says the repository "is in the way … remove it first". **Fix:** refuse first, with "the copies go to a directory outside the repository", when `staging` is the repository or lies in it.
8. **An interrupted run** leaves the `.partial` directory. **Fix:** say so after "a failure leaves none behind".
9. **Two inputs end with status 3 that should end with 2 or be read.**
   - A number of more than 4,300 digits after a field: use `mark[:-1].lstrip("0") == "1"`.
   - A TOML list nested thousands deep: catch `RecursionError` in `read_list`.
10. **`_DELIMITER` is quadratic in white space:** 2.8 s for a line of 20,000 spaces under a table row. No brief has such a line. **Fix:** strip the line first.
11. **"in support of" is listed** by the tool but not named in lines 145-148 of the tool or line 74 of the record. **Fix:** add it to both.
12. **A usage error also ends with status 2** (argparse). **Fix:** add it to the list of causes.
13. **`**Not applicable**` in bold in a cell is not listed.** No real file has it. **Fix:** allow `[*_]*` before `Not`.

## What was checked, by item

**1. Round 1, M1 to M9.** I ran each input at head.

| Finding | Result at head | Difference from the reviewer's fix | Test that would fail |
| --- | --- | --- | --- |
| M1 | all three inputs status 2; gone | stated and sound, except as in M1 and M2 above | `test_what_is_indented_under_a_field_item_belongs_to_it`; `test_a_line_that_begins_like_a_list_number…` |
| M2 | status 2; gone | none | `test_a_field_name_is_read_in_any_letter_case` |
| M3 | status 1 for all, with a note; gone | stated, sound | `test_a_wrapped_line_that_begins_with_a_field_name_is_not_a_field` |
| M4a | status 1 for all; gone for these inputs | stated; see M4 above | the two `neighbour` tests |
| M4b | status 1; gone | stated, sound | `test_a_label_parted_by_a_line_break_in_a_quotation_is_found` |
| M5 | status 0, sections removed whole; gone | stated, sound | `test_a_section_runs_past_fenced_lines_and_comments` |
| M6 | status 2 on 3.11 and 3.13 for all three; gone | stated; status 3 is sound, but see M5 above | `test_a_path_that_cannot_be_used_gives_status_2_not_a_trace` |
| M7 | six tests present | stated | the author's script catches each change |
| M8 | 15 is right (13 and 2) | none | not applicable |
| M9 | listed | stated, sound | `test_every_verdict_of_the_validators_list_is_listed` |

**2. Round 1, notes 1 to 13, item 11 and the other survivors.**
- All are corrected as the table says.
- Items I ran myself: the symbolic link, the write failure under a file-size limit (nothing left), `version = 1.0`, the overlapping keep, and `Judgment`.
- The author's script or the attack inputs exercise the rest.
- Note 11 is a sentence and has no test. Note 13 has tests for the heading forms and the tab only.

**3. The three promises.** Broken by M1 to M5 and by non-material point 1. I also ran 40,000 random combinations of blocks under a bulleted field against `markdown-it-py`.
- In the tool as it stands, a line that Markdown places in the field was never left out of it. All differences were the other way.
- With the M2 and M3 fixes, the "outside" differences that I printed were all numbered lines (M1).
- 26 combinations then went the other way. All I printed have a bar row directly under an indented quotation or nested item, followed by an unindented line. No file has this form.

These held:
- fields in quotations; quotations under fields; blank quoted lines;
- fences with other marks and lengths;
- tables in quotations, in lists and with CRLF; escaped bars;
- a removed header or row;
- a removal that takes one backtick;
- `--out` through a link or into the repository.

A removal can raise a false `neighbour` alarm. That is safe.

**4. Real files** (114 and 3), compared with the version of round 1:

| | Round 1 | Head | Difference |
| --- | --- | --- | --- |
| Headings | 1,722 | 1,722 | none |
| Labels | 825 | 825 | none |
| Cells under label columns | 375 | 412 | 37 under `Judgment` in two briefs; intended (note 1) |
| Running text | 729 | 740 | 12 new, 1 gone |
| Fields | 60 / 30 / 15 | 60 / 30 / 15 | same names, same first and last lines |

- The 12 new places are 7 of "the support" or "some support" (note 2), 4 of `**Open**` (M9), and `Open` in the C2 record. That last one is the "gone" entry with a shorter span.
- Two fields have more than one line, both in the occurrence record: Outcome (17-22) and *Settings and comparison period* (32-33). Both are whole.
- No text that is not a field is taken for one. `not_fields` is empty for all three.
- The headings and the `neighbour` count (8) equal those of `markdown-it-py` in every file.

**5. Documentation against the code.**
- False: lines 92-96 (M1), 85-86 (M6), 122-123 (M4), 181 and 202-203 (M5).
- Incomplete: lines 86-92 (M2, M3).
- The limits named in "What the tool cannot do" behave as stated in the cases run, except the indented heading (M3).
- Limits not stated are non-material points 1 to 6.
- The statement that the field forms are those of the validator is true; the patterns agree.

**6. The record.** Recomputed with my own script; all of these match:
- 70, 441 and 371 tests; 60, 30, 10 and 5 fields.
- **Trial:** 29 briefs, 811 labels, 802 on 451 lines, minimum 7, 106 in P-2026-12, 9 on 3 lines; 530 / 241 / 40; 24 briefs with such a column; 99 label words in 95 cells, 712 places; 14 in fields, none in the 2026-12-17 record; 97 places in running text.
- **First version:** 57 files, 375 cells, 135 stopped, 92 listed (91 `Not applicable`), 148 passed (137 / 8 / 3); 15 briefs with "Strength if used".
- **Version of round 1:** 37 `Judgment` cells, 17 stopped, 20 listed.
- `Open`: 28 places, 5 listed.
- No underlined, indented or quoted heading, no tab and no byte order mark.
- `attack.py`: 72 inputs, 29 / 19 / 24, no trace.
- `mutate3.py`: 240 changes, 238 caught. The two that pass change no behaviour on this system, as said.

I could not check "Twenty-one changes first passed" or the earlier 72 changes. The table is true in every row except M3 ("every line", M6). The M1 row says "as the reviewer's fix has it", which is true, but the fix itself has the fault in M1 above.

**7. Tests.** I made 49 changes of one condition: 17 caught, 32 passed. They are in `/tmp/rvscratch2b/mymut.py`, with results in `mymut.out`.

*Passed and matter:* the 20 changes behind the table in M6(b).

*Passed, minor or without effect (line):*
- 293: `.strip()` added (no effect)
- 298: order of the label terms (no effect seen)
- 305: closing look-behind of a code span
- 384: a tab before `Not applicable`
- 450: the reason not stripped
- 675 and 682: a blank line that has a further quote mark
- 800: CRLF under a table header (works; no test)
- 906: `after` not cut to its width
- 913: `<` to `<=`, which would refuse a passage that only touches a field
- 915: the message names the field's first line in place of the passage's
- 965 and 973: message texts
- 1012: `copy_line` of a label in a field counted in the source
- 1240: `ensure_ascii`

*Caught (line):* 322 (two), 329, 334 (two), 380, 548, 579, 625, 951, 1085, 1107, 1108, 1126, 1157, 1203, 1205.

*Other points:*
- One test asserts something false: the list-number test of M1.
- Two tests read files of the repository (the template and the records). Both say so.
- M2 to M5 have no test.

**8. Code.** Bugs are M1 to M5 and points 7, 9 and 10. I found no unreachable code. Nothing fails on 3.11 to 3.13.

**9. The three choices.**
- **Whole-section removal:** described truly. The section of P-2026-12 begins at line 1009 and holds the rule 5 subsection at line 1094. Safer than at round 1, because the report shows the text and lines.
- **Sections as fields:** described truly, and safer. A section that holds a field, a title and nested sections are refused, and names and lines are printed.
- **A field name in a dated entry:** described truly for the line itself. It should add that everything the tool reads as the rest of that item is left too (M1, M2). It is safer than at round 1 for wrapped lines.

**10.** See *Commands and results*.

## Matters for the maintainer

1. This is the second `Corrections required` for part B. Under `governance/independent-review.md` the maintainer decides whether to correct, to accept with a recorded limit, or to stop.
   - My position: correct M1, M2, M3 and M5 before step 4, because it adds entries to these records and files the report.
   - M4 and M6 are small. If accepted as limits instead, the false sentences must still be changed.
2. The three choices of round 1 stay open. For the third: should a dated entry in the form of a field be left, or should such entries be written in another form? The second costs nothing in step 4.

## Limits of this review

- I tested the fixes for M2, M3 and M4 together in a copy. I did not run the fixes for M1, M5, M6 or the non-material points.
- I did not read the 29 briefs end to end for directions stated in other words. A pattern scan of them found "toward the premise" and "fits", which the record names as limits.
- Part A was not reviewed. No original source is in scope.

## Independent review

- Primary agent or reviewer: `claude-fable-5-2` (hypothesis-steward)
- Independent reviewer: this session, independent-reviewer role
- Reviewer model ID and session: `claude-opus-5-6`; a subagent session with no ID exposed to me
- Access to the author's notes or session: None, apart from the two scripts given as data
- Flow reviewed: substantive change under #236 (new tool), part B
- Materials independently checked: the tool, its tests and documentation, the record's parts in scope, the round-1 report, the three pre-registration records, and the evidence files as inputs
- Originals opened by the reviewer: none; no source use changes
- Numbers recomputed: scripts `trial.py`, `cmp.py`, `scan.py`, `su.py` in `/tmp/rvscratch2b`
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not applicable
- Full-check scope and sampled uses by location: the whole of part B
- Review round: 2
- verification_id confirmed by this review: none
- Model-diversity check for the cluster: Model-diversity check unavailable from this review (same model family)
- Outcome: Corrections required
- Discrepancies found: M1 to M6; non-material points 1 to 13
- Corrections completed: none
- Human decision required: how to proceed after two `Corrections required` outcomes; the three choices of round 1
- Review date: 2026-12-27

## Outcome

**Corrections required**

Files:
- `/tmp/rv236fix-tool-3/tools/labelling_copies.py`
- `/tmp/rv236fix-tool-3/tests/test_labelling_copies.py`
- `/tmp/rv236fix-tool-3/governance/reviews/issue-236-2026-12-27-rule-fixes-implementation.md`
- Reproduction: `/tmp/rvscratch2b/a1.py` to `a6.py` (with `h.py`), `md.py`, `fuzz.py`, `mymut.py`; the tested prototype of M2 to M4 is `/tmp/rvscratch2b/proto/tools/labelling_copies.py`
