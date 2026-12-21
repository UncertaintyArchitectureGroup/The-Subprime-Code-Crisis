# Issue #177 HUM-3 — Flow E discovery report (comprehension asymmetry at nodes and handoffs)

Owner: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-4); live plan
[#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Search date: 2026-12-21. Strategy:
[`issue-177-2026-12-21-hum3-strategy.md`](issue-177-2026-12-21-hum3-strategy.md),
written and committed (`faf33e2`) before the first query. This report and the
merging of the two arms are by a Claude Fable 5.2 session that ran no query.

Data:

- [`issue-177-2026-12-21-hum3-queries.json`](issue-177-2026-12-21-hum3-queries.json):
  93 logged queries, Q01–Q51 (primary arm) and D01–D42 (disconfirmation arm).
- [`issue-177-2026-12-21-hum3-candidates.json`](issue-177-2026-12-21-hum3-candidates.json):
  47 works, H01–H42 and F07, F11, F12, F13, F16. Every record carries every
  Candidate Register field, its tier, its screening depth and the URL opened.
- The two arms' own reports, filed as returned:
  [primary arm](issue-177-2026-12-21-hum3-search-arm-primary.md)
  (`evidence-scout`, claude-opus-5-5) and
  [disconfirmation arm](issue-177-2026-12-21-hum3-search-arm-disconfirmation.md)
  (`falsifier`, claude-sonnet-5-5). They hold the per-family query tables, the
  per-handoff findings, the access attempts and each arm's limits, and are not
  repeated here.

**Status.** Primary screening is complete. The Independent Search Review has
not yet run. Flow E assigns no verdict; every routing below is provisional and
changes no source state, matrix, card or report text.

## 1. Coverage against the stop rule

| Requirement of the strategy | Result |
| --- | --- |
| All seven query families run in at least one channel | Yes: families 1–5 by the primary arm (Q01–Q51), families 6–7 by the disconfirmation arm (D01–D42). One channel only (general web index, standard mode). |
| At least six logged disconfirmation queries for each part | Part 1: 11; part 2: 14; part 3: 19 (a query may serve two parts; tags in the query log). |
| Snowballing for the three most relevant candidates of families 1, 2 and 5 | Backward: done from reference lists. Forward: by targeted searches only, because no citation index could be reached. This is weaker than the strategy intended. |
| At most 60 screened candidates | 60 screenings (42 + 18). Thirteen works were screened by both arms, so the register holds 47 works. |
| At most 20 Tier B | 19 screenings (14 + 5); 15 works after merging. |
| Handoffs other than code review: at least two targeted queries each (primary arm) | Requirements, design, test and operation: two each (Q39–Q46). |

The caps were binding in both arms. The primary arm opened about 55 further
abstracts and the disconfirmation arm about 25 that were not entered; their
identifiers are in the query log's notes and in the disconfirmation arm's
report so that the review can sample that choice.

## 2. Merging the two arms

The arms ran independently and each screened the work it met. Thirteen works
appear in both: F01 = H02, F02 = H03, F03 = H05, F04 = H10, F05 = H17,
F06 = H21, F08 = H11, F09 = H22, F10 = H23, F14 = H35, F15 = H36, F17 = H32,
F18 = H34. The register keeps one record for each such work, under its H
identifier, with the disconfirmation arm's whole assessment in the field
`second_arm`. Nothing from either arm's record is dropped.

For nine of the thirteen the arms propose the same routing. For four they
differ, and the merged routing is set by one rule, stated here so that the
review can test it: **a Tier B work is accepted for Flow A when it reports
detection, understanding or checking depth against change size, review rate,
reviewer load or position, or tests a remedy on such an outcome; a Tier B work
that reports elapsed time only is context.** Each of the four records keeps
both arms' proposals (`arm_proposed_routing`) and the reason (`routing_note`).

| Work | Primary arm | Disconfirmation arm | Merged | Reason |
| --- | --- | --- | --- | --- |
| H21 = F06 (Qiao et al., arXiv 2511.02922) | Hold | Context only | Hold | It is candidate D10 of the #111 register, held there for version reconciliation; a third version with a changed title and sample now exists. |
| H32 = F17 (explicit review strategies) | Accept | Context only | Accept | Both arms record detection by change size. |
| H34 = F18 (file position, 2026) | Accept | Context only | Accept | Both arms record a relation between size or position and review attention or risk. |
| H36 = F15 (do small changes merge faster) | Accept | Context only | Context only | Elapsed time to merge only. |

The rule was applied only to these four conflicts. Where the arms agree, or
only one arm screened a work, the arm's routing stands.

## 3. Routing summary (provisional)

| Routing | Tier A | Tier B | IDs |
| --- | --- | --- | --- |
| Accept for Flow A | 23 | 10 | A: H01, H02, H03, H07, H08, H09, H11, H14, H15, H16, H17, H18, H19, H20, H22, H23, H24, H25, H27, F07, F11, F12, F13. B: H29, H30, H31, H32, H33, H34, H35, H37, H38, H39 |
| Context only | 6 | 3 | A: H04, H05, H06, H10, H12, H26. B: H36, H40, F16 |
| Hold | 1 | 2 | H21 (version; D10 of #111); H41, H42 (original not opened; requests in the primary arm's report) |
| Reject | 2 | 0 | H13 (the same survey as H12); H28 (an earlier version of the registered P-2024-07, kept as a pointer) |
| Route to Flow C | 0 | 0 | — |

Thirty-three accepted works are more than one matrix update needs, and each
Flow A intake is a reviewed brief. Which of them are taken in, and in what
order, is a decision for #177 AC-6 and the maintainer; this report proposes no
intake batch.

## 4. What was found, by part of the card (provisional, screening depth)

Numbers are the arms' readings at screening depth and are owned by the
candidate records, with their locators; Flow A reads the originals.

- **Part 1, premise.** No work measures new content per receiving person
  against the checking time available, which is the card's exposure. The
  nearest is H01 (a natural experiment on an AI reviewer), which counts work
  per maintainer. Several works report that the size of a change did not rise
  where counts did (H02 = F01, H03 = F02, H05 = F03), which is the card's own
  stated weakener for a count-based reading; receivers are not counted in
  them. H10 = F04 reports that signs flip under defensible analysis choices.
  The disconfirmation arm found no work contrary at the card's level and three
  null or unstable results.
- **Part 2, mechanism.** Two works on the same public dataset point in
  different directions: H02 = F01 finds that the changes in review behaviour
  after agent adoption also appear in control repositories (which favours
  ALT-5), and H03 = F02 finds, within the same reviewers over time, rising
  approval and falling comments for agent pull requests. They measure
  different contrasts. For self-checking, H15, H16 and H14 report lower
  understanding or higher load with AI assistance, and H21 = F06 a
  non-significant difference in a small sample; none varies the volume of
  accepted content, so none separates HUM-3 from HUM-1. The Tier B works give
  a pre-AI baseline in which reviewer load, size and position go with missed
  defects or thinner attention (H29, H30, H33, H34), a replication in which
  such measures are unstable (H31), and low baseline detection (F16, H32),
  which fits ALT-1. No work compares the slope under AI-era volume with the
  same teams' baseline (prediction 2), and no work tests prediction 4 (machine
  checking). The disconfirmation arm found no study of volume absorbed with
  measured preserved detection.
- **Part 3, remedy.** Smaller batches: one experiment with no gain in defects
  found or understanding (H35 = F14, small sample, not an equivalence result)
  and a coordination cost for stacked changes (H37). AI summaries and AI tools
  for the receiver: shorter review or cycle time in H11 = F08, H22 = F09 and
  F12, none with a later detection or understanding outcome, so none shows the
  absence of a loss; against, F07 (no time saved and no more high-severity
  issues found with an AI review aid), H23 = F10 (low acceptance of generated
  comments), H24 and F13 (wrong agent descriptions). Automated checks before
  handoff: Tier B only (H38, H39). Verification returned to the author:
  nothing found by either arm.

## 5. Gaps, with the queries that looked

| Gap | Queries | Owner |
| --- | --- | --- |
| Content per receiver against available checking time, with a later detection or understanding outcome, before and after a dated AI exposure | Families 1, 2, 6 | #177 (already routed to primary data or a new published study under AC-5) |
| Design handoff: no human-receiver measure | Q41, Q42, D24 | C2 #147 |
| Requirements handoff: one qualitative single-firm study (H27) | Q06, Q39, Q40, D24 | C2 #147 |
| Review-to-test handoff | Q05, Q43, Q44, D35, D42 | C1 #146 |
| Operation handoff: vendor surveys and press only | Q45, Q46, D41 | C3 #148 |
| Remedy 2 (automated checks before handoff) with a reviewer-effort or detection outcome under AI | D34, D35, D42, Q35 | #177 |
| Remedy 5 (verification returned to the author) | D16, D39 | #177 |
| Self-check with the volume of accepted content varied (prediction 3 against HUM-1) | Family 4 | #177, HUM-1 |
| Review-rate and inspection-rate originals (Tier B): located, not opened (H41 held; Porter et al. and the SmartBear case study not entered) | Q09–Q18, D11, D26 | #177 |

An empty result for a handoff is a gap of this search in one channel and
standard mode; it is not evidence that no such study exists.

## 6. Limits and deviations

- **Mandatory reading in the disconfirmation arm.** The falsifier session
  reports that it read `AGENTS.md` only in part and did not read `DOCTRINE.md`,
  `GLOSSARY.md`, `governance/independent-review.md` or `evidence/README.md`,
  although its assignment listed them. Its searches followed the frozen
  strategy and the card, which it read in full. This is recorded as a
  deviation for the review and the maintainer.
- **One channel.** Both arms used one search channel in standard mode; no
  citation index was reachable. Results lean towards arXiv.
- **Access.** Many hosts were refused by the environment's proxy and were not
  worked around. Several records rest on a summary of the full text or on an
  abstract page (flagged in `screening_depth`, `opened_url` and
  `diagnostic_assessment`); their numbers are to be checked in Flow A.
- **Independence.** Several Tier A works use the same public dataset of agent
  pull requests (H02, H03, H06, H07); H09 and H24 share authors; H10 shares
  authors with the registered P-2026-12. They are not independent families.
- **Recency.** Most Tier A works are 2026 preprints or short papers; their
  publication state is recorded per candidate.
- **Reviewing model.** See the dated change at the end of the strategy: the
  review is split so that each arm is checked by a model that did not run it.
- No pilot or data collection was done (maintainer decision of 2026-11-30).
