# Issue #177 AC-4 (HUM-3 Flow E search): Independent Search Review 2, part A2 (merged register, strategy changes, discovery report)

- **Outcome: `Corrections required`.** I found 4 material findings (S-1, S-2, R-3, R-4) and 11 non-material findings (N-1 to N-11).
- Reviewer model ID: **claude-sonnet-5-5**. Date: 2026-12-21. Reviewed head `d1036fd` (branch `issue-177-flow-e-search`), base `b6f728d`. Worktree: `/tmp/rv177c`, clean and detached, never edited. Commands ran in my own copy `/tmp/rv2A2/wt`, made with `git archive d1036fd`.
- Role: `independent-reviewer`. I did not write, search or merge any of this work and had no access to the authors' notes.
- **Same-model disclosure.** I am claude-sonnet-5-5. The disconfirmation arm (D01–D42, F01–F18), review 1 part A and the failed review 2 part A each ran on my model, in separate sessions. I did not review the disconfirmation arm's own records. I read the 13 `second_arm` blocks and the five F-only records (F07, F11, F12, F13, F16) only for merging, routing and report checks.
- Statements about the maintainer's decisions (scope approval, the decision of 2026-11-30, the review split) are the author's unverified statements. This report carries no user authority and edited, committed and posted nothing. Flow E assigns no verdict on HUM-3, and I give none.

## Start-of-work declaration

- Active issue and live master plan: #177, AC-4; #143. Maintainer approval of scope: not verified.
- Role: `independent-reviewer` (role-scoped reading under `AGENTS.md`, *Agent roles and harness*).
- Selected primary flow: Flow E, Independent Search Review (`governance/evidence-discovery.md` §14), round 2, part A2.
- Files in scope: the `governance/reviews/issue-177-2026-12-21-hum3-*` files (strategy, query log, merged candidates, discovery report, arm reports, reviews).
- Source IDs: none changes state. `evidence/SOURCES.md` and the earlier registers were used for deduplication only.
- Evidence review: No. Integration audit: No.
- Content synchronization assessment: not required. This review is read-only and changes no repository file.
- Independent reviewer available: Yes (this session, with the same-model limit above).
- Substantive-change discussion potentially required: Yes (see N-8: the round limit).
- Playbooks read: `evidence-discovery.md`, `independent-review.md`, `templates.md` (the two named sections).

## What I read in full

I read every mandatory item in full, from disk, from first line to last. I read no mandatory item in part.

- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md` and the skills `independent-review`, `evidence-scout`, `validator-pitfalls`.
- `governance/independent-review.md`, `governance/evidence-discovery.md`.
- `governance/templates.md`: lines 1–30 (start-of-work template), and lines 300–365, which contain *Search Strategy comparison fields* and *Candidate Register* in full.
- `research/hypotheses/HUM-3/card.md` (359 lines).
- In `governance/reviews/`:
  - the strategy (241 lines) and the discovery report (326 lines);
  - review 1 part A (360 lines) and review 2 part B (290 lines);
  - review 1 part B: lines 1–70 and 69–365, so the whole file.
- The candidate JSON: for all 59 records, the fields `id`, `tier`, `citation`, `canonical_url`, `relationship`, `inclusion_result`, `decision_reason`, `proposed_routing`, `routing_note`, `arm_proposed_routing`, `corrections` and `diagnostic_assessment`. I printed all 59 to `/tmp/rv2A2/rec.txt` (641 lines) and read that file whole. I also read the `second_arm` blocks of H02, H05, H10, H17, H21, H36 and H35 for the numbers the report cites.
- The query log: the `arms` block (all three arms, notes whole) and the `review_found` block, plus all 121 queries by script.
- Used as needed, not mandatory:
  - the two arm reports (checked for caps, routing rule, reading deviation, E4 lists);
  - the part A review 2 report ("unavailable");
  - the raw candidate files (compared by script);
  - `research/models.yaml`;
  - the registered brief of P-2024-07;
  - the #111 register, for D10.

## Commands and results

All were run in the copy `/tmp/rv2A2/wt`.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Repository Intelligence context is fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | Ran 298 tests, OK |
| Repository Gate | Not run, as instructed |
| `tools/claim_check.py` (E7) | Not checked: no evidence brief is in scope |

Scripts used (`python3 -I`, scripts kept in `/tmp/rv2A2`, not inside the worktree):

- **Field presence.** All 59 records carry every Candidate Register field, and also `screening_depth`, `opened_url`, `search_provenance`, `underlying_study`, `hypothesis_comparison` and `relevance`. Every `search_provenance` carries a date and query IDs, and all of those IDs exist in the log.
- **Routing counts.**
  - Tier A 42, Tier B 17.
  - Accept 33 A + 10 B; Context 7 A + 5 B; Hold 1 A + 2 B; Reject 1 A; Flow C 0.
  - Inclusion result: 55 Included, 3 Held, 1 Excluded.
  - The ID lists in §2 and §3 equal the register exactly.
- **Query log.**
  - 121 queries: primary Q01–Q51 = 51; disconfirmation D01–D42 = 42; correction Q52–Q79 = 28. All dated 2026-12-21.
  - Primary arm by family: F1 9, F2 11, F3 7, F4 5, F5 6, handoffs 8, snowball 5.
  - Disconfirmation arm: family 6 = 24, family 7 = 18.
  - Disconfirmation by part: P1 = 11, P2 = 14, P3 = 19. The 2 queries tagged P1 and P3 are counted in both.
  - Correction round: (a) Q52–Q60, (b) Q61–Q65 including 4 arXiv-listing queries, (c) Q66–Q69 extended mode, (d) remedy 2 Q70–Q72, remedy 5 Q73–Q78, plus Q79.
- **Screenings and works.**
  - Screenings: 42 + 18 = 60 (arms), +11 = 71, +1 = 72.
  - Works: 47 (arms), 58, 59.
  - Tier B works: 15 (arms) + H48 + H53 = 17. Tier B screenings are 14 + 5 = 19, plus 2.
- **Merged pairs.**
  - The 13 pairs are exactly those listed in §2.
  - 9 pairs have equal routing between the arms; 4 differ: H21, H32, H34, H36. `arm_proposed_routing` equals both raw files.
  - Every field of `second_arm` and of the five F-only records equals the raw falsifier file, except the fields named in `corrections`. Every record that differs from its raw arm file carries a `corrections` entry.
- **Deduplication.** No duplicate identifier, DOI or title inside the 59.

## Item 1: findings of earlier reviews

I checked these by exact-substring script where a full replacement text exists. `git diff 24d8ba4 d1036fd` and `git diff 0c946ff d1036fd` were read for §7 and §8.

**Review 1 part A**

| Finding | Status |
| --- | --- |
| A-1 (omitted works) | Applied. H43, H44, H45 are recorded. Context items are in `review_found.part_a`. Part (c) was done as Q52–Q65. H47 and H46 came from part B. |
| A-2 (§4 part 1) | **Applied with a difference**; meaning not changed in substance. The first two sentences are exact, but three things differ from part A's text. (1) Part A's single H43/H44 sentence is split into per-record clauses with the numbers. (2) "H28 … reports that treated maintainers review fewer pull requests; the registered brief carries this as a share" became "concerns maintainers' review activity; the registered brief carries it as a smaller share of their events … (about −0.028)". (3) "Only H01 and H28 count receivers" became "Only H01 measures work per receiving person". The brief (P-2024-07) supports the narrower wording: a share of events, not a count of receivers. The H28 record keeps stale wording (N-7). |
| A-3 (§4 part 3) | **Applied with a difference.** Not applied: the sentence "and a coordination cost for stacked changes (H37)" is dropped (N-2); "Automated checks … Tier B only … see H43" is replaced by a Tier A list; the F13 clause follows B-M10. Everything else is present, including the exact Tier B label. |
| A-4 (routing rule) | Option (a) applied: H37 and H39 → Context only, H38 kept with its reason, all 17 Tier B records carry `routing_note`. The strategy paragraph is copied from part A **verbatim, including the error "four conflicting records"** (S-2). |
| A-5 (folding) | Applied. The raw files are committed and all fields are in `second_arm`. |
| A-6 | Exact. |
| A-7 | Applied with additions (F13, F07, P-2026-08, H45). Incomplete: see N-3. |
| A-8 | Exact (H27). |
| A-9 | Exact for H35–H39. H32 and H34 have the same contradiction and were not covered (N-1). |
| A-10 | Applied: H41/H42 requests and H42 `canonical_url` exact; H11/H22/H35 DOIs applied with a parenthetical added; H05 title. |
| A-11 | Applied. H13 is now Context only with `underlying_study`. |
| A-12 | Exact, plus additions. |
| A-13 | Applied (§6 Timing). |

**Review 1 part B (the items touching report sentences, counts, rules, merging, strategy)**

| Finding | Status |
| --- | --- |
| M1 | Applied exactly in effect. The 13 `second_arm` blocks and five F-only records equal the raw file field by field, except where `corrections` says why. |
| M2 | Superseded by R2-2 (see below). |
| M3 | F12 clause exact. The rest was applied with the A-3 differences and additions. |
| M4 | Part A's text (A-2) was used instead; same intent. |
| M5 | Exact. |
| M6 | Applied with additions. The strategy has the rule text exactly, with "15" changed to 17. Applied to all 17 Tier B records, each with a `routing_note`. |
| M7 | Exact in §4 and §6. H53 is added to the §6 list. |
| M8 | Applied. H46, H47, H45 and H48 are recorded; the §5 row and §4 text are changed with additions. The F16 wording was superseded by R2-4. |
| M9–M12, N1–N5 | Records corrected, with `corrections` entries. |
| M13, N6 | Not applied in the arm report, which is filed as returned. The reason is given in §7. Acceptable. |
| N7 | Applied, merged with A-12. |

**Review 2 part B**

| Finding | Status |
| --- | --- |
| R2-1 | **Exact.** |
| R2-2 | **Exact** (row). The F11 clause matches the reviewer's text. |
| R2-3 | Applied. H54 recorded; the §4 clause is exact. The review's queries and leads are in `review_found.part_b_review_2`. |
| R2-4 | **Exact** for `decision_reason`, `routing_note` and the §2 cell. `replication` is applied; the reviewer's wording ended "…with a shared author; F16 does not cite it", which is the record's text. |
| R2-5 | Applied: `publication_date` is "2026-11-13 (arXiv v1)". |
| R2-N1 | Applied exactly. |
| R2-N2 | Covered by R2-4. §8 does not list it as its own row. |
| R2-N3, R2-N4 | Applied. |
| R2-N5 | Not applied; reason given (elapsed time only, context). |
| R2-N6 | Listed in `review_found`, not recorded as a candidate. |

**§7 and §8 tables against the diffs.** Every row corresponds to an actual change in the files. Two small differences:

- §8 gives R2-N2 no row.
- The strategy's new "After Independent Search Review 2" bullet is not mentioned in §8.

## Item 2: strategy

- `git diff faf33e2 d1036fd -- …strategy.md` shows 1 file changed, 49 insertions, 0 deletions, in a single hunk at `@@ -190,3 +190,52 @@`. Only the dated last section was added; the frozen text above it is unchanged. `faf33e2` is dated 13:45:57 UTC, and the query log has dates only (as the report says).
- Each statement of the section, checked:
  - **Split review.** `research/models.yaml` gives `independent-reviewer: sonnet`, `alternate: opus`, `checks_author: true`. Both models ran an arm, so the header sentence cannot be met. Accurate.
  - **Caps.** Primary 42/14 and disconfirmation 18/6 are in the arm reports. Accurate.
  - **Correction round.** 28 queries, 11 works (H43–H53), 71 screenings, 58 works, 17 Tier B (cap 20). Accurate. After H54: 72 screenings, 59 works, 17 Tier B. Accurate.
  - **Tier B rule.** Text equals the report. Changes H36, H37, H39: accurate. The arms differed on three Tier B works (H32, H34, H36): accurate.
  - **Tier definition against family 5.** The strategy text says Tier B "can bear only on the baseline of part 2 and on ALT-1", and family 5 lists "Tiers A and B, part 3". Accurate.
  - **Extended mode "was not used".** Not accurate (S-1).
  - **"A Tier B rule for four conflicting records".** Not accurate (S-2).

**S-1 (material).** `…strategy.md`, bullet "Routing rules set after screening".

- Text: "…and the extended search mode named under Channels was not used (reason: every family returned arXiv-indexed results, per the query log)."
- Problem: the query log has four extended-mode queries, Q66–Q69 (`channel`: "WebSearch (extended)"), and the strategy's own correction-round bullet says "extended mode for the non-review handoffs". Report §1 correctly says "not used by them" (the arms).
- Exact fix: replace the clause with "and the two arms did not use the extended search mode named under Channels (reason: every family returned arXiv-indexed results, per the query log); the correction round used it for four queries (Q66–Q69)."

**S-2 (material).** Same bullet.

- Text: "the discovery report adds a Tier B rule for four conflicting records".
- Problem: the arms' routings differ for four works, but only three are Tier B (H32, H34, H36). H21 is Tier A and was held for a different reason (D10 of #111). The next bullet says "three Tier B works". The wording came from part A's fix text, which had the same error.
- Exact fix: replace with "the discovery report adds a Tier B rule, written for the three Tier B works on which the arms differed (H32, H34, H36) and later applied to all 17 Tier B records (next bullet); the fourth conflict, H21 (Tier A), is held because it is candidate D10 of #111."

## Item 3: routing of all 59 works

- **Tier B rule and the tier rule.** The Tier B rule is applied to all 17 Tier B records, and each carries a `routing_note`.
  - Accept (10): H29, H30, H31, H32, H33, H34, H35, H38, H48, H53. All report detection, understanding or checking depth against size, rate, load or position, or test a remedy on such an outcome.
  - H38, H48 and H53 depend on a proxy (review probability and comment density; share of useful comments; personal-review yield). Each states so.
  - Context (5): H36, H37, H39, H40, F16. Hold (2): H41, H42, not opened and marked so.
  - The rule is not applied differently to H37 (review-activity correlations: Context) and H38 (review probability and comment density: Accept). The report states this as a judgement. I accept it, as "applied as stated".
  - No Tier B record claims that AI raised volume or caused a loss. See N-1 for a wording issue.
- **Tier A rule.** The rule: accept for a receiving- or checking-side measure or a remedy tested on an outcome; context for output per author only, opinion or self-report without a checking measure, or a descriptive series with no AI exposure.
  - The primary arm's records follow it, except H27 (see R-3).
  - **H21:** Hold because it is D10 of #111 (Held, owner #93, version reconciliation). Verified in the #111 register and search record. The arms differ; `routing_note` and `arm_proposed_routing` say so.
  - **H28:** Reject. P-2024-07 is registered, the record is an earlier version, and it is kept as a pointer. Accurate.
  - **H13:** Context only, shares an `underlying_study` with H12.
  - **H47:** Accept. The `routing_note` states the difference between part A and part B. It measures review time and decision accuracy on the receiving side.
  - **H37 and H39:** Context only, as the strategy and report say.
- **Section 2 and §3 tables.** Recomputed by script: exact (counts and every ID list).

**R-3 (material). Tier A rule not followed by H27 and F11, and not recorded as an exception.**

- Locations: H27 and F11 `proposed_routing`; discovery report §2, last paragraph ("For Tier A the primary arm's rule stands").
- Problem:
  - The recorded rule says: context when the work reports "opinion or self-report without a checking measure".
  - H27 is eight PO interviews at one firm; the record says "Qualitative, one firm, receiver not interviewed directly" and "no volume measure".
  - F11 is a survey and interviews with "All measures self-reported; correlation, no comparator".
  - Both are Accept. H12, H13 and H26 (surveys, self-report) are Context only. H06 (review comments and open time for agent users, no non-AI comparator) is Context only too.
  - H27's `decision_reason` ("Fills the requirements-handoff gap") is a reason the rule does not allow. No `routing_note` exists on either record, and the report says the rule stands.
- Exact fix (keep the routing, record the exceptions):
  - Add `routing_note` to H27: "Tier A rule (discovery report section 2): interviews and self-report without a checking measure go to Context only. H27 is kept as Accept for Flow A as the only study found at the requirements handoff, a documented exception that the steward may reverse to Context only; the receiving developers were not interviewed."
  - Add `routing_note` to F11: "Tier A rule (discovery report section 2): a survey with self-reported outcomes and no checking measure goes to Context only (as H12, H13, H26). F11 is kept as Accept for Flow A because it tests AI review use (remedy 4) against reported difficulty keeping up with pull-request volume and reports the burden premise at a large firm; the steward may reverse it to Context only."
  - Add `routing_note` to H06: "Tier A rule: kept as Context only because the contrast is author experience among agent users, with no non-AI comparator, although review comments and open time are receiving-side outcomes."
  - Append to §2 after the Tier A paragraph: "Two Tier A records depart from that rule and carry the reason in `routing_note`: H27 (the only requirements-handoff study; interviews) and F11 (a survey with self-reported outcomes that tests AI review use against reported difficulty). H06 is Context only because it has no non-AI comparator."
- Alternative fix: route H27 and F11 to Context only. Then Tier A Accept is 31 and Context is 9, the accepted total is 41 (not 43), and the §3 table, the "Forty-three" sentence and the §4 text for H27 and F11 change.

## Item 4: deduplication

- **Within the 59.** No two records share an arXiv ID, DOI or title. Six records have no ID in their URL (H27, H29, H30, H42, F16, H48); I compared their titles and authors. The 13 pairs are one record each.
- **Against `evidence/SOURCES.md`.** Only H28 matches (P-2024-07, DOI 10.2139/ssrn.5007084), and it is recorded as Reject. My first title hits for H08 and H25 were false positives (different works with similar opening words).
- **Against the registers of #100, #111, #145, #147, #153.** Only H21 matches (D10 of #111, `arxiv.org/html/2511.02922v1`), and it is recorded as Hold.
- **Not found.** Nothing else, by identifier or by title, with surname plus title-word match.

## Item 5: the discovery report

Everything I could count or compare against the JSON files:

- **Data bullet.** 121 queries and 59 works: correct. The statement that a record changed after review lists the change under `corrections` is only partly true (N-6).
- **§1 table.**
  - Query counts, snowballing row, 60/71/72 screenings, 47/58/59 works, 17 Tier B, handoff queries (Q39–Q46; Q66–Q69): correct.
  - Remedy-by-remedy thinness: correct (D15; D34; D16 and D39).
  - E4 row: matches the arm for parts 1 and 2. Part 3 lists 4 where the arm's report lists 5 (N-4).
- **§2.** Thirteen pairs and the 9/4 split: correct. Table rows and the rule: correct. H47, H38 and H36 statements: correct.
- **§3.** The table is exact (see Item 3).
- **§4.** Every number cited is in the record's `diagnostic_assessment`. Directions match.
  - **Part 1** (H02, H03, H05, H01, H43, H44, H28, H10): correct.
  - **Part 2** (H02, H03, H17, H45, H44, H43, H15, H16, H14, H21, Tier B): correct.
  - **Part 3** (H11, H22, F12, H54, H47, H52, F07, H23, F11, H24, F13, H49, H43, H50, H51, H46, H53): correct.
  - Omissions and one counting claim need fixes (R-4, N-11).
- **§5.** Owners are assigned to every row. Two gaps from the strategy and card are not in it (N-5).
- **§6 deviations, recorded accurately:**
  - the falsifier's reading (AGENTS.md to about line 400, DOCTRINE/GLOSSARY/independent-review/evidence README not read, SOURCES.md by columns, registers by title, skills not from disk, no brief);
  - the split review;
  - the exceeded cap;
  - the tier definition against family 5;
  - review 2 part A `Review unavailable` ("read none of the mandatory files", which the part A report says);
  - the timing limit (13:45:57 UTC; dates only in the log).
- **Verdict check.** Nothing is presented as a verdict. §3 and §4 say "provisional" or "screening depth", and §4 keeps the unmeasured (no content per receiver, no volume variation, no later outcome) visible.

**R-4 (material). §4 omits accepted works that point against, or weaken, the card, which the records classify so.** This is the same pattern that review 2 part B found for H17 (R2-1).

- Location: discovery report §4, "Part 2, mechanism" and "Part 3, remedy".
- Problem:
  - H08 (Accept): the primary arm records "May contradict part 2's 'wait longer' response" and "contrary AI-era observation on review time". It is not in §4. Only H44, which points the same way, is.
  - H07 (Accept): AI-co-authored pull requests from non-owners mostly merge without explicit review. Not in §4.
  - H09 (Accept): 1.02 million reviewed pull requests; "These efficiency gains do not translate into better review quality". Records "May weaken part 3 remedy 4 as a quality remedy". Not in §4.
  - Also omitted, with lower weight: H25, H18, H19, H20.
- Exact fix 1. After "They measure different contrasts." and before the H17 sentence, insert: "H07 reports that AI-co-authored pull requests from contributors without prior ownership mostly merge without explicit review (about 80%), unlike human pull requests; H08 reports shorter resolution and review times for GPT-assisted pull requests (median resolution 9 against 23 hours; review time −33%; cross-sectional and unadjusted for self-selection at the depth read), which the primary arm records as contrary to the 'waits longer' response within its scope; and H25 reports a Copilot-associated 8% rise in coordination time with a net increase in timely merges, receivers not counted."
- Exact fix 2. After "…and H21 = F06 a non-significant difference in a small sample" insert: "; H20 reports verifying AI suggestions as the largest share of session time (22.4% on average) and accepted suggestions often verified later or not completely; H18 reports less visual attention to model-generated code; H19 reports higher validation effort and cognitive workload when the AI origin is known".
- Exact fix 3. In "Against:" insert after the F07 clause: "H09 (1.02 million reviewed pull requests; agent-involved review goes with faster review decisions without better review quality as the authors measure it; abstract depth)".

## Non-material findings

**N-1. Tier B boilerplate contradicts itself in H32, and "pre-AI" is not established for 2026 works.**

- H32 `relationship` says it contextualizes "part 3 (a checklist lowers load…)", but the same field ends "Tier B: bears only on the pre-AI baseline of part 2 and on ALT-1". Part A's fix covered H35–H39 only.
- H34 says "Human review without AI as subject" with "pre-AI baseline"; its own diagnostic says AI-era share was not read. H37 and H38 are 2026 works labelled "pre-AI" with no collection period read.
- Fix for H32 (replace the field): "Contextualizes the baseline of part 2 (detection falls with larger, more defect-dense changes) and, for part 3, the effect of a checklist in non-AI review (a checklist lowers load on a large change at extra time). Tier B (pre-AI): bears on the baseline of part 2, on ALT-1 and, for part 3, on the effect of the remedy in non-AI review; it is never evidence about the remedy under AI-assisted volume, and never evidence that AI use raised volume or caused a loss."
- Fix for H34, H37, H38: replace "Human review without AI as subject" (H34) and "(pre-AI)" (H34, H37, H38) with "non-AI subject; AI use not measured; collection period not read".

**N-2. §4 part 3 no longer shows the displaced cost of stacked changes.** H37 is Context only, so the clause was dropped (A-3), but it is the card's named risk for remedy 1. Fix: after the H35 = F14 sentence add "H37 (Tier B, Context only) reports that chained changes take a median 2.6 times longer to merge than size-matched solo changes, a displaced coordination cost of stacking, elapsed time only."

**N-3. Independence bullet (§6) is incomplete.**

- H51 uses the AIDev dataset ("AIDev-pop"). H48 and F16 share an author (Greiler).
- Fix: replace "(H02, H03, H06, H07, F13; H45 reuses H03's data)" with "(H02, H03, H06, H07, H51, F13; H45 reuses H03's data)", and append "H48 and F16 share an author (Greiler)."

**N-4. E4 part 3 count.** The arm's own list names five works against a remedy or null (F07, F10, F11, F14, F18). The report says 4.

- Fix: replace "against a remedy or mixed: 4 (F07; F10 = H23, mixed: low acceptance at low cost; F11, a null correlation in a survey whose respondents mostly reported better and faster review with AI; F14 = H35, Tier B)" with "against a remedy or mixed: 5 (F07; F10 = H23, mixed: low acceptance at low cost; F11, a null correlation in a survey whose respondents mostly reported better and faster review with AI; F14 = H35, Tier B; F18 = H34, Tier B, very small pull requests also show higher latent bug rates)".

**N-5. §5 (gaps and owners) lacks two rows.** The strategy assigns #149 for its handoff line, and §4 says predictions 2 and 4 are untested.

- Fix: add "| User outcomes and economics handoff: not searched (outside the strategy's question) | none | C4 #149 |" and "| Card predictions 1, 2 and 4 (content against count; slope against the same teams' baseline; machine checking thinner): no registered or recorded work tests them | Families 1, 2, 4, 6; Q52–Q60 | #177 |".

**N-6. Data bullet.** "a record changed after review lists the change under `corrections`" is not true for H29, H30, H31, H33 and H40. They changed only by a `routing_note`. Fix: add "or, for the Tier B rule, in `routing_note`".

**N-7. H28 record has stale text.** `relationship` still says "whether the registered version and brief carry it is for the steward", and `decision_reason` says "review-count observation". The registered brief carries a share of events (about −0.028), not a count.

- Fix, `relationship`: "Already registered (P-2024-07). This earlier version states that treated maintainers 'have to review fewer pull requests' (Figure A3); the registered brief (about −0.028, Figure 5) carries the observation as a smaller share of eligible maintainers' events spent on reviewing pull requests, a share and not a count. Not re-assessed here."
- Fix, `decision_reason`: replace "the review-count observation may bear on part 1" with "the review-share observation, already carried in the registered brief, may bear on part 1".

**N-8. The round limit is not stated.**

- Two `Corrections required` outcomes already exist (review 1, parts A and B; review 2, part B). `governance/independent-review.md` (round limit) says the author does not start a third round alone and the maintainer decides how to proceed. I cannot verify any maintainer decision to continue.
- Fix: add to "Left for the maintainer": "Two `Corrections required` outcomes have been returned on this change; under the round limit in `governance/independent-review.md` the maintainer decides whether to correct further, accept with a recorded limit, or stop."
- Also: neither the strategy's split-review bullet nor the report records that review 2 part A (sonnet) was rerun in two sessions (A1: originals and reruns; A2: this review). Record it with the filed review.
- Also: the report header says the Fable session "ran no query". It opened H54's original (§8 says so). Add "; it opened the original of H54 (section 8)".

**N-9. §1 last paragraph.** "judged the choice sound or defensible" omits that part B called Bosu, Greiler and Bird "the one wrong choice" (now H48). Fix: append "and one wrong choice (Bosu, Greiler and Bird, now H48)".

**N-10. Query log note, not a record.** The correction round opened ESEM 2026 article 11 (Leu et al.: of 247 faulty implementations, 99 were flagged only by manual tests, "bears on remedy-2 risk") and judged it Context only. That judgement lives only in `arms.correction.notes`. The report's remedy 2 gap row does not name it. I could not open it (no network). Consider naming it in §5's remedy 2 row, or leave it to A1.

**N-11. "No work tests prediction 4 (machine checking)" in §4 part 2.** H12 (self-report), H38 (Tier B) and H51 (review activity against test-oracle strength) bear on it. Fix: "no work tests prediction 4 (machine checking) directly; H12 (reviewers' stated practice), H38 (Tier B) and H51 (review activity against test-oracle strength, observational) bear on it".

## Limits

- This is part A2. I did not open originals or rerun queries (that is part A1), and used no network, as the brief says. I did not search for omitted works myself.
- I could not check my deduplication against works that none of the registers contain.
- Numbers in §4 are checked against the records' `diagnostic_assessment` and the arm records, not against the originals. A1 owns the originals.
- The F-only records and the 13 `second_arm` blocks were written by my own model. I used them only for merge and report checks.
- The maintainer's approvals and decisions are unverified.
- The model-diversity check (a reviewer outside the Claude family, per `governance/independent-review.md`) is not addressed by this review. The report's §6 says the same.

## Outcome

**`Corrections required`.**

- Material findings: S-1 and S-2 (strategy statements), R-3 (Tier A routing exceptions not recorded), R-4 (contrary and weakening works missing from §4).
- Non-material findings N-1 to N-11 should be fixed in the same commit.
- Every earlier finding on report sentences, counts, routing rules and merging was applied exactly or with a difference that does not change meaning, except the differences recorded in Item 1.
- Under the round limit, a third round needs the maintainer's decision first (N-8).
- Flow E assigns no verdict on HUM-3; I give none.

Files reviewed (read-only): `/tmp/rv177c/governance/reviews/issue-177-2026-12-21-hum3-{strategy,discovery-report}.md`, `…-candidates.json`, `…-queries.json`, and the arm, correction-round and review files named above. Working outputs: `/tmp/rv2A2/rec.txt`, `/tmp/rv2A2/wt`.
