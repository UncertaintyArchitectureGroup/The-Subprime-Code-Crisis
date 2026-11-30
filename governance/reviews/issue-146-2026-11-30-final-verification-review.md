# Issue #146 (C1) final verification — independent review

Date: 2026-11-30. Owning issue: [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-146-c1-final-verification`, head
`db24adc` ("Final verification proposal for the 17 C1 register sources (#146)"),
base `main` `84d32ed737882f995d46938fe476870e671d726a`. `git ls-remote origin main`
returned `84d32ed…` at review time; the head contains it and is 0 commits behind.

**Scope of this record.** Exactly `git diff 84d32ed db24adc` (23 files): the
proposed `Reviewed brief` / `Verified` / `Last verified` 2026-11-30 for
D-2025-11, P-2023-03, P-2024-03, P-2025-10, P-2025-11, P-2025-12, P-2025-13,
P-2025-14, P-2026-07, P-2026-08, P-2026-09, P-2026-10, P-2026-12, P-2026-13,
P-2026-14, P-2026-15 and P-2026-16, in the registry and seventeen briefs, with
the author's record, work record, `CHANGELOG.md`, `governance/memory.md` and the
regenerated Repository Intelligence context.

This is a pre-merge candidate review. It does not state that anything is merged,
canonical or ready for merge. Adding this record makes Repository Intelligence
stale until it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of commit `db24adc` and of the [implementation record](issue-146-2026-11-30-final-verification-implementation.md).
- **Independent reviewer:** Claude Fable 5.2 (`claude-fable-5-2`), separately launched clean-context agent; did not write the change.
- **Reviewer model ID and session:** `claude-fable-5-2`. The agent context started with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`. Earlier #146 reviews were written by the same model in other contexts; this reviewer saw only their committed records.
- **Access to the author's notes or session:** None beyond committed files. Inputs: (1) the launching brief, which named the head, the base, the points to examine and the checks to run; (2) the committed implementation record and work record; (3) the committed #146 review records of 2026-11-29.
- **Flow reviewed:** Flow D final verification by the separate final verification PR path, per-cluster rule, for the seventeen sources that PR #159 merged at `Needs re-verification` / —.
- **Materials independently checked:** `AGENTS.md` (constitution, source state model, flow table, Flow D, completion and verification gates, PR rules); `governance/status-model.md` in full; `governance/integration-audit.md` (correction handling, cluster or edition audit, completion checklist); `governance/independent-review.md`; every hunk of the diff outside the regenerated context; registry rows and front matter of all seventeen briefs; a repository-wide search of each Source ID and a name search of reader-facing files; the register's Code, Review and Test assessments and matrices on this head; `git diff a5c5725 84d32ed` for the register, `REFERENCES.md`, `TERMINOLOGY_AND_ATTRIBUTION.md` and the evidence indexes; the maintainer's decision comment and the state of #146 through the GitHub REST API.
- **Originals opened by the reviewer:** see [Originals opened](#originals-opened).
- **Numbers recomputed:** counts by script or grep (43 matrix rows naming the seventeen; identical row hash at `a5c5725` and `84d32ed`; zero word-level changes naming any of the seventeen in the register between those commits). Sampled source figures were re-read from the originals rather than recomputed; none is a derived calculation changed by this head.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** no matrix row, direction, strength, family, verdict or sentence changed in this head or on `main` since review 3 confirmed them for head `1e81a98`. The REV-1, REV-2 and COD-1 rows and sentences for the seventeen were re-read against the briefs, and a sample against the originals (below).
- **Outcome:** `Confirmed`
- **Discrepancies found:** None that requires a correction. Six observations, none of which changes a state.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record and committed nothing.
- **Human decision required:** None for this head. Observation 1 (later Faros reports) is offered to the maintainer for routing; it does not block this verification.
- **Review date:** 2026-11-30, the `Last verified` date carried by the head.

## What the outcome covers

`Confirmed` applies to the exact head `db24adc`, including the proposed state
`Reviewed brief` / `Verified` / `Last verified` 2026-11-30 for all seventeen
sources listed above. It does not confirm any other source, any verdict change,
a merge, or the post-merge tree check, which can only run on `main`.

## Source checks

### 1. Registry, briefs, uses and text

| Check | Result |
| --- | --- |
| Registry row and brief front matter (evidence review, integration audit, date, `Current use`) | Identical for all seventeen: `Reviewed brief`, `Verified`, 2026-11-30, `independent_review = "Confirmed"`; `Current use` sets equal in both places. `tools.evidence_state_check` passes. |
| `Current use` against actual uses | `grep` of each Source ID over the whole tree. Outside `governance/` and `CHANGELOG.md`, every source appears only in `evidence/SOURCES.md`, its own brief, the evidence index, `REFERENCES.md` and `report/appendices/mechanism-hypotheses.md`, plus `TERMINOLOGY_AND_ATTRIBUTION.md` for P-2025-10 and P-2025-11 (line 72, both IDs), and dependence notes or review-record pointers in other briefs for nine sources (P-2023-03, P-2025-10, P-2025-12, P-2025-13, P-2025-14, P-2026-07, P-2026-10, P-2026-14, P-2026-16). P-2025-10 also appears as a fixture string in `tests/test_repository_intelligence.py`, which is not a use. The declared `Current use` paths are the actual uses. |
| Name and figure search outside `Current use` | Author names, institution names and the quoted phrases of the seventeen were searched in `README.md`, `report/01`–`03`, `protocols/`, `GLOSSARY.md`, `DOCTRINE.md`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `evidence/README.md`, `CONTRIBUTING.md` and the other appendices. Only hits: `TERMINOLOGY_AND_ATTRIBUTION.md` line 72 (Faros, DORA; a `Current use` path) and "Agarwal, He and Vasilescu" passages in `report/01_the_illusion.md`, which cite P-2026-02. No uncited use found. |
| Matrix rows | 43 rows name the seventeen (2+1+2+4+4+3+1+1+2+1+4+1+5+4+3+2+3), as the author's table states. |
| Brief text after this change | The first section of each brief states the proposal, names this record as the future review and says in bold that no independent review of the final verification has taken place. The *Integration status* bullet says "pending … not yet confirmed". No added line claims a completed review of this head. The #153 sections are labelled as history. |
| Changes on `main` since #159 (`git diff a5c5725 84d32ed`) | A word-level diff of the register returns no added or removed text that names any of the seventeen. The hash of the 43 table rows is identical at both commits. `REFERENCES.md` and `evidence/primary/README.md` changed only in the Chen–Stratton and METR entries; `TERMINOLOGY_AND_ATTRIBUTION.md` and `evidence/documentary/README.md` did not change. The Kaufman et al. sentence in the REV-1 paragraph shares a wrapped line with the changed METR clause and is itself unchanged. The two "Assessment after #158" paragraphs name none of the seventeen. |

Register sentences re-read against the briefs (figures present in the brief in
every case): COD-1 — Faros +98% merged PRs and no significant company-level
correlation; He et al. enterprise +0.347 versus +0.354 and merge rate 91% to
85%; DORA 2025 throughput, code quality and instability associations; Stray et
al. no significant commit change; the task experiments listed as local evidence.
COD-2 — Faros +154%; He et al. 35 to 61 lines; Armesto and Kolb 5,850 versus
3,200 tasks; DORA small batches named with the capabilities chapter unread.
REV-1 — He et al. +0.181 and +0.202, 3.1×, 1.5×, about 2.0×, about 39% to about
21%, p = 0.78, receding 90th-percentile cycle time; Faros +91% and +154%; Linux
Foundation 64%, 55%, 46% and the solo-maintainer limit; Cihan et al. 5h52m to
8h20m; Kaufman et al. about half of incorrect postconditions; DORA "no
relationship with friction" with the conjecture label; Armesto and Kolb; GitHub
commentary. REV-2 — Crupi et al. 10% of 447, 23%, about 43%, 56%; Kaufman et
al.; Cihan et al. 73.8%; He et al. about 19% to 84%; GitHub "roughly a third"
with no stated basis; Du et al. as adjacent. TST-1/TST-2 — Du et al. 94–98%,
recall 0.75–0.88, 90% threshold. Each sentence is supported by its brief and
keeps the brief's limits.

### 2. Version currency and originals opened {#originals-opened}

All reads were made on 2026-11-30 through WebFetch (a helper model converts the
page; quotations are as it returned them). A direct `curl` to arxiv.org was
refused by the session's egress proxy and was not retried by another route.
arXiv abstract pages were requested without a version suffix.

| Source | Reviewer's reading | Agrees with head |
| --- | --- | --- |
| P-2023-03 arXiv 2302.07427 | Current v2, 21 February 2023; submitted 15 February 2023; DOI 10.1145/3544548.3580919; no withdrawal notice | Yes |
| P-2024-03 arXiv 2412.18531 | v1 24 December 2024, v2 28 December 2024 (current); ICSE 2025 SEIP comment; no journal reference | Yes |
| P-2025-12 arXiv 2511.04427 | v1 6 November 2025, v2 13 November 2025, v3 26 January 2026 (current); MSR '26 journal reference; related DOI 10.1145/3793302.3793349, as the brief records | Yes |
| P-2025-13 arXiv 2507.08149 | Current v2, 13 September 2025; submitted 10 July 2025 | Yes |
| P-2025-14 arXiv 2509.20353 | v1 24 September 2025, v2 28 January 2026 (current); HICSS-59 pp. 7413–7422; related DOI 10.24251/HICSS.2026.880, as the brief records | Yes |
| P-2026-07 arXiv 2601.18844 | Current v1, 26 January 2026 | Yes |
| P-2026-08 arXiv 2602.11925 | Current v1, 12 February 2026 | Yes |
| P-2026-09 arXiv 2603.20028 | v1 only, 20 March 2026 | Yes |
| P-2026-10 arXiv 2604.18538 | v1 only, 20 April 2026 | Yes |
| P-2026-12 arXiv 2607.01904 | Current v3, 11 November 2026; submitted 3 July 2026 | Yes |
| P-2026-13 arXiv 2607.08885 | Current v1, 9 July 2026 | Yes |
| P-2026-14 arXiv 2607.26375 | Current v1, 29 July 2026 | Yes |
| P-2026-15 arXiv 2609.21194 | Current v1, 18 September 2026 | Yes |
| D-2025-11 GitHub post | Elle Shwer, 14 July 2025, modified two seconds after publication, no editor's note; the three quoted strings present; no method or source given for "roughly a third" | Yes |
| P-2025-10 DORA 2025 | PDF footer stamp v. 2025.2. Errata page `https://dora.dev/research/2025/errata/`, last updated 24 November 2025, names v. 2025.2 as latest and lists a printed v. 2025.2.p. Errata against v. 2025.2: p. 51 Figure 32 caption, and p. 70 "stabilty" for "instability". The p. 51 erratum is within the pages read and agrees with the brief; the p. 70 erratum lies in the held chapters (observation 2). The PDF text read here gives "no relationship" for friction and names working in small batches among the seven capabilities. | Yes: no newer version; no use rests on an erratum |
| P-2025-11 Faros | Report page: Faros Research, 23 July 2025, no update date; "merge 98% more pull requests", "PR review time increases 91%", "154% increase in average PR size", "over 10,000 developers across 1,255 teams" present. See the judgment below. | Yes |
| P-2026-16 Linux Foundation | Report page: same title, authors (Boysel, Lai), DOI 10.70828/BUHS3754, same PDF link; no version, revision or errata note; no newer edition indicated. PDF: October 2026; 64%, 55% and 46% for increased review time on large, medium and small projects; solo maintainers the only role where reduced approaches or exceeds increased; 234 qualified respondents, 206 contributors, 134 maintainers. | Yes |

**Faros: superseding version or separate evidence object.** The 2025 report page
does not say the report was replaced, updated or corrected. It carries a banner
and sidebar for *AI Engineering Report Q3 2026: The Speed Trap* ("our latest
report") and a sidebar for *The Acceleration Whiplash*. The reviewer opened the
*Acceleration Whiplash* page: it labels itself "AI Engineering Report Q2 2026",
covers a different dataset ("22K developers across 4K teams", two years), refers
to the 2025 work only as "In 2025, we identified the AI Productivity Paradox",
and neither restates nor corrects a 2025 figure. The registered object (report
page of 23 July 2025, data as of June 2025) is unchanged and its figures are
still published as stated. These are later, separately titled reports with
their own data, not a new version of P-2025-11. Flow C is not triggered; the
author's classification is correct, and the DORA 2024/2025 precedent fits. They
are unregistered candidate evidence (observation 1).

Sample of register figures against originals (not only briefs):

- P-2026-12 (arXiv v3 HTML): adoption coefficient +0.354, +0.347 on merged PRs, merge rate "from 91% to 85%"; Table IV +0.181 and +0.202 post-mandate; review rounds −0.007 and human coverage −0.002; PR volume 3.1×, reviewer pool 1.5×, load 2.0×; substantive share "from ~39% to ~21% of PRs"; automated review "~19% to ~84%"; median PR size 35 to 61 lines; fix-minus-placebo p = 0.78; 90th-percentile cycle time peaking then receding through early 2026; "report them descriptively rather than model them". All match the register.
- P-2024-03 (arXiv v2): 73.8% resolved; five hours 52 minutes to eight hours 20 minutes; two of three projects slower and one faster; Beko; no detection or ownership outcome. Match (see observation 3 for a rendering artefact).
- P-2026-08 (arXiv v1 HTML): 447 comments; 45 (10%), 103 with partial matches (23%); 43% of sampled extra comments meaningful; 56% approved with no issues under the fuller-context prompt; "We expect ChatGPT to increase the review cost"; complementarity stated. Match.
- P-2026-13 (arXiv v1 HTML): 49.0% of incorrect postconditions identified; comments gave no significant accuracy benefit; response time longer with comments; under-specified comments raised confidence; single-function stimuli; workload not manipulated. Match.
- P-2025-11, P-2026-16, D-2025-11, P-2025-10: as in the table above. Match.

Not opened in full by this reviewer: the originals of P-2023-03, P-2025-12,
P-2025-13, P-2025-14, P-2026-07, P-2026-09, P-2026-10, P-2026-14 and P-2026-15
beyond their arXiv abstract pages. Their register sentences were checked against
the briefs only in this review; the #153 reviews and the #146 reviews of
2026-11-29 checked them against the originals, and neither the sources nor the
sentences have changed since.

### 3. Completion checklist and same-PR conditions

| Condition | Result |
| --- | --- |
| Head up to date with `main` | `origin/main` = `84d32ed`; it is an ancestor of `db24adc`; one commit ahead, none behind. |
| Head carries the proposed state and date in registry and briefs | Yes, all seventeen. |
| Date equals review date | 2026-11-30 in the head; this review is dated 2026-11-30. |
| Previous `Last verified` strictly earlier | 2026-11-29 (#153), reset to — in PR #159; the transition gate passes. |
| Work record | One new record; `independent_review = "Corrections required"` as the pre-review placeholder, with the reason stated. |
| Human decision | The maintainer's comment of 2026-11-29 on #143 (read through the REST API) names C1 (#146); #146 is open. This head changes only states and dates. |
| Integration-audit completion checklist | Every item the author ticks is supported by the checks above. The two open items (independent review, no unresolved correction) are settled by this record: outcome `Confirmed`, no correction. |
| Protocol outcome | `No protocol change` for every source; no protocol file names any of them. |

After this record, only a record-only commit may be added (this record, the work
record's `independent_review` value, regenerated Repository Intelligence). Before
merge, `git diff --name-only db24adc HEAD` must show nothing else, every check
must be rerun on the final head, and the merge must be a merge commit of a head
still up to date with `main`. Any other change requires a repeated review.

### 4. Checks run on `db24adc` (with `PYTHONDONTWRITEBYTECODE=1`)

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Context is fresh |
| `tools/repository_gate.py --base 84d32ed --head db24adc` | Fails with exactly one issue: the `Verified` transition for the seventeen requires work record `independent_review = "Confirmed"`. Expected on this head by design. |

The working tree was clean before this record was written.

## Findings

No finding requires a correction.

## Observations (no state change, no correction required in this PR)

1. **Later Faros reports are unregistered candidate evidence.**
   Location: `evidence/primary/2025-faros-ai-productivity-paradox.md`, first
   section; author's O-1. *The Acceleration Whiplash* (self-labelled "AI
   Engineering Report Q2 2026"; the 2025 page's footer calls it "AI Engineering
   Report 2026") reports, as read by the helper model, PR size +51%, median
   review time 5× higher, merge rate +16.2%, deployments per week −11.7% and
   incidents per PR +242.7%, from a larger dataset. These bear on the weak Faros
   rows of COD-1 and REV-1 and may differ in magnitude from the 2025 figures the
   register quotes. Nothing was read in depth or adopted here. Suggested routing:
   a Flow E freshness search, then Flow A, with an owner named on #146 or #143,
   so that the later reports stay visible. This is a routing matter for the
   maintainer, not a defect of P-2025-11.
2. **DORA errata page.** The brief's first section describes the errata page but
   gives no URL; it is `https://dora.dev/research/2025/errata/`. The page lists a
   second v. 2025.2 erratum, on p. 70 ("stabilty", and "increase in instability"
   rather than "increase in stability"), in the platform-engineering chapter the
   brief holds unread. The brief's wording "within the pages read" is accurate.
   The p. 70 erratum should be taken into account when the held chapters are
   read; the URL can be added at the next change to the brief.
3. **Cihan et al., rendering artefact.** The helper model's reading of the arXiv
   v2 HTML returned the Conclusion sentence as "50 minutes before and 48 minutes
   after". Its reading of the v2 PDF returned "five hours and 52 minutes before
   and eight hours and 20 minutes after", which agrees with the abstract and
   §IV-C.3. The reviewer treats the HTML reading as a conversion or helper-model
   artefact; a direct fetch to settle it was refused by the proxy. No brief or
   register text depends on the Conclusion sentence.
4. **Wording slip in nine briefs.** The 2026-11-30 search bullet reads "the
   evidence index entry and, dependence notes or review-record pointers in other
   briefs" (misplaced comma). Meaning is clear.
5. **Text that will read as pending after merge.** The first section and the
   last *Independent review* bullet of each brief say the review "has not taken
   place yet" and name this record as "not yet written". The same-PR rule
   forbids editing briefs after the review, so these sentences will stay after
   merge, as the #153 sections did. They name this record's path, which then
   exists. A later change that touches these briefs can update the wording.
6. **Author's note on the DORA 2024 brief.** The author's record says the DORA
   2024 brief's ALT-2 context line about DORA 2025 belongs to P-2024-02's own
   review (`Brief in progress`). Agreed: that line sits in a brief that is not a
   `Current use` path and carries no verified state. It should be checked when
   P-2024-02 is reviewed.

## Outcome

`Confirmed` for head `db24adc`, including `Reviewed brief` / `Verified` /
`Last verified` 2026-11-30 for the seventeen sources.
