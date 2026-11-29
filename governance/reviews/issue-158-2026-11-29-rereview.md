# Issue #158 — independent re-review of correction round 1 (P-2025-02 v1/v4 comparison)

Date: 2026-11-29. Owning issue: [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158)
(parent [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-158-flow-c`, head `dc307ea65c0e3f273f28b3b39c7ce743dbbfebf9`.
Reviewed object: exactly `git diff ed29482 dc307ea` (4 files). The
[first review](issue-158-2026-11-29-independent-review.md) covered
`git diff a5c5725 ed29482` and is not repeated here.

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of commits `ed29482` and `dc307ea` and of the [implementation record](issue-158-2026-11-29-implementation.md), including its section "Correction round 1 (2026-11-29)".
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change or the corrections.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Inputs disclosed: (1) the committed implementation record with its correction section; (2) the first review record; (3) the launching brief, which listed the scope, the strings to confirm and the checks to run.
- **Flow reviewed:** Flow C — changed source, P-2025-02, correction delta only.
- **Materials independently checked:** the full delta; the first review's findings 1 to 5; the outcome definitions in `governance/independent-review.md`; the regenerated `agent-context.json` hunks.
- **Originals opened by the reviewer:** arXiv 2503.14499 v1 PDF and v4 PDF, see [Originals opened](#originals-opened).
- **Numbers recomputed:** none needed; the delta adds quoted strings and locators only.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable; the delta touches no matrix row, verdict or use.
- **Outcome:** `Corrections required`
- **Discrepancies found:** findings 1 to 3 of the first review are resolved in substance and every quoted string is exact. One new, narrow defect: the correction to the forecast row moved the v4 central estimate "mid-2029" under a §1 locator; it is in §5 only (new finding 6). One smaller wording point in the implementation record (new finding 7). Neither reaches a repository use.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** unchanged from the first review (the two-PR state path in finding 5; the unread Appendices H.7–J in finding 4; the route to the full Chen–Stratton PDF). Nothing new.
- **Review date:** 2026-11-29.

## Scope

| File in `git diff ed29482 dc307ea` | Treatment |
| --- | --- |
| `evidence/primary/2025-metr-task-horizon.md` (3 lines changed) | Reviewed in full against v1 and v4 |
| `governance/reviews/issue-158-2026-11-29-implementation.md` (2 table rows, new correction section) | Reviewed in full |
| `governance/reviews/issue-158-2026-11-29-independent-review.md` (added) | Excluded: the first review record itself |
| `governance/repository-intelligence/agent-context.json` | Sanity check only: the digest, the two changed file hashes and the new entry for the first review record are the expected consequences of the three files above; `verify` reports the context fresh |

No use, registry row, state field, matrix row or other brief section changed in
this delta.

## Originals opened

Direct `curl` to `arxiv.org` returned `CONNECT tunnel failed, response 403`, as
in the first review. Both PDFs were read through WebFetch (PDF converted to text
and answered by a helper model that quotes only short strings). "Exact" means an
exact-string question against that conversion, not a byte comparison. Both
conversions were queried in two parts (offset 0 and offset 100000), so the
searches below cover the whole converted text: 120,517 characters for v1 and
119,578 for v4 (which ends inside Appendix H.6, as the first review records).

| Statement in the corrected text | Source and locator | Result |
| --- | --- | --- |
| v1 "roughly 5x shorter" (§1) | v1 §1: "...find a similar trend, though horizons are roughly 5x shorter." | Exact |
| v1 "approximately 5x shorter than the 50% horizons" (§8.3) | v1 §8.3: "...these horizons are approximately 5x shorter than the 50% horizons (Section 4.2.1)." | Exact |
| v1 80% doubling 213 days (§4.2.1) | v1 §4.2.1: "The doubling time in 80% time horizon (213 days) is similar to the doubling time of 50% time horizon..." | Exact |
| "substantially shorter" no longer attributed to v1 | Not present anywhere in v1; the Figure 6 caption says "substantially lower" | Removal is right |
| v4 §1 "roughly 5x shorter" | v4 §1: "We also measure the 80% time horizon of models (Figure 17) and find a similar trend, though horizons are roughly 5x shorter." | Exact |
| v4 §3.2.1 "models' 80% time horizons are 4-6x shorter"; 204 days | v4 §3.2.1, both sentences | Exact |
| v4 "a fit on 2024 models gives 143 days (§4.1)" | v4 §4.1: "the doubling time predicted by HCAST + SWAA + RE-bench using 2024 models is 143 days" | Accurate; single occurrence of "143 days" |
| v1 forecast "between late 2028 and early 2031" (§1) | v1 §1: "...between late 2028 and early 2031 (Figure 12)."; §8.3 repeats "from late 2028 to early 2031" | Exact |
| v1 central late 2029 (§7.1) | v1 §7.1: "(80% CI width about 2 years, central estimate late 2029)" | Exact |
| v4 §1 "between mid-2028 and mid-2031" | v4 §1: "between mid-2028 and mid-2031 (Figure 6)." | Exact |
| v4 Discussion "from mid-2028 to mid-2030" | v4 §6 Summary: "spans from mid-2028 to mid-2030 (Section 5)" | Exact |
| v4 §5 "about 2 years" | v4 §5: "(80% CI width about 2 years, central estimate mid-2029)." | Exact |
| v4 central estimate mid-2029 | v4 §5 only (sentence above). §1 contains neither "central estimate" nor "mid-2029" | Value right; locator wrong as now written (finding 6) |

## Resolution of the first review's findings

| # | First-review finding | Resolution on `dc307ea` |
| --- | --- | --- |
| 1 | v1's 80% horizon misquoted as "substantially shorter" | **Resolved in the brief.** The v1 cell now gives both v1 strings with their sections and the 213-day figure; the v4 cell records both "roughly 5x" (§1) and "4-6x" (§3.2.1). All strings exact. The implementation-record row is corrected, with one loose quotation (finding 7). |
| 2 | "2024–2025 models 143 days" | **Resolved.** The bullet reads "a fit on 2024 models gives 143 days (§4.1)", which matches the source. |
| 3 | Forecast row understated v1 and omitted the v4 inconsistency | **Resolved in substance.** The v1 dates and central estimate are given with correct locators; the v4 mismatch between §1 (mid-2028 to mid-2031) and the Discussion and §5 (mid-2028 to mid-2030; about 2 years) is recorded; "Not adopted, as before" stands. The rewrite misplaces one v4 locator (finding 6). |
| 4 | Appendices H.7–J unread | **Unchanged, disclosed.** The correction section restates that it must be resolved or accepted by the maintainer before `Reviewed brief`. This reviewer again reached only Appendix H.6. |
| 5 | `Needs re-review` is the gate-compatible state; two-PR path | **Unchanged, disclosed.** No state field changed in the delta. |

## New findings

6. **The v4 central estimate "mid-2029" is now located in §1; it is in §5.**
   *Location:* `evidence/primary/2025-metr-task-horizon.md`, "What changed between v1 and v4", row "Forecast", v4 cell; the same row in the implementation record.
   *Problem:* before the correction the cell read "§1/§5: ... central estimate mid-2029", which covered the source. It now reads "§1: >1 month (167 work hours) horizon "between mid-2028 and mid-2031", central estimate mid-2029; the Discussion gives ... and §5 a width of "about 2 years", which do not match §1". The implementation record says outright "central mid-2029 (§1)". v4 §1 gives no central estimate; "mid-2029" occurs once in the converted text, in §5, in the same parenthesis as "about 2 years" ("80% CI width about 2 years, central estimate mid-2029"). The value is right; the locator is not. A side effect: the cell sets §5 against §1, yet the central estimate it files under §1 comes from the §5 sentence.
   *Required correction:* attach the central estimate to §5, for example: `§1: >1 month (167 work hours) horizon "between mid-2028 and mid-2031"; §5: "80% CI width about 2 years, central estimate mid-2029"; the Discussion gives an 80% interval "from mid-2028 to mid-2030". The §1 range does not match the §5 width or the Discussion interval`. In the implementation record, change "central mid-2029 (§1)" to "central mid-2029 (§5)". No use changes.

7. **The implementation record quotes "roughly 5x shorter" for both v1 §1 and v1 §8.3.**
   *Location:* implementation record, v1/v4 table, row "80% horizon", v1 cell; correction section, item 1.
   *Problem:* "roughly 5x shorter" is the §1 wording. §8.3 says "approximately 5x shorter". The brief has both strings right; only the record's shortened form puts one quotation over two locators.
   *Required correction:* minor; fix with finding 6, either by dropping the quotation marks or by writing `"roughly 5x shorter" (§1), "approximately 5x shorter" (§8.3)`.

No other new error was found. The delta introduces no change to any use, state,
verdict or locator outside the three corrected lines, and the correction
section describes the changes accurately apart from the two points above.

## Checks run

All on head `dc307ea`, with `PYTHONDONTWRITEBYTECODE=1`, before this record was
added. The working tree was clean before and after.

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Repository Intelligence context is fresh |

## What the outcome covers

`Corrections required` applies to the delta at head `dc307ea`. It is narrow:
one locator in one table cell of the brief, and two cells and one sentence of
the implementation record. Every quoted string the correction added is exact,
and findings 1 to 3 need no further work beyond finding 6. The fix to the brief
is not record-only, so a review of that next delta is needed; it can be limited
to the forecast row and the two record lines.

## Issue acceptance, as observed

Unchanged from the first review. AC-1 for P-2025-02 is met subject to finding 6;
AC-4 is not met, because this review is `Corrections required` and no `Verified`
transition is in this change. #158 stays open after this change.
