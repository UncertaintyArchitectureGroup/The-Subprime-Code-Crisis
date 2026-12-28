# Issue #236: five small rule fixes and the script for the labellers' copies — independent review 5 (the last lines, after review 4)

**Outcome: Corrections required.**

- Run as a program, the changed code of the tool gave no wrong copy, report or exit status.
- F1 and F2 of review 4 are corrected.
- Two material findings remain, both false sentences. One is in the implementation record, with an untested branch behind it. One is in a docstring.
- Neither affects a copy, a labelling or the first use of the tool.

**Reviewer:** independent-reviewer role, `claude-sonnet-5-6`, a **Claude-family model**.
**Authors:** the lines under review by `claude-opus-5-6`; the rest of the change by `claude-fable-5-2` and `claude-opus-5-6`.
**Date (UTC):** 2026-12-28.
**Head:** `3a30547836db3f55cc417dfb7dbebe72a233e03c`. **Base:** `066d32de83259826c1f8b2527c1e1d9f15c1d9e6`. **Compared with:** `4b9720e2757659c1ce6c84b054e135a2e9f611ad`.
**Scope:** `git diff 4b9720e 3a30547`, and older behaviour that a changed line alters.

## Start-of-work declaration

Role: independent-reviewer, read-only. Issue #236, live plan #143. This is a method and tool change. No source's use or status is in scope, so there is no evidence review or integration audit here. Content synchronization was not assessed afresh, because this is a review of the diff only.

- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, both skills, `governance/independent-review.md`, review 4.
  - The tool's top documentation, `column_cells`, `_say` and `main` (the only caller of `_say`).
  - The diff of the tool, tests, memory and work record.
  - The implementation record from *The script* to its end. Parts of it came in slices.
- **Read in part:** the record above *The script* (through its diff), the test file (the command tests), and reviews 1 to 3 (outcomes and headings).
- **Not read:** `evidence/README.md`, `evidence/SOURCES.md`, `CONTRIBUTING.md`, the RI output diff (checked by `verify`), and the maintainer's cards, which I cannot see.

## Commands and results

| Command | Result |
| --- | --- |
| `python3.11`, `3.12`, `3.13 -m unittest tests.test_labelling_copies` | 93 OK on each |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | head 464 OK; base (`git archive`) 371 OK |
| `tools.repository_validator`, `tools.evidence_state_check` | passed |
| RI `verify` | fresh |
| Repository Gate against `066d32d` | passed |

- `git status --porcelain --ignored` was empty before and is empty after.
- The hash over all worktree files is `630168c7…` before and after.
- Some of my `python3 -I` scripts ignored `PYTHONDONTWRITEBYTECODE` and wrote two `__pycache__` directories under `tools/`. I removed them before the final hash.
- Scratch work is in `/tmp/rv5s`.

## 1. F1 of review 4, in `_say` and `main`

I ran the tool as a program on 3.11, 3.12 and 3.13, with `PYTHONUNBUFFERED` unset. The three versions gave the same status and leftovers in every case.

| Run | Standard error separate: works, `/dev/full`, closed, reader gone | Standard error same as standard output |
| --- | --- | --- |
| Status 0, `--check` and `--out` | 0; report on stdout; with `--out` the copies, else nothing | working file or pipe: 0, same. `/dev/full` or reader gone: 3, no copy |
| Status 1, both | 1; report on stdout; no copy | working: 1. Full or gone: 3, no copy |
| Status 2, both | 2; stdout empty; no copy | working: 2, the error line in that stream. Full or gone: 2 |
| Status 3, the report cannot be encoded (stdout works) | 3; stdout empty; no copy | working: 3, messages and trace in the stream |
| Status 3, stdout `/dev/full` | 3; no copy | 3; no copy |

- No `.partial` or other temporary directory was left in any run.
- With stdout closed, the good list gives 3 and the refused list gives 2, whatever the standard error is. No copy is written.
- A usage error gives 120 with stderr full. With stderr closed it gives 2 and prints 113 bytes on stdout. The documentation says both.
- All of this agrees with the documentation at the top of the tool.
- One case departs from "the status is the same without it": the null device cannot be opened and stderr is buffered. That gives 120. It needs an injected fault, and I ask for no change to that sentence.

**`main` called from Python.** Where the write fails, `_say` points the descriptor under `sys.stderr` at the null device for the rest of the process. Later messages are then hidden, and buffered text is lost. See N1.

## 2. F2 and the new tests

I undid one thing at a time in a copy.

| Undone | Test that fails |
| --- | --- |
| First removal message by `print` | `test_the_removal_message_does_not_go_to_the_standard_output` |
| Second removal message by `print` | the same |
| `flush=True` | **none** (the record says so) |
| `dup2`, or the whole turning away | `test_a_standard_error_that_cannot_be_written_to…` |
| Outer `OSError` | that test and `test_messages_go_to…` |
| Outer `ValueError`, inner `AttributeError`, inner `ValueError` | `test_messages_go_to…` |
| Inner `OSError` | **none** (F1) |
| Null device opened before `fileno()` | **none** (F1) |
| Check for a missing stderr | three tests |
| `_say` as at `4b9720e` | `test_a_standard_error_that_cannot_be_written_to…` |

- The new and changed tests test what their names and comments say. I found no practical way for them to pass for a wrong reason.
- They need no `/dev/full` and no shell. All pass with `PYTHONDEVMODE=1`, with `LANG=C`, and with `-W error::ResourceWarning`.
- `PYTHONIOENCODING=ascii` fails one older test (*Outside the scope*).

## 3. N1, N2, N3 and the limit from outside review 4's scope

- **N1.** The test comment is true. The docstring says more than GitHub does (F2). The tool reads the cell in every form I tried.
- **N2.** True for my inputs. Under `> [!NOTE]`:
  - a plain line, a bold name, an indented name and a table-like line give no field;
  - `-` and `1.` give a field;
  - `2.` stops the run, and it has a list mark.
  - It stands in both places (tool and record).
- **N3.** True, in the memory entry.
- **Table limit.** It stands in the tool and in the record.
  - cmark-gfm confirms the column offset for a quotation, a bullet item and a numbered item below a bare bar line.
  - Some headers without the mark are read correctly, so "can be" is the right strength.
- **113 header rows.** cmark-gfm finds 113 tables in the 117 files. My script finds 113 rows of dashes, and none whose header stands behind other marks or indentation.

## 4. What the author did beyond the reviewer's fixes

Every row of the table under *After the small check* is true as far as it can be checked. I found no unstated difference.

- **F1 row.** The new order is sound: with the reviewer's order the null descriptor leaks when `fileno()` raises. The two further test cases exist and pass.
- **F2 row.** The first half is the reviewer's test. The second half does what review 4 described, and it fails when the second message is printed by `print`.
- **N1 to N3 and the limit.** The words are the reviewer's. The bracket is the author's, as stated.
- The card's "one test of its own" cannot be checked.

## 5. Changed sentences and numbers

**Recomputed.**
- 93, 464 and 371 tests.
- The 21 `r5` entries: 14 caught, 7 pass (6 real and 1 comment).
- The list has 577 entries, which is 548 real older ones, 8 older comment ones and 21 new ones.
- 535 + 14 = 549 of 562; 6 + 6 = 12; 8 + 1 = 9.
- The sixth entry that no longer applies now matches twice. Its change to `main` is the same as another entry's, and tests fail on it.
- The three rule files are equal to `fff90bc` (`2d990844…`, `d178a9be…`, `add69eb2…`).
- Only `_say` differs in code from `4b9720e` (the author's `ast_same.py`, which I read, and the diff).

**Checked against the given output only:** the older list (535 caught, 1 timeout, 6 real and 8 comment survivors).

**Not checked:** "two of the 20 passed at first".

**The account of review 4** matches the report: what it confirmed, found and asked for, and the quoted position.
- The maintainer's decisions are the author's account.
- The statements on what no second model had read were true at this head (see N2).
- No statement that review 4 called false still stands uncorrected. The two old sentences in the record carry their note, and the others are now true.

## 6. What stays open in the whole pull request

From the record and the six reports, I find no material finding that is neither corrected nor recorded as a limit or as a question for the maintainer. I did not repeat the earlier checks. The three defects of the approved wording (round 1, part A, M5 to M7) stay recorded and unanswered. **I know of nothing that should stop the merge.**

## 7. Runs

See *Commands and results*.

## Material findings

### F1. One "changes no behaviour" sentence is false, and two branches of `_say` have no test

- **Where:** the record, line 96 (*Changes of one condition*).
- **Present text:** "Twelve pass and change no behaviour of the tool as it is run." and "one in `_say`, where the null device cannot be opened, because the interpreter then ends with status 120 whatever the tool does;"
- **Input:** `os.open(os.devnull)` made to raise `OSError(24)`, a list with `version = 2`, `--check 2>/dev/full`, run with `python3 -u` or with `PYTHONUNBUFFERED=1`.
- **What happens:** the status is 2 at head, and 1 with inner `OSError` removed. It is 120 both ways only when stderr is buffered. No test catches the change.
- **Also:** line 357 says the order leaves nothing open "where there is no descriptor". No test holds that order.

**Fix, text only (recommended).**
- Replace the first sentence with: "Twelve pass. Eleven of them change no behaviour of the tool as it is run; the twelfth, the one in `_say` named below, does so only where the null device cannot be opened and the standard error is unbuffered."
- Replace the clause with: "one in `_say`, where the null device cannot be opened: with a buffered standard error the interpreter then ends with status 120 with or without the ground, and with an unbuffered one (`-u`, `PYTHONUNBUFFERED`) the status is 2 with it and 1 without it, which no test holds;"
- In line 357, after "where there is no descriptor", add "(no test holds this order)".

**Fix with a test instead.** I ran this: 94 OK at head, and it fails on each of the two changes. Add to `CommandTest`:
```python
def test_a_null_device_that_cannot_be_opened_does_not_change_the_status(self) -> None:
    self.listed.write_text("version = 1\n", encoding="utf-8")
    arguments = [str(self.listed), "--root", str(self.root), "--check"]
    broken = mock.Mock(spec=["write", "fileno"], write=mock.Mock(side_effect=OSError(28, "full")))
    broken.fileno.return_value = 2
    with mock.patch.object(labelling_copies.os, "open", side_effect=OSError(24, "too many open files")):
        with contextlib.redirect_stderr(broken):
            self.assertEqual(labelling_copies.main(arguments), 2)
    # Where there is no descriptor to ask for, the null device is not opened.
    no_file = mock.Mock(spec=["write"], write=mock.Mock(side_effect=OSError(28, "full")))
    with mock.patch.object(labelling_copies.os, "open") as opened:
        with contextlib.redirect_stderr(no_file):
            self.assertEqual(labelling_copies.main(arguments), 2)
    opened.assert_not_called()
```
With the test, the record's counts change to 94 and 465 tests, 550 of 562, "Eleven pass", five of the 20, and "three changes" (all in `main`).

**When:** not needed for the first use. I recommend the text fix before the merge, because the merged record is what stays.

### F2. The `column_cells` docstring says GitHub begins a second table where it does not

- **Where:** `tools/labelling_copies.py`, lines 1668-1670.
- **Present text:** "GitHub begins a second table there where the first has ended (for one, …), and else reads on in the first".
- **Inputs:** `| A |`, `|-|`, `| a |`, then one of `- x`, `> q`, `<div>` or an unclosed ```` ``` ````, then `| Direction |`, `|-|`, `| w1 |`.
- **What happens:** cmark-gfm ends the first table and begins no second one. The rows become text of the item, the quotation, the HTML block or the code block.
- The tool still lists `w1`, so it errs on the safe side.
- These words came from review 4, which was written by my model.

**Fix.** Replace from "GitHub begins" to the end of the docstring with: "Where the first table has ended before such a row, GitHub can begin a second table at it (for one, where a quotation begins or ends, or a list item ends, directly before it), and where the first has not ended it reads on in the first. The tool does not tell these apart: the rows below are read under its label columns and under those of the headers above it, and the row itself and its row of dashes as rows under those above."

**When:** it can wait for the next change of the tool.

## Non-material points

- **N1. `_say` in a calling process** (lines 2159-2170).
  - With `sys.stderr` a strict ASCII log file that works, `main(["é-missing.toml", "--check"])` raises `UnicodeEncodeError`. The log's descriptor then goes to `/dev/null`, and text already buffered is lost. At `4b9720e` the log kept it.
  - A single failed write to a full non-blocking pipe has the same lasting effect.
  - The program itself is not affected, because its stderr escapes such characters. The only caller today is the tests.
  - Fix, add to the docstring: "Where the write fails, the descriptor under the standard error is turned to the null device for the rest of the process: what a caller writes there later, or still holds in the buffer, is lost."
- **N2. Sentences that this review makes out of date.** They are the record, line 110 ("have had no second reader") and line 364 ("read by the author's model only"), and the memory entry ("no second model has read those last lines").
  - Fix, if this report is filed: add after line 364, "A second model, `claude-sonnet-5-6`, read them afterwards at head `3a30547` (review 5); outcome `Corrections required`."
  - Replace the line 110 bullet's title with "**The last corrections were read after they were made.**", with the same sentence.
  - In memory, replace "no second model has read those last lines" with "review 5 then read those last lines and ended with `Corrections required`".

## Outside the scope

**One older test depends on the caller's environment.**
- **Input:** `PYTHONIOENCODING=ascii python3 -m unittest tests.test_labelling_copies`.
- **What breaks:** `test_a_reader_that_has_gone_away_gives_status_3_and_no_copies` fails three times, also at `4b9720e`. The report holds `…`, which ASCII cannot encode, so the tool correctly gives 3 for that reason.
- **Fix:** at line 2687, use `if name not in ("PYTHONUNBUFFERED", "PYTHONIOENCODING")`. I ran it: all tests pass under that variable.

## Matters for the maintainer

1. Correct F1 as text before the merge, or accept it with a record of it. F2 can wait. Neither bears on the blind labelling.
2. This change has had two or more `Corrections required` outcomes, so under the round limit the choice is yours.
3. The three replacement texts for the rule wording are still unanswered. The record says step 4 does not start before your answer.

## Limits of this review

- I am a Claude-family model, like the authors. This is no model-diversity check.
- My model wrote review 4, including several lines and sentences now under review, and earlier parts of this change, in other sessions. I have none of its notes.
- I judged GitHub's rendering by cmark-gfm, not on the site. No parser here reads alerts.
- I did not rerun the older list of single changes, the generators, the time measurements or the trial on the files of step 4. The last is unaffected because only `_say` changed in code.

## Independent review record

- Primary agent or reviewer: `claude-fable-5-2`, then `claude-opus-5-6` (hypothesis-steward)
- Independent reviewer: this session, independent-reviewer role
- Reviewer model ID and session: `claude-sonnet-5-6`; a subagent session with no ID exposed to me
- Access to the author's notes or session: none, apart from the scripts and outputs given as data in `/tmp/rv236given-5`
- Flow reviewed: substantive change under #236 (rule text and new tool); the last lines after review 4
- Materials independently checked: as listed above
- Originals opened by the reviewer: none; no source use changes
- Numbers recomputed: `/tmp/rv5s/matrix.py`, `undo.py`, `count.py`, `hdr.py`, `tab.py`, `al.py`, `caller.py`, `nonull.py`, the given `mutate.py` (`r5` entries) and `ast_same.py`
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not applicable
- Full-check scope and sampled uses by location: the whole difference from `4b9720e`; no sampling
- Review round: the reading that the maintainer asked for after review 4 (the author's account)
- verification_id confirmed by this review: none
- Model-diversity check for the cluster: not applicable; no verdict is merged
- Outcome: Corrections required
- Discrepancies found: F1, F2; N1, N2; one older test fault outside the scope
- Corrections completed: none (read-only)
- Human decision required: yes, correct or accept with a recorded limit
- Review date: 2026-12-28

## Outcome

**Corrections required**
