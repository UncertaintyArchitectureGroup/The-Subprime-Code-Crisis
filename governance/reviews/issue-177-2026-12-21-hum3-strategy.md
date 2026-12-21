# Issue #177 HUM-3 — Flow E search strategy (frozen before screening)

Owner: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-4); live plan
[#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Strategy written 2026-12-21 by a Claude Fable 5.2 session, before any query of
this search was run. Planned primary searchers: the `evidence-scout` role
(claude-opus-5-5) and the `falsifier` role (claude-sonnet-5-5), as
`research/workflow.yaml` (stage `discover`) and `research/models.yaml` name
them. Independent Search Review: a separate session on a model that ran neither
search arm and did not write this strategy.

This file is a plan. It records no candidate, result or verdict.

## Question and purpose

Purpose: **gap filling and contradiction testing** for the three parts of the
[HUM-3 card](../../research/hypotheses/HUM-3/card.md) (comprehension asymmetry
at nodes and handoffs). The assessment of 2026-12-17 used only sources
registered by then: the premise has `Provisional support` at `Very low`
certainty for one handoff (code to review) in one firm; the mechanism and the
remedy are `Open`; five of the seven handoffs have no registered observation.

Which public empirical works measure, for software development:

- **Part 1, premise** — whether the volume of new content that one receiving
  person must take in per unit of time rises where AI assistance is used
  upstream, at any handoff (requirements, design, code review, test,
  operation) or at self-checking;
- **Part 2, mechanism** — how a person's checking of someone else's work
  responds to volume: active checking time per unit of content, depth,
  detection and later understanding as change size, review rate or reviewer
  load rise; and the card's four separating predictions (content against
  count; a steeper fall under AI-era volume with later loss; the effect at
  self-checking; a stronger effect where machine checking is thinner);
- **Part 3, remedy** — whether each of the five remedies (smaller batches;
  automated tests or checks before handoff; AI-written summaries or
  explanations; AI tools for the receiving role; verification returned to the
  author) changes intake time and later understanding or detection, with its
  displaced costs.

## Comparison fields

- Exact question and relevant IDs: HUM-3 parts 1 to 3; neighbours REV-1, HUM-1,
  HUM-2, TST-1, H0-B; rivals ALT-1 (full reading was never the baseline; spare
  capacity or a working substitute), ALT-2 (teams adapt within a period), ALT-3
  (task mix, scope or counting), ALT-5 (selection of adopters, concurrent
  changes), ALT-6b (remedy value). Important exclusions: benchmark scores of
  AI review or summarisation tools with no human outcome (recorded as
  `Context only` when found); reading-speed research outside software;
  comprehension of code by models, not people.
- Different predictions and the evidence that could tell them apart:
  - Part 1 predicts more content per receiver under measured AI use; ALT-3 and
    ALT-5 predict that mix, counting or who adopts explains it; a contrary
    result is stable or lower content per receiver (smaller or fewer admitted
    changes). Discriminating: content per receiving person and period, with a
    dated AI exposure and a comparator.
  - Part 2 predicts that detection and understanding fall as content per
    receiver rises against the checking time available, and that responses
    follow content, not count. ALT-1 predicts the same shallow checking in the
    baseline with no later loss, or volume absorbed within available time.
    ALT-2 predicts a rise that recedes. Discriminating: active checking time
    per unit of content and a later detection or understanding outcome, against
    change size or reviewer load, with exposure measured apart from the
    outcome.
  - Part 3 predicts a benefit only for representations that can be checked
    against the artifact, and that a prose summary moves verification onto the
    summary. A contrary result is a prose summary or an AI review aid that
    improves intake with no loss of detection or understanding, or a checkable
    remedy that gives no gain. Discriminating: a comparison of the remedy with
    the unchanged workflow on intake time and a later detection or
    understanding outcome.
- Queries seeking support for the strongest alternatives and against remedies:
  families 6 and 7 below, run by the falsifier as the disconfirmation arm
  (at least six logged queries for each of the three parts).
- Search scope and stopping point: below. Coverage gaps and pending work stay
  with #177 for the cross-cutting card, and with #146, #147, #148 and #149 for
  their handoff lines.

## Two tiers of evidence

The mechanism rests on how people check work in general, which was studied
before AI assistants. The search therefore has two tiers, kept apart in the
Candidate Register and in any later matrix:

- **Tier A, AI-era:** works published from 2022-01-01 to the search date that
  measure AI-assisted development. They can bear on all three parts.
- **Tier B, baseline mechanism:** works of any year on human code review and
  program comprehension without AI (review effectiveness against change size
  and review rate; reviewer workload; comprehension effort). They can bear
  only on the baseline of part 2 and on ALT-1: what the relation between size,
  rate and detection was before AI. A Tier B work is never evidence that AI
  use raised volume or caused a loss.

## Channels

General web index (standard and extended modes), reaching arXiv, ACM Digital
Library, IEEE Xplore, Springer (Empirical Software Engineering), Google Scholar
listings, and institutional research pages (Microsoft Research, Google
Research, Meta Research). Originals are opened where this environment allows;
a host the proxy refuses is not worked around, other copies are tried
(preprint server, author or university page, conference version), and a
candidate that cannot be opened stays `Hold` with a one-sentence request.
Existing repository records are checked first to avoid duplicates and to route
registered sources to Flow C if superseded: the registry
(`evidence/SOURCES.md`) and the Candidate Registers of #100, #111, #145, #147
and #153. Leads named in #177 (K46, taken in through #147, is not duplicated).

## Query families

Each family lists representative queries; the searcher may add variants and
logs every query run, with channel and date.

1. Volume per receiver under AI assistance (Tier A, part 1): "pull request
   size" AI assistant empirical; "review workload" OR "reviewer load" AI
   generated code; "lines per reviewer" Copilot OR agent; AI coding agents pull
   requests "review burden" maintainers study; "test cases" generated volume
   testers study; AI generated requirements volume review effort.
2. Review effectiveness against size and rate (Tier B, part 2): code review
   "defect detection" "change size"; "review rate" lines per hour inspection
   effectiveness; "modern code review" "patch size" defects found empirical;
   "reviewer workload" review quality study; code inspection rate "defects per"
   controlled experiment.
3. Comprehension effort and later understanding (Tiers A and B, part 2):
   "program comprehension" time empirical "lines of code"; reading
   "AI-generated code" comprehension experiment; "understanding" AI generated
   code developers delayed OR retention study; "cognitive load" code review
   eye tracking; "ownership" OR "understanding" code review knowledge transfer
   empirical.
4. Self-checking and machine checking (Tier A, predictions 3 and 4):
   developers "verify" OR "validation" AI generated code time study;
   "over-reliance" AI code suggestions acceptance without review experiment;
   AI code "passing tests" reviewer scrutiny; "static typing" OR "tests"
   review effort AI generated code.
5. Remedies (Tiers A and B, part 3): "small pull requests" review outcomes
   empirical; "stacked" OR "batch size" code review defect study; LLM "pull
   request description" OR "summary" reviewer experiment; "AI code review"
   tool field study outcomes; "automated code review" comments usefulness
   industrial; "pre-merge" automated checks reviewer effort study.
6. Contrary and null for parts 1 and 2 (disconfirmation arm): AI assistance
   "no increase" review time OR "review time decreased"; code review
   effectiveness "no relationship" size; AI generated code "easier to review"
   OR "faster to review"; AI pull requests "smaller"; "adapt" OR "learning
   curve" review AI-generated code longitudinal; AI assisted developers
   "comprehension" "no significant difference".
7. Contrary and null for part 3 (disconfirmation arm): AI "summary" code
   review "improved" detection; LLM explanations "improve comprehension"
   experiment; AI code review "reduced" defects field study; "small pull
   requests" "no effect" OR overhead; automated review comments "ignored" OR
   "no benefit"; "review by author" OR "self-review" effectiveness study.

Snowballing: the references of, and newer works citing, the three most
relevant candidates of each of families 1, 2 and 5.

## Inclusion

Public, dated, with an identifiable author or entity and an accessible abstract
and methods or full text; reports an empirical observation (experiment, field
or observational study, repository mining, structured survey with a stated
method) about people taking in or checking software work; relevant to at least
one part of HUM-3. Tier A: published 2022-01-01 or later and about AI-assisted
development. Tier B: any year, about human review or comprehension without AI.
English-language works. A source may be included because it is null, contrary
or about successful adaptation.

## Exclusion

Undated or unattributable pages; snippets without an accessible original;
product marketing with no method; benchmark-only evaluations of tools with no
human outcome (recorded as `Context only` when they bear on the question);
duplicates of an inspected original (recorded and pointed to the original);
works already registered (recorded with their Source ID, not taken in again).
An unfavourable, null, vendor-funded or preprint source is not excluded for
that reason; the concern is recorded.

## Stop rule and limits

Stop when all seven query families have been run in at least one channel, the
disconfirmation arm has at least six logged queries for each of the three
parts, and the snowballing above is done; or after 60 screened candidates,
whichever comes first. At most 20 candidates are Tier B: the baseline
literature is large, and this search samples its landmark and review studies,
not all of it. Screening depth is abstract plus methods and results where
accessible; full review belongs to Flow A.

Known blind spots: paywalled, non-English and unindexed works; hosts this
environment refuses; handoffs other than code review, where few studies are
expected (an empty result for a handoff is recorded as a gap, with the queries
run). No pilot or data collection (maintainer decision of 2026-11-30, #173).
Flow E assigns no verdict and changes no report claim, source status, matrix
or map. Any change to this strategy after the first query is recorded with its
reason and date.

## Change after the search, 2026-12-21 (recorded as the strategy requires)

- **Independent Search Review.** The header says the review runs on "a model
  that ran neither search arm and did not write this strategy". With the
  primary arm on claude-opus-5-5, the disconfirmation arm on claude-sonnet-5-5
  and the strategy by claude-fable-5-2, no model that `research/models.yaml`
  names for the reviewing role meets that sentence. Reason for the change: the
  sentence was written without checking it against the roles file. The review
  is instead split so that each arm is checked by a model that did not run it:
  a claude-sonnet-5-5 session reviews the primary arm, the merged Candidate
  Register and the discovery report; a claude-opus-5-5 session reviews the
  disconfirmation arm and the merging of the two arms. Both run in separate
  sessions that took no part in the search. This is a limit for the maintainer
  to weigh; it does not change any query, criterion or stop rule.
- **Routing rules set after screening.** The strategy defines no rule for
  `Accept for Flow A` against `Context only`. The primary arm applied the rule
  stated in its report; the discovery report adds a Tier B rule, written
  for the three Tier B works on which the arms differed (H32, H34, H36) and
  later applied to all 17 Tier B records (next bullet); the fourth conflict,
  H21 (Tier A), is held because it is candidate D10 of #111. Both were set after the first query. The arm caps
  (primary 42 screened, 14 Tier B; disconfirmation 18 screened, 6 Tier B)
  appear in the arm reports, not in this strategy, and the two arms did not
  use the extended search mode named under Channels (reason: every family
  returned arXiv-indexed results, per the query log); the correction round
  used it for four queries (Q66–Q69).
- **Tier B routing rule (added after the search, 2026-12-21).** A Tier B work
  is accepted for Flow A when it reports detection, understanding or checking
  depth against change size, review rate, reviewer load or position, or tests
  a remedy on such an outcome; a Tier B work that reports elapsed time only is
  context. Reason: the arms routed three Tier B works differently. Applied to
  all 17 Tier B records after Independent Search Review 1; changes: H36 (set
  at merging), H37 and H39 from `Accept for Flow A` to `Context only`.
- **Correction round (2026-12-21).** Independent Search Review 1 named omitted
  works and asked for more searching. An `evidence-scout` session
  (claude-opus-5-5) opened the six named works, ran 28 further queries
  (Q52–Q79: industrial wording, a second channel, extended mode for the
  non-review handoffs, remedies 2 and 5) and recorded 11 works (H43–H53).
  This takes the search past the cap of 60 screened candidates (71 screenings,
  58 works; 17 Tier B, within its cap of 20). Reason: the cap would otherwise
  have kept out works that the review found to be material.
- **After Independent Search Review 2 (2026-12-21).** Part B of the repeat
  review named one more omitted Tier A work (H54), which the author of the
  merged register opened and recorded: 72 screenings, 59 works, 17 Tier B.
  Part A of that review, after a first session returned `Review unavailable`,
  was run again in two claude-sonnet-5-5 sessions (A1: records, originals and
  reruns of families 1 to 5; A2: merged register, strategy changes and
  report); A1 named one more omitted Tier A work (H55), recorded the same
  way: 73 screenings, 60 works, 17 Tier B. No further query was run by the
  search arms.
- **Tier definition against family 5.** The tier definition limits Tier B to
  the part 2 baseline and ALT-1, while family 5 lists "Tiers A and B, part 3".
  The inconsistency was in the frozen text and is left as written; Tier B
  remedy works are recorded as pre-AI context for the remedies, and the
  maintainer decides which reading governs.
- No query family, inclusion or exclusion criterion, or stop rule was changed,
  other than the cap as stated above.
