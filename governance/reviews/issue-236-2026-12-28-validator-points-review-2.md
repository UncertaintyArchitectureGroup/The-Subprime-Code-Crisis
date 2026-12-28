# Issue #236, step 7: independent review 2 of the five validator points (the corrections)

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6`, a **Claude-family model**, clean subagent session.
- **Author:** `claude-opus-5-6`.
- **Finished:** 2026-12-28, 18:57 UTC (last `date -u` before writing this report).
- **Reviewed head:** `1155eea81f7b33c94001bda3a7c30d32e46fc522`. **Base:** `5db0f8a0031014a87ef68cb7dd9732f48227dd07`. Review 1 head: `92f9f87cdc684a95fff908d0be05e6550d0c8bdf`.
- **Outcome: Corrections required** (two material findings, both false sentences written after review 1; no code defect).
- **Round limit:** this is the second `Corrections required` on this change. Under `AGENTS.md` and `independent-review.md` (M9), the next step goes to the maintainer.

## Start-of-work declaration

- **Issue and plan:** #236, step 7; live plan #143. I did not fetch either from GitHub.
- **Flow:** validator maintenance. No source flow, no Source ID, no evidence review or integration audit.
- **Scope:** `git diff 92f9f87..1155eea` without the generated RI file, then `5db0f8a..1155eea` for item 5.
- **Content synchronization:** required (validator behaviour and records).
- **Read in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, both skills, `independent-review.md`, the work-records README, the implementation record, the work record and review 1.
- **Read in part:**
  - `hypothesis-evaluation.md`: *Occurrence parts* and *Derived verdicts* with E1 and E5.
  - `templates.md`: *Pre-registration* and *Independent review record*.
  - `memory.md`: the first 30 lines.
  - Review 3 of version 3: the matching lines only.
  - Both modules: the changed parts and their callers.

## Commands and results

Run in `/tmp/rv236val-2` with `PYTHONDONTWRITEBYTECODE=1`.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 469 tests, OK |
| the same on an export of `5db0f8a` | 465 tests, OK |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches |
| `repository_intelligence.py … verify` | fresh |
| `repository_gate.py … --base 5db0f8a… --head HEAD` | passed |

`git status --short` was empty. My scripts are in `/tmp/rv236val-2-scratch`: `probe.py` (wording), `enum_matrices.py` (matrices), `rc.py` (record check over the repository), `forms.py`, `lost.py`, `gained.py`, `mut.py` and `mut_main.py`. The parser was `cmarkgfm` from PyPI, installed in a venv there.

## Items 1 to 6

**1. Review 1's findings.** M1 to M4 and N1 to N4 are each corrected in every place that review 1 names. The replacement texts match its words. The differences (two added tests for M3 and M4, the fitted wording for N3, the interim state for N4) are listed in the record, and I find them justified. The defect I found in the M3 test is M2 below.

**2. New and changed sentences.**
- **What hides a phrase.** I ran 40 inputs on head and `main`, with the same result on both.
  - Still hidden, as the comment says: a tag with no space on either side; a tag after an earlier `<` with no `>` (also a `<` in code); reference, collapsed and shortcut links; an image; `&nbsp;` and `&#32;`; a backslash line break.
  - Found, as expected: a tag with a space beside it; `<` followed by `>` before the phrase; emphasis; inline links; doubled or non-breaking space.
  - Exceptions the comment does not name are in N1 and N2.
- **History clause.** "Before version 3 it was searched uncollapsed, and it was the only form" is true (`f79b491`, then `bd2dc1f`).
- **Tabs.** The docstring is true. In 56,250 generated documents, head lost 1,968 reports that `main` gives.
  - Where the field renders as a real field line, all 496 losses are correct: the answer is in a sibling item.
  - The rest have the field rendered as running text (848) or as code (624).
- **Contrary rows.** With a `Weakens` `Moderate` row and `Not assessed`, over every label, direction and override:
  - Without a `Supports` row, `main` passes 6 forms (label `Open`, or an override to `Open`) and head passes none.
  - With a `Supports` row, neither passes any.
  - M2 of review 1 and the new comments are therefore true.
- **Records, recomputed:**
  - 469 and 465 tests.
  - 622 Markdown files at `3a30547`; 11 field lines, 4 files true, no tab in a field line; the same with base and head code, and on the head tree.
  - No record has a line of the forms named under *What is not settled*.
  - What the record says of review 1 matches the report.
  - One record sentence is false (M1).
- `CHANGELOG.md`, `memory.md` and the work record's state are true against the diff.

**3. No condition changed.** The syntax trees of both modules, with docstrings removed, are identical at `92f9f87` and at head.

**4. Tests.** I made 37 one-at-a-time changes in a copy and ran the two test files; every one was caught. They covered:
- tab widths 1, 2, 3, 5, 6 and 8, no expansion, the wrong order and each call site;
- the item, number, heading and quote patterns;
- the white-space forms and dropping each of the three forms;
- six ways of making a "hidden" input visible;
- six variants of the graded condition.

On `main`'s code and tests, five older branches survive (`[-*+]`, `{1,2}`, bare `##`, seven number signs, two quote marks), so row 2 of the record holds. One new test comment is false (M2).

**5. The whole change.** Apart from M1 and M2 I found nothing material. The new report matches E1 and occurrence rule 7, and the repository passes.

**6. Commands.** See the table above.

## Material findings

**M1. The record points to the wrong bullet.** `governance/reviews/issue-236-2026-12-28-validator-points-implementation.md`, line 52.
- **Present:** "and the last point under *What is not settled* names the forms that review 1 found missed before and after the change."
- **Evidence:** the last point (line 35) is "This record says nothing about the four wording repairs…". The forms are in the third of four points (line 34).
- **Replacement:** "and the third point under *What is not settled* names the forms that review 1 found missed before and after the change."

**M2. A new test comment is false for one of its two inputs.** `tests/repository_validator/test_relabelled_matrix.py`, lines 700–703.
- **Present:**
```
        # Pinned limit, stated in the function (independent review 1 of step
        # 7, M3): Markdown shows the field line as running text with the
        # answer listed under it, and the function reads the answer as the
        # next item.
```
- **Input:** `"- Part A\n\t\t- Written before assessing:\n\t  - retrospective"`.
- **Evidence:** cmark-gfm gives `<li>Part A\n- Written before assessing:\n- retrospective</li>`. The answer is not listed; it is running text too. Only the first input gives a list.
- **Replacement:**
```
        # Pinned limit, stated in the function (independent review 1 of step
        # 7, M3): Markdown shows each field line as running text with the
        # answer under it (as a list in the first input, as running text in
        # the second), and the function reads the answer's line as the next
        # item.
```

After M1, rebuild and verify RI.

## Non-material points

**N1. The earlier sentence of the same comment is broader than its new exceptions.** `tools/repository_validator/evidence_matrix.py`, lines 1297–1300. "emphasis, a link, a tag or a run of white space … inside a phrase does not hide a word of the list" is then limited for reference links and some tags. Replace "a link, a tag or a run of white space" with "an inline link, a tag or a run of white space", and after "does not hide a word of the list" add "(the exceptions are at the end)".

**N2. One more way a tag hides a phrase.** Same file, lines 1304–1308. `due <span title="a>b">to</span>` is hidden, with a space beside the tag and no earlier `<`. After "with no ">" between." add `A tag with ">" inside an attribute value can hide it too.`

**N3. The list of missed number forms is narrow.** Implementation record, line 34. A wrapped line beginning `2.` or `100.` is missed just as `10.` is, on `main` and head. Replace "begins with a number of two digits" with "begins with a number other than 1, such as `10.`".

**N4. The work record keeps the wording that review 1's N1 corrected elsewhere.** `governance/work-records/2026-12-28-issue-236-validator-points.toml`, line 15. Replace "enforces a sentence that the playbook already has" with "enforces the E1 table that the playbook already has". Do it before merge, because merged work records are not edited.

**N5. Two overlong lines left by the edits.** `evidence_matrix.py` line 1297 and `derived_verdict.py` line 147. Re-wrap them; the words stay the same.

## Matters for the maintainer

- **Decision needed under the round limit:** correct M1 and M2 (text only, with the replacements above), accept with a recorded limit, or stop. An acceptance is not `Confirmed`.
- **Tabs also add some reports.** The same generated set gave 2,076 new reports, 344 of them for an answer that sits in a sibling item. This is the over-reading side that the record already calls safe.

## Limits

- I am a Claude-family model, like the author and the reviewer of review 1. This is no model-diversity check.
- I could not reproduce the author's 22 changes, "two passed at first", the 30,000-document figures or "misses none of them".
- I could not compare review 1 as filed with what its session returned.
- I did not open the pull request, its CI, the issue or the maintainer's approvals.
- My generated documents and my reading of rendered HTML are my own simplification, so the counts depend on them.
- I opened no original source, since no source use changes.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (session of #236)
- **Independent reviewer:** `independent-reviewer` role
- **Reviewer model ID and session:** `claude-sonnet-5-6`, subagent session of 2026-12-28
- **Access to the author's notes or session:** none, apart from the task file. Background notes that came with my spawn are unrelated and I did not use them.
- **Flow reviewed:** validator maintenance, #236 step 7 (repeat review of the corrections)
- **Materials independently checked:** as listed above
- **Originals opened by the reviewer:** none; not applicable
- **Numbers recomputed:** 469 and 465 tests; 622 files; 11 field lines; by script
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable
- **Full-check scope and sampled uses:** all corrections since `92f9f87`; no sampling
- **Review round:** 2
- **verification_id confirmed by this review:** none
- **Model-diversity check for the cluster:** not applicable; no verdict is merged
- **Outcome:** Corrections required
- **Discrepancies found:** M1, M2; N1 to N5
- **Corrections completed:** none at this head
- **Human decision required:** yes, under the round limit
- **Review date:** 2026-12-28

**Outcome: Corrections required**
