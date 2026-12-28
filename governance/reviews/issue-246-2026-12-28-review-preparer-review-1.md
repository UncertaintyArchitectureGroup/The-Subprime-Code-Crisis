# Issue #246: independent review 1 of the `review-preparer` change

- Primary agent: Claude (`claude-opus-5-6`). Independent reviewer: Claude (`claude-sonnet-5-6`), clean session called by the author's session; no access to the author's notes.
- Reviewed: the first version of the change, commit `7b91487` (not pushed; later amended). Date: 2026-12-28.
- Outcome: **Corrections required**

The findings below are condensed by the author's session; the severity is the reviewer's, and the requested fixes are omitted.

| # | Severity | Finding | What was done |
| --- | --- | --- | --- |
| 1 | Material | `Not ready` for any text no second model has read is a new gate, and the duties in `CLAUDE.md` and the PR template are new, without an `AGENTS.md` decision | The block is now a disclosure. The duty rests on the maintainer's "every time" instruction, limited to agent sessions; a sentence for `AGENTS.md` is put to the maintainer |
| 2 | Material | The work record says both instructions are recorded in #246, but the issue predates the second; the issue still describes a stage and an unchanged order | Dated scope note added to #246 |
| 3 | Material | In the digest, a merge without a prepared request is not marked | Item 1 of the digest now links the request or marks its absence |
| 4 | Material | The trial is a full request under a "not ready" banner, and the record says it returned `Not ready` | The role file says what `Not ready` output carries; the record says what the trial returned |
| 5 | Not material | A session that follows the skill itself is also the author | Part 7 states it |
| 6 | Not material | A request in a chat may have no link | "Link or where it was posted" |
| 7 | Not material | The sequence diagram has no `Not ready` branch | Added |
| 8 | Not material | The work record's outcome must be the real one before merge | Set after the last review |

Checks the reviewer ran: 371 tests, harness, hypothesis-card and PR-governance tests, repository validator, Repository Gate and RI `verify`, all passed. It did not verify the row count, model attributions or effect claims in the trial request, nor that the role ran twice, and it noted that the trial's source list was not saved.
