# Issue #147 C2 Flow E — Independent Search Review 3

- Reviewer: Claude Fable 5.2 (claude-fable-5-2), separate clean session, independent of the primary search and of reviews 1 and 2; read-only for the repository. Author of the search: Claude Opus 5.5.
- Date: 2026-12-01. Flow E, Independent Search Review under `governance/evidence-discovery.md` section 14. Run at the maintainer's choice of 2026-12-01 after two `Corrections required` outcomes.
- Scope: the output after correction round 2 at head ddd44f4 (frozen strategy, Q01–Q25, K01–K67, discovery report sections 1–7), read against reviews 1 and 2, the INT/REQ/DES cards and the ALT table. Diff reviewed: `git diff 8e200ea ddd44f4`.
- Checks: counts and lists recomputed from the register (67 records; 25 Accept for Flow A, 2 Hold, 36 Context only, 4 Reject; IDs continuous; no duplicate canonical URL). Every record's routing and decision reason read against section 2; K03, K05, K06, K08, K10, K17, K18, K19, K24, K25, K28, K29, K39, K47, K50, K51, K52, K54, K56, K58, K60 and K61–K67 inspected in detail. Originals fetched: K08 (arXiv abstract and v2 HTML), K47 (abstract and PDF), K61 (PDF, first 100,000 of 102,006 characters), K62 (MIT IDE brief), K50 (abstract and PDF), K43, K54, K64 (abstracts), K29 (IBM landing page). Omission search: four targeted queries (INT general web; REQ arXiv-only; DES publisher and arXiv; DES general web), hits checked against `REFERENCES.md`, `evidence/SOURCES.md` and the #111 registers. Not checked: K63 (no URL), K67, the K62 working paper, arXiv "Comments" fields.
- Outcome: **Corrections required**

## Material findings

- N1. K08 does not meet clause (a), yet it is accepted. The v2 full text says the structural-metric result is before versus after within agent commits only ("No human commits are included"); the human figures are refactoring-type shares and motivations from earlier papers, not outcomes named in a C2 card. Under "Works without a comparator are Context only", and consistently with K03 and K05, K08 should be Context only (24 Accept, 37 Context only), and the section 3 sentence moves to the context list. M3 applied only in part: the diagnostic still says "v1 abstract". From v2: ACM Trans. Softw. Eng. Methodol. (DOI 10.1145/3859242); funding JSPS KAKENHI, JST programmes and NSERC.
- N2. Clause (c) is applied unevenly between K18 and K64. K18 is accepted under clause (c) as an agent-only comparison on real delivery artefacts (90 production bugs), with no human participants and no later-effort outcome. K64 (Eun, Chung, Park, Lee, Hong and Jung, arXiv 2611.01265 v1, 3 November 2026) runs the same agent with and without Boundary Contracts on 40 maintenance tasks from a real enterprise repository (strictly acceptable patches 9/40 to 18/40) and is Context only for "no human participants or later effort", which clause (c) does not require and K18 lacks too. Accept K64 or narrow clause (c) and re-route K18. Section 3's "K43 is the nearest" to DES-2 needs rewording. K64 was routed without inspection.
- N3. K29 Hold is not justified by the Hold rule. The page redirects to a readable URL: Lori Simonson and Nisha Kohli, originally published 6 June 2025 (record says 2024); headline "Iterative, outcome-driven teams see greater ROI on generative AI in their digital product initiatives"; sample and method only in the download. Inspect and route (probably Context only, vendor carve-out); correct the year. Hold drops to 1. Name it as vendor context in the INT-2 statement.
- N4. K50 venue label and date are wrong. The replication-package URL reads "ICSE2027-…"; no acceptance statement was visible; v1 is 17 November 2026, not 15 November. Use "ICSE 2027, to confirm". The full text reports no specification time or cost: say "not reported in the paper".
- N5. K65 and K66 duplicate #111 records without cross-reference and with placeholder titles: K65 is #111 D02/U005 (*Evolving with AI: A Longitudinal Analysis of Developer Logs*, 2601.10258); K66 is #111 D01/U003 (*The Impact of AI Coding Assistants on Software Engineering: A Longitudinal Study*, 2605.23135). K64 lists "Eun et al."; K63 has no canonical URL although section 3 cites it.

## Omitted candidates found

- O1. Ghimire and Damian, *Does the Agent's Map Match the Territory? Architectural Claims in AI Agent Context Files and Their Fit with the Code*, arXiv 2611.29916 v1, 24 November 2026: 3,602 context files in 3,346 projects; 184 dependency rules, 18% broken when written; agent-assisted commits broke rules 0.29% vs 0.16% for other commits, not significant on 14 breaks. Bears on DES-2 and DES-1. Register; Accept under clause (a), or Context only if the exploratory comparison is judged insufficient; state which.
- No further material omissions for INT or REQ in the four queries.
- Leads seen by title only: 2610.38244, 2607.06636, 2611.35585 (likely Context only or Reject).

## Non-material notes

- "Works without a comparator are Context only" contradicts clause (b); scope it to works meeting none of (a)–(c).
- K39 fits clause (c) only through its AI-interaction analysis; say so.
- K63–K66 are routed without inspection while Hold is reserved for uninspectable originals; inspect or state the basis.
- K61 verified; add the junior-developer result (−0.0065, 1% level), that the 8% applies to high-exposure innovators and is stronger for junior teams, the Erasmus Trustfonds funding, and that a later version is linked.
- K47 verified; the +10.2% completeness difference is not significant (p = 0.877).
- K62 matches the brief; K43 wording matches the abstract.
- K58 and K60 still carry surname-only authors, no titles and "Various." as entity.
- K59's decision reason says "by title" though the depth is full text.
- Section 4 could list P-2026-14 (Balepur et al.).
- The work record says `Review unavailable`; the recorded outcomes are `Corrections required`.
- M1, M2, M4, M5, M7 and the listed notes of review 2 are applied; M3 and M6 only in part (N1, N5).
- After the corrections, the INT-2, REQ-1 propagation-in-delivery and DES-2 later-effort gaps still stand.

The primary searcher's correction round 3 is recorded in section 8 of the discovery report.
