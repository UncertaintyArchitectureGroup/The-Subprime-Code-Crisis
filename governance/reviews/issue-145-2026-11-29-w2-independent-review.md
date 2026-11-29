# Issue #145 AC-4 — independent review of the W2 contribution wording

Date: 2026-11-29. Owning issue: [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-145-w2-attribution`, head `9e872bf`, base `origin/main` `8f476e5`.
Scope: the full change `git diff origin/main HEAD` (one commit, five files): `TERMINOLOGY_AND_ATTRIBUTION.md`,
`README.md`, `CHANGELOG.md`, the work record `governance/work-records/2026-11-29-issue-145-w2-attribution.toml`
and the generated `governance/repository-intelligence/agent-context.json`.

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of commit `9e872bf` ("Apply the maintainer-approved W2 contribution wording (#145)").
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change, the R0 search, its corrections or its reviews.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`. The four R0 search reviews were made by the same model ID in other contexts.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Inputs: the diff; the merged R0 record (discovery report, strategy, `queries.json`, both candidate registers, the fourth search review record); the review record `issue-144-2026-11-29-independent-review-5.md`, read for the record shape; the launching brief, which listed the items to check. Every finding below rests on the diff, the R0 files and commands run by the reviewer.
- **Flow reviewed:** Application of a maintainer decision from Flow E (#145, AC-4). No new search; no Flow A–D.
- **Materials independently checked:** the whole diff; `TERMINOLOGY_AND_ATTRIBUTION.md` at head in full; the README citation section; the discovery report in full (sections 1–8); the strategy's question and rival accounts; `queries.json` and both candidate registers, parsed by script; the fourth search review record (outcome, boundary, sections 1–6); the hypothesis register's node section; `AGENTS.md` Flow E rule (line 235); a search of `DOCTRINE.md`, `AGENTS.md`, `SCOPE.md`, `GLOSSARY.md`, `CITATION.cff`, the report and the evidence library for other contribution or priority statements.
- **Originals opened by the reviewer (exact version and location; unopened originals):** The maintainer decision comment was opened through the GitHub REST API (`issues/comments/7253014917`): account `oborskyivitalii`, created 2026-11-29T08:18:02Z. Issue #153 was opened the same way: "Phase 1: Flow A intake of the R0-accepted sources", open. No R0 source original (Planview, Thoughtworks, Faros AI, Bain, AWS, DORA) was opened; the brief sets the merged R0 record as the source of facts, and the change claims nothing beyond it.
- **Numbers recomputed (script or method; where not possible, why):** Recorded queries: 57 primary + 8 reviewer + 1 (round 1) + 3 (round 2) = 69, counted in `queries.json`. Candidates: 60 + 13 = 73, counted in the two registers. Search review records: four; the fourth says **Confirmed** (limited to round 3, relying on the first three for the rest). W2 quotation: compared by script with section 7 of the discovery report, identical character for character; it also matches the quotation in the maintainer comment. E4 ratings across all 73 records: no Yes; among the 18 post-cutoff and 4 undated records, none above No. Unit tests: 190 run, 190 pass. Tracked bytecode: 0.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** The new text was compared with the PR-1, PR-2 and PR-4 paragraphs of report section 5, the E1, E2, E4 and "All six" rows of section 3, section 4 and section 7 with its closing paragraph.
- **Outcome:** `Corrections required`
- **Discrepancies found:** Four; see "Corrections required". One is a statement of fact that the R0 record does not support. Three concern an unstated limit and two surfaces left inconsistent with W2.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** None new. The W2 decision is recorded. Correction 4 may need a maintainer choice between the two options given.
- **Review date:** 2026-11-29.

## What the outcome covers

`Corrections required` applies to the change at head `9e872bf`. Everything not listed under "Corrections required" was checked and found accurate. The outcome does not cover any later commit. A review of the corrections can be limited to the four items and to anything else the correcting commit changes.

## Checks run

All commands ran at head `9e872bf` with `PYTHONDONTWRITEBYTECODE=1`. The working tree was clean before the review and holds only this record after it.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` | Repository Gate passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh at `9e872bf`; stale once this record is added |

## New text against the R0 record

| Statement in the change | Verdict | Basis in the R0 record |
| --- | --- | --- |
| "run on 2026-11-28" | Accurate | Report header; every query entry is dated 2026-11-28. |
| "69 recorded queries, mostly in English" | Accurate | 57 + 8 + 1 + 3 in `queries.json`; W1 in section 7. One recorded query (IRQ04) is Russian. |
| "73 candidates" | Accurate | C01–C60 and R01–R13. |
| "four independent search reviews, the last Confirmed" | Accurate | Four records; the fourth is Confirmed. Its confirmation is limited to round 3 and relies on the earlier reviews for the rest; see observation 2. |
| "Its cutoff is 2026-01-05, the date of the January precursor article" | Accurate | Strategy: "before 2026-01-05 (date of the author's DOU precursor D-2026-05)". |
| "public statements, from at least 2023, that AI coding gains do not reach end-to-end delivery" | Accurate | Section 3, E1 and E1+E2 rows; R02 dated 2023-11-29 (Accept), R01 2023 (Hold). |
| "and that the constraint moves downstream to review, testing and release" | **Not supported** | See correction 1. |
| "They grow dense from mid-2025" | Accurate | Section 5, PR-4: "grows dense from mid-2025 (13 entities in all, 11 of them from July to December 2025)". |
| "include Planview, Thoughtworks, Faros AI, Bain, AWS and DORA" | Accurate | R01, R02, C05, C29 (and R03), C18, C04 (and C03); the same six names are in W1. |
| "located no earlier work that combines the framework's elements and states separately testable hypotheses for each delivery function with weakening observations" | Accurate as a statement about located works; one limit is unstated | Section 3, "E4: None located" and "All six: None located"; section 5, PR-1. See correction 2. |
| "These are search results, not empirical evidence for the thesis; the sources are cited from the R0 record until they complete Flow A" | Accurate | Report status paragraph; `AGENTS.md` Flow E rule; #153 is open. |
| W2 block quote | Verbatim | Identical to section 7 and to the maintainer comment. |
| "maintainer-approved wording (2026-11-29)" | Accurate | Comment `7253014917`, 2026-11-29. |
| "Do not describe the repository as the first to state the whole-system thesis or its mechanism" | Accurate | Section 7 closing paragraph. |

Overclaim check: the new text does not say "first", does not call the search results evidence, and states that "located no earlier work" carries the limits of the search. It follows the document's "earliest located" rule and the first Scope-boundary item, apart from correction 2. Underclaim check: none found; the text does not give away anything the record supports.

## README, contribution list, links

| Item | Verdict | Basis |
| --- | --- | --- |
| README sentence: contribution now names the decomposition and drops "risk mechanism" | Consistent with W2 | Section 7 closing paragraph. |
| README: "Earlier works also state the whole-system thesis and its mechanism" | Accurate | Section 3, E1 and E2 rows. |
| README link `TERMINOLOGY_AND_ATTRIBUTION.md#prior-statements-of-the-thesis-and-mechanism` | Resolves | The heading "## Prior statements of the thesis and mechanism" gives that anchor. |
| Links in the new section (issue #145, discovery report, hypothesis register) | Resolve | Files exist at the paths given; the validator passed. |
| Contribution list item 7 | Accurate | The register's node cards state a "-1" and a "-2" hypothesis for each of the eleven delivery functions, each with a "weakens" observation (checked on INT-1 and INT-2; structure stated at the head of the node section). |
| Contribution list intro: "not the whole-system thesis or its mechanism, which earlier works also state" | Consistent with W2 | But see correction 3 for the sentence that closes the list. |
| `DOCTRINE.md`, `AGENTS.md`, `SCOPE.md`, `GLOSSARY.md`, `CITATION.cff` | No conflict | None carries a contribution or priority statement that the change contradicts. The Flow E rule (`AGENTS.md` line 235) is respected: no report claim, protocol, source status, confidence class or map changed. |
| `evidence/documentary/terminology-provenance.md` line 196 | **Conflict** | See correction 4. |

## Work record and CHANGELOG

| Item | Verdict |
| --- | --- |
| `human_decision` (W2 chosen 2026-11-29 over W1 and W3, with the comment URL) | Accurate; the comment exists and says this. |
| `primary_flow` ("no new search") | Accurate; no search file changed. |
| `independent_review = "Corrections required"` | Matches this review's outcome. |
| `[changelog]` decision and reason | Accurate. |
| Non-applicable: source-registry | True. No registry file changed; #153 exists, is open and owns Flow A intake. |
| Non-applicable: evidence | True as worded ("No evidence brief changes"), but it hides correction 4. |
| Non-applicable: evidence-indexes, references, protocols, repository-architecture | True; none of those paths is in the diff. |
| CHANGELOG entry, first two bullets | Accurate summaries of the diff. The clause "no longer implies that the whole-system thesis or mechanism is new" is fully true only after correction 3. |
| CHANGELOG entry, third bullet ("No source, evidence brief, report claim, hypothesis verdict or protocol changed") | True. The diff touches five files; none is under `evidence/`, `report/` or `protocols/`. |
| `agent-context.json` | Three content digests, the source digest and two entries for the new work record; verified fresh. |

Nothing else changed.

## Corrections required

1. **`TERMINOLOGY_AND_ATTRIBUTION.md`, new section, second paragraph: "and that the constraint moves downstream to review, testing and release".** The R0 record does not support this for statements "from at least 2023". The list "review, testing and release" appears nowhere in the discovery report. The two 2023 records say something else: R01 (Kersten) has work "getting stuck upstream and downstream of development teams" and "we're not addressing the constraint", so the constraint is not only downstream; R02 (Böckeler) has "Creating bottlenecks by boosting individual parts" and "more maintenance and technical debt". Both registers rate E5 No for R01 and R02 with the locator "Review not addressed as a function in the text read." Replace the clause with wording the record carries, for example: "and that speeding up coding alone leaves the constraint elsewhere in the delivery system". Do not name review, testing or release for the 2023 statements.

2. **Same section: state what "earlier" covers.** The search covers works dated before 2026-01-05. Report section 4 records that the January precursor itself rates E4 No ("states no hypotheses and no weakening observations") and that the combination with explicit E4 "appears only in this repository's later 2026 work (#84 register from 2026-10-22)". Section 7 says W1 is accurate only together with that fact; the same fact bounds "We located no earlier work that does this". As written, the paragraph pairs the cutoff with "the date of the January precursor article" and a reader can take the decomposition to date from January 2026 and the search to reach up to it. Add one sentence after "It located no earlier work …", to this effect: "'Earlier' here means dated before the cutoff. The January article does not itself state hypotheses or weakening observations; the hypothesis register dates from 2026-10-22, and works published between the cutoff and that date were not searched for." (The 18 post-cutoff and 4 undated records that happen to be in the register all rate E4 No, but they were not gathered by a search of that period, so they do not close the gap.) The W2 block quote itself must not change.

3. **`TERMINOLOGY_AND_ATTRIBUTION.md`, sentence after the contribution list: "Those arguments, mechanisms, evidence integrations, maps, and protocols should be attributed to this repository and its contributors when reused."** The change did not touch this sentence. It now stands a few lines below "not the whole-system thesis or its mechanism, which earlier works also state", and it still asks readers to attribute "mechanisms" to this repository, which the README edit deliberately stopped doing. Reword it so that it asks for attribution of this repository's formulation and not of the thesis or mechanism as such, for example: "This repository's formulation of those arguments, its hypothesis decomposition, evidence integrations, maps, and protocols should be attributed to this repository and its contributors when reused; the general thesis and mechanism should not be attributed to it alone."

4. **`evidence/documentary/terminology-provenance.md`, line 196, still carries the superseded statement:** "The repository's attributable contribution is the evidence-governed delivery-system synthesis, its separation of empirical findings from system inference and warning scenarios, its mechanism of bottleneck migration and deferred verification cost, and its operational protocol set." This is the README sentence as it read before this change, including "its mechanism". `TERMINOLOGY_AND_ATTRIBUTION.md` points readers to this brief. Do one of the following: (a) bring that sentence in line with W2 in this PR, under whatever flow and verification-state rule a change to that brief requires; or (b) leave the brief unchanged, name the open issue that owns the update, and change the work record's `evidence` reason so that it says the brief still carries the earlier contribution statement and who owns it. "No evidence brief changes" alone does not disclose this.

After the corrections, the CHANGELOG entry and Repository Intelligence need to match the corrected text.

## Observations

These are not required corrections.

1. **Planview rests on a held record.** R01 is on Hold: the talk day is not established and the wording comes from a transcript. "From at least 2023" does not depend on it, because R02 (Thoughtworks, 2023-11-29) is dated and routed to Flow A. Naming Planview follows W1 and the report; Flow A (#153) may change what can be said about it.
2. **"The last Confirmed" is accurate and compact.** The fourth review confirms round 3 and relies on the first three reviews, all "Corrections required" and each followed by a correction round, for everything else. The linked report header still says "A further Independent Search Review is pending"; that is a property of the merged R0 report, not of this change.
3. **Quotations in the R0 record are WebFetch extracts** that await word-for-word checks in Flow A. The new section quotes none of them, so nothing here depends on that check, but correction 1 should use paraphrase and not new quotation marks.
4. **Decision comment.** The comment is posted from the maintainer's account and ends with a "Generated by Claude Code" footer. Its content matches the work record and the W2 text. This review cannot tell how the comment was composed; it treats the account's comment as the recorded decision.
5. **Contribution list items 1–3** still read as the thesis and the mechanism. With the new intro they can be read as "the inspectable body of work that" does these things, so no change is required once correction 3 is made. A later edit could move item 7 first, since W2 names it as the contribution.
6. **`CITATION.cff` message** says "research synthesis, risk model, diagrams, or protocols". It asks for citation on reuse and makes no priority statement; no change is needed.

## After this record

The work record already says `independent_review = "Corrections required"`. This reviewer did not change it. The corrections, the Repository Intelligence rebuild (this record makes it stale) and a review of the corrected head are steps for the primary agent and a further independent review.
