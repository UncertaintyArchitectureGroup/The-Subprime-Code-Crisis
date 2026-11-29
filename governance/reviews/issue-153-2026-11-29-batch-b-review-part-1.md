# Issue #153 phase 1, Batch B — independent review, part 1 (seven sources)

Date: 2026-11-29. Owning issue: [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-153-phase1-batch-b`, head `37153f942c8c7d151c285a2b86e5f1e1f848ea70`,
base `origin/main` `e1cff0db7616068b53e948dc7a973799ba8e3d6a` (the live `main` on GitHub at review time; the head is 0 commits behind).

Scope of this part: seven of the 13 Batch B briefs and their `evidence/SOURCES.md`,
`evidence/primary/README.md` and `REFERENCES.md` rows — P-2023-03, P-2025-13,
P-2025-14, P-2026-07, P-2026-08, P-2026-09 and P-2026-10 — and the shared files
(`CHANGELOG.md`, `governance/memory.md`, the work record and the
[implementation record](issue-153-2026-11-29-batch-b-implementation.md)) as far as
they concern these seven. The other six sources (P-2026-11 to P-2026-16) are
reviewed by another reviewer and are not judged here.

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of commits `ee730e9`, `a6317e4` and `37153f9`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, the same one named in the author's commit trailers. The model differs from the author's.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Inputs disclosed: (1) the committed implementation record and work record, read to learn the access routes, judgment calls and claims to test; (2) the launching brief, which listed the scope and the checks to run; (3) the Batch A review record `issue-153-2026-11-29-independent-review.md`, read for the record shape. Every finding below rests on originals opened and commands run by the reviewer.
- **Flow reviewed:** Flow A — Add source, for P-2023-03, P-2025-13, P-2025-14, P-2026-07, P-2026-08, P-2026-09 and P-2026-10.
- **Materials independently checked:** the status model, evidence-review and independent-review playbooks; the seven briefs in full; the registry, index, bibliography, changelog, handoff and work-record diffs; the card statements in `report/appendices/mechanism-hypotheses.md` for every card ID the seven briefs name; a repository-wide search for each source.
- **Originals opened by the reviewer (exact version and location; unopened originals):** see [Originals opened](#originals-opened). Unopened: the arXiv abstract page of 2603.20028 (rate-limited on three attempts; identity taken from the v1 HTML header); every published venue version (CHI '23, HICSS-59, ICPC '26); the Zenodo appendices of P-2026-10; all figures (text conversion only).
- **Numbers recomputed (script or method; where not possible, why):** see [Numbers recomputed](#numbers-recomputed). Every recomputed value matches the briefs.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Yes, for each brief's card table and source hypothesis comparison. Findings are per source and under [AC-2 mappings](#ac-2-mappings).
- **Outcome:** `Corrections required`
- **Discrepancies found:** one abstract quote cut so that its condition is lost and one unsupported statement about graders (P-2023-03); one omitted adverse result and one omitted restriction on the effort measure (P-2025-13); one favourable "null" reported without the source's missing method, and omitted comparator values (P-2025-14); one range attached to the wrong set of techniques (P-2026-07); unstated provenance of the comparison baseline and omitted absolute counts (P-2026-09). P-2026-08 and P-2026-10: no discrepancy.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** None for these seven sources. Whether the H0-B row of P-2026-09 keeps a "supports" direction after correction 9 is left to the author and the repeat review.
- **Review date:** 2026-11-29.

## What the outcome covers

`Corrections required` applies to the seven sources in this part at head `37153f9`.
Under the [same-PR rule](../status-model.md#same-pr-final-verification),
condition 2, the proposed `Verified` / 2026-11-29 state on this head does not stand:
the corrections need a new commit that is not record-only, and the review is
repeated on the new head. The repeat can be limited to the delta if the delta is
limited to the corrections below (and any from part 2).

| Source | Evidence content | Would be confirmable unchanged |
| --- | --- | --- |
| P-2026-08 (Crupi et al.) | No discrepancy; three observations | Yes |
| P-2026-10 (Gardella et al.) | No discrepancy; two observations | Yes |
| P-2026-07 (Du et al.) | One range attached to "hybrid" that belongs to LLM4PFA | After correction 7 |
| P-2025-14 (Stray et al.) | Quality "null" needs its caveat; comparator values missing | After corrections 5 and 6 |
| P-2023-03 (Kazemitabaar et al.) | Truncated quote; unsupported grader statement; omitted subtopic results | After corrections 1 to 3 |
| P-2025-13 (Chen et al.) | Omitted adverse preference result; effort restricted to correct solutions | After corrections 4 and 4a |
| P-2026-09 (Armesto and Kolb) | Baseline and cell provenance unstated in the source; absolute issue counts omitted | After corrections 8 and 9 |

This is not a partial confirmation. No source is `Confirmed` by this record.

## Originals opened

Direct `curl` through the proxy to arxiv.org returned `CONNECT tunnel failed,
response 403`. Every original was read through WebFetch (HTML converted to text,
answered by a helper model that will not quote more than about 125 characters).
"Confirmed" means an exact-string question against that conversion, with the
surrounding words returned, not a byte comparison. Tables were extracted in full
by the helper model and then recomputed by script where the arithmetic allows.

| Source | Version and location opened | Result |
| --- | --- | --- |
| P-2023-03 | arXiv abstract page (v2, 21 Feb 2023; v1 15 Feb 2023; DOI 10.1145/3544548.3580919); v2 HTML, 115,621 characters, read 0–100,000 and 95,000–end | Authors, dates, DOI confirmed. n = 90 / 21 / 69 (33, 36), pre-test, every training, immediate and retention statistic in the brief, usage shares, perceptions: confirmed. Seven quoted strings confirmed with context (abstract, §5.2.2, §6, §7 twice, §8). The abstract sentence continues "if they had prior access to Codex" (correction 1). §4.4: "two independent researchers graded each submitted solution" (correction 2). |
| P-2025-13 | arXiv abstract page (v2, 13 Sep 2025; submitted 10 Jul 2025; no comment or journal reference); v2 HTML, two passes | Authors, dates confirmed. Participants, models, tasks, order, dates, the §4.1 correctness sentence and its "respectively" parenthesis, p = 0.02, effort values and the 27.9-minute sentence, the six Table 2 p-values, "2 out of 6", the participant quote, the RQ3 box, §5.2 sentence, affiliations (Chen, Brennan, Neubig carry the All Hands AI mark), acknowledgements: confirmed. Figure 4 caption restricts effort to correct solutions (correction 4a). §5.1 reports Table 3 (F1, F2), absent from the brief (correction 4). |
| P-2025-14 | arXiv abstract page (v1 24 Sep 2025, v2 28 Jan 2026; comment and journal reference HICSS-59, pp. 7413–7422; related DOI 10.24251/HICSS.2026.880); v2 HTML, two passes | Authors, dates, venue fields confirmed. RQ1, RQ2, setting, 63 → 39 (25 / 14), 105 weeks, 703 repositories, 37,974 → 26,317 commits, survey and interview dates, tests and α, 188 / 105 → 200 / 98, "+16 net lines", ρ ≈ 0.17 and p = 0.40, funding sentence, affiliations, overlap statement: confirmed. All five quoted strings confirmed. The quality sentence is followed by "The structural metrics (e.g., function complexity, average module size) remained virtually unchanged"; §3 describes no such metric (correction 5). Non-users: 80 / 40 before, about 70 / 30 after (correction 6). |
| P-2026-07 | arXiv abstract page (v1, 26 Jan 2026, only version); v1 HTML, 102,376 characters, three passes | Authors, date confirmed. Table 1, Tables 2–4 in full, RQ1 76% and 90% statements, five interviewees, the two §4.2 time quotes, §3.1, §4.3.2 and §5.1.1 quotes, failure-case findings, threats, affiliations (five Fudan, four Tencent): confirmed. The LLM4PFA reference lists Du, Zou, Peng and Lou among its authors: confirmed. No acknowledgement or funding statement found. The 90% recall sentence refers to LLM4PFA. |
| P-2026-08 | arXiv abstract page (v1, 12 Feb 2026, only version); v1 HTML, 104,739 characters, read 0–100,000 and 40,000–end | Authors, date, ICPC '26 header and DOI confirmed. RQ, selection rule, 46 repositories, Table 1 (40 projects, 240 PRs, 739 comments), 290 conflicts, 447 / 179 / 292, model, prompt, 7.21, 1,290 and 1,189, the 45 (10%) and 103 (23%) sentences, 266 refactoring comments at 8%, Table 2, Table 3 (115 / 68 / 34 + 44 + 8 / 23), §4.2 (155 PRs, 10% → 4%, 23% → 6%, 56% versus 4%, 31% of 173), the §4.2 cost heading and its paragraph, the §5 targeted prompts, funding, affiliation: confirmed. |
| P-2026-09 | v1 HTML (header stamp arXiv:2603.20028v1 [cs.SE] 20 Mar 2026), three passes. Abstract page not opened (rate-limited); the arXiv comment "18 pages, 4 figures, 12 tables" is therefore not confirmed by this reviewer | Title, authors, affiliation, RQs, projects, configurations, staffing scenarios and equations, Tables 3, 4, 5, 6–9, 11 and 12 in full, all nine quoted strings with section and context (abstract three, §1, §3.3, §4.4, §4.5, §6, §7): confirmed. The paper never states that a program was delivered by a traditional team or re-executed per version (correction 8). |
| P-2026-10 | arXiv abstract page (v1, 20 Apr 2026, only version; comment with Zenodo DOI 10.5281/zenodo.19665253); HTML at the unversioned URL, header stamp v1 (the versioned URL was rate-limited for this reviewer too) | Authors, date, comment confirmed. Recruitment (62, 25, 2, 1, 22), design, tools, tasks, one-shot check, retest timing 0.8–1.29 weeks, same tasks, incentive phrase, deception, Tables 1–4 in full, the four quoted strings (§4.2 twice, abstract, §7), methods, limitations, funding, IRB number: confirmed. |

## Numbers recomputed

Reviewer script (Python, run with `-I` from a scratch directory outside the
repository; inputs are the values read from the originals above).

| Quantity | Inputs | Recomputed | Brief |
| --- | --- | --- | --- |
| Kazemitabaar completers | 90 − 21; 33 + 36 | 69; 69 | 69 |
| Kazemitabaar unmodified submissions | 503 / 1,015 | 49.56% | 49.6% (text 49%) |
| Kazemitabaar retention authoring gap | 59.1 − 49.8 | 9.3 | 9.3 (text "9.0%") |
| Chen correctness gap | 60 − 25; 35 / 25 | 35 points; +140% | 35 points; +140% |
| Stray sample and weeks | 25 + 14; 105 × 39 | 39; 4,095 | 39; 4,095 |
| Stray users' net lines | (200 − 98) − (188 − 105) | +19 | +19 (text "+16") |
| Stray non-users' net lines | 80 − 40; 70 − 30 | 40; 40 | not in the brief |
| Du false share | 328 / 433 | 75.75% | 75.8% |
| Du type totals | 107 + 29; 139 + 19; 82 + 57 | 136; 158; 139 | 136; 158; 139 |
| Du missed true bugs, LLM4PFA | (1 − recall) × 105 | 26.2; 12.6; 22.0; 14.7 | 26; 13; 22; 15 |
| Du machine versus interview time | 600 / 58.3; 1,200 / 12.6 | 10.3×; 95.2× | 10× to 95× |
| Crupi overlap | 45 / 447; 103 / 447 | 10.07%; 23.04% | 10.1%; 23.0% |
| Crupi sampled extra comments | 115, 68, 86 over 269 | 42.75%; 25.28%; 31.97% | 42.8%; 25.3%; 32.0% |
| Crupi other | 142 / 179; 739 − 447; 99 / 447; 34 + 44 + 8 | 79.3%; 292; 22.1%; 86 | same |
| Armesto Table 3, all five rows | per-project stage weeks, tasks, issues, coverage (Tables 6–8); 5 × headcount or SEE × weeks | weeks 36.0 / 28.6 / 26.4 / 13.8 / 9.3; raw 1,080 / 715 / 660 / 345 / 232.5; SEE 1,080 / 429 / 396 / 207 / 139.5; load 8.03 / 8.63 / 8.17 / 4.19 / 2.09; coverage 77.0 / 52.6 / 57.6 / 83.4 / 90.5 | same |
| Armesto contrasts | 36.0 / 9.3; 28.6 / 9.3; load and coverage from totals | 3.87×; 3.08×; −74.0%; −75.8%; +13.44; +37.9 points | 3.87×; 3.08×; −74.0%; −75.8%; +13.4; +37.9 |
| Armesto effort and sensitivity | 232.5 / 1,080; 139.5 / 1,080; w = 0.25 … 1.00 | −78.5%; −87.1%; 91.4% … 78.5% | same |
| Armesto containment | 1 − 122 / 251 | 51.4% | 51.4% |
| Armesto absolute validation issues | sums of Tables 6–8 | 257 / 505 / 478 / 245 / 122 on 3,200 / 5,850 tasks | not in the brief (correction 9) |
| Gardella decrement | −4.79 − 14.09 | −18.88 | −18.88 |

Not reproducible: every test statistic and model estimate (no microdata).
Unrounded coverage gives +13.44 points, so the paper's "+13.4" is right and the
brief's note that 90.5 − 77.0 = 13.5 is a rounding effect is right.

## Per-source findings

**P-2023-03 — Kazemitabaar et al.** Citation, versions, DOI, design, sample and every
number in "Directly observed findings" match the v2 text. Null and favourable
results are both present, and the repository interpretation ("counters a universal
claim … does not establish equivalence") is fair. Three defects:

- *Quote cut so that its meaning changes (correction 1).* The brief quotes the abstract as "learners with higher Scratch pre-test scores performed significantly better on retention post-tests". The sentence continues "if they had prior access to Codex". As cut, it reads as a statement about prior competency alone; the source's claim is a Codex-by-competency result (§5.3: the Codex-High group "performed significantly better than the Baseline-High group on multiple measures during the retention post-tests"; subgroups of 16 to 18; statistics in Figure 10 only).
- *Unsupported statement (correction 2).* The ALT-5 row says "grading by the first authors". §4.4 says "two independent researchers graded each submitted solution" and reports full agreement on 79% of submissions; it does not name the graders or say whether correctness grading was blind. The experimenters who assisted learners were the first three authors (§4.1).
- *Omitted results under a heading that promises every summary result (correction 3).* Retention multiple-choice subtopics favour Codex (loops 40.6% versus 24.7%, p = .04; arrays 30.9% versus 16.7%, p = .047); immediate multiple-choice loops 50.2% versus 33.8%, p = .041, which the paper treats as not significant; retention modification errors 0.81 versus 0.57, p = .229. These are small, but they are the same kind of detail the brief reports for the adverse authoring-error result.

**P-2025-13 — Chen et al.** Citation, design, the correctness sentence and its
"respectively" ambiguity, effort values, Table 2, quotes, affiliations and limits are
right. The brief's handling of the 25% / 60% order is sound: the paper's claim and
the RQ1 findings box ("agents improve the task correctness rate") fix the reading.
Two defects:

- *Omitted adverse result (correction 4).* §5.1 and Table 3: "OpenHands is perceived as being significantly more competent than other human programmers (F1; p = 0.002), study participants would still often prefer to use GitHub Copilot (F2; p = 0.04)". The brief says "Every summary result of §4–§5" and omits both. The F2 item is worded in opposite directions in Table 3 and Appendix C; the prose gives the reading.
- *Omitted restriction (correction 4a).* The effort comparison (25.1 versus 12.5 minutes) covers only correct solutions (Figure 4 caption: "user effort spent to build a correct solution (i.e., excluding incomplete or incorrect solutions)"). With 25% and 60% correct, the two means come from different and small subsets of the 20 participants. The brief's "took less of their own time" and the registry's "cut user effort" need this bound.

Observations: Appendix B states the "agent could not solve it alone" selection for
the data-analysis and bug-fix tasks only, not the feature tasks; data-analysis
tasks "were only completed by participants when they had access to agents" (§4.1),
a favourable detail not in the brief.

**P-2025-14 — Stray et al.** Citation, venue fields, sample, data, tests, the null
result, the pre-existing difference, the +16 versus +19 note, correlations, funding
and the overlap with earlier NAV papers are right. Card rows are restrained (H0-A
and H0-B `Context`). Two defects:

- *A favourable null reported without its basis (correction 5).* The brief's "Code quality (null)" bullet quotes the sentence exactly, but the source's only support is the next sentence, "The structural metrics (e.g., function complexity, average module size) remained virtually unchanged and showed no significant differences between users and non-users". The method section describes no collection of such metrics, and no value or test is given. The brief should say so; as written it presents an undocumented statement as a measured null.
- *Comparator values omitted (correction 6).* Non-users added about 80 and deleted about 40 lines per week before the launch and showed "a small decline in both additions (70) and deletions (30)" after (signs lost in the conversion). The brief gives the users' change without the comparison group's.

Observations: the before/after comparison for users is reported as "no
statistically significant difference" without naming a test (the Mann–Whitney tests
compare users with non-users); the six activity metrics are never listed; §5 says
many users "showed a decline in average weekly activity levels" over the two
years. The ALT-5 `Supports (within scope)` row is supported by §4.1 and §5.1.

**P-2026-07 — Du et al.** Citation, dataset, every table value, quotes, the
interview basis of the manual time, the unmeasured 10 → 3 minutes claim, the
§4.3.2 overstatement (basic prompting accuracy 0.40 is below Devign's 0.44:
confirmed), conflicts and LLM4PFA authorship are right. One defect:

- *Range attached to the wrong set (correction 7).* The TST-2 row says "Hybrid filtering eliminated 94–98% of false alarms (Table 2) … recall 0.75–0.88", and the registry row says "hybrid LLM filtering removed 94–98% of false alarms with recall 0.75–0.88". In Table 2 those are LLM4PFA's values. The two hybrid techniques together span FPR_R 0.84–0.98 and recall 0.65–0.88 (LLM4SA 0.84–0.96 and 0.65–0.86), as the brief's own findings bullet shows. The abstract's wording is the source's; the brief's "(Table 2)" attribution is not.

Observations: standalone chain-of-thought prompting reaches recall 0.94 (Claude)
and 0.90 (DeepSeek) at FPR_R 0.25 and 0.24, so the recall-versus-reduction
trade-off runs both ways; §5.1.1 adds that LLM methods "can feasibly replace at
least one round of manual review", an author interpretation worth recording; the
paper's reference list names different model versions from the text.

**P-2026-08 — Crupi et al.** No discrepancy. Citation, counts, quotes, the §4.2
experiment, the targeted prompts and funding are right; the 42.8% versus "∼40%"
note is right (§4.1 prints "115 (43%)"; §4.2 says "we estimate ∼40%"). The
REV-2 `Mixed` and ALT-1 `Weakens (within scope)` rows follow from the overlap
result and are bounded by "human comments are the reference, not ground truth".
Observations: (a) the arXiv abstract gives the ratio the brief did not confirm,
about 2.4 times as many recommended changes as human reviewers; (b) the paper
gives no PR date range or query date and does not discuss training-data exposure,
so "2024-era model" is the brief's inference from "ChatGPT-4 Turbo"; (c) "We
expect ChatGPT to increase the review cost rather than reducing it" is a paragraph
heading; the paragraph adds "by no means this is guaranteed to be a losing game",
which the brief paraphrases correctly.

**P-2026-09 — Armesto and Kolb.** Every table value and all nine quotes are right,
and Table 3 recomputes exactly from the per-project tables. The brief's cautions
(vendor authors, recall, no provenance matrix, modelled effort, not causal) are
right. Two defects:

- *Provenance of the comparison is not stated in the source, and the brief does not say so (correction 8).* The paper never states that any of the three programs was delivered by a traditional team, or that a program was executed again under each platform version. It says only that the benchmark "was compiled retrospectively from engineering records and practitioner recall", that "The versions are not independent replications" and that the source "did not contain a cell-level provenance matrix". The brief's design paragraph ("Five configurations … 15 project-version cells") reads as if 15 deliveries were observed. The H0-B row rests on the V1/V2-versus-traditional contrast, so this limit belongs in the row.
- *Absolute counts omitted (correction 9).* Task counts rise from 3,200 (traditional) to 5,850 (V1–V4), so the per-100-task issue load moves with the denominator. In absolute terms validation issues were 257 (traditional), 505 (V1), 478 (V2), 245 (V3) and 122 (V4): V1 and V2 nearly doubled them (+96%, +86%), V3 is about level (−5%) and V4 is −53%, not −74%. The brief quotes the §6 granularity sentence but reports only normalized loads; both should be shown, since the normalized figures understate the V1/V2 result and overstate the V4 one.

Observation: every cell is a round value (for example V4 issues are exactly half of
V3 in two of three projects), which fits recall-based reconstruction.

**P-2026-10 — Gardella et al.** No discrepancy. Citation, recruitment, design,
all four tables, quotes, funding and IRB are right. The brief's central points —
the comparator is a human pair, the retest reused the same tasks, the absolute
retest difference is not significant (p_adj = .529), the decrement is marginal
(p_adj = .054) and equals the absolute coefficient minus the Session 1 coefficient
— are accurate and are the right corrective to the paper's title. HUM-1 `Mixed
(imprecise)` is not overclaimed. Observations: Figure 1 shows eight counterbalancing
possibilities while the procedure text says "four possible design permutations";
the bonus was $10.

## AC-2 mappings

Every card ID named in the seven briefs exists in
`report/appendices/mechanism-hypotheses.md` (H0-A, H0-B, H0-R, ALT-1, ALT-2, ALT-3,
ALT-5, ALT-6a, ALT-6b, COD-1, REV-2, TST-2, HUM-1, HUM-2, BAL-1).
`git diff origin/main HEAD -- report/ protocols/ README.md GLOSSARY.md DOCTRINE.md TERMINOLOGY_AND_ATTRIBUTION.md`
is empty.

| Brief | Verdict on directions |
| --- | --- |
| P-2023-03 | HUM-1 `Weakens (within scope, imprecise)` is defensible and carries its counter-detail. ALT-1 `Partly consistent` uses a label with Batch A precedent. ALT-5 row needs correction 2. |
| P-2025-13 | COD-1 `Context` and ALT-1 `Supports (weak, bounded)` are defensible. After corrections 4 and 4a the ALT-1 row should carry the correct-solutions bound and the HUM-1 or ALT-6a row may cite the Copilot preference. |
| P-2025-14 | ALT-5 `Supports (within scope)`; all others `Context`. Not overclaimed. |
| P-2026-07 | TST-2 `Supports (narrow, bounded)` is defensible because the row states the lost recall and the unmeasured human effort; fix the range (correction 7). |
| P-2026-08 | REV-2 `Mixed`, ALT-1 `Weakens (within scope)`, ALT-6b `Context`: supported by the pages read. |
| P-2026-09 | H0-R, BAL-1, ALT-2, ALT-5, ALT-6a all `Context`: right. H0-B `Supports (weak, descriptive)` is the one direction in this part that leans on the source more than its provenance allows; it is acceptable only with the correction 8 limit stated in the row, and `Context (consistent pattern)` would also fit. |
| P-2026-10 | HUM-1 `Mixed (imprecise)`; others `Context`. Not overclaimed. |

## Judgment calls in the implementation record (this part)

| Call | Verdict |
| --- | --- |
| Classification and IDs (1) | Accepted. All seven are primary empirical research; IDs follow first-submission order within year (P-2025-13 July, P-2025-14 September; P-2026-07 to P-2026-10 January to April). |
| `Reviewed brief` for all (2) | Accepted for these seven: each full text was readable. |
| Current use (4) | Confirmed by search: `REFERENCES.md` only. |
| Pre-review states and placeholder (5, 6) | Consistent with the status model; each brief says no review had taken place. |
| Directions vocabulary (7) | Accepted, with the notes above. |
| Quotes in context (8), D09 human pair | Confirmed for P-2026-10. Not met for the P-2023-03 abstract quote (correction 1). |
| Differences from #111 (D09, D14, D15, D19, D20, D21, D24) | Each confirmed against the original. |

## Integration audit and the proposed state

Repository-wide search by this reviewer (`git grep` over tracked files outside the
generated RI file) for the seven IDs, arXiv numbers, authors, tools and
organizations (Kazemitabaar, Neubig, OpenHands, All Hands, Stray, Wivestad, NAV IT,
LLM4PFA, BkCheck, Tencent, Crupi, Tufano, Bavota, Armesto, Taller, Chiron, Gardella,
Prather, "Fast and Forgettable").

- Uses found: the new registry, index and bibliography rows; the changelog, handoff, work record and implementation record; the dependence note in the P-2026-14 brief (Valerie Chen); the #111 search and candidate records. This matches trace row T153B-1.
- No use in `report/`, `README.md`, `protocols/`, `GLOSSARY.md`, `DOCTRINE.md` or `TERMINOLOGY_AND_ATTRIBUTION.md`. "No protocol change" is right for all seven.
- Registry and bibliography rows match the briefs, except the P-2026-07 registry row (correction 7) and, after correction 4a, the P-2025-13 row's "cut user effort".
- Independence statements checked: P-2025-13 and P-2026-14 share Valerie Chen (confirmed from both author lists); P-2025-14 overlaps earlier NAV papers (the paper says "Some findings from the surveys and interviews have been reported previously"); P-2026-07 evaluates the authors' own LLM4PFA (confirmed from the reference list); P-2026-09 authors hold executive roles at the platform developer (§7 confirmed).
- The audit is complete for the seven as the repository stands. It is not sufficient for `Verified` on this head because corrections are open.
- Date: 2026-11-29 is permissible as `Last verified` only for a head confirmed on 2026-11-29.

## Shared files

- `CHANGELOG.md`: accurate, except that "every summary result including favourable and null ones" is not yet true for P-2023-03, P-2025-13 and P-2025-14 (corrections 3, 4, 6).
- `governance/memory.md`: accurate (13 registered, D11 already P-2024-03, review pending).
- Work record: `independent_review = "Corrections required"` as a placeholder is consistent with the status model; after this review the same value is also the reviewer's outcome for this part.
- Implementation record: the per-source table, the #111 differences and the recomputed numbers for D09, D14, D15, D19, D20, D21 and D24 are accurate. The record and all 13 briefs name the future review record as `issue-153-2026-11-29-batch-b-independent-review.md`; this review is recorded in parts under other names. The briefs cannot be changed by a record-only commit, so the pointer should be fixed in the correction commit, or a record with that name should link the parts.

## Checks run

All commands ran at head `37153f9` with `PYTHONDONTWRITEBYTECODE=1`. The working
tree was clean before the review and holds only this record after it. Tracked
bytecode: 0.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh at `37153f9`; stale once this record is added |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` | Failed with one issue, the expected one: Verified transition for the 13 IDs requires work record `independent_review = "Confirmed"` |
| Main-policy gate: `git archive origin/main` unpacked in a scratch directory, its `tools.repository_gate` run with the candidate as `--candidate-root` and `--repo` | Same single expected failure |
| `gh api …/branches/main` | `main` is `e1cff0d`; the head contains it |

## Corrections required

1. **`evidence/primary/2023-kazemitabaar-novice-code-generators.md`, "Directly observed findings", "Prior competency" bullet.** Complete the quote and name the comparison: learners with higher Scratch pre-test scores "performed significantly better on retention post-tests, if they had prior access to Codex" (abstract); §5.3: the Codex-High group (n = 16) outperformed the Baseline-High group (n = 18) "on multiple measures during the retention post-tests", low-pre-test groups were similar except on training authoring; exploratory; statistics in Figure 10 only.
2. **Same file, card table, ALT-5 row.** Replace "grading by the first authors" with what §4.4 says: two independent researchers graded each submission (full agreement on 79%); the graders are not named and blinding of correctness grading is not stated. "Experimenter assistance" may stay (the first three authors, §4.1).
3. **Same file, "Directly observed findings".** Add the omitted subtopic and error results (retention multiple-choice loops p = .04 and arrays p = .047, favouring Codex; immediate multiple-choice loops p = .041, treated by the paper as not significant; retention modification errors p = .229), or change the heading so it does not claim every summary result.
4. **`evidence/primary/2025-chen-agent-vs-copilot.md`, "Directly observed findings".** Add the §5.1 / Table 3 result: OpenHands rated more competent than a human programmer (F1, p = 0.002) while participants "would still often prefer to use GitHub Copilot" (F2, p = 0.04); note that the F2 item is worded in opposite directions in Table 3 and Appendix C. Reflect it in the repository interpretation.
4a. **Same file, "User effort" bullet, "Derived calculations", repository interpretation and ALT-1 row; `evidence/SOURCES.md` P-2025-13 row.** State that user effort was measured only for correctly completed solutions (Figure 4 caption), so the 25.1 and 12.5 minute means come from different subsets (25% and 60% of sessions). Qualify "took less of their own time" and "cut user effort" accordingly.
5. **`evidence/primary/2025-stray-nav-copilot-longitudinal.md`, "Code quality (null)" bullet and "What the source does not establish".** Add that the statement rests on "structural metrics (e.g., function complexity, average module size)" said to be "virtually unchanged", that the method section describes no collection of these metrics and that no value or test is reported. Do not label it a measured null.
6. **Same file, "Small volume shifts" bullet.** Add the non-users' values: about 80 additions and 40 deletions per week before, "a small decline in both additions (70) and deletions (30)" after (signs lost in the HTML conversion; mark as extracted).
7. **`evidence/primary/2026-du-llm-static-false-positives.md`, TST-2 row; `evidence/SOURCES.md` P-2026-07 row.** Attribute "94–98% … recall 0.75–0.88" to LLM4PFA, or give the range for both hybrid techniques (FPR_R 0.84–0.98, recall 0.65–0.88). Keep the abstract quote as the source's wording.
8. **`evidence/primary/2026-armesto-orchestrated-delivery.md`, "Research question, design and population", "Limitations" and the H0-B row.** State that the paper does not say whether any program was actually delivered by a traditional team or re-executed under each version; the 15 cells are a retrospective benchmark from records and recall with no cell-level provenance. Carry this limit into the H0-B row; if the author keeps "Supports (weak, descriptive)", the row must say that the baseline's provenance is unstated.
9. **Same file, "Directly observed and modelled findings" and "Derived calculations".** Add task counts (3,200 traditional; 5,850 for V1–V4) and absolute validation issues (257 / 505 / 478 / 245 / 122), with the absolute changes from the baseline (V1 +96%, V2 +86%, V3 −5%, V4 −53%) beside the per-100-task loads.

Then align `CHANGELOG.md` if its "every summary result" bullet changes, fix the
review-record pointer noted under [Shared files](#shared-files), and rebuild RI.
After these, the new head needs a repeat independent review before any `Verified`
state stands; the proposed date must equal the date of that review.

## Observations

Not blocking; for the author or the C1–C4 matrix owners.

- P-2025-13: task-selection statement covers two of three task types; data-analysis tasks were completed only with the agent.
- P-2025-14: no test is named for the users' before/after comparison; the six activity metrics are not listed in the paper.
- P-2026-07: standalone prompting can exceed the 90% recall threshold at much lower false-alarm reduction; the "replace at least one round of manual review" interpretation is not in the brief.
- P-2026-08: the abstract's ∼2.4× ratio is on the arXiv abstract page; "2024-era model" is an inference.
- P-2026-09: round cell values; the arXiv comment field was not confirmed by this reviewer.
- P-2026-10: eight versus four counterbalancing permutations in the paper; $10 bonus.
- Access: every original in this part was read through a text conversion and a helper model. Quotes were confirmed as exact strings with context, not byte-compared, as in the author's record.
