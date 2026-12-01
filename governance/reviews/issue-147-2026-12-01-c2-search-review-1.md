# Issue #147 C2 Flow E — Independent Search Review 1

- Reviewer: Claude Fable 5.2 (claude-fable-5-2), separate clean session, independent of the primary search; read-only for the repository. Author of the search: Claude Opus 5.5.
- Date: 2026-12-01. Flow E, Independent Search Review under `governance/evidence-discovery.md` section 14.
- Scope: the complete first-pass Flow E output (strategy, Q01–Q20, K01–K30, discovery report), read against the INT/REQ/DES cards and the ALT table, and against the #111 and #145 registers.
- Checks: reran Q02, Q07 and Q17 verbatim (general web); new queries in an arXiv-only channel (post-merge maintenance, architecture and coupling, requirements experiments) and a publisher-only channel (ACM, IEEE, Springer, ScienceDirect); general-web queries for remedy value, requirements propagation, market entry and survival, test-driven remedies and critique of K10. Verified originals for K01, K04, K10, K11, K17, K18, K19 and K22; K05 venue from a listing. Could not read: the Springer page for K01, one ScienceDirect page, one AAAI page, and the tail of K19.
- Outcome: **Corrections required**

## Material findings

1. K01 canonical version wrong: published in *Empirical Software Engineering* 31(6), article 161, DOI 10.1007/s10664-026-10889-1 (Lund portal; #111 D42 already named it). Publication date conflicts (D42: 9 June 2026; Lund portal: online 24 August 2026, November 2026 issue); Flow A to settle.
2. K01 and K03 duplicate #111 D42/U078 and D43/U079 (and #145 C53) with different routing, not cross-referenced. K01 fields wrong: funding (Vinnova, WASP, ELLIIT, SSF), entity (CodeScene and Lund University, Equal Experts, Continuous Delivery), conflicts (CodeHealth is CodeScene's metric; Equal Experts is an AI-delivery consultancy). Add the Bayesian small CodeHealth improvement for habitual AI users (favours ALT-1). Note K01 was screened at abstract depth.
3. K22 registered at a superseded version: arXiv v3 (8 September 2026), retitled *AI Coding Tools and Digital Entrepreneurship: The Role of Software Expertise*; reports lower entrant survival and financing gains among one-year survivors concentrated in software-experienced founders. Rewrite from v3.
4. Omitted peer-reviewed null against REQ-2: Hill, *Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects* (ESEM 2026).
5. DES gap statement inaccurate; omitted post-merge studies with human comparators (Larsen & Moghaddam 2606.13298; Rahman et al. 2601.16809 and 2611.21784; Xia & Miller 2607.09902; Sawada et al. 2605.06464 = #111 D44; also #111 D46 2607.21079). Reword the gap.
6. Omitted REQ candidates: Broccia et al. 2608.21298 (negative effect on requirements inspection); Hymel & Johnson 2501.19297 (favourable to ALT-1).
7. K11 and K17 routing inconsistent with K03, K05, K12 and K13: K11 is IEEE RE 2025 with measured comparisons (syntactic defects analysts 37%, GPT-4 10%, Llama 7%, GPT-3.5 54%; rejection 15.8% vs 20–29%); K17's open full text gives samples (62/65 helpful from 166 uses; 50 test cases, 60% usable; 16 respondents) and no comparator. State one rule and apply it. Correct K11 fields (UCD, Bari, Polytechnic of Bari; Fincons Group; TITANUX funding) and K17 fields (Critical TechWorks; two employed authors).
8. K21 bundles nine papers in one title-only Reject; split, screen individually (2606.25550 and 2608.12440 are empirical). K15, K26, K28 lack authors.
9. Report section 3 overstates: INT ("show that ... raised" → "are associated with", pre-trend caveat, incentive condition unobserved); DES (K05 cannot discriminate without a human baseline); REQ (K12/K13 bear on draft quality only).
10. Section 1 misstates coverage (family 7 credited to REQ); no contrary query for REQ, no remedy-value query for REQ-2 or INT-2, no INT-2 query; planned test-driven query not run; only standard mode used. Run and log the missing queries, at least one in a second channel.
11. Field errors: K19 (v4, 16 October 2026; author order Agarwal, Singhal, Macvean, Vasilescu, Breaux; NSF #2217572, CMU fellowship, Google gift; OpenSpec 78.4% of 266 repositories); K18 (ACM DOI 10.1145/3842652.3843195; LLM-judge ratings); K05 (MSR 2026 Mining Challenge).

## Omitted candidates found

O1 Hill (ESEM 2026) — Accept for Flow A. O2 Larsen & Moghaddam (2606.13298) — Accept. O3 Rahman, Begoug & Shihab (2601.16809 v2) — Accept. O4 Rahman et al. (2611.21784 v2) — Accept with O3. O5 Xia & Miller (2607.09902) — Accept. O6 Sawada et al. (2605.06464 v2; #111 D44) and Tsuchida et al. (2607.21079 v2; #111 D46) — cross-reference; route consistently. O7 Broccia et al. (2608.21298) — Accept. O8 Hymel & Johnson (2501.19297 v2) — Accept if K12/K13 stay accepted. O9 Heller & Asam (SSRN 4877505) — Accept or Hold. O10 Yeverechyahu et al. (2409.08379 v4) — Hold or Context.

Leads to screen: Patel et al. 2606.21804 (benchmark later-change outcome; Context under the rule); Hassani et al. 2508.20744; Salgado Neto et al. 2606.24060; Levy et al. 2604.15222; Marchesi (UChicago record 16975) and Bena, Bian & Giannetti (NBER f238865) as outside-software context; Böckeler, "TDD inside the agent loop" (Context); #111 D26 (2605.01160) cross-reference.

## Non-material notes

K04, K10 and K18 verified. K10: add sample details and mention it as rival-favourable context in DES. K12/K13 venues to settle at registration. K29: inspect or give the access reason. Inclusion-label convention inconsistent (K02). Counts, query-family mapping and the full-text list verified for the first pass. After the additions, the INT-2 and REQ-1 propagation gaps still stand. K27 not verified.

The primary searcher's correction round 1 is recorded in section 6 of the discovery report.
