+++
source_ids = ["P-2025-12"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-29"
independent_review = "Confirmed"
current_use = ["REFERENCES.md"]
+++

# He et al.: Cursor adoption, transient velocity and persistent complexity

## Current state — 2026-11-29, #153

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(R0 candidate C54 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145)).
Evidence review is **Reviewed brief**; integration audit is proposed as **Verified / 2026-11-29** in this
verification-proposal commit (implementation record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new commit
and the review is repeated. The work record keeps a non-`Confirmed` value until
the record-only commit (F-4). See the
[implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).

## Citation, version and access

Hao He, Courtney Miller, Shyam Agarwal, Christian Kästner and Bogdan Vasilescu.
*Speed at the Cost of Quality: How Cursor AI Increases Short-Term Velocity and
Long-Term Complexity in Open-Source Projects*.
[arXiv:2511.04427v3](https://arxiv.org/abs/2511.04427v3), 26 January 2026
(v1 6 November 2025; v2 13 November 2025). arXiv journal reference: MSR '26,
Rio de Janeiro, 13–14 April 2026; related DOI 10.1145/3793302.3793349.

**P-2025-12; primary empirical research.** Reviewed object: arXiv **v3**, the
current version (R0 read v2). The ACM version was not opened; equivalence is not
confirmed. What changed between versions is not stated on arXiv and was not
compared. Read on 2026-11-29 through WebFetch (abstract page and v3 PDF;
helper-model text conversion; quotes and table values confirmed by exact-string
prompts; direct download refused by the egress proxy). Replication package:
Zenodo 10.5281/zenodo.18368661 (not opened).

## Research question, design and population

RQ: how adoption of LLM agent assistants affects project-level development
velocity and software quality. Treated: **806** GitHub repositories that
committed Cursor configuration files (`.cursorrules`); controls: **1,380**
propensity-matched never-adopters; period January 2024 to August 2025.
Velocity: commits and lines added. Quality: SonarQube static-analysis warnings,
duplicate-line density and code complexity. Design: staggered
difference-in-differences (average effect on the treated and by month since
adoption), then panel GMM relating warnings and complexity to later velocity.
Estimates are intent-to-treat on observable adoption; usage intensity is unknown.

## Directly observed and model-estimated findings

- Abstract (verbatim): a "large, but transient increase in project-level
  development velocity" and "a substantial and persistent increase in static
  analysis warnings and code complexity"; "Our study identifies quality assurance
  as a major bottleneck for early Cursor adopters".
- Table 2 (average effect on the treated): lines added about **+28.6%**
  (significant); commits **+2.63%**, not significant; static-analysis warnings
  coefficient 0.2644, **+30.26% (±6.66%)**; code complexity coefficient 0.3481,
  **+41.64% (±7.62%)**; duplicate-line density +7.03%, not significant.
- By month (§4.1.1): significant velocity gains only in the first two months
  (commits +55.4% and +14.5%; lines added +281.3% and +48.4%).
- GMM (§4.2, Table 3): a 100% increase in complexity and in warnings is estimated
  to lower lines added by 64.5% and 50.3%; the authors state the velocity gain
  would be cancelled by about a 5× rise in warnings or 3× in complexity.

## Derived calculations

Recomputed by script: exp(0.3481) − 1 = **41.64%** and exp(0.2644) − 1 =
**30.26%**, matching Table 2. Control-to-treated ratio 1,380 / 806 = 1.71.

**Source-internal discrepancy:** §5.1.2 cites a 25.1% complexity increase
"(Table 2)" and §5.2 a 25% increase "(Table 3)", while Table 2 and §4.1.2 give
41.6%. Not resolved here; this repository should use the Table 2 value with the
discrepancy disclosed.

## Source-author interpretation

Cursor brings a short burst of velocity in OSS projects, followed by accumulated
warnings and complexity that the authors estimate slow later velocity; quality
assurance is a bottleneck that should be addressed alongside adoption.

## Repository interpretation

An observational quasi-experimental estimate in OSS: activity rises briefly,
static-quality proxies rise persistently, and a model-based estimate links those
proxies to later activity loss. The persistence finding is the strongest part;
the causal path from complexity to slowdown rests on GMM assumptions. Static
metrics are proxies for maintainability, not measured defects, review labour,
understanding or cost.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| H0-A | Supports (bounded) | Short-run activity gains without matching persistent velocity, in OSS with one tool. |
| COD-1 | Supports | Large transient activity gain alongside persistent quality-proxy increases; correct useful change not measured. |
| DEBT-1 | Supports (proxy) | Persistent warnings and complexity, and a model estimate that they lower later velocity: retained obligations with a future change cost, measured by proxies. |
| H0-D | Supports (proxy, model-dependent) | Downstream cost of a persistent mismatch, via GMM; no TCO, incidents or human outcomes. |
| ALT-2 | Weakens (within scope) | Quality proxies persist through the observed window rather than recovering; the window is short (≤ ~20 months). |
| ALT-3 | Cannot distinguish | Lines added may reflect scope or counting changes; commits show no overall effect. |
| ALT-5 | Context | Matched DiD reduces but does not remove selection; adoption is observed via config files; other AI tools may contaminate controls. |
| TST-1 / REV-1 | Context | "Quality assurance as a bottleneck" is an interpretation; testing and review were not measured. |

**Dependence.** Shyam Agarwal, Hao He and Bogdan Vasilescu also wrote
[P-2026-02](2026-agarwal-agent-adoption.md) (agent adoption, SonarQube-type
structure metrics, OSS repositories, MSR 2026). The two share authors, research
group, data family and measurement approach. A matrix must place them in **one
independence family**; they do not triangulate each other.

## What the source does not establish

Effects in proprietary or enterprise code; effects of other tools or later
models; defect or incident rates; review effort; that complexity causes slowdown
beyond the GMM assumptions; user value or cost.

## Limitations, conflicts and external validity

Observable-adoption selection, imperfect matching, unobserved confounders, model
and version heterogeneity, contamination from other assistants (§3.5). OSS only.
Funding (acknowledgements): NSF awards, research awards from Google and the
Digital Infrastructure Fund, and Google Cloud research credits; Google sells AI
coding tools (disclosed support, not alleged influence). All authors at Carnegie
Mellon University.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153. No report, README, map,
  protocol or attribution use.

## Repository integration audit

- Source ID and exact version: P-2025-12, arXiv v3 (2026-01-26), read 2026-11-29.
- Search on 2026-11-29: ID, "2511.04427", "Speed at the Cost", "Cursor", author
  names and the Table 2 percentages across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`. The only reader
  "Cursor" mentions concern METR's tooling (P-2025-01), not this paper.
- Trace and script: [implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).
- Protocol outcome: **No protocol change**.
- Integration status: proposed **Verified**, Last verified
  2026-11-29, pending the independent review below; not yet confirmed.

## Independent review

- Primary agent: #153 implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the
  verification-proposal head, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review record: to be added at
  `governance/reviews/issue-153-2026-11-29-independent-review.md`.
- Review date: — (pending).
