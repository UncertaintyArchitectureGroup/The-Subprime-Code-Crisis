# Flow E disconfirmation arm, HUM-3 (issue #177, AC-4): falsifier report

Search date 2026-12-21. Files: `queries.json` (42 logged queries D01 to D42), `candidates.json` (18 screened candidates F01 to F18), this report. No verdict is assigned; Flow E assigns none.

## Start-of-work declaration and model

- Role: falsifier (`.claude/agents/falsifier.md`), Flow E, discovery stage, disconfirmation arm of E4.
- Active issue: #177 (HUM-3), AC-4; live plan #143; scope approval: the assignment text and the frozen strategy `governance/reviews/issue-177-2026-12-21-hum3-strategy.md` (families 6 and 7). Selected primary flow: E.
- Files and IDs in scope: `research/hypotheses/HUM-3/` (card and three matrices, read only); registered sources named in the matrices (P-2026-12, P-2026-04, P-2025-11, P-2026-16, P-2025-02, P-2026-05, P-2026-14, P-2026-15, P-2026-13, P-2024-03, P-2026-08, P-2026-17, P-2026-07) used only to avoid duplicates.
- Evidence review: not required (discovery only). Integration audit: not required. Content synchronization assessment: not required; no repository file was edited. Independent Search Review: pending, by a separate session. Substantive-change gate: not triggered.
- Exact model ID: claude-sonnet-5-5.
- Writes: only `/tmp/s177/falsifier/`. No repository edit, commit, push or GitHub comment.

Reading actually done, stated plainly because the assignment asked for whole files. Read in full: the frozen strategy, the HUM-3 card, the three matrices, `governance/evidence-discovery.md`, the falsifier role file. Read in part: `AGENTS.md` (lines 1 to 400 of about 52 KB, which covers the constitution, start-of-work gate, roles, claim rules, competing-explanations section, flow table and issue lifecycle); `evidence/SOURCES.md` (the ID and source columns only, via grep, to check duplicates); the two earlier Candidate Registers and the issue-111 register (title, routing and one grep hit only). Not read: `DOCTRINE.md`, `GLOSSARY.md`, `governance/independent-review.md`, `evidence/README.md`, the two skills' files (their text was supplied with the invocation and was applied), and no evidence brief. The search was done from the frozen strategy and the card; this limits how well I could use repository vocabulary, not what the searches found.

## Coverage against the stop rule (my arm)

| Requirement | Result |
| --- | --- |
| Family 6 (contrary and null, parts 1 and 2), each listed variant | run: "no increase"/"review time decreased" (D02, D28); "no relationship" size (D05); "easier/faster to review" (D09); AI PRs "smaller" (D01, D07, D33); adapt/learning curve longitudinal (D06, D37); comprehension "no significant difference" (D10). Added: D03, D04, D08, D11, D13, D19 to D21, D23 to D27, D41 |
| Family 7 (contrary and null, part 3), each listed variant | run: AI summary improved detection (D12, D29); LLM explanations improve comprehension (D17, D36); AI code review reduced defects (D18, D30, D32); small PRs "no effect" (D15); review comments ignored/no benefit (D14); self-review (D16, D39). Added: D22, D31, D34, D35, D38, D40, D42 |
| At least six logged queries per part | Part 1: 11 queries; Part 2: 14; Part 3: 19 (a query may serve two parts; tags in `queries.json`) |
| Caps | 18 screened candidates (cap 18), 5 Tier B (cap 6) |
| Not done by this arm | snowballing (scout arm); extended search mode (standard results were not thin enough to justify it, except that the requirements, design, review-to-test and operation handoffs returned nothing usable; I did not escalate, see limits) |

## Candidates by HUM-3 part, tier and routing

Primary part is the part the candidate bears on most; some bear on two. Counts are of screened candidates, all `Included`.

| Part | Tier A | Tier B | Candidates | Routing |
| --- | --- | --- | --- | --- |
| 1 premise | 4 | 0 | F01, F03, F04, F11 (F02 contextual) | Accept for Flow A: F01, F11; Context only: F03, F04 |
| 2 mechanism | 4 | 5 | F02, F05, F06, F01 (shared); Tier B F14 to F18 | Accept: F02, F05, F14; Context only: F06, F15, F16, F17, F18 |
| 3 remedy | 7 | 3 (F14, F15, F18 touch remedy 1) | F07 to F13 (F08, F12, F13 on summaries; F07, F09, F10, F11 on AI tools) | Accept: F07, F08, F09, F10, F11, F12, F13 |

Routing totals: Accept for Flow A 11 (F01, F02, F05, F07, F08, F09, F10, F11, F12, F13, F14); Context only 7 (F03, F04, F06, F15, F16, F17, F18); Hold 0; Route to Flow C 0; Reject 0. Pointer: F06 was screened before as candidate D10 in `governance/reviews/issue-111-2026-10-23-candidates.json`; it is in no source registry.

## Number of contrary, null and successful-adaptation candidates, per part

Definitions used: contrary = observation opposite to the card's prediction at the level the card states; null = no detected difference or an unstable sign (not "no effect"); successful adaptation = measured preserved detection or understanding under higher volume or AI provenance.

- Part 1 (premise): 0 contrary at the card's level (content per receiver). 3 null or unstable: F01 (PR size per developer unchanged within-subject, adjusted p = 0.805; DiD +10.5, adjusted p = 0.053), F03 (per-change size stable across eras while merged PRs per month grew 21 times and 17.9 times; so not contrary to the premise), F04 (the authors report the sign of agent-versus-human review differences, and the literature's sign for PR size, flip under defensible analysis choices). 0 successful adaptation. Queries that looked: D01 to D04, D07, D13, D23, D28, D33, D35, D41. Nothing measured volume per receiver with reviewers counted.
- Part 2 (mechanism): 0 contrary at the card's level (a study with volume absorbed with preserved detection and unchanged checking time). Null, unstable or baseline results: Tier A F01 (review changes also in control repositories, so the association with agent adoption is not established), F05 (thoroughness comparable for LLM-labelled code, more fixation time), F06 (no detected comprehension difference, p = 0.59, n = 15); Tier B F14 (decomposition: no change in defects found), F15 (size not related to time-to-merge, 845,316 PRs), F16 and F17 (baseline: about 15% of review comments indicate a possible defect; mean seeded-defect effectiveness 12.5%, 7.53%, 2.41% by change size), which bear on ALT-1. Successful adaptation with measured preserved detection: 0. Adaptation reported without outcome: F05 (changed review strategies), F11 (list of coping strategies rated by developers). Counterparts that cut the other way: F02 (approval up, comments down, latency up over 7 months, agent PRs only), F16 and F18 (size relates to usefulness and attention). Queries: D05 to D11, D19 to D21, D24 to D27, D37.
- Part 3 (remedy): against a remedy or null: F07 (AI review aid: no time saved, no more high-severity issues; n = 29), F10 (7.2% to 8.1% of generated comments accepted), F11 (AI review use not correlated with less difficulty keeping up), F14 (smaller batches: no change in defects found or understanding), F18 (very small PRs also show higher latent bug rates). Evidence that a prose summary or AI aid improves intake with no measured loss: F08 (Copilot-written PR description: review time lower by an average of 19.3 hours, 1.57 times higher likelihood of merge; elapsed time, self-selected adopters), F09 (vendor-internal: PR cycle time -30.8%, human comments -35.6%), F12 (generated comments improved comprehension by up to 12% for 87% of participants, snippets, authors' own tool). None of the three measured a later detection or understanding outcome, so none shows "no loss"; they weaken the card's prediction only for intake time or immediate comprehension. Counterpart: F13 (when an agent's description misstates the change, 1.7% of PRs, merge time rises 3.5 times). Queries: D12 to D18, D22, D28 to D32, D34 to D36, D38 to D40, D42.
- Remedies with nothing found: remedy 2 (automated tests or checks before handoff; D34, D35, D42: no opened study compares reviewer effort or later detection with and without pre-merge checks) and remedy 5 (verification returned to the author; D16, D39: no accessible empirical study).

## Per handoff

- Requirements: nothing new on volume per reviewer or on checking AI-generated requirements. D24 (queries on requirements and design review with AI documents) returned the already registered P-2026-17 and a Fraunhofer replication, not opened.
- Design: nothing found (D24; the one design-document review hit, 2509.09975, evaluates a tool, not opened).
- Code review: all of F01 to F13 and F14 to F18; see above. No study measures volume per receiver with receivers counted; the closest are F01 and F03 (per-author or per-change size, no receivers).
- Review to test: nothing found (D35, D42; results were practitioner pages and generation studies, none opened). Gap.
- Operation: nothing assessed (D41; vendor blogs and one Google Research page, not opened). Gap.
- Self-check: F06 (null on overall comprehension, imprecise); F05 is review of labelled code, not self-check. Supportive self-check studies (for example 2611.24216, 35 participants, self-written code about 20% faster to comprehend than generated code) were opened at abstract level and not entered, because the scout arm covers supportive works.

## Provisional comparison (competing-hypotheses method)

Observation: no opened work measures new content per receiving person against checking time available and then a later detection or understanding outcome. Observations exist at three separate levels: authored size (stable in F01 and F03, larger in a vendor analysis), review behaviour (changing in F02, F01 and F05 in different directions), and remedy outcomes on elapsed time (F08, F09).

| Explanation | Predicts | Weakened if | Opened candidates |
| --- | --- | --- | --- |
| HUM-3 part 1 and 2 (volume per receiver binds comprehension) | content per receiver up; shallower checking scaling with content | stable content per receiver; review changes not specific to AI use | F01 (stable authored size; review changes in controls), F03 (count up 17.9 to 21 times, size stable, receivers uncounted), F02 (scrutiny down in agent PRs) |
| ALT-5 (concurrent ecosystem change, selection) | same review changes appear without AI adoption | review changes only where AI is used | F01 supports ALT-5 for the review metrics; F02 reads the same data as agent-specific |
| ALT-1 (full reading never the baseline) | shallow baseline checking, no later loss | baseline detection shown high | F16 (about 15% of comments indicate a defect), F17 (very low seeded-defect detection) fit ALT-1; neither shows no later loss |
| ALT-2 (adaptation) | rise recedes, scrutiny recovers | scrutiny keeps falling | F02 (falls through 7 months); F05 and F11 (strategies change) without outcome |
| ALT-3 (counting, operationalisation) | signs flip with measure | signs stable | F04 (signs flip), F03 (size stable, count up) |

Discriminating observation still missing: receiver-side volume with reviewers counted, active checking time per unit of content, and a delayed detection or understanding measure, in the same teams before and after dated AI exposure. Owner: primary data or a new published study (the strategy's gap routing), not this search.

## What the candidates can and cannot tell apart

- They can show that a per-author or per-change size measure is not stable evidence of rising volume (F01, F03, F04), and that review-behaviour changes in AIDev partly appear in repositories without agents (F01) while a within-reviewer analysis of the same dataset reads the changes as agent-specific (F02). They can show that AI review aids gave no time saving and no high-severity gain in one experiment (F07) and that smaller batches did not change defects found in one experiment (F14).
- They cannot tell apart the part 2 mechanism from ALT-1: none varies volume per receiver or follows later detection. They cannot test remedy 2 or 5. The three intake-benefit studies (F08, F09, F12) do not separate "summary improves intake" from "adopters differ" (F08), "vendor reports its own tool" (F09) or "snippet-level immediate comprehension" (F12).
- None of the Tier B works is evidence that AI use raised volume or caused a loss (strategy rule); they speak only to the baseline.

## Originals that could not be opened, and copies tried

- Springer s10664-026-10889-1 (listed under D10): the fetch tool returned a client error; one try; not retried; not entered. No candidate depends on it.
- Candidates opened at abstract-page level only (numbers from the fetch tool's summary, not checked in the PDF): F10, F13, F15, F18. F17 was read from the Springer page text, not the full paper. F16 is a two-page paper with no methods detail. No candidate is `Held` for access.
- Results listed in queries but never opened: Porter et al. TSE, Kemerer and Paulk, SmartBear/Cohen case study (D11, D26), 2204.10107 (D16), practitioner news items (D39), vendor blogs (D18, D41), and others noted per query in `queries.json`. Nothing from them is used.

## Opened but not entered as candidates (cap of 18)

Opened at abstract level and available to the scout or steward: 2611.24216 (self-written code about 20% faster to comprehend than generated code, 35 participants; supportive), 2611.22793 (Copilot Reviewer natural experiment; review of human PRs faster, bot PRs slower; no numbers on page), 2508.11034 (GPT-assisted PRs: resolution time more than 60% lower, review time -33%; observational), Bosu, Greiler and Bird MSR study (more files, lower share of useful comments), 2607.13196 and 2603.15911 (efficiency gains from agent-involved review "do not translate into better review quality"; 11.8% more rounds for AI-generated code), 2610.21144 and 2610.11179 (survey of 239: 64.9% lower initial trust and 61.1% higher evidence requirements for AI-authored PRs; self-report; adaptation), 2509.19708 (DeputyDev, PR review cycle time -31.8%), 2508.18771 (AI review actions, effectiveness varies widely), Jellyfish blog (+18.2% additions per PR, vendor, association), 2605.23135, 2601.00753, 2602.19441, 2602.00164, 2605.22534, 2610.15567, 2612.04471, 2312.17236, 2311.02489, 2508.01523, 2408.15411, 2603.00539, 2611.39209. Registered works met on the way, not entered: P-2025-03 (2510.10165), P-2026-12 (2607.01904), P-2026-02 (2601.13597), P-2025-12 (2511.04427), P-2024-03 (2412.18531), P-2026-13 (2607.08885), P-2026-17 (2608.21298), P-2025-19 (2507.00788).

## Limits

- Standard search mode only; the index returned arXiv-heavy results, so ACM, IEEE and Springer originals were reached mostly through arXiv copies. Paywalled and non-English work is not covered.
- Several records rest on an abstract-page summary produced by the fetch tool; those are flagged in `diagnostic_assessment` and in `opened_url`. Full-text checks were made for F01, F02, F03, F04 (part), F05 (part), F06 (part), F07 (part), F08 (part), F09 (part), F11 (part), F12 (part), F14 (part), F16.
- The requirements, design, review-to-test and operation handoffs returned nothing usable; I did not escalate to extended mode, so an empty result there is a gap of this arm, not proof of absence.
- Tier B is sampled (five works), not the whole baseline literature. Review-rate and inspection-rate originals (Tier B, mechanism core) were located but not opened.
- Several author affiliations and funding statements were not read; records say so rather than infer.
- F04 and F02 come from the same research family as, or the same dataset as, other candidates; independence is limited (F01 and F02 share AIDev; F04 shares authors with P-2026-12).
- Downloaded PDFs were kept in separate directories under `/tmp/s177/` (outside the output directory), read with `pdftotext`, and removed afterwards.
