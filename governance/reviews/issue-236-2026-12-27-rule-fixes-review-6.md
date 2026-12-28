# Issue #236: five small rule fixes and the script for the labellers' copies — independent review 6 (the corrections after review 5)

**Outcome: Confirmed**, with no material finding and five non-material points.

**Reviewer:** independent-reviewer role, `claude-sonnet-5-6`, a **Claude-family model**.
**Author:** the lines under review, `claude-opus-5-6`.
**Date (UTC):** 2026-12-28.
**Head:** `3ec72fc38fcd9a1f1f4979c94f2df06b1627f975`. **Base:** `066d32de83259826c1f8b2527c1e1d9f15c1d9e6`. **Compared with:** `87f19b8`.
**Scope:** `git diff 87f19b8 3ec72fc`.

## Start-of-work declaration

Role: independent-reviewer, read-only. Issue #236, live plan #143. This is a tool and record change. No source's use or status changes, so there is no evidence review or integration audit. Content synchronization was not reassessed, because this reviews a diff only.

- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, both skills, `governance/independent-review.md`, review 5.
  - The tool's top documentation, `_say`, `_end`, `main`.
  - The record's *The script*, *What is not settled*, and from *The small check* to the end.
  - The diff of the tool, tests, memory and work record.
  - The given `README.txt`, `codex.md`, `new-lines.py`, `inputs.sh`, `mutate.py`.
- **Read in part:** the test file (the class `CommandTest`, not to the last line of its last test), and the record's diff outside those sections.
- **Also read on GitHub**, to check changed sentences: the draft 3 comment (headings and matching lines), PR #245's review list, comment openings and timeline. I commented on nothing.
- **Not read:** `evidence/`, `CONTRIBUTING.md`, the RI diff (checked by `verify`), the maintainer's cards.

## Commands and results

| Command | Result |
| --- | --- |
| `python3.11`, `3.12`, `3.13 -m unittest tests.test_labelling_copies` | 94 OK on each |
| Same file with `PYTHONIOENCODING=ascii`, and with `PYTHONUNBUFFERED=1` (scratch copy) | 94 OK |
| `unittest discover -s tests` | 465 OK |
| `repository_validator`, `evidence_state_check` | passed |
| RI `verify`; Repository Gate against `066d32d` | fresh; passed |

`git status` was empty before and after, and the hash over all worktree files is the same (`a3083dbb…`). One of my runs wrote an ignored `tools/__pycache__/repository_gate.cpython-313.pyc` despite the variable. I removed it.

## 1. The program

I made 1,392 runs on a scratch copy: 3.11, 3.12 and 3.13, unbuffered off and on, statuses 0 to 3, `--check` and `--out`. Standard output and error were each a pipe, a file, `/dev/full`, closed, or a pipe with no reader, and also both one file or pipe.

| Case | Status | Standard output | Left on disk |
| --- | --- | --- | --- |
| Output works, list gives 0 or 1 | 0 or 1, whatever the error stream is | report | copies only for `--out` with 0 |
| Output full, closed or reader gone, list gives 0 or 1 | 3 | nothing | no copy |
| Refused list | 2 in every combination | nothing, or the error line where it is the same stream | no copy |
| Report cannot be encoded | 3 | nothing, or messages where it is the same stream | no copy |

No run gave 120 and no `.partial` directory was left. This is what the documentation says. A usage error or `--help` with a full stream still gives 120, which the parser sentence covers.

**`_end`.** It lost no output that should have been written and gave no wrong status in these runs. See point 1 below for output that now arrives although it should perhaps not.

**Codex's inputs.** Inputs 1 and 3 still give 120 when a caller ends with `sys.exit(main())`. Ended with `_end(main())`, both give 2.

## 2. A caller of `main`

Its streams are left alone. With a full standard error, and with a strict ASCII log, the descriptors are the same before and after and point where they did. A caller's own `close` of the full stream then raises, which follows from leaving it as it is.

## 3. The tests

| Undone | Test that fails |
| --- | --- |
| Old `_say` restored | streams-of-a-caller test |
| Old turning-away in `main` restored | the same, `stdout` case only |
| `_end`: entry line, either stream, `None` check, flush, `os._exit`, its status, normal end (8 changes) | the reader-gone, standard-error or closed-output tests |
| `_say`: either exception, `None` check | named tests fail |
| `_say`: `flush=True` | none (the record says so) |
| The new environment line in the reader-gone test | that test, under `PYTHONIOENCODING=ascii` |
| `_end` flushes standard error first, or also catches `ValueError` | none; it does not matter for the program |

The new test does what its name and comment say. The removal of the descriptor-less case is right, because its branch is gone.

## 4. Review 5 and Codex

| Point | Closed by |
| --- | --- |
| Review 5 F1 | the branches are gone; both sentences replaced; "(no test held this order)" |
| Review 5 F2 | the reviewer's words. cmark-gfm and `column_cells` agree with them on my inputs |
| Review 5 N1, N2, outside item | code removed; sentences changed where named; test line fixed |
| Codex 1 and 3 | correction for the program; true narrowing to "run as a program" for callers |
| Codex 2 | correction, with a test |
| Codex 4 | case removed, claim narrowed |
| Codex 5 | code removed; the record says the old sentence was wrong |

## 5. The docstring

True. After a plain row the first table reads on. Where a quotation or a list item ends, a closed fence or a heading stands before the header, a second table begins. After `- x`, `> q`, `<div>` or an open fence, none begins, and "can begin" allows that.

## 6. Sentences and numbers

- **Recomputed:** 94 and 465 tests. 562 = 549 + 1 + 12. Of the 577 entries, 550 non-comment ones match once and 8 comment ones match once. 19 match nowhere: 12 of the 562, 6 dropped earlier and 1 comment. So "the other twelve change lines that are gone" is true. All eight changes of the new lines fail tests.
- **Checked against `changes-all.txt` only, not rerun:** 542 caught, the one that never returns, the seven survivors (six older, one `flush`), and the eight comment entries passing.
- **Code changed since `4b9720e`:** only `_say`, `_end`, `main` and the last line (compared by syntax tree).
- **Rule files:** `hypothesis-evaluation.md`, `templates.md` and `strength-rater.md` equal `fff90bc`.
- **Draft 3:** the comment bears out the readers, the fourth text and both reports.
- **GitHub:** the times of the draft state and of Codex's request and review at `3a30547` agree.

## 7. The change as a whole

From the seven filed reports and the record, I find no material finding that is neither corrected nor recorded as a limit or a question for the maintainer. I did not repeat earlier checks.

## Material findings

None.

## Non-material points

1. **A report can reach standard output after the copies were removed.**
   - Input: a first write to standard output that fails once with `OSError(28)`, then works (injected).
   - At head: status 3, copies removed, and the 1,337-byte summary appears. At `87f19b8` nothing appeared.
   - In real use it needs a non-blocking pipe or a disk freed at once.
   - I rate it non-material: status and message are right, and the report is the same one `--check` prints, so it claims no copy.
   - Fix, in the tool's documentation after "the status is 3": "Part or all of the report can still reach the standard output then, so it counts only with status 0 or 1."
2. **Comment of `test_a_reader_that_has_gone_away_…`.**
   - Present text: "that would fail once more, and the status would be 120. An encoding that the environment sets could be the ground instead."
   - It no longer says what prevents 120, and the last sentence is unclear.
   - Fix: "that would fail once more, and the status would be 120, so the program ends at once (`_end`). `PYTHONIOENCODING` is taken out too: with `ascii` the report could not be encoded, and that, not the reader, would be the ground of status 3."
3. **Record, *Model diversity*.** "so did every review of this change" stands next to Codex's review. Fix: "so did every independent review of this change".
4. **Record, *After review 5*** names no author model. Fix: add "`claude-opus-5-6` made these corrections."
5. **Record, *Human decision*** says the positions of reviewers and author are under *Independent review*. The review 5 reading has no positions paragraph.
   - Fix, after *What they find*: "**The positions.** The reviewer recommended the text fix of F1 before the merge, said that F2 can wait, and knew of nothing that should stop the merge. The author: the inputs of Codex show that the method was the fault."

None of these needs a change before the merge. Any change other than filing this report falls outside this outcome.

## Outside the scope

None.

## Matters for the maintainer

- Codex also reviewed head `3ec72fc` (16:29 UTC). I did not read it, and this outcome does not cover its points. Read it before the merge.
- The replacement texts for the rule wording are still undecided, and the record holds step 4 until then.

## Limits

- I am a Claude-family model like the author, so this is no model-diversity check. My model wrote reviews 4 and 5, and the docstring is in review 5's words.
- GitHub's rendering was judged by cmark-gfm, not on the site.
- I did not rerun the full list of single changes, the parser generators, the time measurements or the trial on the files of step 4.
- I could not confirm that Codex's first run on `3a30547` read the code ("twice"). The timing fits.
- The maintainer's decisions are the author's account.

## Independent review record

- Primary agent or reviewer: `claude-opus-5-6` (lines under review)
- Independent reviewer: this session, independent-reviewer role
- Reviewer model ID and session: `claude-sonnet-5-6`; subagent session, no ID exposed
- Access to the author's notes or session: none, apart from the scripts and outputs given as data
- Flow reviewed: substantive change under #236, the corrections after review 5
- Materials independently checked: as above
- Originals opened by the reviewer: none; no source use changes
- Numbers recomputed: scratch scripts in `/tmp/rv6s` (`matrix.py`, `undo.py`, `once.py`, `caller.py`, `gfm.py`, `astcmp.py`), and the given `new-lines.py` and `inputs.sh`
- Applicable rival selection, predictions/results and diagnostic conclusions: not applicable
- Full-check scope and sampled uses: the whole difference; no sampling
- Review round: the reading the maintainer chose after review 5, under the round limit (the author's account)
- verification_id confirmed: none
- Model-diversity check for the cluster: not applicable
- Outcome: Confirmed
- Discrepancies found: non-material points 1 to 5
- Corrections completed: none (read-only)
- Human decision required: none for this change; see *Matters for the maintainer*
- Review date: 2026-12-28

## Outcome

**Confirmed.** It holds for this change at `3ec72fc`, taken together with the earlier reports. It covers no later commit except one that only files this report, records its outcome and rebuilds Repository Intelligence.
