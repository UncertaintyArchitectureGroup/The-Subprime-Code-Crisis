# Issue #177 AC-4 (HUM-3 Flow E search): Independent Search Review, part A (primary arm, merged register, discovery report)

- Reviewer model ID: `claude-sonnet-5-5`. Session: separate, clean, no access to the authors' notes. Role: `independent-reviewer`.
- Date: 2026-12-21. Reviewed head `24d8ba4`, base `b6f728d`, worktree `/tmp/rv177`.
- Authors: strategy, merging and discovery report by `claude-fable-5-2`. Primary arm (H01–H42, Q01–Q51) by `claude-opus-5-5`. Disconfirmation arm (F01–F18, D01–D42) by `claude-sonnet-5-5`.
- Same-model disclosure: the disconfirmation arm ran on my model, in a separate session. I did not review that arm. The merged register contains its text (13 `second_arm` blocks and the 5 F-only records F07, F11, F12, F13, F16). I read it only for merge checks. I do not confirm it.
- Statements about the maintainer's decisions in the assignment are the author's unverified statements. I could not check them.

## Outcome: Corrections required

I found five material defects. Two of them are omitted Tier A works that bear directly on parts 1 to 3. I rerun-searched only through the channels open to me (see Limits). I give no verdict on HUM-3, and Flow E assigns none.

## Start-of-work declaration

- Active issue: #177, AC-4. Live plan: #143. Maintainer approval of scope: not verified (author's statement only).
- Role: `independent-reviewer`, role-scoped reading.
- Primary flow: Flow E, Independent Search Review (`governance/evidence-discovery.md` section 14).
- Files in scope: the six files under `governance/reviews/issue-177-2026-12-21-hum3-*` (strategy, queries, candidates, discovery report, both arm reports).
- Source IDs: none changes state. I looked at P-2024-07 (H28 pointer) and the registered P-2026-12, P-2026-08, P-2025-03 for duplication.
- Evidence review: No. Integration audit: No. Content synchronization assessment: not required, because this review is read-only and changes no repository file.
- Independent reviewer available: yes (me). Substantive-change discussion potentially required: Yes (maintainer to weigh the review split and the deviation in finding 12).
- Playbooks read: `evidence-discovery.md`, `independent-review.md`, `templates.md` (the two named sections).

## What I read in full

I read every mandatory item in full, with no partial reads.

- `AGENTS.md` (512 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md` and the skills `independent-review`, `evidence-scout`, `validator-pitfalls`.
- `governance/independent-review.md`, `governance/evidence-discovery.md`.
- `governance/templates.md`: the sections *Search Strategy comparison fields* and *Candidate Register*, plus lines 1–25 (the start-of-work template).
- `research/hypotheses/HUM-3/card.md`, the strategy, the discovery report and both arm reports.
- All 51 primary-arm query entries and all arm `notes` in the query log.
- All 47 candidate records, every field, printed by script, including every `second_arm` block.
- `evidence/SOURCES.md` was used for duplicate checks only: the full-text substring and ID matches, and the ID/citation columns. It was not read linearly.
- I did not read the author-side files under `/tmp/s177` (scout/falsifier raw outputs, `merge.py`, task prompts) other than my assignment. That keeps me independent, and it is why finding 5 cannot be checked against the raw arm files.

## Own queries (all 2026-12-21)

**General web index (WebSearch): not available in my tool set.** I could not do the "at least eight queries in the general web index" required by section 14. My omission search is therefore a lower bound. This must go to the maintainer.

**Channel 1: arXiv.org's own search (arXiv-restricted).** About 48 queries, run by `/tmp/revA_scripts/axs.py`. Result counts are in brackets.

*Family 1*
- "review burden AI pull requests maintainers" [1]
- "code review workload AI agents pull requests" [3]
- "reviewer load AI-generated code review time" [4]
- "pull request size AI coding agents" [13]
- "review capacity AI generated code maintainers burden" [2]
- "AI-generated code review effort maintainers survey open source" [1]
- "agentic pull requests larger changes review" [5]
- "AI-authored pull requests review latency larger" [0]
- "reviewer capacity bottleneck AI code generation empirical" [0]
- "Heilman dose-response AI coding" [1]
- "dose-response AI assistance developers review" [0]
- "Kumar code review LLM ASE 2025 human" [0]

*Family 2 and Tier B*
- "code review change size defect detection" [3]
- "code review rate inspection effectiveness" [7]
- "reviewer workload code review quality" [21]
- "small pull requests code review" [22]
- "code review replication study defects" [9]
- "review fatigue code review AI-generated" [1]
- "cognitive load code review" [24]

*Family 3 and 4*
- "comprehension AI generated code developers experiment" [25]
- "developers verify AI generated code time" [25]
- "automation bias code review" [25]
- "reviewer attention AI generated code" [25]
- "knowledge transfer code review AI" [10]
- "program comprehension AI assistant delayed test retention" [0]

*Family 5, null and contrary searches*
- "AI-assisted code review defect detection experiment developers" [0]
- "AI code review tool randomized controlled trial developers" [0]
- "LLM generated pull request description reviewers experiment" [0]
- "pull request description generation LLM reviewers" [4]
- "automated code review LLM industrial deployment reviewer time" [3]
- "AI generated code reviewers miss defects experiment" [1]
- "LLM code review human reviewers experiment detection bugs" [1]
- "AI assisted code review controlled experiment" [19]
- "code review time AI assistant no difference" [11]
- "LLM code review deployment bugs found production developers" [0]
- "AI reviewer industrial case study developers time saved review" [0]
- "review comment usefulness LLM human study industrial" [1]

*Non-review handoffs*
- "AI generated requirements review human effort" [22]
- "requirements engineers LLM generated review experiment" [24]
- "LLM requirements elicitation user stories practitioners evaluation industrial" [0]
- "design review LLM architects experiment" [0]
- "architecture decision records LLM practitioners study" [0]
- "LLM generated test cases testers review effort" [0]
- "test generation LLM tester effort industrial study" [0]
- "on-call incident AI generated changes operators" [1]
- "incident response LLM on-call engineers study" [1]
- "Copilot pull requests review time field" [0]

**Channel 2: publisher volume listing.** The ESEM 2026 volume at drops.dagstuhl.de (`LIPIcs-volume-394`, 97 papers), filtered by keyword and then opened.

**Channel 3: abstract pages and publisher pages.** arXiv abstract pages, and WebFetch of publisher or author copies for the originals.

**What the reruns found.**

- Routine hits (H02, H03, H09, H24, H06, H12, H13, H14, H34, H38 and others) were already in the register.
- Not in the register, and not in either arm's "opened but not entered" lists:
  - `2605.30208` Meta, "Automating Low-Risk Code Review at Meta: RADAR…".
  - ESEM 2026 article 93 (`10.4230/LIPIcs.ESEM.2026.93`), Mockus, Rigby, Stewart, Maddila, Nagappan (Meta). I found it only through the publisher channel.
  - `2609.06213`, Yu, Liu, Zhang (companion to H03).
  - `2607.24601`, XAI in AI-assisted code review.
  - `2609.29172`, AI-assisted remediation saturating CI and reviewer attention.
  - ESEM 2026 articles 90 and 9, and `2610.37888`, `2611.23286`, `2606.06752`, `2609.04207`, `2606.00438`. These are lower relevance (see finding 1).
- Non-review handoffs (requirements, design, test, operation): nothing with a human-receiver measure turned up. This is consistent with the report's gap table. It is an arXiv/ESEM-only result, not a proof of absence.

**Sample of the primary arm's unlisted abstracts.** I opened 9 of the ~55 and judged each.

| Abstract | Judgement |
| --- | --- |
| `2610.15567`, `2604.00917`, `2603.13724`, `2602.17084`, `2605.22534`, `2602.00164` | Omission sound (repository size, churn, test generation, description style, merge reasons, unmerged fixes: not the card's question). |
| `2606.01969` (= ESEM 89) | Omission sound: participatory design, context only. |
| `2601.00753`, `2602.19441` | Borderline. Both relate patch size or change size to review effort or merge in agent PRs. They are comparable to H06, which was entered as context only. Omission defensible but inconsistent. Non-material. |

I also opened `2606.00438` (Heilman et al.), a lead the primary arm saw in a reference list and did not open. It reports per-author output only, so it is context. Non-material.

## Originals opened

I used these tools for the originals, and the number checks below rest on them.

- **Full PDF, read with `pdftotext`:**
  - H01 (`2611.22793`), H02 (ESEM 2026.67), H03 (`2606.22721`).
  - H21 (`2511.02922`, plus the arXiv version history), H27 (ESEM 2026.91), H37 (ESEM 2026.26).
  - The omitted `2605.30208`, `2607.24601`, ESEM 2026.93, ESEM 2026.90 and ESEM 2026.9.
  - H20 as arXiv HTML v5.
- **WebFetch stored copy, because the host refused `curl`:**
  - H16 (`sscalabrino.github.io`), H28 (`conference.nber.org`).
  - H29 (`plg.uwaterloo.ca`), H30 (`rebels.cs.uwaterloo.ca`).
  - H32 (Springer), H40 (SMU InK).
  - These are summaries by the fetch tool, not the PDFs. I treat them as confirmations, not as the original.
- **arXiv abstract pages:**
  - H04–H12, H13, H14, H15, H17, H18, H19, H22, H23, H24, H25, H26.
  - H31, H33, H34, H35 (including version history), H36, H38.
- **Not opened:**
  - H41 and H42. Hosts were refused, and I did not work around them. They stay unresolved, not validated. Hold is sound.
  - H39 beyond the primary arm's own record. I opened no copy.
- `tools/claim_check.py` (E7): not checked. No brief is in scope.

**Number checks.** All of these matched:
- H01: 3,937 repositories; 14% more comments per PR and 10% more PRs; additions −14.1%, files −33.8%, commits −15.9%; HR 1.042 and 0.785.
- H02: Table 4 and Table 2, p-values, 669/103/228/148, MAISA funding.
- H03: 30.1→36.8%, +14.5 pp, 3.9→13.5 h, −22%, p = 0.0014.
- H16: 69 participants, OR 0.58 [0.38, 0.91], −5.95 pp, subgroup OR 0.55 [0.17, 1.79], 14 vs 11 min.
- H21: v1 4 Nov 2025, v2 11 May 2026, v3 27 Sep 2026; p = 0.59; 4.7×; n = 15.
- H20: 22.4%, 53.2%, 15.21 s and 3.25 s.
- H29: Table IIIa coefficients, 15,188 of 28,127 (54%).
- H30: coverage significant in two releases, no-discussion in three, 0.71, 200 lines/hour in Qt 5.1.0.
- H32: 12.5%, 7.53%, 2.41%; 67 of 70 participants.
- H37: 2.6×, ρ 0.43–0.61, 33.5%, 29,580/401,256.
- H27: the quotes in the record, but see finding 8.

## Commands and results (copy of the worktree in `/tmp/revA_run/wt`)

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed, exit 0 |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed, exit 0 |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | RI context is fresh, exit 0 |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | Ran 298 tests, OK |
| Repository Gate | Not run, as instructed |

Strategy freeze: `git diff faf33e2 24d8ba4 -- …strategy.md` shows only the 17-line dated last section was added. The commit time of the strategy is 13:45:57 UTC, and the query log carries dates only. So "before the first query" can be confirmed at the level of the date only.

## Findings by the section 14 questions

**1. Strategy, criteria, comparison fields, stop rule.** The strategy is complete under section 1 and the template.
- It records the question, purpose, channels, query families, comparison fields, rivals, two tiers, inclusion and exclusion, stop rule, blind spots and the dated change.
- By script, queries per family are: F1 9, F2 11, F3 7, F4 5, F5 6, handoffs 8, snowball 5 (primary, 51); F6 24, F7 18 (disconfirmation, 42). Disconfirmation queries by part are P1 11, P2 14, P3 19. All match the report.
- The register holds 47 works: Tier A 32 and Tier B 15. By screening count, Tier A is 28 + 13 = 41 and Tier B is 14 + 5 = 19, which sums to 60. The 60-screening cap was reached, which permits stopping.
- Forward snowballing was done by targeted searches only, as the report says.
- Other deviations are in findings 4, 6 and 7.

**2. Reruns and omissions.** See "Own queries" above, and findings 1 and 4. Non-review handoffs are consistent with the gap table.

**3. Records H01–H42.**
- By script, all 47 records carry every section 12 field. `second_arm` carries 11 keys for each of the 13 pairs.
- No candidate is listed without an opened URL. H41 and H42 are marked "not opened", Held.
- Tier and routing match the counts in the report (Accept 23 A + 10 B, Context 6 A + 3 B, Hold 1 A + 2 B, Reject 2 A).
- Records opened and verified against the original are listed above. No number in the records I opened disagreed with the original, apart from the wording issues in findings 8 to 10.

**4. Duplicates and merging.**
- All 13 pairs are the same work. Titles and identifiers agree. The URL difference in F08/H11, F09/H22 and F14/H35 is DOI versus arXiv.
- Nine pairs have equal routing. The four conflicts (H21, H32, H34, H36) match the report.
- No candidate is registered in `evidence/SOURCES.md`, except H28 (P-2024-07).
- No candidate duplicates the #111, #145 or #147 registers, except H21 (D10 of #111). My first title hit in #147 was a false positive for H08.
- Rule soundness: see finding 4.

**5. Tier B routing.** See findings 4 and 9.

**6. Discovery report.** Counts in sections 1, 3 and 6 recount correctly. Statements that the records do not support are in findings 2 and 3. Gaps are assigned to owners (#177, #146, #147, #148, #149).

**7. Dated change and deviation.** See finding 12.

## Findings

Severity: **material** or **non-material**.

### Material

**1. Omitted Tier A works found by my queries (material).**

*Locations:* `…hum3-candidates.json` (missing records), `…hum3-discovery-report.md` section 3 table, section 4 parts 1 to 3 and section 5.

What I opened, and where each would route:

- **`2605.30208`** (Adams et al., Meta, arXiv 28 May 2026, preprint). Opened and read: PDF, Figure 1, sections 6–7.
  - Observed: "significant lines of code per human landed diff increased by +105.9% year over year, and diffs per developer per month increased by 51%, with 80%+ of that increase attributed to agentic AI assistance". The percentage of diffs reviewed within 24 hours is "dropping".
  - RADAR automated review and landing for eligible low/medium-complexity diffs (535K+ reviewed, 331K+ landed). Revert rate is about 1/3 and production-incident rate about 1/50 of non-RADAR diffs. Time to close fell by over 330% and review wall time by 35% (difference-in-differences). The paper says diffs were not randomly assigned and the outcomes are proxies.
  - It also records a "knowledge transfer" network analysis ("trade-off currently favorable…").
  - Route: **Accept for Flow A**, Tier A. It touches part 1 (size and volume per author up), part 2 (review timeliness down) and part 3 remedies 2 and 4 (automated checks and an AI reviewer, with a later safety outcome and an ownership note). It also contradicts the report's one-sided statement that size did not rise (finding 2).
- **ESEM 2026 article 93** (`10.4230/LIPIcs.ESEM.2026.93`; Mockus, Rigby, Stewart, Maddila, Nagappan; Meta; Software Engineering in Practice track). Opened: full PDF.
  - Data: over 10K developers, 400K diffs, with character-level provenance tracing.
  - Observed: AI code "lands more often in less central code, larger changes, test files". "AI diffs are also larger (more churn, more files)." Higher AI-span fraction goes with about 8% shorter review time after holding size fixed (coefficient −0.08, adjusted R² = 14%). SEV rates are lower. The authors say the review-time and SEV associations are confounded by AI code sitting in less central contexts, and they give them as associations.
  - Route: **Accept for Flow A**, Tier A. It is a null or contrary result on the "wait longer" response and on size, and it states the confound.
- **`2609.06213`** (Yu, Liu, Zhang; arXiv 5 Sep 2026). Opened: abstract.
  - It reuses H03's data (11,429 reviews, 400 repeat reviewers). Approval goes from 30.5% to 36.6%, but four lexical scrutiny features show no monotonic decline (|ρ| ≤ 0.53, p ≥ 0.11). Embedding shifts are detectable.
  - Route: record as a companion of H03's underlying study (same data, same first author). It qualifies H03's "falling comments" reading. Route **Accept for Flow A** together with H03, or **Context only**. It is not independent.
- **Context only, lower relevance, abstract or paper read:**
  - `2607.24601`: 34 participants, explanation level did not significantly affect review time, no detection outcome.
  - `2609.29172`: single case, commit batching and capping files per change relieved CI and reviewer saturation.
  - ESEM 2026.90: 5 interviews on layered supervision.
  - `2610.37888`: grey-literature review.
  - `2611.23286`: 44-practitioner survey.
  - `2606.06752`: small agent PRs at Bloomberg, merge rate only.
  - `2606.00438`: per-author output.

*Exact fix:*

(a) Add records H43 (`2605.30208`), H44 (ESEM 2026.93) and H45 (`2609.06213`) with all section 12 fields. Suggested content, to be completed from the originals:

- H43 `relationship`: "May support part 1 (volume and size per author rise at one firm; share reviewed within 24 h falls) and contextualizes part 3 remedies 2 and 4 (risk-stratified automated review with revert and incident rates as outcomes and a stated knowledge-transfer trade-off); selection of eligible diffs limits it."
- H43 `diagnostic_assessment`: "Observed (Fig. 1, §6): significant lines per human-landed diff +105.9% year over year; diffs per developer per month +51%, over 80% of it attributed to agentic AI; reviewed within 24 h falling; RADAR 535K+ diffs reviewed, 331K+ landed; revert rate about 1/3 and incident rate about 1/50 of non-RADAR diffs; time to close down over 330%; review wall time down 35% (difference-in-differences). Missing: content per reviewer, active checking time, later understanding. Diffs not randomly assigned; low and medium complexity only; vendor-internal. Provisional."
- H44 `relationship`: "May weaken part 2 'wait longer' within its scope and complicates part 1: AI-landed code is concentrated in larger, less central changes; review time is lower; both confounded by context."
- Routing for H43 and H44: `Accept for Flow A`. Routing for H45: as above.
- Funding, conflicts, entity: "Meta Platforms authors; first-party vendor-internal (to be checked in Flow A)."

(b) Add the seven context-only items to the register as `Context only`, or list them in the query log notes with the reason.

(c) Rerun the primary arm's family 1 and 5 queries with a firm name or "knowledge diffusion", and widen the second channel (publisher volume listings such as ESEM, ICSE-SEIP, FSE industry), then check whether other first-party industrial reports were missed.

**2. Statement in the discovery report not supported by the records (material).**

*Location:* discovery report section 4, "Part 1, premise."

*Text:* "Several works report that the size of a change did not rise where counts did (H02 = F01, H03 = F02, H05 = F03), which is the card's own stated weakener for a count-based reading; receivers are not counted in them."

*Problem:* only H05 = F03 records a rise in counts (merged PRs per month ×21 and ×17.9). F01 records "PR count per developer not among the metrics read". H03/F02 reports no count. The sentence also omits works that report larger changes (finding 1) and H28's receiving-side observation.

*Exact replacement:*

> Three works report no rise in the size of a change: H02 = F01 (per-developer PR size, no significant within-subject change, adjusted p = 0.805; difference-in-differences +10.5, adjusted p = 0.053), H03 = F02 (median PR size flat) and H05 = F03 (median size stable while merged PRs per month rose 21 and 17.9 times in two projects). Only H05 = F03 reports a rise in counts; the other two report no counts of changes. H01 reports smaller human PRs (additions −14.1%) with about 10% more PRs per maintainer. H43 (`2605.30208`) and H44 (ESEM 2026.93) report larger changes with AI use at one firm (lines per human-landed diff +105.9%; AI code lands more often in larger changes). H28, an earlier version of registered P-2024-07, reports that treated maintainers review fewer pull requests; the registered brief carries this as a share (about −0.028, §5.3, Figure 5). Only H01 and H28 count receivers, and none computes content per receiver against the checking time available.

**3. Statements in section 4, part 3 not supported by the records (material).**

*Location:* discovery report section 4, "Part 3, remedy."

*Text:* "…shorter review or cycle time in H11 = F08, H22 = F09 and F12, …; against, F07 (…), H23 = F10 (…), H24 and F13 (wrong agent descriptions)."

*Problem:* F12 reports an immediate comprehension gain on short snippets (up to 12% for 87% of participants), not shorter review or cycle time. H24 reports low adoption and incorrect AI suggestions, not wrong agent descriptions (that is F13). "Smaller batches" lacks the Tier B label (see finding 9).

*Exact replacement for the sentence:*

> Smaller batches (Tier B, pre-AI): one experiment with no gain in defects found or understanding (H35 = F14, small sample, not an equivalence result) and a coordination cost for stacked changes (H37). AI summaries and AI tools for the receiver: shorter review or cycle time in H11 = F08 (self-selected adopters) and H22 = F09 (vendor-run), and higher immediate comprehension of short snippets in F12 (the authors' own tool); none has a later detection or understanding outcome, so none shows the absence of a loss. Against: F07 (no time saved and no more high-severity issues found with an AI review aid), H23 = F10 (low acceptance of generated comments), H24 (agent suggestions adopted at a lower rate; over half of unadopted ones incorrect) and F13 (descriptions that misstate the change in 1.7% of PRs, with merge time 3.5 times longer). Automated checks before handoff: Tier B only among the candidates in the register (H38, H39); see H43.

**4. Routing rule set after screening, not recorded in the strategy, and not applied uniformly (material).**

*Locations:* discovery report section 2 (rule and table), the strategy's dated section, `…hum3-candidates.json` H36, H37, H38, H39.

*Problem:* the strategy defines no rule for `Accept for Flow A` against `Context only`. The primary arm used its own rule (receiving or checking side measure, or a remedy tested on an outcome; arm report). The discovery report adds, at merging, a Tier B rule (accept when detection, understanding or checking depth is reported against change size, review rate, load or position, or a remedy is tested on such an outcome; context for elapsed time only). It is applied to four records only. The strategy's dated section says "No … criterion, tier rule or stop rule was changed", which is not complete: the per-arm caps (primary 42 screened and 14 Tier B; disconfirmation 18 and 6) appear in the arm reports only, and extended mode, named as a channel in the strategy, was not used.

Applied across all 15 Tier B works, the stated rule gives these results:

| Record | What it reports | Result under the rule |
| --- | --- | --- |
| H29, H30, H31, H32, H33, H34, H35 | detection or missed defects against load, size, rate, participation or position, or a remedy tested on detection or understanding | accept |
| H36 | elapsed time to merge against size | context (as set) |
| H37 | median merge time ×2.6 and review-activity correlation for chains | the rule's own bar (elapsed time only) points to context; accepted anyway |
| H39 | merged and non-merged PR counts, communication | no detection or checking-depth outcome; the rule points to context; accepted anyway |
| H38 | review probability and comment density after CI automation | arguable ("checking depth" proxy); accepted |

*Exact fix:* choose one and record it.

(a) Re-route H37 and H39 to `Context only` (and update the report's section 3 table, the counts, and the "Part 3" text accordingly: Tier B accept 8, Tier B context 5). Keep H38 only if the reason says that review probability and comment density are accepted as "checking depth".

(b) Or state in the report that the rule was applied only to the four conflicts and that H37, H38 and H39 were not re-tested, with their reason.

In either case, append to the strategy's dated section:

> - **Routing rules set after screening.** The strategy defines no rule for `Accept for Flow A` against `Context only`. The primary arm applied the rule stated in its report; the discovery report adds a Tier B rule for four conflicting records. Both were set after the first query. The arm caps (primary 42 screened, 14 Tier B; disconfirmation 18 screened, 6 Tier B) appear in the arm reports, not in this strategy, and the extended search mode named under Channels was not used (reason: every family returned arXiv-indexed results, per the query log).
> - No query family, inclusion or exclusion criterion, or stop rule was changed.

**5. Statement "Nothing from either arm's record is dropped" cannot be supported by the committed files (material).**

*Location:* discovery report section 2, "…with the disconfirmation arm's whole assessment in the field `second_arm`. Nothing from either arm's record is dropped."

*Problem:*
- In the 13 merged pairs, `second_arm` holds 11 keys (provenance, URL, depth, relevance, relationship, comparison, assessment, inclusion, reason, routing, opened URL).
- The F-only records F07, F11, F12, F13, F16 carry 20 or more keys (research entity, funding, conflicts, scope, external validity, replication, canonical version, underlying study, expected direction, falsifier category).
- If the arm recorded those fields for the 13 works, they were dropped. The arms' own candidate files are not committed, so I cannot check this.

*Exact fix:* commit both raw arm files as `issue-177-2026-12-21-hum3-candidates-arm-primary.json` and `…-arm-disconfirmation.json`, or carry the missing fields into `second_arm`. If neither is done, replace the sentence with:

> The register keeps one record for each such work, under its H identifier, with the disconfirmation arm's relevance, relationship, comparison, assessment, inclusion, reason, routing, provenance and URL in `second_arm`. The disconfirmation arm's research-entity, funding, conflict, scope, external-validity, replication and version fields for these thirteen works are not carried over; the primary arm's values stand.

### Non-material

**6.** *Location:* discovery report section 1, row "Snowballing". *Text:* "Backward: done from reference lists." *Problem:* for family 2 the reference list of H34 was extracted, not those of H29 and H30 (primary arm notes). *Fix:* "Backward: from the reference lists of H01, H04, H02 (family 1), of H22, H35, H11 (family 5) and, for family 2, of H34 only (it contains H29's and H30's references); H29 and H30 were not extracted separately."

**7.** *Location:* discovery report section 6, "Independence" bullet. *Problem:* the list of dependent families is incomplete. *Exact replacement:*

> Several Tier A works use the same public dataset of agent pull requests (H02, H03, H06, H07; H45 reuses H03's data); H09 and H24 share authors; H10 shares authors with the registered P-2026-12; H12 and H13 report one survey; H16 and F07 share authors (Martin-Lopez, Tufano, Bavota), as does the registered P-2026-08 (Crupi, Tufano and Bavota); H04 and F11 share authors (Murphy-Hill, Butler). Tier B works H32, H33, H35 and H42 share authors (Bacchelli's group); H34 and H12/H13 share authors (Rahman, Roy). They are not independent families.

**8.** *Location:* `…hum3-candidates.json`, H27 `relationship`. *Text:* "…POs report extra review effort." *Problem:* in the paper the sentence "requiring additional review effort that partially offsets productivity gains [7, 15]" is the author's citation of prior work, after one PO's example of a generated story with a wrong assumption; the interviews report that POs reviewed all AI stories and developers gave no specific feedback. *Fix:* replace with "POs reviewed all AI-generated stories and revised them; developers gave no specific feedback; the author cites prior work for additional review effort from plausible but incorrect requirements; the receiving developers were not interviewed."

**9.** *Location:* H35, H36, H37, H38, H39 `relationship` (the Tier B boilerplate). *Text:* "Tier B: bears only on the pre-AI baseline of part 2 and on ALT-1; it is never evidence that AI use raised volume or caused a loss." *Problem:* these records also state a relationship to part 3 remedies in the same field, which the boilerplate contradicts. *Fix:* replace the sentence with: "Tier B (pre-AI): bears on the baseline of part 2, on ALT-1 and, for part 3, on the effect of the remedy in non-AI review; it is never evidence about the remedy under AI-assisted volume, and never evidence that AI use raised volume or caused a loss." The report's "Smaller batches" text is fixed in finding 3.

**10.** *Locations:*
- H42 `canonical_url`: it holds a citation, not a URL. Replace with the DOI once a copy is opened, or "no URL established; Empirical Software Engineering 24 (2019) 1762–1798".
- H41 and H42 records do not carry the one-sentence request the strategy requires. Add to `decision_reason`: H41 "Request: please supply the PDF of Kemerer and Paulk 2009, DOI 10.1109/TSE.2009.27, or allow ieeexplore.ieee.org"; H42 "Request: please supply the author PDF of Baum, Schneider and Bacchelli 2019 or allow tobiasbaum.github.io".
- H11 `canonical_url`: arXiv; the publisher DOI is `10.1145/3643773` (as in F08). H22 likewise `10.1145/3786583.3786851`. H35: the citation says 2019 while `canonical_version` says the year is not verified; use "2019 (PeerJ CS, year not verified)".
- H05 `citation.title` is truncated with an ellipsis; give the full arXiv title.

**11.** H13 is a distinct paper from the same 239-person survey as H12 (different findings: "reviewability debt"). `Reject` as a "duplicate" overstates; `Context only`, with a shared `underlying_study`, would keep its findings visible. H28's "for the steward" question is answered: the registered brief already carries the review-share observation (see finding 2).

**12. Dated change and deviation (items 7 of the brief): accurate, with these gaps, non-material for the search but needing a maintainer decision.**
- The strategy's dated change is accurate on `research/models.yaml` (independent-reviewer is `sonnet`, alternate `opus`, `checks_author: true`). The split is recorded with a reason and a date.
- It is a limit, not a cure. The "merged Candidate Register" assigned to me includes sonnet-written text (the 13 `second_arm` blocks and 5 F-only records). So for those, each text is checked by a model that did not run the arm only through part B. The model-diversity check of `independent-review.md` (a human or a model outside the Claude family, once per cluster) is not addressed.
- The deviation in the disconfirmation arm (report section 6) is recorded accurately but incompletely. The arm report says it also read `evidence/SOURCES.md` by ID and source columns only, read the earlier registers only by title, routing and one grep, and did not read the skill files from disk, and it read `AGENTS.md` only to about line 400 of 512.
  - *Fix:* replace the report's bullet with: "The falsifier session read AGENTS.md only to about line 400, did not read DOCTRINE.md, GLOSSARY.md, governance/independent-review.md or evidence/README.md, read evidence/SOURCES.md by ID and source columns only, the earlier registers by title, routing and one grep, and the skill files not from disk (their text was supplied). The role-scoped reading minimum in AGENTS.md was therefore not met."
  - What follows in my judgement: the missing reading does not reach the search results I could test (the 13 pairs and the 5 F-only records are checked in part B). But the arm's output was produced outside the reading rule. The maintainer should accept that explicitly, or have the arm repeated, before any F-only candidate goes to Flow A.

**13.** The query log has dates only, no timestamps. The strategy was committed at 13:45:57 UTC; I could not confirm that no query preceded the commit within the day.

## Limits of this review

- No general-web-index (WebSearch) tool: the section 14 requirement of at least eight reruns in the general web index is not met. The second channel was arXiv.org search plus the ESEM 2026 volume listing, which is arXiv/ESEM-weighted, like the arms. The omissions in finding 1 are a lower bound.
- Refusals not worked around:
  - `curl` refused (HTTP 403 from the proxy): `sscalabrino.github.io`, `conference.nber.org`.
  - Five hosts refused in one probe command: `export.arxiv.org`, `api.openalex.org`, `api.crossref.org`, `html.duckduckgo.com`, `www.bing.com`. I did not retry or work around any of them.
  - I used WebFetch for the first two (stored copies); the result is a summary, not the PDF.
- H29, H30, H32, H40 and H16 are confirmed only through WebFetch summaries, not the PDFs.
- H41 and H42 stay unresolved: not opened.
- I did not recompute numbers from abstracts that the records give only at abstract depth; I compared them with the abstract pages.
- The F-only records (F07, F11, F12, F13, F16) and the F-arm assessments are not confirmed by me.
- The Candidate Register's candidate and query JSON sha256 prefixes at review: candidates `1b9a9898c1cdea14`, queries `5945f537db82282d`.

## Files and scripts used

- Worktree: `/tmp/rv177` (read-only). Validator run copy: `/tmp/revA_run/wt`. Downloads: `/tmp/revA_dl/*` (each in its own directory). Scripts: `/tmp/revA_scripts/axs.py` (arXiv search) and `abs.py` (abstract fetch), `/tmp/pr.py` (record printer).
- Assignment file read: `/tmp/s177/rvA.txt`.
