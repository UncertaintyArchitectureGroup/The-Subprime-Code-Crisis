# Issue #236: version 3 of the labelling rules — independent review 3 (the changes after review 2)

- **Reviewer:** `independent-reviewer` role, `claude-opus-5-6`, a Claude-family model, in a clean subagent session. Review 1 was made by the same model in another session.
- **Author:** `claude-fable-5-2`. Review 2, and the patch applied for its point 2, are by `claude-sonnet-5-6`.
- **Date:** 2026-12-27.
- **Reviewed head:** `bd2dc1fe8385c5cc59ffd653a146d2794d0a0273`. Review 1 read `d8d58d2`; review 2 read `e28f08a`. **Base:** `0d98eec`.
- **Outcome: Confirmed**, for the delta `e28f08a..bd2dc1f`. No material finding; 5 non-material points. None has to be fixed before merge.

## Start-of-work declaration

- **Issue and plan:** #236; live plan #143. **Flow:** governance and method change, no source flow.
- **Source IDs in scope:** none. Evidence review: No. Integration audit: No. Content synchronization: Yes. Independent reviewer: this one. Substantive-change discussion: not triggered by this review.
- **Scope:** the delta `e28f08a..bd2dc1f` and what it touched.
- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `CONTRIBUTING.md`, the role file, both skills
  - `governance/independent-review.md`, `governance/work-records/README.md`
  - the named sections of `governance/hypothesis-evaluation.md` and `governance/templates.md`
  - review 2, the implementation record, the work record
  - the delta without the generated RI file, and the named functions and constants
- **Read in part:** the changed test file (the shared helpers and the occurrence and record tests); of review 1, only M1 to M3.

## Commands and results

| Command (worktree, `PYTHONDONTWRITEBYTECODE=1`) | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py … verify` | fresh |
| `hypothesis_register.py check` | register matches |
| `unittest discover` at head | 371 tests, OK |
| `unittest discover` on an export of `0d98eec` | 352 tests, OK |
| `repository_gate.py … --base 0d98eec --head HEAD` | passed |

`git status --short` is empty afterwards. One git-ignored directory, `tools/__pycache__/` with `repository_gate.cpython-313.pyc`, appeared while the checks ran. The same directory appeared in my exports where I ran the suite, so the test suite is the likely cause. I left it there.

My scripts are in `/tmp/rv236v3-3-scratch`:
- `rec.py`: record answers
- `word.py`, `fuzz.py`: wording check
- `fix.py`: `RepositoryValidator` on a fixture repository
- `pass2.py`: the approved passages
- `md.py`: every Markdown file
- `mut.py`: my mutations
- `fx.py`: my proposed fixes

## 1. The seven points of review 2

| # | Fix asked for (shortened quote) | What the delta does | Verdict | Record true? |
| --- | --- | --- | --- | --- |
| 1 | "search both forms": `" ".join(sentence.split())`, or `visible_text(sentence)`; add the input as a case | Three forms, the first not collapsed; case added | A different fix that meets the point | Yes, except one stated reason (my point 1) |
| 2 | "stop at a blank line, a heading (`#{1,6}` followed by space or end of line), a table row, or a list item indented no deeper than the field's own. Keep deeper items, with their markers removed, and limit ordered markers to 1–3 digits" | Exactly this. The code is the same as review 2's `patch.py` | As written | Yes |
| 3 | `(?P<rest>[*_`?]*[ \t]*[:|].*)$`; add the `False` case | Same expression, case added | As written | Yes |
| 4 | Three `False` cases | All three, and further cases | As written, plus more | Yes |
| 5 | "an occurrence part that has no `Supports` row" | Replaced | As written | Yes |
| 6 | Three duties, and "in that field, or that answers it in another paragraph," | Added, with the new wrapped-line clause | As written, plus the clause | Yes |
| 7 | Set the work record to the outcome and file the report | Report filed in `d25dd3c`; the outcome waits for this review | Partly done, stated openly | Yes |

**Point 1, the stated difference.** It is sound overall.
- Review 2's two forms do miss "(p<0.001) rose owing **to** adoption (>10%)". They miss the same phrase with a link inside it too. Head reports both.
- In 600,000 random strings of my own, head missed nothing that `main`'s search or the search at `e28f08a` found.
- Head did miss 35 strings that review 2's two forms find. All need odd white space inside a phrase and a mark that joins the phrase to a letter (my point 1).
- The third form alone reports a few contrived texts that state no cause, such as `<with _AI_>` or "(n<10) with *AI* tools (>5)". This is the "with AI" class that review 2 noted and the code comment says fails closed.

**Point 2, the patch itself.** It behaves as specified. It leaves two small edge cases, tabs and one-space indents (my point 3), and some untested branches (my point 2).

**Point 7, the order.** It is acceptable.
- "Review unavailable" claims less than is true, and no rule needs `Confirmed` before the review exists.
- The Gate asks for `Confirmed` only for a `Verified` transition, and this change has none.
- The commit that files this report must set `independent_review = "Confirmed"` and rebuild RI. The PR must not be called ready for merge before that commit.

## 2. Code

**(a) `record_says_results_seen`.** `True` means the file is taken to say its results were seen.

| Input | Head | `e28f08a` | Agrees with the texts? |
| --- | --- | --- | --- |
| Review 2, point 2: both inputs | True | False | yes |
| Review 2, point 3 input | False | True | yes |
| Nested one or two levels, under a nested field, in single or double quotes, tab-indented | True | False | yes |
| Field at 2 spaces, nested item at one tab | False | False | **no** (my point 3) |
| Field at one tab, next item at 4 spaces | True | False | **no** (my point 3) |
| Next item indented by one space | True | False | the code comment yes; Markdown takes it as a sibling (my point 3) |
| Wrapped `#236` or `2025.`, own depth or deeper | True | False | yes |
| Wrapped `26. December`, deeper | True | False | yes |
| Wrapped `26. December`, own depth, or level with a nested field | False | False | yes, the stated limit |
| `# 236` with a space; bare `##` | False | False | yes, a heading |
| Table row; next item at the same depth or above | False | False | yes |
| Name in bold, italics or code marks, then a colon; `?:` | True | True | yes |
| `?` without a colon; no colon; a dash; `=`; "(E5):" between name and colon | False | True | yes, not the template's field |
| Plain field, then an indented list | True | False | yes |
| Plain field, then an unindented list | False | False | yes |
| Field in the first cell of a table row | True | True | yes |
| Field in a second cell, or as a column header | False | False | yes |
| Blank line, then the answer | False | False | yes, stated |
| Nested "Results already seen: none" | True | False | yes, the denial case fails closed |

- **Bypass in the template's form:** none found.
- **Natural forms that pass:** `Written before assessing (E5): retrospective: results already seen` and the form with a dash. They were rejected at `e28f08a` and pass now. That follows from the colon that review 2 asked for; `d8d58d2` did not see them either. The docstring says a record without the field is not seen.
- **False alarm in a normal record written in advance:** none found. A record with nested source IDs passes the full validator.
- **Differences from `e28f08a`:** every one I found follows from review 2's points 2 or 3.
- **End to end:** `RepositoryValidator` on a fixture repository gives the expected codes for eight records.

**(b) Wording check.**
- Head accepts nothing that `main` rejects. Its first form is `main`'s search with a longer list.
- Emphasis, a link, a doubled space or a non-breaking space inside a phrase, with comparison signs around it, is now reported.
- Ordinary comparisons such as "x<y and y>z" or "rose <10% -> >20%" are not reported.
- It is true of `main` that a listed word in a link's address is reported ("what-caused-it.md"). `e28f08a` did not report it.
- A tag with no space around it (`due<br>to`), and a tag inside a phrase that also has comparison signs around it, are not seen (my point 4). `main` missed them too.
- The register passes the validator.

**(c) Other code in the delta:** none.

## 3. The rule file

- The new clause is true of the code: `- …: no; read on\n26. December, results already seen` passes the validator.
- "In the paragraph or list item of the field" is now true for normal Markdown, apart from the tab case.
- "Every prose sentence" now holds for sentences with comparison signs.
- All sixteen passages, (a) to (p), occur exactly once at head and at `e28f08a`, and not at `0d98eec`, white space aside.
- The text before and after the validator paragraph is identical between `e28f08a` and head.
- `AGENTS.md`, `governance/templates.md`, `CHANGELOG.md`, `governance/memory.md` and `.claude/` are unchanged by the delta.

## 4. Tests

- **Counts confirmed:** 12, 3 and 4 new tests by file; 371 and 352 in all; no new test in the delta, and cases added to three existing tests.
- **Review 2's three untested stops** are now tested.
- **My own mutations:** eight conditions can be changed with all tests still passing (my point 2). One is the numbered-item stop, which the new rule-file clause describes.

## 5. Implementation record

**Verified by my own means:**
- the description of all seven points, and the behaviour described for points 1 to 3
- the test counts and the comparison of the sixteen passages
- the list of files not changed after review 2
- the same record answers at `e28f08a` and head on all 610 Markdown files (4 are `True` in both)
- the changed sentences elsewhere in the record

**Reproduced with the author's scripts:**
- 32 of 32 mutations make a test fail.
- 200,000 sentences give 5,378 that only head reports, and no class that head misses.

Both scripts measure what the record says. The sentence generator always puts a space after a phrase, so it cannot produce the case in my point 1. The third script gives no unexplained loss, and one gain that no single change explains; that document combines several of the changes.

**Could not verify:**
- that three kinds of test case came from the mutation run
- the maintainer's choices on the decision cards

**Other checks:** the record claims no outcome for this review. The filed review 2 reads as one complete report, and `git log` shows one commit (`d25dd3c`) and no later edit. I cannot compare it with the reviewer's own message.

## 6. M1 to M3

The delta changes nothing in the rule text that bears on them. The new paraphrase of M2 is fair: review 1's own title is "an occurrence part without a `Supports` row".

## Material findings

None.

## Non-material points

**1. The first form of the wording search should be collapsed after all** (`tools/repository_validator/evidence_matrix.py`, `_relabelled_issues`; implementation record, *Changes after review 2*, Point 1).
- *Failing input:* "In the COD-1 occurrence part the count rose with  AI_assisted tools." (two spaces). Review 2's fix reports it; head does not, because `visible_text` turns `AI_assisted` into `AIassisted`.
- *Code fix:* replace `_ATTRIBUTION_RE.search(sentence)` with `_ATTRIBUTION_RE.search(" ".join(sentence.split()))`, and add the input to `test_the_three_words_added_in_version_3_are_rejected`. Tried in a copy; the three test modules pass.
- *Record fix, if the code stays:* replace "The first form is not collapsed, because the two visible forms already read a doubled or non-breaking space as one." with "The first form is not collapsed; the two visible forms read a doubled or non-breaking space as one, except where a mark such as `_` joins the phrase to a letter (\"with  AI_assisted\"), which review 2's fix would report and this code does not."
- *When:* the code can wait. The record sentence can go, word for word, into the commit that files this report.

**2. Some branches of the record check have no test** (`test_what_a_record_says_about_itself`). Untested are the numbered-item stop, the three-digit limit from below, `*` and `+` as next items, a bare `##`, more than six `#`, a quoted heading and a double quote.
- *Fix:* add these `False` cases:
  - `"- Written before assessing: no; read on\n26. December. Results already seen then."`
  - `"- Written before assessing: yes\n100. Results already seen"`
  - `"- Written before assessing: yes\n* Note: results already seen"`
  - `"Written before assessing: yes\n##\nresults already seen"`
  - `"> Written before assessing: yes\n> ## Results already seen"`
  - `"> > - A\n> >   - Written before assessing: yes\n> >   - Note: results already seen"`
- Add this `True` case: `"- Written before assessing: no\n####### results already seen"`.
- With these cases in place, each of the eight mutations makes a test fail.
- *When:* can wait.

**3. Indentation is counted in characters, so a tab counts as one** (`tools/repository_validator/derived_verdict.py`, `record_says_results_seen`).
- *Failing inputs:*
  - `"  - Written before assessing:\n\t- retrospective"` returns `False`.
  - `"\t- Written before assessing: yes\n    - Note: results already seen"` returns `True`.
- *Fix:* add `.expandtabs(4)` to both `_QUOTE_RE.sub("", …)` results, and add both inputs as cases. Tried in a copy; the three test modules pass.
- An item indented by one space under a field at the margin is read as nested, though Markdown takes it as a sibling. It fails closed and needs no change.
- *When:* can wait.

**4. The code comment on tags says slightly too much** (`evidence_matrix.py`, "a tag or a run of white space … inside a phrase does not hide a word of the list").
- *Inputs not seen:* "rose due<br>to AI"; "(p<0.001) rose due <br>to AI (>10%)".
- *Fix:* add at the end of the comment: "A tag with no space beside it, or a tag inside a phrase that also has comparison signs around it, still hides the phrase."
- *When:* can wait.

**5. The work record still says "Review unavailable".**
- *Fix:* `independent_review = "Confirmed"`, in the commit that files this report, with RI rebuilt.
- *When:* before merge, as the author already plans.

If the author changes code for points 1 to 4 before merge, that needs its own delta check. I recommend leaving them for a later change.

## Matters for the maintainer

M1 to M3 still wait for a decision. Nothing new comes from this review.

## Limits

- I am a Claude-family model, as are the author and both earlier reviewers. This is no model-diversity check.
- I share a model with review 1.
- The approved rule text contains sentences proposed by red-team reports of `claude-sonnet-5-6` and `claude-opus-5-6`. I share a model with the second.
- I cannot see the decision cards; the approvals rest on the author's account.
- I opened the author's three scripts before running my own checks, not after as asked. My inputs, generator and mutations are my own, but I had seen the author's.
- I did not review the whole change again, and I opened no source, since no source use changes.

## Independent review record

- Primary agent or reviewer: `claude-fable-5-2`
- Independent reviewer: `independent-reviewer` role
- Reviewer model ID and session: `claude-opus-5-6`, subagent session of 2026-12-27
- Access to the author's notes or session: None, apart from the task text and copies of three author scripts
- Flow reviewed: governance and method change (#236)
- Materials independently checked: as listed above
- Originals opened by the reviewer: none; not applicable, no source use changed. The approved text was fetched from comment 8116896154
- Numbers recomputed: 16 passages; 371 and 352 tests; 12 + 3 + 4 new tests; 610 Markdown files; by script. 32 mutations and 5,378 sentences with the author's scripts
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not applicable, no comparison changed
- Full-check scope and sampled uses: all changed code, tests and texts of the delta; no sampling
- Review round: 3 (no earlier round returned `Corrections required`)
- verification_id confirmed by this review: none
- Model-diversity check for the cluster: not applicable; this change merges no verdict
- Outcome: Confirmed
- Discrepancies found: 5 non-material points
- Corrections completed: none at this head
- Human decision required: M1 to M3, now or later
- Review date: 2026-12-27

**Outcome: Confirmed.** It covers the delta `e28f08a..bd2dc1f`. Review 1 covers `d8d58d2`, and review 2 covers `d8d58d2..e28f08a`.
