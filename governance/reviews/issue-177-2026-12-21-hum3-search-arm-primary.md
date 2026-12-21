# Issue #177 HUM-3 — Flow E primary arm (families 1–5): scout report

Search date 2026-12-21. Role: `evidence-scout`. Model ID: `claude-opus-5-5` (Claude Opus 5.5). Output for the steward to commit under `governance/reviews/`; nothing in the repository was edited, committed or posted. Flow E assigns no verdict. Every routing below is provisional and changes no source state, matrix or claim.

## Start-of-work declaration

- Active issue: #177 (HUM-3), AC-4, bounded Flow E search. Live master plan: #143. Scope approval: the frozen strategy `governance/reviews/issue-177-2026-12-21-hum3-strategy.md` and the assignment for this arm (families 1–5 plus snowballing). Maintainer approval of the issue scope is taken as recorded in #177. I did not verify it in the live issue: this session did not read GitHub.
- Branch: `issue-177-flow-e-search` in the local checkout. I read it and did not change it.
- Selected primary flow: Flow E (discover evidence), primary search arm. The falsifier session runs families 6–7.
- Files and Source IDs in scope: the HUM-3 card and its three matrix files. Registered sources were checked only for duplicates (`evidence/SOURCES.md`). No source's use or status changes, so no brief or citing file was read for audit.
- Evidence review and integration audit: neither is required in Flow E. Accepted items go on to Flow A, and changed registered objects go to Flow C.
- Content synchronization assessment: not required. This arm writes files outside the repository only and changes no meaning, status or navigation.
- Independent reviewer: an Independent Search Review on a model that ran neither arm and did not write the strategy. It has not happened yet.
- Substantive-change discussion: not triggered by this arm. One pointer (H28) concerns a registered source (P-2024-07); it goes to the steward.
- Reading done: `AGENTS.md` (in full), `DOCTRINE.md`, `GLOSSARY.md`, `governance/evidence-discovery.md`, `governance/independent-review.md`, `evidence/README.md`, `evidence/SOURCES.md`, the role file, the skills `evidence-scout` and `competing-hypotheses`, the HUM-3 card and its three matrices, and the frozen strategy. I skimmed the titles and routings of the earlier Candidate Registers of #111, #145 (with continuation) and #147.

## Coverage against the stop rule

The stop rule covers the whole search. This arm's share is families 1–5 and the named snowballing.

| Family | Representative queries run (all, exact or near-exact) | Added variants | Query IDs |
| --- | --- | --- | --- |
| 1 Volume per receiver (A) | 6 of 6 | 3 | Q01–Q08, Q48 |
| 2 Review effectiveness vs size and rate (B) | 5 of 5 | 6 (landmark-specific) | Q09–Q18, Q20 |
| 3 Comprehension effort and later understanding (A, B) | 5 of 5 (Q51 is the exact "cognitive load" query; Q23 its AI variant) | 2 | Q19, Q21–Q24, Q47, Q51 |
| 4 Self-checking and machine checking (A) | 4 of 4 | 1 | Q25–Q29 |
| 5 Remedies (A, B) | 6 of 6 | 0 | Q30–Q35 |
| Handoffs other than code review | requirements 2, design 2, test 2, operation 2 (plus Q05, Q06 in family 1) | — | Q39–Q46 |
| Snowballing | backward: reference lists of H01, H02, H04 (F1); H34, which contains the references of H29 and H30 (F2); H22, H35, H11 (F5); plus H03. Forward: targeted searches | — | Q36–Q38, Q49–Q50 |

Totals: 51 logged queries in one channel (WebSearch, standard mode), and 42 screened candidates (cap 42), of which 14 are Tier B (cap 14). This arm ran no queries from families 6 or 7. All seven families will have run in at least one channel only once the falsifier arm's log is merged. The cap was binding: about 55 further abstracts were opened and judged lower in relevance. They are listed by arXiv ID in `queries.json` notes so that the Independent Search Review can check that allocation.

## Summary of candidates

By the HUM-3 part each bears on most directly (many also bear on a second part; see `hypothesis_comparison`):

| HUM-3 part | Tier A | Tier B | IDs |
| --- | --- | --- | --- |
| Part 1 premise (volume per receiver) | 6 | 0 | A: H01, H04, H05, H06, H25, H28 |
| Part 2 mechanism (checking vs volume, later understanding/detection) | 18 | 10 | A: H02, H03, H07, H08, H10, H12, H13, H14, H15, H16, H17, H18, H19, H20, H21, H24, H26, H27; B: H29–H34, H38, H40, H41, H42 |
| Part 3 remedies | 4 | 4 | A: H09, H11, H22, H23; B: H35, H36, H37, H39 |
| Total | 28 | 14 | 42 |

By proposed routing:

| Routing | Tier A | Tier B | IDs |
| --- | --- | --- | --- |
| Accept for Flow A | 19 | 11 | A: H01, H02, H03, H07, H08, H09, H11, H14, H15, H16, H17, H18, H19, H20, H22, H23, H24, H25, H27; B: H29, H30, H31, H32, H33, H34, H35, H36, H37, H38, H39 |
| Context only | 6 | 1 | H04, H05, H06, H10, H12, H26; H40 |
| Hold | 1 | 2 | H21 (= D10 of #111, version changed); H41, H42 (access) |
| Reject | 2 | 0 | H13 (same survey as H12), H28 (already registered as P-2024-07; pointer kept) |
| Route to Flow C | 0 | 0 | — (H28 is an earlier, not a superseding, version of P-2024-07) |

Routing rule used: a candidate goes to `Accept for Flow A` when it measures something on the receiving or checking side (coverage, review depth or time, comprehension, detection) or tests a remedy against an outcome. It goes to `Context only` when it reports output per author only, opinion or self-report without a checking measure, or a descriptive series with no AI exposure. The steward may set a stricter bar, since 30 items for Flow A is more than one matrix update needs.

## Per handoff

- **Code to review.** Most candidates fall here. The receiving-side counts are H01 (about 10% more PRs and 14% more comments per maintainer after an AI reviewer, with smaller human PRs) and H28, an earlier version of a registered source, where eligible maintainers review fewer PRs. Review depth and coverage: H02, H03, H07, H17, H18, H24. Waiting: H03, H08, H25. Tier B baseline: H29–H34, H36. No candidate computes content per reviewer (count × size) against available checking time, the card's exposure measure.
- **Self-check (author).** H15, H16, H20, H21 and H26. H14 and H19 are near this line. H16 has interval estimates (OR 0.58, 95% CI 0.38–0.91). None varies the volume of accepted content at equal delegation, so none separates HUM-3 from HUM-1 (prediction 3).
- **Requirements.** One candidate, H27 (ESEM 2026 article 91): qualitative, one firm, product owners interviewed. Developers receive AI-generated stories without the conversational context, some react negatively, and POs report extra review effort. Volume per receiver is not measured. Queries: Q06, Q39, Q40.
- **Design.** Nothing found. Every design-handoff work met measures LLM tools judging design documents, with no human receiver measure (2509.09975, 2601.19693, 2602.07609, 2403.01709). Queries: Q41, Q42.
- **Test.** Nothing on testers' intake. The nearest are agent-written tests in PRs (2603.13724, not listed) and H38 (Tier B: human review of test code fell to a median of zero after CI automation). Queries: Q05, Q43, Q44.
- **Operation.** Nothing empirical. Only vendor surveys and press were found (Harness 2026, LeadDev, New Stack). Queries: Q45, Q46.

## What the candidates can and cannot tell apart (provisional)

- **Part 1 vs ALT-3/ALT-5.** H01 is the one AI-era design with a comparison group that counts work per maintainer. It also shows human PRs getting smaller (additions −14.1%), so a count-based reading overstates content. H05 has PR size flat while throughput rose. H02 also finds PR size stable, and H03 has median PR size flat. Together these fit the card's own weakener: content per change may not rise even where counts do. They cannot settle part 1, because no study measures content per receiver.
- **Part 2 vs ALT-5.** H02 is the most diagnostic. Reviews became faster, less detailed and more permissive after agent adoption, but the same shift appeared in control repositories. After DiD none of the four review metrics is significant, which points to a concurrent ecosystem trend rather than agent exposure. This is non-significance, not equivalence. H03 argues the other way within agent PRs: approval rose and comments fell with each reviewer's experience at flat PR size, while human-PR approval declined. These two do not contradict each other, because they measure different contrasts. Telling the accounts apart needs per-reviewer load in both.
- **Part 2 vs ALT-1 (baseline).** Tier B gives a pre-AI baseline with mixed strength. Reviewer queue and patch size go with missed bugs (H29), hasty review above 200 lines per hour goes with escaped defects in one Qt release (H30), and attention is diluted with size or file position (H33, H34). But the influence of review measures on defects is unstable in a replication (H31), and size does not relate to waiting (H36). This makes it plausible that shallow checking under load already existed before AI, which is the ALT-1 condition. Prediction 2 then needs a steeper slope under AI-era volume than in the same teams' baseline, and no candidate measures that.
- **Part 2 "wait longer".** H08 has shorter review and waiting for GPT-assisted PRs, but cross-sectional and open to selection. H03 and H25 have longer waiting or coordination. The direction depends on design, and none is scaled to content per receiver.
- **Part 3.** Remedy 1 (smaller batches): no gain in detection or understanding from decomposition (H35, n = 28, not equivalence), no size–waiting link (H36), and a displaced coordination cost for stacked changes (H37). Remedy 3 (AI summary): H11 has less review time with Copilot PR descriptions but no detection outcome. H14 has some readers reading the AI explanation in place of the code, which fits the card's prediction for prose summaries. Remedy 4 (AI tools for the receiver): faster cycle times with fewer human comments (H22, vendor-run), faster decisions without better quality (H09), low acceptance with a small time cost (H23), and AI suggestions adopted less than human ones (H24). None measures later understanding or ownership. Remedy 5 (verification returned to the author): nothing found in this arm. Remedy 2 (automated checks): Tier B only (H38, H39).

## Originals that could not be opened

- H41 Kemerer & Paulk (TSE 2009). Tried: core.ac.uk (curl refused; WebFetch returned Paulk's 2005 dissertation instead), dblp (bot check, not bypassed), doi.org → IEEE Xplore 4815279 (empty), Utah TSE index (metadata only). Request: *Please supply the PDF of Kemerer & Paulk 2009, DOI 10.1109/TSE.2009.27, or allow ieeexplore.ieee.org.*
- H42 Baum, Schneider & Bacchelli (EMSE 2019). Tried: tobiasbaum.github.io (refused), zora.uzh.ch (bot check), merlin.uzh.ch (moved), zenodo.org record 2001923 (refused or binary), aminer.cn (failed). Request: *Please supply the author PDF or allow tobiasbaum.github.io.*
- Partly read: H16, H29, H30 and H32 were read through WebFetch summaries of the full text (author or publisher copies). Their numbers must be checked against the PDF in Flow A (E7 check). H35's PeerJ version and H40's full text were not opened.

## Limits

- One search channel. No citation index was reachable, so forward snowballing used targeted searches only.
- Many relevant hosts were refused by the proxy (listed in `queries.json` notes). The search therefore leans towards arXiv preprints, and paywalled and older Tier B work is under-sampled.
- Several AI-era candidates use the same AIDev dataset (H02, H03, H06, H07 and others not listed). They are not independent evidence families. H09 and H24 share authors, and H10 shares authors with registered P-2026-12.
- Most Tier A items are recent preprints or short MSR or workshop papers. Most screening was done at abstract depth.
- Under the cap, about 55 opened abstracts were not listed (`queries.json` notes). The Independent Search Review should sample them.
