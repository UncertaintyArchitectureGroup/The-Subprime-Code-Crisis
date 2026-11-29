# Issue #144 — third independent review, delta after correction round 2

Date: 2026-11-29. Owning issue: [#144](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/144).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-144-verification-v1-v6`, head `56dec4f99913de29bbbf242a69ba3c8123cecb13`,
tree `8901cc279e1b89c1ac28bd534c766b122f327b17`, base `main` `d9fafd3518b6901fa48853664477872330539a39`.
Scope: the delta `git diff 8ea68b0..56dec4f` only. Earlier reviews:
[first review](issue-144-2026-11-29-independent-review.md) (head `fd31055`) and
[repeat review](issue-144-2026-11-29-independent-rereview.md) (head `8ea68b0`).

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of all six commits `8ea68b0..56dec4f`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change, corrections or earlier reviews.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, and both earlier reviews were made by the same model ID in other contexts. The model differs from the author's.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Three inputs are disclosed: (1) the repeat review record, whose four corrections define this review's scope; (2) the in-repo "Correction round 2" log in `issue-144-2026-11-28-implementation.md`, read only to compare its claims with the diff; (3) the launching brief, which listed six items to check. Every finding below rests on the diff, the live issue record and commands run by the reviewer.
- **Flow reviewed:** Governance change procedure for V1–V6, correction round 2. No Flow A–E.
- **Materials independently checked:** `AGENTS.md` on `main` in full; `governance/independent-review.md` and `governance/templates.md` at head; `git diff 8ea68b0..56dec4f` for every file except the generated `agent-context.json`, which was checked with `verify`; `tools/repository_validator/evidence_matrix.py` at head in full; the new tests; `governance/hypothesis-evaluation.md` *Evidence matrix*; `governance/status-model.md` *Same-PR final verification*; `AGENTS.md` at head (lines 211, 415, 419–426); every remaining `#84` reference outside `governance/reviews/` and `governance/work-records/`; the headings and verdict statements of the live hypothesis register.
- **Originals opened by the reviewer (exact version and location; unopened originals):** Live GitHub API on 2026-11-29: #144 body (proposal table, V4 row) and its one decision comment (2026-11-28, "all of V1–V6 as proposed"); the parent link shows #143 open with the title "… (successor to #84)". No external research source is in scope: no source claim, brief or registry row changed in the delta. Not opened: the decision card in the maintainer's Claude project, and #143 and #84 bodies (the repeat review opened them; this delta changes only links to them).
- **Numbers recomputed (script or method; where not possible, why):** Unit tests: 183 run, 183 pass (176 at the repeat review). Tracked bytecode: 0 (`git ls-files`). Validator behaviour probed with 39 reviewer-written inputs and 8 injected edits of the live register, calling `validate_evidence_matrices` directly from a scratch directory outside the repository; results are in the tables below. The live register returns no matrix issue and has one mention of the triangulated verdict (line 131, *Common assessment contract*).
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Not applicable. No hypothesis, verdict or source comparison changed. The report edit is one breadcrumb link.
- **Outcome:** `Corrections required`
- **Discrepancies found:** One numbered correction below. All four corrections of the repeat review are implemented. Correction 3 leaves one undocumented limit of the same kind the repeat review named: the description is broader than the behaviour.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** None blocks the correction. The decision that a change to `Open` needs a matrix does not need a separate maintainer decision (reasons below); it should be named in the PR summary so the maintainer sees it. The repeat review's request to confirm the #149 default owner still stands.
- **Review date:** 2026-11-29.

## Checks run

All commands ran at head `56dec4f` with `PYTHONDONTWRITEBYTECODE=1`. The working tree was clean before the review and holds only this record after it.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 183 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base main --head HEAD` | Repository Gate passed |
| Main-policy gate: temporary worktree of `main` (`d9fafd3`), its `tools.repository_gate` run as a module from the worktree and as a script from `/`, with `--policy-root <main worktree> --candidate-root . --repo . --base main --head HEAD` | Repository Gate passed (both) |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh at `56dec4f`; stale once this record is added |

The temporary worktree was removed after the run; `git worktree list` shows only the clone.

## The four corrections of the repeat review

| # | Verdict | Basis in the diff and code |
| --- | --- | --- |
| 1 | Done | `governance/README.md` and `governance/hypothesis-evaluation.md` name live master plan #143 and keep #84 as history. `README.md` (two links) and the register breadcrumb point to #143. The work record's `reader-navigation` reason and the CHANGELOG file list are updated. Remaining `#84` mentions are historical: `AGENTS.md` line 256, `issue-workflow.md` line 58, older CHANGELOG entries, `memory.md` line 28 (dated history), the register deep link at line 46 and the skill-formation brief line 306, as the repeat review directed. |
| 2 | Done | *Application* states the rule in terms of the six verdicts: any assignment of, or change to, a verdict other than `Open` needs a matrix; a change to `Open` needs one; keeping an existing `Open` does not. No "stronger than `Open`" wording remains in the playbook, CHANGELOG or mapping table. The correction log records the difference from the first review's fix text. |
| 3 | Done as widened; one undocumented limit (correction 1 below) | The opening-bold condition is gone. Reviewer probes confirm detection in an assessment paragraph, plain paragraph, list item, list continuation, table row, block quote, link text, wrapped line and non-breaking spaces; with em dash, en dash, hyphen and any letter case; and per hypothesis ID in a two-ID card. The three stated limits behave as stated and are pinned by `test_documented_limits`. |
| 4 | Done | `AGENTS.md` *PR and implementation rules* lists the `independent_review = "Confirmed"` check for a PR that introduces a `Verified` transition. It matches `status-model.md` and `governance/README.md`. |
| Obs. | Done | `status-model.md` sentence on the reviewed head (assessed below). `memory.md`: two lines marked historical; no other line changed. |

## Probes of the widened triangulated check

Reviewer inputs; `validate_evidence_matrices` at head. "Fails" means `evidence-matrix-triangulated-missing`.

| Probe | Result | Matches the documentation? |
| --- | --- | --- |
| Live register, unchanged | No issue | Yes |
| Live register, REV-1 starting verdict changed to triangulated (line 1183) | Fails for REV-1 only | Yes |
| Live register, H0-B assessment paragraph changed to `Plausible - triangulated` (line 209) | Fails for H0-B | Yes |
| Live register, verdict changed in the *Current verdicts are retained* table, the ALT *Initial verdicts* line 335, or the *Cross-cutting mechanisms* lead | No issue | Yes: headings without a hypothesis ID |
| **Live register, a whole-thesis H0 verdict of triangulated written under `## H0: separate the premise…` (line 138)** | **No issue** | **No: the heading names H0** |
| Card headed `### H1 — …` or `### ALT-6a — …` with a triangulated verdict | No issue | No |
| Matrix labelled `H0` under `## H0: …` | Accepted; the two-family rule is applied to it | Shows the module treats H0 as a hypothesis ID elsewhere |
| Live register, negated mention added under `### E-NBER` | Fails, message "E-NBER: text in this card names…" | No: an evidence section is treated as a card |
| Same mention under `### E-Xu` | No issue | Inconsistent with the row above |
| `#### ` sub-heading inside a card, verdict under it | No issue | Yes, by the letter of the limit; the register has no such sub-headings |
| Two-ID card, "COD-1: Open. COD-2: Plausible — triangulated.", matrix for COD-2 only | Fails for COD-1 | Fails closed; the sentence split at the colon is not described |
| Two-ID card, "Unlike COD-2, the first hypothesis is Plausible — triangulated.", matrix for COD-2 only | No issue | Not described; needs wording a reviewer would catch |
| Split verdict: prose calls one part triangulated, the triangulated matrix is for another part | No issue | Yes: "a matrix for one part … counts for its ID" |
| `Plausible -- triangulated`, `&mdash;`, U+2212, U+2015, reversed word order, verdict in a heading, setext heading | No issue | Yes: "not written as those words" |
| Matrix labelled triangulated, prose says `Open` | No issue | Yes: label-versus-prose is left to review |

No false positive exists on the live register today. The false negatives that matter are in the first group marked "No".

## The decision that a change to `Open` needs a matrix

Consistent with the approved proposal and with the method. No separate maintainer decision is needed.

- The approved V4 text is "An evidence matrix inside each hypothesis card in the existing register … The validator checks the triangulation rule against it." The approved end state is a matrix in every card. The staged application (existing cards receive theirs through #146–#149) is the departure from that text; it was disclosed and reviewed in round 1. The new rule shrinks the staging exception, so it moves toward the approved text, not away from it.
- The remaining exception is narrow and stated: keeping an existing `Open` verdict needs no matrix until the owning cluster issue.
- The method fits. `Open` means "not adequately assessed or material evidence is missing"; a change to `Open` is a claim-level judgment about evidence that earlier carried a verdict, and the playbook requires the rationale, sources and counterevidence next to any verdict. The template and the validator accept a matrix labelled `Open`.
- The validator does not enforce this rule and the text says so (no base comparison). It is an author and reviewer duty. That is within "validator checks the triangulation rule", which is the only automated check the proposal names.
- `AGENTS.md` governance procedure step 8 requires a return to the maintainer when implementation "exposes a materially different decision". This is not one. It is disclosed in the CHANGELOG and the correction log. Name it in the PR summary.

One practical edge, not a defect of this delta: the validator rejects a matrix with no rows (`evidence-matrix-empty`, present before `8ea68b0`). A card moved to `Open`, or an `Open` card reaching its owner, needs at least one registered source row. Several `Open` cards today say no assessed comparison exists. The owning cluster issues will meet this.

## The `status-model.md` sentence on the reviewed head

Coherent with condition 1 and with `AGENTS.md`.

- It is accurate. The gate check added in round 1 fails any PR that introduces a `Verified` transition while the work record is not `Confirmed`, and condition 3 lets the record change only after review.
- It weakens nothing. The expected failure is on the head under review only. The sentence requires every required check to be rerun and to pass on the final head before merge. `AGENTS.md` line 211 ("every completion gate passes, and independent review is `Confirmed`") and line 415 define the completion gates as the integration-audit checklist and the independent-review gate, and state that a passing Repository Gate establishes none of them. No `AGENTS.md` rule is contradicted.
- It applies equally to a separate final verification PR, which the paragraph already covers.

Two reading notes, not corrections. Condition 1 itself does not point to the exception, which sits four paragraphs lower. While the gate fails on the reviewed head for this reason, its other checks are not shown as passing there; they are first seen to pass on the final head, which the text requires.

## Navigation edits

Mechanical. `README.md`: two link targets change from issue 84 to 143; the *Governance and work plan* row label changes to "live plan #143" and gains "(successor to #84, now historical)". Register: the breadcrumb label and target change to #143. No claim, number, verdict, source-relying sentence or anchor changed, so no Flow D reset applies. The successor decision is recorded on #143 and in `AGENTS.md` at head.

## Constitution and consistency

- **Principles 6, 7 and 12.** Every `AGENTS.md` edit in the delta is one sentence that lists an already disclosed gate check. The decision record on #144 covers V1–V6. Nothing is changed silently.
- **Principle 11.** Not weakened. The new sentence states that the checks are not proof of review.
- **Principles 1–5, 8, 9.** No source, claim, verdict, brief or protocol changed. Both earlier review records are in the tree.
- **Playbooks versus `AGENTS.md`.** No remaining conflict on the live plan or on the gate's checks.

## Corrections required

1. **The triangulated check recognises a card only by a hyphenated upper-case ID in the heading, and the documentation does not say so.** Files: `tools/repository_validator/evidence_matrix.py` (`_CARD_ID_RE`, used by `_triangulated_without_matrix`); `governance/hypothesis-evaluation.md` *What the validator checks* ("text under a heading that names no hypothesis ID is not checked"); `governance/README.md`; `CHANGELOG.md` (V4); the round 2 log ("a section whose heading names a hypothesis ID"). Behaviour found:
   - A triangulated verdict written under the live heading `## H0: separate the premise, mechanism, consequences and remedy` passes with no matrix. #143 gives #149 the whole-thesis H0 verdict, so this is the most load-bearing verdict in the register. The same module accepts a matrix labelled `H0` under that heading, so it treats H0 as a hypothesis ID in one check and not in the other.
   - Headings that name `H1`–`H5`, or an ID with a lower-case suffix such as `ALT-6a`, are not cards for this check either.
   - `### E-NBER` and `### E-PENG` match the pattern and are treated as cards: any mention of the verdict there fails, with a message that names `E-NBER` as the hypothesis. `### E-Xu` and the other evidence headings do not match.

   Fix, one of: (a) make the check recognise the hypothesis IDs the register uses, at least `H0`, and add tests; or (b) state the exact ID form in the three texts above, name `H0`, `H1`–`H5` and lower-case-suffix IDs as not covered and `E-NBER`/`E-PENG` as covered, and pin both in `test_documented_limits`. Option (a) for `H0` is preferred, because a documented gap would leave the whole-thesis verdict outside the one automated triangulation check that V4 names. With either option, also correct the module docstring, which still says "Whether a stronger verdict was assigned or changed"; the rule no longer uses "stronger".

After the correction: keep the work record at `Corrections required`, rebuild and verify Repository Intelligence (this record makes it stale), and repeat independent review. The repeat can be limited to the delta from `56dec4f`. The primary agent cannot confirm its own corrections.

## Observations

These are not required corrections.

- **ID attribution inside a unit.** The sentence split treats a colon as a boundary, so "COD-2: Plausible — triangulated." in a two-ID card is attributed to every ID in the unit. This fails closed. A sentence that names another card ID only for contrast is attributed to that ID. The register's own convention ("INT-1 **Open**; INT-2 **Open**") is attributed correctly. One clause in the playbook on the colon case would be enough.
- **Sub-headings.** Any heading of any level ends a card. A verdict or a matrix under a `####` sub-heading is outside the card. The register has none today.
- **`ALT-6a` and `ALT-6b`.** A matrix labelled `ALT-6a` under the `ALT-6` heading fails as a card mismatch; the split form `ALT-6 (ALT-6a)` passes. This behaviour predates the delta. #149 should know it before it writes those matrices.
- **Empty matrices.** See the edge noted under the `Open` decision.
- **Condition 1.** A short pointer from condition 1 to the *Automated consistency checks* paragraph would let it be read alone.
- The repeat review's open observations stand: future and earlier `Last verified` dates; the file-names-only recheck; the maintainer confirmation of the #149 default owner; no branch protection on `main`; the V6 label; glossary terms for "research cluster" and "edition".
