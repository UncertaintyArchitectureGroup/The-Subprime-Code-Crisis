# Issue #153 phase 1, Batch A — independent review of the verification-proposal head

Date: 2026-11-29. Owning issue: [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-153-phase1-flow-a`, head `8e48c5c7a58ad4f3308d99776390e6e70452264b`,
base `origin/main` `1aa652ec77f146437f72c77790d8a02897fbda4b` (the live `main` on GitHub at review time; the head is 0 commits behind).
Scope: the full change `git diff origin/main HEAD` (two commits, 20 files): nine Flow A
registrations and briefs, registry, index and bibliography rows, the F-3 clause in
`TERMINOLOGY_AND_ATTRIBUTION.md`, changelog, work record, handoff and the
[implementation record](issue-153-2026-11-29-implementation.md).

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of commits `41ba694` and `8e48c5c`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, the same one named in the author's commit trailer. The model differs from the author's.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Inputs disclosed: (1) the committed implementation record, read to learn the access routes, the listed judgment calls and the claims to test; (2) the two commit messages; (3) the launching brief, which listed the items to judge; (4) the #153 body and the maintainer's #143 decision comment, read on GitHub; (5) `issue-144-2026-11-29-independent-review-5.md`, read for the record shape. Every finding below rests on originals opened and commands run by the reviewer.
- **Flow reviewed:** Flow A — Add source, for S-2023-01, P-2024-02, P-2024-03, D-2025-11, P-2025-11, S-2025-06, P-2025-10, S-2025-07 and P-2025-12; and the F-3 attribution clause.
- **Materials independently checked:** `AGENTS.md`; the status model, evidence-review, integration-audit and independent-review playbooks; the review-record template; all nine briefs in full; the registry, index, bibliography, changelog, handoff and work-record diffs; `TERMINOLOGY_AND_ATTRIBUTION.md`, prior-statements section; the hypothesis register's card statements for every card ID the briefs name; a repository-wide search for each source; the cross-referenced briefs P-2026-02, P-2026-04 and P-2026-01.
- **Originals opened by the reviewer (exact version and location; unopened originals):** see [Originals opened](#originals-opened). Unopened: DORA 2024 report PDF; DORA 2025 report from p. 52 onward; the Faros full report; the ICSE-SEIP and ACM published versions of the two papers; both replication packages; the separate DORA AI Capabilities Model report; figures in every source (text conversion only).
- **Numbers recomputed (script or method; where not possible, why):** see [Numbers recomputed](#numbers-recomputed). All recomputed values match the briefs.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Yes, for each brief's card table and source hypothesis comparison, against the card statements in `report/appendices/mechanism-hypotheses.md`. Findings are in the per-source section and under [AC-2 mappings](#ac-2-mappings).
- **Outcome:** `Corrections required`
- **Discrepancies found:** One material misreading of a quoted source sentence (P-2025-10, p. 40); one card direction resting on pages not read (P-2025-10, ALT-1); metric labels not in the source (P-2025-11); one count (P-2024-03); and the F-3 sentence, which reads as a complete list while omitting P-2024-02. Listed under [Corrections required](#corrections-required).
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** (1) The implementation record itself asks the maintainer to confirm or decline the F-3 edit to an attribution surface; that confirmation is not recorded in the tree. (2) Judgment call 3 (P-2025-10 as `Reviewed brief` with the methodology chapter unread) is accepted here as bounded, but it is the maintainer's scope decision that makes it acceptable; see the per-source finding.
- **Review date:** 2026-11-29.

## What the outcome covers

`Corrections required` applies to head `8e48c5c` as a whole. Under the
[same-PR rule](../status-model.md#same-pr-final-verification), condition 2, the
proposed `Verified` / 2026-11-29 state on this head therefore does not stand for
any of the eight sources: the corrections need a new commit that is not
record-only, and the review is repeated on the new head. The repeat review can be
limited to the delta if the delta is limited to the corrections below.

Per source, at this head:

| Source | Evidence content | Would be confirmable unchanged |
| --- | --- | --- |
| D-2025-11 (GitHub) | No discrepancy | Yes |
| P-2025-12 (He et al.) | No material discrepancy; two observations | Yes |
| S-2023-01 (Böckeler) | No discrepancy in the brief; one observation | Brief yes; its `TERMINOLOGY_AND_ATTRIBUTION.md` use changes with correction 5 |
| S-2025-06 (Bain) | No discrepancy | Brief yes; same dependency on correction 5 |
| S-2025-07 (Patzak) | No discrepancy | Brief yes; same dependency on correction 5 |
| P-2024-03 (Cihan et al.) | One small count correction | After correction 4 |
| P-2025-11 (Faros) | Metric labels to correct | After correction 3 and correction 5 |
| P-2025-10 (DORA 2025) | One material misreading; one direction to rebase | After corrections 1, 2 and 5 |
| P-2024-02 (DORA 2024) | Not proposed for verification; `Brief in progress` / `Not started` / `—` is the correct state | Not applicable |

This is not a partial confirmation. No source is `Confirmed` by this record.

## Originals opened

Direct `curl` through the proxy reached only `cloud.google.com`; every other host
returned no connection. Those originals were read through WebFetch (page or PDF
converted to text, answered by a helper model that will not quote more than about
125 characters). For them, "confirmed" means an exact-string question against that
conversion, not a byte comparison. Straight versus curly apostrophes differ in
several quotes; wording does not.

| Source | Version and location opened | How | Result |
| --- | --- | --- | --- |
| S-2023-01 | thoughtworks.com page, displayed 29 November 2023 | WebFetch | Title, author, date, all three section headings and all seven quoted strings confirmed. 30% figure attributed to a 2023 GitHub survey, linked post dated 2023-06-13: confirmed. No original data: confirmed. |
| P-2024-02 | Announcement, `datePublished` 2024-10-22, authors Harvey and DeBellis | Raw HTML, reviewer script | All four quoted strings and 7.5%, 3.4%, 3.1%, 39%, "More than 75 percent", "More than one-third" found byte-level after whitespace normalization. Errata page (WebFetch): three versions, v.2024.3 latest, "last updated" 8 October 2024. Report PDF not opened. |
| P-2024-03 | arXiv abstract page and v2 PDF text | WebFetch | Authors, v1 24 Dec 2024, v2 28 Dec 2024, ICSE 2025 SEIP comment, no journal reference: confirmed. Three abstract strings, closure times overall and per project, 0.31 → 0.28, 3,937 tokens and $0.48, Beko sentence (§VI-B), ITEA4 GENIUS acknowledgement, GPT-4 Turbo (§I) versus GPT-4-32K (§III-A, §VI-C): confirmed. |
| D-2025-11 | github.blog page, displayed 14 July 2025 | WebFetch | Author and role, date, all eight strings, the four bullets, unstated interview basis, call to action, "informing how we're building": confirmed. |
| P-2025-11 | faros.ai report page, 23 July 2025, "analysis as of June 2025" | WebFetch, two passes | Method summary, all seven percentages and all six quoted strings confirmed. Subject and unit of four percentages differ from the brief's labels (correction 3). |
| S-2025-06 | bain.com English page, 23 September 2025 | WebFetch | Five authors in order, date, all six strings, Figure 1 note, Figure 2 "illustrative", the three unsourced claims, no basis for 10–15%: confirmed. |
| P-2025-10 | Report PDF stamped v. 2025.2, text to p. 51 (117,615 characters; the conversion ends in a chart after p. 51) | WebFetch, five passes at different offsets | Eleven strings confirmed with pages 3, 5, 13, 24, 35, 36, 40, 42. Fielding dates, "nearly 5,000", 89% credible intervals, factor analysis, seven profiles, outcome associations (p. 39), p. 31 versus p. 4 trust wording, p. 45: confirmed. The p. 40 sentence is about friction, not instability (correction 1). |
| P-2025-10 | Announcement, `datePublished` 2025-09-23; companion post, `datePublished` 2025-12-10, authors Harvey and Park | Raw HTML, reviewer script | All quoted strings and the seven capability names found byte-level. 10 December 2025 confirmed (the #153 body says 9 December). |
| S-2025-07 | aws.amazon.com page, displayed 29 Oct 2025, metadata modified 2025-11-05 | WebFetch | Author and role, both dates, all five strings, CTS-SW definition, 15.9% (2024, pipeline optimization, linked Amazon post), A/B over 2–3 release cycles, Kiro: confirmed. |
| P-2025-12 | arXiv abstract page and v3 PDF text | WebFetch | Authors, v1 6 Nov 2025, v2 13 Nov 2025, v3 26 Jan 2026, MSR '26 journal reference, DOI 10.1145/3793302.3793349: confirmed. Three abstract strings, 806 and 1,380, Table 2 coefficients and percentages, monthly effects, GMM 64.5% and 50.3%, "∼5x" and "∼3x", §5.1.2 "25.1%, Table 2", §5.2 "25% … (Table 3)", §4.1.2 41.6%, funders, CMU affiliation, §3.5 threats, Zenodo DOI: confirmed. |

## Numbers recomputed

Reviewer script (Python, run outside the repository in a scratch directory; inputs are the values read from the originals above).

| Quantity | Inputs | Recomputed | Brief |
| --- | --- | --- | --- |
| Cihan overall closure | 352 → 500 min | +42.05% | +42.0% |
| Cihan project 1 | 168 → 278 min | +65.48% | +65.5% |
| Cihan project 2 | 366 → 187 min | −48.91% | −48.9% |
| Cihan project 3 | 1,222 → 1,851 min | +51.47% | +51.5% |
| Cihan human comments per PR | 0.31 → 0.28 | −9.68% | −9.7% |
| Cihan post-adoption share | 1,568 / 4,335 | 36.17% | 36.2% |
| He complexity | exp(0.3481) − 1 | 41.64% | 41.64% |
| He warnings | exp(0.2644) − 1 | 30.26% | 30.26% |
| He lines added, commits, duplicates | exp(0.2514), exp(0.0260), exp(0.0679) | 28.58%, 2.63%, 7.03% | +28.6%, +2.63%, +7.03% |
| He control ratio | 1,380 / 806 | 1.71 | 1.71 |

Additional check: the "±" values in He's Table 2 equal exp(coefficient) × standard
error (7.62, 6.66, 13.67, 4.40, 4.79), so they are delta-method standard errors,
not interval half-widths; z = 0.61 for commits and 1.52 for duplicates, consistent
with the brief's "not significant". Faros, Bain, Patzak and both DORA sources give
percentages without counts; nothing could be recomputed, and none is adopted.

## Per-source findings

**S-2023-01 — Böckeler / Thoughtworks.** Citation, date, structure, quotes and the
second-hand 30% figure are right. Classification as secondary and "no data" are
right. Card rows are all `Context`, which fits an essay. Observation: the page
carries a disclaimer that the views "do not necessarily reflect the positions of
Thoughtworks". The brief and the attribution sentence name the organization; the
brief should record the disclaimer under limitations (not blocking; the page is
published by Thoughtworks under its name).

**P-2024-02 — DORA 2024.** `Brief in progress` / `Not started` / `—` is right: the
report was not read by the author and could not be opened by this reviewer either.
Announcement quotes are exact. Leaving it unverified is the correct treatment, and
its card table is marked provisional. Observation: the errata page's "last updated"
date (8 October 2024) is earlier than the 22 October 2024 announcement; the pending
review should establish the report's release date and which version the
announcement describes.

**P-2024-03 — Cihan et al.** Version, dates, ICSE-SEIP comment, quotes, per-project
values, funding difference and the author-employer conflict are right; all derived
values recompute. The classification (primary, industrial case study) and the
"AI as reviewer, not AI-written code" boundary are right: the paper does not say
whether reviewed code was AI-assisted. One inaccuracy: the brief says the general
survey had "23 responses". The paper received 23 and used 22 (one did not consent);
the abstract says 22 (correction 4). Observations: §III-A cites 103 developers
while §I and the abstract say about 238 practitioners; §V-A's 68.8% for a minor
quality improvement does not match 14 of 22 in §IV-B. The brief already records
the GPT-4 variant inconsistency and could add these.

**D-2025-11 — GitHub.** Author, role, date, every quote, the unstated interview
basis, the unquantified "roughly a third" and the promotional context are right.
Documentary classification matches D-2022-01. Card rows are all `Context`. No
discrepancy.

**P-2025-11 — Faros AI.** Date, byline, method summary, percentages and quotes are
right, and the brief's limits (no concurrent control; "no significant correlation"
is not evidence of no effect; p < 0.05 and six-company reporting filter) are fair
and needed. Reviewing from the report page only is acceptable with the stated
boundary: the page carries the findings and a method summary, the registry title
says "full report not read", and no number is adopted (precedent S-2025-05). The
brief adds unit labels the page does not carry (correction 3): the page's subject
for 21% and 98% is "Developers on teams with high AI adoption", it gives no unit
for the 91%, and the 47% is pull requests a developer touches per day, under a
heading about juggling workstreams, not pull requests produced per day. The team
comparison rule comes from the method summary and may be kept as such.
Observation: the page's "Explore the report" link now points to a 2026 Faros
report; it is after the R0 cutoff and is not part of this object.

**S-2025-06 — Bain.** Authors, date, English URL, all quotes, the Figure 1 note,
the unsourced claims and "not adopted" are right. Card rows are all `Context`.
No discrepancy.

**P-2025-10 — DORA 2025 with the two posts.**

- One object for C03 + C04: accepted. The companion post says the capabilities come "From the same set of respondents", reports no new data and points to the report; R0 routed them together; the P-2025-01 precedent fits. The separate DORA AI Capabilities Model report (the post calls it a "companion guide") is correctly excluded and named as unread.
- `Reviewed brief` with p. 52 onward unread: accepted as bounded, with reservation. The #153 body keeps C03 in Batch A and holds the VSM chapter, the registry title states "pp. 1–51 read", no magnitude is adopted, and the pages read do give the design at summary level (fielding dates, factor-analysis adoption measure, 89% credible intervals, cluster analysis, "a snapshot, not a video"). The reservation: the methodology chapter and most of the capabilities chapter are unread, so every statement about what moderates AI's association must be labelled as coming from the posts (see correction 2).
- **Material misreading (correction 1).** The brief's p. 40 bullet says instability may follow "an increase in change volume without a corresponding set of evolved guardrails, roles, and "golden paths"". The sentence is on p. 40, but it sits in the **Friction** subsection and ends "could increase verification and coordination costs". It is offered as a reason why AI adoption shows no relationship with friction (system-level costs may cancel individual gains), followed by "we don't believe the story of friction is purely systemic". The report's instability discussion is on pp. 41–42 and does not use this sentence. The change-volume-to-instability claim does exist, but in the announcement post: "an increase in change volume leads to instability" (byte-checked by this reviewer). As written, the brief attaches a quoted phrase to a different outcome than the source does.
- The p. 13 parenthesis ("change fail rate and rework rate named; the extracted layout … is unclear") is accurate as hedged.
- Conflict statement (Google Cloud programme; sponsors unnamed in the extract) and "one independence family" with P-2024-02 are right.

**S-2025-07 — Patzak / AWS.** Author, role, both dates, quotes, CTS-SW definition,
the 15.9% boundary and the Kiro promotion are right. Card rows are all `Context`.
No discrepancy.

**P-2025-12 — He et al.** Version history, venue, DOI, design, Table 2, monthly
effects, GMM statements, funding and affiliation are right. The source-internal
discrepancy is real and correctly handled: §5.1.2 says "25.1%, Table 2" and §5.2
"25% … (Table 3)", while Table 2 and §4.1.2 give 41.6%. Shared authorship with
P-2026-02 (Agarwal, He, Vasilescu; MSR 2026) is confirmed from that brief's
citation, and "one independence family" is the right instruction. Observations:
(a) adoption is detected from `.cursorrules` files or `.cursor` folders, and the
brief names only the first; (b) the H0-A row, see below.

## AC-2 mappings

Every card ID named in the nine briefs exists in the register (H0-A, H0-B, H0-D,
H0-R, ALT-1, ALT-2, ALT-3, ALT-5, ALT-6b, COD-1, REV-1, REV-2, TST-1, INTG-2,
DEP-1, DEP-2, OPS-1, VAL-1, ECO-1, ECO-2, MKT-1, HUM-1, HUM-2, DEBT-1, BAL-1).
`git diff origin/main HEAD -- report/ protocols/ README.md GLOSSARY.md DOCTRINE.md`
is empty: no card, verdict, matrix, claim, protocol or map changed.

| Brief | Verdict on directions |
| --- | --- |
| S-2023-01, D-2025-11, S-2025-06, S-2025-07 | All `Context`, with "weak context" strength. Not overclaimed. |
| P-2024-02 | Marked provisional throughout. Acceptable for an unreviewed source; not to be used in a matrix until the brief is reviewed. |
| P-2024-03 | REV-2 `Mixed`, REV-1 `Context`, ALT-6b `Supports (weak)`, ALT-5 `Context`: defensible. The REV-1 row correctly says the exposure is not the REV-1 exposure. |
| P-2025-11 | H0-A, H0-B, REV-1, COD-1 supports with bounds; ALT-5 and ALT-3 `Cannot distinguish`: defensible. The REV-1 row keeps "review-process component" and names what was not measured. After correction 3 the ALT-3 row could also cite the 47% touched-per-day figure. |
| P-2025-10 | H0-A and H0-B `Mixed`, DEP-1 / OPS-1 and ALT-2 `Supports (weak)`, HUM-2 `Weakens (weak)`, remedy rows `Context`: defensible. **ALT-1 `Supports (conditional)` is not supported by the pages read** (correction 2): within pp. 1–51 only the AI-stance capability has a moderation result; "platforms, small batches, version control" as moderators come from the posts' assertions, one of which ("proven to amplify") the brief itself calls stronger than the design supports. |
| P-2025-12 | COD-1, DEBT-1 (proxy), H0-D (proxy, model-dependent), ALT-2 `Weakens (within scope)`, ALT-3, ALT-5, TST-1 / REV-1 `Context`: defensible. H0-A `Supports (bounded)` is the weakest row: H0-A compares implementation gains with gains elsewhere in delivery, and this study measures no other delivery function; "Context" or "Supports (weak, indirect)" would fit better. Left to the C1–C4 matrix owners as an observation, since the row states its basis accurately. |

## Judgment calls in the implementation record

| # | Call | Verdict |
| --- | --- | --- |
| 1 | C03 + C04 as one object | Accepted (see P-2025-10). |
| 2 | P-2024-02 left at `Brief in progress` / `Not started` | Correct. |
| 3 | P-2025-10 `Reviewed brief` with a partial read | Accepted as bounded, with corrections 1 and 2. |
| 4 | Faros from the report page | Accepted with the stated boundary, with correction 3. |
| 5 | Classification and IDs | Accepted. Survey reports and vendor telemetry as primary, vendor post as documentary, practitioner and consultancy essays as secondary all follow registry precedent. |
| 6 | `Current use` including `TERMINOLOGY_AND_ATTRIBUTION.md` | Accepted. The sentence names the five organizations; listing the path for S-2023-01, P-2024-02, P-2025-10, P-2025-11, S-2025-06 and S-2025-07 records an actual use. R11, R12 and C54 have no use beyond `REFERENCES.md`: confirmed by search. |
| 7, 8 | Pre-review states and placeholder outcome | Consistent with the status model. The brief prose on this head says plainly that no review had taken place. |
| 9 | Directions vocabulary and dependence | Accepted, with the two notes above. |
| F-3 | Clause replacement as synchronization | The classification is defensible: the replaced clause stated a condition, and the new text adds registry state, not a term, claim or organization. Two defects (correction 5): the phrase "the ones registered in #153 have evidence briefs … (five IDs)" reads as the complete set, but P-2024-02 was also registered in #153, also lists this file in `Current use`, backs the same "DORA" mention, and its brief is not reviewed; and the sentence now has two clauses beginning "these", joined by two semicolons. The implementation record asks for the maintainer's confirmation of this edit; none is recorded. |

## Integration audit and the proposed state

Repository-wide search by this reviewer (tracked files outside `governance/reviews/`
and the generated RI file) for each ID, author, organization, title fragment,
arXiv number, tool name and distinctive number or phrase ("amplifier", "Amdahl",
"code factory", 73.8, 41.6, 154%, 91%, 98%, "10% to 15%", "25% to 35%", 7.2%, 1.5%,
"golden path", "force multiplier", "team classrooms", "Cost to Serve", 15.9).

- Uses found: the new registry, index and bibliography rows; the one organization-level sentence in `TERMINOLOGY_AND_ATTRIBUTION.md`; the non-adoption notes in the SoftwareSeni brief and its `REFERENCES.md` entry; the handoff, changelog and work record. This matches trace rows T153-1 to T153-5.
- No use in `report/`, `README.md`, `protocols/`, `GLOSSARY.md` or `DOCTRINE.md`; no uncited paraphrase or number found. "Cursor" in the report refers to METR's tooling, and "Agarwal, He and Vasilescu" to P-2026-02. "No protocol change" is right for all nine.
- The attribution sentence matches the sources at the level it claims: each of Böckeler, Faros, Bain, Patzak and the DORA 2025 report and announcement states that coding gains can be lost downstream. It adopts no number.
- The audit is complete for the eight sources as the repository stands. It is not sufficient for `Verified` on this head because corrections 1–5 are open; under the integration-audit playbook an open defect means the state is not `Verified`.
- Date: 2026-11-29 would be permissible as `Last verified` only for a head confirmed on 2026-11-29. If the repeat review confirms on another day, the date in the registry and the briefs must be that day.

## Checks run

All commands ran at head `8e48c5c` with `PYTHONDONTWRITEBYTECODE=1`. The working
tree was clean before the review and holds only this record after it. Tracked
bytecode: 0.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh at `8e48c5c`; stale once this record is added |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` | Failed with one issue, the expected one: Verified transition for the eight IDs requires work record `independent_review = "Confirmed"` |
| Main-policy gate: `git archive origin/main` unpacked in a scratch directory, its `tools.repository_gate` run with the candidate as `--candidate-root` and `--repo` | Same single expected failure |
| `gh api …/branches/main` | `main` is `1aa652e`; the head contains it |

The transition gate requires `--policy-root`, `--candidate-root` and `--repo`; the
short form in the launching brief (`--base` only) exits with a usage error.

## Corrections required

1. **`evidence/primary/2025-dora-ai-assisted-development.md`, "Source-author interpretation", p. 40 bullet.** Replace "instability may follow …" with what the source says: in the Friction discussion (p. 40), DORA suggests that an increase in change volume without evolved guardrails, roles and "golden paths" "could increase verification and coordination costs", as one reason AI adoption shows no relationship with friction. If the change-volume-to-instability statement is wanted, quote it from the announcement post ("an increase in change volume leads to instability") and label it as the post. Check the repository-interpretation paragraph and the H0-B and DEP-1 / OPS-1 rows against the corrected bullet; the p. 40 sentence may be noted as context for REV-1 (verification cost), stated as DORA's conjecture.
2. **Same file, card table, ALT-1 row (and the remedy `Context` row's wording).** State that within pp. 1–51 only the AI-stance capability has a moderation result, and that platforms, small batches and version control as moderators rest on the two posts and the p. 50 summary sentence, with the chapter unread. Change ALT-1 to `Context` or to a direction explicitly conditional on the unread chapter.
3. **`evidence/primary/2025-faros-ai-productivity-paradox.md`, "Directly observed findings".** Remove the "(per team)" and "(per developer)" labels or mark them as the brief's inference from the method summary. Give the page's own subjects: developers on teams with high AI adoption complete 21% more tasks and merge 98% more pull requests; PR review time increases 91%; they touch 9% more tasks and 47% more pull requests per day (the page presents this as juggling more workstreams). "PRs per day +47%" must not read as output.
4. **`evidence/primary/2024-cihan-automated-code-review.md`, "Research question, design and population".** Replace "a general survey (23 responses)" with 22 respondents used (23 received, one without consent), as in §IV-B and the abstract.
5. **`TERMINOLOGY_AND_ATTRIBUTION.md`, prior-statements paragraph, last sentence.** Make the list accurate and the sentence grammatical. For example: "These are search results, not empirical evidence for the thesis. They are cited from the R0 record; five were registered in #153 with reviewed evidence briefs in the [Source Registry](evidence/SOURCES.md) (S-2023-01, P-2025-11, S-2025-06, S-2025-07, P-2025-10), and the DORA 2024 report (P-2024-02) is registered with its brief in progress." Then align the CHANGELOG bullet, the implementation record's F-3 text and the sentence each of the five briefs (and the P-2024-02 brief) carries about this location. Record the maintainer's confirmation of the F-3 edit, or revert the clause if the maintainer prefers.

After these, the new head needs a repeat independent review before any
`Verified` state stands; the proposed date must equal the date of that review.

## Observations

These are not required corrections.

1. S-2023-01: record the page's disclaimer about Thoughtworks' positions under limitations.
2. P-2024-03: add the 103-versus-238 and 68.8%-versus-14/22 inconsistencies next to the GPT-4 one.
3. P-2025-12: name `.cursor` folders with `.cursorrules`; reconsider the H0-A direction when the C-cluster matrix is built; say that the "±" values are standard errors on the percentage scale (recomputed above), not interval half-widths.
4. P-2025-11: a later Faros report exists (2026); it is outside the R0 cutoff and would be a separate object or a Flow C question, not part of this registration.
5. P-2024-02: the errata page date precedes the announcement date; resolve when the report is read.
6. The WebFetch route gives no byte-level copy of seven of the nine originals. This reviewer's confirmations have the same limit as the author's. A browser or download route for arXiv, `services.google.com` and `dora.dev` would allow byte checks, the figures and the unread DORA pages.
7. `governance/memory.md`, Evidence: the #153 line still says the eight are "`Reviewed brief / In progress`, awaiting independent review", which was true at `41ba694` and not at `8e48c5c`. Update it at the next handoff.
8. The #153 body gives the companion post's date as 2025-12-09; the page and its metadata say 2025-12-10, as the brief records.

## After this record

The work record says `independent_review = "Corrections required"`, placed there as
a pre-review placeholder; it now also matches this outcome, and this reviewer did
not change it. The eight briefs' front matter says `independent_review = "Confirmed"`
with `Verified` / 2026-11-29; on this head that is a proposal that this review does
not confirm. The next commit carries the corrections and whatever state and date
the author proposes for the repeat review; it is not a record-only commit. This
reviewer did not commit, push or post.
