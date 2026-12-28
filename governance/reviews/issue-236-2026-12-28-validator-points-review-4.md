# Issue #236, step 7: independent review 4 of the five validator points (the corrections after review 3)

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6`, a **Claude-family model**, subagent session. That is a limit: the author and reviewers 1 to 3 are of the same family.
- **Author of the change and corrections:** `claude-opus-5-6`. Most of the corrected text was proposed by earlier reviewers on my model.
- **Finished:** 2026-12-28, about 19:50 UTC (last `date -u`: 19:49:19, just before writing).
- **Reviewed head:** `da38be152fe19cd951d310a6b3acba5b0e0ffb53`. **Base:** `e6de2007076f1fa7aa484cf989c1336e5f7f1e85`. Review 3 head: `af55a644525eb0df494c1472fd3310193f1b9503`.
- **Outcome: Confirmed.** No material findings. Two non-material points.

## Start-of-work declaration

- **Issue and plan:** #236, step 7; live plan #143. I fetched neither.
- **Role and flow:** independent-reviewer, validator maintenance. No source flow, Source ID, evidence review or integration audit.
- **Scope:** `git diff af55a64..da38be1` without the generated RI file, including the merge resolution. For item 5, `e6de200..da38be1`.
- **Content synchronization:** required (validator behaviour and records).
- **Read in full, from the worktree:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`.
  - The role file, both skills, `independent-review.md`, the work-records README.
  - The implementation record, the work record, reviews 1 to 3.
- **Read in part:**
  - `hypothesis-evaluation.md`: *Occurrence parts* (with what the validator checks) and *Derived verdicts*.
  - `templates.md`: *Pre-registration* and *Independent review record*.
  - Parts of the two modules, `markdown.py` and the test file.

## Commands and results

Run in the worktree with `PYTHONDONTWRITEBYTECODE=1`.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| the same on an export of `e6de200` | 467 tests, OK |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches |
| `repository_intelligence.py … verify` | fresh |
| `repository_gate.py … --base e6de200… --head HEAD` | passed |

`git status --short` was empty afterwards. My scripts are in `/tmp/rv236val-4-scratch/scripts`: `ast_cmp.py`, `probe.py`, `p1.py`, `rec.py`, `scan.py`. The Markdown parser was `cmarkgfm 2025.10.22`, installed from PyPI in a venv there.

## Items 1 to 6

**1. Review 3's findings: all corrected.**
- **M1.** The comment block from "comparison signs around it" to "backslash" equals the reviewer's words (compared by script). The one other change, "does not, as a rule, hide" and "the known exceptions", is listed and justified. The rest is re-wrapping.
- **N1, N2, N3.** Each replacement is present word for word, in the places named. No difference needs listing.

**2. New and changed sentences.**
- **Comment on the three forms.** I ran each clause through the validator and cmark-gfm.
  - Every listed form hides the phrase: a tag between words with no space; a tag after an earlier `<`; `>` in an attribute value; brackets in link text; `)` in an address or title; empty text or address; each of `. ; : ! ?` before a space in a tag or title; reference links; images; entities; the backslash break.
  - The counterparts are found: emphasis, odd white space, a plain link, a plain tag.
  - One unlisted form is in N2.
- **The other module** has no change since `af55a64`.
- **Implementation record.**
  - 471 and 467 tests are correct.
  - 622 Markdown files at `3a30547`, with 11 field lines, 4 files true, no tab in a field line, and the same result with the code of `main` and of the head. The head has 643 files with the same 11, 4 and 0.
  - No record has a line of the forms named under *What is not settled*.
  - The "misses" bullet matches the code and is the same on `main`, apart from N1.
  - "Each form that the new list names was run through the three searches" reproduces.
  - The merges of `main` (`5db0f8a`, `148c3af`, `e6de200`) changed neither validator module.
- **Statements about reviews 2 and 3** match the filed reports. `main`'s comment does name no exception.
- **Statements about the maintainer's decision** (record, memory, work record) match the task: 19:41 UTC, "Перевірити ще раз". The corrections' commit (`901bc1c`, 19:30 UTC) is earlier, as the record says. I cannot see the decision card.
- **Merge resolution.** No line of either parent's `CHANGELOG.md` is lost. In `governance/memory.md` the only replaced line is this change's own entry. The #242 entries are kept. The base line, test count, memory entry and work record are true. RI is fresh.

**3. No condition changed.** With docstrings removed, the syntax trees of both modules at `da38be1` and at `af55a64` are identical to those at `92f9f87`.

**4. Tests.** `af55a64..901bc1c` touches no file under `tests/`. The two test files that differ from `901bc1c` in the head are `main`'s. Against `e6de200`, only this change's two validator test files differ.

**5. The whole change.** I found nothing material that remains. Reviews 1 to 3 covered the conditions and their tests, the conditions have not changed since, and the change passes with #248 merged in.

**6. Commands.** See the table.

## Material findings

None.

## Non-material points

**N1. The number form is still a little wider than the code.** Implementation record, line 34.
- **Present:** "that begins with a number of up to three digits other than 1 followed by `.` or `)`, such as `10.`;"
- **Input:** `"- Written before assessing: the\n10.results already seen"`. The line begins with `10.`, and the function reads it (True on head and `main`), because it takes a number for a list mark only when a space or tab follows.
- **Replacement:** "that begins with a number of up to three digits other than 1 followed by `.` or `)` and a space or tab, such as `10.`;"
- **Why not material:** the sentence overstates what is missed, which is the safe direction, and `10.` as a list mark is normally read with the space.

**N2. One more form hides a phrase.** `tools/repository_validator/evidence_matrix.py`, lines 1312–1314.
- **Present:**
```
        # a space, where the check ends the sentence. So do a reference-style
        # link or an image inside the phrase, a character entity such as
        # "&nbsp;" and a line break written with a backslash.
```
- **Input:** `due ~to~ adoption` in an occurrence-part sentence is not reported. cmark-gfm shows `due <del>to</del> adoption`, and GFM calls strikethrough a kind of emphasis. `~~to~~` is found. `visible_text` is unchanged from `main`.
- **Replacement:**
```
        # a space, where the check ends the sentence. So do a reference-style
        # link or an image inside the phrase, strikethrough written with one
        # "~" inside it, a character entity such as "&nbsp;" and a line break
        # written with a backslash.
```
- **Why not material:** the comment now says "as a rule" and "known exceptions", and the form is very unlikely in the register.

## Matters for the maintainer

- **Neither point needs another round.** Both can wait for the next change of these files. Changing them now adds text that no second model has read.
- **Filing this review changes text.** The work record still says `Corrections required`, and `governance/memory.md` says the work record gives the outcome. Set it to `Confirmed`, add the review 4 note and rebuild RI before merge. No second model will have read those lines.

## Limits

- I am a Claude-family model, like the author and the earlier reviewers. This is no model-diversity check.
- I cannot see the decision card. I also cannot check the author's proposal to the maintainer, when the question was asked, or what the card's other change is.
- I did not reproduce the 22 changes of a condition or the 30,000-document figures, and I ran no mutation tests of my own.
- My inputs for the comment are examples, so the list of ways to hide a phrase may still be incomplete.
- I did not open the pull request, its CI or the issue. I opened no original source, since no source use changes.
- I listed the file names in `/tmp/s177h/p236` and `round9`, and opened only the task file.
- The harness injected `CLAUDE.md` and the two skill texts from the checkout under `/home/user`; I also read the worktree copies of the skills. I did not use the background note about the decision that came with my spawn.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (session of #236)
- **Independent reviewer:** `independent-reviewer` role
- **Reviewer model ID and session:** `claude-sonnet-5-6`, subagent session of 2026-12-28
- **Access to the author's notes or session:** none, apart from the task file
- **Flow reviewed:** validator maintenance, #236 step 7 (the corrections after review 3)
- **Materials independently checked:** as listed above
- **Originals opened by the reviewer (exact version and location; unopened originals):** none; not applicable
- **Numbers recomputed (script or method):** 471 and 467 tests by the test runner; 622 and 643 files, 11 field lines, 4 true files by `scan.py`
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable
- **Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location:** all corrections since `af55a64` and the merge resolution; no rows or verdicts changed; no sampling
- **Review round (1, 2, or maintainer decision after two):** 4, by the maintainer's decision after two
- **verification_id confirmed by this review:** none
- **Model-diversity check for the cluster:** not applicable; no verdict is merged
- **Outcome:** Confirmed
- **Discrepancies found:** none material; N1, N2
- **Corrections completed:** review 3's M1 and N1 to N3
- **Human decision required:** none for the outcome; merge remains the maintainer's
- **Review date:** 2026-12-28

**Outcome: Confirmed**
