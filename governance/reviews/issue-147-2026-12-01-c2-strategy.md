# Issue #147 C2 — Flow E search strategy (frozen before screening)

Owner: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(sub-issues #89 INT-1/2, #90 REQ-1/2, #91 DES-1/2); live plan
[#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Search date: 2026-12-01. Primary searcher: Claude agent session (Opus 5.5).
Independent Search Review: a separate Claude Fable 5.2 session that did not run
the search.

## Question and purpose

Purpose: **gap filling and contradiction testing** for the C2 hypothesis cards in
[`mechanism-hypotheses.md`](../../report/appendices/mechanism-hypotheses.md)
(Intent, Requirements, Design). The registered sources bear on these nodes only
indirectly: Agarwal et al. (P-2026-02), He et al. (P-2025-12) and GitClear
(P-2025-04) report structural or static-quality proxies; the #100 records
(D-2025-09, D-2025-10, D-2024-04 and others) document messaging and incentives.
No registered source measures selection quality, requirements correctness or
later change effort under AI assistance.

Which public empirical works, published from 2022-01-01 to the search date,
measure for AI-assisted software development:

- **INT-1** — whether cheaper implementation changes which initiatives are
  admitted, and whether need-to-admission fit or realized value per effort
  falls; **INT-2** — whether explicit problem/value hypotheses, decision owners or
  stop criteria change value or learning per effort under AI assistance;
- **REQ-1** — whether AI-assisted drafting of requirements, specifications,
  user stories or acceptance tests propagates unresolved or mistaken assumptions
  into implementation or tests, raising semantic rework; **REQ-2** — whether
  independently grounded examples, acceptance oracles or traceability reduce that
  propagation at acceptable effort;
- **DES-1** — whether faster AI-assisted implementation expands coupling,
  dependencies, duplication or architectural erosion faster than assessment and
  ownership adapt, raising later change or maintenance effort; **DES-2** —
  whether boundaries, simpler designs, ownership or architectural checks reduce
  that later burden without erasing useful gains.

## Comparison fields

- Exact question and relevant IDs: INT-1/2, REQ-1/2, DES-1/2; rivals ALT-1
  (adequate capability or substitution), ALT-2 (transitional adaptation), ALT-3
  (task mix, experimentation, measurement), ALT-4 (demand and adoption, for INT),
  ALT-5 (selection, heterogeneity), ALT-6a/6b (net value; remedy value).
  Important exclusions: AI inside products (not AI-assisted development);
  benchmark scores of requirements or design generation with no downstream or
  human outcome (recorded as context when found).
- Different predictions and the evidence that could tell them apart:
  - INT-1 predicts more admitted initiatives with poorer need fit or lower value
    per effort; ALT-3/ALT-4 predict more useful experiments or unmet demand with
    stable or better value per effort. Discriminating: admitted/stopped
    initiatives and realized outcomes per effort under a dated AI exposure.
  - REQ-1 predicts more semantic errors or rework traceable to mistaken
    assumptions after AI-assisted drafting; ALT-1 predicts clearer
    specifications and fewer downstream errors. Discriminating: independently
    identified assumption errors and downstream violations per comparable change.
  - DES-1 predicts faster growth in coupling, duplication or dependencies and
    higher later change effort; ALT-3 predicts purposeful added functionality;
    ALT-2 predicts convergence after adaptation. Discriminating: structural
    exposure measured independently of later effort, plus comparable later
    change or maintenance effort over a declared horizon.
- Queries seeking support for the strongest alternatives and against remedies:
  families 4 and 7 below search for improved specifications, stable or better
  maintainability and null architectural effects, and for remedies that add
  little.
- Search scope and stopping point: below. Coverage gaps and pending work stay
  with #147 and its sub-issues.

## Channels

General web index (standard and extended modes), reaching arXiv, ACM Digital
Library, IEEE Xplore, SSRN, NBER, Google Scholar listings and institutional
research sites (Microsoft Research, Google Research, GitHub, DORA, Thoughtworks,
GitClear, CodeScene, Sonar); originals inspected with WebFetch where accessible.
Existing repository records: #100, #111, #145 and #153 registers, to avoid
duplicates and to route registered sources to Flow C if superseded.

## Query families

1. Requirements and specifications: "large language model" requirements
   engineering empirical study; LLM user stories quality evaluation; LLM
   generated requirements ambiguity; "specification" LLM code generation
   misunderstanding; "acceptance tests" LLM generated; "requirements
   elicitation" ChatGPT study.
2. Design and architecture: AI generated code "architecture erosion"; LLM
   software architecture decisions empirical; "coupling" "AI-assisted" code
   maintainability; "code duplication" AI assistant study; "design decisions"
   LLM developers study; "maintainability" Copilot generated code study.
3. Later change and maintenance effort: "maintenance" AI generated code
   longitudinal; "technical debt" LLM generated code empirical; "code churn" AI
   assistant revisions; "change effort" AI-assisted.
4. Contrary and null: AI assisted code "no difference" maintainability;
   Copilot code "more maintainable"; LLM requirements "improved quality";
   controlled experiment maintainability AI generated code evolution.
5. Intent and selection: "product management" generative AI study; AI
   prototyping "experimentation" product decisions empirical; "build trap" AI
   coding; AI "more projects" "feature" prioritization study; vibe coding
   prototypes product discovery study.
6. Specification-first and remedy practices: "spec-driven development" AI
   evaluation; "test-driven" LLM code generation requirements study;
   "traceability" LLM requirements code evaluation; architectural "fitness
   functions" AI code.
7. Remedy value (ALT-6b): architecture review AI code "overhead"; requirements
   validation cost LLM; "design review" LLM assistance study.

## Inclusion

Public, dated, identifiable author or entity, accessible abstract and methods or
full text, published 2022-01-01 or later, addressing AI-assisted software
development and reporting an empirical observation (experiment, field or
observational study, repository mining, structured survey with stated method)
relevant to at least one of INT-1/2, REQ-1/2, DES-1/2. Practitioner commentary,
vendor posts without inspectable methods and benchmark-only papers are recorded
as `Context only` when they bear on the question.

## Exclusion

Undated or unattributable pages; snippets without an accessible original;
product marketing with no method; works only about AI inside products;
duplicates of an inspected original (the duplicate is recorded and pointed to
the original). Unfavorable relevance is not an exclusion reason.

## Stop rule and limits

Stop when all seven query families have been run in at least one channel and
each hypothesis pair has had at least two query families, or after 50
candidates, whichever comes first. Screening depth is abstract plus methods and
results where accessible; full review belongs to Flow A. Not exhaustive:
paywalled, non-English and unindexed works can be missed. Flow E assigns no
verdict and changes no report claim, source status or map.
