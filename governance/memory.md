# Dated repository handoff

## Snapshot

- 2026-12-12, `main` `3d298f1` (no commits since 2026-12-01): live master plan is [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143), successor to #84 (historical); its body was refreshed on 2026-12-12. Entries below are dated history; revalidate issue, PR and check facts before use.
- Active issue: C2 [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147) (#89 INT, #90 REQ, #91 DES). Flow E search merged in PR #174; Flow A intake of the 26 accepted candidates has not started (no branch or PR).
- Sources: 64 registered, 58 `Verified`. Not verified: P-2024-02 (DORA 2024, #157; `Brief in progress` / `Not started`); D-2025-05, D-2025-06, D-2026-04, S-2025-01 and M-1984-01 (each `Needs re-review` / `Needs re-verification`).
- C1 verdicts: COD-1 and REV-1's review-process component `Provisional support`, certainty `Very low`; COD-2, REV-1 mechanism, REV-2, TST-1, TST-2 `Open`. No `Plausible / triangulated` verdict in the register.

## Active owners

- #143 owns cross-issue order. #163 owns the research method (Phases 1–3 merged in PRs #167–#171; Phase 4 M3/M10 after C2; Phase 5 evaluation); #162 the verification pipeline document; #165 the per-node playbook; #88 the editorial umbrella.
- Clusters: C1 #146 (#92–#94; open AC-1 node inventories and AC-5 plan update), C2 #147 (active), C3 #148 (#95–#97, #49), C4 #149 (#98, #99).
- Open on 2026-12-12, not on `main`: draft PR #176 (narrowed C1 hypotheses, #146; two `Corrections required` reviews, corrections and a third review by a different model decided by the maintainer); [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177) (comprehension-asymmetry hypothesis, working ID HUM-3; position in #143 not assigned).
- Follow-ups: #157 DORA 2024 brief (PDF unreachable); #143 comment of 2026-11-29 on aligning `evidence/documentary/terminology-provenance.md` with W2.
- Paused: chapters 6–17 (#126–#132) until E2; site #74 / PR #75 until E1. Triage later: PRs #40–#42, #46 and #48–#51.

## Decisions

- 2026-11-28: research-first replan; #143 replaces #84; another Claude model in a clean session without author notes counts as independent reviewer (made canonical in V3, #152).
- 2026-11-29: V1–V6 merged (#152); claim wording W2 (contribution as decomposition) chosen and applied (#154).
- 2026-11-30: M1–M12 approved on #163. Edition 1 waits for the complete analysis of every SDLC node; order is method, C1–C4, system view, playbook (#165), then E1. M5 applied additively; retiring the six verdict labels awaits a decision.
- 2026-11-30: the work prepares an analysis and a report, not a pilot; #54 pilot design removed (#173) and #54 closed.
- 2026-12-01: C2 started ("Починай"); maintainer chose a third Independent Search Review and then merged #174 with round 3 unreviewed.
- 2026-12-16: E3 cap applied to Chen–Stratton (P-2026-04); its three C1 rows are now `Weak` in the register. The brief's *hypothesis bearings* still say `Moderate` (dated 2026-11-30). Its next Flow C must update them.

## Evidence

- 2026-12-20: C1 matrices rated again, blind, from the checklists (#208 AC-7; [rating record](reviews/issue-208-2026-12-20-c1-strength-rating.md), [record](reviews/issue-208-2026-12-20-c1-rerating-implementation.md)): 69 of 69 rows agree; eight rows change, no verdict changes; REV-2 (specified combination) is now `Not assessed`. Open: fit of P-2026-13 to REV-2 (tested AI review aids), kept `Moderate`; P-2026-14 kept `Weak` in COD-1 against a conditional `Moderate`; the briefs of P-2026-01, P-2026-08 and P-2026-12 still state the earlier matrix values (dated 2026-11-29), for their next Flow C.
- 2026-12-20: six company pages registered as documentary sources (#208; [record](reviews/issue-208-2026-12-20-company-pages-implementation.md)): D-2026-11 to D-2026-16 (Notion, KPMG Korea, Strateegia, Fincons, LogicStar, Google Cloud). Conflict-of-interest marks: up to Major for P-2025-16, P-2026-26, P-2025-12, P-2025-10, P-2026-20; down to Minor for P-2025-18, P-2026-29, P-2026-22. Open: Crowdbotics (P-2025-15) and Collov AI not opened; the COD rating table still has P-2025-10 at minor; AC-7 must use the new marks.
- 2026-12-17: strength checklists, batch 2 (#208 AC-5; [record](reviews/issue-208-2026-12-17-strength-checklists-batch-2-implementation.md)): 12 briefs cited by C1 and C2 matrices. Open: four originals not opened (nber.org, services.google.com, metr.org, github.blog); P-2026-01 now has two major concerns for its GitHub estimates, which AC-7 must weigh for COD-1; 32 briefs still lack a checklist.
- 2026-12-17: C2 checklists aligned with the unstated-items rule (#208 AC-6; [record](reviews/issue-208-2026-12-17-c2-checklists-alignment-implementation.md)): 20 briefs changed, 1 unchanged, 5 held back until company pages are registered (P-2025-15, P-2025-18, P-2026-18, P-2026-22, P-2026-29). Open: C2 rows resting on descriptive results of P-2026-23 and P-2026-30 are due for a strength check; #208 AC-7 (C1 re-rating) and AC-5.
- 2026-12-17: rubric clause made explicit (#208; [record](reviews/issue-208-2026-12-17-rule-2-clause-implementation.md)): "a design that would be `Strong` but with indirect fit" requires reported uncertainty; approved by the maintainer. Open: C1 matrices were rated before their briefs had checklists; the REV-2 tested-aids row for P-2026-13 (`Moderate`) was derived on 2026-12-12 with a p-value and odds ratio counted as reported uncertainty, before the 2026-12-17 precision rule; under that rule and the new sentence it would derive `Weak`, and it is due for a new blind rating; and P-2026-08 and P-2026-13 carry opposite strengths in the two REV-2 matrices.
- 2026-12-17: HUM-3 matrices proposed (#177 AC-3, AC-5; [record](reviews/issue-177-2026-12-17-hum3-matrices-implementation.md)): premise `Provisional support` at `Very low` (one firm, code to review, P-2026-12); mechanism and remedy `Open`. Strength was rated blind again after each of the 13 briefs rated had a source strength checklist (#208): 17 of 18 rows agree, all `Weak`; the one difference (P-2026-14 mechanism, `Moderate` against `Weak`) was resolved at `Weak` by independent review, and no verdict depends on it. AC-4 (bounded search) is next.
- 2026-12-17: three company product pages registered as documentary sources (#208; [record](reviews/issue-208-2026-12-17-vendor-pages-implementation.md)): D-2026-08 (Anthropic pricing), D-2026-09 (Tencent Cloud CodeBuddy), D-2026-10 (Red Hat automation coding assistant); each supports only that the company offers or sells a tool of a given kind on the read date; cited in the conflict-of-interest items of P-2026-05, P-2026-07, P-2026-16; final verification proposed in the same PR.
- 2026-12-17: strength rule for unstated items (#208; [record](reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md)): no funding or conflict statement is `Minor concern`, `Major` only with a visible vendor or sponsor link where the company sells tools of the kind studied (maintainer decisions). 16 briefs cited by the HUM-3 card and matrices on branch `issue-177-hum3-matrices` (not on `main`) gain the checklist; 40 `Verified` briefs (44 briefs in all) still lack one. The record lists facts the briefs do not record, for each brief's next review.
- 2026-12-16: C2 matrices proposed (#147; [record](reviews/issue-147-2026-12-16-c2-matrices-implementation.md)): REQ-1 `Provisional support` at `Very low` (one randomised task experiment, P-2026-19); INT-1, INT-2, REQ-2, DES-1, DES-2 `Open`. The P-2026-19 brief still says `Supports` for REQ-2 and the P-2024-07 brief still calls its E3 question open: update both at their next Flow C. The C1 verdict line in the snapshot above also predates the #181 re-derivation. The 26 intake sources are `Verified` (PR #202; 84 of 90). Open for the maintainer: unstated conflict-of-interest items in C2 briefs, E3 for P-2026-18 and P-2025-17, the model-diversity check, #147 AC-1.
- 2026-12-16: C2 intake complete (#147; PRs #178 to #201): 26 sources registered and briefed, final verification proposed in one PR ([record](reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)). The snapshot counts above predate the intake. C2 matrices follow under derived verdicts (#181).
- 2026-11-29: #136 closed (PR #150, independent review of PR #137 `Confirmed`, [record](reviews/issue-136-2026-11-28-independent-review.md)). R0 #145 closed (PRs #151, #154; 73 candidates). #153 closed (PRs #155, #156; 22 sources registered, 21 `Verified`; P-2024-02 remains under #157).
- 2026-11-29 to 2026-11-30: C1 matrices (PR #159), final verification of 17 sources (#164), METR horizon and Chen–Stratton Flow C (#158; PRs #160, #161, #166).
- 2026-11-30: #163 Phase 1 verification events and non-resetting register (#167), Phase 2a method texts (#168), Phase 2b direction and certainty with C1 summary of findings (#169), certainty floor (#170), C1 evidence gap map (#171).
- 2026-12-01: C2 Flow E (#174): 25 queries, 68 candidates, routing 26 Accept for Flow A, 1 Hold, 37 Context only, 4 Reject ([report](reviews/issue-147-2026-12-01-c2-discovery-report.md)).

## Next actions

- #147: Flow A intake of the 26 accepted candidates in reviewed batches; then C2 matrices, assessment lines, summary of findings and gap map in the new format; cluster Flow D, independent review, PR.
- #146: decide how AC-1 (node inventories with baseline) is closed, then record AC-5 on #143.
- After C2: #163 Phase 4 (M3, M10), then C3 #148 and C4 #149.
