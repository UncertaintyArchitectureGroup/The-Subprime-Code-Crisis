# Issue #144 implementation assessment — V1–V6

Date: 2026-11-28. Owning issue: [#144](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/144).
Decision record: [#144 decision comment](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/144#issuecomment-7246988983),
which approves all of V1–V6 exactly as proposed. Branch: `issue-144-verification-v1-v6`.
Owner plan: #143. Procedure: governance change procedure; no Flow A–E.

This is the author's assessment. It is not an independent review. The work record
says `Review unavailable` until an independent review is recorded. The new rules
are not canonical until merged.

## Mapping of V1–V6 to files and sections

| ID | Approved change | Where it is implemented |
| --- | --- | --- |
| V1 | Final `Verified` transition in the content PR when the reviewed head tree becomes the merge tree; post-merge tree check on push to `main`; the next PR reverts on mismatch | `governance/status-model.md` — new section *Same-PR final verification*, plus one sentence under *Transition rules*. `AGENTS.md` — *Canonical source state model* (summary and changed-surface sentence), *Completion and verification gates* (last paragraph), *PR and implementation rules* (separate-PR bullet, `Verified` bullet, revert bullet). `governance/integration-audit.md` — *Correction handling and verification completion*. `CONTRIBUTING.md` — source steps item 14 and the separate-PR list. Tool: `tools/merge_tree_check.py`; tests: `tests/test_merge_tree_check.py`. CI: new `post-merge-tree` job in `.github/workflows/main-health.yml`. Transition gate: `tools/repository_validator/evidence_state.py` `validate_transition`; tests in `tests/test_evidence_state_integrity.py` |
| V2 | Flow D per research cluster or edition: reset once at the start, verify once at the end | `governance/status-model.md` — *Flow D — changed repository content*, paragraph *Per cluster or edition*. `governance/integration-audit.md` — new subsection *Cluster or edition audit*. `AGENTS.md` — Flow D row (completion column) and *Short flow rules* Flow D |
| V3 | Reviewer opens originals, recomputes numbers by script where possible, records model ID and session; a different model in a clean session without the author's notes qualifies | `governance/independent-review.md` — *Reviewer independence* (qualifying sentence), new section *Reviewer standard*, *Required metadata*. `governance/templates.md` — *Independent review record* gains four fields. `AGENTS.md` unchanged for V3: its completion gate already defers to the playbook |
| V4 | Optional evidence matrix per hypothesis card; validator checks any matrix present | `governance/hypothesis-evaluation.md` — new subsection *Evidence matrix* under *Judge evidence by fit and independence*. `governance/templates.md` — new section *Hypothesis evidence matrix*. Validator: `tools/repository_validator/evidence_matrix.py`, wired into `tools/repository_validator/validator.py`; tests: `tests/repository_validator/test_evidence_matrix.py`. `governance/README.md` — validator check list |
| V5 | Checkpoints about 300 words or fewer, detail in `governance/reviews/`; live plan within two screens | `AGENTS.md` — *Within-issue checkpoints and end-of-session reporting* (new paragraph). `governance/issue-workflow.md` — *Within-issue session checkpoint*. `CONTRIBUTING.md` — checkpoint paragraph |
| V6 | Every load-bearing claim in a released edition maps to a verdict of at least `Provisional support` or is labelled open | `AGENTS.md` — *Completion and verification gates*, paragraph *Edition criterion*. `governance/content-synchronization.md` — new section *Edition release check*. `governance/hypothesis-evaluation.md` — last paragraph cross-reference |

Supporting changes: `governance/repository-contract.toml` lists the two new tool
files and two new test files as required files. `governance/README.md` navigation
and Main health description are updated. `CHANGELOG.md` has one entry. One work
record: `governance/work-records/2026-11-28-issue-144-verification-v1-v6.toml`.
Repository Intelligence was rebuilt and verified.

## How the V1 check works

On push to `main`, the job checks out full history and runs
`python3 -m tools.merge_tree_check --commit <pushed SHA>`.

- Two parents: compare `HEAD^{tree}` with `HEAD^2^{tree}`. A `Verified`
  transition is a registry row that is `Verified` at the merge and was not
  `Verified`, or had another `Last verified` date, at the first parent. If the
  trees differ and such transitions exist, the job fails and lists the Source IDs.
- Trees equal, or no transition: the job passes and prints a note.
- One parent: the job prints a warning for any transition and passes.

The transition gate now accepts a changed verified integration surface that
stays `Verified` only when the same change records a new verification date.
Without a new date, the existing reset rule still applies. `Verified` in the
brief still requires `independent_review = Confirmed` through the evidence-state
check.

## Limits

- **V1, squash, rebase and fast-forward merges, and direct pushes.** These leave
  one parent, so the reviewed PR head tree is not visible. The check only warns.
  The rule forbids a same-PR `Verified` transition on such merges; the two-PR
  path remains their route. The check cannot enforce that rule.
- **V1, which commit.** The job checks the pushed head commit only. If one push
  carries several merge commits, only the last is checked.
- **V1, what the check proves.** Equal trees show that the merged content is the
  reviewed head. They do not show that the review was adequate or `Confirmed` for
  that exact head; independent review and the brief's front matter carry that.
- **V1, Main health is diagnostic.** The job is not a required status check. A
  failure on `main` cannot block the merge that caused it. The obligation is on
  the next PR to revert.
- **V1, Flow C.** A changed source identity still requires the full reset in the
  transition gate. Same-PR final verification therefore covers Flow A, B and D
  states; a Flow C identity change cannot be reset and re-verified in one PR.
- **V2.** No tool checks cluster declarations. The issue records them, and the
  end audit and independent review check coverage.
- **V3.** The reviewer standard is procedural. No tool checks that originals
  were opened or numbers recomputed.
- **V4.** The validator cannot check that a matrix label repeats the card's prose
  verdict, or that strength and family judgments are sound. Independent review
  checks those. The two-family rule applies to `Plausible — triangulated` only.
  `Supported within scope` is not held to it, because the existing method lets
  one rigorous study support its own bounded finding, and the verdict list is
  not a ladder. "Point the same way" is implemented as two `Supports` rows from
  distinct families, since a triangulated verdict is a support verdict.
- **V5.** The volume limit is guidance in words and screens. No tool measures it.
- **V6.** No tool checks the edition mapping. It is recorded in the edition's
  review artifact.

## Source states

No file under `evidence/` changed. No `Evidence review`, `Integration audit`,
`Last verified` or `Current use` value changed. No existing `Verified` state is
reset by adopting these rules. The 37 `Verified` rows at the branch base remain.
No report text, hypothesis card, verdict or protocol changed, and no evidence
matrix was added to an existing card.

## Content synchronization assessment

- Canonical change or approved decision: V1–V6 as approved in #144.
- Surfaces assessed: all twelve matrix surfaces.
- Artifacts updated: `AGENTS.md`; `governance/` playbooks, templates, README,
  contract, work record and this review; `CONTRIBUTING.md`; `CHANGELOG.md`;
  tools, tests and the Main health workflow; Repository Intelligence output.
- Not applicable, with reasons: see the work record's `non_applicable` table.
  `evidence/SOURCES.md` registry maintenance rule 7 still holds, because the
  Flow D reset happens before the final transition, so it was not edited.
- Changelog: Updated.
- Validation performed: unit tests, repository validator, evidence-state check
  and Repository Gate against `main`; results are in the PR record.
- Unresolved drift or maintainer decision: independent review is pending.
- Assessment record status: Completed. This does not establish independent
  review, verification or merge readiness.
