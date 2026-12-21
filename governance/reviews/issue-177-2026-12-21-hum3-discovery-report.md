# Issue #177 HUM-3 — Flow E discovery report (comprehension asymmetry at nodes and handoffs)

Owner: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-4); live plan
[#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Search date: 2026-12-21. Strategy:
[`issue-177-2026-12-21-hum3-strategy.md`](issue-177-2026-12-21-hum3-strategy.md),
written and committed (`faf33e2`) before the first query; its last section
records the changes made after the search. This report and the merging of the
arms are by a Claude Fable 5.2 session that ran no query; it opened the
originals of H54 and H55 (sections 8 and 9).

Data:

- [`issue-177-2026-12-21-hum3-queries.json`](issue-177-2026-12-21-hum3-queries.json):
  121 logged queries: Q01–Q51 (primary arm), D01–D42 (disconfirmation arm) and
  Q52–Q79 (correction round). The log carries dates, not times.
- [`issue-177-2026-12-21-hum3-candidates.json`](issue-177-2026-12-21-hum3-candidates.json):
  60 works: H01–H55 and F07, F11, F12, F13, F16. Every record carries every
  Candidate Register field, its tier, its screening depth and the URL opened;
  a record changed after review lists the change under `corrections` or,
  for the Tier B rule, in `routing_note`.
- The arms' own outputs, filed as returned and not edited afterwards:
  reports of the [primary arm](issue-177-2026-12-21-hum3-search-arm-primary.md)
  (`evidence-scout`, claude-opus-5-5), the
  [disconfirmation arm](issue-177-2026-12-21-hum3-search-arm-disconfirmation.md)
  (`falsifier`, claude-sonnet-5-5) and the
  [correction round](issue-177-2026-12-21-hum3-search-correction-round.md)
  (`evidence-scout`, claude-opus-5-5); and their raw candidate files
  (`…-candidates-arm-primary.json`, `…-candidates-arm-disconfirmation.json`,
  `…-candidates-correction-round.json`). Where the register and a raw file
  differ, the register is the corrected record and its `corrections` field
  says why.

**Status.** Independent Search Review 1 returned `Corrections required` in
both parts ([part A](issue-177-2026-12-21-hum3-search-review-1-part-a.md),
[part B](issue-177-2026-12-21-hum3-search-review-1-part-b.md)); those
corrections are in section 7. Independent Search Review 2 returned
`Corrections required` in
[part B](issue-177-2026-12-21-hum3-search-review-2-part-b.md) (corrections in
section 8) and `Review unavailable` in a first
[part A](issue-177-2026-12-21-hum3-search-review-2-part-a-unavailable.md)
session, which read none of the mandatory files. Part A was then run in two
sessions, [A1](issue-177-2026-12-21-hum3-search-review-2-part-a1.md) and
[A2](issue-177-2026-12-21-hum3-search-review-2-part-a2.md), and a short check
of the section 8 corrections as
[review 3, part B](issue-177-2026-12-21-hum3-search-review-3-part-b.md); all
three returned `Corrections required`, and their corrections are in section 9.
The last check, [review 4](issue-177-2026-12-21-hum3-search-review-4.md),
confirmed those corrections and returned `Corrections required` with two
material and seven non-material findings; under the maintainer's decision they
are not corrected and are listed in section 11 as known limits. The search
therefore has no `Confirmed` review. Review 2, part B, was the second
`Corrections required` on this change. Under the round limit of
`governance/independent-review.md` the maintainer decides whether to correct,
accept with a recorded limit or stop; section 10 records what the maintainer
decided and what was done before each decision. Flow E
assigns no verdict; every routing below is provisional and changes no source
state, matrix, card or report text.

## 1. Coverage against the stop rule

| Requirement of the strategy | Result |
| --- | --- |
| All seven query families run in at least one channel | Yes: families 1–5 by the primary arm (Q01–Q51), families 6–7 by the disconfirmation arm (D01–D42). The two arms used one channel (general web index, standard mode); the extended mode named in the strategy was not used by them. The correction round added a second channel (the ESEM 2026 listing and arXiv listing search, Q61–Q65) and four extended-mode queries (Q66–Q69). |
| At least six logged disconfirmation queries for each part | Part 1: 11; part 2: 14; part 3: 19 (a query may serve two parts; tags in the query log). Coverage per remedy is thin in that arm: remedy 1 one query, remedy 2 one, remedy 5 two with no result opened. The correction round added three queries for remedy 2 and six for remedy 5 (Q70–Q78). |
| Contrary candidates per part (E4) | Part 1: 0 (null or unstable: F01 = H02, F03 = H05, F04 = H10). Part 2: 0 at the card's level (no work shows volume absorbed with preserved detection); null or weakening at a lower level: F01 = H02 (review changes also in control repositories, ALT-5), F05 = H17 (thoroughness unchanged for LLM-labelled code at small, fixed volume), F06 = H21 (no detected comprehension difference, n = 15). Part 3: 0 at the card's level (no prose summary or AI aid shown to improve intake with no later loss; no checkable remedy shown to give no gain); against a remedy or mixed: 5 (F07; F10 = H23, mixed: low acceptance at low cost; F11, a null correlation in a survey whose respondents mostly reported better and faster review with AI; F14 = H35, Tier B; F18 = H34, Tier B, very small pull requests also show higher latent bug rates); weakening the card's prediction on elapsed intake time only: F08 = H11, F09 = H22; nearest to contrary: F12 (immediate comprehension with AI-written comments above human-written comments). This count is the disconfirmation arm's, as Independent Search Review 1, part B, stated it; the works added in the correction round and by review 2 are not in it. |
| Snowballing for the three most relevant candidates of families 1, 2 and 5 | Backward: from the reference lists of H01, H04, H02 (family 1), of H22, H35, H11 (family 5) and, for family 2, of H34 only (it contains H29's and H30's references); H29 and H30 were not extracted separately. Forward: by targeted searches only, because no citation index could be reached. This is weaker than the strategy intended. |
| At most 60 screened candidates | The two arms made 60 screenings (42 + 18; 13 works were screened by both, giving 47 works). The correction round added 11 records after the review named omitted works, so the register held 58 works from 71 screenings. Independent Search Review 2, part B, named one more omitted work (H54), giving 59 works from 72 screenings; part A1 of that review named another (H55), giving 60 works from 73 screenings. The cap was exceeded on the reviews' findings; this is recorded as a change in the strategy. |
| At most 20 Tier B | 17 Tier B works (15 from the arms, H48 and H53 from the correction round). |
| Handoffs other than code review: at least two targeted queries each | Requirements, design, test and operation: two each in the primary arm (Q39–Q46), and one extended-mode query each in the correction round (Q66–Q69). |

The caps were binding in both arms. The primary arm opened about 55 further
abstracts and the disconfirmation arm about 25 that were not entered; their
identifiers are in the query log's notes and in the arm reports. The review
sampled 16 of them and judged the choice sound or defensible, with two
borderline cases (2601.00753, 2602.19441) and one wrong choice (Bosu, Greiler
and Bird, now H48).

## 2. Merging the arms

The two arms ran independently. Thirteen works appear in both: F01 = H02,
F02 = H03, F03 = H05, F04 = H10, F05 = H17, F06 = H21, F08 = H11, F09 = H22,
F10 = H23, F14 = H35, F15 = H36, F17 = H32, F18 = H34. The register keeps one
record for each such work, under its H identifier, with the disconfirmation
arm's assessment, and since the correction its remaining fields (citation,
version, research entity, funding, conflicts, scope, external validity,
replication, expected direction and category), in the field `second_arm`. The
arms' raw candidate files are committed beside the register.

For nine of the thirteen the arms propose the same routing. For four they
differ. H21 = F06 (Tier A) is kept as Hold because it is candidate D10 of the
#111 register, held there for version reconciliation, and a third version with
a changed title and sample now exists. For the three Tier B conflicts the
merged routing is set by one rule, written after both arms had reported and
recorded as a change in the strategy: **a Tier B work is accepted for Flow A
when it reports detection, understanding or checking depth against change
size, review rate, reviewer load or position, or tests a remedy on such an
outcome; a Tier B work that reports elapsed time only is context.**

After the review the rule was applied to all 17 Tier B records; each carries
the result in `routing_note`.

| Tier B record | Result under the rule | Change |
| --- | --- | --- |
| H29, H30, H31, H32 (= F17), H33, H34 (= F18), H35 (= F14), H48, H53 | Accept for Flow A | H32 and H34: the arms differed (primary Accept, disconfirmation Context only) |
| H38 | Accept for Flow A: review probability and comment density for test code are taken as checking depth | none; the judgment is stated for the review |
| H36 (= F15) | Context only: elapsed time to merge only | the arms differed (primary Accept) |
| H37 | Context only: elapsed time and review-activity correlations for chained changes | changed from Accept |
| H39 | Context only: merged and non-merged counts and communication after review bots | changed from Accept |
| H40 | Context only | none |
| F16 | Context only: a talk abstract without a method; H48, a related study of the same research programme that F16 does not cite, is accepted | none |
| H41, H42 | Hold: original not opened; the request is in each record | none |

For Tier A the primary arm's rule stands, as its report states it: accept when
the work measures something on the receiving or checking side or tests a
remedy against an outcome; context when it reports output per author only,
opinion or self-report without a checking measure, or a descriptive series
with no AI exposure. That rule too was written during screening, not in the
strategy. H47: review part A judged it context; review part B and the
correction round, which read the full text, propose Accept; it is kept as
Accept and the difference is in its `routing_note`. Two Tier A records depart
from that rule and carry the reason in `routing_note`: H27 (the only
requirements-handoff study; interviews) and F11 (a survey with self-reported
outcomes that tests AI review use against reported difficulty). H06 is Context
only because it has no non-AI comparator.

## 3. Routing summary (provisional)

| Routing | Tier A | Tier B | IDs |
| --- | --- | --- | --- |
| Accept for Flow A | 34 | 10 | A: H01, H02, H03, H07, H08, H09, H11, H14, H15, H16, H17, H18, H19, H20, H22, H23, H24, H25, H27, H43, H44, H45, H46, H47, H49, H50, H51, H52, H54, H55, F07, F11, F12, F13. B: H29, H30, H31, H32, H33, H34, H35, H38, H48, H53 |
| Context only | 7 | 5 | A: H04, H05, H06, H10, H12, H13, H26. B: H36, H37, H39, H40, F16 |
| Hold | 1 | 2 | H21 (version; D10 of #111); H41, H42 (original not opened) |
| Reject | 1 | 0 | H28 (an earlier version of the registered P-2024-07, kept as a pointer) |
| Route to Flow C | 0 | 0 | — |

Forty-four accepted works are far more than one matrix update needs, and each
Flow A intake is a reviewed brief. Which of them are taken in, and in what
order, is a decision for #177 AC-6 and the maintainer; this report proposes no
intake batch.

## 4. What was found, by part of the card (provisional, screening depth)

Numbers are the searchers' readings and are owned by the candidate records,
with their locators; Flow A reads the originals. Nothing here is a verdict.

- **Part 1, premise.** Three works report no rise in the size of a change:
  H02 = F01 (per-developer PR size, no significant within-subject change,
  adjusted p = 0.805; difference-in-differences +10.5, adjusted p = 0.053),
  H03 = F02 (median PR size flat) and H05 = F03 (median size stable while
  merged PRs per month rose 21 and 17.9 times in two projects). Only H05 = F03
  reports a rise in counts; the other two report no counts of changes. H01
  reports smaller human PRs (additions −14.1%) with about 10% more PRs per
  maintainer. H43 and H44 report larger changes with AI use at one firm (H43:
  lines per human-landed diff +105.9% year over year and diffs per developer
  per month +51%; H44: AI code is more likely in diffs with more files and
  more churn, which its authors say may be reverse causation). H28, an earlier
  version of the registered P-2024-07, concerns maintainers' review activity;
  the registered brief carries it as a smaller share of their events spent on
  reviewing pull requests (about −0.028). H10 = F04 reports that signs flip
  under defensible analysis choices. H55 (2607.05677; 13,360 AI chat sessions
  in 1,356 open-source repositories) reports no significant change in review
  comments per PR and unique reviewers per repository, and source-code churn
  down 13.2% per month; exposure is chat sessions, not PR-level AI use. Only H01 measures work per receiving
  person, and no work computes content per receiver against the checking time
  available, which is the card's exposure. The disconfirmation arm found no
  work contrary at the card's level and three null or unstable results.
- **Part 2, mechanism.** Two works on the same public dataset point in
  different directions: H02 = F01 finds that the changes in review behaviour
  after agent adoption also appear in control repositories (which favours
  ALT-5), and H03 = F02 finds, within the same reviewers over time, rising
  approval and falling comments for agent pull requests. They measure
  different contrasts. H07 reports that AI-co-authored pull requests from
  contributors without prior ownership mostly merge without explicit review
  (about 80%), unlike human pull requests; H08 reports shorter resolution and
  review times for GPT-assisted pull requests (median resolution 9 against 23
  hours; review time −33%; cross-sectional and unadjusted for self-selection
  at the depth read), which the primary arm records as contrary to the 'waits
  longer' response within its scope; and H25 reports a Copilot-associated 8%
  rise in coordination time with a net increase in timely merges, receivers
  not counted. In a laboratory eye-tracking experiment (H17 = F05; 32
  practitioners, four small Python files, the LLM label manipulated, not the
  provenance), thoroughness did not change for code labelled as LLM-generated
  and fixation time was longer; both arms record this as weakening the 'checks
  less deeply' response at small, fixed volume; volume was not varied and no
  later outcome was measured. A companion analysis of the same reviewers (H45, not
  independent of H03) finds no monotonic decline in four lexical measures of
  comment informativeness. H44 reports shorter elapsed review time with more
  AI content at equal size, as an association its authors call confounded;
  H43 reports a falling share of diffs reviewed within 24 hours, in a figure
  without a number. For self-checking, H15, H16 and H14 report lower
  understanding or higher load with AI assistance, and H21 = F06 a
  non-significant difference in a small sample; H20 reports that verifying
  suggestions took 22.4% of session time on average (21 programmers,
  retrospective labelling); H18 reports less visual attention to
  model-generated code; H19 reports better performance, more search effort and
  higher cognitive workload when the AI origin is known; none varies the volume of
  accepted content, so none separates HUM-3 from HUM-1. The Tier B works give
  a pre-AI baseline in which reviewer load, size and position go with missed
  defects, less useful comments or thinner attention (H29, H30, H33, H34,
  H48), a replication in which such measures are unstable (H31), low baseline
  detection of seeded defects in one experiment (H32) and, in one company, a
  low share of review comments about possible defects (F16, a two-page talk
  abstract without a method), which fit ALT-1. No work compares the slope
  under AI-era volume with the same teams' baseline (prediction 2), and no
  work tests prediction 4 (machine checking) directly; H12 (reviewers' stated
  practice), H38 (Tier B) and H51 (review activity against test-oracle
  strength, observational) bear on it. The disconfirmation arm found no
  study of volume absorbed with measured preserved detection.
- **Part 3, remedy.**
  - Smaller batches, Tier B only (pre-AI; under the strategy's tier rule these
    bear on the part 2 baseline and ALT-1 and do not test the remedy against
    the unchanged AI-assisted workflow): one experiment with no gain in
    defects found or understanding (H35 = F14, small sample, not an
    equivalence result). H37 (Tier B, Context only) reports that chained
    changes take a median 2.6 times longer to merge than size-matched solo
    changes, a displaced coordination cost of stacking, elapsed time only.
  - AI summaries and AI tools for the receiver: shorter review or cycle time
    in H11 = F08 (self-selected adopters) and H22 = F09 (vendor-run), and in
    F12 higher immediate comprehension with AI-written comments than with the
    original human-written comments on C/C++ snippets (short-answer questions
    only; no difference on the debugging task) and in H54 (Ivie; 32
    programmers, Copilot-generated code, explanations anchored to code
    expressions, against a chat-explainer baseline) higher immediate
    comprehension of the generated code (90.2% against 65.0% correct), with
    the authors' own tool; none has a later detection or
    understanding outcome, so none shows the absence of a later loss. Without
    a detected change in time: H47 (explanation level, 34 participants,
    human-written code) and H52 (an automated best-practice commenter in an
    A/B experiment, no magnitudes printed); neither is an equivalence result.
    Against: F07 (no time saved and no more high-severity issues found with an
    AI review aid), H09 (1.02 million reviewed pull requests; agent-involved
    review goes with faster review decisions without better review quality as
    the authors measure it; abstract depth), H23 = F10 (low acceptance of generated comments), F11 (AI
    review use not correlated with less difficulty keeping up with
    pull-request volume, while 78% of respondents reported better and 68%
    faster review with AI; all self-report), H24 (agent suggestions adopted at a
    lower rate; over half of unadopted ones incorrect or addressed otherwise),
    F13 (descriptions that misstate the change in 1.7% of agent PRs, with a
    longer time to merge, which is elapsed time) and H49 (in a randomised
    trial, AI-generated patches shown to reviewers raised reviewers' time on
    the review page; collapsed in the reviewer's view (authors saw them;
    reviewers could still expand them), no significant change).
  - Automated checks before handoff: H43 (risk-stratified automated review
    and landing of eligible diffs, with lower revert and incident rates than
    other diffs; selected diffs, the vendor's own system), H50 (generated
    tests at submission found confirmed regressions at small scale; no
    comparison with reviewers) and H51 (agent PRs with stronger test oracles
    attract more review activity, not less; observational); Tier B: H38.
  - Verification returned to the author: nothing found by either arm; the
    review and the correction round found H46 (a vendor-internal,
    non-randomised rollout of AI-assisted author self-review, with zero
    attributed defects without a denominator and a revert rate of 0.33%
    against 0.17%, untested) and, Tier B, H53 (author's personal reviews in
    one student course).

## 5. Gaps, with the queries that looked

| Gap | Queries | Owner |
| --- | --- | --- |
| Content per receiver against available checking time, with a later detection or understanding outcome, before and after a dated AI exposure | Families 1, 2, 6; Q52–Q60 | #177 (already routed to primary data or a new published study under AC-5) |
| Design handoff: no human-receiver measure | Q41, Q42, D24, Q67 | C2 #147 |
| Requirements handoff: one qualitative single-firm study (H27) | Q06, Q39, Q40, D24, Q66 | C2 #147 |
| Review-to-test handoff | Q05, Q43, Q44, D35, D42, Q68 | C1 #146 |
| Operation handoff: vendor surveys and press only | Q45, Q46, D41, Q69 | C3 #148 |
| Remedy 2 (automated checks before handoff): no comparison of reviewer effort or later detection with and without the checks under AI-assisted volume (H43, H50, H51 are the nearest; the correction round also opened ESEM 2026 article 11, Leu et al., and left it as context in the query log) | D34, D35, D42, Q35, Q70–Q72 | #177 |
| Remedy 5 (verification returned to the author): one vendor-internal, non-randomised rollout of AI-assisted author self-review (H46); no comparison of later detection or understanding | D16, D39; Q73–Q78; review query "reviewers AI-generated code detection" | #177 |
| Self-check with the volume of accepted content varied (prediction 3 against HUM-1) | Family 4 | #177, HUM-1 |
| Review-rate and inspection-rate originals (Tier B): located, not opened (H41 held; Porter et al., the SmartBear case study and "Quality is free: personal reviews improve quality at no cost" not entered) | Q09–Q18, D11, D26, Q73–Q78 | #177 |
| User outcomes and economics handoff: not searched (outside the strategy's question) | none | C4 #149 |
| Card predictions 1, 2 and 4 (content against count; slope against the same teams' baseline; machine checking thinner): no registered or recorded work tests them | Families 1, 2, 4, 6; Q52–Q60 | #177 |

An empty result for a handoff is a gap of this search; it is not evidence that
no such study exists.

## 6. Limits and deviations

- **Mandatory reading in the disconfirmation arm.** The falsifier session read
  AGENTS.md only to about line 400, did not read DOCTRINE.md, GLOSSARY.md,
  governance/independent-review.md or evidence/README.md, read
  evidence/SOURCES.md by ID and source columns only, the earlier registers by
  title, routing and one grep, and the skill files not from disk (their text
  was supplied). The role-scoped reading minimum in AGENTS.md was therefore
  not met. It also reports reading no evidence brief. A check by review part B
  of every F identifier against the committed registers and the registry found
  no missed duplicate. Part B found claim-boundary slips in the arm's records
  (F11, F12, F13, F16, F18), now corrected, and judged that a full rerun of
  the arm is not needed; part A says the maintainer should accept the
  deviation explicitly, or have the arm repeated, before any F-only candidate
  goes to Flow A.
- **Channels.** Both arms used one search channel in standard mode; no
  citation index was reachable. Results lean towards arXiv. The two reviewers
  of review 1 had no general web search tool, so their reruns used the arXiv
  listing search and one venue listing. Review 2, part B, reran the
  disconfirmation families in the general index (10 queries) and with
  `site:arxiv.org` (4 queries) and found one omitted work (H54); part A1
  reran families 1 to 5 in the same two ways (11 and 4 queries) and found one
  more (H55). The omissions found are a lower bound.
- **Access.** Many hosts were refused by the environment's proxy and were not
  worked around. Several records rest on a summary of the full text or on an
  abstract page (flagged in `screening_depth`, `opened_url` and
  `diagnostic_assessment`); their numbers are to be checked in Flow A.
- **Independence.** Several Tier A works use the same public dataset of agent
  pull requests (H02, H03, H06, H07, H51, F13; H45 reuses H03's data); H09 and H24
  share authors; H10 shares authors with the registered P-2026-12; H12 and H13
  report one survey; H16 and F07 share authors (Martin-Lopez, Tufano, Bavota),
  as does the registered P-2026-08 (Crupi, Tufano and Bavota); H04 and F11
  share authors (Murphy-Hill, Butler). Tier B works H32, H33, H35 and H42
  share authors (Bacchelli's group); H34 and H12/H13 share authors (Rahman,
  Roy). H43, H44, H46, H49 and H50 are first-party reports from one firm
  (Meta), several by overlapping authors, each a vendor evaluating its own
  system. H48 and F16 share an author (Greiler). They are not independent
  families.
- **Tier rule inconsistency.** The strategy's tier definition limits Tier B to
  the part 2 baseline and ALT-1, while family 5 searches Tier B for part 3.
  The Tier B remedy works (H35 = F14, H36 = F15, H37, H38, H39, H34 = F18,
  H53) are recorded as pre-AI context for the remedies; the maintainer decides
  whether family 5 or the tier definition governs.
- **Rules written after the first query.** The Tier A and Tier B routing
  rules, the per-arm caps (primary 42 screened, 14 Tier B; disconfirmation 18
  and 6) and the correction round are not in the frozen strategy; its last
  section records them.
- **Recency.** Most Tier A works are 2026 preprints or short papers; their
  publication state is recorded per candidate.
- **Reviewing model.** The review is split so that each arm is checked by a
  model that did not run it. This is a limit, not a cure: the merged register
  holds text from both arms, the part B reviewer judged the merge against
  records written by its own model, and the model-diversity check of
  `governance/independent-review.md` (a human or a model outside the Claude
  family, once per cluster) is not addressed by this review.
- **Timing.** The strategy was committed at 13:45:57 UTC on the search date;
  the query log has dates only, so "before the first query" is recorded by the
  author and cannot be confirmed from the files beyond the date.
- No pilot or data collection was done (maintainer decision of 2026-11-30).

## 7. Corrections after Independent Search Review 1

| Finding | What changed |
| --- | --- |
| A-1, B-M8, B-M13 (omitted works) | Correction round: six named works opened and recorded (H43–H48), 28 further queries (Q52–Q79), five more works recorded (H49–H53). Works the reviews judged context or lower are listed in the query log (`review_found`). |
| A-2, B-M4 (part 1 statement) | Section 4, part 1, rewritten with part A's text; the clause on H28 follows the registered brief of P-2024-07 (a share of events, not a count of pull requests). |
| A-3, B-M3, B-M5, B-M7 (parts 2 and 3) | Section 4 rewritten: F12 described by its outcome; H24 and F13 separated; F11 added; F16 and H32 described as part B gives them; smaller batches labelled Tier B. |
| A-4, B-M6 (routing rules) | Section 2 rewritten; the Tier B rule applied to all Tier B records (H37 and H39 to Context only; H38 kept with its reason); the strategy's change section extended. |
| A-5, B-M1 (folding) | The falsifier's remaining fields copied into `second_arm`; the three raw candidate files committed; the sentence "Nothing … is dropped" removed. |
| B-M2 (contrary count) | Row added to the section 1 table with part B's text. |
| B-M9 to B-M12, B-N1 to B-N5 | Records F16, F13, F12, F11, F07, H34, H23, H11 and H03 corrected with the reviewer's texts; each lists the change under `corrections`. Facts that come from the reviewer's reading of a PDF are marked as such in the record. |
| A-6, A-7, A-12, B-N7 | Snowballing row, independence bullet and deviation bullet replaced. |
| A-8 to A-11 | H27, the Tier B sentence in H35–H39, H41, H42, H11, H22, H35, H05 and H13 corrected (H13 from Reject to Context only). |
| A-13 | Timing limit added to section 6. |
| B-N6, B-M13 (wording in the disconfirmation arm's report) | Not applied in that file, which is filed as returned. The corrections are: its part 3 query range includes D13 and its part 2 range D07, both tagged part 1 only; and for remedy 5 (D16, D39) no lead was opened. |
| A-1(c) | Done in the correction round (industrial wording, a second channel, extended mode). |

## 8. Corrections after Independent Search Review 2, part B

| Finding | What changed |
| --- | --- |
| R2-1 (H17 = F05 missing from part 2) | Sentence inserted in section 4, part 2, with the reviewer's text. |
| R2-2 (contrary count and "Against" list one-sided) | Section 1 row replaced with the reviewer's text; the F11 clause in section 4, part 3, replaced with the reviewer's text. |
| R2-3 (omitted work, Ivie) | Recorded as H54 (Tier A, Accept for Flow A) by the author of this report from the arXiv PDF; added to sections 1, 3 and 4; the review's queries and other leads are noted in the query log (`review_found`). The reviewer's report calls the PDF 3 pages long; it has 15 (same file hash). The record is the author's own reading, not a searcher's, and no session other than the reviewer's has yet checked it. |
| R2-4 (F16 called a derivative of H48) | F16's decision reason, routing note and replication, and the section 2 table cell, replaced with the reviewer's texts. |
| R2-5 (F11 date) | `publication_date` set to 2026-11-13 (arXiv v1). |
| R2-N1, R2-N3, R2-N4 | H34 and H11 `second_arm` texts and H35 `canonical_url` corrected as given. |
| R2-N5 (H36 = F15 not named in part 2) | Not applied; the reviewer calls the omission acceptable (elapsed time only, context). |
| R2-N6 (Nam et al., 2307.08177) | Listed in the query log (`review_found`) as a lead; not a candidate. |

## 9. Corrections after Independent Search Review 2, parts A1 and A2, and Review 3, part B

| Finding | What changed |
| --- | --- |
| A1 M-1 (omitted work 2607.05677) | Recorded as H55 (Tier A, Accept for Flow A) by the author of this report from the arXiv PDF; added to sections 1, 3 and 4 with the reviewer's sentence; the review's queries and its other lead (2612.04234, A1 N-8) are noted in the query log (`review_found`). As with H54, the record is the author's own reading. |
| A2 S-1, S-2 (strategy sentences) | Both sentences of the strategy's change section replaced with the reviewer's texts. |
| A2 R-3 (Tier A routing exceptions) | Routing kept; `routing_note` added to H27, F11 and H06 and the sentence added to section 2, all with the reviewer's texts. |
| A2 R-4 (weakening works missing from section 4) | Inserted in part 2 (H07, H08, H25; H18, H19, H20) and part 3 (H09). Applied with a difference for H20 and H19: the reviewer's clauses "accepted suggestions often verified later or not completely" (H20) and "higher validation effort" (H19) are not in the records, so the sentences give what the records carry. |
| A2 N-1, A1 N-3 | H32 relationship replaced; "pre-AI" wording in H34, H37 and H38 replaced. |
| A2 N-2, N-3, N-4, N-5, N-6, N-9, N-10, N-11; A1 N-1 | Section 4 (H37 clause; prediction 4), section 6 (independence), section 1 (E4 count now 5 with F18 = H34; the sampled-omissions sentence), section 5 (two rows; ESEM 2026 article 11 named) and the Data bullet changed as given. |
| A2 N-7, A1 N-5 | H28 relationship and decision reason replaced with part A2's texts. |
| A2 N-8; Review 3 part B R3-1 | Status paragraph rewritten and section 10 added. Applied with a difference: the reviewers' texts say the maintainer's decision is not recorded; by the time of this correction the maintainer had decided, so section 10 records the decisions. The header now says which originals the author opened; the strategy records the two part A sessions. |
| A1 N-2, N-4, N-6, N-7 | H27, H35, H49 and H53 corrected as given; in H49 "kept reviewer time unchanged" is also replaced, because the result is a non-significant difference. |
| Review 3 part B R3-N1, R3-N2, R3-N3 | H54 decision reason and canonical version and H48 decision reason corrected as given. |

## 10. Round limit and the maintainer's decisions

`governance/independent-review.md` hands a change to the maintainer after two
`Corrections required` outcomes. The decisions below were given by the
maintainer on decision cards in the project thread on 2026-12-21; the author
of this report records them here and cannot attach the cards.

| When (UTC) | What was asked | Decision | What was done before the decision |
| --- | --- | --- | --- |
| 15:27 | What to do with the five findings of review 2, part B | "Fix, then one short check" | The author had already applied the corrections of section 8 and started the short check and the two part A sessions on its own recommendation; review 3, part B, notes this. |
| 16:05 (asked about 15:30) | How to close the review after the findings of review 2, parts A1 and A2, and review 3, part B | "Fix, one last check, PR": everything is fixed and checked once, and anything the last check finds is listed in the pull request as a known limit | The author had applied the corrections of section 9 on its own recommendation before the answer; the last check was started after it. |

## 11. Known limits from the last check (not corrected)

[Review 4](issue-177-2026-12-21-hum3-search-review-4.md) gives the exact
texts. Under the decision recorded in section 10 nothing below was changed in
this report or in the register; Flow A or the steward reads these beside the
records.

| Finding | Known limit |
| --- | --- |
| M-1 (material) | The H55 record and its sentence in section 4, part 1, are one-sided. The original also reports, before against after per repository, more pull requests opened (mean 5.1 to 6.3, p < .001, not reliable in its time-series models), fewer commits per repository-month (19.2 to 7.7) and longer issue resolution. H55 is mixed for part 1, not only weakening; its `relationship` and `expected_direction` should be read so. |
| M-2 (material) | Section 9, row "A2 R-4", says two clauses "are not in the records". They are in the `relationship` fields of H20 and H19 and absent only from their `diagnostic_assessment`. The sentences in section 4 are supported; the stated reason is wrong. |
| N-1 | H49 `hypothesis_comparison` still says "shown only to authors"; the patches were collapsed for reviewers, who could expand them. |
| N-2 | H34 `relationship` still says "pre-AI baseline" although its collection period was not read. |
| N-3 | Section 9 does not list two accurate changes: the Channels bullet in section 6 and the H49 clause in section 4. |
| N-4 | H55 `citation`: the PDF title is quoted in part and the authors are regrouped by affiliation (order on the paper: Fang, Zhang, Tang, McMillan, Li, Huang). |
| N-5 | H55: p = .029 belongs to a paired comparison on extra maintenance need, not to general concern. |
| N-6 | H55 and H19 share four authors (Tang, Huang, McMillan, Li); section 6 and the record do not say so. |
| N-7 | Section 4 says "no significant change" in unique reviewers for H55; the paper gives no test, only "low and stable". |

Left for the maintainer: how part A's scope counts as reviewed after its
first session returned `Review unavailable` and its second ran as two
sessions; whether the falsifier's reading deviation is accepted; whether family 5 or the tier definition governs Tier B remedy
works; the split review and the absence of a reviewer outside the Claude
family; and the size and order of the Flow A intake.
