# Issue #144 — fifth independent review, delta after correction round 4

Date: 2026-11-29. Owning issue: [#144](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/144).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-144-verification-v1-v6`, head `b863b09ea41f2b526233f7c6ffc11dd5760e70c8`,
base `main` `d9fafd3518b6901fa48853664477872330539a39`.
Scope: the delta `git diff 9e26ebb..b863b09` only (one commit, five files). Earlier reviews:
[first review](issue-144-2026-11-29-independent-review.md) (head `fd31055`),
[repeat review](issue-144-2026-11-29-independent-rereview.md) (head `8ea68b0`),
[third review](issue-144-2026-11-29-independent-review-3.md) (head `56dec4f`) and
[fourth review](issue-144-2026-11-29-independent-review-4.md) (head `a4a043f`).
Commit `9e26ebb` added only the fourth review record and the record-only steps that followed it.

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of commit `b863b09`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change, the corrections or the earlier reviews.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, the same one named in the author's commit trailer, and the four earlier reviews were made by the same model ID in other contexts. The model differs from the author's.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Four inputs are disclosed: (1) the fourth review record, read for the record shape and the earlier coverage; (2) the in-repo "Correction round 4" log in `issue-144-2026-11-28-implementation.md`, read only to compare its claims with the diff; (3) the commit message of `b863b09`; (4) the launching brief, which described the Codex finding and listed the items to judge. The Codex finding itself was not opened on GitHub; it was reproduced from the code at `9e26ebb`. Every finding below rests on the diff and on commands run by the reviewer.
- **Flow reviewed:** Governance change procedure for V1–V6, correction round 4. No Flow A–E.
- **Materials independently checked:** `git diff 9e26ebb..b863b09` for every file except the generated `agent-context.json`, which was checked with `verify`; `tools/repository_validator/evidence_matrix.py` at head in full; the new test and `test_documented_limits`; the sentence rule and the limits as written in `governance/hypothesis-evaluation.md` (lines 338–354), `governance/README.md` and the CHANGELOG V4 entry; the live hypothesis register through the validator.
- **Originals opened by the reviewer (exact version and location; unopened originals):** None needed. The delta changes one validator function, one test, one log section, one work-record field and one generated file. No source claim, brief, registry row, verdict or report text changed. The live issue and PR records (#144, #143, PR #152 and the Codex comment) were not opened.
- **Numbers recomputed (script or method; where not possible, why):** Unit tests: 190 run, 190 pass (189 at the fourth review; the delta adds one). Tracked bytecode: 0 (`git ls-files`). Live register: no matrix issue under the old or the new module; 468 text units, one with a mention of the verdict (line 131, outside a card), none with more than one mention sentence. Behaviour was compared by a reviewer-written script in a scratch directory outside the repository, which loaded the module at `9e26ebb` and the module at head side by side: 31 targeted cases, 17,998 random units with at least one mention, 20,000 random units with exactly one mention sentence, and 219 injections (three texts under each of the 73 live headings). The scratch directory was removed afterwards.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Not applicable. No hypothesis, verdict or source comparison changed.
- **Outcome:** `Confirmed`
- **Discrepancies found:** None that requires a correction. The fix is correct and complete for the finding. Four observations are listed below; the first is a behaviour change that the log words loosely.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** None from this delta. The repeat review's request to confirm the #149 default owner still stands.
- **Review date:** 2026-11-29.

## What the outcome covers

`Confirmed` applies to the full change at head `b863b09`, on this basis: the first review covered the whole change at `fd31055`; the repeat review covered the delta to `8ea68b0`; the third review covered `8ea68b0..56dec4f`; the fourth review covered `56dec4f..a4a043f` and was `Confirmed`; `a4a043f..9e26ebb` added only the fourth review record and its record-only steps, and was not reviewed here beyond that description; this review covers `9e26ebb..b863b09`.

This reviewer did not re-review V1–V3, V5 or V6, or the parts of V4 outside `_mentioned_ids` and its test. For those the outcome relies on the earlier records. The outcome does not cover any commit after `b863b09` other than this record, the work-record update to `Confirmed` and the Repository Intelligence rebuild that those two need. It is not a statement that the change is merged or verified.

## Checks run

All commands ran at head `b863b09` with `PYTHONDONTWRITEBYTECODE=1`. The working tree was clean before the review and holds only this record after it.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base main --head HEAD` | Repository Gate passed |
| Main-policy gate: `git archive main` (`d9fafd3`) unpacked in a scratch directory, its `tools.repository_gate` run from there with `--policy-root <main copy> --candidate-root <clone> --repo <clone> --base main --head HEAD` | Repository Gate passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh at `b863b09`; stale once this record is added |
| Mutation: tests at head with `evidence_matrix.py` from `9e26ebb`, in a scratch copy | 37 tests, 1 failure: `test_every_triangulated_sentence_in_a_paragraph_is_checked` only |

## The finding and the fix

| Question | Verdict | Basis |
| --- | --- | --- |
| Finding reproduced | Yes | At `9e26ebb`, a two-ID card with "COD-1 is Plausible — triangulated. COD-2 is Plausible — triangulated." and only a COD-1 matrix returns no issue. |
| Fix correct | Yes | At head the same text returns one issue, for `COD-2`. With both matrices it returns none. |
| Fix complete for the class | Yes | Every sentence with a mention now contributes. The second verdict is also caught when the sentences are joined by a semicolon, an exclamation or question mark, or a line break inside the paragraph; when a sentence without a mention stands between them; with bold markup; with hyphen, en-dash or lower-case spelling; for `ALT-6a` and `ALT-6b` in the ALT-6 card; and for a range ("H1 is …. H2–H4 are …" fails for H2, H3 and H4). The order of the sentences no longer matters. |
| No coverage lost | Yes | In 17,998 random units the IDs returned at head always contain the IDs returned at `9e26ebb`. The function never returns an empty list for a unit with a mention. |
| Units with one mention sentence | Unchanged | 20,000 random units with exactly one mention sentence give identical results under both modules. |
| Test | Adequate | The new test fails without the fix and passes with it; it is the only test that fails under the old module. |
| Docstring | Accurate | It states the per-sentence rule and that the IDs are combined. |
| Governance texts | Consistent | `governance/hypothesis-evaluation.md` states the rule per mention ("the sentence with the verdict; if that sentence names none, …"). The old code did not apply it to a second mention; the new code does. No text change is needed there, in `governance/README.md` or in the CHANGELOG. |

## Documented limits and the live register

| Limit as documented | Behaviour at head | Changed by the delta |
| --- | --- | --- |
| A negated mention in a card fails | Fails for every card ID | No |
| Text under a heading without a hypothesis ID is not checked | No issue (the pinned cases pass unchanged) | No |
| A verdict not written as those words is not detected | No issue | No |
| A colon ends a sentence: "COD-1: Open. COD-2: Plausible — triangulated." with a COD-2 matrix | Fails for `COD-1` | No |
| A contrast ID takes the mention: "Unlike COD-2, the first hypothesis is …" with a COD-2 matrix | No issue | No |
| No comparison with the base | The module still takes one text | No |

`test_documented_limits` is not edited in the delta and passes under both modules. Each pinned case has at most one mention sentence, which is the class shown above to be unchanged.

Live register (`report/appendices/mechanism-hypotheses.md`): no issue under either module. Its single mention is outside a card, and no unit has two mention sentences, so the delta cannot change its result. Of the 219 injections under live headings, 217 give identical issues under both modules. The two that differ are the two-sentence texts under the COD and ALT-6 headings, where the head module also reports the second ID. That is the intended effect.

## Correction log against the diff

| Claim in "Correction round 4" | Verdict |
| --- | --- |
| Source: Codex finding on PR #152 at `9e26ebb`, confirmed by reproduction | Reproduced by this reviewer at `9e26ebb`. The PR comment was not opened. |
| Finding: the first such sentence's IDs were returned | Accurate |
| Fix: IDs of every sentence with a mention are combined | Accurate |
| "each sentence that names no card ID still falls back to the unit's IDs, then to every ID in the card heading" | Accurate for the behaviour at head. The word "still" understates one change; see observation 1. |
| The docstring states this | Accurate |
| The test fails without the fix and passes with it | Confirmed by the mutation run |
| The delta needs its own review before the work record may say `Confirmed` | Consistent with the diff: the work record is set back to `Corrections required` |

The diff contains nothing the log does not mention, apart from the generated `agent-context.json` (five digests, verified fresh).

## Corrections required

None.

## Observations

These are not required corrections.

1. **A sentence with a mention and no ID now always falls back.** At `9e26ebb` the fallback applied only when no mention sentence in the unit named a card ID. At head it applies to each such sentence. Example in a two-ID card with a COD-1 matrix: "COD-1 is Plausible — triangulated. COD-2 is Open. The Plausible — triangulated verdict rests on two families." passed before and now fails for `COD-2`, because the third sentence names no ID and is attributed to every ID in the paragraph. Without the "COD-2 is Open" sentence it still passes. This is stricter, fails closed, follows the rule as the playbook words it, and has no effect on the live register. It is the same kind of case as the documented colon limit. The log's "still falls back" describes the rule correctly but does not say that its reach grew. A clause in the log, or a line in the playbook's list of limits, would make this explicit.
2. **Related new strictness, intended.** "Unlike COD-2, the first hypothesis is Plausible — triangulated. COD-1 is Plausible — triangulated." with only a COD-2 matrix passed before and now fails for `COD-1`. A table row with two verdict cells is also checked for both.
3. **Test coverage of the new rule.** The new test pins the two-named-sentences case with a full stop. The semicolon case and the named-plus-unnamed case of observation 1 are not pinned. One test line each would fix the behaviour against a later change.
4. **Earlier open observations stand:** slash shorthand ("COD-1/2", "ALT-6a/b") names only the first ID, so a second verdict written that way is still not checked; ranges other than a tight en dash; tokens such as `GPT-4` that have the ID form; two matrix forms for one sub-hypothesis; and the items listed under observation 6 of the fourth review. The delta does not change any of them.

## After this record

The work record says `independent_review = "Corrections required"`. This reviewer did not change it. Updating it to `Confirmed` and rebuilding Repository Intelligence (this record makes it stale) are record-only steps for the primary agent, followed by the required checks on the final head.
