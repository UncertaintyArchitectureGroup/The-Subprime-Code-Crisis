# Issue #236: five small rule fixes and the script for the labellers' copies — independent review 3 (the check of the corrections after round 2)

**Outcome: Corrections required.**

- **Round 2:** every finding of both parts is corrected for the inputs those reports gave.
- **Part A:** the texts are applied word for word.
- **Rule files:** unchanged since `fff90bc`.
- **Numbers:** every number of the record that I recomputed is right.
- **Real files:** the tool stops on no real record, and no field of one is cut or missed.
- **What remains:** six material findings, all in the tool, its documentation and matching sentences of the record. None shows on a file the repository has today. I ran small code fixes for M1 to M5 in a copy. M6 is text only.

- **Reviewer:** independent-reviewer role, model `claude-opus-5-6`, a **Claude-family model**. **Author:** `claude-fable-5-2`, also Claude-family.
- **Date (UTC):** 2026-12-28.
- **Head:** `76f23b9427d7a015c07bf197d3c3e725de9864f9`. **Base:** `066d32de83259826c1f8b2527c1e1d9f15c1d9e6`. **Compared with:** `fff90bc`.
- **Scope:** the corrections of both parts of round 2, everything changed since `fff90bc`, and the tool as a whole.

## Start-of-work declaration

Role: independent-reviewer, read-only. Issue #236, live plan #143. Substantive method and tool change; no source's use or status is in scope.

- **Read in full:** `AGENTS.md`, the role file, both skills, `governance/independent-review.md`, *After a rule change*, the two named sections of `templates.md`, both round-2 reports, the implementation record, the tool, `derived_verdict.py`, the three pre-registration records, the task's `README.txt`, `fuzz_all.py`, `fuzz_fields.py`, `timing.py`, `md5.py`.
- **Read in part:** `DOCTRINE.md` (first 150 lines); the round-1 part B report (first 200 lines); the tests (about half, including most of those named below); `mutate5.py` (its first part); the body of #236 and `memory.md` (the passages that changed).
- **Not read:** `GLOSSARY.md`, `evidence/README.md`, the round-1 part A report, `mutate3.py`. `evidence/SOURCES.md` was used by script only.

## Commands and results

| Command | Result |
| --- | --- |
| `python3.11`, `3.12`, `3.13 -m unittest tests.test_labelling_copies` | 87 tests OK on each |
| `unittest discover` | head 458 OK; base (from `git archive`) 371 OK |
| `tools.repository_validator`, `tools.evidence_state_check` | passed |
| RI `verify` | fresh |
| Repository Gate against the base | passed |

- The hash over all worktree files is `d9707dfc…` before and after, and `git status` is clean.
- The gate run left an ignored `tools/__pycache__/repository_gate.cpython-313.pyc`, which I removed.
- Scratch work is in `/tmp/rv3opus`. The copy with the tried fixes is `/tmp/rv3opus/proto`.

## Material findings

"Record" below means the ten fields as `- Name: x.` items, then `## Other`, then the text shown.

### M1. A paragraph field is cut at a wrapped line such as "2. ```", and the rest of it can be removed (promise ii)

```
Falsifier: the volume falls
2. ``` by a fifth
and more of the size
```

- **What happens:** removing `and more of the size` gives status 0 and a copy with `[passage removed]` in its place. `3) ~~~ …` does the same, also when quoted or indented by up to three spaces.
- **Markdown:** cmark-gfm and commonmark render all three lines as one paragraph, because a list number other than 1 cannot interrupt a paragraph.
- **Cause:** line 1441, `begins = "block" if opens[end] else …`. `_FENCE_OPEN` accepts a fence behind any list number.
- **False sentences:**
  - Documentation: "so are … a line that begins like a list number other than 1", and "After a bulleted field a line that begins like a list number other than 1 ends it only where that line begins a field". After a bulleted field, `2. ~~~` ends the field with status 0.
  - Record: the row M1 under *After round 2* says the same, and the row M2 says "at every other line … the tool stops".
- The version of round 2 had this fault too.

**Fix (ran it):**
```python
begins = "block" if opens[end] and not _ITEM.match(body) else _begins(body.strip(_WS))
```
- Both inputs then end with status 2, and the false sentences become true.
- Add as tests: the input above, `2. ~~~ …`, and `- Falsifier: x.` followed by `2. ~~~`.

### M2. A field is read where Markdown has code, under a list mark that has only white space after it (promise iii)

There is one space after the first hyphen:
```
- 

    - Falsifier: the row of P-2026-01 reads `Weakens` / `Strong`.
```

- **What happens:** status 0, a copy, and `in a field: Weakens, Strong (Falsifier)`.
- **Markdown:** both parsers give an empty list item and then a code block.
- **The same result:** `1. ` in place of the hyphen; `Some text` / `- ` / `    - Falsifier: …` (a heading, then code); `-   ` / `      - Falsifier: …`.
- **Cause:** `nested()` (lines 1088-1117) takes a mark followed only by white space as an item with text. Without the trailing space the tool stops, as it should.
- The author's generator strips that trailing space, so its runs could not show this.
- The version of round 2 had this fault too.

**Fix (ran it):** in `nested()`, before the test of `above.group("space")`:
```python
if not body[above.end():].strip(_WS):
    return False  # a list mark without text: its item may be empty, or may be no item
```
- Every input then ends with status 2.
- Documentation, first bullet on list marks: after "begins a list item whose text begins", add "on that line".
- Add the four inputs as tests.

### M3. The tool can run for hours on a rule written with two spaces between its marks (brought in by a correction)

`_DEEP_OPEN` (line 536) has `[ \t]+[ \t>]*` inside a repeated group, so each gap of two or more spaces can be matched in several ways. It is tried on every line of a record outside the fields.

| Line in a record | Time for `_scan_fields` |
| --- | --- |
| `*  ` 20, 22 and 26 times | 0.19 s, 0.75 s, 12 s (doubles with each mark) |
| `-   ` (three spaces) 14 times | 0.76 s |
| `- ` and 16,000 spaces | 5.6 s |

At that rate about 35 marks take more than an hour.

**False sentences in the record:** "Each line of a record is read once, so the time grows in step with the length of the record" (*Beyond the findings*), and the opening of **Time**.

**Fix (ran it; the same language is matched, 16,000 spaces take 0.003 s):** in `_DEEP_OPEN`, replace `[ \t]+[ \t>]*)+` with `[ \t][ \t>]*)+`. Add a test with a line of 40 marks two spaces apart. The two sentences then need no change.

### M4. A bar after two backslashes ends a cell in the tool and not on GitHub (promise iii); a test asserts the wrong reading

```
| Card | Direction |
| - | - |
| x \\| | Context |
```

- **What happens:** this brief gives status 0 and a copy, and lists nothing. With `| x \\| y | Context |` and `y |` removed, the result is the same.
- **Markdown:** cmark-gfm and markdown-it both put `Context` under `Direction`, because in a table any backslash directly before a bar escapes it.
- **In a record:** `| a \\| b |` over `| - | - |` is no table on GitHub, but the tool reads a field in a row under it. A label there passes as in a field.
- **Places:**
  - tool, lines 543-545
  - `test_the_cells_under_a_label_column_are_found`, line 608: "Two backslashes are a backslash that escapes nothing"
  - record, line 183: "A bar that follows an escaped backslash ends a cell; before, such a cell under `Direction` passed"
- No file under `evidence/` has `\\|`.

**Fix (ran it):**
- Tool: `_BAR = re.compile(r"(?<!\\)(\|)")`, with the comment "A bar ends a cell unless a backslash stands directly before it, as GitHub reads a table."
- Only that one test then fails. Change its expectation to `[("Mixed", "Direction")]`, correct its comment, and add the input above.
- Record, line 183: "Round 1's correction made a bar after two backslashes end a cell; GitHub reads it as part of the cell, and the check after round 2 had this changed back."

### M5. With standard output closed, the copies are written without a report and the status is 0

- **Input:** `python3 tools/labelling_copies.py l.toml --root … --out X --json >&-`
- **What happens:** status 0, the copies stay, and nothing is printed. Python sets `sys.stdout` to `None`, and `print` then does nothing.
- **Why it matters:** this is round 2's M5 in one more form. The documentation says that where the report cannot be printed "the copies are removed again … and the status is 3".
- **A related case:** with standard error closed and the output on `/dev/full`, the status is 1, which should mean only "a label is left". No copy stays.

**Fix (first part run):**
- Before `write_copies`:
```python
if sys.stdout is None:
    raise OSError("the standard output is closed, so the report cannot be printed")
```
- For the second case, print to `sys.stderr` only where it is not `None`.
- Add a test that runs the tool with its standard output closed.

### M6. "A field written in a form this tool does not read would show in the same way" is false (tool, lines 244-248)

The summary compares only the ten core names, and only their counts.

- **Input:** `- - Settings and comparison period: one firm, a fifth.` with `one firm, a fifth.` removed gives status 0 and no note. `- - Falsifier: …` beside the ten gives no note either.
- **An occurrence field that is missed is never named,** in the summary or in the JSON.
- **Plausible case:** a template label that wraps before its colon. `- Exposure or intervention (defined independently of` / `  the outcome): …` is not read as a field and is not listed, and its text can be removed.

**Fix (text only).** Replace "and a field written in a form this tool does not read would show in the same way" with: "a field written in a form this tool does not read shows only where one of the ten names is then found fewer times than another. The summary does not say which of the five further names of an occurrence part are not found."

In the sentence on other forms, extend the bracket: "a dash in place of the colon, no colon on the line (also where the label wraps before it), a check box, a second list mark or a quotation behind the list mark, a heading, a tag, the name as a link".

**What has to be done before use on the two HUM-3 records and the 29 briefs.**

| Finding | Before step 4? | A limit instead? |
| --- | --- | --- |
| M1, M2 | Correct first: step 4 adds text to these records | Would be enough while no record has the form |
| M3 | Correct first: one line | Would be enough; the run hangs and writes nothing |
| M4 | Correct first: one line and one test | Would be enough; no brief has the form |
| M5 | Can wait if the report is always kept | Would be enough |
| M6 | Change the sentence with the others | It is itself a sentence about limits |

If any is kept as a limit, the false sentences named above still have to change.

## Non-material points

1. **`neighbour` in other markup.** `<code>neighbour</code>` and `**neighbour**` pass unlisted. No real file has a code written so. Add to the limits: "the code `neighbour` in other marks than backticks".
2. **GitHub alerts.** In `> [!NOTE]` / `> Falsifier: x`, GitHub's site shows the second line as a paragraph of its own (from general knowledge; the parsers here do not cover alerts). The tool lists it as no field. Add to the limits: "a line under an alert mark such as `[!NOTE]`".
3. **A blank quoted line after a tab.** `> a` / `>`-tab-`b` / `>` / `> Falsifier: x` stops, although the text calls a line that is blank in its quotation a blank line. Add to the bullet on tabs: "also before a line that is blank only in its quotation".
4. **A message that misleads.** After `- Falsifier: x` a line `</details>` gets the advice "indent it under the field, or put a blank line before it". Only the second is right there. Say "put a blank line before it, or, where it belongs to the field, indent it under the field".
5. **Behaviours without a test** (item 8). Add one case for each of:
   - a link definition followed by a blank quoted line
   - `[a\]b` before a field name
   - a byte order mark in the middle of a record
   - `- - ~~~` with a backtick after it
   - `>   > ` followed by `> > `
6. **A misplaced block of assertions.** The second half of `test_a_long_run_of_white_space…` tests column headings, not time. Move it to the test on cells.

## What was checked, by item

### 1. Part A of round 2

A script compared each exact text of the report with the three places.

| Finding | Record | `memory.md` | Body of #236 |
| --- | --- | --- | --- |
| F1 | word for word | not asked | not asked |
| N1 | word for word, with the "will not start" sentence | the clause, word for word | the clause, word for word |
| N2, N3, N4, N5, N7, N8 | word for word | not asked | not asked |
| N6 | both sentences | not asked | second sentence in step 4 |

"Have to be settled" and "checked by a third model" remain only in the table that quotes the findings. The table's "Each fix is the reviewer's text" is true.

### 2. Part B of round 2

I built and ran every input.

| Finding | Result at head | Difference from the fix | Test that would fail |
| --- | --- | --- | --- |
| M1 | both inputs status 2 | stated; my M1 is a further form | `test_a_line_that_begins_like_a_list_number_continues_a_paragraph_only` |
| M2 | fence, table, comment, heading: 2. Rules, bare hyphen, paragraph with `---`: 1 | stated; sound and safer. Cost: item 3 | `test_a_field_item_ends_at_what_plainly_ends_it…` |
| M3 | both status 2 | stated, sound | `test_a_field_paragraph_ends_as_markdown_ends_a_paragraph` |
| M4 | all four status 1 | stated, sound. Two more places on the files of step 4, as said | `test_the_reason_code_neighbour_is_found…` |
| M5 | full device, ASCII output, closed pipe: 3, no copy. An interrupt while printing: no copy | stated, sound; my M5 remains | `test_copies_do_not_stay…`, `test_a_reader_that_has_gone_away…` |
| M6 (a) | both status 0, not listed | as the fix | not applicable (wording) |
| M6 (b) | 35 of 35 caught, by the given output | none | the tests themselves |
| Note 1 | status 0 | named as a limit | none |
| Note 2 | status 1, three labels | stated, sound | `test_a_label_in_emphasis_marks_made_of_underscores_is_found` |
| Note 3 | both status 2 | stated, sound | `test_a_passage_that_takes_part_of_a_label_is_refused` |
| Notes 4, 5 | status 0 for note 4 | named as limits | none needed |
| Note 6 | status 1 | stated, sound | `test_a_field_item_ends…` |
| Note 7 | status 2, right message | none | `test_the_directory_in_which_the_copies_are_first_written…` |
| Note 8 | a termination signal while printing leaves the copies, as documented | none | the `KeyboardInterrupt` cases |
| Note 9 | after an item 2, after a paragraph 0; deep list 2 | stated, sound | the list-number test; `test_a_record_whose_fields_cannot_be_told…` |
| Note 10 | 0.13 s | stated | `test_a_long_run_of_white_space…` |
| Notes 11, 13 | listed | none | `test_words_of_direction…` covers note 11; I did not look up the test for note 13 |
| Note 12 | status 2 | none | `test_one_of_check_and_out_is_required` |

### 3. The three promises

I wrote two generators of my own (lines the author's lack: marks with trailing spaces, fences behind numbers, footnotes, odd bars) and compared the tool with cmark-gfm.

- **At head:** 240,000 mixed records (I read the output of two of the four sets), 300,000 aimed at blocks, and 300,000 aimed at tables. The real differences are M1, M2 and M4. The rest were artefacts of my reading of the parser's output: a line of one backslash, a footnote defined twice, a bullet inside a code block.
- **With the fixes for M1 to M3:** 480,000 mixed records, no real difference. **With M4 as well:** 450,000 table records, none.
- **Promise (i):** no input broke it.

**What the stops cost.** These plausible forms stop although Markdown reads them without doubt:
- a wrapped line of a bulleted field that is not indented
- a table or `</details>` directly under a bulleted field
- a footnote directly under it
- a tab after the list mark
- `2. Falsifier: …` directly under a line of text (Markdown reads a wrapped line)
- a field directly under an underlined heading, a table, `<br>` or `<summary>`
- a field in a table without leading bars
- a field after a fence or a comment behind a list mark, however far below
- a nested item indented by four under a second paragraph of its parent

Each is cured by a blank line, an indentation or a leading bar. A field after `</summary>` and a blank line is read.

**The other new parts.** `neighbour`, underscores and the refusal of half a label work as documented.

### 4. Real files

| 114 files and 3 records | Round 2 | Head |
| --- | --- | --- |
| Headings | 1,722 | 1,722 |
| Cells under label columns | 412 | 412 |
| Labels | 825 | 827 |
| Running text | 740 | 740 |
| Fields | 60 / 30 / 15 | the same names and lines |

- The two new labels are the word `neighbour` between two code spans: line 1027 of the P-2026-12 brief and line 33 of the occurrence record, inside a field. Both are the intended effect of M4.
- `not_fields` is empty for all three records, before and now.
- Every field begins and ends where cmark-gfm's list item does.
- One line begins with a field name without being a field: line 38 of the occurrence record, the heading `## Sibling measures`. The trial list names that section.

### 5. Documentation against the code

- **False:** the sentences in M1, M5 and M6.
- **Incomplete:** M2; points 1 to 3.
- The limits named under "What the tool cannot do" behave as stated in the cases I ran.

### 6. The record

- **Recomputed, all right:**
  - 87, 458 and 371 tests on the versions named; 60, 30, 10 and 5 fields
  - the trial: 29 briefs, 812 labels, 803 on 452 lines, at least 7, 107 in P-2026-12, 9 on 3 lines, 531 / 241 / 40, 24 briefs with such a column, 99 label words in 95 cells, 713 places, 15 in fields, 97 in running text
  - 827 labels and 740 places overall
  - what each input of round 2 gives
- **Checked against the given outputs only, all agree:**
  - 1,320,000 records in 16 sets (243,447 fields, 1,030,514 stops, 83 for `markdown-it` alone) and 480,000 in 8 sets
  - the comparisons with earlier versions, and the patterns
  - 477 changes with 474 caught, one timeout and two survivors
  - 37 and 34 of 49; 35 of 35; 28 / 19 / 25 of 72; 47 inputs with 23 stops
- **Repeated in part:** the author's two generators on new seeds (105,000 and 30,000 records, the same result), the timing script (at most 0.90 s), and 48 of the author's changes (all caught).
- **Not checked:** "91 passed" in the first run; how the 49 changes were carried over; the counts of the first version.
- **False:** the sentences in M1, M3 and M4.
- **The two tables** under *After round 2* leave out no finding and no note.
- **This check:** no statement calls it done or gives it an outcome.
- **The maintainer's decision** is marked as the author's account, and the checkpoint comment (posted 23:54:21Z, not edited) says the same. I cannot see the card.
- **Supporting files:** the changed sentences of `memory.md`, `CHANGELOG.md`, `.claude/README.md` and the work record agree with the tool. I found no rule, duty or status stated only there. `independent_review = "Corrections required"` is the true value at this head.

### 7. The rule text

`cmp` finds the three files byte for byte equal to `fff90bc`: `2d990844…`, `d178a9be…`, `add69eb2…`.

### 8. Tests

**For *Beyond the findings*:**

| Point | Test |
| --- | --- |
| where a field begins | `test_a_paragraph_begins_a_field_only…`, `test_a_list_item_begins_a_field…` |
| blocks and comments | `test_a_block_that_cannot_be_read_with_certainty…` |
| tables | `test_a_table_row_begins_a_field_only…` |
| characters | `test_a_record_with_characters…` |
| white space and cells | `test_the_cells_under_a_label_column_are_found` |
| time | `test_a_long_record_is_read…` (does not catch M3) |
| real records | `test_the_records_of_this_repository…` |

**My own changes:** 34 applied (one more did not match the text) and 20 were caught. The 14 that pass:

| Line | Change | Matters? |
| --- | --- | --- |
| 536 | the fix for M3 | no test covers it |
| 1113 | the fix for M2 | no test covers it |
| 1441 | the fix for M1 | no test covers it |
| 517 | the escaped bracket in `_DEFINITION` dropped | minor (point 5) |
| 447 | a byte order mark refused anywhere | minor |
| 804 | the place of a further quotation mark loosened | minor |
| 1515 | `- - ~~~` with a backtick no longer a doubt | minor |
| 1069, 1071 | a blank quoted line asked before a tab, or before a definition | minor |
| 1194 | the end of an HTML block searched from the start of the line | the inputs I tried still stop |
| 1034, 1239, 1468, 1668 | a shortcut or a doubled condition removed | no effect by my reading |

The 20 caught changes, by line: 447, 545 (the fix for M4), 694, 904 (two), 931, 1113, 1126, 1165, 1236, 1283, 1442, 1456, 1520, 1668, 1800, 1985, 2021, 2121, 2139.

- **A test that asserts something false:** the one in M4.
- **Environment:** the case of `PYTHONUNBUFFERED` is closed, as the record says. The time tests have limits of seconds.
- **Files of the repository:** the tests that read them say so.

### 9. The code

Bugs are M1 to M5. I found no other slow pattern and no unreachable code. Nothing fails on 3.11 to 3.13.

### 10. Runs

See *Commands and results*.

## Matters for the maintainer

1. **How to go on.** This is a further `Corrections required`, so what remains is the maintainer's to decide: correct, accept with recorded limits, or stop. My position is to correct M1 to M6. The code changes for M1 to M4 are about five lines and give no difference on the 117 real files. With them the only test that fails is the one that asserts the wrong reading in M4.
2. **How the correction is checked.** A small check would do: the inputs above, the suite, and one run of the generators with marks that keep their trailing space and with fences behind list numbers.
3. **The four choices of the script** stay open. The stops are the right side to err on, and their cost is a small edit to a new entry.
4. **The three replacement texts** still wait for an answer.

## Limits of this review

- I am a Claude-family model, like the author. This is no model-diversity check.
- My model wrote part A of round 1 and part B of round 2, in other sessions. I have none of their notes. M1 and M2 stood in the version that part B of round 2 read, and that report did not name them.
- My generators cover the forms I thought of. The partial reads are listed above.
- I did not read the 29 briefs for directions stated in other words.
- How GitHub's site renders a text was judged by cmark-gfm, not on the site.

## Independent review record

- Primary agent or reviewer: `claude-fable-5-2` (hypothesis-steward)
- Independent reviewer: this session, independent-reviewer role
- Reviewer model ID and session: `claude-opus-5-6`; a subagent session with no ID exposed to me
- Access to the author's notes or session: none, apart from the scripts and outputs given as data
- Flow reviewed: substantive change under #236 (rule text and new tool); the check after round 2
- Materials independently checked: as listed above
- Originals opened by the reviewer: none; no source use changes
- Numbers recomputed: `/tmp/rv3opus/real.py`, `mdcmp.py`, `r2.py`, `mut.py`, `fz/*.py`
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not applicable
- Full-check scope and sampled uses by location: the whole tool and every correction; no sampling
- Review round: 3 (the check that the maintainer asked for)
- verification_id confirmed by this review: none
- Model-diversity check for the cluster: not applicable; no verdict is merged
- Outcome: Corrections required
- Discrepancies found: M1 to M6; non-material points 1 to 6
- Corrections completed: none (read-only)
- Human decision required: yes, how to proceed with M1 to M6
- Review date: 2026-12-28

## Outcome

**Corrections required**
