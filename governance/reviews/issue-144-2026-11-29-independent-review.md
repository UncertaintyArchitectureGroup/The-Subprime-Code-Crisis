# Issue #144 — independent review of the V1–V6 implementation

Date: 2026-11-29. Owning issue: [#144](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/144).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-144-verification-v1-v6`, head `fd31055e63f10bcecc3c4d73e703e26f10144604`,
tree `1fc4e19c01bd77d8867eb9e7fb7f1df3f7e72bc6`, base `main` `d9fafd3518b6901fa48853664477872330539a39`.

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of commit `fd31055`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session, no access to author notes.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context. Disclosure: the commit trailer of `fd31055` and this reviewer's own attribution both name the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`. The model differs from the author's and the context was new, but the review was launched from the same orchestrating session that carries the implementing commit.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Two inputs came from the author's side and are disclosed: (1) the in-repo author assessment `governance/reviews/issue-144-2026-11-28-implementation.md`, read only to compare its claims with the diff; (2) the launching brief, which listed judgment calls to scrutinize. Every finding below rests on the diff, the live issue records and commands run by the reviewer.
- **Flow reviewed:** Governance change procedure for V1–V6. No Flow A–E.
- **Materials independently checked:** `AGENTS.md` on `main` in full; `governance/independent-review.md`, `governance/status-model.md` and `governance/templates.md` on `main`; the complete `git diff main...HEAD` for all 23 non-bytecode files; `tools/merge_tree_check.py`, `tools/repository_validator/evidence_matrix.py`, `evidence_state.py`, `tools/evidence_transition_gate.py`, the work-record parser in `tools/repository_gate.py`, both workflows, both new test files; the hypothesis register's card and verdict format; the work record, CHANGELOG entry and RI output.
- **Originals opened by the reviewer (exact version and location; unopened originals):** Live GitHub API on 2026-11-29: #144 body and its one decision comment (2026-11-28, maintainer account); #143 body (created 2026-11-28T22:43:46Z); #84 body length and its last comment (2026-11-28T22:44:47Z, "Superseded as the live cross-issue plan by #143"); repository merge settings and branch protection. No external research source is in scope, because no source claim, brief or registry row changed. Not opened: the decision card in the maintainer's Claude project that the #144 and #143 records cite. The decision evidence is the dated comment under the maintainer's account.
- **Numbers recomputed (script or method; where not possible, why):** Registry parsed with the repository parser at `main` and at head: 42 rows, 37 `Verified`, 5 `Needs re-verification`, and identical ID, state and date triples at both refs. Changed files: 48, of which 25 are `.pyc`. Unit tests: 153 run, 153 pass. #84 body: 100,538 characters. The matrix validator and the transition gate were probed with reviewer-written inputs; results are in the tables below.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Not applicable. No hypothesis, verdict or source comparison changed.
- **Outcome:** `Corrections required`
- **Discrepancies found:** Nine numbered corrections below.
- **Corrections completed:** None. The reviewer edited no file other than this record.
- **Human decision required:** One possible decision. If the implementer holds that an optional matrix (correction 2) is the right reading of V4, that is a different decision from the approved text and returns to the maintainer under step 8 of the governance change procedure. Corrections 1 and 3–9 need no new decision. Three observations for the maintainer are listed at the end.
- **Review date:** 2026-11-29.

## Checks run

All commands ran at head `fd31055` with `PYTHONDONTWRITEBYTECODE=1`, so the tracked bytecode files were not rewritten.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 153 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base main --head HEAD` | Repository Gate passed |
| `PYTHONPATH=. python3 tools/merge_tree_check.py --help` | Usage printed, exit 0 |
| `python3 -m tools.merge_tree_check --commit main` | Trees equal; `P-2026-02` kept; exit 0 |
| `python3 tools/repository_intelligence.py --config … verify` | Fresh at `fd31055`; stale once this record is added |
| Reviewer temp repo: stale merge that carries a `Verified` transition | `::error::`, exit 1 |
| Reviewer temp repo: unknown commit | `::error::`, exit 2 |
| Reviewer temp repo: one-parent commit that carries a `Verified` transition | `::warning::`, exit 0 |

The Repository Gate passed while the work record says `independent_review = "Review unavailable"` and while 25 bytecode files are in the diff. Both facts matter below.

## V1–V6 against the approved proposal

| ID | Verdict | Basis |
| --- | --- | --- |
| V1 | Matches the proposal; four corrections (4, 5, 6, 8) | Rule in `governance/status-model.md` "Same-PR final verification"; canonical treatment in `AGENTS.md`; tool, job and tests exist. The approved text is "A post-merge Main health step compares the trees. On mismatch it fails, and the next PR must revert the state." The tool does this for two-parent merges. |
| V2 | Matches | `status-model.md` "Per cluster or edition" and `integration-audit.md` "Cluster or edition audit". Sources stay non-`Verified` for the whole cluster, so the rule is not weaker than per-chapter resets. |
| V3 | Matches | `independent-review.md` "Reviewer standard" and the qualifying sentence repeat the approved wording. The template gains the four fields. |
| V4 | Does not match; corrections 2 and 3 | Approved: "An evidence matrix inside each hypothesis card in the existing register". Implemented: "A hypothesis card … may carry an evidence matrix" and "A matrix is optional". |
| V5 | Text matches; correction 7 on the plan owner | "Keep each checkpoint to about 300 words or fewer … The live master plan stays within two screens". The added text is neutral, but `AGENTS.md` still defines the live master plan as #84. |
| V6 | Matches | `AGENTS.md` "Edition criterion" and `content-synchronization.md` "Edition release check". |

### Judgment calls

**V4, two-family rule only for `Plausible — triangulated`.** Consistent. `AGENTS.md` says "A single rigorous study can establish its bounded finding". The verdict table in `hypothesis-evaluation.md` says `Supported within scope` "may describe one rigorous study's finding", and the verdicts are "not … a compulsory ladder". The proposal says "the triangulation rule", which belongs to the triangulated verdict. No correction.

**V5, the live plan.** #143 is the live plan. Both conditions of the `AGENTS.md` successor rule hold: #143 records the maintainer's decision ("This issue becomes the live cross-issue plan, successor to #84"), and #84 links to it in its last comment. The candidate still names #84 at `AGENTS.md` lines 254, 315 and 345, `CONTRIBUTING.md` lines 113 and 124, `governance/issue-workflow.md` lines 57 and 181 and `governance/memory.md` line 11. With those lines unchanged, V5's two-screen limit resolves to the 100 KB #84 body, whose dated checkpoints "are not rewritten". Decision: this PR should update the references. It is exact synchronization of an already approved decision, which `AGENTS.md` lists as a safe mechanical change, and V5 cannot be read correctly without it. It must be disclosed as a separate item, not folded into V5. See correction 7.

**Transition gate, changed surface that stays `Verified`.** The exception does not remove a review control, because no tool ever enforced one. The only machine check of `Confirmed` is the brief's own front matter (`evidence_state.py`, "Verified requires independent_review = Confirmed"), which the PR author writes. The work record's `independent_review` is checked only as an enum; this PR passes the gate with `Review unavailable`. What the exception removes is the forced visible reset on `main` and the second PR. After this change, one PR can add a `Current use` path, keep `Verified` with any different date, declare `Confirmed` in the front matter, carry a work record that says `Review unavailable`, and pass every automated check. The reviewer confirmed two further gaps by running `validate_transition`: an earlier date (`2020-01-01` after `2026-07-27`) and a future date (`2099-01-01`) are both accepted. See correction 4.

**V1 limits.** The implementation record discloses the limits honestly: one-parent merges only warn, only the pushed tip is checked, and Main health is not required. The reviewer adds three facts. `main` has no branch protection and no rulesets, and squash and rebase merges are enabled, so nothing prevents the excluded merge styles. A failed post-merge run is not carried forward; the next push to `main` gets its own green run. And the rule text has two gaps of its own; see corrections 5 and 6.

## Constitution consistency

- **Principles 6, 7 and 12.** A dated maintainer decision exists on #144 and names the rejected alternatives. Every `AGENTS.md` edit is in a reviewable diff and in the CHANGELOG. Two items fall short: the V4 deviation is not labelled as a deviation (correction 2), and the plan-owner references are stale (correction 7).
- **Principle 11.** The same-PR rule still requires `Confirmed` review, and the text says a passing check "does not establish review, verification or completion". Principle 11 is not weakened in the text. It is weakened in practice by the unenforced gate exception (correction 4) and by the missing remedy for one-parent merges (correction 6).
- **Contradictions.** `AGENTS.md` says "the post-merge tree check decides whether the transition stands". `status-model.md` says a passing check establishes nothing and that a one-parent merge passes with a warning. These conflict (correction 6).
- **Duplication.** `CONTRIBUTING.md` and `issue-workflow.md` restate the 300-word limit in one line each and link to the canonical rule. Acceptable.
- **Synchronization honesty.** The CHANGELOG and work record describe the diff accurately, including "optional" for V4. The implementation record's "Approved change" column rewrites V4 as "Optional evidence matrix per hypothesis card", which is not the approved text (correction 2). `evidence/SOURCES.md` and `evidence/README.md` wording stays compatible with the new rule.

## Corrections required

1. **Bytecode committed.** 25 `.pyc` files under `tests/__pycache__/`, `tests/repository_validator/__pycache__/`, `tools/__pycache__/` and `tools/repository_validator/__pycache__/` are tracked in `fd31055`. None is tracked on `main`. Fix: remove all 25 from the index, and add `__pycache__/` and `*.pyc` to `.gitignore`.

2. **V4 is implemented as optional; the approved text says "each hypothesis card".** Files: `governance/hypothesis-evaluation.md` ("may carry", "A matrix is optional"), `governance/templates.md`, `CHANGELOG.md`, `governance/reviews/issue-144-2026-11-28-implementation.md`. Fix: state that every hypothesis card carries a matrix. Cards that exist at adoption receive theirs through their owning research issue, and the text names that owner (the cluster issues in #143). No verdict is assigned or changed after adoption without a matrix in the same change, and a `Plausible — triangulated` verdict without a matrix is invalid. This keeps the rule that method adoption alone reassesses nothing, and it meets the `AGENTS.md` rule "Record the owner of any pending application". Restore the approved wording in the implementation record's "Approved change" column and describe the staged application as such. The proposal also names `mechanism-hypotheses.md` as owning text: add a pointer to the matrix format under "How to use this register", or record why the register is not edited. If the implementer holds that optional is correct, stop and return to the maintainer.

3. **The matrix validator can be satisfied by one source.** File: `tools/repository_validator/evidence_matrix.py`. A reviewer probe with the same Source ID in two rows under two family labels passed the triangulation rule, although the playbook says "one row per source and hypothesis". Two matrices for one hypothesis ID with different verdicts in one card also passed. Fix: reject a repeated Source ID within a matrix, and reject or define a second matrix for the same hypothesis ID. Add a test for each in `tests/repository_validator/test_evidence_matrix.py`. Also state in `hypothesis-evaluation.md` how a card with a split verdict is labelled. H0-B has one today ("Provisional support for the attenuation premise; …"), and the validator rejects any label that is not exactly one canonical verdict.

4. **The transition-gate exception accepts any different date and is tied to no review record.** Files: `tools/repository_validator/evidence_state.py`, `tools/repository_gate.py` or `tools/evidence_transition_gate.py`, `tests/test_evidence_state_integrity.py`, `tests/test_repository_gate.py`. Fix: (a) accept the exception only when the new `Last verified` is a valid date strictly later than the old one, with a test for an earlier date; (b) in the trusted gate, fail a PR that introduces a `Verified` transition (new `Verified` state or new date) unless its work record declares `independent_review = "Confirmed"`, with tests. All 17 existing final-verification work records already say `Confirmed`, so the two-PR path is unaffected. State in `status-model.md` that these are consistency checks and not proof of review.

5. **Condition 3 of the same-PR rule cannot be met as written.** File: `governance/status-model.md`, "Same-PR final verification". It says "No commit is added after the review." But the review record, the work-record outcome and the RI rebuild are committed after the review, and RI verification fails until they are. Condition 2 also sets `Last verified` to the confirmation date, which must be in the head before the confirmation exists. Fix: define the permitted post-review commit as record-only (the review record under `governance/reviews/`, the work record's `independent_review` value and regenerated RI) and require a recheck that the diff from the reviewed head contains nothing else, as was done for #123. Say that the head under review already carries the proposed state and date, and that a different outcome or date requires a change and a repeated review.

6. **One-parent merges have no remedy, and `AGENTS.md` overstates the check.** Files: `governance/status-model.md`, `AGENTS.md` ("Completion and verification gates" last paragraph; "PR and implementation rules" revert bullet). Fix: state that a same-PR `Verified` transition carried by a one-parent merge does not stand, and that the next PR reverts it exactly as after a failed check. Replace "the post-merge tree check decides whether the transition stands" with wording that a failed check, or a merge the check cannot compare, means the transition does not stand, and that a passing check establishes nothing more. Also state that the check applies to every merge commit that introduces a `Verified` transition, including a separate final verification PR, so that PR must also be up to date with `main`. Today the text says "The two-PR path stays valid in every case", while the tool fails a stale two-PR merge.

7. **Plan-owner references are stale and make V5 point at #84.** Files: `AGENTS.md` lines 254, 315 and 345; `CONTRIBUTING.md` lines 113 and 124; `governance/issue-workflow.md` lines 57 and 181; `governance/memory.md`. Fix: change the live-plan references from #84 to #143 and keep #84 named as the historical record. Disclose it as its own item in the CHANGELOG entry, the work record and the PR body: "exact synchronization of the maintainer's 2026-11-28 successor decision recorded on #143 and linked from #84; not part of V1–V6". Update `governance/memory.md`, which still says "#84 sole master plan" and "Active #133", with the #143 and #144 owners.

8. **Test gaps in the V1 tool.** File: `tests/test_merge_tree_check.py`. `main()` is untested, although the workflow depends on its exit codes 0, 1 and 2. The fixture copies the live `evidence/SOURCES.md` and asserts that `S-2025-01` is `Needs re-verification`, so the suite will fail when that source is verified. Fix: add tests that call `main()` for the pass, fail and cannot-run paths, and use a synthetic registry fixture. Minor: the message for a merge with three or more parents says "Single-parent commit"; reword it.

9. **Records after this review.** Files: `governance/work-records/2026-11-28-issue-144-verification-v1-v6.toml`, `governance/repository-intelligence/agent-context.json`. Fix: set `independent_review = "Corrections required"`, rebuild and verify RI after adding this record, and repeat independent review after the corrections. The primary reviewer cannot self-confirm them.

## Observations for the maintainer

These are not defects in the candidate.

- `main` has no branch protection and no rulesets. `Repository Gate` is not a required check, although `AGENTS.md` says branch rules must require it. Squash and rebase merges are enabled. V1 depends on merge commits; disabling the other merge styles would close the limit in the rule.
- V6 says a claim that does not map to a passing verdict is "labelled open". A load-bearing claim that is a direct bounded finding of one verified source may have no hypothesis at all, and a claim whose hypothesis is `Weakened / rejected within scope` would also be labelled open. The implementation follows the approved wording and requires the current verdict next to the label. Whether such claims need another label is a later decision.
- "Research cluster" and "edition" now trigger rules in V2 and V6 and have no definition in `GLOSSARY.md` or the playbooks. #143 names the clusters, so the terms are usable today.
