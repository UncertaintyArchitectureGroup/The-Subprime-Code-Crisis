# Issue #144 implementation assessment — V1–V6

Date: 2026-11-28. Owning issue: [#144](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/144).
Decision record: [#144 decision comment](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/144#issuecomment-7246988983),
which approves all of V1–V6 exactly as proposed. Branch: `issue-144-verification-v1-v6`.
Owner plan: #143. Procedure: governance change procedure; no Flow A–E.

This is the author's assessment. It is not an independent review. The first
independent review returned `Corrections required`; see Correction round 1. The new rules
are not canonical until merged.

## Mapping of V1–V6 to files and sections

| ID | Approved change | Where it is implemented |
| --- | --- | --- |
| V1 | Final `Verified` transition in the content PR when the reviewed head tree becomes the merge tree; post-merge tree check on push to `main`; the next PR reverts on mismatch | `governance/status-model.md` — new section *Same-PR final verification*, plus one sentence under *Transition rules*. `AGENTS.md` — *Canonical source state model* (summary and changed-surface sentence), *Completion and verification gates* (last paragraph), *PR and implementation rules* (separate-PR bullet, `Verified` bullet, revert bullet). `governance/integration-audit.md` — *Correction handling and verification completion*. `CONTRIBUTING.md` — source steps item 14 and the separate-PR list. Tool: `tools/merge_tree_check.py`; tests: `tests/test_merge_tree_check.py`. CI: new `post-merge-tree` job in `.github/workflows/main-health.yml`. Transition gate: `tools/repository_validator/evidence_state.py` `validate_transition`; tests in `tests/test_evidence_state_integrity.py` |
| V2 | Flow D per research cluster or edition: reset once at the start, verify once at the end | `governance/status-model.md` — *Flow D — changed repository content*, paragraph *Per cluster or edition*. `governance/integration-audit.md` — new subsection *Cluster or edition audit*. `AGENTS.md` — Flow D row (completion column) and *Short flow rules* Flow D |
| V3 | Reviewer opens originals, recomputes numbers by script where possible, records model ID and session; a different model in a clean session without the author's notes qualifies | `governance/independent-review.md` — *Reviewer independence* (qualifying sentence), new section *Reviewer standard*, *Required metadata*. `governance/templates.md` — *Independent review record* gains four fields. `AGENTS.md` unchanged for V3: its completion gate already defers to the playbook |
| V4 | An evidence matrix inside each hypothesis card in the existing register. Implemented as a staged application: every card carries a matrix; existing cards receive theirs through their owning cluster issue (#146–#149); any assignment of, or change to, a verdict other than `Open` needs one, and so does a change to `Open`; a triangulated verdict without one is invalid (see Correction rounds 1 to 3) | `governance/hypothesis-evaluation.md` — new subsection *Evidence matrix* under *Judge evidence by fit and independence*. `governance/templates.md` — new section *Hypothesis evidence matrix*. Validator: `tools/repository_validator/evidence_matrix.py`, wired into `tools/repository_validator/validator.py`; tests: `tests/repository_validator/test_evidence_matrix.py`. `governance/README.md` — validator check list |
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

## Correction round 1

Date: 2026-11-29. Review record:
[issue-144-2026-11-29-independent-review.md](issue-144-2026-11-29-independent-review.md),
outcome `Corrections required`, reviewed head `fd31055`. The review record is
committed unedited. The work record now says `independent_review =
"Corrections required"`; it changes only after a repeated independent review.
The primary agent cannot confirm its own corrections. Sections above this one
describe the original candidate except where this round names an edit to them.

| # | Correction | Change |
| --- | --- | --- |
| 1 | Bytecode committed | All 25 tracked `.pyc` files removed from the index with `git rm -r --cached`. **Deviation:** `__pycache__/` and `*.pyc` are in `tools/.gitignore` and `tests/.gitignore`, not the root `.gitignore`. The trusted `governance/synchronization-matrix.toml` on `main` classifies no rule for `.gitignore`, so the base-branch Repository Gate would fail this PR on an unclassified path. The two nested files cover every directory that held tracked bytecode and are classified as governance paths. A root rule needs a matrix classifier merged to `main` first |
| 2 | V4 implemented as optional | `governance/hypothesis-evaluation.md` *Evidence matrix*: every card carries a matrix; an owner table names #146 (COD, REV, TST), #147 (INT, REQ, DES), #148 (INTG, DEP, OPS) and #149 (VAL, ECO, H0, and the MKT, HUM, DEBT, BAL and ALT cards unless #143 assigns them earlier); from adoption no verdict stronger than `Open` is assigned or changed without a matrix; a triangulated verdict without one is invalid. `governance/templates.md` matches. `report/appendices/mechanism-hypotheses.md` *How to use this register* gains one navigation paragraph pointing to the format; it changes no claim, verdict or source-relying text, so no Flow D reset applies. "Approved change" column above restored to the approved wording. Enforcement: the validator rejects a card verdict paragraph that names `Plausible — triangulated` without a triangulated matrix in the same card (`evidence-matrix-triangulated-missing`). It does not fail on existing cards without a matrix. "Assigned or changed" is a base-versus-head property that the validator cannot detect from prose verdict paragraphs reliably, so the playbook states it as a rule that the author and independent review check against the diff |
| 3 | Validator satisfiable by one source | `tools/repository_validator/evidence_matrix.py` rejects a repeated Source ID in a matrix (`evidence-matrix-source-repeated`) and does not count the repeat toward triangulation; rejects a second matrix for the same hypothesis ID, a repeated part, and a mix of a matrix with and without a part (`evidence-matrix-duplicate`). Split-verdict label defined in the playbook and template: `**Evidence matrix — H0-B (attenuation premise) — verdict: Provisional support**`, one matrix per part. Tests added in `tests/repository_validator/test_evidence_matrix.py` |
| 4 | Gate exception accepts any date; not tied to review | (a) `validate_transition` keeps a changed surface `Verified` only with a valid `Last verified` strictly later than the old date; tests for an earlier and an invalid date. (b) `tools/repository_gate.py` `introduced_verified_transitions` reads the trusted contract and compares the base and candidate registries; `validate` fails a PR that introduces a `Verified` transition unless the work record says `independent_review = "Confirmed"`. An unparseable registry fails closed. Script mode imports the trusted checkout's package. Tests in `tests/test_repository_gate.py` with a synthetic registry (`tests/registry_fixture.py`). `status-model.md` states these are consistency checks, not proof of review. Not added: a check against future dates, which the fix text did not ask for |
| 5 | Condition 3 cannot be met | `status-model.md` *Same-PR final verification*: the reviewed head already carries the proposed state and date; another outcome or date needs a new commit and a repeated review; after review only a record-only commit (review record, work-record `independent_review`, regenerated RI) is permitted, with a recorded `git diff --name-only <reviewed head> HEAD` recheck as for #123 |
| 6 | One-parent merges; `AGENTS.md` overstates the check | `status-model.md`: a same-PR transition carried by a one-parent commit does not stand and is reverted by the next PR; the check applies to every merge commit that introduces a `Verified` transition, including a separate final verification PR, which must be up to date with `main`; "two-PR path stays valid in every case" removed. `AGENTS.md`: "decides whether the transition stands" replaced; revert bullet covers one-parent commits and separate PRs. `tools/merge_tree_check.py` warning text matches |
| 7 | Stale plan-owner references | Separate item, not part of V1–V6: exact synchronization of the maintainer's 2026-11-28 successor decision recorded on #143 and linked from #84. `AGENTS.md` (three places), `CONTRIBUTING.md` (two), `governance/issue-workflow.md` (two) now name #143 and keep #84 as history. `governance/memory.md`: one dated snapshot line and one owner line, kept minimal because other open PRs edit memory. Disclosed separately in the CHANGELOG entry and the work record's changelog reason |
| 8 | V1 tool test gaps | `tests/test_merge_tree_check.py` calls `main()` for exit 0 (pass and one-parent warning), 1 (failure) and 2 (unknown commit, unparseable registry); the fixture is a synthetic registry, not a copy of the live one. A commit with three or more parents is reported as "Merge commit with N parents", with a test |
| 9 | Records after review | Work record `independent_review = "Corrections required"`; review record committed as is; RI rebuilt and verified after adding it. Repeated independent review is required |

### Checks after correction round 1

Commands run at the corrected head. Results are in the PR record.

- `python3 -m unittest discover -s tests -p 'test_*.py'`
- `python3 -m tools.repository_validator`
- `python3 -m tools.evidence_state_check`
- `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base main --head HEAD`
- `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base main`
- Repository Intelligence rebuild and `verify`.

This section does not establish independent review, verification or merge
readiness.

## Correction round 2

Source: [repeat independent review](issue-144-2026-11-29-independent-rereview.md)
of head `8ea68b0`, outcome `Corrections required`, committed unedited. The work
record stays at `independent_review = "Corrections required"`; it changes only
after a repeated independent review of the delta from `8ea68b0`. The primary
agent cannot confirm its own corrections.

| # | Correction | Change |
| --- | --- | --- |
| 1 | Live-plan references to #84 remain | Navigation only; no claim changed. `governance/README.md` *Task intake and navigation* and `governance/hypothesis-evaluation.md` (opening section) now name live master plan #143 and keep #84 as history. `README.md`: the *Repository Map* lead-in link and the *Governance and work plan* row now point to #143, the row noting #84 as historical. `report/appendices/mechanism-hypotheses.md`: breadcrumb "Live work plan #143"; it changes no claim, verdict or source-relying text, so no Flow D reset applies. Left as they are, as the review directs: the historical deep link at register line 46, dated review and work records, and `evidence/primary/2026-ai-impacts-skill-formation.md` line 306. The work record's `reader-navigation` reason and the CHANGELOG separate-item file list are updated |
| 2 | "Stronger than `Open`" undefined and narrower than the first review's fix text | `governance/hypothesis-evaluation.md` *Application* now states: any assignment of, or change to, a verdict other than `Open` needs a matrix for that hypothesis, or that part of a split verdict, in the same change; this covers all five non-`Open` verdicts and retention in a dated successor assessment. **Decision on a change to `Open`:** it also needs a matrix in the same change, so that the rows that no longer carry the earlier verdict can be inspected. Keeping `Open` on a card that is already `Open` does not by itself need one; that card receives its matrix through its owner. **Difference from the first review's fix text** ("No verdict is assigned or changed after adoption without a matrix in the same change"): the only remaining exception is that keeping an existing `Open` verdict, or its restatement, needs no matrix. Every assignment of a non-`Open` verdict and every change, including a change to `Open`, needs one. CHANGELOG (V4) and the mapping table above match |
| 3 | Triangulated check narrower than described | Detection widened in `tools/repository_validator/evidence_matrix.py`. Any paragraph, list item or table row in a card (a section whose heading names a hypothesis ID) that names `Plausible — triangulated` with an em dash, en dash or hyphen, spaced or not, in any letter case, is checked; the opening-bold "verdict" condition is removed. The check is per hypothesis ID: the ID named in the sentence with the verdict, else the IDs named in the unit, else every ID in the card heading, must each have a triangulated matrix in the card; a matrix for one part of a split verdict counts for its ID. Matrix label lines are excluded. New tests cover the reviewer's probes (a) assessment paragraph without "verdict", (b) plain paragraph and list item, (c) two-ID card with one matrix, (d) hyphen, en dash, unspaced and lower-case spellings, plus a two-ID card with only one ID triangulated, a mention without an ID, and a triangulated split part. Remaining limits, stated in the playbook *What the validator checks*, `governance/README.md` and the CHANGELOG, and pinned by `test_documented_limits`: a negated mention inside a card also fails (fails closed); text under a heading with no hypothesis ID is not checked; a verdict not written as those words is not detected. The register passes unchanged: its one mention is in *Common assessment contract*, outside any card |
| 4 | `AGENTS.md` omits the new gate check | `AGENTS.md` *PR and implementation rules*: the trusted Repository Gate sentence now also lists that, for a PR that introduces a `Verified` transition, the work record says `independent_review = "Confirmed"` |
| Obs. | Condition 1 and the gate; stale memory lines | `status-model.md` *Automated consistency checks*: the Repository Gate is expected to fail on the head under review by design, as the one exception to condition 1; the brief's front matter must already say `Confirmed` there; every required check is rerun on the final head and must pass before merge. `governance/memory.md`: the "Active #133" snapshot line and the #133 owner line are marked historical (#133 closed 2026-10-24); no other memory line changed |

Not changed: the observations on future and earlier `Last verified` dates, the
file-names-only `git diff --name-only` recheck, the maintainer confirmation of the
#149 default owner, branch protection, the V6 label, and glossary terms. These
are not required corrections and stay as the review records them.

### Checks after correction round 2

Commands run at the corrected head. Results are in the PR record.

- `python3 -m unittest discover -s tests -p 'test_*.py'`
- `python3 -m tools.repository_validator`
- `python3 -m tools.evidence_state_check`
- `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base main --head HEAD`
- The same gate with `main`'s policy from a temporary worktree of `main`, removed afterwards.
- Repository Intelligence rebuild and `verify`.

This section does not establish independent review, verification or merge
readiness.

## Correction round 3

Source: [third independent review](issue-144-2026-11-29-independent-review-3.md)
of head `56dec4f`, outcome `Corrections required`, committed unedited. The work
record stays at `independent_review = "Corrections required"`; it changes only
after a repeated independent review of the delta from `56dec4f`. The primary
agent cannot confirm its own corrections. Edit above this section: the V4 row of
the mapping table now points to Correction rounds 1 to 3.

| # | Correction | Change |
| --- | --- | --- |
| 1 | The triangulated check recognises a card only by a hyphenated upper-case ID | Option (a), which the review prefers. `tools/repository_validator/evidence_matrix.py`: `_CARD_ID_RE` is replaced by `hypothesis_ids`, derived from the register's actual headings. Forms: `H0` and `H1` to `H5`; `H0-A` to `H0-R`; two or more capitals, a hyphen and digits (`COD-1`, `INTG-2`, `DEBT-1`, `ALT-6`); and that form with a lower-case suffix (`ALT-6a`), which belongs to the card of its base ID. An en-dash range in a heading (`## H1–H5 continuity`) names every ID in it. `E-` evidence entries, Source IDs (`P-2026-01`), comparisons (`C1`) and questions (`Q1`) do not match, so `### E-NBER` and `### E-PENG` are no longer cards. **Structural signal considered:** the cards sit under several level-2 sections (*H0*, *Competing explanations*, *Node functions, outcomes and tests*, *Cross-cutting mechanisms*, *H1–H5 continuity*), two of which are themselves cards. A list of section titles would break silently on a rename and would still need the ID to attribute a mention, so the ID form is used and the `E-` exclusion follows from it (one capital before the hyphen). **One rule for both checks:** matrix label validation now uses the same forms and `belongs_to_card`: a label `H0` under the H0 heading is accepted, as before; a label `ALT-6a` under `ALT-6` is now accepted (it was a card mismatch); a label that is not a hypothesis ID form, such as `E-NBER`, is a card mismatch. The triangulated check attributes a mention to card IDs or their suffixed sub-hypotheses, and a triangulated matrix `ALT-6 (ALT-6a)` counts for `ALT-6` and `ALT-6a`. Module docstring corrected: "a stronger verdict" replaced with the six-verdict rule; the test name with "stronger" is renamed. New tests: the ID forms of every heading type; every live hypothesis heading recognised and no evidence, Source, comparison or question heading; `H0` heading (synthetic and live register); `H1`–`H5` headings and the range heading (synthetic and live); `ALT-6a` mention, label, split label, a non-covering `ALT-6b` matrix, a suffixed heading, and a suffixed ID under another card; `E-NBER` and `E-PENG` in the live register not treated as cards and not usable as labels. `test_documented_limits` now pins evidence-entry, comparison, question and sub-heading sections as outside cards, and the two observations below. `governance/hypothesis-evaluation.md` *What the validator checks*, `governance/README.md` and the CHANGELOG V4 entry state the ID forms, the shared rule and the limits. The live register passes unchanged |
| Obs. | Colon split and contrast sentences | Documented as limits in the same three texts and pinned by `test_documented_limits`: a colon ends a sentence, so "COD-1: Open. COD-2: Plausible — triangulated." is attributed to every ID in the paragraph (fails closed); an ID named only for contrast in the verdict sentence takes the mention. Behaviour unchanged |

Not changed: sub-headings still end a card (now named as a limit); empty
matrices; the pointer from condition 1; and the repeat review's open
observations. These are not required corrections.

### Checks after correction round 3

Commands run at the corrected head with `PYTHONDONTWRITEBYTECODE=1`. Results
are in the PR record.

- `python3 -m unittest discover -s tests -p 'test_*.py'`
- `python3 -m tools.repository_validator`
- `python3 -m tools.evidence_state_check`
- `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base main --head HEAD`
- The same gate with `main`'s policy from a temporary worktree of `main`, removed afterwards.
- Repository Intelligence rebuild and `verify`.

This section does not establish independent review, verification or merge
readiness.

## Correction round 4

Source: an automated Codex review finding on PR #152 at `9e26ebb`
(P2, `tools/repository_validator/evidence_matrix.py`), confirmed by
reproduction before the fix.

- Finding: `_mentioned_ids` returned the IDs of the first sentence that
  carried a triangulated mention and named a card ID, so a paragraph
  "COD-1 is Plausible — triangulated. COD-2 is Plausible — triangulated."
  passed with only a COD-1 matrix.
- Fix: the IDs of every sentence in the unit that carries a mention are now
  combined; each sentence that names no card ID still falls back to the
  unit's IDs, then to every ID in the card heading. The docstring states this.
- Test: `test_every_triangulated_sentence_in_a_paragraph_is_checked` fails
  without the fix and passes with it.
- Review 4 was Confirmed at `a4a043f`; this delta needs its own independent
  review before the work record may keep `independent_review = "Confirmed"`.

### Checks after correction round 4

Same commands as after round 3, at the corrected head with
`PYTHONDONTWRITEBYTECODE=1`. Results are in the PR record.

This section does not establish independent review, verification or merge
readiness.
