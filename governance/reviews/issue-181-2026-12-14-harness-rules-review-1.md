# Issue #181 — harness rules PR, independent review 1

- Date: 2026-12-14
- Change reviewed: branch `issue-181-harness-rules`, head `e727cc9`, base `3d298f1`
- Author: Claude Opus 5.5 (`claude-opus-5-5`), thread session for #181
- Independent reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), separate clean subagent session, no access to the author's notes
- Flow: approved governance change procedure (#181, phase 1 canonical rules)
- Materials checked: the diff, issue #181 body and decision, `AGENTS.md`, `governance/independent-review.md`, `governance/pr-process-and-synchronization.md`, `governance/synchronization-matrix.toml`, `governance/work-records/README.md`
- Checks run by the reviewer: unit tests (230, OK), repository validator, evidence-state check, RI verify, Repository Gate — all passed
- Outcome: **Corrections required**

## Findings and corrections

| # | Severity | Finding | Correction (applied in the next commit) |
| --- | --- | --- | --- |
| 1 | Material | Record-only merges dropped the `Confirmed` review condition approved in #181, let the authoring agent merge, and left `CHANGELOG.md`/`memory.md` unbounded. | Auto-merge only, after `Repository Gate`, `Main health` and a work record with `independent_review = "Confirmed"`; CHANGELOG/memory limited to entries recording those reviews or the handoff; any other path, including `report/`, `protocols/`, `evidence/`, other `governance/*.md` and tools, is not record-only; the merge confirms nothing beyond the records. |
| 2 | Material | Role-scoped reading could skip needed files: "section" instead of file; `evidence/README.md` and `evidence/SOURCES.md` not required; the role file could narrow reading; role files do not exist yet. | "file" instead of "section"; registry, evidence index and brief required whenever a Source ID, brief or registry row is in scope; every file citing an in-scope source when its use or status may change; a role file may add but never remove reading; absent role file or uncertain scope means full step 4. |
| 3 | Material | Role-scoped reading is not one of the four numbered decisions in #181; it rests on "Роби" read as approval of the whole plan. | Disclosed in the PR body; the maintainer's merge decision confirms or rejects it. Not a text change. |
| 4 | Non-material | CHANGELOG said `research/*.yaml`; the matrix names two files. | CHANGELOG names `research/workflow.yaml` and `research/models.yaml`. |
| 5 | Non-material | Reviewer-model rule points to `research/models.yaml`, which does not exist yet. | Until that file exists, the reviewer's model differs from the author's. |
| 6 | Non-material | Work record says `Review unavailable`; must carry the real outcome before merge. | Work record updated after the repeat review. |

## Repeat review (delta)

- Date: 2026-12-14
- Change reviewed: correction commit `cc1a299` against `e727cc9`, base `3d298f1`
- Independent reviewer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), new clean subagent session, no access to the author's notes
- Checks run by the reviewer: unit tests (230, OK), repository validator, evidence-state check, Repository Gate — passed; RI stale because of this record, rebuilt afterwards
- Outcome: **Confirmed**

Findings 1, 2, 4 and 5 are correctly fixed with no new problem. Finding 3 is a maintainer decision and is acceptable as a disclosure, provided the PR body carries it. Finding 6 is fixed after this review: the work record carries `Confirmed`.

## Maintainer decision on finding 3

- Date: 2026-12-15
- The automated Codex review on the PR raised the same point as finding 3. The maintainer then explicitly approved role-scoped reading for agent roles, answering "Так, затверджую" to the question "Чи дозволяєте агентам читати лише файли своєї ролі (PR #182)?". The decision is recorded in #181. Finding 3 is closed.
