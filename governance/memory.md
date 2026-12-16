# Dated repository handoff

## Snapshot

- 2026-11-29: live master plan is [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143), successor to #84 (historical) by the maintainer decision of 2026-11-28. [#144](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/144) owns governance rules V1–V6 (this PR). #133 is closed; its final metadata PR #142 is merged. Entries below are dated history.
- Reason for the replan: 37/42 sources `Verified`, but the hypothesis register holds 28 `Open`, 4 `Provisional support`, no triangulated verdicts.
- 2026-11-29: #136 close-out PR #150 merged (independent review of PR #137 **Confirmed**, [record](reviews/issue-136-2026-11-28-independent-review.md)).
- 2026-11-29: R0 #145 prior-art search merged through PR #151 (73 candidates; four independent search reviews, last Confirmed). Thesis and mechanism were public from 2023; no located pre-cutoff work combines all six elements or states E4. Maintainer chose claim wording **W2** (contribution as decomposition) on 2026-11-29.
- 2026-10-24: Design [issue #133](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/133) full Chapter 5 content merged through [PR #141](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/141), accepted main `480c01901f81e16e71671b57a36b2b8d907f4f78`, tree `97b8e75d5bbd124cca5ce03b8dc81fb9ea176da5`, identical to independently reviewed head. Postmerge [Main health #40133864628](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/actions/runs/40133864628) Success.

## Active owners

- #143 owns cross-issue order; #144 governance V1–V6; #88 editorial umbrella.
- Next: apply W2 to `TERMINOLOGY_AND_ATTRIBUTION.md`, then phase 1 Flow A intake [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153), then clusters C1 #146 (#92–#94), C2 #147 (#89–#91), C3 #148 (#95–#97, #49), C4 #149 (#98, #99).
- Edition 1 target (maintainer, 2026-11-29): chapters 1–5 with W2 attribution, register with matrices and verdicts for H0–H5 and review, team diagnostic. Chapters 6–17 (#126–#132) move to Edition 2. Site #74/PR #75 paused until then.

## Decisions

- 2026-12-16: E3 cap applied to Chen–Stratton (P-2026-04); its three C1 rows are now `Weak` in the register. The brief's *hypothesis bearings* still say `Moderate` (dated 2026-11-30). Its next Flow C must update them.

- 2026-11-28 defaults, overridable: research before chapters 6–17; node issues kept as sub-issues; V1–V6 as one proposal; #143 successor plan; #54 pilot after C1 (superseded 2026-11-30: no pilot; the work prepares an analysis and a report); another Claude model in a clean session without author notes counts as independent reviewer (to be made canonical via #144).

## Evidence

- Review record: reviewer Claude Fable 5.2 in a separate clean session; AC-1–AC-4 met; eight non-material observations O-1–O-8.
- 2026-11-29: #153 Batch A registered nine objects (P-2024-02/03, P-2025-10/11/12, D-2025-11, S-2023-01, S-2025-06/07); P-2024-02 `Brief in progress` (DORA 2024 PDF unreachable); the other eight `Verified / 2026-11-29` after four independent reviews, merged in PR #155 (`e1cff0d`).
- 2026-11-29: #153 Batch B (branch `issue-153-phase1-batch-b`) registers 13 #111 candidates as P-2023-03, P-2025-13/14, P-2026-07 to P-2026-16, all `Reviewed brief`; D11 is already P-2024-03 and is not re-registered. Proposed `Verified / 2026-11-29`; the first independent review (two parts) returned `Corrections required`, applied in correction round 1; repeat review pending ([record](reviews/issue-153-2026-11-29-batch-b-implementation.md)).
- 2026-11-29: #146 C1 (branch `issue-146-c1-matrices`) adds seven evidence matrices and dated COD/REV/TST verdicts; every earlier verdict is retained, including `Provisional support` for REV-1's review-process component. Cluster-end Flow D: seven register sources carry proposed `Verified / 2026-11-29`; 17 sources gain the register in `Current use` and are `Needs re-verification` / — until a later final verification. P-2026-04 (Chen–Stratton, unreviewed 19 November 2026 edition) and P-2025-02 (METR horizon, unreviewed arXiv v2–v4) are `Needs re-review` under Flow C. First independent review `Corrections required`, applied in correction round 1; repeat review `Corrections required`, applied in correction round 2; review of that delta pending ([record](reviews/issue-146-2026-11-29-c1-implementation.md)).
- 2026-11-29: #158 Flow C (branch `issue-158-flow-c`): P-2025-02 (METR horizon) re-reviewed against arXiv v4 (retitled, NeurIPS 2025; scoring result unchanged), registry identity updated so state stays `Needs re-review` / `Needs re-verification` / — (transition gate), Verified via a later final verification PR; P-2026-04 (Chen–Stratton) re-review stopped (19 November edition unreadable beyond p.32 via WebFetch, curl blocked), stays `Needs re-review`; all COD/REV verdicts retained. Independent review `Confirmed` after two correction rounds ([review 3](reviews/issue-158-2026-11-29-review-3.md)).
- 2026-11-29: #158 part 2: METR v4 Appendices H.7–J read from the maintainer's full PDF (nothing affects uses); P-2025-02 proposed `Reviewed brief` / `Verified` / 2026-11-29 (same-PR). P-2026-04 re-reviewed against the 19 November edition from a maintainer text extract (month-12 estimates: PRs +35.7%, merge time +56.1% on 3.56 days); every use updated; stays `Needs re-review` (registry identity changed). Verdicts retained.
- 2026-11-30: #146 final verification (branch `issue-146-c1-final-verification`, from `main` `84d32ed`): the seventeen sources reset by PR #159 are proposed `Verified / 2026-11-30` after an end audit against current `main` and live version checks (none changed); [record](reviews/issue-146-2026-11-30-final-verification-implementation.md). Independent review pending.

- 2026-11-30: #158 Chen–Stratton final (branch `issue-158-chen-stratton-final`, from `main` `64f5096`): maintainer PDF (SHA256 `56cdeb6d…`) matches the #161 extract; plots read. Figure 7A merge time drifts upward before adoption (all pre-period coefficients negative; 2 of 7 intervals exclude zero); 7B backlog flat. Uses updated; verdicts and rows retained; REV-1 `Plausible — triangulated` proposal not advanced. P-2026-04 proposed `Reviewed brief` / `Verified` / 2026-11-30 (same-PR); [record](reviews/issue-158-2026-11-30-chen-stratton-final-implementation.md). Independent review pending.

## Next actions

- #146 next (2026-11-30): independent review of the final verification head (record `reviews/issue-146-2026-11-30-final-verification-review.md`); record-only commit; keep up to date with `main`; merge commit so the post-merge tree check applies.
- After this PR merges: post-merge tree check on `main` (V1), close #136 and #145 (maintainer), update the #143 body to the Edition 1 sequence.
- Then: W2 attribution PR, then #153.
- #153 next: repeat independent review of the Batch B correction-round-1 head (record `reviews/issue-153-2026-11-29-batch-b-rereview.md`; see [the Batch B record](reviews/issue-153-2026-11-29-batch-b-implementation.md)); then the record-only commit and PR.
- #158 next (2026-11-29): independent review of the part 2 head (branch `issue-158-flow-c-part-2`; [record](reviews/issue-158-2026-11-29-part-2-implementation.md)); record-only commit; merge commit for the P-2025-02 same-PR verification; then the 19 November Chen–Stratton PDF plots and a final verification PR for P-2026-04; maintainer decision on the conditional REV-1 proposal.
