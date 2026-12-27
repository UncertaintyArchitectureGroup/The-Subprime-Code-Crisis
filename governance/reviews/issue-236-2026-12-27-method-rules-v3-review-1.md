# Issue #236: version 3 of the labelling rules — independent review 1

- **Reviewer:** independent reviewer role, `claude-opus-5-6`, a Claude-family model, in a clean subagent session of the coordinator.
- **Author:** `claude-fable-5-2`, also Claude-family.
- **Date:** 2026-12-27.
- **Head and base:** head `d8d58d28a40418bd92dc3485e9377cda754fb2ea`, base `0d98eec418389a5b3e48ac1a97bf4c25233fb42c`. Reviewed in worktree `/tmp/rv236v3-1`, which was clean before and after.
- **Outcome: Confirmed.** No material findings. There are 9 non-material points and 3 matters for the maintainer.

## Start-of-work declaration

- **Issue and plan:** #236; live plan #143. **Role:** `independent-reviewer`. **Flow:** governance and method change, with no source flow.
- **Source IDs in scope:** none, because no use or status changes. Evidence review: No. Integration audit: No. Content synchronization: Yes, assessed under item 8.
- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `CONTRIBUTING.md`, the role file and both skills
  - `governance/independent-review.md`, `governance/hypothesis-evaluation.md`, `governance/templates.md`, `governance/work-records/README.md`
  - `strength-rater.md`, the implementation record, the work record, and the diff without generated RI
  - The four changed tool files at head, `test_relabelled_matrix.py`, and both parts of draft 4
- **Read in part:**
  - `test_validator.py`: diff only.
  - `test_rating_compare.py`: the part before the new tests, plus the diff.
  - Issue body: long lines cut.
  - Red-team report 3: nearly all, lines cut at 900 characters. Report 2: by search. Report 1: fetched, not read.

## Primary data

I fetched the six named comments and the issue body with `gh api … --jq .body`, plus the body of #242 for one statement in `memory.md`.

I compared section 2 of the live approved comment with the author's pre-edit copy `/tmp/s177h/p236/v3impl/live-a.md`. It is identical. The other differences in both comments are the announced corrections. This rests on the author's copies. The maintainer's decision cards are not visible to me, so the approvals rest on the author's account.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py … verify` | fresh |
| `hypothesis_register.py check` | matches |
| `unittest discover` at head | 368 tests, OK |
| `unittest discover` at base (exported copy) | 352 tests, OK |
| `repository_gate.py … --base 0d98eec --head HEAD` | passed |

My scripts are in `/tmp/rev236v3r1`:
- `compare.py`: text comparison
- `attack.py`: my own matrices, records and tables
- `reg.py`: old validator against new on the real register
- `links.py`: links and anchors

Core of the text comparison:
```python
n=lambda s:' '.join(s.split())
# b[k] = the '>' lines under "**(k)" in section 2, with '> ' removed
for k,v in b.items(): print(k, n(head).count(n(v)), n(base).count(n(v)))
# then split head and base into bullets/paragraphs; list units that are
# in head, not in base, and not inside any approved block
```

## What I checked

**1. Rule text: matches the approved text.**
- All sixteen blocks (a) to (p) occur exactly once in the head file and not in the base, with no wording difference.
- They stand in the order a, b, c, d, e, p, f to o. (p) follows (e), as the draft says.
- The only new or changed unit outside the blocks is the paragraph "What the validator checks …". All 201 unchanged units keep their order.

**2. `AGENTS.md` sentence: word for word the proposal.**
- It is the only change to that file, and it follows naturally from the strength-rater exception.
- It is tied to what the re-labelling rules require "for a direction labelling", so it gives no licence to alter briefs for an E6 rating. The rules control what may be removed: a script, a filed list, and the record's fields kept.
- A labeller cannot check the removals. The rule text leaves that to independent review.
- I found no contradicting sentence in `AGENTS.md`, the playbook or a role file.

**3. Validator paragraph: every claimed check has code, and each new one has a test.**
- No code claims to do anything on the "cannot check" lists.
- Three statements are broader than the code (points 1 to 3), and the "cannot check" list has gaps (point 4).

**4. Templates and role file: true to the rules.** Two instructions in the role file go slightly beyond the rule text (point 5).

**5. Consistency.** 133 relative links and anchors in six changed files all resolve. I found two defects in the approved wording and one gap about the interim state (M1 to M3).

**6. Code.** Results of my cases:

- **(i) Record file, occurrence part**

| `Written before assessing` answer | Result |
| --- | --- |
| Bold name, block quote, capitals, "Retrospective.", the template answer, a file with two parts of which one is retrospective | rejected, as stated |
| "this is not retrospective"; field missing | passes, as stated |
| "no results already seen" | rejected, a false alarm |
| Answer on the next line, "results" / "already seen" split over a line, numbered list, table row, "(retrospective)" | passes (point 1) |

- **(ii) Causal matrix with a retrospective record path:** passes, as stated.
- **(iii) Record path that leaves the repository**, through `..` or a symlink: the file is not read, and no issue is raised (point 2).
- **(iv) `outside-population`:** accepted only on `Not informative` rows, in both matrix kinds. It is rejected on the other four directions, in capitals, and with a second code. It counts under `not informative`, not `null`.
- **(v) The three words:** caught in capitals, across a line break, in list items and in block quotes. "cause" and "causing" alone pass, as stated. Exceptions are in point 3.
- **(vi) Override to `Supported within scope`** on a `Moderate` row at `Low` certainty: rejected, whether the line names `Provisional support` or falsely names `Supported within scope`.
- **(vii) `rating_compare.py --direction`**
  - Odd spacing is accepted.
  - Capitals, an empty cell, a trailing comma, `no-mesure`, `ALT3` and `-` are reported.
  - A known code on a direction it does not fit passes, as stated.
  - `ALT-99` and `H9` pass because only the ID form is checked. The docstring says so.
  - Backticks give one false difference (point 6).

**Existing matrices:** all 15 four-column and 4 five-column matrices give the same result under old and new code: no issues. The new tuple order changes only the list of codes inside one error message.

**7. Tests.** Run against the old code, 11 of the 16 new tests fail. The other five pin behaviour that already held: both override tests, the null count, causal parts exempt, and "cause"/"causing". Behaviours without a test are in point 7.

**8. Records.**
- The work record is valid and true. Its `independent_review` value is a placeholder.
- Test counts (11, 2 and 3 new; 368 and 352) and "sixteen passages" are right.
- The `memory.md` entry is true, including its line on #242. No record claims a review outcome.
- One CHANGELOG clause is inaccurate (point 8). The implementation record's list of differences is incomplete in small ways (points 5 and 9).

**9. Adoption.**
- Nothing under `research/`, `report/`, `evidence/` or `protocols/` changed.
- No sentence presents the new rules as already applied to a matrix.
- The merged HUM-3 matrices and card pass the validator at head.
- The rule text does not clearly say what binds them until they are labelled again (M3).

**10.** See the command table.

## Material findings

None.

## Non-material points

1. **The record check misses some answers** (`derived_verdict.py`, `_WRITTEN_BEFORE_RE` and `record_says_results_seen`). The playbook paragraph says the check covers a file that "answers" the field.
   - *Failing input:* `- Written before assessing:\n  retrospective: results already seen` passes.
   - *Fix:* read the value to the end of its paragraph or list item, joining indented lines with a space. Accept `1.` as a list marker. Add a test.
   - *Or* add to the paragraph's "cannot check" list: "an answer that does not begin on the line of the field".
   - The rule still binds and review still checks it, so I do not hold this material.

2. **A record that exists but is not read passes silently.**
   - *Failing input:* `record: governance/reviews/../../../out.md`, where the file exists. The same happens with a non-UTF-8 file.
   - Accepting `..` in the path is older behaviour. The silent pass of the new check is not.
   - *Fix:* for an occurrence part, when the path exists and `read_text` returns `None`, report `derived-verdict-record-invalid` with "the record cannot be read inside the repository". Test both cases. The existing assertion `codes(text, {}) == []` then changes.

3. **The wording check covers less than "every sentence of the register".**
   - Table cells and headings are skipped. `owing  to` (two spaces), `*owing* to` and a non-breaking space also pass.
   - The table and heading gap is older; the sentence was restated here.
   - *Fix in the paragraph:* replace "in every sentence of the register that names the part" with "in every prose sentence of the register that names the part (not in headings or table cells)".
   - *Fix in `_relabelled_issues`:* search `" ".join(visible_text(sentence).split())`.

4. **The "cannot check" list omits some new duties.** Add: "that the labelling record lists every changed label and gives an answer for each measurement rival; that the independent reviewer confirmed the rows that need it; that the card reports a neighbour from a setting the label does not name;".

5. **The role file goes slightly beyond the rules** (`strength-rater.md`). "Where it differs from the record or from the rules, follow the record and the rules, and say so" and "If you see one all the same, say so in your output" are sensible, but passage (g) does not contain them. The implementation record says *Task text* only "restate[s] passage (g)".
   - *Fix:* add to item 4 of the record's list of differences: "Two instructions are the author's additions: to follow the record and the rules where the task text differs from them, and to report an earlier judgment that the labeller sees."

6. **Backticks around each item give a false "reason differs"** (`rating_compare.py`, `reason_differences`).
   - *Failing input:* rater A writes `` `neighbour`, `ALT-3` `` and rater B writes `neighbour, ALT-3`. `unknown_reasons` accepts both, but the row is reported as different and the exit status is 1.
   - *Fix:* in `items()`, use `item.strip().strip("`").strip()`, and the same in `unknown_reasons`. Add a test. The difference predates this change.

7. **Behaviours without a test:** the order of `NOT_INFORMATIVE_CODES` (only its length is tested), a symlink that leaves the repository, an unreadable record, and the three new words in capitals.
   - *Fix:* assert the exact tuple, and add one case for each of the others.
   - The code comment above `_ATTRIBUTION_RE` also gives a reason that does not follow. Replace it with: "'cause' and 'causing' are not in the list; independent review checks the sense of those forms."

8. **CHANGELOG, third bullet.** "An undefined measure or denominator is now handled once" is not accurate, because rule 6 still gives such a row `Weak`. Replace the sentence with: "An undefined measure or denominator no longer sets a start of certainty (rule 7): rule 5 blocks a row that reports the stated change, and rule 6 still rates such a row `Weak`."
   - In the second bullet, "the task text quotes the record word for word" should read "the task text quotes the record word for word or names the field to quote".

9. **Implementation record, item 5** ("fails closed, and is narrow"). If points 1 and 2 are not fixed in code, add: "An answer that starts on the next line, and a record that cannot be read inside the repository, are not reported."

## Matters for the maintainer

The wording in M1 and M2 is approved text, copied faithfully. None of the three changes a current HUM-3 label or verdict.

**M1. Two rules give different codes for one kind of occurrence row.**
- Take a named neighbour from a setting the label does not name, with an undetected and imprecise result.
- Rule 5 says "the row is `Not informative` (`outside-population`)". The order in passage (a) puts `null-imprecise` first. The choice changes the `null` count.
- *Proposed addition* at the end of the rule 5 item *The codes `no-exposure` and `outside-population`*: "For such a row `outside-population` comes before `mixed-results` and `null-imprecise`; `no-measure`, `no-exposure` and `other-part` still come first."

**M2. Rule 7 gives no start of certainty to an occurrence part without a `Supports` row.**
- Rule 4 says `Weakened / rejected within scope` remains possible, and E1 needs certainty of at least `Low` for it. Rule 7 starts only from "the best `Supports` row". The gap was already in version 2.
- *Proposed replacement* for the opening words: "**Certainty** starts from how the best row that carries the direction was measured (for `Mixed / context-dependent`, the best row that bears on the proposition):".

**M3. The interim state is not in the rule text.**
- HUM-3 is already re-labelled, so "bind a matrix from its re-labelling" can be read as binding it to version 3 at once. That would include the new card list and the size in the record.
- The implementation record says HUM-3 stands under version 2 until it is labelled again. The rule text does not.
- *Proposed addition* at the end of *After a rule change*: "Until then the matrix, its card and its records stand under the rules they were labelled by, and the change that labels the matrix again applies the changed rules to all of them."

## Limits

- Reviewer and author are both Claude-family models, so this is no model-diversity check.
- The approved text contains sentences proposed by red-team reports of `claude-sonnet-5-6` and `claude-opus-5-6`, as the notes under each passage say. I share a model with the second, so my reading of its sentences is less independent.
- I opened no source original or brief, because no source use changes. The expected labels in draft 4 were not checked.
- How two labellers will apply the text is untested here.

## Independent review record

- Primary agent or reviewer: `claude-fable-5-2`
- Independent reviewer: `independent-reviewer` role
- Reviewer model ID and session: `claude-opus-5-6`, subagent session of 2026-12-27
- Access to the author's notes or session: `live-a.md` and `live-b.md` only, for the pre-edit comparison; the red-team reports and drafts as public comments
- Flow reviewed: governance and method change (#236)
- Materials independently checked: as listed above
- Originals opened by the reviewer: none; not applicable, no source use changed
- Numbers recomputed: 16 passages, 368 and 352 tests, 11 + 2 + 3 new tests, 15 + 4 matrices, by script
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not applicable, no comparison changed
- Full-check scope and sampled uses: all sixteen passages, the `AGENTS.md` sentence, the validator paragraph and all changed code; no sampling
- Review round: 1
- verification_id confirmed by this review: none
- Model-diversity check for the cluster: not applicable; this change merges no verdict
- Outcome: Confirmed
- Discrepancies found: 9 non-material points, 3 matters for the maintainer
- Corrections completed: none at this head
- Human decision required: M1 to M3, now or in a later change; not a condition of this outcome
- Review date: 2026-12-27

**Outcome: Confirmed**

This covers head `d8d58d2` only. Any correction made afterwards needs a check of that delta.
