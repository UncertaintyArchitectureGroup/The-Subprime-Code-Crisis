# Issue #147 C2 — Flow E discovery report (Intent, Requirements, Design)

Owner: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(#89 INT-1/2, #90 REQ-1/2, #91 DES-1/2); live plan
[#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Search date: 2026-12-01. Primary searcher: Claude agent session (Opus 5.5).
Strategy: [`issue-147-2026-12-01-c2-strategy.md`](issue-147-2026-12-01-c2-strategy.md),
written before screening. Data:
[`issue-147-2026-12-01-c2-queries.json`](issue-147-2026-12-01-c2-queries.json)
(25 queries, Q01–Q25) and
[`issue-147-2026-12-01-c2-candidates.json`](issue-147-2026-12-01-c2-candidates.json)
(K01–K59; every record carries every Candidate Register field, its screening
depth and, where changed, a `corrections` note).

**Status.** Primary screening and correction round 1 are complete.
[Independent Search Review 1](issue-147-2026-12-01-c2-search-review-1.md)
returned `Corrections required` (11 findings); all are applied here (section 6).
A repeat Independent Search Review is pending. Nothing here is accepted
evidence. Flow E changes no report claim, source status, verdict or map; every
`Accept for Flow A` below is a proposal for registration and full review, not
permission to cite.

## 1. Coverage against the stop rule

All seven query families ran (family: queries): 1 requirements (Q01, Q06, Q15,
Q18); 2 design (Q02, Q03, Q08, Q16); 3 later maintenance (Q05, Q10); 4 contrary
and null (Q09, Q19, Q20, Q21); 5 intent and selection (Q04, Q11, Q14, Q17, Q23,
Q24); 6 specification-first and test-first remedies (Q07, Q12, Q22); 7 remedy
value (Q13 design, Q25 requirements). Each hypothesis pair now has rival or
remedy queries: INT (5, 4; INT-2 by Q23 and Q24), REQ (1, 4 by Q21, 6, 7 by Q25),
DES (2, 3, 4, 7 by Q13). Q21, Q22, Q24 and Q25 used a second channel
(arXiv-restricted). The Independent Search Reviewer also searched general-web,
arXiv-only and publisher-only channels and named candidates; those are marked
`reviewer` in their provenance and were inspected by the primary searcher.

**Deviations from the strategy.** Only standard search mode was used (extended
mode and named institutional sites were allowed but not used). The register now
holds 59 records, above the cap of 50: the first pass stopped at 30 on family
coverage; correction round 1 split one grouped record into nine and added the
candidates the review required. The cap is not used to drop any of them.

## 2. Routing rule (corrected) and summary

Review 1 found the first-pass routing inconsistent (two candidates held for
missing numbers while others without comparators were accepted). The uniform
rule now applied: **Accept for Flow A** an empirical work with a stated sample
that either (a) compares AI-assisted with unassisted or human work, or before
with after adoption against a comparison group, on an outcome named in a
C2 card, or (b) reports the node function directly from people doing it
(interviews, observation or a survey with a stated method). Works without a
comparator or with only model-on-benchmark outcomes are **Context only**;
**Hold** is used only when the original cannot be inspected. Direction of the
result plays no part.

| Routing | Candidates |
| --- | --- |
| Accept for Flow A (23) | **INT:** K22 Cao & Bhatia (v3); K23 Kim, Kang & Song; K24 Li et al.; K25 Ulloa et al.; K48 Heller & Asam; K49 Yeverechyahu et al. **REQ:** K11 Pasquale et al. (IEEE RE 2025); K12 Krishna et al.; K13 Ronanki et al.; K18 Tufano et al.; K19 Agarwal, Singhal et al.; K39 Hill (ESEM 2026); K46 Broccia et al.; K47 Hymel & Johnson; K50 Onagh & Nayebi (ICSE 2026); K53 Salgado Neto et al. **DES:** K01 Borg et al. (EMSE 2026); K08 Horikawa et al.; K40 Larsen & Moghaddam; K41 and K42 Rahman et al.; K43 Xia & Miller; K44 Sawada et al. |
| Hold (1) | K29 IBM IBV report (legacy host not fetched) |
| Context only (30) | K02, K03, K04, K05, K06, K07, K09, K10, K14, K15, K16, K17, K20, K21, K27, K30, K31, K32, K34, K37, K38, K45, K51, K52, K54, K55, K56, K57, K58, K59 |
| Reject (5) | K26, K28, K33, K35, K36 |

Cross-references to earlier registers: K01 is #111 D42/U078 (Hold) and #145 C53
(Context only); K03 is #111 D43/U079; K44 is #111 D44; K45 is #111 D46; K55 is
#111 D26. For use in C2, #147 owns onward routing; the #111 routings stand for
#111's own questions. No candidate is a newer version of a registered source, so
nothing routes to Flow C.

## 3. What the candidates can and cannot tell apart

Provisional, at screening depth. Final judgments belong to the C2 matrices
after Flow A.

**INT-1 / INT-2.** Cheaper AI coding is *associated with* more admissions in
three market settings: more first-time venture launches in categories more
exposed to AI coding (K22 v3), about 40% more Product Hunt entry year on year,
mostly solo and low-commitment, with a pre-trend caveat (K23), and 28–40% more
open-source contributions under Copilot (K49). K22 v3 also reports that entrants
are less likely to survive, which bears on value per admission in the INT-1
direction, while financing rises among one-year survivors and only for founders
with software experience (ALT-3, ALT-5). K48 reports faster first funding for
software startups after Copilot, a value proxy favourable to the rivals. K49
finds the extra work tilts toward incremental rather than substantive
contributions. K24 reports the INT-1 tension qualitatively, alongside the rival
benefit of faster iteration; K25 reports that product managers keep
accountability for specifications. **INT-1's condition that selection rewards
activity rather than validated need is not observed in any candidate**, and all
admission evidence is market entry or open-source work, not selection inside a
firm's portfolio. **No candidate tests INT-2 in AI-assisted development**; the
closest analogue (K56) concerns general firm AI capability. Gap: within-firm
admitted, stopped and realized initiatives under a dated AI exposure.

**REQ-1 / REQ-2.** On *draft quality*, several small studies rate AI-drafted
requirements comparable to or better than human drafts at far lower effort (K12,
K13, K47, K53), while K11 finds mixed results (fewer syntactic defects for two
models, higher semantic rejection for all three) and K12 found the human draft
generally best per requirement. These bear on draft quality only and do not test
ALT-1's prediction of fewer downstream errors. On the *ambiguity-discovery*
function, a crossover experiment found LLM support lowered novice inspectors'
defect detection and slowed learning (K46), in the REQ-1 direction. The one
controlled test of the propagation and remedy link with people (K50, 72
participants) found that explicit behavioral obligations cut hidden-test failures
by 47.2% and unsupported-assumption failures by 59.5%, and that without them
participants overestimated correctness by about 23 points: this supports REQ-2's
remedy and the REQ-1 mechanism within lab tasks. Against the remedy, a
peer-reviewed study of 88,052 PRs found no defect or rework reduction from
upfront specification artifacts after matching (K39), although its specification
measure is mostly issue or ticket references and its AI detection recall is low.
K18 finds an agent-written specification step improves bug detection (+9.8 pp at
five runs, 1.38x tokens), but that specification is not independent grounding;
K19 reports planning and review costs and spec decay as associations. Gap:
independently identified assumption errors and downstream semantic rework per
comparable change in delivery settings.

**DES-1 / DES-2.** The direct later-change test at task scale (K01, published in
EMSE) found no significant difference when other developers evolved
AI-co-developed code, with a small CodeHealth improvement reported for habitual
AI users (to verify); this weakens DES-1 within one task and a short horizon, and
nonsignificance is not equivalence. K01 was screened at abstract depth. In real
repositories with human comparators, post-merge proxies disagree: agent code is
not modified sooner (K41) and is maintained less often, mostly for feature
extension (K44), but needs more corrective maintenance and brings more
dependency vulnerabilities, with burden rising with a project's no-review rate
(K43). A specification-curve reanalysis shows these survival verdicts are
sensitive to measurement choices (K42). At the architectural level, smell counts
did not rise after agentic adoption against matched controls while code grew 13%
(K40). Agent refactorings slightly improve structural metrics (K08, ALT-1).
Context without a comparator: persistence of AI-introduced static issues (K03),
rare dependency additions (K05), a vendor RCT favourable to ALT-1 (K10), and a
benchmark where agents extend agent-written code less successfully (K51).
Registered sources add structural proxies (P-2025-12, P-2026-02, P-2025-04).
**Later maintenance effort or cost is unmeasured**; post-merge modification,
survival and corrective-maintenance proxies with human comparators exist,
disagree and depend on measurement choices. **No candidate tests DES-2 with a
later-effort outcome**; K43's review-rate association is the nearest.

## 4. Registered sources relevant to C2

Not Flow E candidates; listed so that the C2 matrix step considers them:
P-2026-02 (Agarwal et al.), P-2025-12 (He et al.), P-2025-04 and P-2025-05
(GitClear), P-2025-03 (Xu et al.) for DES; P-2025-10 (DORA 2025, user-centric
focus and AI capabilities model) for INT-2; the #100 records (D-2025-09,
D-2025-10, D-2024-04, P-2023-02, P-2026-06, D-2025-08, D-2022-01) and S-2025-06
(Bain) for the incentive condition of INT-1; P-2026-13 (Kaufman et al.) for the
REQ/TST oracle link. Their states are as recorded in
[`evidence/SOURCES.md`](../../evidence/SOURCES.md).

## 5. Limits and pending work

- General web index plus an arXiv-restricted channel; the reviewer added
  publisher-only searches. Full texts were read by the primary searcher for K04,
  K06, K07, K10, K12, K16, K18–K20, K22 (v1), K23, K25, K32, K38, K39, K53 and
  K56 (K06, K19, K22 and K56 only to 100,000 characters); K11 and K17 full-text
  details come from the Independent Search Reviewer and are marked so. All other
  records are at abstract or title depth, as recorded. The K01 publisher page
  returned an error in both sessions.
- English only; paywalled venues reached through open copies.
- Owners: Flow A intake of the 23 accepted candidates and the K29 hold stay with
  #147; the INT-2, REQ-1 propagation-in-delivery and DES-2 later-effort gaps stay
  with #89, #90 and #91 as open questions for the report.

## 6. Correction round 1 (Independent Search Review 1)

| # | Finding | Applied |
| --- | --- | --- |
| 1 | K01 canonical version | Set to the EMSE article; both publication dates recorded for Flow A. |
| 2 | K01/K03 duplicates and K01 fields | Cross-references added; entity, funding, conflicts and the habitual-user result added; C2 ownership of onward routing stated. |
| 3 | K22 superseded version | Canonical v3 with new title; diagnostic and section 3 rewritten from v3. |
| 4 | Omitted Hill (ESEM 2026) | Added as K39, Accept for Flow A. |
| 5 | DES gap inaccurate; omitted human-comparator studies | K40–K45 added (K45 context); gap reworded. |
| 6 | Omitted REQ candidates | K46, K47 added; REQ paragraph rewritten. |
| 7 | Inconsistent routing | Uniform rule in section 2; K11 accepted, K17, K03 and K05 to Context only. |
| 8 | Grouped K21 | Split into K21 and K31–K38, each screened at its own depth; two empirical ones read in full. |
| 9 | Three overstatements | INT, DES and REQ wording corrected as the review proposed. |
| 10 | Coverage misstated; rival and remedy queries missing | Mapping corrected; Q21–Q25 run (four arXiv-restricted); K50, K55, K56, K59 found; deviation recorded. |
| 11 | Field errors (K19, K18, K05) | Corrected. |

Leads named by the review were screened: K48–K58 record them, and K50 (found by
Q21, not by the review) is the one controlled human experiment on the REQ
propagation link.
