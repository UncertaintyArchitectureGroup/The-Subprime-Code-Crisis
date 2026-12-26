# Issue #236: Consistent / Not informative, coherence line and occurrence parts - independent review 2

- **Reviewer:** `claude-sonnet-5-6`, a Claude-family model, independent-reviewer role, with no access to the author's notes.
- **Author:** `claude-fable-5-2`, also Claude-family.
- **Date:** 2026-12-26.
- **Head / base:** `0988255` / `eb69246`, worktree `/tmp/rv236m2`. It was clean after my checks. I edited, committed and posted nothing. Scratch files are in `/tmp/rv236b.work`.

**Outcome: Confirmed.** I found no material discrepancy. Several non-material gaps remain, and two points need a maintainer answer before merge.

## Start-of-work declaration
Role: independent-reviewer. Issue #236 (plan #143), repeat review limited to F1-F4 and what their fixes touch. Flow: review of an approved method change. No Source ID changes use or status, so no evidence review or integration audit applies, and I opened no originals. Content synchronization: I checked the author's assessment and propose no new substantive change.

**Approval limit:** I cannot see the maintainer's decision cards. The approvals rest on the author's account.

## Read
- Bootstrap: `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `CONTRIBUTING.md`, the role file, both skills, `independent-review.md`, `status-model.md`, `hypothesis-evaluation.md` (whole), and the two named `templates.md` sections.
- Review 1; the correction diff (the validator code I read as it stands at head); the implementation record; the named functions; `rating_compare.py`; the added tests.
- Comment 8091201004 (version 2). The tool cut off the end of its objection table.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| RI `verify` | fresh |
| `tools/hypothesis_register.py check` | register matches the cards |
| `unittest discover` | 349 tests, OK |
| Repository Gate, `--base eb69246 --head HEAD` | passed |
| Same suite on an export of `eb69246` | 298 tests, OK |

- Scripts: `/tmp/rv236b.work/t.py` (invented matrices and system models) and `r.py` (real register and anchors).
- Claim check (E7): not checked, because no brief or source number changed.

## F1-F4

| Finding | Applied as written? | Evidence |
| --- | --- | --- |
| F1 occurrence guards | Yes. All six items, in every named place. | `Occurrence:`, `OCCURRENCE:`, `occurrence :`, `occurrence —`, `the occurrence:`, `occurrence:x` and `Occurrences:` each give `occurrence-label` and keep the other guards. All three failing system-model cells and the bare `COD-1, Provisional support` are now rejected. |
| F2 wrapped and other-section sentences | Yes | Both of review 1's wrapped inputs are caught. So are a split "due / to", bulleted and numbered list items, bold text, another card, and a sub-heading after the matrix. |
| F3 rubric, Strength, Start, strength-rater | Yes, with review 1's text | Checked at `hypothesis-evaluation.md` 289, 343-344 and 693-695, and in `.claude/agents/strength-rater.md` (reading list and step 2). |
| F4 restored duty and cannot-check list | Yes | The sentence follows the citing example. All the named items are in the list. The record's statement is now true. |

## Other checks
- **Real register:** it validates. It has no sentence with "occurrence" among 2,516 prose units, so the whole-document wording check has nothing to fire on.
- **Consistency:** I found no contradiction between the new sentences and the rest of the playbook or `AGENTS.md`.
- **Links:** the new links in the rule files resolve. The only three unresolved ones are `#occurrence-parts` inside quoted fix text in the filed review 1, which is cosmetic.
- **Test counts:** correct. There are 42 tests in the new file (34 at `f79b491`), 5 added in `test_rating_compare.py`, 4 added in `test_system_model.py`, and 349 in total (298 on `main`).
- **N1-N8 account:** true. N1, N2, N3 and N5 are applied, N4 and N8 in part, and N7 is not applied.

## Material findings
None.

## Non-material points
Each is a residual limit or a wording gap. None affects the real register or changes a verdict. Fixing any of them changes the head, so the delta would need a check.

1. **Sentence splits (`evidence_matrix.py`, `_SENTENCE_SPLIT_RE` used in `_prose_sentences`).** The rule text names only the colon limit (`hypothesis-evaluation.md` 679-681). These also pass:
   - `The COD-1 occurrence part rose; this was because of AI use.`
   - `In the COD-1 occurrence part (one firm; 2025), review load rose because of AI use.`
   - `The COD-1 occurrence part (e.g. review load) rose because of AI use.` (also with `vs.`)

   The full label name, `The COD-1 (occurrence: …; one firm) part rose because of AI use.`, passes too, through the disclosed colon limit. Review 1 did not raise these. I rate it non-material because rule 9 still binds and review reads the wording. Fix: for this check split only on `(?<=[.!?])\s+` and not inside parentheses. Or write "that a colon, a semicolon or an abbreviation's full stop splits" in the playbook and in the record's cannot-check paragraph.

2. **Blockquote.** `> … rose due` / `> to AI use.` passes, because the `>` stays in the joined text. Fix: strip a leading `>` before joining.

3. **System-model claim is wider than the code (`hypothesis-evaluation.md` 674-676).** With only occurrence matrices, these support cells pass: `COD-1`, `COD-1 — Provisional support`, `COD-1 is at Provisional support`, and `H0-B, Provisional support` (`_CITE_RE` does not match `H0-B`). The module already defines a citation as `<ID> (<part>), <verdict>`, so F1 item 4 is met in that sense. Fix, either of:
   - flag any `hypothesis_ids(support)` entry that is in `occurrence_ids` and not in `by_id`; or
   - write "or cite, in the citation form above, a hypothesis whose only matrices are occurrence parts".

4. **Misspelled part name.** `occurence: x; y` is treated as a causal part with no issue. A part containing `co-occurrence` is treated as an occurrence part, which errs on the safe side. Review should watch for the misspelling.

5. **Self-blocking through a suffix.** `COD-1a` in a `COD-1` matrix is accepted as a blocking reason. The record discloses that suffixes are accepted, using `ALT-3z`. Fix: also reject `_base_id(item) == own_id`.

6. **Override message (`derived_verdict.py`, about line 371).** An occurrence override to `Supported within scope` is rejected whenever the rows do not derive it, including for low certainty or a missing disconfirmation line. The message, and rule 8, speak only of the `Supports` row. The behaviour is stricter than the text. Fix: end the message with "it is given only when the rows and the assessment derive it", and match rule 8.

7. **Record housekeeping.**
   - "Five existing sentences gain a pointer or an exception" is now too low.
   - The pre-registration template fields are missing from *What changed*.
   - `test_status_lists_any_spelling_apart` tests `names_occurrence` only, not `status_rows`.

## N6 and N7
- **N6 is not material as it stands, but the maintainer should decide it before merge.** Version 2 was ambiguous: "finds no change" meant `Weakens`, while "as in the causal matrices" allowed `null-imprecise`. The clarification follows the approved causal rule.
  - Against the literal directions sentence, it moves imprecise nulls from contrary to uncounted, which favours a hypothesis. It is also not in the list of differences from version 2.
  - It says "exclude the stated change", while the causal rule says "exclude the pre-registered meaningful size". I suggest using the causal wording.
  - If the maintainer rejects it, `AGENTS.md` keeps the stricter reading.
- **N7 is not material.** The word list is exactly the approved one. Adding "causes", "owing to" and "attributable to" is the maintainer's choice.

The record says N7 "is put to the maintainer with the pull request". I saw no #236 pull request yet, so that is still to be done, for N6 as well.

## Limits
- I did not check source originals, briefs or existing rows, none of which changed.
- I did not verify the maintainer's decisions.
- Reviewer and author are both Claude-family, so this is not a model-diversity check.
- The work record's `independent_review` is still the placeholder, as expected.

**Outcome: Confirmed.**
