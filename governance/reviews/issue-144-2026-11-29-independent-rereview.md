# Issue #144 — repeat independent review after correction round 1

Date: 2026-11-29. Owning issue: [#144](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/144).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-144-verification-v1-v6`, head `8ea68b0e0047ddebb018f9fd0c4bcce638c47869`,
tree `1c84219b416b789b82735e9cd1f098d461fa7de1`, base `main` `d9fafd3518b6901fa48853664477872330539a39`
(live `main` checked on 2026-11-29; same SHA). First review:
[issue-144-2026-11-29-independent-review.md](issue-144-2026-11-29-independent-review.md), reviewed head `fd31055`.

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of all eleven commits `fd31055..8ea68b0`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change, the corrections or the first review.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context. Disclosure: the commit trailers and this reviewer's own attribution name the same umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, and the first review was made by the same model ID in a different context. The model differs from the author's.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Three inputs are disclosed: (1) the first review record; (2) the in-repo correction log "Correction round 1" in `issue-144-2026-11-28-implementation.md`, read only to compare its claims with the diff; (3) the launching brief, which named the two deviations and the gate logic as items to scrutinize. Every finding below rests on the diff, the live issue records and commands run by the reviewer.
- **Flow reviewed:** Governance change procedure for V1–V6, correction round 1. No Flow A–E.
- **Materials independently checked:** `AGENTS.md` on `main` in full; `governance/independent-review.md` and `governance/templates.md` at head; the approved proposal and decision on #144; `git diff fd31055..HEAD` and `git diff main...HEAD` for every non-bytecode file; `tools/repository_gate.py`, `tools/repository_validator/evidence_matrix.py`, `evidence_state.py`, `registry.py`, `tools/evidence_transition_gate.py`, `tools/merge_tree_check.py`, both workflows; the new tests; the work record, CHANGELOG entry and RI freshness; every remaining `#84` reference outside `governance/reviews/` and `governance/work-records/`.
- **Originals opened by the reviewer (exact version and location; unopened originals):** Live GitHub API on 2026-11-29: #144 body and its one decision comment (2026-11-28, maintainer account, "all of V1–V6 as proposed"); #143 body (created 2026-11-28T22:43:46Z, 2,620 characters); the last comment on #84 (2026-11-28T22:44:47Z, "Superseded as the live cross-issue plan by #143"); #146–#149 bodies; state of #133 (closed 2026-10-24) and PR #142 (merged 2026-10-24); `main` branch SHA and protection (`protected = false`). No PR for this branch existed at review time. No external research source is in scope: no source claim, brief or registry row changed. Not opened: the decision cards in the maintainer's Claude project cited by #143 and #144.
- **Numbers recomputed (script or method; where not possible, why):** Registry parsed with the repository parser at head: 42 rows, 37 `Verified`, 5 `Needs re-verification`. Tracked bytecode: 25 at `fd31055`, 0 at head, 0 on `main` (`git ls-tree`/`git ls-files`). Unit tests: 176 run, 176 pass (153 at the first review). Classifier claim for `.gitignore` recomputed with `load_matrix`/`classify` on `main`'s matrix. Gate and validator behaviour probed with reviewer-written inputs in a scratch clone; results are in the tables below.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Not applicable. No hypothesis, verdict or source comparison changed. The one report edit is a navigation paragraph.
- **Outcome:** `Corrections required`
- **Discrepancies found:** Four numbered corrections below. All nine first-round corrections are implemented; one of them (2) is implemented with a narrower rule than the review's fix text, and one (7) is incomplete outside the files the first review listed.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** None blocks the corrections. One maintainer confirmation is requested and is not a defect: the default assignment of the MKT, HUM, DEBT, BAL and ALT cards to #149 (see "Disclosed deviations").
- **Review date:** 2026-11-29.

## Checks run

All commands ran at head `8ea68b0` with `PYTHONDONTWRITEBYTECODE=1`. The working tree was clean before and after.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 176 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base main --head HEAD` | Repository Gate passed |
| Main-policy gate: temporary worktree of `main` (`d9fafd3`), its `tools.repository_gate` run as a module and as a script with `--policy-root <main worktree> --candidate-root . --repo . --base main --head HEAD` | Repository Gate passed (both) |
| Candidate gate as a script from `/` (the way the workflow will run it after merge) | Repository Gate passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config … verify` | Fresh at `8ea68b0`; stale once this record is added |
| `python3 -m tools.merge_tree_check --commit main` | Trees equal; exit 0 |

The temporary worktree was removed after the run.

## The nine first-round corrections

| # | Verdict | Basis in the diff and code |
| --- | --- | --- |
| 1 | Done, with a disclosed deviation that is accepted | 25 `.pyc` files removed; 0 tracked at head. Ignore rules are in `tools/.gitignore` and `tests/.gitignore`. See "Disclosed deviations". |
| 2 | Done in substance; one wording defect (correction 2 below) | `hypothesis-evaluation.md` "Every hypothesis card … carries an evidence matrix"; owner table; `templates.md` matches; register pointer added; "Approved change" column restored. The rule "No verdict stronger than `Open` …" is narrower than the review's "No verdict is assigned or changed …" and is not labelled as narrower. |
| 3 | Done | Repeated Source ID rejected and not counted (probes with plain, bold and link markup). Second matrix for one ID rejected, in one card and across cards. Split-verdict label defined and accepted; repeated part and mixed scoped/unscoped rejected. Tests exist for each. |
| 4 | Done | (a) `_is_later_date`: earlier, equal and invalid dates are rejected for a changed surface that stays `Verified`. (b) `introduced_verified_transitions` plus the `validate` check; tests for all three non-`Confirmed` outcomes. `status-model.md` calls them consistency checks. |
| 5 | Done | Conditions 2–4 rewritten; record-only commit and the `git diff --name-only` recheck defined. |
| 6 | Done | `status-model.md` "One-parent merges"; `AGENTS.md` no longer says the check "decides"; the revert bullet covers one-parent commits and separate final verification PRs; "valid in every case" removed; tool text matches. |
| 7 | Done for the files the first review listed; incomplete elsewhere (correction 1 below) | `AGENTS.md` (three places), `CONTRIBUTING.md` (two), `issue-workflow.md` (two), `memory.md`. Disclosed as a separate item in the CHANGELOG and work record. |
| 8 | Done | `main()` tested for exit 0, 1 and 2; synthetic `tests/registry_fixture.py`; "Merge commit with N parents" with a test. |
| 9 | Done | Work record says `Corrections required`; the first review record is unchanged since `adf5468`; RI verified fresh at head. |

## Disclosed deviations

**Nested `.gitignore` files instead of the root file.** Accepted. Recomputed with `main`'s matrix: `.gitignore` raises "changed path is not classified", while `tools/.gitignore` and `tests/.gitignore` classify as governance paths. The root file is tracked on `main`, so editing it would fail the trusted gate for this PR. Python files exist only under `tools/`, `tools/repository_validator/`, `tests/` and `tests/repository_validator/`; `git check-ignore` confirms that both nested files cover bytecode in all four. The purpose of first-round correction 1 is met.

**#149 as owner of the MKT, HUM, DEBT, BAL and ALT cards.** Accepted as a recorded default, with a confirmation requested. Neither #143 nor #146–#149 names these cards. #143 gives C4 (#149) the "Whole-thesis H0 verdict", so the H0 assignment follows the plan. The cross-cutting and ALT assignment is the implementer's choice. `AGENTS.md` requires "Record the owner of any pending application", and the text keeps the plan's authority ("unless #143 assigns a card to an earlier cluster"). It does not start work or change #149's acceptance. The maintainer should confirm or reassign it when #149's scope is approved; HUM-1, for example, relies on the skill-formation evidence that #146 lists.

## Gate and validator probes

Reviewer scratch clone; policy root = candidate head, run in script mode.

| Probe | Result |
| --- | --- |
| New `Verified` state with work record `Review unavailable`, `Corrections required` or `Unresolved disagreement` | Gate fails for each |
| New `Last verified` date on an unchanged `Verified` row, `Review unavailable` | Gate fails |
| `Verified` row renamed to a new Source ID | Gate fails (counts as introduced); transition gate also fails (source removed) |
| Registry section heading renamed | Gate fails closed ("cannot compare Verified transitions") |
| Registry file renamed | Gate fails (critical path, unclassified path) |
| State written `**Verified**` or `Verified<br>` | Gate fails (markup is normalized) |
| State written `verified` or `Verified` plus a zero-width space | Gate and transition gate pass; the trusted evidence-state check and the validator fail the row as a non-canonical status, so no `Verified` state enters |
| Changed `Current use` that stays `Verified` with the same, an earlier or an invalid date | Transition gate fails |
| A fake `tools` package first on `PYTHONPATH` in script mode | Not imported; the trusted checkout's package wins |
| Matrix: one source in two rows; `Supports` plus `Weakens`; unregistered sources; two IDs in one cell; label for `COD-1` under a `COD-10` heading | All rejected |

Findings on the gate:

- A PR can no longer introduce `Verified` with `Review unavailable` through the trusted gate. The check is a declaration check: a work record that says `Confirmed` passes. The text says so.
- Renamed rows, sections and files fail closed. The one fail-open branch in `introduced_verified_transitions` (candidate registry missing returns no transitions) is covered by the critical-path rule and by the transition gate.
- The comparison uses the base tip, while changed paths use the merge base. On a stale branch this can report a transition the PR did not make. It errs toward failure and is not a bypass.

## Constitution and consistency

- **Principles 6, 7 and 12.** The dated maintainer decision on #144 approves all of V1–V6. Every `AGENTS.md` edit is in the reviewable diff and in the CHANGELOG. The new Repository Gate failure condition is CI support for V1 (AC-3) and enforces the existing rule that `Verified` requires `Confirmed`; it is disclosed in the CHANGELOG. It is missing from the `AGENTS.md` description of the gate (correction 4).
- **Principle 11.** Not weakened. The same-PR rule requires `Confirmed` for the exact reviewed head; a failed or uncomparable merge does not stand; every text says a passing check establishes nothing more.
- **Principles 1–5, 8, 9.** No source, claim, verdict, brief or protocol changed. The first review record is preserved unedited.
- **`AGENTS.md` and the playbooks.** `AGENTS.md`, `status-model.md`, `integration-audit.md`, `CONTRIBUTING.md` and the tool text agree on V1 after the corrections. They disagree on the live plan in two governance files (correction 1).

## Corrections required

1. **Live-plan references to #84 remain, so the playbooks contradict `AGENTS.md`.** `AGENTS.md` now says the live master plan is #143. Still naming #84 as live: `governance/README.md` line 53 ("Live master plan #84"); `governance/hypothesis-evaluation.md` line 16 ("master plan #84 records the order of work"), in the same file whose new section says "the live plan #143"; `README.md` lines 45 and 70 ("live work plan", "live plan #84"); `report/appendices/mechanism-hypotheses.md` line 3 (breadcrumb "Live work plan #84"). Fix: point the two governance files to #143 and keep #84 as history. Do the same for `README.md` and the register breadcrumb, or record in the CHANGELOG entry and the implementation record why they are left and which issue owns them. If `README.md` changes, replace the work record's `reader-navigation` non-applicable reason, which says README routes are unchanged, and extend the CHANGELOG file list of the separate item. Not to change: the historical deep link at register line 46, dated review records, work records and `evidence/primary/2026-ai-impacts-skill-formation.md` line 306.

2. **"Stronger than `Open`" is undefined, and the rule is narrower than first-round correction 2 without saying so.** File: `governance/hypothesis-evaluation.md`, "Application" ("No verdict stronger than `Open` is assigned or changed without a matrix"); repeated in `CHANGELOG.md` (V4) and the implementation record. The same playbook says the verdicts are not "a compulsory ladder", so the phrase does not say whether `Mixed / context-dependent` and `Weakened / rejected within scope` need a matrix, or whether a change to `Open` does. The first review's fix text was "No verdict is assigned or changed after adoption without a matrix in the same change". Fix: state the rule in terms of the six verdicts. Either use the first review's wording, or keep an exception that names `Open` exactly (for example "a verdict other than `Open`") and say what applies when a verdict is changed to `Open`. Record the narrowing in the correction log as a difference from the review's fix text.

3. **The check for a triangulated verdict without a matrix is described more broadly than it works.** Files: `tools/repository_validator/evidence_matrix.py` (`_triangulated_without_matrix`), `governance/hypothesis-evaluation.md` ("What the validator checks"), `governance/README.md` ("no card verdict of `Plausible — triangulated` without such a matrix"), `CHANGELOG.md` ("rejects a triangulated card verdict without a matrix"). Reviewer probes that passed with no issue: (a) a paragraph that opens `**Assessment after #150, 2026-12-01:**` and assigns the verdict, which is the register's own second convention (line 209); (b) a list item or a paragraph that does not open with bold (register lines 1324 and 1498 state verdicts this way); (c) a card for `COD-1 and COD-2` where both are called triangulated and only `COD-1` has a matrix, the usual two-ID card shape; (d) `Plausible - triangulated` with a hyphen. The code tests whether the opening bold span contains the word "verdict", not whether it names a verdict, and it works per card, not per hypothesis ID. Fix, one of: widen the detection to cover (a) and (c) with tests; or state these exact limits in the playbook, `governance/README.md` and the CHANGELOG, and add a test that pins the documented limit. The triangulation rule on a matrix that is present is sound and needs no change.

4. **`AGENTS.md` does not list the new Repository Gate check.** File: `AGENTS.md`, "PR and implementation rules": "The trusted `Repository Gate` checks changed-path classification, required synchronization surfaces, the changelog decision, the work-record shape, and protected deletions or renames." `governance/README.md` and `status-model.md` now also describe the `independent_review = "Confirmed"` check for a PR that introduces a `Verified` transition. Fix: add that check to the canonical sentence.

After the corrections: keep the work record at `Corrections required`, rebuild and verify Repository Intelligence (this record makes it stale), and repeat independent review. The repeat can be limited to the delta from `8ea68b0`. The primary agent cannot confirm its own corrections.

## Observations

These are not required corrections.

- **Same-PR sequence and the trusted gate.** Under the same-PR rule the head under review carries `Verified`, and its work record cannot yet say `Confirmed`, so the new gate check fails on the reviewed head by design and passes only after the record-only commit. The brief's front matter must already say `Confirmed` on that head, or the evidence-state check fails. One sentence in `status-model.md` saying that the Repository Gate is expected to fail on the head under review, and that required checks are rerun on the final head, would prevent a misreading of condition 1. The `git diff --name-only` recheck shows file names only; it does not show that the work-record edit is limited to `independent_review`.
- **Dates.** A future `Last verified` date is accepted (disclosed in the correction log). A date on an unchanged `Verified` row can also be moved earlier; the transition gate has never checked that case, and the Repository Gate now requires a `Confirmed` work record for it.
- **`governance/memory.md`.** The new snapshot line is correct against live state (#133 closed, PR #142 merged). Older lines below it still read as current ("Active #133", "#133 owns Chapter5"); the new line marks them as dated history.
- The first review's three observations for the maintainer stand: `main` has no branch protection and `Repository Gate` is not a required check; the V6 label for claims without a hypothesis; "research cluster" and "edition" have no glossary definition.
