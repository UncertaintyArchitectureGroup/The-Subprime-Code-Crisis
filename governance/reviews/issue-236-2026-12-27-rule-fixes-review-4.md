# Issue #236: five small rule fixes and the script for the labellers' copies — independent review 4 (the small check of the corrections after review 3)

**Outcome: Corrections required.**

- All six findings and six points of review 3 are corrected.
- No input inside the scope broke any of the three promises.
- No real record stops the tool or has a field cut or missed.
- Two material findings remain. Neither touches what a copy holds or a blind labelling. Both can be recorded as limits (F1 also needs its sentences changed).
- One older fault that does break promise (iii) is under *Outside the scope*.

**Reviewer:** independent-reviewer role, `claude-sonnet-5-6`, a **Claude-family model**. **Authors:** `claude-fable-5-2` and `claude-opus-5-6`.
**Date (UTC):** 2026-12-28.
**Head:** `4b9720e2757659c1ce6c84b054e135a2e9f611ad`. **Base:** `066d32de83259826c1f8b2527c1e1d9f15c1d9e6`. **Compared with:** `76f23b9427d7a015c07bf197d3c3e725de9864f9`.
**Scope:** `git diff 76f23b9 4b9720e`, and older behaviour that a change alters.

## Start-of-work declaration

Role: independent-reviewer, read-only. Issue #236, live plan #143. A method and tool change. No source's use or status is in scope.

- **Read in full:** `AGENTS.md`, the role file, both skills, `governance/independent-review.md`, `DOCTRINE.md`, `GLOSSARY.md`, *After a rule change*, the two named sections of `templates.md`, review 3, the tool (documentation and code), the implementation record from "What changed" to its end, and the given `README.txt`, `fuzz_all.py`, `fuzz_fields.py`, `cells_cmark.py`, `md5.py`, `compare_real.py`, `mutate.py`.
- **Read in part:** the test diff (in slices), the changed entry of `memory.md`, the work record diff, step 3 in the body of #236, the checkpoint.
- **Not read:** the four reports of rounds 1 and 2, `evidence/README.md`, `CONTRIBUTING.md`. `evidence/SOURCES.md` was used by script only.

## Commands and results

| Command | Result |
| --- | --- |
| `python3.11`, `3.12`, `3.13 -m unittest tests.test_labelling_copies` | 91 OK on each |
| `python3 -m unittest discover` | head 462 OK; base (from `git archive`) 371 OK |
| `tools.repository_validator`, `tools.evidence_state_check` | passed |
| RI `verify` | fresh |
| Repository Gate against `066d32d` | passed |

- `git status` is clean before and after. The hash over all worktree files is `15ef6747…` both times.
- My runs left two ignored `__pycache__` directories under `tools/`. I removed them.
- This environment sets `PYTHONUNBUFFERED=1`. I unset it for the stream tests.
- Scratch work is in `/tmp/rv4s`.

## 1. Findings M1 to M6 and points 1 to 6 of review 3

"Test" names what fails when I undo the correction in a copy.

| Finding | Exact fix asked | What head does, with my inputs | Test |
| --- | --- | --- | --- |
| M1 | `opens[end] and not _ITEM.match(body)`; three tests | Status 2 for `2. ```` `, `3) ~~~`, `12. ~~~`, `0. ````, two spaces or a tab after the number, indented 3 or 4, quoted, inside a list item, CRLF, last line of the file. `- ```` `, `1. ````, `* ~~~` end the field, as Markdown does. Gone. | `test_a_field_paragraph_ends…`, `test_a_line_that_begins_like_a_list_number…` |
| M2 | Two lines in `nested()`; "on that line"; four tests | Status 2 for `- `, `1. `, `* `, `+  `, `2. `, a tab after the mark, quoted, nested `- - `, CRLF, extra blank lines. Gone. | `test_a_list_item_begins_a_field…` |
| M3 | `[ \t][ \t>]*`; a test with 40 marks | 40 to 8,000 marks and 16,000 spaces take at most 0.01 s. At `76f23b9`: 0.75 s for 22 marks, 5.6 s for the spaces. Old and new patterns agree on 1,000,000 random strings (seed 5551, 22,499 matches, 0 differences). Gone. | `test_a_long_record_is_read…` |
| M4 | `(?<!\\)(\|)`; corrected test | `x \\\|`, `x \\\| y`, four backslashes and the quoted form end with status 1. The record form stops. Gone. | the two tests of the M4 row |
| M5 | Check before writing; `stderr` only where not `None` | `>&-` gives status 3 and no copy (at `76f23b9`: status 0 with copies). `>/dev/full 2>&-` gives 3. A full `stderr` is F1. | four tests (check); `test_messages_go_to…` (`_say`) |
| M6 | Two sentences and a longer bracket | Word for word in the tool, and the bracket in the record. Nine forms of the bracket behave as said. Gone. | wording |
| 1 to 3 | Words on `neighbour`, alert marks, tab | Present. See N2 for the alert sentence. | wording; the tab case is tested |
| 4 | New message | Present | two tests |
| 5 | Five tests | Each of the five changes now fails a test, as does the HTML-end change | confirmed one by one |
| 6 | Move the assertions | Moved | not applicable |

The table under *After the check* leaves out no finding or point. Each difference it states from the reviewer's fix is true and sound, except one sentence of the M5 row (F1).

## 2. What the author changed beyond the report

**Twenty list marks.**
- At `76f23b9` the times were as the record says: 0.36 s for 4,000 marks and 1.4 to 1.65 s for 8,000. At head they are 0.01 s.
- Twenty marks read as text and twenty-one stop, as documented. Limits of 19, 21 and none each fail a test.
- The cost: a record with a paragraph field name directly under such a line stops. No plausible record has one.

**Table rows and headers.**
- At `76f23b9` the rows ended at the first line without a bar, and a header among rows was not read. This is as recorded.
- At head no promise is broken by the change. My generator found no missed cell outside the named limits, apart from the older form below.
- A removal of each of its conditions fails a test.
- The cost: more kept passages, for instance where a row of dashes is used as an empty data row, or a second table follows with no blank line. Real files give the same 412 cells.

**The message function.**
- At `76f23b9` a closed `stderr` sent messages to `stdout`. Head does not.
- Closed and missing streams behave as documented. A full or broken `stderr` does not (F1).
- Python's usage lines go to `stdout` without a `stderr`, as documented.

**The added limits** are true. On the 117 files there is no tab, CR, BOM, form feed, comment, alert mark, HTML table or `neighbour` in other marks. There are 15 lines beginning HTML in 4 files, with no heading before the next blank line.

## 3. Generators

**The author's scripts, with my seeds.** No reading differs from cmark-gfm or commonmark.

| Script | Seeds | Texts |
| --- | --- | --- |
| `fuzz_all.py` | 771001; 771002 (six profiles) | 150,000; 6 × 110,000 |
| `fuzz_fields.py` | 883001; 883002 (`fields`) | 120,000; 110,000 |
| `cells_cmark.py` | 994001 | 120,000 |

| Kind of difference | Shortest input seen | What it is |
| --- | --- | --- |
| `markdown-it` alone, tool says no field | `'>> > deep w1\n>     1. one w2\n>Falsifier: w0\n>\n\nend w3\n'` | that parser against the other two |
| `markdown-it` alone, tool reads a field | `'\| \|\n---\n  Falsifier: w0 \| bar\n\nend w1\n'` | the same |
| `markdown-it` alone, row | `'\| a w1 \| b \|\xa0\n\| - \| - \| - \|\n\|Falsifier\|w0\|\n\nend w2\n'` | the same |
| 5,374 of 303,385 marked words under label columns stand in a row without a bar | `\| Direction \|`, `\|-\|`, `w1` | named limit |
| The tool lists more cells (27,126 texts), or under another column name | a header among rows | documented; costs a kept passage |

No case has a missed cell in a row with a bar.

**My generators.**

*Fields* (`own/ff.py`), seeds 11 to 14, 4 × 40,000 records, against cmark-gfm source positions. Forms:
- list marks without text, with trailing spaces or tabs;
- fences and comments behind numbers and bullets;
- 1 to 25 marks on a line, with 1 to 4 spaces;
- quotations, nested indents, setext lines, link definitions, footnotes.

| Difference | Shortest input | What it is |
| --- | --- | --- |
| cmark begins an item, tool none | `'- - Falsifier: v'` | named limit (second list mark) |
| Tool's paragraph field is shorter | `'Falsifier: v\n-\n'` | comparison fault: the parser's heading includes the underline. All those I classified are this. |
| Tool reads a field, "no such block" | `'>     - `x`\n>-     \n>    \n>    Falsifier: v\n\nend\n'` | comparison fault: tight list items have no `<p>` |

*Tables* (`own/tt.py`), seeds 4242 and 4243, 2 × 60,000 texts. Forms:
- 0 to 4 backslashes before bars, in header and cells;
- delimiter rows without bars;
- lines without bars among rows;
- second tables behind quotation, list and indentation changes;
- blank lines marked `>`.

| Difference | What it is |
| --- | --- |
| Row without a bar (about 6,800 words) | named limit |
| Header without a bar (about 9,800) | named limit |
| A header line that lacks its container's mark, after a line `\|` | fault of the tool, older, not named (*Outside the scope*) |

## 4. Real files

My script compared both versions on the 114 files under `evidence/` and the three records.

| Reading | `76f23b9` | Head |
| --- | --- | --- |
| Headings | 1,722 | 1,722 |
| Cells under label columns | 412 | 412 |
| Labels | 827 | 827 |
| Places in running text | 740 | 740 |
| Fields | 60 / 30 / 15 | same names, first and last lines |

No difference, no `not_fields` line, no stop.

## 5. Documentation and record

**Recomputed by me:**
- the test counts;
- the table above;
- the 29 briefs and two records: 812, 803 on 452 lines, at least 7, 107, 9 on 3 lines, 241, 40, 99 in 95 cells, 713, 24, 15 in fields, 97 places;
- the whole list of single changes: 556 run, 541 caught, 1 timeout, 14 pass (6 real and 8 comment-only), so 541 of 548;
- the 72 inputs: 27 / 20 / 25, with exactly three differing from `76f23b9`;
- `timing.py` (at most 0.89 s).

**Checked against the given outputs only, all agree:**
- the generator totals (1,360,000; 390,000; 180,000; 61 for `markdown-it` alone);
- 70 and 41 in 170,000;
- 37 and 34 of 49, and 35 of 35;
- the slow patterns (128,000 calls; 6,408 runs);
- the counts of the first version.

**Not checked:** "91 passed"; 240 and 238; the comparisons with earlier versions; 400,000 pattern lines; 47 inputs with 23 stops.

**Record and supporting files:**
- The account of review 3 matches the report.
- The sentences review 3 found false are now true or corrected.
- No statement calls this check done or gives it an outcome.
- The work record's changed field is consistent, and `Corrections required` is its true value.
- Step 3 of #236 and checkpoint 8149781855 (created 12:10:54Z, not edited) agree with the record.
- The maintainer's decision is marked as the author's account. I cannot see the card, so I treat it as that.

## 6. Rule text

My script finds the three files byte for byte equal to `fff90bc`: `2d990844…`, `d178a9be…`, `add69eb2…`.

## 7. Runs

See *Commands and results*.

## Material findings

### F1. With a standard error that cannot be written to, the status is 120

- **Input:** a list with `version = 2`, run as `--check 2>/dev/full`, `PYTHONUNBUFFERED` unset.
- **What happens:** status 120, not 2. With `--out x >/dev/full 2>/dev/full` it is 120, not 3. A pipe whose reader has gone, as `stderr`, also gives 120. This holds on 3.11, 3.12 and 3.13. No copy is left.
- **Cause:** `print` fails, `_say` passes over it, and the interpreter fails again on the buffered text at exit. `76f23b9` did the same; the claim that it is covered is new.
- **Why no test catches it:** `Failing()` in the test is an in-process `StringIO` with no buffer and no interpreter exit.
- **False text:**
  - `tools/labelling_copies.py` lines 361-364: "the status is the same without it".
  - The `_say` docstring, lines 2148-2151.
  - The record, line 76 (*What the script does*): "and the status is the same without it".
  - The record, line 310 (M5 row): "it covers a standard error that is full or that was closed later, too".
  - The test name `…and_the_status_is_the_same_without_it`.

**Fix (tried: statuses 2 and 3, 91 tests OK):**
```python
try:
    print(message, file=sys.stderr, flush=True)
except (OSError, ValueError):
    try:
        # What is left in the buffer would be written again, and fail again, when the interpreter ends.
        null = os.open(os.devnull, os.O_WRONLY)
        os.dup2(null, sys.stderr.fileno())
        os.close(null)
    except (AttributeError, OSError, ValueError):
        pass
```
- Add a test that runs the tool as a program without `PYTHONUNBUFFERED`, with a closed-reader pipe as `stderr`, and expects 2.
- Python's usage message is not covered by this. After "on the standard output where there is no standard error." add: "Where that parser cannot write its message, the status can be 120."
- The other sentences then need no change.

**If kept as a limit instead,** replace the sentence at all four places with: "Where the standard error is there and cannot be written to, a run that has a message to give can end with the status 120 in place of 2 or 3; it leaves no copy." Remove "full or" from the M5 row.

**Before step 4?** No. It can be a limit: no copy and no label is affected. The false sentences have to change either way.

### F2. A stated behaviour with no test: the message on removed copies never goes to standard output

- **Change:** in `main` (line 2198), replace `_say("error: the report could not be printed, so the copies were removed again")` with `print(…, file=sys.stderr)`. All 91 tests still pass. The same holds for the "could not be removed" message.
- **What would break:** with no `stderr`, and a report that fails on one character, the message would go to `stdout`.
- **Fix (first test run: passes at head, fails on the change).** Add:
```python
def test_the_removal_message_does_not_go_to_the_standard_output(self) -> None:
    class FailsOnce(io.StringIO):
        failed = False
        def write(self, text: str) -> int:
            if not self.failed:
                self.failed = True
                raise OSError(28, "No space left on device")
            return super().write(text)
    out_dir = self.tmp / "copies"
    self.listed.write_text(self.FULL, encoding="utf-8")
    out = FailsOnce()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(None):
        status = labelling_copies.main([str(self.listed), "--root", str(self.root), "--out", str(out_dir)])
    self.assertEqual((status, out.getvalue(), out_dir.exists()), (3, "", False))
```
- For the second message, repeat it with `unittest.mock.patch.object(labelling_copies, "withdraw_copies", side_effect=OSError("x"))` and without the `out_dir.exists()` check. I did not run this second form.

**Before step 4?** No. The code is right. It can be recorded as a limit of the tests.

## Non-material points

- **N1.** The `column_cells` docstring (lines 1664-1666) says GitHub begins a second table only at a quotation or list change "and elsewhere reads on in the first". It also begins one after a heading, a rule or a fence, for instance `| Card |\n|-|\n| a |\n# H\n| Direction |\n|-|\n| w1 |`. The tool reads the cell either way.
  - Fix in the docstring: "GitHub begins a second table there where the first has ended (for one, where a quotation begins or ends, or a list item ends, directly before it), and else reads on in the first".
  - Fix in the test comment (line 649): "Where the first table has not ended there, GitHub reads on in it".
- **N2.** "A line under an alert mark … so a field name there begins no field" is too wide: `> [!NOTE]` / `> - Falsifier: q` is read as a field. Fix: "so a field name there, without a list mark before it, begins no field".
- **N3.** `governance/memory.md` says review 3 "confirmed those corrections". Fix: "confirmed those corrections for the inputs that the two reports gave".

None is needed before step 4.

## Outside the scope

**A table whose header lacks its container's mark is read one column off.** This is older: `76f23b9` does the same.

- **Inputs:** `'# B\n\n> |\n |Direction\n> -|-\n> ||Context\n'` and `'# B\n\n- |\n |Direction\n  -|-\n  ||Context\n'`.
- **What happens:** 0 labels unaccounted for, so a copy is written.
- **GitHub's parser:** `Context` stands under `Direction`, because it gives the header an empty first cell.
- **What it breaks:** promise (iii). The header row does begin with a bar, so no named limit covers it.
- **Reach:** no real file has it; the tool and cmark-gfm agree on all 412 cells.
- **A limit would be enough.** Add to *What it cannot do*: "or a table whose header row lacks the mark of the quotation, or the indentation of the list item, that holds it".

## Matters for the maintainer

1. **How to go on.** My position: fix F1 and F2 in the next change that touches the tool, or now if a change is made anyway, about ten lines. Neither bears on the blind labelling. The only thing that should not stay as it is, is the false status sentence.
2. **The older table form** needs one limit sentence, or nothing.
3. **The three replacement texts** for the rule wording are still unanswered. The record says step 4 does not start before the answer.
4. **The four choices of the script** stay open.

## Limits of this review

- I am a Claude-family model, like the authors. This is no model-diversity check.
- My model wrote part B of round 1, part A of round 2 and a red-team check of three replacement texts (not part of this change), in other sessions. I have none of their notes. Earlier fixes of my model therefore stand in the tool and record.
- My generators cover only the forms I chose. The table generator's classes for limits are heuristics and could hide a case.
- I used the given parsers and judged GitHub's rendering by cmark-gfm, not on the site.
- I did not read the 29 briefs for directions stated in other words.

## Independent review record

- Primary agent or reviewer: `claude-fable-5-2`, then `claude-opus-5-6` (hypothesis-steward)
- Independent reviewer: this session, independent-reviewer role
- Reviewer model ID and session: `claude-sonnet-5-6`; a subagent session with no ID exposed to me
- Access to the author's notes or session: none, apart from the scripts and outputs given as data
- Flow reviewed: substantive change under #236 (rule text and new tool); the check after review 3
- Materials independently checked: as listed above
- Originals opened by the reviewer: none; no source use changes
- Numbers recomputed: `/tmp/rv4s/real.py`, `trial.py`, `lim.py`, `m1.py`, `m1b.py`, `m3.py`, `m5/run.sh`, `mut/mut.py`, `t2/t.py`, `own/`, `fz/`, and the given `mutate.py`, `inputs_review1.py`, `inputs_review2.py`, `timing.py`
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not applicable
- Full-check scope and sampled uses by location: the whole difference from `76f23b9`; no sampling
- Review round: the small check that the maintainer asked for after review 3
- verification_id confirmed by this review: none
- Model-diversity check for the cluster: not applicable; no verdict is merged
- Outcome: Corrections required
- Discrepancies found: F1, F2; N1 to N3; one older fault outside the scope
- Corrections completed: none (read-only)
- Human decision required: yes, correct, accept with recorded limits, or stop
- Review date: 2026-12-28

## Outcome

**Corrections required**
