# Issue #236, step 7: independent review 1 of the five validator points

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6`, a **Claude-family model**, clean subagent session.
- **Author:** `claude-opus-5-6`.
- **Who found the points:** `claude-opus-5-6` wrote both review 3 of the version 3 change (#243) and review 1, part A, of #245. Neither is my model. The author's model therefore also found all five points. Review 3's points build partly on review 2, which `claude-sonnet-5-6` (my model) wrote.
- **Finished:** 2026-12-28, 18:47 UTC (last `date -u`, just before this report was sent).
- **Reviewed head:** `92f9f87cdc684a95fff908d0be05e6550d0c8bdf`. **Base:** `5db0f8a0031014a87ef68cb7dd9732f48227dd07`.
- **Outcome: Corrections required** (four material findings).

## Start-of-work declaration

- **Issue and plan:** #236, step 7 of *Work after the pilot*; live plan #143.
- **Flow:** validator maintenance. No source flow.
- **Scope:** `git diff 5db0f8a..92f9f87`, without the generated RI file. No Source ID in scope; no evidence review or integration audit.
- **Content synchronization:** required (validator behaviour and records).
- **Substantive-change discussion:** not triggered by this review.
- **Read:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file and both skills.
  - `governance/independent-review.md`, the work-records README, the implementation record and the work record.
  - In `hypothesis-evaluation.md`: from *Direction and certainty* through *Occurrence parts* (the stretch I printed), and *Derived verdicts*.
  - In `templates.md`: *Pre-registration* and *Independent review record*.
  - All of `derived_verdict.py`; the parts of `evidence_matrix.py` that the diff touches and their callers; the test diff.
  - Review 3 of #243 in full; review 1 part A of #245 around note 3 and its findings, not every line.
  - The body of issue #236 (REST). I also saw the first 600 characters of several issue comments while searching.

## Commands and results

Run in `/tmp/rv236val-1` with `PYTHONDONTWRITEBYTECODE=1`.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 468 tests, OK |
| the same on an export of `5db0f8a` | 465 tests, OK |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `hypothesis_register.py check` | register matches |
| `repository_intelligence.py … verify` | fresh |
| `repository_gate.py … --base 5db0f8a… --head HEAD` | passed |

`git status --short` was empty afterwards. My scripts are in `/tmp/rv236val-1-scratch`: `mx.py` (matrices), `cm.py`, `gen.py`, `lost.py`, `wf.py` (record check against cmark-gfm), `word.py` (wording search), `mut.py`, `w5.py`, `n2.py` (tests) and `item5.py` (repository). The parser was `cmarkgfm 2025.10.22` from PyPI.

## 1. The new report

**(a) Do the rules ask for it?** Yes, by the E1 table rather than by any one sentence.
- "Material `Weakens`/`Contradicts` rows only, certainty at least `Low`" gives `Weakened`, and the same rows at `Very low` give `Open`. The table has no verdict for such rows without a certainty.
- "An `Open` verdict has no certainty: it is `Not assessed`, except a derived `Open` from material contrary rows at `Very low` certainty".
- Rule 7: "Certainty starts from how the best row that counts under E1 was measured (… or a `Weakens` or `Contradicts` row of strength `Moderate` or `Strong`…)".
- With a `Supports` row the rows derive `Mixed`, which has an assessed form only.

**Cases tried on `main` and head:**

| Case | `main` | head |
| --- | --- | --- |
| Against only, label `Open` | passes | new report |
| Override to `Provisional support`, derived `Open` | passes | new report |
| Bold cells | passes | new report |
| `Supports` beside, label `Open` | mismatch | mismatch and new report |
| `Supports` beside, label `Mixed` | direction | direction and new report |
| Strength `moderate` (lower case) | strength invalid | the same |
| Not `derived: yes` | passes | passes |

Occurrence parts are covered by the new test and the mutation "not occurrence". The check does not depend on the part name. I found no matrix that the rules allow and head rejects, and none of this form that still passes.

**(b) Message.** True wherever it prints, for causal and occurrence parts: without `Supports`, `Very low` derives `Open` and anything higher derives `Weakened`.

**(c) Second reports.** A matrix with no `Supports` row, labelled `Weakened` with an `Open` assessment, now gets three reports: direction, the new one, and "label … differs from the derived verdict 'Open'; change the label". The third comes from `main` and points to the wrong repair. The new report beside it gives the right one, so I ask for no change.

## 2. Wording search

- The record's example is right: "rose with  AI_assisted tools" (two spaces) passes on `main` and is reported at head.
- No loss: 1,000,000 random strings gave 0 reports lost and 67 gained.
- Misses beyond the stated limit, and the comment's sentences: see M4 and N3.

## 3. Tabs

**Where head is better.** Most fields that `main` missed because of tabs are now read. In my well-formed generator (74,011 documents) the fields missed fell from 5,581 to 1,799, and fields read too much fell from 2,504 to 1,870.

**"Results seen" for the reader, "no" for the function:**
- New at head: a tab makes a following line end the answer where `main` read on (M3). This was 509 of 46,290 documents in one generator and 465 of 74,011 in the other.
- Unchanged from `main`:
  - a wrapped "10. …" line;
  - a wrapped line indented four or more spaces that begins with `#`;
  - a wrapped line that begins with `|` but is no table;
  - `results&#32;already seen`;
  - a backslash line break inside the phrase.

**"Results seen" for the function, "no" for the reader:**
- A next item indented a little deeper than the field's marker but short of its content column.
- With a tab after a quote mark or under "1. ", head newly reads some such items. This is the safe side.

Without tabs, `main` and head agree. Ordered lists and nested lists behave as above. A field outside a list reads indented items, as before. A code block after the field is read by neither.

## 4. Tests

**Caught:**
- All ten mutations of the new condition.
- Removing `expandtabs`, expanding after the quote marks, and either call site on its own.
- Tab widths 1, 2, 3, 6 and 8.
- Going back to the raw sentence, `split(" ")`, or dropping the first form.

**Not caught:** tab width 5, and replacing only double spaces (N2).

**Older branches.** `[-*+]`, the numbered-item stop, `{1,2}`, the bare `##`, seven number signs and two quote marks each survive `main`'s tests and fail head's. The claim holds. `)` as a list mark and a heading of `{1,5}` or `{2,6}` signs still survive; neither is claimed.

**Test comments:** one is false (M1).

## 5. Effects on the repository

- Both validators pass head's tree with the same output.
- The record check agrees on all 622 Markdown files of `3a30547` and all 625 of head: 11 field lines, 4 true, no tab in a field line.
- None of the 19 matrices has the newly reported form.

## 6. Records

**Recomputed and true:** 468 and 465 tests, 622 files, the base `3a30547`, #245 merged at 18:37 UTC with `5db0f8a`, and no validator module changed by that merge. The memory entry and the work record are true against the diff. CHANGELOG bullets 2 and 3 are true; for bullet 1 see M2.

**No substantive-change discussion.** I agree for all five points.
- Points 1 to 4 add no obligation.
- Point 5 adds a rejection that the E1 table already implies (item 1a); see N1 for the citation.
- `governance/substantive-change-discussion.md`, named in my task, does not exist at this head. I judged against the `AGENTS.md` gate and *Governance change procedure*.

**Not reproducible:** the author's 22 changes, "two passed at first", and the figures 30,000, 2,757, 942, 3,510 and 3,191. My generators agree in direction (far fewer misses, no change without tabs) but not on "misses none", which holds at most for the author's documents (M3).

## Material findings

**M1. A comment in the code and one in a test are false.** With a material contrary row beside a `Supports` row, the verdict is `Mixed` whatever the certainty, and `main` already reports such a matrix when it is labelled `Open`.

`tools/repository_validator/derived_verdict.py`, lines 444–446. Present:
```
    # The other half of the same rule (E1): with a material contrary row the
    # verdict depends on the certainty, so the assessment is graded. Without
    # this check such a matrix would pass as an ungraded Open.
```
Replacement:
```
    # The other half of the same rule (E1): a material contrary row is graded.
    # Without a Supports row the verdict depends on the certainty, and without
    # this check such a matrix would pass as an ungraded Open; with a Supports
    # row it derives Mixed, which has an assessed form only.
```
`tests/repository_validator/test_derived_verdict.py`, lines 191–193. Present:
```
        # The other half of the graded Open: with a material contrary row the
        # verdict depends on the certainty (E1), so "Not assessed" is not for
        # such a matrix (#236, step 7).
```
Replacement:
```
        # The other half of the graded Open: a material contrary row is graded
        # (E1: without a Supports row the verdict depends on the certainty,
        # with one it is Mixed), so "Not assessed" is not for such a matrix
        # (#236, step 7).
```

**M2. The record says too much about what passed before.** Line 17, "Before" cell. On `main`, a matrix with a `Supports` row beside the contrary row was already reported (`derived-verdict-mismatch` or `evidence-matrix-assessment-direction`).
- Present: "A derived matrix with a `Weakens` or `Contradicts` row of strength `Moderate` or `Strong` and `certainty: Not assessed` passed."
- Replacement: "A derived matrix with no `Supports` row, a `Weakens` or `Contradicts` row of strength `Moderate` or `Strong` and `certainty: Not assessed` passed when its label was `Open`, or another label given by a verdict override."
- In CHANGELOG bullet 1, replace "The rule is not new; the validator did not check it." with "The rule is not new; the validator did not check it for a matrix without a `Supports` row."

**M3. The tab change loses some reports that `main` gives, and nothing says so.** The inputs are unevenly indented and narrow, but GitHub shows the field and the answer.
- Inputs (`main` True, head False):
  - `"- Part A\n\t10. Written before assessing:\n    1. retrospective"`. GitHub shows "10. Written before assessing:" as running text with "retrospective" listed under it.
  - `"- Part A\n\t\t- Written before assessing:\n\t  - retrospective"`.
- A code fix that keeps the pinned `False` cases is not obvious, so I ask for the limit to be stated.
- `derived_verdict.py`, lines 140–141. Present: "A wrapped line that begins like the next list item ends the answer as that item would."
- Replacement: "A wrapped line that begins like the next list item ends the answer as that item would. Because indentation is counted in columns, a tab can make such a line end the answer where a count of characters read on, for instance under a field line that Markdown shows as running text (indented far past the item above it, or numbered other than 1 under a paragraph)."
- In the record, add under *What is not settled*: "- Counting tabs in columns also ends the answer earlier than before for some unevenly indented lines that GitHub shows as running text; the generated documents of this record did not include them."

**M4. The comment on the three forms is wrong or incomplete on what still hides a phrase** (`evidence_matrix.py`, lines 1299–1306). It says "emphasis, a link, a tag or a run of white space … inside a phrase does not hide a word". The first sentence dates from `main`; the closing limit is new.

These all pass at head:
- `due [to][r]`, a reference link;
- `due&nbsp;to`;
- `due\ to`, which is what a backslash line break becomes once the lines are joined;
- `due ![to](i.png)`;
- `rose (p<0.001) due <br>to adoption`, with a `<` on one side only, so "comparison signs around it" understates the limit.

Present:
```
        # inside it and comparison signs around it. A tag with no space beside
        # it, or a tag inside a phrase that also has comparison signs around
        # it, still hides the phrase.
```
Replacement:
```
        # inside it and comparison signs around it. A tag inside a phrase still
        # hides it when no space stands beside the tag, or when a "<" stands
        # earlier in the sentence with no ">" between. So do a reference-style
        # link or an image inside the phrase, a character entity such as
        # "&nbsp;" and a line break written with a backslash.
```
In the record, line 32, replace the first two sentences with: "- A tag, a reference-style link, an image, a character entity or a backslash line break inside a phrase can still hide it (a tag when no space stands beside it, or after a `<` with no `>` between). Independent review reads such sentences."

## Non-material points

**N1. The record cites the wrong sentence for point 5.** "Any other `Open` uses the `Not assessed` form" does not itself forbid the old case. In *Scope and approval*, replace "point 5 enforces a sentence of E1, "any other `Open` uses the `Not assessed` form", read together with the graded `Open` for a part with a material row against it." with "point 5 enforces the E1 table, which gives a matrix with a material row against it a verdict only from a certainty (or `Mixed`, beside a `Supports` row)." In the work record, "which the rule E1 already asks for" can stay.

**N2. Two variants of changed conditions have no test.**
- In `test_the_three_words_added_in_version_3_are_rejected`, add `"In the COD-1 occurrence part the count rose with   AI_assisted tools."` (three spaces).
- In the `False` cases of `test_what_a_record_says_about_itself`, add `"- Part A\n    - Written before assessing: yes\n\t- Note: results already seen"`. It is False at width 4 and True at width 5; I checked both.

**N3. An ambiguous sentence in the comment** (lines 1293–1295). "which is what was searched before version 3 of the rules, with each run of white space read as one space" can be read as saying the spaces were collapsed then. Replace it with: "as written, with each run of white space read as one space (before version 3 of the rules it was searched uncollapsed, and it was the only form)".

**N4. The work record says `Review unavailable`.** Set `independent_review = "Corrections required"` when this report is filed, then the outcome of the repeat review. Rebuild RI.

## Matters for the maintainer

- The playbook has no sentence saying in words that a material contrary row must be graded; it follows from the table. A later rule proposal could say so.
- The record check still has the fail-open cases listed in item 3 as unchanged from `main`. They are outside this change.

## Limits

- I am a Claude-family model, as is the author. This is no model-diversity check.
- My cmark-gfm "reader" model is my own simplification: the field's list item, or its paragraph with a following list. Documents rendered as code were excluded. The counts depend on my generators.
- I did not open the pull request page or its CI, or verify the maintainer's approvals beyond the issue body.
- I opened no original source, since no source use changes.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (session of #236)
- **Independent reviewer:** `independent-reviewer` role
- **Reviewer model ID and session:** `claude-sonnet-5-6`, subagent session of 2026-12-28
- **Access to the author's notes or session:** none, apart from the task file. The coordinator's background notes that came with my spawn are unrelated to this change and I did not use them.
- **Flow reviewed:** validator maintenance, #236 step 7
- **Materials independently checked:** as listed above
- **Originals opened by the reviewer:** none; not applicable
- **Numbers recomputed:** tests 468 and 465; 622 and 625 Markdown files; 11 field lines; 19 matrices; by script
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable
- **Full-check scope and sampled uses:** all changed code, tests and record texts; no sampling
- **Review round:** 1
- **verification_id confirmed by this review:** none
- **Model-diversity check for the cluster:** not applicable; no verdict is merged
- **Outcome:** Corrections required
- **Discrepancies found:** M1 to M4, N1 to N4
- **Corrections completed:** none at this head
- **Human decision required:** none to make these corrections
- **Review date:** 2026-12-28

**Outcome: Corrections required**
