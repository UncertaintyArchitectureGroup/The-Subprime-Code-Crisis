# Issue #236, step 7: independent review 3 of the five validator points (the corrections after review 2)

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6`, a **Claude-family model**, subagent session. That is a limit: the author and both earlier reviewers are of the same family.
- **Author:** `claude-opus-5-6`.
- **Finished:** 2026-12-28, 19:24:40 UTC (last `date -u`).
- **Reviewed head:** `af55a644525eb0df494c1472fd3310193f1b9503`. **Base:** `148c3afc3bbe727b88d754bdd84bac069afae72e`. Review 2 head: `1155eea81f7b33c94001bda3a7c30d32e46fc522`.
- **Outcome: Corrections required.** One material finding, in one code comment. No code defect.

## Start-of-work declaration

- **Issue and plan:** #236, step 7; live plan #143. I fetched neither from GitHub.
- **Flow:** validator maintenance. No source flow, Source ID, evidence review or integration audit.
- **Scope:** `git diff 1155eea..af55a64` without the generated RI file, then `148c3af..af55a64` for item 5. What came with #247 is read only as part of the merge resolution.
- **Content synchronization:** required (validator behaviour and records).
- **Read in full, from the worktree:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`.
  - The role file, both skills, `independent-review.md`, the work-records README.
  - The implementation record, the work record, reviews 1 and 2.
- **Read in part:**
  - `hypothesis-evaluation.md`: *Occurrence parts* and *Derived verdicts* (with E1 and E5).
  - `templates.md`: *Pre-registration* and *Independent review record*.
  - `memory.md`: the first 30 lines.
  - Both modules and the test file: the changed parts and their helpers.
- **You cannot take from me anything about the decision card:** I cannot see it.

## Commands and results

Run in the worktree with `PYTHONDONTWRITEBYTECODE=1`.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 469 tests, OK |
| the same on an export of `148c3af` | 465 tests, OK |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches |
| `repository_intelligence.py … verify` | fresh |
| `repository_gate.py … --base 148c3af… --head HEAD` | passed |

`git status --short` was empty at the end. My scripts are in `/tmp/rv236val-3-scratch/scripts`: `ast_cmp.py`, `probe.py`, `pipe.py`, `pipe2.py`, `ctl.py`, `tab.py`, `num.py`, `rec.py`. The parser was `cmarkgfm 2025.10.22`, in a venv there.

## Items 1 to 6

**1. Review 2's findings.** All seven are corrected in every place that review 2 names.
- M1, M2, N1, N2 and N4 use its words.
- N3 adds "of up to three digits". This is listed and justified: a line that begins with `1000.` or `2026.` is read, on `main` and head.
- N5: both texts are re-wrapped. The docstring words are unchanged.
- The test input added for N2 is listed as a difference.

**2. New and changed sentences.**
- **Comment on the three forms.** The added sentence about `>` in an attribute value is true; `title="ab"` is reported and `title="a>b"` is not. "An inline link" with "(the exceptions are at the end)" is false (M1).
- **Test comments.** True. cmark-gfm shows the first tab input's field line as running text with a list under it, and the second as running text throughout. The function reads the answer's line as the next item in both.
- **Records, recomputed.**
  - 469 and 465 tests.
  - 622 Markdown files at `3a30547`, 11 field lines, 4 files true, no tab in a field line. The head tree has 634 files and the same 11, 4 and 0.
  - I found no record with a line of the forms named under *What is not settled*.
  - Neither merge of `main` changed a validator module or its tests.
- **What they say of review 2** matches the filed report: the outcome, two false sentences, five non-material points and the round limit.
- **What they say of the decision** matches the task: 19:16 UTC and the option "Виправити й звірити". The corrections' commit (`9c83f74`, 19:02 UTC) is earlier, as the record says.
- **Merge resolution.** Both `CHANGELOG.md` entries and both memory entries are kept. The base line and the test count were updated correctly.

**3. No condition changed.** With docstrings removed, the syntax trees of both modules are identical at `92f9f87`, `1155eea` and head.

**4. New test case and test comments.** Each holds what it says. The new input is hidden only because of the `>` in the attribute.

**5. The whole change.** Apart from M1, I found nothing material that remains. M1's behaviour is the same on `main`, and the false "a link … does not hide" wording came from `main`; this change edits the sentence.

**6. Commands.** See the table.

## Material findings

**M1. The comment says an inline link or a tag does not hide a phrase except as listed; several that are not listed do.**
- **Location:** `tools/repository_validator/evidence_matrix.py`, lines 1298–1300 (the claim) and 1305–1310 (the list of exceptions).
- **Present text of the claim:** "so that emphasis, an inline link, a tag or a run of white space (a doubled or non-breaking space) inside a phrase does not hide a word of the list (the exceptions are at the end)".
- **Evidence:** each input below, put in an occurrence-part sentence and run through the validator, is **not** reported. cmark-gfm shows each as a link or a tag around "due to". The link rows I also ran on `main`, with the same result, except the title with `". "` and those with an empty-text or title-bracket form, which I ran on head only.
  - `due [to]() adoption` (empty address)
  - `due [](u) to adoption` (empty text)
  - `due [to [1]](u) adoption` and `due [to\]](u) adoption` (bracket in the text)
  - `due [to](a(b)c) adoption` and `[due](u "a) b") to adoption` (`)` in the address or title)
  - `due <span style="color: red">to</span> adoption` and `due [to](u "v. 2") adoption`. The check splits sentences at `. ; : ! ?` before a space, also inside a tag or a title. The tag has a space beside it and no earlier `<`, so the comment says it is found.
- **Replacement** for lines 1305–1310, from "comparison signs around it." to "backslash.":
```
        # comparison signs around it. A tag between two words of a phrase still
        # hides it when no space stands beside the tag. A tag anywhere in a
        # phrase can hide it when a "<" stands earlier in the sentence with no
        # ">" between, or when ">" stands inside an attribute value. So can an
        # inline link whose text holds a bracket, whose address or title holds
        # ")", or whose text or address is empty, and so can a tag or a link
        # title that holds ".", ";", ":", "!" or "?" before a space, where the
        # check ends the sentence. So do a reference-style link or an image
        # inside the phrase, a character entity such as "&nbsp;" and a line
        # break written with a backslash.
```
This also repairs a smaller fault in the unchanged words "A tag inside a phrase still hides it when no space stands beside the tag": `d<b>u</b>e to adoption` has no space beside the tags and is reported. It is a comment change only. After it, rerun the tests and RI `verify`.

## Non-material points

**N1. The record's list of limits is now shorter than the comment's.** Implementation record, line 32.
- **Present:** "(a tag when no space stands beside it, or after a `<` with no `>` between). Independent review reads such sentences."
- **Replacement:** "(a tag when no space stands beside it, after a `<` with no `>` between, or with `>` inside an attribute value), and so can some inline links and a sentence mark inside a tag or a link title (see the comment on the three forms). Independent review reads such sentences."

**N2. The number form is stated more widely than it is.** Implementation record, line 34. A wrapped line indented deeper than the field's list mark is read, and so is `10 results already seen`.
- **Present:** "a wrapped line that begins with a number of up to three digits other than 1, such as `10.`,"
- **Replacement:** "a wrapped line, indented no deeper than the field's list mark (or not at all where the field has none), that begins with a number of up to three digits other than 1 followed by `.` or `)`, such as `10.`; a wrapped line that begins"

Then the sentence goes on: "with `#` after four or more spaces, or with `|`; and an answer …".

**N3. The handoff names less than was decided.** `governance/memory.md`, line 20.
- **Present:** "to have them corrected and only the corrected lines read again."
- **Replacement:** "to have the points of review 2 corrected and only the corrected lines read again."

After N1 to N3, rebuild and verify RI.

## Matters for the maintainer

- **Decision needed.** This is the third `Corrections required` on this change, beyond the round limit. The choice is to correct M1 (comment text only), accept with a recorded limit, or stop. An acceptance is not `Confirmed`.
- **My position.** M1 changes no result: the behaviour is as on `main`, and a search of the built register found no `<span` and no empty link. A recorded limit would be reasonable if you prefer not to open another round. The `style="color: red"` form is the most ordinary of the missed inputs.
- **Where a code change would belong.** Making the check catch these forms would change conditions and need tests, so it belongs in a separate change.

## Limits

- I am a Claude-family model, like the author and both earlier reviewers. This is no model-diversity check.
- I cannot see the decision card. I also cannot check the author's proposal to the maintainer, or which change the card's other item is.
- I could not reproduce the 22 changes or the 30,000-document figures, or check when they were run. I ran no mutation tests of my own; I rely on the unchanged syntax trees.
- My inputs for M1 are examples. I did not search the link and tag forms exhaustively, so the proposed list may still be incomplete.
- I did not open the pull request, its CI or the issue. I opened no original source, since no source use changes.
- My first command listed the file names in `/tmp/s177h/p236/round8`; I opened only the task file.
- The harness injected `CLAUDE.md` and the two skill texts from the checkout under `/home/user`; I also read the worktree copies of the skills. Background notes that came with my spawn were not used.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (session of #236)
- **Independent reviewer:** `independent-reviewer` role
- **Reviewer model ID and session:** `claude-sonnet-5-6`, subagent session of 2026-12-28
- **Access to the author's notes or session:** none, apart from the task file
- **Flow reviewed:** validator maintenance, #236 step 7 (the corrections after review 2)
- **Materials independently checked:** as listed above
- **Originals opened by the reviewer (exact version and location; unopened originals):** none; not applicable
- **Numbers recomputed (script or method):** 469 and 465 tests; 622 and 634 files; 11 field lines; by script (`rec.py`)
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable
- **Full-check scope and sampled uses:** all corrections since `1155eea` and the merge resolution; no sampling
- **Review round:** 3, by the maintainer's decision after two
- **verification_id confirmed by this review:** none
- **Model-diversity check for the cluster:** not applicable; no verdict is merged
- **Outcome:** Corrections required
- **Discrepancies found:** M1; N1 to N3
- **Corrections completed:** none at this head
- **Human decision required:** yes, under the round limit
- **Review date:** 2026-12-28

**Outcome: Corrections required**
