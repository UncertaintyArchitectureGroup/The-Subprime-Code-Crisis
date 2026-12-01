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
(K01–K68; every record carries every Candidate Register field, its screening
depth and, where changed, a `corrections` note).

**Status.** Primary screening and correction rounds 1 to 3 are complete.
[Independent Search Review 1](issue-147-2026-12-01-c2-search-review-1.md)
returned `Corrections required` (11 findings),
[Independent Search Review 2](issue-147-2026-12-01-c2-search-review-2.md)
returned `Corrections required` (7 findings), and, at the maintainer's choice of
2026-12-01 to run a third review,
[Independent Search Review 3](issue-147-2026-12-01-c2-search-review-3.md)
returned `Corrections required` (5 findings, one omitted candidate). All are
applied here (sections 6 to 8); round 3 has not been reviewed again.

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
holds 68 records, above the cap of 50: the first pass stopped at 30 on family
coverage; correction rounds 1 to 3 split grouped records and added the
candidates the reviews required. The cap is not used to drop any of them.

## 2. Routing rule (corrected) and summary

Review 1 found the first-pass routing inconsistent (two candidates held for
missing numbers while others without comparators were accepted). The uniform
rule now applied: **Accept for Flow A** an empirical work with a stated sample
that (a) compares AI-assisted with unassisted or human work, or before
with after adoption against a comparison group, on an outcome named in a
C2 card; or (b) reports how the node function, its ownership or its costs
changed, from people doing it (interviews, observation or a survey with a stated
method), where tool-helpfulness or perception ratings alone are context; or (c)
compares AI-assisted work with and without a remedy named in a C2 card, using
human participants or real delivery artefacts. The strategy's carve-outs still
apply: vendor posts without inspectable methods, benchmark-only work and
exposures outside AI-assisted development are **Context only** even with a
comparator. Works that meet none of clauses (a) to (c) are Context only. **Reject** is used only
for technique or tool papers and AI-inside-products work; **Hold** only when the
original cannot be inspected. Direction of the result plays no part.

| Routing | Candidates |
| --- | --- |
| Accept for Flow A (26) | **INT:** K22 Cao & Bhatia (v3); K23 Kim, Kang & Song; K24 Li et al.; K25 Ulloa et al.; K48 Heller & Asam; K49 Yeverechyahu et al.; K61 Ye; K62 Hoffmann et al. **REQ:** K11 Pasquale et al. (IEEE RE 2025); K12 Krishna et al.; K13 Ronanki et al.; K18 Tufano et al.; K19 Agarwal, Singhal et al.; K39 Hill (ESEM 2026); K46 Broccia et al.; K47 Hymel & Johnson; K50 Onagh & Nayebi (ICSE 2027, to confirm); K53 Salgado Neto et al. **DES:** K01 Borg et al. (EMSE 2026); K40 Larsen & Moghaddam; K41 and K42 Rahman et al.; K43 Xia & Miller; K44 Sawada et al.; K64 Eun et al.; K68 Ghimire & Damian |
| Hold (1) | K67 Springer practitioner log study (page unreadable) |
| Context only (37) | K02, K03, K04, K05, K06, K07, K08, K09, K10, K14, K15, K16, K17, K20, K21, K27, K28, K29, K30, K31, K32, K34, K37, K38, K45, K51, K52, K54, K55, K56, K57, K58, K59, K60, K63, K65, K66 |
| Reject (4) | K26, K33, K35, K36 |

Cross-references to earlier registers: K01 is #111 D42/U078 (Hold) and #145 C53
(Context only); K03 is #111 D43/U079; K44 is #111 D44; K45 is #111 D46; K55 is
#111 D26; K65 is #111 D02/U005; K66 is #111 D01/U003. For use in C2, #147 owns onward routing; the #111 routings stand for
#111's own questions. No candidate is a newer version of a registered source, so
nothing routes to Flow C.

## 3. What the candidates can and cannot tell apart

Provisional, at screening depth. Final judgments belong to the C2 matrices
after Flow A.

**INT-1 / INT-2.** Cheaper AI coding is *associated with* more admissions in
two market settings and in open-source work: more first-time venture launches in categories more
exposed to AI coding (K22 v3), about 40% more Product Hunt entry year on year,
mostly solo and low-commitment, with a pre-trend caveat (K23), and 28–40% more
open-source contributions under Copilot (K49). K22 v3 also reports that entrants
are less likely to survive, which bears on value per admission in the INT-1
direction; lower survival is also what ALT-3 predicts for cheaper experiments,
so it does not separate the two without value or learning per effort. Financing
rises among one-year survivors and only for founders with software experience
(ALT-3, ALT-5). K48 reports faster first funding for software startups after
Copilot, a weak value proxy favourable to the rivals. On the composition of
admitted work the two studies measure different things: K49 classifies
contributions as incremental or substantive and finds the extra open-source work
tilts toward incremental contributions, while K62 measures time shares and entry
into new projects and languages and finds Copilot-eligible maintainers shifted
toward coding and exploration and away from project management. Both can hold at
once (more incremental work across more unfamiliar projects); whether they bear
on the same result is left open until a common outcome is established. Inside firms, K61 finds no change in the
probability or number of new firm-owned projects after Copilot, with projects led
by highly exposed developers valued about 8% higher by the stock market: this
runs against INT-1's admission prediction, within firm-owned open-source
repositories and on a market-reaction proxy. K24 reports the INT-1 tension qualitatively, alongside the rival
benefit of faster iteration; K25 reports that product managers keep
accountability for specifications. **INT-1's condition that selection rewards
activity rather than validated need is not observed in any candidate.** One
candidate observes within-firm project starts (K61: firm-owned open-source
repositories, no rise) with a market-value proxy; none observes admitted,
stopped and realized initiatives in a firm's product portfolio. A vendor report
(K63, context) gives the nearest within-firm admission signal without a method. **No candidate tests INT-2 in AI-assisted development**; the
closest analogue (K56) concerns general firm AI capability, and a vendor report
(K29, context) claims greater returns for iterative, outcome-driven teams without
an inspectable method. Gap: within-firm
admitted, stopped and realized initiatives under a dated AI exposure.

**REQ-1 / REQ-2.** On *draft quality*, several small studies rate AI-drafted
requirements comparable to or better than human drafts at far lower effort (K12,
K13, K47, K53), while K11 finds mixed results (fewer syntactic defects for two
models, higher semantic rejection for all three) and K12 found the human draft
generally best per requirement. These bear on draft quality only and do not test
ALT-1's prediction of fewer downstream errors; K47 is authored and sponsored by
one company, and its raters were the idea submitters. On the *ambiguity-discovery*
function, a crossover experiment with 34 novice inspectors found lower
smell-detection accuracy with LLM support (credible intervals overlap, per the
first reviewer) and a smaller learning gain, with no effect on classification or
duration (K46), in the REQ-1 direction. The one
controlled test of the propagation and remedy link with people (K50, 72
participants) found that explicit behavioral obligations cut hidden-test failures
by 47.2% and unsupported-assumption failures by 59.5%, and that without them
participants overestimated correctness by about 23 points. This is consistent
with REQ-2's direction and with unsupported assumptions filling under-specified
requirements, within lab tasks and at abstract depth: specification cost is not
reported in the paper, all conditions used an LLM, the specifications were
not AI-drafted, and after a requirement change more submissions regressed under
explicit specifications (each losing less behaviour). Against the remedy, a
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
extension (K44), while K43 finds overall maintenance similar but more
corrective maintenance and more dependency vulnerabilities for agentic code, with burden rising with a project's no-review rate
(K43). A specification-curve reanalysis shows these survival verdicts are
sensitive to measurement choices (K42). At the architectural level, smell counts
did not rise after agentic adoption against matched controls while code grew 13%
(K40). Agent-assisted commits broke stated dependency rules at 0.29% against
0.16% for other commits, on 14 breaks and not significant, and 18% of written
rules were already broken when written (K68, exploratory).
Context without a comparator: small structural-metric improvements within agent
refactorings (K08, ALT-1), persistence of AI-introduced static issues (K03),
rare dependency additions (K05), a vendor RCT favourable to ALT-1 (K10), and a
benchmark where agents extend agent-written code less successfully (K51).
Registered sources add structural proxies (P-2025-12, P-2026-02, P-2025-04).
**Outside K01's single task, later maintenance effort or cost is unmeasured**; post-merge modification,
survival and corrective-maintenance proxies with human comparators exist,
disagree and depend on measurement choices. **No candidate tests DES-2 with a
later-effort outcome.** The direct with/without test of a boundary remedy is an
agent-only pilot on 40 real maintenance tasks (K64: strictly acceptable patches
9/40 against 18/40), and K43 associates burden with a project's no-review rate.

## 4. Registered sources relevant to C2

Not Flow E candidates; listed so that the C2 matrix step considers them:
P-2026-02 (Agarwal et al.), P-2025-12 (He et al.), P-2025-04 and P-2025-05
(GitClear), P-2025-03 (Xu et al.) for DES; P-2026-01 (Demirer, Musolff and
Yang; marketplace releases against usage) for INT-1's value-per-admission
question; P-2025-10 (DORA 2025, user-centric
focus and AI capabilities model) for INT-2; the #100 records (D-2025-09,
D-2025-10, D-2024-04, P-2023-02, P-2026-06, D-2025-08, D-2022-01) and S-2025-06
(Bain) for the incentive condition of INT-1; P-2026-13 (Kaufman et al.) for the
REQ/TST oracle link; P-2026-14 (Balepur et al.; unaided extension task) for the
DES ownership and change-success row. Their states are as recorded in
[`evidence/SOURCES.md`](../../evidence/SOURCES.md).

## 5. Limits and pending work

- General web index plus an arXiv-restricted channel; the reviewer added
  publisher-only searches. Full texts were read by the primary searcher for K04,
  K06, K07, K10, K12, K16, K18–K20, K22 (v1), K23, K25, K32, K38, K39, K53, K56
  and K61 (K06, K19, K22, K56 and K61 only to 100,000 characters), and the MIT
  IDE brief for K62; K11, K17 and K47 full-text details come from the
  Independent Search Reviewers and are marked so; K63, K65 and K66 are routed
  on Review 2 and the #111 records without re-inspection; the K29 landing page and
  the K64 and K68 abstracts were inspected in round 3. All other
  records are at abstract or title depth, as recorded. The K01 publisher page
  returned an error in both sessions.
- English only; paywalled venues reached through open copies.
- Owners: Flow A intake of the 26 accepted candidates and the K67 hold stay with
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

## 7. Correction round 2 (Independent Search Review 2)

| # | Finding | Applied |
| --- | --- | --- |
| M1 | Rule lacked a remedy clause (K18, K39, K50) | Clause (c) added; cited in their decision reasons. |
| M2 | Clause (b) and carve-outs uneven (K06, K17, K10) | Clause (b) narrowed; carve-outs restated; the applying sentence noted in K06, K17 and K10. |
| M3 | K08 superseded version | Canonical v2 (28 October 2026); human-comparison scope clarified. |
| M4 | K47 entity, funding, conflicts | Crowdbotics authorship and sponsorship, sample and raters recorded; caveat added to section 3. |
| M5 | Section 3 wording (K50, K22 survival, K46, K43, DES gap) | Reworded as proposed. |
| M6 | Residue of finding 8 | Authors recorded for K15, K21, K26, K28, K31, K33–K37 and K59 from arXiv pages; K58 split into K58 and K60. |
| M7 | Omitted within-firm candidate | K61 (Ye) added, read in full; INT gap reworded. K62 (Hoffmann et al.) added from the MIT IDE brief. Leads K63–K67 recorded. |

Non-material notes applied: P-2026-01 added to section 4; K39, K40, K42 and K50
details; K39 provenance; "two market settings and open-source work"; K48 called
weak in section 3; a Reject/Context rule added and K28 moved to Context only.

## 8. Correction round 3 (Independent Search Review 3)

| # | Finding | Applied |
| --- | --- | --- |
| N1 | K08 accepted without a human comparator on a C2 outcome | Moved to Context only; v2 venue (TOSEM, DOI 10.1145/3859242) and funding recorded; section 3 sentence moved to context. |
| N2 | Clause (c) uneven between K18 and K64 | K64 accepted under clause (c), as K18; authors recorded; DES-2 sentence reworded. |
| N3 | K29 Hold not justified | Landing page inspected: Simonson and Kohli, 6 June 2025; Context only under the vendor carve-out; named in the INT-2 statement. |
| N4 | K50 venue label and date | "ICSE 2027, to confirm"; v1 17 November 2026; cost "not reported in the paper". |
| N5 | K65 and K66 duplicate #111 records; K63 and K64 fields | Titles and cross-references (#111 D02/U005, D01/U003) recorded; K63 URL and K64 authors added. |
| O1 | Omitted: Ghimire and Damian (2611.29916) | Added as K68, Accept for Flow A under clause (a), exploratory and imprecise. |

Non-material notes applied: the no-comparator sentence scoped to clauses (a)–(c);
K39 clause (c) scope; basis of the K63, K65 and K66 routings; K61 junior-developer
result, value-result scope and funding; K47 completeness not significant; K58 and
K60 entity and unresolved titles; K59 decision reason; P-2026-14 in section 4.
Leads 2610.38244, 2607.06636 and 2611.35585 were seen by the reviewer by title only
and are not registered. Counts after round 3: 68 records; 26 Accept for Flow A,
1 Hold, 37 Context only, 4 Reject.
